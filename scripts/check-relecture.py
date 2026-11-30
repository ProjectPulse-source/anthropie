"""check-relecture.py -- le texte servi des pages refondues est-il celui qui a été relu ?

    python scripts/check-relecture.py [public]                      contrôle (CI : hugo.yml)
    python scripts/check-relecture.py [public] --strict             idem, sortie 2 si une phrase de forme nouvelle
    python scripts/check-relecture.py [public] --instantane [URL]   après une relecture : refait l'instantané
                                                                    (de la page URL, ou de toutes les pages refondues)
    python scripts/check-relecture.py [public] --instantane-commune "PHRASE"
                                                                    après la relecture d'une tournure commune à plusieurs
                                                                    pages : l'atteste dans l'instantané de chacune
    python scripts/check-relecture.py [public] --json sortie.json   phrases à relire, pour les issues de hugo.yml
    python scripts/check-relecture.py [public] --temoin             témoin positif

Industrialisation des ressources (arbitrage OPTIMUM-26 du 2026-10-11, chantier 4 ; décision de l'auteur : une phrase
changée ouvre une issue, sans bloquer la mise à jour -- les gardes de prose des générateurs bloquent déjà les phrases
devenues FAUSSES, la relecture rattrape les phrases devenues MALADROITES).

L'instantané docs/relectures/<page>.txt garde, phrase par phrase, le texte servi tel qu'il a été relu (même
extraction que check-rendu-ressources.py : scripts/ressources_build.py). Le contrôle liste les phrases du build qui
n'y sont pas, et les classe (décision de l'auteur du 30/11/2026, étape 2 du plan d'autopilote) :
- VALEUR OU DATE SEULE : même tournure (squelette : typographie neutralisée, chiffres et noms de mois masqués) qu'une
  phrase relue. Non signalée : la tournure a été lue, le nombre est tenu par les gardes du générateur. Comptée.
- STATUT PRÉVALIDÉ (étape 3) : sur les seules pages du projet de loi de finances (entrée `plf-2027-etat` du registre
  de péremption), même tournure qu'une phrase relue, un statut du vocabulaire fermé du générateur remplacé par un autre
  (STATUT, SEN_COURT, ART_N…, lus dans update_dette_collectivites.py et relus au relevé des tournures). Comptée.
- FORME NOUVELLE : à relire. Propre à une page : issue « Relecture ciblée : <page> ». Même tournure sur plusieurs
  pages (gabarit, composant commun) : UNE issue « Relecture ciblée (commune) : <phrase> », qui se relit une fois et
  s'atteste partout par --instantane-commune.
- BLOQUANT (sortie 1) : une page refondue (`ressource.refonte`) sans instantané -- « refondue » veut dire « relue »,
  et la date de l'instantané doit être celle de `ressource.refonte` ou postérieure -- ou un instantané dont le contenu
  ne rend plus l'empreinte de son en-tête (retouché sans relecture).
Les pages non refondues n'ont pas d'instantané : leur relecture vient à leur phase B.

En-tête d'un instantané : « relu le <date> ; texte servi de <url> ; empreinte <16 hex> (<n> phrases) ». L'empreinte
(SHA-256 des phrases relues) remplace depuis le 30/11/2026 la référence au commit du build, que les réécritures
d'historique rendaient fausse ; un en-tête de l'ancien format est accepté et compté, jusqu'à la relecture suivante.

Le texte servi comprend, depuis le 27/11/2026 (décision de l'auteur), les alt, les title et les textes des figures
SVG servies (ressources_build.hors_prose) ; les éléments de figure sans lettre sont écartés et comptés.
Témoin (--temoin) : une valeur changée dans la prose doit PASSER (valeur seule) ; un mot ajouté à la prose, un alt, un
title, le texte d'une figure doivent SORTIR ; un statut remplacé par un autre du vocabulaire doit passer, un mot hors
vocabulaire et la même substitution hors périmètre doivent sortir ; un instantané retouché doit perdre son empreinte ;
une tournure nouvelle commune à deux pages doit former un seul groupe.
Condition de mort : aucune -- permanent, réexaminé à la revue annuelle (R2).
Sortie console ASCII pur.
"""
from __future__ import annotations

