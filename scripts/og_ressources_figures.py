#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Images des pages de texte de /ressources/ qui ne sont ni des escales ni des pages « Idées et méthode » : une logique
de présentation par ce que la page établit (arbitrage définitif de l'auteur du 11/12/2026, pièce archivée
D:\\PRO\\06_PROMOTION\\MAQUETTES_IMAGES_ESCALES_2026-12-11\\_PIECES_RECUES\\ARBITRAGE_FINAL_LOGIQUES_RESSOURCES_2026-12-11.pdf ;
arbitrage point par point : D:\\PRO\\.claude\\external-audits\\ARBITRATIONS\\ENTRANTE_2026-12-11_LOGIQUES_RESSOURCES_arbitrage.md).

Manifeste : data/ressources_figures.yaml (logique, bloc, libellés par langue, fragments joints, preuves). Pour chaque page
et chaque langue où elle existe, sous le nom de son `og_image` (images/og-X.jpg) :
  - og-X.jpg     carte de partage 1 200 x 630 : surtitre (bloc), titre de la page, accroche (une phrase de la page),
                 dessin du téléphone à droite, bande des blocs, signature et nom de domaine ; ni licence ni cadre doré ;
                 textes du dessin à 29 px au moins (12 px vus à 500 px), sinon le dessin perd ses textes secondaires ;
  - vig-X.jpg    vignette d'index 720 x 378 (servie à partir de 600 px d'écran, 392 px de large au plus étroit) ;
  - vig-X-m.jpg  vignette téléphone (sous 600 px, 277 px de large au plus étroit) : dessin propre à 32 px, jamais une
                 réduction du bureau ; bande des blocs sans son intitulé (métadonnée que la fiche donne dessous).
Et data/ressources_figures.json : le texte alternatif de chaque carte, lu par partials/head.html.

Grammaire : celle des escales (scripts/og_escales.py, importé tel quel) : fond blanc, bleu profond, nœuds plats, Inter et
Newsreader ; or seulement pour le sujet de la figure (la notion définie, ce dont la page part) ou un seuil nommé (100 %
du rebond) ; aucun cadre, aucune ombre (« élégance = sobriété », auteur, 11/12/2026).
Données lues, jamais saisies : axes et familles dans le front matter de la page ; questions et textes dans ses sections ;
jalons dans data/registre_couts_deportes{,_en}.json ; délais dans scripts/generer_frise_durees.py (qui les vérifie contre
le tableau de la page). Chaque libellé affiché se relit dans la page de sa langue (casse, espaces et point final
ignorés) ; un libellé qui joint ou abrège des mots de la page se relit par ses fragments (`joints`), une nuance dessinée
par ses mots (`preuves`). Un libellé absent, une collision ou un texte trop petit arrêtent tout, rien n'est écrit.

    python scripts/og_ressources_figures.py              toutes les images et le texte alternatif
    python scripts/og_ressources_figures.py --check      vérifications et mise en page seulement, rien d'écrit
    python scripts/og_ressources_figures.py --temoin     libellé inventé, nœud sur une flèche, flèche doublée : arrêtés (sortie 0)
"""
from __future__ import annotations

import collections
import json
import math
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import og_escales as G  # noqa: E402
import generer_frise_durees as FD  # noqa: E402

ROOT = G.ROOT
CONTENT, OUT = ROOT / "content", ROOT / "static" / "images"
MANIFESTE = ROOT / "data" / "ressources_figures.yaml"
SORTIE_ALT = ROOT / "data" / "ressources_figures.json"
W, H = 720, 378
BLEU, OR, GENRE, LIB, SEG, ACC = G.BLEU, G.OR, G.GENRE, G.LIBELLE, G.SEG, G.ACCROCHE
PALE = "#C9D1DD"
CARTE_MIN = 29  # px sur 1 200 : 12 px vus à 500 px (arbitrage définitif, « Déclinaisons et contrôles »)
TEMOIN = "--temoin" in sys.argv
ERREURS: list[str] = []


# ---------------------------------------------------------------- lecture et vérification

def fichier(page: str, lang: str) -> Path:
    return CONTENT / page / ("_index.en.md" if lang == "en" else "_index.md")


def fm_de(page: str, lang: str) -> dict:
    return yaml.safe_load(fichier(page, lang).read_text(encoding="utf-8").split("---", 2)[1])


def norme(s: str) -> str:
    return G.plat(G.typo(s)).rstrip(" .").strip()


class Libelles:
    """Les libellés affichés d'une page dans une langue, relus à la fin dans la page de cette langue."""

    def __init__(self, page: str, lang: str, M: dict):
        self.page, self.lang, self.L = page, lang, M[page][lang]
        self.page_bloc = M[page].get("bloc", "")  # bloc de la page (logique « suite », 16/12/2026)
        self.vus: list[str] = []

    def __getitem__(self, cle):
        return self.L[cle]

    def a(self, s: str) -> str:  # libellé affiché, à relire
        self.vus.append(s)
        return s

    def verifier(self, extra: str = "") -> None:
        t = G.plat(fichier(self.page, self.lang).read_text(encoding="utf-8")) + " " + extra
        joints = self.L.get("joints") or {}
        vus = self.vus + (["Effet de serre inventé"] if TEMOIN and self.page == "effet-rebond" else [])
        absents = []
        for s in dict.fromkeys(vus):
            frags = joints.get(s, [s])
            absents += [f for f in frags if norme(f) not in t]
        absents += [f for f in self.L.get("preuves") or [] if norme(f) not in t]
        if absents:
            ERREURS.append(f"{self.page} ({self.lang}) : absents de la page : {absents}")


# ---------------------------------------------------------------- primitives

def noeud(d, x, y, genre="plat", r=13, nom=""):
    if genre == "centre":
        d.el.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 8}" fill="none" stroke="{OR}" stroke-width="3"/>')
        d.el.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 2}" fill="{BLEU}"/>')
        m = r + 10
    elif genre == "plein":
        d.el.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{BLEU}"/>')
        m = r
    elif genre == "creux":
        d.el.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 1}" fill="#FFFFFF" stroke="{BLEU}" stroke-width="2.4"/>')
        m = r
    elif genre == "case":
        d.el.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r - 1}" fill="#FFFFFF" stroke="{PALE}" stroke-width="2.4"/>')
        m = r
    else:
        d.el.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" {G.NOEUD}/>')
        m = r
    d.boites.append((f"noeud {nom}", x - m, y - m, x + m, y + m))


