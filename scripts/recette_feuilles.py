"""Recette de la règle « Surface : la feuille blanche » (auteur, 17-18/12/2026 ; CLAUDE.md du site), FR et EN, 320 à 1 600 px.

    python scripts/recette_feuilles.py <build>|--servi page=<nom> [captures=<dossier>] [larg=390,1440]

<build> : site construit comme la CI (hugo --minify -d <build>, puis scripts/typo_build.py <build>). Le HTML construit
appelle ses ressources à l'adresse de production : toute requête vers https://stephane-lalut.com/ est servie depuis le
build (interception du navigateur), rien ne part sur le réseau pour ce domaine.

Pour chaque langue et largeur : débordement de la page ; nombre de feuilles attendu ; fond blanc et ombre de chaque
feuille ; ni bord gauche ni partie texte teintée ; aucun élément qui franchit le bord extérieur de sa feuille ;
chevauchement de deux feuilles ; même hauteur pour les feuilles d'une même rangée ; options par page (couverture de la
une la plus grande, colonnes qui finissent ensemble, absence du voile blanc du fond).

Témoin, OBLIGATOIRE avant publication : `--servi` mesure le site en ligne ; tant que la nouvelle version n'est pas
publiée, il doit trouver des défauts (feuilles absentes), sinon la recette ne regarde pas ce qui change. Après
publication, `--servi` doit passer à 0 : c'est l'attestation de la version servie.

Une page neuve sous la règle s'ajoute à PAGES : chemins FR et EN, sélecteur des feuilles, nombre attendu (None : relevé
au build), bloc capturé. Sortie 1 si un défaut est trouvé.
Origine : D:\\PRO\\06_PROMOTION\\_ARCHIVE\\MAQUETTES_ACCUEIL_FOND_BLANC_2026-12-17\\ (maquettes, captures, arbitrages page par page).
"""
import mimetypes, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

LARGEURS = [320, 390, 768, 1024, 1100, 1280, 1440, 1600]
PAGES = {"accueil": {"chemins": (("fr", "/"), ("en", "/en/")), "sel": ".acc-porte", "n": 3, "bloc": ".acc-fp"},
         "publications": {"chemins": (("fr", "/publications/"), ("en", "/en/publications/")),
                          "sel": ".pubs-princ, .pubs-sec, .pubs-rang", "n": 7, "bloc": ".pubs-une"},
         "livres": {"chemins": (("fr", "/livres/"), ("en", "/en/livres/")), "sel": ".livre-porte__livre, .livre-porte--une .livre-preuve",
                    # page anglaise : ANTHROPY à la une depuis le 18/12 (« In journals », « Online ») ; avant, 2 feuilles
                    "n": {"fr": 3, "en": 3}, "bloc": ".livres-une"},  # fin commune retirée le 18/12 : preuves à leur hauteur
         # À propos (18/12) : six textes choisis, six livres, le registre des working papers
         "apropos": {"chemins": (("fr", "/a-propos/"), ("en", "/en/a-propos/")),
                     "sel": ".textes-choisis__carte, .wall-tile, main .awp-registre", "n": 13, "bloc": ".home-section"},
         # Ressources (18/12) : trois entrées, toutes les cartes à vignette, les encarts (hors « à venir ») ; nombre relevé au build
         "ressources": {"chemins": (("fr", "/ressources/"), ("en", "/en/resources/")),
                        "sel": ".ressources-parcours__entree, .ressources-index__entree--vignette, .ressources-index__encart:not(.ressources-index__encart--avenir)",
                        "n": None, "bloc": ".ressources-parcours"},
         # Série AWP (18/12) : une feuille par working paper (9), maquette A retenue par l'auteur
         "awp": {"chemins": (("fr", "/serie-awp/"), ("en", "/en/serie-awp/")), "sel": ".awp-entree", "n": 9, "bloc": ".awp-arc"},
         # Anthropie (18/12) : une feuille par rang (sections, objections) et la figure de la boucle ; nombre relevé au build
         "anthropie": {"chemins": (("fr", "/quest-ce-que-lanthropie/"), ("en", "/en/quest-ce-que-lanthropie/")),
                       "sel": ".dz > .dz-rang, .dz > .dz-boucle", "n": None, "bloc": ".dz-ouv"},
         # Contact (18/12) : le formulaire sur une feuille
         "contact": {"chemins": (("fr", "/contact/"), ("en", "/en/contact/")), "sel": ".contact-form", "n": 1, "bloc": ".contact-form",
                     "sans_voile": True},  # 18/12 : le voile blanc du fond retiré sur cette page (seul le formulaire est blanc)
         # Glossaire (18/12) : une feuille par entrée (22 en FR et en EN) ; la carte du vocabulaire garde son fond
         "glossaire": {"chemins": (("fr", "/glossaire/"), ("en", "/en/glossaire/")), "sel": ".glossaire-entry", "n": 22,
                       "bloc": ".glossaire-carte"}}
