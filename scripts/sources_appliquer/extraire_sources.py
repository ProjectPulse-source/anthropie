#!/usr/bin/env python3
"""Constitue les sources du générateur update_promesses_appliquer.py, à partir des pièces brutes du dossier de
recherche (D:/PRO/06_PROMOTION/RECHERCHE_DOSSIER_PROMESSES_2026-10-05/), qui restent hors du dépôt du site.

Écrit dans ce dossier :
  barometre_lois_extrait.csv     lignes BRUTES du baromètre (lois publiées du 01/10/2017 au 30/09/2025, conventions
                                 comprises : le générateur les écarte lui-même et en rend compte)
  barometre_mesures_extrait.csv  lignes BRUTES des mesures de ces lois
  barometre_lois_extrait_2025-2026.csv, barometre_mesures_extrait_2025-2026.csv
                                 bloc SÉPARÉ, hors du champ de la page (lot promesses-d, 13/12/2026) : lois publiées du
                                 01/10/2025 au 30/09/2026, conventions comprises, et leurs mesures ; mêmes colonnes, même
                                 en-tête de provenance ; les extraits du champ ci-dessus n'en sont pas modifiés
  senat_pages.json              texte de chaque page citée des rapports et communiqués du Sénat, avec l'empreinte
                                 du document entier (le document se retélécharge et se recontrôle)
  registre_concordance.csv       registre loi par loi baromètre / Sénat (test décisif du 06/10/2026)
  senat_effectifs.json           effectifs par catégorie annoncés dans les annexes du Sénat
  barometre_temoin_producteur.json
                                 témoin du producteur (protocole E4 du lot promesses-d, 13/12/2026) : sur le fichier
                                 COMPLET des mesures (tous états, 2002-2026), comptes par état, mesures appliquées dont le
                                 délai publié est au plus SIX_MOIS jours, médiane, et l'histogramme des délais (le
                                 générateur y rejoue ses propres règles et arrête sur tout écart : garde E4b)
  barometre_statistiques_page_rendue_20261213.txt, circulaire_2022-12-27_extrait.txt
                                 copies à l'octet des pièces de session du lot promesses-d (page de statistiques du
                                 baromètre et circulaire du 27/12/2022, lues par navigateur le 13/12/2026) ; empreintes
                                 vérifiées par le générateur (gardes E4b, E4f)
  (le relevé du bilan du SGG, sgg_bilan_31-12-2025_page_rendue.txt, et les décisions du Conseil d'État ce_decision_*.html
   ne sont pas produits ici : page rendue par navigateur et pages d'ArianeWeb, archivées à la main le 12/10/2026, empreintes
   vérifiées par le générateur)
Chaque extrait de baromètre porte en tête l'empreinte et le nombre de lignes du fichier complet.
Relance : python scripts/sources_appliquer/extraire_sources.py (pièces brutes requises).
"""
import collections
import csv
import hashlib
import io
import json
import re
import shutil
import statistics
from pathlib import Path

ICI = Path(__file__).resolve().parent
R = Path(r"D:\PRO\06_PROMOTION\RECHERCHE_DOSSIER_PROMESSES_2026-10-05")
SONDE = R / "sondes" / "appliquer"
TEST = R / "test_decisif" / "appliquer"
URL = "https://barometre.assemblee-nationale.fr/"
# Relevé en vigueur (lot promesses-d, 13/12/2026) : fichiers du producteur téléchargés ce jour-là, suffixés par leur date
VERSION, SUFFIXE = "13/12/2026", "_20261213"
# Pièces de session du lot promesses-d (protocole E4) : page de statistiques du baromètre et circulaire du 27/12/2022,
# lues par navigateur le 13/12/2026 (Légifrance refuse les scripts), archivées verbatim avec leur provenance en tête.
PIECES_E4 = Path(r"D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\promesses-d\SOURCES\session")
COPIES_E4 = {"barometre_statistiques_2026-12-13.txt": "barometre_statistiques_page_rendue_20261213.txt",
             "circulaire_2022-12-27_application_des_lois.txt": "circulaire_2022-12-27_extrait.txt"}
# Même convention que SIX_MOIS du générateur (182 j) ; celui-ci recalcule le compte sur l'histogramme avec SA constante
# et arrête sur tout écart (E4b) : la copie ne peut pas dériver en silence.
SIX_MOIS = 182