import ast
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ressources_build as rb  # noqa: E402

DOSSIER = rb.ROOT / "docs" / "relectures"
MOIS = (r"janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre|"
        r"January|February|March|April|May|June|July|August|September|October|November|December")


def nom(p: dict) -> Path:
    return DOSSIER / (p["url"].strip("/").replace("/", "__") + ".txt")


def empreinte(phrases: list[str]) -> str:
    return hashlib.sha256("\n".join(phrases).encode("utf-8")).hexdigest()[:16]


def lire(f: Path) -> tuple[str | None, list[str], str]:
    """(date de relecture, phrases relues, état de l'empreinte : « ok », « ancien format » ou « alteree »)."""
    lignes = f.read_text(encoding="utf-8").splitlines()
    m = re.search(r"relu le (\d{4}-\d{2}-\d{2})", lignes[0]) if lignes else None
    relues = [l for l in lignes if l and not l.startswith("# ")]
    e = re.search(r"empreinte ([0-9a-f]{16})", lignes[0]) if lignes else None
    etat = "ancien format" if not e else ("ok" if e.group(1) == empreinte(relues) else "alteree")
    return (m.group(1) if m else None), relues, etat


def corps(f: Path) -> list[str]:
    """Lignes sous l'en-tête : les phrases relues, et les notes « # » de traçabilité, que le contrôle ignore."""
    return f.read_text(encoding="utf-8").splitlines()[1:]


def ecrire(f: Path, quand: str, url: str, lignes: list[str]) -> None:
    """En-tête à empreinte, puis les lignes telles quelles ; l'empreinte porte sur ce que lire() retient."""
    phrases = [l for l in lignes if l and not l.startswith("# ")]
    tete = "# relu le %s ; texte servi de %s ; empreinte %s (%d phrases) ; une phrase par ligne (scripts/check-relecture.py)" % (
        quand, url, empreinte(phrases), len(phrases))
    f.write_text(tete + "\n" + "\n".join(lignes) + "\n", encoding="utf-8", newline="\n")


def sans_typo(s: str) -> str:
    """Ce que scripts/typo_build.py pose (insécables, apostrophes, guillemets) n'est pas une phrase changée."""
    s = s.replace(chr(0xa0), " ").replace(chr(0x202f), " ").replace("’", "'").replace("−", "-")
    s = re.sub(" ?[«»“”" + chr(34) + "] ?", "|", s)
    return re.sub(" +(?=[;:!?%])", "", s)


def squelette(s: str) -> str:
    """Tournure d'une phrase : typographie neutralisée, noms de mois et nombres masqués. Deux phrases de même squelette
    ne diffèrent que par une valeur ou une date (règle du relevé du 29/11/2026, classer_relectures.py)."""
    p = re.sub(MOIS, "MOIS", sans_typo(s))
    p = re.sub(r"\d[\d\s.,]*\d|\d", "N", p)
    return " ".join(p.split())


# Statuts prévalidés (étape 3, 30/11/2026) : sur les seules pages du projet de loi de finances (entrée `plf-2027-etat`
# du registre data/sources_maj.json), un statut remplacé par un autre du même vocabulaire fermé du générateur
# (« supprimé en séance », « a adopté l'article N modifié »…), lus une fois au relevé des tournures, ne rouvre pas la
# relecture. Le vocabulaire est lu dans le code du générateur (source unique) ; hors de ces pages, rien n'est toléré.
VOCABULAIRES = ("STATUT", "STATUT_COURT", "SEN_ETAT", "SEN_COURT", "VERBE_SENAT", "ART_SEANCE", "ART_N", "L_PRONOM",
                "QUE_SENAT", "SORT_TXT")