def pages_ressources() -> tuple:
    """Pages de ressources à feuilles par section (18/12/2026) : celles qui prennent la grille, comme le calcule
    layouts/_default/list.html (ressource.bloc hors escales et citation-a-l-autre, ni extrait ni colonne_lecture), FR
    et EN, lues dans content/ : la recette suit d'elle-même toute page neuve d'un bloc."""
    import yaml
    racine = Path(__file__).resolve().parent.parent / "content"
    out = []
    for f in sorted(racine.rglob("_index*.md")):
        t = f.read_text(encoding="utf-8")
        if not t.startswith("---"):
            continue
        fm = yaml.safe_load(t.split("---", 2)[1]) or {}
        bloc = (fm.get("ressource") or {}).get("bloc")
        if not bloc or bloc in ("escales", "citation-a-l-autre") or fm.get("extrait") or fm.get("colonne_lecture"):
            continue
        lg = "en" if f.name.endswith(".en.md") else "fr"
        rel = f.parent.relative_to(racine).as_posix()
        if (racine.parent / "layouts" / rel.split("/")[0] / "list.html").exists():
            continue  # gabarit propre (ex. /quest-ce-que-lanthropie/, feuilles par rang : page « anthropie »)
        out.append((lg, fm.get("url") or (f"/en/{rel}/" if lg == "en" else f"/{rel}/")))
    return tuple(out)


def fiches_livres() -> tuple:
    """Fiches des livres (18/12/2026) : content/livres/<slug>.md et <slug>.en.md, adresse lue (url:) ou déduite."""
    import yaml
    racine = Path(__file__).resolve().parent.parent / "content" / "livres"
    out = []
    for f in sorted(racine.glob("*.md")):
        if f.name.startswith("_index"):
            continue
        fm = yaml.safe_load(f.read_text(encoding="utf-8").split("---", 2)[1]) or {}
        lg = "en" if f.name.endswith(".en.md") else "fr"
        slug = f.name.split(".")[0]
        out.append((lg, fm.get("url") or (f"/en/livres/{slug}/" if lg == "en" else f"/livres/{slug}/")))
    return tuple(out)


PAGES["fiches-livres"] = {"chemins": "fiches", "n": None, "bloc": ".book-single__main",
                          "sel": ".feuille-section, .book-single__main :is(.book-voix, .book-faq, a.book-carte, .book-others__item)"}
PAGES["working-papers"] = {"chemins": tuple((lg, f"{'/en' if lg == 'en' else ''}/awp/awp-{n:02d}/") for n in range(1, 10) for lg in ("fr", "en")),
                            "n": None, "bloc": ".awp-article__main",
                            "sel": ".awp-article :is(.feuille-section, .awp-article__abstract, .awp-article__biblio, .how-to-cite, .related-awp, .awp-in-press), .awp-article__main > .faq-section"}
PAGES["ressources-offertes"] = {"chemins": "offertes", "n": None, "bloc": ".home-section.ressources",
                                 "sel": ".home-section.ressources :is(.ro-fiche, .ro-voix__carte, .ro-etapes ol > li, .ressources-why, .ressources-transmit__inner, .ressources-legal__block, .ro-chemins)"}
# « Lire en français » (18/12) : pages pays ; deux étapes et six cartes par page (styles communs avec l'offre culturelle,
# sous .oc ; recette propre ci-dessous)
PAGES["lire-en-francais"] = {"chemins": "pays", "n": 8, "bloc": ".oc-grille",
                             "sel": ".oc--pays :is(.oc-etapes li, .oc-livre--carte)"}
# Offre culturelle (18/12) : compteur, invitation à partager, étapes, cartes, maillons, « Pour aller plus loin », « Bon à
# savoir » ; toutes les pages de content/offre-culturelle/ ; nombre relevé au build (variantes : magasin, essai, sobre…)
PAGES["offre-culturelle"] = {"chemins": "oc", "n": None, "bloc": ".oc-grille",
                             "sel": ".oc :is(.oc-compteur:not([hidden]), .oc-partage, .oc-etapes li, .oc-livre--carte, .oc-chaine__maillons li, .oc-plus, .oc-conditions)"}
PAGES["pages-ressources"] = {"chemins": None, "n": None, "bloc": ".grille-donnees",
                             "sel": ".feuille-section, .grille-donnees :is(.retenir, .appel-livre, .exemplaire, .reutiliser__carte, .reutiliser__bloc)"}