def courbe(d, a, b, c=None, r0=13, r1=13, fleche=True, tiret="", op=0.7, ep=2.2):
    (x0, y0), (x2, y2) = a, b
    c = c or ((x0 + x2) / 2, (y0 + y2) / 2)
    pts = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * c[0] + t * t * x2, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * c[1] + t * t * y2)
           for t in (i / 80 for i in range(81))]
    pts = [p for p in pts if math.dist(p, a) > r0 + 3 and math.dist(p, b) > r1 + (11 if fleche else 3)]
    if len(pts) < 2:
        return
    d.el.append(f'<path d="M {" L ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{BLEU}" '
                f'stroke-opacity="{op}" stroke-width="{ep}" stroke-linecap="round"{tiret}/>')
    if fleche:
        (xa, ya), (xb, yb) = pts[-2], pts[-1]
        u = math.atan2(yb - ya, xb - xa)
        tip = (xb + 10 * math.cos(u), yb + 10 * math.sin(u))
        g = (xb + 5 * math.cos(u + math.pi / 2), yb + 5 * math.sin(u + math.pi / 2))
        dr = (xb - 5 * math.cos(u + math.pi / 2), yb - 5 * math.sin(u + math.pi / 2))
        d.el.append(f'<polygon points="{tip[0]:.1f},{tip[1]:.1f} {g[0]:.1f},{g[1]:.1f} {dr[0]:.1f},{dr[1]:.1f}" '
                    f'fill="{BLEU}" fill-opacity="{op}"/>')
    d.arcs.append(pts[2:-2])


PAS_EVENTAIL = math.radians(16)  # deux flèches voisines parties d'un même nœud : 7 unités d'écart à 36 de son centre


def eventail(s, cibles, lam=0.55, ouverture=1.15):
    """Points de contrôle de courbes parties d'un même nœud vers plusieurs cibles : chacune part dans sa direction,
    l'éventail des cordes ouvert de `ouverture`, et au moins PAS_EVENTAIL entre voisines ; le point de contrôle sur la
    demi-droite de départ, à `lam` de la distance. Jusqu'au 14/12/2026, un point de contrôle commun, sur l'horizontale du
    nœud, faisait partir toutes les flèches confondues (« Dette technologique », schéma de l'anthropie) ; contrôle :
    og_escales.Dessin.defauts_arcs_rognes."""
    cordes = [math.atan2(t[1] - s[1], t[0] - s[0]) for t in cibles]
    ordre = sorted(range(len(cibles)), key=lambda i: cordes[i])
    lo, hi = cordes[ordre[0]], cordes[ordre[-1]]
    if hi - lo > math.pi:
        raise ValueError("éventail à cheval sur la direction opposée : non prévu")
    n, out = len(cibles), [None] * len(cibles)
    pas = max(PAS_EVENTAIL, ouverture * (hi - lo) / (n - 1)) if n > 1 else 0.0
    for k, i in enumerate(ordre):
        a, r = (lo + hi) / 2 + (k - (n - 1) / 2) * pas, lam * math.dist(s, cibles[i])
        out[i] = (s[0] + r * math.cos(a), s[1] + r * math.sin(a))
    return out


def dans_cadre(x, texte, t, g, W=720):
    """Centre d'un libellé centré, décalé juste assez pour rester à G.MARGE_CADRE des bords de l'image (14/12/2026 : le
    dernier âge du Registre et la graduation « 40 ans » finissaient à 7 et 8,5 unités du bord)."""
    m, w = G.MARGE_CADRE, G.largeur(texte, "inter", t, g)
    return min(max(x, m + w / 2), W - m - w / 2)


def departs_etages(s, cibles, r, pas=10.7, lam=0.85):
    """Flèches parties d'un même nœud vers une colonne de cibles : chaque courbe part à l'horizontale, comme le dessin
    d'origine, mais de son propre point du bord du nœud (rayon r), étagé de `pas` en hauteur dans l'ordre des cibles ;
    point de contrôle à `lam` de l'écart horizontal. Rend, par cible, le point de départ et le point de contrôle. Garde
    l'allure d'origine là où un éventail la changerait (schéma de l'anthropie) ou ne tient pas (« Dette technologique »
    au téléphone : « Irréversibilisation » au-dessus, « Dette » au-dessous, fenêtre d'environ 20° pour quatre flèches)."""
    n, out = len(cibles), [None] * len(cibles)
    for k, i in enumerate(sorted(range(n), key=lambda i: cibles[i][1])):
        dy, sens = (k - (n - 1) / 2) * pas, 1 if cibles[i][0] >= s[0] else -1
        p0 = (s[0] + sens * math.sqrt(max(r * r - dy * dy, 0.0)), s[1] + dy)
        out[i] = (p0, (p0[0] + lam * (cibles[i][0] - p0[0]), p0[1]))
    return out


def lignes(texte, t, g, maxw, nom="inter"):
    return G.couper(G.typo(texte), nom, t, g, maxw) if maxw else [G.typo(texte)]


def etiquette(d, x, y, texte, t=23, g=600, couleur=LIB, ancre="start", maxw=None, interligne=1.18, centre_v=False,
              nom="inter", italique=False):
    li = lignes(texte, t, g, maxw, nom)
    h = t * interligne * (len(li) - 1)
    if centre_v:
        y = y - h / 2 + t * 0.36
    for j, l in enumerate(li):
        d.texte(x, y + j * t * interligne, l, nom, t, g, couleur, ancre, italique=italique)
    return y + h


def etiquette_dessus(d, x, y_bas, texte, t=23, g=600, couleur=LIB, ancre="middle", maxw=None, interligne=1.18):
    li = lignes(texte, t, g, maxw)
    y0 = y_bas - t * interligne * (len(li) - 1)
    for j, l in enumerate(li):
        d.texte(x, y0 + j * t * interligne, l, "inter", t, g, couleur, ancre)


def capitales(d, x, y, texte, t=22, ancre="start"):
    d.texte(x, y, texte.upper(), "inter", t, 650, GENRE, ancre, espace=0.12, etiquette=f"cap {texte}")


def blocs(lang: str) -> list[tuple[str, str, int]]:
    """Les blocs de /ressources/ dans la langue (organe unique : og_escales.blocs_corpus)."""
    return G.blocs_corpus(lang)


def bande(d, lang, bloc, tel, carte=False):
    if carte:
        return
    if not tel:
        G.bande_corpus(d, blocs(lang), bloc, 44, 676, 330, 22)
        return
    bl = blocs(lang)  # téléphone : les segments seuls, à 32 px l'intitulé ne tient pas pour tous les blocs
    total, x, n = 632 - 6 * (len(bl) - 1), 44.0, sum(c for _, _, c in bl)
    for bid, _, c in bl:
        w = total * c / n
        d.el.append(f'<line x1="{x:.1f}" y1="356" x2="{x + w:.1f}" y2="356" stroke="{BLEU if bid == bloc else SEG}" '
                    f'stroke-width="{6 if bid == bloc else 3}" stroke-linecap="round"/>')
        x += w + 6


# ---------------------------------------------------------------- les logiques
# Chaque fonction : (L : Libelles, tel : bool, carte : bool) -> (Dessin, résumé pour le texte alternatif).

