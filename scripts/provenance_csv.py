"""Ajoute la colonne `provenance` aux CSV SERVIS (build), jamais à ceux du dépôt.

Usage : python scripts/provenance_csv.py public          (après typo_build.py, dans hugo.yml)
        python scripts/provenance_csv.py --temoin         (témoin positif : chaque garde mord)

Décision de l'auteur, arbitrage final du 03/12/2026, point 2
(D:\\PRO\\06_PROMOTION\\TRANSPOSITION_RESSOURCES_2026-12-03\\ARBITRAGE_QUESTIONS_2026-12-03.md) : un CSV qui circule
seul doit dire sa provenance. Colonne ajoutée EN DERNIÈRE POSITION, valeur
« Compilation : Stéphane Lalut | CC BY 4.0 | https://stephane-lalut.com/<page>/ » ; la licence est celle de la
compilation, les licences des sources primaires restent dans les métadonnées (dataset, JSON).

Au build et non dans static/ : les générateurs, les figures, les scripts qui relisent les CSV et la règle « rien
réécrit à données identiques » restent intacts ; seul le fichier téléchargé change.

Page source d'un CSV : la page française qui le déclare (`dataset.fichiers`), sinon la table PAGE ci-dessous.
Gardes (toutes ARRÊTENT le build) :
  - CSV servi sans page source connue (un nouveau jeu doit se déclarer) ;
  - page source absente du build ;
  - ligne dont le nombre de champs diffère de l'en-tête (fichier illisible : on n'écrit rien de faux) ;
  - non-régression : relu après écriture, chaque ligne vaut l'originale + la seule colonne de provenance.
Idempotent : un fichier qui finit déjà par la bonne colonne est laissé tel quel.
"""
import csv
import io
import re
import sys
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parent.parent
SITE = "https://stephane-lalut.com"
COLONNE = "provenance"
MENTION = "Compilation : Stéphane Lalut | CC BY 4.0 | {url}"

# CSV que le front matter ne rattache pas (`dataset.fichiers`) : page qui les sert, ou dont ils sont la source.
PAGE = {
    "dette_officielle.csv": "/cout-de-la-dette-publique/",        # balisage par dataset_dette, pas par dataset:
    "dette_collectivites.csv": "/dette-publique-collectivites-locales/",  # déclaré par deux pages ; générateur de celle-ci
    "budget_communes.csv": "/budget-2027-votre-commune/",
    "acces_superieur.csv": "/enseignants/ecole-et-parcours/",
    "parcours_licence.csv": "/enseignants/ecole-et-parcours/",
    "empreinte_carbone.csv": "/enseignants/environnement/",
    "empreinte_matieres.csv": "/awp/awp-04/",                      # valeurs affichées par l'AWP-04 (date_suit)
}


def pages_declarees() -> dict:
    vu = {}
    for f in (RACINE / "content").rglob("*.md"):
        if f.name.endswith(".en.md"):
            continue
        t = f.read_text(encoding="utf-8")
        m = re.match(r"^---\s*\n(.*?)\n---", t, re.S)
        if not m:
            continue
        fm = yaml.safe_load(m.group(1)) or {}
        ds = fm.get("dataset")
        if not isinstance(ds, dict):
            continue
        rel = f.relative_to(RACINE / "content")
        url = fm.get("url") or "/" + "/".join(rel.parent.parts) + "/"
        for x in ds.get("fichiers") or []:
            vu.setdefault(x, set()).add(url)
    return vu


def ajouter(octets: bytes, url: str) -> bytes:
    """Rend le CSV avec la colonne de provenance ; lève ValueError sur toute incohérence."""
    bom = octets.startswith(b"\xef\xbb\xbf")
    texte = octets.decode("utf-8-sig")
    fin = "\r\n" if "\r\n" in texte else "\n"
    entete = texte.split(fin, 1)[0]
    sep = ";" if entete.count(";") > entete.count(",") else ","
    lignes = list(csv.reader(io.StringIO(texte, newline=""), delimiter=sep))
    while lignes and lignes[-1] == []:
        lignes.pop()
    if not lignes:
        raise ValueError("fichier vide")
    valeur = MENTION.format(url=SITE + url)
    if lignes[0][-1] == COLONNE:
        if any(l[-1] != valeur for l in lignes[1:]):
            raise ValueError("colonne de provenance déjà présente, valeur différente")
        return octets
    n = len(lignes[0])
    for i, l in enumerate(lignes):
        if len(l) != n:
            raise ValueError(f"ligne {i + 1} : {len(l)} champs pour {n} en en-tête")
    sortie = io.StringIO(newline="")
    w = csv.writer(sortie, delimiter=sep, lineterminator=fin)
    w.writerow(lignes[0] + [COLONNE])
    for l in lignes[1:]:
        w.writerow(l + [valeur])
    neuf = sortie.getvalue()
    # Non-régression : les colonnes d'origine, relues, sont identiques ligne à ligne.
    relu = list(csv.reader(io.StringIO(neuf, newline=""), delimiter=sep))
    if [l[:-1] for l in relu] != lignes or relu[0][-1] != COLONNE or any(l[-1] != valeur for l in relu[1:]):
        raise ValueError("non-régression : colonnes d'origine modifiées à la réécriture")
    return (b"\xef\xbb\xbf" if bom else b"") + neuf.encode("utf-8")


def temoin() -> int:
    base = "\ufeffa,b\r\n1,\"x, y\"\r\n2,3\r\n".encode("utf-8")
    ok = ajouter(base, "/p/")
    assert ok.startswith(b"\xef\xbb\xbf") and b"\r\n" in ok, "BOM ou fins de ligne perdus"
    assert ajouter(ok, "/p/") == ok, "pas idempotent"
    fautes = 0
    for cas, octets, url in (("ligne inégale", "a,b\n1\n".encode(), "/p/"),
                             ("valeur différente", ok, "/autre/"),
                             ("vide", b"", "/p/")):
        try:
            ajouter(octets, url)
            print("TEMOIN EN DEFAUT : la garde n'a pas mordu sur", cas)
            fautes += 1
        except ValueError:
            pass
    print("Temoin provenance_csv : chaque garde mord, le cas propre passe." if not fautes else "Temoin : ECHEC")
    return 1 if fautes else 0


def main() -> int:
    if "--temoin" in sys.argv:
        return temoin()
    build = Path(sys.argv[1])
    decl = pages_declarees()
    erreurs, faits = [], 0
    for f in sorted(build.glob("*.csv")):
        url = PAGE.get(f.name)
        if not url:
            pages = sorted(decl.get(f.name, ()))
            if len(pages) != 1:
                erreurs.append(f"{f.name} : page source {'introuvable' if not pages else 'ambiguë ' + str(pages)} "
                               "(déclarer `dataset.fichiers` ou compléter PAGE)")
                continue
            url = pages[0]
        if not (build / url.strip("/") / "index.html").exists():
            erreurs.append(f"{f.name} : page source {url} absente du build")
            continue
        try:
            avant = f.read_bytes()
            apres = ajouter(avant, url)
            if apres != avant:
                f.write_bytes(apres)
                faits += 1
        except ValueError as e:
            erreurs.append(f"{f.name} : {e}")
    for e in erreurs:
        print("ERREUR provenance_csv :", e)
    print(f"provenance_csv : {faits} CSV complété(s) ; {len(erreurs)} erreur(s).")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
