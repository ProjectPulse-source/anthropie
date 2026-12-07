#!/usr/bin/env python3
"""Controle : toute RESSOURCE DE DONNEES suit le modele du dossier dette (auteur, 2026-09-30).

REGLE (CLAUDE.md du site, section « Modele d'une ressource de donnees ») : le dossier dette publique -- quatre volets
refaits le 30/09 sur quatre contre-expertises -- sert de modele de structure et de methode a toute ressource de
donnees. Ce controle ne verifie que ce qui se verifie MECANIQUEMENT ; le reste (ordre de lecture, formulations,
contre-expertise) est une discipline ecrite dans le CLAUDE.md, pas un verrou.

Perimetre : les fichiers content/**/*.md dont le front matter declare `donnees:` (une page qui publie des chiffres
tires d'un jeu data/<jeu>.json). Brouillons exemptes et comptes. Pour chaque page :
  1. une carte de partage propre (`og_image:`), jamais la carte generique du site ;
  2. un « resultat en une phrase » (bloc .resultat-phrase) ;
  3. le bloc commun « Reutiliser cette page » ({{< reutiliser ... >}}) ;
  4. un balisage Dataset (`dataset:` ou `dataset_dette: true`) ;
  5. chaque jeu declare publie son JSON ET son CSV dans static/ ;
  6. si la page appelle le livre ({{< appel-livre ...), sans note Amazon (`avis="non"`) : une ressource n'est pas
     une fiche produit.
  7. la vignette de l'index /ressources/ existe : `og_image: images/og-X.jpg` -> static/images/vig-X.jpg (meme dessin
     sur fond blanc, produit par le generateur de la carte). Sans elle la page s'afficherait dans la grille du
     dossier sans image, en silence (presentation de l'index retenue par l'auteur le 2026-10-01, valable pour
     toute ressource a venir).
Conservation : pages vues == conformes + en defaut + brouillons exemptes.

CLASSIFICATION (industrialisation des ressources, arbitrage OPTIMUM-26 du 2026-10-11, chantier 5). Perimetre plus large :
TOUTE page qui declare `ressource:` (avec ou sans donnees, FR et EN), sinon 14 pages echappaient au processus.
  8. `ressource.type` : liste non vide de TYPES (protocole de la page, CLAUDE.md du site, « Production des ressources ») ;
  9. `ressource.refonte` (date AAAA-MM-JJ de la relecture attestee) : le NIVEAU de la page, source unique lue par les
     controles du build (check-rendu-ressources.py) -- absent = page pas encore refondue ;
 10. une page anglaise declare le meme type et la meme refonte que sa page francaise ;
 11. toute page de donnees declare `refonte` (une page de donnees nouvelle nait refondue). La liste figee
     NON_REFONDUES (dix pages au 2026-10-11) s'est videe le 2026-10-12 avec la vague 1 (Adopter, Appliquer,
     Referendum) : retiree avec son code, selon sa condition de mort.

CONCEPTION (consigne de l'auteur, 2026-10-22 : « cette methodologie doit etre cablee et systematiquement articulee
lorsqu'on rajoute une page ») -- promesse de l'arbitrage OPTIMUM-26 (l. 33, « sa presence est controlee »), jamais
cablee jusque-la : /budget-2027-votre-commune/ est partie le 22/10 sans fiche, et a ete corrigee apres coup.
 12. toute page francaise NEUVE (date >= 2026-10-22) ou REFONDUE depuis (refonte >= 2026-10-23) declare
     `ressource.conception: "docs/conception/<slug>.md"` ; le fichier existe et porte chaque intitule de
     docs/conception/_GABARIT.md, chacun suivi d'un texte reel (vide ou « A REMPLIR » = ecart) ; la page anglaise
     declare la meme fiche. Les pages anterieures ne sont pas visees : elles le seront a leur prochaine refonte ;
     une fiche qu'elles declarent quand meme est verifiee (26/10/2026).
     Point d'entree qui produit la fiche : skill `ressource-site` (D:/PRO/.claude/skills/).
     Etude prealable (auteur, 04/12/2026 : motifs d'admission, demande, publics, relais et carte des competences
     inscrits dans la methode) : toute page NEUVE datee du 2026-12-05 ou apres porte en plus, dans la meme fiche, les
     trois intitules de CONCEPTION_ETUDE_INTITULES. Une refonte garde sa date et n'y est pas tenue. La regle 12 vaut
     aussi pour une page anglaise sans page francaise (elle y echappait jusqu'au 04/12/2026). Temoin du 04/12 sur
     neuf pages simulees : avant et apres le seuil, refonte, page anglaise seule, fiche a remplir, page redatee.

Condition de mort (regles 1 a 10) : aucune -- regles permanentes du modele ; a reexaminer si le modele est abandonne
ou refondu.
Sortie console ASCII pur.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
STATIC = ROOT / "static"

TYPES = {"quantitatif", "juridique-institutionnel", "explicatif-causal", "notion", "usage", "corpus"}
# Regle 12 : intitules exiges de la fiche de conception (docs/conception/_GABARIT.md) et seuils de date.
CONCEPTION_INTITULES = ["## Forme", "### Question centrale", "### Enjeu", "### Croyance initiale",
                        "### Découverte principale", "### Mécanisme explicatif", "### Preuve décisive", "### Pouvoir discriminant", "### Limite",
                        "### Valeur finale", "### Singularité", "### Raccords", "## Fiche D0", "## Étapes de la méthode"]
CONCEPTION_DEPUIS, CONCEPTION_REFONTE_DEPUIS = "2026-10-22", "2026-10-23"
# Etude prealable d'une page neuve (auteur, 04/12/2026) : intitules exiges en plus, et date a partir de laquelle.
CONCEPTION_ETUDE_INTITULES = ["### Motif d'admission", "### Demande, publics et relais", "### Domaine et compétence"]
CONCEPTION_ETUDE_DEPUIS = "2026-12-05"


def fiche_conception(chemin: str, intitules: list[str] | None = None) -> list[str]:
    """Ecarts d'une fiche de conception : fichier absent, intitule manquant, section vide ou encore a remplir.
    `intitules` : liste exigee (par defaut CONCEPTION_INTITULES ; page neuve depuis CONCEPTION_ETUDE_DEPUIS : avec
    CONCEPTION_ETUDE_INTITULES en plus)."""
    f = ROOT / chemin
    if not f.is_file():
        return ["fiche de conception %s introuvable" % chemin]
    t = f.read_text(encoding="utf-8")
    ecarts = []
    for k, h in enumerate(CONCEPTION_INTITULES if intitules is None else intitules):
        m = re.search(r"^%s\s*$" % re.escape(h), t, re.M)
        if not m:
            ecarts.append("fiche %s : intitule '%s' absent" % (chemin, h))
            continue
        suite = t[m.end():]
        fin = re.search(r"^#{2,3} ", suite, re.M)
        corps = re.sub(r"<!--.*?-->", "", suite[:fin.start()] if fin else suite, flags=re.S).strip()
        if len(corps) < 20 or "REMPLIR" in corps.upper().replace("À", "A"):
            ecarts.append("fiche %s : section '%s' vide ou a remplir" % (chemin, h))
    return ecarts


def bloc_ressource(fm: str) -> dict | None:
    """Le bloc `ressource:` lu en YAML (pyyaml : installe par hugo.yml avant check-all)."""
    import yaml
    d = yaml.safe_load(fm) or {}
    r = d.get("ressource")
    return r if isinstance(r, dict) else None


def classification() -> list[tuple[str, str]]:
    """Regles 8 a 11 sur toute page a `ressource:`. Rend [(page, ecart)]."""
    fautes, lues, fr, seules = [], {}, {}, {}
    for p in sorted(CONTENT.rglob("*.md")):
        texte = p.read_text(encoding="utf-8")
        fm = front_matter(texte)
        if not re.search(r"^ressource:", fm, re.M) or re.search(r"^draft:\s*true\s*$", fm, re.M):
            continue
        rel = p.relative_to(ROOT).as_posix()
        r = bloc_ressource(fm) or {}
        t, ref, conc = r.get("type"), r.get("refonte"), r.get("conception")
        if not isinstance(t, list) or not t:
            fautes.append((rel, "ressource.type absent ou pas une liste (types : %s)" % ", ".join(sorted(TYPES))))
        else:
            for x in t:
                if x not in TYPES:
                    fautes.append((rel, "ressource.type inconnu : %r" % x))
        if ref is not None and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(ref)):
            fautes.append((rel, "ressource.refonte n'est pas une date AAAA-MM-JJ : %r" % ref))
        cle = (p.parent.as_posix(), p.name.replace(".en.md", ".md"))
        val = (t, None if ref is None else str(ref), conc)
        import yaml
        date_p = str((yaml.safe_load(fm) or {}).get("date", ""))[:10]

        def regle_12(rel=rel, date_p=date_p, ref=ref, conc=conc) -> list[tuple[str, str]]:
            """Fiche de conception de la page qui fait reference : la page francaise, ou la page anglaise quand elle
            n'a pas de page francaise (page ecrite d'abord en anglais : elle echappait a la regle jusqu'au 04/12/2026).
            « Page neuve » se lit a la date de publication (`date`) : une refonte garde sa date, donc l'etude prealable
            ne lui est pas demandee ; une page redatee au 05/12/2026 ou apres est traitee comme neuve."""
            if date_p >= CONCEPTION_DEPUIS or (ref is not None and str(ref) >= CONCEPTION_REFONTE_DEPUIS):
                if not conc:
                    return [(rel, "page neuve ou refondue depuis le %s sans ressource.conception (regle 12 : fiche "
                                  "de conception ecrite avant la page, skill ressource-site)" % CONCEPTION_DEPUIS)]
                exiges = CONCEPTION_INTITULES + (CONCEPTION_ETUDE_INTITULES if date_p >= CONCEPTION_ETUDE_DEPUIS else [])
                return [(rel, e) for e in fiche_conception(str(conc), exiges)]
            if conc:
                # Une fiche declaree hors du champ de la regle (page anterieure, non refondue) se verifie aussi :
                # declaree, elle promet un contenu (26/10/2026, Registre : fiche ecrite apres coup, sans refonte).
                return [(rel, e) for e in fiche_conception(str(conc))]
            return []
        if not p.name.endswith(".en.md"):
            fautes += regle_12()
        else:
            seules[cle] = regle_12
        (lues if p.name.endswith(".en.md") else fr)[cle] = (rel, val)
        if not p.name.endswith(".en.md") and re.search(r"^donnees:", fm, re.M):
            nom = p.parent.relative_to(CONTENT).as_posix()
            if ref is None:
                fautes.append((rel, "page de donnees sans ressource.refonte : toute page de donnees est refondue "
                                    "(regle 11 ; une page nouvelle nait refondue)"))
    for cle, regle in seules.items():
        if cle not in fr:  # page anglaise sans page francaise : c'est elle qui porte la fiche
            fautes += regle()
    for cle, (rel, val) in lues.items():
        if cle in fr and fr[cle][1] != val:
            fautes.append((rel, "type, refonte ou conception differents de la page francaise %s : %r != %r" % (fr[cle][0], val, fr[cle][1])))
    return fautes


def front_matter(texte: str) -> str:
    if not texte.startswith("---"):
        return ""
    fin = texte.find("\n---", 3)
    return texte[3:fin] if fin > 0 else ""


def jeux(fm: str) -> list[str]:
    m = re.search(r"^donnees:\s*\[([^\]]*)\]", fm, re.M)
    return [j.strip().strip("'\"") for j in m.group(1).split(",") if j.strip()] if m else []


def vignettes_index() -> int:
    """Toute page qui déclare ressource.bloc porte une vignette d'index (auteur, 02/11/2026)."""
    vues, fautes = 0, []
    for p in sorted(CONTENT.rglob("*.md")):
        fm = front_matter(p.read_text(encoding="utf-8"))
        r = bloc_ressource(fm) or {}
        if not r.get("bloc") or re.search(r"^draft:\s*true\s*$", fm, re.M):
            continue
        vues += 1
        og = re.search(r"^og_image:\s*[\"']?([^\"'\s]+)", fm, re.M)
        vig = og.group(1).replace("og-", "vig-", 1) if og else ""
        if not vig or vig == og.group(1) or not (STATIC / vig).is_file():
            fautes.append("%s : vignette d'index absente (%s)" % (p.relative_to(ROOT).as_posix(), vig or "pas de og_image"))
    for x in fautes:
        print("  " + x)
    print("Vignettes d'index : %d/%d ressource(s) pourvue(s)." % (vues - len(fautes), vues))
    return 1 if fautes else 0