def statuts_plf() -> tuple[set, re.Pattern | None]:
    """(pages du projet de loi de finances, motif des statuts prévalidés) ; (set(), None) si l'un manque."""
    try:
        reg = json.loads((rb.ROOT / "data" / "sources_maj.json").read_text(encoding="utf-8"))
        pages = set(next(s for s in reg["sources"] if s["id"] == "plf-2027-etat")["pages"])
        src = (rb.ROOT / "scripts" / "update_dette_collectivites.py").read_text(encoding="utf-8")
    except (OSError, StopIteration, KeyError, ValueError):
        return set(), None
    expr = set()
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and len(n.targets) == 1 and getattr(n.targets[0], "id", None) in VOCABULAIRES:
            for paire in ast.literal_eval(n.value).values():
                expr.update(paire)
    motifs = [r"(?<!\w)" + re.escape(squelette(e.replace("%d", "1"))).replace("%s", ".+?") + r"(?!\w)"
              for e in sorted(expr, key=len, reverse=True)]
    return pages, (re.compile("|".join(motifs)) if motifs else None)


def changees(servies: list[str], relues: list[str], statuts: re.Pattern | None = None
             ) -> tuple[list[str], list[str], list[str]]:
    """Phrases servies absentes de la relecture : (forme nouvelle, valeur ou date seule, statut prévalidé changé).
    `statuts` : motif des statuts prévalidés, pour les seules pages du projet de loi de finances."""
    reste = Counter(sans_typo(r) for r in relues)
    absentes = []
    for s in servies:
        c = sans_typo(s)
        if reste[c] > 0:
            reste[c] -= 1
        else:
            absentes.append(s)
    tournures = {squelette(r) for r in relues}
    valeurs = [s for s in absentes if squelette(s) in tournures]
    reste_ = [s for s in absentes if squelette(s) not in tournures]
    if statuts is None:
        return reste_, valeurs, []
    st = {statuts.sub("STATUT", squelette(r)) for r in relues}
    return ([s for s in reste_ if statuts.sub("STATUT", squelette(s)) not in st], valeurs,
            [s for s in reste_ if statuts.sub("STATUT", squelette(s)) in st])


def regrouper(ecarts: list[tuple[str, str, list[str]]]) -> tuple[list, list]:
    """Une tournure nouvelle présente sur au moins deux pages est une cause commune : un seul groupe. Rend (pages avec
    leurs seules phrases propres, groupes communs {exemple, phrases, pages})."""
    vues: dict[str, set] = {}
    for url, _q, ch in ecarts:
        for s in ch:
            vues.setdefault(squelette(s), set()).add(url)
    communs = {k for k, u in vues.items() if len(u) >= 2}
    pages = [(url, q, [s for s in ch if squelette(s) not in communs]) for url, q, ch in ecarts]
    groupes = []
    for k in sorted(communs):
        variantes = sorted({s for _u, _q, ch in ecarts for s in ch if squelette(s) == k})
        groupes.append({"exemple": variantes[0], "phrases": variantes, "pages": sorted(vues[k])})
    return [x for x in pages if x[2]], groupes


def ascii_(s: str) -> str:
    return s.encode("ascii", "backslashreplace").decode("ascii")


def instantane(build: Path, cible: str | None) -> int:
    DOSSIER.mkdir(parents=True, exist_ok=True)
    n = 0
    pages = rb.pages(build)
    if cible:   # la correspondance la plus longue seule : « /x/ » est aussi la fin de « /en/x/ »
        c = cible.replace("\\", "/").rstrip("/")
        ok = [p for p in pages if p["refonte"] and c.endswith(p["url"].rstrip("/"))]
        pages = sorted(ok, key=lambda p: len(p["url"]))[-1:] if ok else []
    for p in pages:
        # cible comparée par la fin : Git Bash réécrit « /page/ » en « C:/Program Files/Git/page/ » (11/10/2026 : l'adresse
        # n'était plus reconnue et TOUTES les pages refondues étaient refaites, en silence)
        if not p["refonte"] or (cible and not cible.replace("\\", "/").rstrip("/").endswith(p["url"].rstrip("/"))):
            continue
        ph = rb.phrases(rb.texte(p["fichier"].read_text(encoding="utf-8"), build))
        ecrire(nom(p), date.today().isoformat(), p["url"], ph)
        n += 1
        print("  instantane  %s : %d phrase(s)" % (p["url"], len(ph)))
    if cible and not n:
        print("ECHEC : %s n'est pas une page refondue du build" % cible)
        return 1
    print("Relecture : %d instantane(s) ecrit(s) dans docs/relectures/." % n)
    return 0