# (document, page PDF 1-indexée ou None pour une page HTML) cités par la page
PAGES = [("r18-542", 5), ("r18-542", 539), ("r19-523", 7), ("r19-523", 13), ("r25-802", 7), ("r25-802", 45),
         ("r25-802", 47), ("r25-802", 271), ("r24-710", 3),
         # Phase B de la refonte (12/10/2026) : convergence des méthodes avec le SGG (p. 20) et divergences d'appréciation
         # (p. 21) ; r13-623 p. 15, r20-645 p. 16 et r21-658 p. 3 sont déjà dans la série.
         ("r25-802", 20), ("r25-802", 21),
         # Lot promesses-d (13/12/2026), relecture _R1b, P1-1 : pages qui établissent la frontière des segments 4 et 5 de
         # la série (taux ajusté sur les conventions du Gouvernement jusqu'en 2014-2015, taux brut du Sénat ensuite).
         ("r13-623", 31), ("r15-650", 15), ("r16-677", 16), ("r17-510", 20),
         # même formule pour 2013-2014 (« après les ajustements adéquats ») : les trois sessions du segment 4 ont leur pièce
         ("r14-495", 14),
         # Délai moyen de parution des mesures publié par le Sénat (protocole E4, « Confrontation au Sénat ») :
         # 2017-2018 à 2021-2022 (r22-636 p. 36), 2022-2023 (r23-624 p. 31), 2023-2024 (r24-710 p. 48), 2024-2025
         # (r25-802 p. 71).
         ("r22-636", 36), ("r23-624", 31), ("r24-710", 48), ("r25-802", 71),
         # Loi n° 2025-138 : l'arrêté du 5 février 2026 identifié (p. 24, note 1) et jugé partiel (p. 25).
         ("r25-802", 24), ("r25-802", 25)]
# Bloc séparé, hors du champ de la page : session 2025-2026 (lois publiées du 01/10/2025 au 30/09/2026).
BLOC_2526 = ("2025-10-01", "2026-09-30", "_2025-2026")


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def norm(s: str) -> str:
    s = s.replace("\u00a0", " ").replace("\u202f", " ").replace("\u2019", "'").replace("\u2013", "-")
    return re.sub(r"\s+", " ", s).strip()


def extrait_barometre(debut: str = "2017-10-01", fin: str = "2025-09-30", suffixe: str = "") -> None:
    """Extrait brut du baromètre pour les lois publiées de debut à fin (dates ISO, bornes comprises). Sans argument : le
    champ de la page ; avec BLOC_2526 : le bloc séparé de la session 2025-2026, écrit dans ses propres fichiers."""
    fl = SONDE / ("barometre_application_lois_assemblee%s.csv" % SUFFIXE)
    fm = SONDE / ("barometre_application_mesures_assemblee%s.csv" % SUFFIXE)
    tl = fl.read_text(encoding="utf-8-sig")
    lignes = list(csv.reader(io.StringIO(tl), delimiter=";"))
    garde = [l for l in lignes[1:] if debut <= l[0] <= fin]
    ids = {l[2] for l in garde}
    jj = lambda d: "%s/%s/%s" % (d[8:10], d[5:7], d[:4])  # noqa: E731
    out = io.StringIO()
    out.write("# source: %sbarometre_application_lois_assemblee.csv ; version du %s ; sha256 %s ; %d lois au "
              "fichier complet ; extrait : lois publiees du %s au %s (%d)\n"
              % (URL, VERSION, sha(fl), len(lignes) - 1, jj(debut), jj(fin), len(garde)))
    w = csv.writer(out, delimiter=";", lineterminator="\n")
    w.writerow(lignes[0])
    w.writerows(garde)
    (ICI / ("barometre_lois_extrait%s.csv" % suffixe)).write_text(out.getvalue(), encoding="utf-8")
    m = list(csv.reader(io.StringIO(fm.read_text(encoding="utf-8-sig")), delimiter=";"))
    gm = [l for l in m[1:] if l[1] in ids]
    out = io.StringIO()
    out.write("# source: %sbarometre_application_mesures_assemblee.csv ; version du %s ; sha256 %s ; %d mesures "
              "au fichier complet ; extrait : mesures des lois de l'extrait des lois (%d)\n" % (URL, VERSION, sha(fm), len(m) - 1, len(gm)))
    w = csv.writer(out, delimiter=";", lineterminator="\n")
    w.writerow(m[0])
    w.writerows(gm)
    (ICI / ("barometre_mesures_extrait%s.csv" % suffixe)).write_text(out.getvalue(), encoding="utf-8")
    print("barometre%s : %d lois, %d mesures" % (suffixe, len(garde), len(gm)))