def axes(L, tel, carte):
    ax = fm_de(L.page, L.lang)["trois_axes"]
    for k in ("ici", "ordre", "ailleurs"):
        L.a(ax[k])
    for a in ax["axes"]:
        L.a(a["nom"]), L.a(a["vers"])
    d = G.Dessin()
    d.el.append(f'<line x1="300" y1="16" x2="300" y2="292" stroke="{PALE}" stroke-width="2.5" stroke-dasharray="7 9"/>')
    t = 32 if tel else 22
    capitales(d, 150, 40 if tel else 34, ax["ici"], t=t, ancre="middle")
    capitales(d, 510, 40 if tel else 34, ax["ailleurs"], t=t, ancre="middle")
    c = (150, 165)
    noeud(d, *c, "centre", r=15, nom="ordre")
    etiquette(d, 150, 238 if tel else 230, ax["ordre"], t=32 if tel else 24, g=700, couleur=BLEU, ancre="middle", maxw=270)
    ys, xn = ([96, 172, 248], 390) if tel else ([88, 165, 242], 420)
    for y, a, (p0, q) in zip(ys, ax["axes"], departs_etages(c, [(xn, y) for y in ys], 24.5, lam=0.55)):
        courbe(d, p0, (xn, y), c=q, r0=0, r1=13)
        noeud(d, xn, y, nom=a["nom"])
        if tel:
            d.texte(xn + 26, y + 11, a["nom"], "inter", 32, 700, LIB)
        else:
            d.texte(xn + 24, y + 2, a["nom"], "inter", 24, 700, LIB)
            d.texte(xn + 24, y + 28, a["vers"], "inter", 22, 500, GENRE)
    if not tel:
        d.texte(704, 300, L.a(L["note"]), "inter", 22, 500, GENRE, "end", etiquette="note")
    bande(d, L.lang, "notions", tel, carte)
    resume = (f"{G.plat(ax['ici']).capitalize()}, {ax['ordre']} ; {G.plat(ax['ailleurs'])} : "
              + ", ".join(f"{a['nom']} ({a['vers']})" for a in ax["axes"]) + ". " + L["note"])
    return d, resume


def familles(L, tel, carte):
    c = fm_de(L.page, L.lang)["carte"]
    coeur, groupes = c["coeur"], c["groupes"]
    L.a(coeur["t"]), L.a(coeur["d"])
    for g in groupes:
        L.a(g["t"])
    d = G.Dessin()
    if tel:
        noeud(d, 44, 48, "centre", r=13, nom="coeur")
        d.texte(78, 60, coeur["t"], "inter", 34, 700, BLEU, etiquette="coeur")
        y0, pas, t, xd, rd, pasd = 112, 44, 32, 470, 7, 22
    else:
        noeud(d, 40, 40, "centre", r=12, nom="coeur")
        d.texte(70, 50, coeur["t"], "inter", 27, 700, BLEU, etiquette="coeur")
        etiquette(d, 70, 92, coeur["d"], t=23, g=400, couleur=ACC, maxw=620, nom="newsreader", italique=True, interligne=1.2)
        y0, pas, t, xd, rd, pasd = 168, 29, 22, 330, 5.5, 17
    d.el.append(f'<line x1="40" y1="{64 if tel else 58}" x2="40" y2="{y0 + pas * (len(groupes) - 1):.1f}" stroke="{PALE}" '
                f'stroke-width="2.5"/>')
    for i, g in enumerate(groupes):
        y = y0 + i * pas
        d.el.append(f'<line x1="40" y1="{y:.1f}" x2="56" y2="{y:.1f}" stroke="{PALE}" stroke-width="2.5"/>')
        d.texte(66, y + t * 0.36, G.typo(g["t"]), "inter", t, 650, LIB, etiquette=f"groupe {i}")
        for k in range(len(g["termes"])):
            d.el.append(f'<circle cx="{xd + k * pasd:.1f}" cy="{y:.1f}" r="{rd}" fill="{BLEU}"/>')
        d.boites.append((f"noeud points {i}", xd - rd, y - rd, xd + (len(g["termes"]) - 1) * pasd + rd, y + rd))
    if not tel:
        d.texte(704, y0 + 6, L["legende"], "inter", 22, 500, GENRE, "end", etiquette="legende")
    bande(d, L.lang, "notions", tel, carte)
    resume = (f"{coeur['t']} : {G.plat(coeur['d']).capitalize() if False else coeur['d'].replace('&nbsp;', ' ')} "
              + " ; ".join(f"{g['t'].replace('&nbsp;', ' ')} ({len(g['termes'])})" for g in groupes))
    return d, resume