MESURE = """(sel) => {
  const P = [...document.querySelectorAll(sel)];
  const res = P.map(a => {
    const r = a.getBoundingClientRect(), cs = getComputedStyle(a);
    // « Sortir de la feuille » = franchir son bord extérieur (18/12 : une figure en pleine largeur s'étend volontairement sur
    // la marge intérieure, une couverture inclinée y empiète de 2 px ; ni l'une ni l'autre ne sort de la feuille).
    const g = r.left - 0.5, d = r.right + 0.5;
    let deb = 0;
    // Un élément rogné par un cadre défilant (tableau large dans son cadre) ne sort pas de la feuille : seul son cadre compte.
    const rogne = el => { for (let x = el.parentElement; x && x !== a; x = x.parentElement) if (getComputedStyle(x).overflowX !== 'visible') return true; return false; };
    for (const el of a.querySelectorAll('*')) { const e = el.getBoundingClientRect(); if (!e.width || rogne(el)) continue;
      deb = Math.max(deb, e.right - d, g - e.left); }
    return {id: a.id || a.className, cls: a.className, l: r.left, t: r.top, r: r.right, b: r.bottom, w: Math.round(r.width), h: Math.round(r.height),
            fond: cs.backgroundColor, ombre: cs.boxShadow !== 'none', debord: Math.round(deb),
            bord: (cs.borderLeftStyle !== 'none' && cs.borderLeftColor !== 'rgba(0, 0, 0, 0)') ? (parseFloat(cs.borderLeftWidth) || 0) : 0,  // une bordure transparente (cadre gardé à sa place) ne se voit pas
            texte_fond: (t => t ? getComputedStyle(t).backgroundColor : null)(a.querySelector('.ressources-index__texte'))};
  });
  const s = document.scrollingElement;
  // Règle 4 des pages vitrines : la couverture de la une reste la plus grande à toutes les largeurs.
  const cu = document.querySelector('.livre-porte--une .livre-porte__cover');
  const ca = [...document.querySelectorAll('.livres-portes .livre-porte__cover')].map(e => e.getBoundingClientRect().width);
  return {portes: res, page_debord: s.scrollWidth - s.clientWidth, h2_hors: document.querySelectorAll('.grille-donnees > h2, .book-single__main > h2, .awp-article__content > h2').length, voile: getComputedStyle(document.body, '::before').display,
          couv: cu ? {une: Math.round(cu.getBoundingClientRect().width), autres: Math.round(Math.max(0, ...ca))} : null};
}"""


BASE = "https://stephane-lalut.com"


def servir_local(build: Path):
    def h(route):
        chemin = route.request.url[len(BASE):].split("?")[0].split("#")[0].lstrip("/")
        f = build / chemin
        if f.is_dir() or not chemin:
            f = f / "index.html"
        if not f.is_file():
            return route.fulfill(status=404, body="")
        route.fulfill(status=200, body=f.read_bytes(), content_type=mimetypes.guess_type(str(f))[0] or "application/octet-stream")
    return h


def defauts(m, n_attendu: int, fin_commune: bool = False, sans_voile: bool = False) -> list:
    d = []
    if sans_voile and m.get("voile") not in (None, "none"):
        d.append("voile blanc du fond présent")
    if m.get("h2_hors"):
        d.append(f"{m['h2_hors']} titre(s) de section hors d'une feuille")  # pages de ressources : une feuille par section
    if m["page_debord"] > 0:
        d.append(f"page déborde de {m['page_debord']} px")
    P = m["portes"]
    if m.get("couv") and m["couv"]["une"] <= m["couv"]["autres"]:
        d.append(f"couverture de la une ({m['couv']['une']} px) pas plus grande que les autres ({m['couv']['autres']} px)")
    if n_attendu is not None and len(P) != n_attendu:
        d.append(f"{len(P)} feuilles au lieu de {n_attendu}")
    for p in P:
        if p["fond"] != "rgb(255, 255, 255)" or not p["ombre"]:
            d.append(f"{p['id']} : fond {p['fond']}, ombre {p['ombre']}")
        if p.get("bord", 0) > 0:
            d.append(f"{p['id']} : bord gauche de {p['bord']} px")
        if p.get("texte_fond") not in (None, "rgba(0, 0, 0, 0)", "rgb(255, 255, 255)"):
            d.append(f"{p['id']} : partie texte sur fond {p['texte_fond']}")
        if p["debord"] > 0:
            d.append(f"{p['id']} : un élément sort de la feuille de {p['debord']} px")
    for i, a in enumerate(P):
        for b in P[i + 1:]:
            if a["l"] < b["r"] - 1 and b["l"] < a["r"] - 1 and a["t"] < b["b"] - 1 and b["t"] < a["b"] - 1:
                d.append(f"{a['id']} et {b['id']} se chevauchent")
    rangees = {}
    for p in P:
        rangees.setdefault((round(p["t"]), p["cls"]), []).append(p["h"])
    for t, hs in rangees.items():
        if len(hs) > 1 and max(hs) - min(hs) > 1:
            d.append(f"hauteurs inégales sur une rangée : {hs}")
    # Livres : quand le livre et ses preuves sont côte à côte, les deux colonnes finissent ensemble.
    if fin_commune and len(P) > 1 and abs(P[0]["t"] - P[1]["t"]) < 1 and P[1]["l"] > P[0]["r"]:
        fin = max(p["b"] for p in P[1:])
        if abs(P[0]["b"] - fin) > 1:
            d.append(f"colonnes qui ne finissent pas ensemble : {round(P[0]['b'])} et {round(fin)}")
    return d