def pages_senat() -> None:
    import fitz
    serie = list(csv.DictReader((TEST / "serie_longue.csv").open(encoding="utf-8"), delimiter=";"))
    voulu = list(PAGES)
    for s in serie:
        p = None if s["page_pdf"] == "(HTML)" else int(s["page_pdf"])
        if (s["document"], p) not in voulu:
            voulu.append((s["document"], p))
    out = {}
    for doc, p in voulu:
        base = SONDE / "senat_bilans"
        f = base / doc if doc.endswith(".html") else base / (doc + ".pdf")
        if p is None:
            t = f.read_bytes().decode("utf-8", "replace")
            if "charset=iso-8859-1" in t.lower() or "\ufffd" in t:
                t = f.read_bytes().decode("cp1252")
            t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S | re.I)
            import html as h
            t = h.unescape(re.sub(r"<[^>]+>", " ", t))
        else:
            t = fitz.open(f)[p - 1].get_text()
        out["%s|%s" % (doc, p if p else "html")] = {"document": f.name, "page": p, "sha256_document": sha(f), "texte": norm(t)}
    (ICI / "senat_pages.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("senat : %d pages" % len(out))


def copies() -> None:
    shutil.copyfile(TEST / "registre_concordance.csv", ICI / "registre_concordance.csv")
    S = json.loads((TEST / "_senat_listes.json").read_text(encoding="utf-8"))
    eff = {s: {"document": v["source"], "annonces": v.get("annonces")} for s, v in S.items()}
    eff["2024-2025"]["annonces_commissions"] = {k: v for k, v in S["2024-2025"]["annonces_textuelles"].items() if v}
    (ICI / "senat_effectifs.json").write_text(json.dumps(eff, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for src, dst in COPIES_E4.items():  # à l'octet : le générateur en vérifie l'empreinte
        shutil.copyfile(PIECES_E4 / src, ICI / dst)


def temoin_producteur() -> None:
    """Témoin du producteur (protocole E4) sur le fichier COMPLET des mesures, tous états, toutes années.

    Le producteur publie, sur 2002-2026, « 14 569 mesures » (appliquées + non appliquées), « 30 % des mesures appliquées
    dans un délai de 6 mois » et un délai médian de « 8 mois et 18 jours » (page de statistiques archivée). Ce fichier
    donne au générateur de quoi rejouer ses propres règles sur le même fichier : comptes par état, délais des mesures
    appliquées (histogramme), et, pour contrôle croisé, le compte au plus SIX_MOIS jours et la médiane calculés ici.
    Rend compte de toute réduction : appliquées = avec délai + sans délai (délai absent) ; un délai présent mais non
    entier arrête (format du producteur changé)."""
    fm = SONDE / ("barometre_application_mesures_assemblee%s.csv" % SUFFIXE)
    m = list(csv.reader(io.StringIO(fm.read_text(encoding="utf-8-sig")), delimiter=";"))
    h = m[0]
    iE, iD = h.index("État"), h.index("Délai d'application (en jours)")
    etats, hist, sans_delai = collections.Counter(), collections.Counter(), 0
    for l in m[1:]:
        if len(l) != len(h):
            raise SystemExit("temoin : ligne de %d colonnes, %d attendues : %r" % (len(l), len(h), l[:3]))
        etats[l[iE]] += 1
        if l[iE] == "appliqué":
            v = l[iD].strip()
            if not v:
                sans_delai += 1
            elif re.fullmatch(r"\d+", v):
                hist[int(v)] += 1
            else:
                raise SystemExit("temoin : delai illisible pour une mesure appliquee : %r" % v)
    avec = sum(hist.values())
    if avec + sans_delai != etats["appliqué"] or sum(etats.values()) != len(m) - 1:
        raise SystemExit("temoin : bilan des mesures")
    delais = sorted(hist.elements())
    med = statistics.median(delais)
    out = {"source": URL + "barometre_application_mesures_assemblee.csv", "version": VERSION, "fichier": fm.name,
           "sha256": sha(fm), "lignes": len(m) - 1, "etats": dict(etats),
           "appliquees": etats["appliqué"], "en_attente": etats["en attente d'application"], "sans_objet": etats["sans objet"],
           "appliquees_avec_delai": avec, "appliquees_sans_delai": sans_delai, "seuil_six_mois_j": SIX_MOIS,
           "appliquees_delai_au_plus_six_mois": sum(n for d, n in hist.items() if d <= SIX_MOIS),
           "mediane_delai_appliquees_j": int(med) if med == int(med) else med,
           "note": "fichier complet du producteur (2002-2026, tous états) ; délai publié par mesure appliquée, de la loi au "
                   "référencement de l'acte dans l'échéancier ; médiane des seules mesures appliquées qui portent un délai",
           "histogramme_delais_appliquees": {str(d): hist[d] for d in sorted(hist)}}
    with open(ICI / "barometre_temoin_producteur.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print("temoin : %d mesures, %s ; %d appliquees au plus %d j ; mediane %s j"
          % (out["lignes"], dict(etats), out["appliquees_delai_au_plus_six_mois"], SIX_MOIS, out["mediane_delai_appliquees_j"]))


if __name__ == "__main__":
    import sys
    if "--pages" in sys.argv[1:]:  # pages du Sénat seules (ajout de pages citées)
        pages_senat()
    else:
        extrait_barometre()
        extrait_barometre(*BLOC_2526)
        pages_senat()
        copies()
        temoin_producteur()