def questions(L, tel, carte):
    M = L.L
    corps = fichier(L.page, L.lang).read_text(encoding="utf-8").split("---", 2)[2]
    secs = G.sections(corps)
    spec = MANIFESTE_DONNEES[L.page]
    appui = {}
    for ancre, q in zip(spec["questions"], M["questions"]):
        L.a(q)
        appui[q] = [L.a(x["nom"]) for x in spec["textes"] if x["lien"] in secs.get(ancre, "")]
        if not appui[q]:
            ERREURS.append(f"{L.page} ({L.lang}) : aucun texte d'appui sous « {q} » (#{ancre})")
    d = G.Dessin()
    if tel:  # les six thèmes seuls (arbitrage définitif : moins de place aux comptages)
        for i, q in enumerate(M["questions"]):
            d.texte(44 if i % 2 == 0 else 384, 76 + (i // 2) * 96, q, "inter", 32, 700, BLEU)
    else:
        etiquette(d, 30, 42, L.a(M["exergue"]), t=24, g=400, couleur=ACC, maxw=660, nom="newsreader", italique=True,
                  interligne=1.2)
        for i, q in enumerate(M["questions"]):
            x, y = 24 + (i % 3) * 228, 130 + (i // 3) * 110
            d.texte(x, y, q, "inter", 24, 700, BLEU)
            etiquette(d, x, y + 28, ", ".join(appui[q]), t=22, g=500, couleur=GENRE, maxw=216, interligne=1.1)
    bande(d, L.lang, "ia", tel, carte)
    resume = M["exergue"] + " " + " ; ".join(f"{q} ({', '.join(v)})" for q, v in appui.items())
    return d, resume


def points(L, tel, carte):
    M = L.L
    data = json.loads((ROOT / "data" / ("registre_couts_deportes_en.json" if L.lang == "en" else "registre_couts_deportes.json"))
                      .read_text(encoding="utf-8"))
    gab = G.plat((ROOT / "layouts/shortcodes/registre-ages.html").read_text(encoding="utf-8"))
    L.a(M["jalons"])
    debut = {a["num"]: re.sub(r"\s*(millions d’années|million years)", " Ma", a["periode"].split("→")[0].strip())
             for a in data["ages"]}
    par_age = collections.defaultdict(list)
    for j in sorted(data["jalons"], key=lambda j: j["tri"]):
        par_age[j["age"]].append(bool(j.get("odyssee")))
    n, n_ody = len(data["jalons"]), sum(sum(v) for v in par_age.values())
    d = G.Dessin()
    pas, r, larg = 11.5, 4.6, 4
    t = 32 if tel else 22
    base = 236 if tel else 206
    xs = [30 + i * 100 for i in range(7)] if tel else [c - 17.25 for c in (66, 190, 300, 398, 494, 590, 682)]
    for i, age in enumerate(sorted(par_age)):
        x0, js = xs[i], par_age[age]
        for k, ody in enumerate(js):
            d.el.append(f'<circle cx="{x0 + (k % larg) * pas:.1f}" cy="{base - (k // larg) * pas:.1f}" r="{r}" '
                        f'fill="{BLEU if ody else PALE}"/>')
        haut = base - ((len(js) - 1) // larg) * pas
        d.boites.append((f"noeud pile {age}", x0 - r, haut - r, x0 + (larg - 1) * pas + r, base + r))
        xm = x0 + (larg - 1) * pas / 2
        d.texte(xm, haut - 14, str(len(js)), "inter", t, 700, LIB, "middle", etiquette=f"compte {age}")
        if not tel:
            lib_age = f"{M['age']} {age}"
            d.texte(dans_cadre(xm, lib_age, t, 600), base + 14 + t, lib_age, "inter", t, 600, GENRE, "middle",
                    etiquette=f"age {age}")
            d.texte(dans_cadre(xm, debut[age], 22, 600), base + 42 + t, debut[age], "inter", 22, 600, LIB, "middle",
                    etiquette=f"debut {age}")
    if tel:  # téléphone et carte : le total d'abord (arbitrage définitif), puis la part reliée au livre
        d.texte(24, 44, f"{n} {M['jalons']}", "inter", 40, 700, BLEU, etiquette="total")
        d.el.append(f'<circle cx="34" cy="{300 - 11:.1f}" r="{r + 3}" fill="{BLEU}"/>')
        d.texte(52, 300, f"{n_ody} {L.a(M['legende'])}", "inter", 32, 500, GENRE, etiquette="legende")
    else:
        d.el.append(f'<circle cx="52" cy="{316 - 22 * 0.33:.1f}" r="{r + 2}" fill="{BLEU}"/>')
        d.texte(68, 316, f"{L.a(M['legende'])} : {n_ody} / {n}", "inter", 22, 500, GENRE, etiquette="legende")
    if norme(M["legende"]) not in gab:
        ERREURS.append(f"{L.page} ({L.lang}) : légende absente du gabarit du Registre : {M['legende']!r}")
    bande(d, L.lang, "notions", tel, carte)
    resume = (f"{n} {M['jalons']} ; " + ", ".join(f"{M['age']} {a} : {len(v)}" for a, v in sorted(par_age.items()))
              + f" ; {n_ody} {M['legende']}")
    return d, resume


def cycle(L, tel, carte):
    M = L.L
    e = [L.a(x) for x in M["etats"]]
    d = G.Dessin()
    if tel:
        E1, E2, E3, E4, E5 = (250, 150), (330, 70), (560, 70), (575, 178), (400, 238)
    else:
        E1, E2, E3, E4, E5 = (200, 150), (300, 58), (490, 58), (585, 150), (395, 238)
    courbe(d, E1, E2, c=(E1[0] + 15, E2[1] + 12))
    courbe(d, E2, E3)
    courbe(d, E3, E4, c=(E4[0] - 10, E3[1] + 12))
    courbe(d, E4, E5, c=(E4[0] - 25, E5[1]))
    courbe(d, E5, E1, c=(E1[0] + 25, E5[1]), tiret=' stroke-dasharray="2 7"', op=0.6)
    courbe(d, E2, E5, c=(E2[0] + 30, E1[1]), tiret=' stroke-dasharray="11 7"', op=0.55)
    for p, x in zip((E1, E2, E3, E4, E5), e):
        noeud(d, *p, nom=x)
    t = 32 if tel else 23
    d.texte(E1[0] - 22, E1[1] + t * 0.36, e[0], "inter", t, 600, LIB, "end")
    etiquette_dessus(d, E2[0], E2[1] - 26, e[1], t=t)
    etiquette_dessus(d, E3[0], E3[1] - 26, e[2], t=t)
    if tel:
        d.texte(E4[0] + 22, E4[1] + t * 0.36, e[3], "inter", t, 600, LIB)
        d.texte(E5[0], E5[1] + 50, e[4], "inter", t, 600, LIB, "middle")
        d.texte(24, 326, L.a(M["conditionnels"]), "inter", 32, 500, GENRE, etiquette="conditionnels")
    else:
        d.texte(E4[0] + 22, E4[1] + 8, e[3], "inter", t, 600, LIB)
        d.texte(E5[0], E5[1] + 46, e[4], "inter", t, 600, LIB, "middle")
        d.texte(372, 158, L.a(M["arret"]), "inter", 22, 500, GENRE, etiquette="arret")
        d.texte(150, 262, L.a(M["redeplace"]), "inter", 22, 500, GENRE, "end", etiquette="redeplace")
        d.texte(24, 306, L.a(M["conditionnels"]), "inter", 22, 500, GENRE, etiquette="conditionnels")
    bande(d, L.lang, "notions", tel, carte)
    return d, f"{M['conditionnels']} : {', '.join(e)} ; {M['arret']} ; {M['redeplace']}"


def chaine(L, tel, carte):
    M = L.L
    et = [L.a(x) for x in M["etapes"]]
    L.a(M["note"])
    d = G.Dessin()
    if tel:  # verticale
        ys = [34 + i * 62 for i in range(5)]
        for i in range(4):
            courbe(d, (60, ys[i]), (60, ys[i + 1]), r0=13, r1=13 if i < 3 else 21)
        for i, (y, x) in enumerate(zip(ys, et)):
            noeud(d, 60, y, "centre" if i == 4 else "plat", nom=x)
            d.texte(100 if i == 4 else 90, y + 11, x, "inter", 32, 700 if i == 4 else 600, BLEU if i == 4 else LIB)
        d.el.append(f'<line x1="430" y1="{ys[1] - 14}" x2="430" y2="{ys[3] + 14}" stroke="{PALE}" stroke-width="3"/>')
        etiquette(d, 452, ys[2], M["note"], t=32, g=500, couleur=GENRE, maxw=250, centre_v=True, interligne=1.1)
    else:
        xs, y = [85, 215, 360, 505, 625], 140
        for i in range(4):
            courbe(d, (xs[i], y), (xs[i + 1], y), r0=13, r1=13 if i < 3 else 21)
        for i, (x, e) in enumerate(zip(xs, et)):
            noeud(d, x, y, "centre" if i == 4 else "plat", nom=e)
            st = dict(maxw=150, t=23, couleur=BLEU if i == 4 else LIB, g=700 if i == 4 else 600)
            if i % 2 == 0:
                etiquette_dessus(d, x, y - 38, e, **st)
            else:
                etiquette(d, x, y + 50, e, ancre="middle", **st)
        d.el.append(f'<line x1="{xs[1] - 30}" y1="{y + 92}" x2="{xs[3] + 30}" y2="{y + 92}" stroke="{PALE}" stroke-width="2.5"/>')
        etiquette(d, (xs[1] + xs[3]) / 2, y + 122, M["note"], t=22, g=500, couleur=GENRE, ancre="middle")
    bande(d, L.lang, "notions", tel, carte)
    return d, " → ".join(et) + f" ({M['note']} : {', '.join(et[1:4])})"


def suite(L, tel, carte):
    """Trois citations voisines d'un livre, dans son ordre (rubrique « D'une citation à l'autre », 16/12/2026) : un
    nœud par voix, la dernière en centre ; sous chaque voix, le mot qui fait le passage, relu dans la page."""
    M = L.L
    voix = [L.a(x) for x in M["voix"]]
    mots = [L.a(x) for x in M["mots"]]
    d = G.Dessin()
    if tel:  # verticale : la voix, puis son mot
        n = len(voix)  # deux ou trois citations (16/12/2026 : la page Daudet-Tailhade en a deux)
        ys = [44, 150, 256][:n]
        for i in range(n - 1):
            courbe(d, (60, ys[i]), (60, ys[i + 1]), r0=13, r1=13 if i < n - 2 else 21)
        for i, (y, v, m) in enumerate(zip(ys, voix, mots)):
            der = i == n - 1
            noeud(d, 60, y, "centre" if der else "plat", nom=v)
            d.texte(100 if der else 90, y + 11, v, "inter", 32, 700, BLEU if der else LIB)
            d.texte(100 if der else 90, y + 52, m, "inter", 32, 500, GENRE)
    else:
        n = len(voix)
        xs, y = ([120, 360, 600] if n == 3 else [200, 520]), 150
        for i in range(n - 1):
            courbe(d, (xs[i], y), (xs[i + 1], y), r0=13, r1=13 if i < n - 2 else 21)
        for i, (x, v, m) in enumerate(zip(xs, voix, mots)):
            der = i == n - 1
            noeud(d, x, y, "centre" if der else "plat", nom=v)
            etiquette_dessus(d, x, y - 38, v, t=24, g=700, couleur=BLEU if der else LIB, maxw=200)
            etiquette(d, x, y + 50, m, ancre="middle", t=22, g=500, couleur=GENRE, maxw=200 if n == 3 else 280)
        etiquette(d, 360, y + 150, L.a(M["note"]), t=22, g=500, couleur=GENRE, ancre="middle")
    bande(d, L.lang, L.page_bloc, tel, carte)
    return d, " → ".join(voix) + f" ({', '.join(mots)})"


def chaine_registres(L, tel, carte):
    M = L.L
    ch = [L.a(x) for x in M["chaine"]]
    regs = [L.a(x) for x in M["registres"]]
    L.a(M["dette"]), L.a(M["couples"])
    d = G.Dessin()
    if tel:
        ys = [26 + i * 54 for i in range(4)]
        dy = 250
        for i in range(3):
            courbe(d, (40, ys[i]), (40, ys[i + 1]))
        courbe(d, (40, ys[3]), (40, dy), r1=21)
        for y, x in zip(ys, ch):
            noeud(d, 40, y, nom=x)
            d.texte(66, y + 11, x, "inter", 32, 600, LIB)
        noeud(d, 40, dy, "centre", nom="dette")
        d.texte(18, dy + 62, M["dette"], "inter", 34, 700, BLEU, etiquette="dette")
        rx, ry = 500, [150, 200, 250, 300]
        d.el.append(f'<line x1="{rx}" y1="{ry[0]}" x2="{rx}" y2="{ry[-1]}" stroke="{PALE}" stroke-width="3"/>')
        for y, rg, (p0, q) in zip(ry, regs, departs_etages((40, dy), [(rx, y) for y in ry], 22.5, pas=13.5)):
            doute = rg == M["doute"]
            courbe(d, p0, (rx, y), c=q, r0=0, r1=10, tiret=' stroke-dasharray="2 7"' if doute else "", op=0.45)
            noeud(d, rx, y, "creux" if doute else "plat", r=10, nom=rg)
            d.texte(rx + 22, y + 11, rg, "inter", 32, 600, GENRE if doute else LIB)
    else:
        xs, y = [95, 205, 305, 430], 112
        dette = (600, y)
        for i in range(3):
            courbe(d, (xs[i], y), (xs[i + 1], y))
        courbe(d, (xs[3], y), dette, r1=21)
        for i, (x, e) in enumerate(zip(xs, ch)):
            noeud(d, x, y, nom=e)
            if i % 2:
                etiquette_dessus(d, x, y - 36, e, t=22)
            else:
                etiquette(d, x, y + 44, e, t=22, ancre="middle", maxw=150)
        noeud(d, *dette, "centre", nom="dette")
        etiquette_dessus(d, 600, y - 40, M["dette"], t=24, g=700, couleur=BLEU)
        rx, ry = [285, 395, 505, 615], 238
        d.el.append(f'<line x1="{rx[0]}" y1="{ry}" x2="{rx[-1]}" y2="{ry}" stroke="{PALE}" stroke-width="3"/>')
        for x, rg, q in zip(rx, regs, eventail(dette, [(x, ry) for x in rx])):
            doute = rg == M["doute"]
            courbe(d, dette, (x, ry), c=q, r0=21, r1=10,
                   tiret=' stroke-dasharray="2 7"' if doute else "", op=0.5)
            noeud(d, x, ry, "creux" if doute else "plat", r=10, nom=rg)
            d.texte(x, ry + 40, rg, "inter", 22, 600, GENRE if doute else LIB, "middle")
        d.texte(258, ry + 8, M["couples"], "inter", 22, 500, GENRE, "end", etiquette="couples")
        d.texte(44, 316, M["legende"], "inter", 22, 500, GENRE, etiquette="legende")
    bande(d, L.lang, "notions", tel, carte)
    return d, " → ".join(ch) + f" → {M['dette']} : {', '.join(regs)} ({M['couples']} ; {M['doute']} : {M['legende']})"


def seuils(L, tel, carte):
    M = L.L
    for k in ("axe", "partiel", "jevons", "zero", "cent", "au_dela"):
        L.a(M[k])
    d = G.Dessin()
    x0, x1, y = 60, 660, (160 if tel else 150)
    x100 = x0 + (x1 - x0) * 100 / 135
    t = 32 if tel else 24
    d.el.append(f'<line x1="{x0}" y1="{y}" x2="{x100:.1f}" y2="{y}" stroke="{BLEU}" stroke-width="7" stroke-linecap="round"/>')
    d.el.append(f'<line x1="{x100:.1f}" y1="{y}" x2="{x1}" y2="{y}" stroke="{BLEU}" stroke-width="7" stroke-dasharray="2 12" '
                f'stroke-linecap="round"/>')
    d.el.append(f'<line x1="{x100:.1f}" y1="{y - 28}" x2="{x100:.1f}" y2="{y + 28}" stroke="{OR}" stroke-width="4"/>')
    d.el.append(f'<circle cx="{x0}" cy="{y}" r="9" fill="#FFFFFF" stroke="{BLEU}" stroke-width="3"/>')
    d.boites.append(("noeud zero", x0 - 9, y - 9, x0 + 9, y + 9))
    d.boites.append(("noeud seuil", x100 - 3, y - 28, x100 + 3, y + 28))
    if tel:
        d.texte(x0 - 10, 44, M["partiel"], "inter", 32, 700, LIB, etiquette="partiel")
        etiquette_dessus(d, (x100 + x1) / 2 + 18, y - 44, M["jevons"], t=32, g=700, couleur=BLEU, maxw=190)
        d.texte(x0, y - 40, "0 %", "inter", 32, 700, LIB, "middle", etiquette="0")
        d.texte(x100 - 6, y - 40, "100 %", "inter", 32, 700, LIB, "end", etiquette="100")
        etiquette(d, x0 - 10, y + 62, M["zero"], t=32, g=500, couleur=GENRE, maxw=300, interligne=1.1)
        etiquette(d, x1 + 40, y + 62, M["cent"], t=32, g=500, couleur=GENRE, ancre="end", maxw=290, interligne=1.1)
    else:
        d.texte(x0 - 8, 36, M["axe"], "inter", 22, 500, GENRE, etiquette="axe")
        d.texte((x0 + x100) / 2 + 10, y - 40, M["partiel"], "inter", 24, 700, LIB, "middle", etiquette="partiel")
        etiquette_dessus(d, (x100 + x1) / 2 + 28, y - 40, M["jevons"], t=24, g=700, couleur=BLEU, maxw=150)
        d.texte(x0, y - 40, "0 %", "inter", t, 700, LIB, "middle", etiquette="0")
        d.texte(x100, y - 40, "100 %", "inter", t, 700, LIB, "middle", etiquette="100")
        etiquette(d, x0 - 6, y + 52, M["zero"], t=22, g=500, couleur=GENRE, maxw=230)
        etiquette(d, x100, y + 52, M["cent"], t=22, g=500, couleur=GENRE, ancre="middle", maxw=180)
        d.texte(x1 + 30, y + 118, M["au_dela"], "inter", 22, 500, GENRE, "end", etiquette="jevons")
    bande(d, L.lang, "notions", tel, carte)
    return d, (f"{M['axe']} : 0 %, {M['zero']} ; {M['partiel']} ; 100 %, {M['cent']} ; "
               f"{M['jevons']} : {M['au_dela']}")


def convergence(L, tel, carte):
    M = L.L
    comp = [L.a(x) for x in M["composantes"]]
    L.a(M["notion"]), L.a(M["formule"])
    d = G.Dessin()
    if tel:  # les trois composantes en tête, qui convergent vers la notion
        cen = (360, 196)
        for lib, x in zip(comp, (120, 360, 600)):
            etiquette_dessus(d, x, 76, lib, t=32, maxw=230, interligne=1.1)
            noeud(d, x, 112, nom=lib)
            courbe(d, (x, 112), cen, c=(x, cen[1] - 10) if x != 360 else None, r1=21)
        noeud(d, *cen, "centre", nom="V")
        d.texte(cen[0], 266, M["notion"], "inter", 32, 700, BLEU, "middle", etiquette="notion")
        d.texte(cen[0], 310, M["formule"], "inter", 32, 500, GENRE, "middle", etiquette="formule")
    else:
        cen = (500, 150)
        for lib, y in zip(comp, (60, 150, 240)):
            courbe(d, (250, y), cen, c=(380, y), r1=21)
            noeud(d, 250, y, nom=lib)
            etiquette(d, 226, y, lib, ancre="end", maxw=200, centre_v=True)
        noeud(d, *cen, "centre", nom="V")
        etiquette(d, 535, 145, M["notion"], t=24, g=700, couleur=BLEU, maxw=150, centre_v=True)
        d.texte(500, 218, M["formule"], "inter", 23, 500, GENRE, "middle", etiquette="formule")
    bande(d, L.lang, "notions", tel, carte)
    return d, f"{', '.join(comp)} → {M['notion']}, {M['formule']}"


def regroupement(L, tel, carte):
    M = L.L
    L.a(M["gauche"]), L.a(M["droite"])
    for g in M["groupes"]:
        for th in g["themes"]:
            L.a(th)
        L.a(g["obstacle"])
    d = G.Dessin()
    if tel:  # une ligne de thèmes, puis leur obstacle principal
        tete = f"{M['gauche']} {M['droite']} :" if L.lang == "fr" else f"{M['gauche']} {M['droite']}:"
        d.texte(24, 40, G.typo(tete), "inter", 32, 500, GENRE, etiquette="tete")
        y = 86
        for g in M["groupes"]:
            d.texte(24, y, ", ".join(g["themes"]), "inter", 32, 700, BLEU, etiquette=f"themes {y}")
            d.texte(24, y + 34, G.typo(g["obstacle"]), "inter", 32, 500, LIB, etiquette=f"obstacle {y}")
            y += 72
    else:
        capitales(d, 24, 30, M["gauche"])
        capitales(d, 362, 30, M["droite"])
        y, ecart = 66, 26.5
        for g in M["groupes"]:
            ys = []
            for th in g["themes"]:
                noeud(d, 200, y, "plat", r=9, nom=th)
                etiquette(d, 182, y, th, t=23, ancre="end", centre_v=True)
                ys.append(y)
                y += ecart
            oy = sum(ys) / len(ys)
            for yy in ys:
                courbe(d, (200, yy), (340, oy), c=(290, yy), r0=9, r1=13, fleche=False, op=0.6)
            noeud(d, 340, oy, "plein", r=11, nom=g["obstacle"])
            etiquette(d, 362, oy, g["obstacle"], t=22, maxw=330, centre_v=True, interligne=1.1)
            y += 8
    bande(d, L.lang, "promesses", tel, carte)
    return d, f"{M['gauche']} {M['droite']} : " + " ; ".join(f"{g['obstacle']} ({', '.join(g['themes'])})" for g in M["groupes"])


def frise(L, tel, carte):
    M = L.L
    fam = [(L.a(f["nom"]), f["registres"]) for f in M["familles"]]
    L.a(M["plein"]), L.a(M["creux"])
    marques, vus = collections.defaultdict(set), set()
    for reg, *reste in FD.LIGNES:
        for nom, regs in fam:
            if reg in regs:
                vus.add(reg)
                marques[nom] |= set(reste[-1])
    if {l[0] for l in FD.LIGNES} - vus:
        ERREURS.append(f"{L.page} : registres du tableau non rangés : {({l[0] for l in FD.LIGNES} - vus)}")

    def duree(v):
        return "6 mois" if v == 0.5 else f"{v:g} an{'s' if v > 1 else ''}"
    d = G.Dessin()
    if tel:  # téléphone : l'étendue des délais, famille par famille
        for i, (nom, _) in enumerate(fam):
            y = 44 + i * 58
            vals = sorted(v for _, v in marques[nom])
            lo, hi = vals[0], vals[-1]
            et = duree(lo) if lo == hi else (f"{duree(lo)} à {duree(hi)}" if lo == 0.5 else f"{lo:g} à {hi:g} ans")
            d.texte(24, y, nom, "inter", 32, 600, LIB, etiquette=f"famille {nom}")
            d.texte(696, y, et, "inter", 32, 700, BLEU, "end", etiquette=f"etendue {nom}")
    else:
        x0, x1 = 252, 678
        X = lambda a: x0 + (x1 - x0) * math.log(a / 0.5) / math.log(80)
        yax = 214
        d.el.append(f'<line x1="{x0}" y1="{yax}" x2="{x1}" y2="{yax}" stroke="{PALE}" stroke-width="2"/>')
        for v, lib in FD.TICKS_M:
            d.el.append(f'<line x1="{X(v):.1f}" y1="{yax - 6}" x2="{X(v):.1f}" y2="{yax + 6}" stroke="{PALE}" stroke-width="2"/>')
            d.texte(dans_cadre(X(v), lib, 22, 500), yax + 30, lib, "inter", 22, 500, GENRE, "middle", etiquette=f"tick {lib}")
        for i, (nom, _) in enumerate(fam):
            y = 24 + i * 40
            d.el.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{SEG}" stroke-width="1.2"/>')
            d.texte(228, y + 8, nom, "inter", 23, 600, LIB, "end", etiquette=f"famille {nom}")
            par_v = collections.defaultdict(set)
            for genre, v in marques[nom]:
                par_v[v].add(genre)
            for v, genres in sorted(par_v.items()):
                if genres == {"p", "c"}:
                    d.el.append(f'<circle cx="{X(v):.1f}" cy="{y}" r="13" fill="none" stroke="{BLEU}" stroke-width="2.4"/>')
                noeud(d, X(v), y, "plein" if "p" in genres else "creux", r=8 if "p" in genres else 9, nom=f"{nom} {v}")
        d.el.append(f'<circle cx="54" cy="283" r="7" fill="{BLEU}"/>')
        d.texte(68, 290, M["plein"], "inter", 22, 500, GENRE, etiquette="leg1")
        d.el.append(f'<circle cx="388" cy="283" r="7" fill="#FFFFFF" stroke="{BLEU}" stroke-width="2.4"/>')
        d.texte(402, 290, M["creux"], "inter", 22, 500, GENRE, etiquette="leg2")
        d.el.append(f'<circle cx="54" cy="309" r="6" fill="{BLEU}"/><circle cx="54" cy="309" r="10" fill="none" '
                    f'stroke="{BLEU}" stroke-width="2"/>')
        d.texte(72, 316, M["deux"], "inter", 22, 500, GENRE, etiquette="leg3")
    bande(d, L.lang, "guides", tel, carte)
    return d, ("Délais de six mois à quarante ans, échelle logarithmique : "
               + " ; ".join(f"{n} ({', '.join(duree(v) for v in sorted({v for _, v in marques[n]}))})" for n, _ in fam))


def grille(L, tel, carte):
    M = L.L
    cols = [L.a(c) for c in M["colonnes"]]
    rangs = [(L.a(r["auteur"]), L.a(r["incipit"])) for r in M["rangs"]]
    d = G.Dessin()
    if tel:  # la question, puis les cinq citations à trancher
        etiquette(d, 24, 44, ", ".join(c if i == 0 else c.lower() for i, c in enumerate(cols[:-1])) + f" ou {cols[-1].lower()} ?",
                  t=32, g=700, couleur=BLEU, maxw=670)
        for i, (auteur, _) in enumerate(rangs):
            x, y = (40 if i < 3 else 380), 140 + (i % 3) * 60
            noeud(d, x, y - 11, "case", r=11, nom=f"case {i}")
            d.texte(x + 26, y, auteur, "inter", 32, 600, LIB, etiquette=f"auteur {i}")
    else:
        # en-têtes alignés sur la fin des lignes (690 : la marge de 30 du texte de gauche), 16 d'écart, chacun centré sur
        # sa colonne de cases ; jusqu'au 14/12/2026, colonnes fixes et « Introuvable » à 8 unités du bord de l'image
        xs, droite = [], 690.0
        for c in reversed(cols):
            w = G.largeur(c, "inter", 22, 600)
            xs.insert(0, droite - w / 2)
            droite -= w + 16
        for x, c in zip(xs, cols):
            d.texte(x, 30, c, "inter", 22, 600, GENRE, "middle", etiquette=f"col {c}")
        x1 = min(350.0, xs[0] - 30)
        for i, (auteur, incipit) in enumerate(rangs):
            y = 70 + i * 52
            d.el.append(f'<line x1="{x1:.1f}" y1="{y}" x2="690" y2="{y}" stroke="{SEG}" stroke-width="1.2"/>')
            d.texte(30, y - 2, auteur, "inter", 23, 700, LIB, etiquette=f"auteur {i}")
            d.texte(30, y + 22, G.typo(incipit), "newsreader", 22, 400, ACC, italique=True, etiquette=f"incipit {i}")
            for x in xs:
                noeud(d, x, y, "case", r=10, nom=f"{i} {x}")
    bande(d, L.lang, "enseigner", tel, carte)
    return d, (f"{', '.join(cols)} ? Cinq citations prêtées à " + ", ".join(a for a, _ in rangs))


LOGIQUES = {"axes": axes, "familles": familles, "questions": questions, "points": points, "cycle": cycle,
            "chaine": chaine, "suite": suite, "chaine_registres": chaine_registres, "seuils": seuils, "convergence": convergence,
            "regroupement": regroupement, "frise": frise, "grille": grille}
MANIFESTE_DONNEES: dict = {}


# ---------------------------------------------------------------- carte de partage

def surtitre(lang: str, bloc: str) -> str:
    for bid, nom, _ in blocs(lang):
        if bid == bloc:
            return ("RESOURCES · " if lang == "en" else "RESSOURCES · ") + nom
    return "RESOURCES" if lang == "en" else "RESSOURCES"


def titre_carte(titre: str, accroche: str) -> tuple[int, list[str], list[str]]:
    """Titre entier dans une colonne de 410 px (le dessin prend le reste : ses textes à 29 px au moins), la plus grande
    taille dont le titre et l'accroche tiennent au-dessus de la bande ; arrêt nommé sinon."""
    acc = G.couper(G.typo(accroche), "newsreader", 26, 400, 410)
    for taille in (48, 44, 40, 37, 34):
        li = G.couper(G.typo(titre), "newsreader", taille, 620, 410)
        if all(G.largeur(x, "newsreader", taille, 620) <= 410 for x in li) and \
                128 + taille + taille * 1.16 * (len(li) - 1) + 52 + 32 * (len(acc) - 1) <= 458:
            return taille, li, acc
    raise ValueError(f"titre trop long pour la carte : {titre!r}")


def carte(L, logique, bloc, titre):
    accroche = L.a(L["accroche"])
    taille, li, acc = titre_carte(titre, accroche)
    sub, _ = LOGIQUES[logique](L, True, True)
    pts = [(b[1], b[2]) for b in sub.boites] + [(b[3], b[4]) for b in sub.boites] + [q for arc in sub.arcs for q in arc]
    bx0, by0 = min(q[0] for q in pts), min(q[1] for q in pts)  # brut-ok: encombrement d'un dessin, aucune donnée publiée
    bx1, by1 = max(q[0] for q in pts), max(q[1] for q in pts)  # brut-ok: idem
    zx0, zx1, zy0, zy1 = 500, 1170, 116, 458
    s = min((zx1 - zx0) / (bx1 - bx0), (zy1 - zy0) / (by1 - by0), 1.2)
    dx = zx0 + ((zx1 - zx0) - (bx1 - bx0) * s) / 2 - bx0 * s
    oy = zy0 + ((zy1 - zy0) - (by1 - by0) * s) / 2 - by0 * s
    d = G.Dessin()
    sur = surtitre(L.lang, bloc)
    t_sur = next((t for t in (21, 20, 19, 18) if G.largeur(sur, "inter", t, 650) + 0.1 * t * (len(sur) - 1) <= 520), 18)
    d.texte(70, 92, sur, "inter", t_sur, 650, G.SURTITRE, espace=0.1, etiquette="surtitre")
    y = 128 + taille
    for l in li:
        d.texte(70, y, l, "newsreader", taille, 620, BLEU, etiquette="titre")
        y += taille * 1.16
    for j, la in enumerate(acc):
        d.texte(70, y - taille * 1.16 + 52 + j * 32, la, "newsreader", 26, 400, ACC, italique=True, etiquette=f"accroche {j}")
    d.el.append(f'<g transform="translate({dx:.1f},{oy:.1f}) scale({s:.4f})">' + "".join(sub.el) + "</g>")
    d.boites += [(n, dx + a * s, oy + b * s, dx + c * s, oy + e * s) for n, a, b, c, e in sub.boites]
    d.arcs += [[(dx + px * s, oy + py * s) for px, py in arc] for arc in sub.arcs]
    G.bande_corpus(d, blocs(L.lang), bloc, 70, 1130, 478, 21)
    d.el.append('<line x1="70" y1="540" x2="1130" y2="540" stroke="#9AA8BD" stroke-width="1.5"/>')
    d.texte(70, 588, "Stéphane Lalut", "inter", 27, 600, BLEU, etiquette="signature")
    d.texte(1130, 588, "stephane-lalut.com", "inter", 22, 500, G.DOMAINE, "end", etiquette="domaine")
    mini = min(float(m) * s for m in re.findall(r'font-size="([\d.]+)"', "".join(sub.el)))  # brut-ok: plus petit texte
    return d, mini


# ---------------------------------------------------------------- assemblage

def travaux_de_page(page, spec, lang, M):
    fm = fm_de(page, lang)
    og = str(fm.get("og_image", ""))
    m = re.fullmatch(r"images/og-(.+)\.jpg", og)
    if not m:
        ERREURS.append(f"{page} ({lang}) : og_image inattendu {og!r}")
        return [], None
    nom = m.group(1)
    L = Libelles(page, lang, M)
    fab = LOGIQUES[spec["logique"]]
    dv, resume = fab(L, False, False)
    dt, _ = fab(L, True, False)
    dc, mini = carte(L, spec["logique"], spec["bloc"], fm["title"])
    extra = ""
    if spec["logique"] == "points":
        extra = G.plat((ROOT / "layouts/shortcodes/registre-ages.html").read_text(encoding="utf-8"))
    L.verifier(extra)
    defauts = []
    for quoi, d, w, h in (("vignette", dv, W, H), ("téléphone", dt, W, H), ("carte", dc, 1200, 630)):
        defauts += [f"{quoi} : {e}" for e in d.controle(w, h)]
    if mini < CARTE_MIN - 0.05:
        defauts.append(f"carte : texte du dessin à {mini:.1f} px sur 1 200, sous {CARTE_MIN}")
    if defauts:
        ERREURS.append(f"{page} ({lang}) : " + " ; ".join(defauts[:6]))
    alt = (f"Share card: “{fm['title']}”; " if lang == "en" else f"Carte de partage : « {fm['title']} » ; ") + G.typo(resume)
    return ([(OUT / f"og-{nom}.jpg", G.svg(dc, 1200, 630, cadre=True), 1200, 630),
             (OUT / f"vig-{nom}.jpg", G.svg(dv, W, H), W, H),
             (OUT / f"vig-{nom}-m.jpg", G.svg(dt, W, H), W, H)],
            (f"{Path(page).name}|{lang}", {"alt": re.sub(r"\s+", " ", alt.replace("&nbsp;", " ")).strip(), "mini_carte": round(mini, 1)}))


def main() -> int:
    M = yaml.safe_load(MANIFESTE.read_text(encoding="utf-8"))
    MANIFESTE_DONNEES.update(M)
    travaux, alts = [], {}
    for page, spec in M.items():
        if spec["logique"] not in LOGIQUES:
            ERREURS.append(f"{page} : logique inconnue {spec['logique']!r}")
            continue
        for lang in ("fr", "en"):
            if lang not in spec:
                continue
            if not fichier(page, lang).exists():
                ERREURS.append(f"{page} : le manifeste déclare « {lang} », la page n'existe pas")
                continue
            t, a = travaux_de_page(page, spec, lang, M)
            travaux += t
            if a:
                alts[a[0]] = a[1]
        if fichier(page, "en").exists() and "en" not in spec:
            ERREURS.append(f"{page} : la page anglaise existe, le manifeste ne la déclare pas")
    if TEMOIN:  # convention du dépôt (porte des outils) : 0 si le défaut injecté est arrêté, 1 sinon
        mord = [e for e in ERREURS if "Effet de serre inventé" in e]
        autres = [e for e in ERREURS if "Effet de serre inventé" not in e]
        # arcs (14/12/2026) : un nœud posé sur une flèche, une flèche doublée à 2 unités (Dessin.defauts_arcs_rognes)
        d, _ = axes(Libelles(next(p for p, sp in M.items() if sp["logique"] == "axes"), "fr", M), True, False)
        x, y = d.arcs[0][len(d.arcs[0]) // 2]
        d.boites.append(("noeud temoin", x - 13, y - 13, x + 13, y + 13))
        arc_n = [e for e in d.controle(W, H) if "'noeud temoin'" in e]
        d.boites.pop()
        d.arcs.append([(px + 2, py) for px, py in d.arcs[0]])
        arc_b = [e for e in d.controle(W, H) if e.startswith("arcs ")]
        ok = bool(mord and not autres and arc_n and arc_b)
        print(f"Témoin : libellé inventé {'arrêté' if mord else 'NON arrêté'} ({len(mord)} langue(s)) ; nœud posé sur une "
              f"flèche {'arrêté' if arc_n else 'NON arrêté'} ; flèche doublée {'arrêtée' if arc_b else 'NON arrêtée'} ; "
              f"autres défauts : {len(autres)}.{' OK' if ok else ''}")
        return 0 if ok else 1
    if ERREURS:
        print("ARRET : " + "\n  ".join(ERREURS))
        return 1
    print(f"{len(travaux)} images vérifiées ({len(alts)} pages-langues) ; plus petit texte du dessin sur une carte : "
          f"{min(v['mini_carte'] for v in alts.values()):.1f} px sur 1 200")  # brut-ok: compte rendu
    if "--check" in sys.argv:
        print("--check : rien écrit.")
        return 0
    G.rendre(travaux)
    texte = json.dumps(dict(sorted(alts.items())), ensure_ascii=False, indent=1) + "\n"
    if not SORTIE_ALT.exists() or SORTIE_ALT.read_text(encoding="utf-8") != texte:
        SORTIE_ALT.write_text(texte, encoding="utf-8", newline="\n")
        print(f"  {SORTIE_ALT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