def main() -> int:
    vues, conformes, brouillons, fautes = 0, 0, 0, []
    for p in sorted(CONTENT.rglob("*.md")):
        texte = p.read_text(encoding="utf-8")
        fm = front_matter(texte)
        if not re.search(r"^donnees:", fm, re.M):
            continue
        vues += 1
        rel = p.relative_to(ROOT).as_posix()
        if re.search(r"^draft:\s*true\s*$", fm, re.M):
            brouillons += 1
            continue
        corps = texte[len(fm) + 6:]
        f = []
        og = re.search(r"^og_image:\s*[\"']?([^\"'\s]+)", fm, re.M)
        if not og:
            f.append("pas de carte de partage propre (og_image)")
        else:
            vig = og.group(1).replace("og-", "vig-", 1)
            if vig == og.group(1):
                f.append("og_image %s : nom sans 'og-', vignette d'index non derivable" % og.group(1))
            elif not (STATIC / vig).is_file():
                f.append("vignette d'index static/%s absente (le generateur de la carte doit la produire)" % vig)
        if not re.search(r"^ressource:", fm, re.M):
            f.append("page de donnees sans bloc ressource: (type et niveau non declares : regles 8 a 11)")
        if 'class="resultat-phrase"' not in corps:
            f.append("pas de 'resultat en une phrase' (div.resultat-phrase)")
        if "{{< reutiliser " not in corps:
            f.append("pas de bloc 'Reutiliser cette page'")
        if not (re.search(r"^dataset:", fm, re.M) or re.search(r"^dataset_dette:\s*true", fm, re.M)):
            f.append("pas de balisage Dataset (dataset: ou dataset_dette: true)")
        for j in jeux(fm):
            for ext in ("json", "csv"):
                if not (STATIC / ("%s.%s" % (j, ext))).is_file():
                    f.append("jeu %s : static/%s.%s absent" % (j, j, ext))
        for m in re.finditer(r"\{\{< appel-livre [^>]*>\}\}", corps):
            if 'avis="non"' not in m.group(0):
                f.append("appel-livre sans avis=\"non\" (note Amazon sur une ressource)")
        if f:
            fautes.append((rel, f))
        else:
            conformes += 1
    assert vues == conformes + len(fautes) + brouillons, "conservation rompue"
    for rel, f in fautes:
        for x in f:
            print("  ECART  %s : %s" % (rel, x))
    classe = classification()
    for rel, x in classe:
        print("  ECART  %s : %s" % (rel, x))
    if classe:
        print("Classification des ressources : %d ecart(s) (regles 8 a 12 de l'en-tete)." % len(classe))
    else:
        print("Classification des ressources : type et niveau declares partout ; toutes les pages de donnees refondues ; "
              "fiches de conception completes (regle 12).")
    if fautes or classe:
        print("Modele des ressources : %d page(s) en ecart sur %d (brouillons exemptes : %d)." % (len(fautes), vues, brouillons))
        print("  -> voir CLAUDE.md du site, section Modele d'une ressource de donnees.")
        return 1
    print("Modele des ressources : %d/%d page(s) de donnees conformes (brouillons exemptes : %d). OK" % (conformes, vues, brouillons))
    return 0


if __name__ == "__main__":
    sys.exit(main() or vignettes_index())