def main() -> int:
    servi = sys.argv[1] == "--servi"
    build = None if servi else Path(sys.argv[1])
    opts = dict(a.split("=", 1) for a in sys.argv[2:] if "=" in a)
    captures = Path(opts["captures"]) if "captures" in opts else None
    nom = opts.get("page")
    if nom not in PAGES:
        sys.exit(f"page=<nom> obligatoire, parmi : {', '.join(PAGES)}")
    cfg = dict(PAGES[nom])
    if cfg["chemins"] is None:
        cfg["chemins"] = pages_ressources()
    elif cfg["chemins"] == "fiches":
        cfg["chemins"] = fiches_livres()
    elif cfg["chemins"] == "offertes":  # l'index et une page par livre (content/ressources-offertes/)
        racine = Path(__file__).resolve().parent.parent / "content" / "ressources-offertes"
        cfg["chemins"] = (("fr", "/ressources-offertes/"),) + tuple(("fr", f"/ressources-offertes/{f.stem}/") for f in sorted(racine.glob("[a-z]*.md")))
    elif cfg["chemins"] == "pays":  # une page par pays (content/lire-en-francais/), sans l'index, qui n'est pas rendu
        racine = Path(__file__).resolve().parent.parent / "content" / "lire-en-francais"
        cfg["chemins"] = tuple(("fr", f"/lire-en-francais/{f.stem}/") for f in sorted(racine.glob("[a-z]*.md")))
    elif cfg["chemins"] == "oc":  # une page par partenaire (content/offre-culturelle/), sans l'index, qui n'est pas rendu
        racine = Path(__file__).resolve().parent.parent / "content" / "offre-culturelle"
        def adresse(f):  # `url:` du front matter quand la page en déclare une (/liseuse/, /offre-lecteurs/)
            m = re.search(r"^url:\s*\"?(/[^\"\s]+)", f.read_text(encoding="utf-8"), re.M)
            return m.group(1) if m else f"/offre-culturelle/{f.stem}/"
        cfg["chemins"] = tuple(("fr", adresse(f)) for f in sorted(racine.glob("[a-z]*.md")))
    largeurs = [int(x) for x in opts["larg"].split(",")] if "larg" in opts else LARGEURS
    n = 0
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for lg, chemin in cfg["chemins"]:
            for w in largeurs:
                p = b.new_page(viewport={"width": w, "height": 900 if w > 600 else 844})
                if build:
                    p.route(BASE + "/**", servir_local(build))
                    p.route(BASE, servir_local(build))
                p.goto(BASE + chemin); p.wait_for_load_state("networkidle"); p.evaluate("document.fonts.ready")
                m = p.evaluate(MESURE, cfg["sel"])
                n_att = cfg["n"][lg] if isinstance(cfg["n"], dict) else cfg["n"]
                d = defauts(m, n_att, cfg.get("fin_commune", False), cfg.get("sans_voile", False))
                n += len(d)
                larg = "/".join(str(x["w"]) for x in m["portes"]) + (f" couv {m['couv']['une']}>{m['couv']['autres']}" if m.get("couv") else "")
                print(f"{nom} {lg} {chemin} {w:>5} px  feuilles {larg:<30} {'OK' if not d else 'DÉFAUT : ' + ' ; '.join(d)}")
                if captures and w in (390, 1024, 1440):
                    captures.mkdir(parents=True, exist_ok=True)
                    p.screenshot(path=str(captures / f"recette_{nom}_{lg}_{w}_ecran.png"))
                    p.query_selector(cfg["bloc"]).screenshot(path=str(captures / f"recette_{nom}_{lg}_{w}_bloc.png"))
                p.close()
        b.close()
    print(f"{n} défaut(s)")
    return 1 if n else 0


if __name__ == "__main__":
    sys.exit(main())