def instantane_commune(build: Path, phrase: str) -> int:
    """Relecture mutualisée (décision n° 6 du 30/11/2026) : la tournure de PHRASE, lue une fois, entre dans l'instantané
    de chaque page refondue qui la sert sous une forme nouvelle. Le reste de chaque page n'est pas touché, ni la date de
    sa relecture ; l'empreinte est recalculée."""
    cible, n = squelette(phrase), 0
    pages_plf, motif = statuts_plf()
    for p in rb.pages(build):
        if not p["refonte"] or not nom(p).is_file():
            continue
        quand, relues, _e = lire(nom(p))
        nouvelles, _v, _s = changees(rb.phrases(rb.texte(p["fichier"].read_text(encoding="utf-8"), build)), relues,
                                     motif if p["url"] in pages_plf else None)
        ajout = [s for s in nouvelles if squelette(s) == cible]
        if ajout:
            ecrire(nom(p), quand, p["url"], corps(nom(p)) + ajout)
            n += 1
            print("  commune     %s : %d phrase(s) attestee(s)" % (p["url"], len(ajout)))
    print("Relecture commune : tournure attestee dans %d instantane(s)." % n)
    return 0 if n else 1


def controler(build: Path) -> tuple[list, list, list, dict]:
    manquants, ecarts, ecartes = [], [], [0, 0]   # ecartes : [elements de figure ecartes faute de lettre, retenus]
    compte = {"valeurs": 0, "statuts": 0, "ancien format": 0}
    pages_plf, motif = statuts_plf()
    for p in rb.pages(build):
        if not p["refonte"]:
            continue
        f = nom(p)
        if not f.is_file():
            manquants.append((p, "aucun instantane relu (%s)" % f.relative_to(rb.ROOT).as_posix()))
            continue
        quand, relues, etat = lire(f)
        if not quand or quand < p["refonte"]:
            manquants.append((p, "instantane du %s anterieur a la refonte du %s" % (quand, p["refonte"])))
            continue
        if etat == "alteree":
            manquants.append((p, "instantane retouche : son contenu ne rend plus l'empreinte de son en-tete"))
            continue
        compte["ancien format"] += etat == "ancien format"
        h = p["fichier"].read_text(encoding="utf-8")
        hp, e = rb.hors_prose(h, build)
        ecartes[0] += e
        ecartes[1] += len(hp)
        nouvelles, valeurs, statuts = changees(rb.phrases(rb.texte(h, build)), relues, motif if p["url"] in pages_plf else None)
        compte["valeurs"] += len(valeurs)
        compte["statuts"] += len(statuts)
        if nouvelles:
            ecarts.append((p["url"], quand, nouvelles))
    return manquants, ecarts, ecartes, compte


def temoin(build: Path) -> int:
    """Mutations : une valeur de la prose doit passer ; un mot de la prose, un alt, un title, le texte d'une figure
    (copie des SVG du build) doivent sortir ; un instantané retouché doit perdre son empreinte ; une tournure nouvelle
    commune à deux pages doit former un seul groupe."""
    import shutil
    import tempfile

    def a(x: dict, motif: str) -> bool:
        return bool(re.search(motif, rb.main_html(x["fichier"].read_text(encoding="utf-8"))))
    p = next(x for x in rb.pages(build) if x["refonte"] and nom(x).is_file()
             and a(x, r"<img\b[^>]*?\salt=") and a(x, r"\stitle=") and a(x, r"\.svg"))
    h = p["fichier"].read_text(encoding="utf-8")
    _q, relues, _e = lire(nom(p))
    m = re.search(r"(?<=>)([^<>]*?\D)(\d+,\d)([^<>]*?)(?=<)", rb.main_html(h))
    mutes = [("prose, mot", h.replace(m.group(0), m.group(1) + m.group(2) + " TEMOINMOT" + m.group(3), 1), "TEMOINMOT", build),
             ("alt", re.sub(r"(<img\b[^>]*?\salt=\"?)", r"\1TEMOINALT ", h, count=1), "TEMOINALT", build),
             # une infobulle posée dans le <main>, hors de toute navigation (celles de l'en-tête ne sont pas lues)
             ("title", re.sub(r"(<main\b[^>]*>)", r'\1<span title="TEMOINTITLE">x</span>', h, count=1), "TEMOINTITLE", build)]
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        svg = re.search(r"<(?:img|source)\b[^>]*?\s(?:src|srcset)=\"?(/img/[^\"\s>]+?\.svg)", rb.main_html(h))
        racine = Path(tmp)
        shutil.copytree(build / "img", racine / "img")
        f = racine / svg.group(1).lstrip("/")
        f.write_text(re.sub(r"(<text\b[^>]*>)", r"\1TEMOINFIGURE ", f.read_text(encoding="utf-8"), count=1),
                     encoding="utf-8")
        mutes.append(("figure", h, "TEMOINFIGURE", racine))
        for quoi, hm, marque, rac in mutes:
            nouvelles, _v, _s = changees(rb.phrases(rb.texte(hm, rac)), relues)
            vu = any(marque in s for s in nouvelles)
            ok = ok and vu
            print("Temoin %s (%s, \"%s\") : %s." % (quoi, p["url"], marque, "phrase detectee" if vu else "PHRASE NON DETECTEE"))
        # Valeur seule : 99,9 a la place du nombre, rien d'autre -> la phrase doit passer (tournure relue).
        hv = h.replace(m.group(0), m.group(1) + "99,9" + m.group(3), 1)
        nouvelles, valeurs, _s = changees(rb.phrases(rb.texte(hv, build)), relues)
        passe = any("99,9" in s for s in valeurs) and not any("99,9" in s for s in nouvelles)
        ok = ok and passe
        print("Temoin prose, valeur seule (%s, \"99,9\") : %s." % (p["url"], "tolere" if passe else "NON TOLERE"))
        # Statut prévalidé (étape 3), avec le vocabulaire réel du générateur : une tournure relue avec un statut, servie
        # avec un AUTRE statut du même vocabulaire, passe ; un mot hors vocabulaire sort ; hors périmètre, tout sort.
        pages_plf, motif = statuts_plf()
        if motif is None or "/budget-2027-votre-commune/" not in pages_plf:
            ok = False
            print("Temoin statut : vocabulaire du generateur ou pages du projet de loi INTROUVABLES.")
        else:
            rq = ["Au Sénat, art. 37 supprimé par le Sénat le 28 novembre 2026.", "Le Sénat l'a supprimé le 28 novembre 2026."]
            for quoi, servie, statuts_, attendu in (
                    ("statut du vocabulaire", "Au Sénat, art. 37 adopté modifié par le Sénat le 2 décembre 2026.", motif, "tolere"),
                    ("statut du vocabulaire", "Le Sénat l'a adopté en le modifiant le 2 décembre 2026.", motif, "tolere"),
                    ("statut hors vocabulaire", "Au Sénat, art. 37 TEMOINSTATUT par le Sénat le 2 décembre 2026.", motif, "signale"),
                    ("hors perimetre", "Au Sénat, art. 37 adopté modifié par le Sénat le 2 décembre 2026.", None, "signale")):
                n_, _v, s_ = changees([servie], rq, statuts_)
                vu = "tolere" if s_ and not n_ else ("signale" if n_ else "absent")
                ok = ok and vu == attendu
                print("Temoin %s (\"%s\") : %s%s." % (quoi, servie[:58], vu, "" if vu == attendu else " (ATTENDU : %s)" % attendu))
        # Empreinte : un instantané dont on retouche une phrase n'est plus reconnu.
        g = Path(tmp) / "instantane.txt"
        ecrire(g, "2026-11-30", p["url"], relues)
        sain = lire(g)[2] == "ok"
        g.write_text(g.read_text(encoding="utf-8").replace(relues[1], relues[1] + " TEMOINRETOUCHE", 1), encoding="utf-8")
        vu = sain and lire(g)[2] == "alteree"
        ok = ok and vu
        print("Temoin empreinte (instantane retouche) : %s." % ("retouche vue" if vu else "RETOUCHE NON VUE"))
    # Regroupement : la meme tournure nouvelle sur deux pages, a une date pres -> un groupe ; une phrase propre reste a sa page.
    pg, grp = regrouper([("/a/", "2026-11-30", ["Source : registre au 3 mai 2026, gabarit TEMOINGABARIT.", "Phrase propre A."]),
                         ("/b/", "2026-11-30", ["Source : registre au 4 juin 2026, gabarit TEMOINGABARIT."])])
    vu = len(grp) == 1 and grp[0]["pages"] == ["/a/", "/b/"] and pg == [("/a/", "2026-11-30", ["Phrase propre A."])]
    ok = ok and vu
    print("Temoin regroupement (tournure commune a deux pages) : %s." % ("un groupe" if vu else "GROUPE NON FORME"))
    return 0 if ok else 1


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    build = Path(args[0] if args else "public")
    if not build.is_dir():
        print("ECHEC : build introuvable (%s)" % build)
        return 1
    if "--temoin" in sys.argv:
        return temoin(build)
    if "--instantane-commune" in sys.argv:
        i = sys.argv.index("--instantane-commune")
        return instantane_commune(build, sys.argv[i + 1])
    if "--instantane" in sys.argv:
        i = sys.argv.index("--instantane")
        cible = sys.argv[i + 1] if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--") else None
        return instantane(build, cible)
    manquants, ecarts, ecartes, compte = controler(build)
    pages, groupes = regrouper(ecarts)
    for p, raison in manquants:
        print("  ECART  %s : %s" % (p["url"], raison))
    for url, quand, ch in pages:
        print("  relecture ciblee  %s : %d phrase(s) de forme nouvelle depuis la relecture du %s" % (url, len(ch), quand))
        for s in ch:
            print("      " + ascii_(s[:200]))
    for g in groupes:
        print("  relecture commune  %d page(s), %d variante(s) : %s" % (len(g["pages"]), len(g["phrases"]), ascii_(g["exemple"][:160])))
        print("      " + ", ".join(g["pages"]))
    if "--json" in sys.argv:
        sortie = sys.argv[sys.argv.index("--json") + 1]
        Path(sortie).write_text(json.dumps({"pages": [dict(url=u, relu_le=q, phrases=ch) for u, q, ch in pages],
                                            "communes": groupes, "valeurs": compte["valeurs"],
                                            "statuts": compte["statuts"]}, ensure_ascii=False), encoding="utf-8")
    print("Relecture attestee : %d page(s) refondue(s) sans instantane valable, %d avec phrase(s) de forme nouvelle, "
          "%d tournure(s) commune(s) ; non signalees : %d phrase(s) de valeur ou de date seule, %d de statut prevalide "
          "(tournure relue)." % (len(manquants), len(pages), len(groupes), compte["valeurs"], compte["statuts"]))
    print("Hors prose (alt, title, figures) : %d ligne(s) lue(s) ; %d element(s) de figure ecarte(s) faute de lettre "
          "(valeurs, annees, graduations : exactitude tenue par les gardes et le controle des figures). Instantanes "
          "a l'ancien en-tete (sans empreinte) : %d." % (ecartes[1], ecartes[0], compte["ancien format"]))
    if manquants:
        return 1
    return 2 if ((pages or groupes) and "--strict" in sys.argv) else 0


if __name__ == "__main__":
    sys.exit(main())
