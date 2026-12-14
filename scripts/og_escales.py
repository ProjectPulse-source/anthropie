#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cartes de partage et vignettes des extraits de livres en accès libre (escales) : direction « Constellation »
(arbitrage de l'auteur du 11/12/2026, pièce archivée verbatim dans
D:\\PRO\\06_PROMOTION\\MAQUETTES_IMAGES_ESCALES_2026-12-11\\_PIECES_RECUES\\, SHA-256 c56ceeac…1865).

Une grammaire, une chaîne, aucune intervention escale par escale : toute page française dont le front matter déclare
`extrait:` reçoit, sous le nom de son `og_image` (images/og-X.jpg) :
  - og-X.jpg     carte de partage 1 200 x 630 sur fond blanc pur : titre complet de la page, constellation des renvois,
                 route des huit âges, signature et nom de domaine (l'adresse complète reste dans les métadonnées) ;
  - vig-X.jpg    vignette d'index 720 x 378 : constellation et route seules, le titre et la description étant dans la
                 fiche HTML juste dessous ; servie à partir de 600 px d'écran (392 à 661 px de large) ;
  - vig-X-m.jpg  vignette téléphone, servie sous 600 px d'écran (277 px de large au plus étroit, écran de 320 px) :
                 nature et numéro des renvois seulement, textes à 32 px, soit 12 px affichés à 277 px
                 (partials/ressource-entree.html).
Et la constellation de la page de l'escale (troisième déclinaison, auteur 11/12/2026) : deux SVG en ligne, bureau et
téléphone, écrits dans data/escales_constellations.json à chaque passage ; layouts/shortcodes/escale-renvois.html les
pose sous la ligne « À rapprocher, dans le livre » et fait un lien de tout renvoi dont l'escale a sa page.
Seconde famille (auteur, 11/12/2026) : les pages qui déclarent `constellation:` (« Idées et méthode ») reçoivent
carte, vignette, vignette téléphone et figure de tête (data/idees_constellations.json, partials/constellation-idees.html),
même grammaire ; voir « Constellations des idées » plus bas.
Données lues, rien de saisi : `title`, `extrait.escale`, `date_repere`, `periode`, `renvois` (les mots que la page
affiche sous « À rapprocher, dans le livre ») ; bornes des âges dans data/odyssee_ages.json (lu dans l'EPUB en vente),
recoupées avec `periode` (arrêt si elles divergent).
Grammaire : nœud de l'escale bleu profond cerclé d'or ; renvois en nœuds du fond du site, antérieurs à gauche,
postérieurs à droite ; fil en trait plein, écho en pointillé, contraste en tirets (les trois types du livre : 391 fils,
216 échos, 112 contrastes) ; route des 250 escales en huit âges, longueurs
proportionnelles au nombre d'escales de chaque âge ; Inter et Newsreader ; aucune couleur de données.
Rendu : SVG passé au navigateur sans tête (Playwright), polices du site intégrées et vérifiées chargées (cairosvg ne
connaît pas Newsreader : le titre tombait en Inter, essai du 11/12/2026).
Contrôle : aucune étiquette ne chevauche une autre étiquette, un nœud, un arc ou un bord ; aucun arc ne traverse, ne
touche ni ne frôle un nœud qui n'est pas le sien, et les branches d'un même centre restent distinctes dès la sortie de
l'anneau (correction graphique du 14/12/2026, `departs`) ; la mise en page se cherche parmi quelques réglages fixes et
s'arrête, nommée, si aucun ne passe.

    python scripts/og_escales.py                    toutes les pages à `extrait:`
    python scripts/og_escales.py og-texte-X.jpg     la seule page dont l'og_image est ce fichier
    python scripts/og_escales.py --constellations   seulement les figures de page (data/escales_constellations.json,
                                                    data/idees_constellations.json)
    python scripts/og_escales.py --temoin           collision, nœud sur un arc, branches confondues : le contrôle doit mordre
    python scripts/og_escales.py --essai-livre CSV  géométrie des 250 escales du livre (inventaire), rien d'écrit
"""
from __future__ import annotations

import base64
import csv
import html
import io
import json
import math
import re
import sys
from pathlib import Path
from typing import NamedTuple

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import og_dossier_dette as og  # noqa: E402  (sélecteur d'axes des polices variables, pour mesurer les textes)

ROOT = Path(__file__).resolve().parents[1]
CONTENT, OUT, FONTS = ROOT / "content", ROOT / "static" / "images", ROOT / "static" / "fonts"
AGES_JSON = ROOT / "data" / "odyssee_ages.json"

BLEU, OR, GENRE, LIBELLE = "#1B2A4E", "#C9A24A", "#5A5A60", "#1A1A1F"
SEG, BORDURE, SURTITRE, ACCROCHE, DOMAINE = "#D3D8E0", "#C5CEDB", "#3A5C8F", "#55524F", "#5A5A60"
DEFS = ""  # nœuds plats depuis le 11/12/2026 (décision de l'auteur après contre-expertise) : plus de dégradé à définir
NOEUD = 'fill="#E6EBF2" stroke="#1B2A4E" stroke-opacity="0.85" stroke-width="2"'  # nœud plat, toute la famille

NOMS = {"fil": "Fil", "écho": "Écho", "contraste": "Contraste"}  # libellés de la page (« À rapprocher, dans le livre »)
TRAITS = {"fil": "", "écho": ' stroke-dasharray="2 7" stroke-linecap="round"', "contraste": ' stroke-dasharray="11 7"'}

_polices: dict = {}


def largeur(texte: str, nom: str, taille: int, graisse: int, italique: bool = False) -> float:
    cle = (nom, taille, graisse, italique)
    if cle not in _polices:
        _polices[cle] = og.font(nom, taille, graisse, italique)
    return _polices[cle].getlength(texte.replace("\u202f", " ").replace("\xa0", " "))  # espace large : mesure prudente


COURTS = {"à", "a", "y", "de", "du", "des", "d’", "la", "le", "les", "l’", "un", "une", "au", "aux", "en", "sa", "son", "ses"}


SOUDURE = "\x1f"  # jonction interne de deux mots pour la coupe, rendue par une espace à la sortie


def mots(texte: str) -> list[str]:
    """Mots pour la coupe, séparés aux seules espaces ordinaires : une espace insécable ne coupe jamais (« «\u202fwhite
    paper\u202f» », « Flaubert\u202f: », essai du pilote du 11/12/2026 : le guillemet se détachait de son mot). Un mot
    d'une lettre ou un nombre reste avec le suivant (« à agir », « 1 retouchée ») ; un dernier mot de trois lettres au
    plus avec le précédent (« Napoléon III ») ; finir une ligne sur un article ou une préposition courte (COURTS) n'est
    pas interdit mais coûte (couper)."""
    out: list[str] = []
    for w in [x for x in texte.split(" ") if x]:
        der = out[-1].split(SOUDURE)[-1] if out else ""
        if out and ((len(der) == 1 and der.isalpha()) or der.isdigit()):
            out[-1] += SOUDURE + w
        else:
            out.append(w)
    if len(out) > 1 and len(out[-1]) <= 3:
        out[-2:] = [out[-2] + SOUDURE + out[-1]]
    return out


def couper(texte: str, nom: str, taille: int, graisse: int, max_l: float) -> list[str]:
    """Coupe équilibrée : le moins de lignes possible, puis l'écart le plus faible entre la plus longue et la plus
    courte (une coupe au plus long laissait « misère » seul sur sa ligne). Un mot plus large que max_l se coupe à son
    trait d'union s'il en a un ; sinon il reste entier, et le contrôle de cadre le voit."""
    w = []
    for m in mots(texte):  # un groupe soudé plus large que la colonne se recoupe en mots ; un mot plus large que la
        for x in (m.split(SOUDURE) if largeur(m.replace(SOUDURE, " "), nom, taille, graisse) > max_l else [m]):  # colonne,
            if "-" in x.strip("-") and largeur(x, nom, taille, graisse) > max_l:  # à son propre trait d'union, sans en
                bouts = x.split("-")  # ajouter (« Proto- / cuneiform » : 3,8 unités du bord de l'image, 14/12/2026)
                w += [b + "-" for b in bouts[:-1]] + [bouts[-1]]
            else:
                w.append(x)
    L = lambda i, j: largeur(" ".join(w[i:j]).replace(SOUDURE, " "), nom, taille, graisse)
    n = len(w)
    best: dict = {n: (0, 0.0, [])}  # i -> (lignes, coût, coupes)
    for i in range(n - 1, -1, -1):
        cand = None
        for j in range(i + 1, n + 1):
            lj = L(i, j)
            if lj > max_l and j > i + 1:
                break
            k, c, cut = best[j]
            fin_courte = j < n and w[j - 1].split(SOUDURE)[-1].lower() in COURTS  # ligne finie sur « du », « des »…
            v = (k + 1, c + (max_l - lj) ** 2 + ((0.4 * max_l) ** 2 if fin_courte else 0), [j] + cut)
            if cand is None or (v[0], v[1]) < (cand[0], cand[1]):
                cand = v
        best[i] = cand
    coupes, out, i = best[0][2], [], 0
    for j in coupes:
        out.append(" ".join(w[i:j]).replace(SOUDURE, " "))
        i = j
    return out


def typo(s: str) -> str:
    s = re.sub(r"(\w)'(\w)", "\\1’\\2", str(s))  # apostrophe typographique (« L'Histoire » dans le front matter)
    return re.sub(r" ([:;?!»])", "\u202f\\1", re.sub(r"« ", "«\u202f", s))


def esc(s) -> str:
    return html.escape(str(s), quote=True)


# Écarts minimaux d'un arc, en unités du dessin, bord de trait à bord de trait (correction graphique du 14/12/2026 : sur
# « L'écriture », l'arc du Sūtra du Diamant traversait le nœud de Platon, et les branches d'un même côté partaient
# confondues du centre ; le contrôle ignorait les nœuds et l'écart entre branches). 11 unités font 4,2 px sur la plus
# petite version servie (vignette téléphone, 277 px pour 720) ; les branches se mesurent à 36 unités du centre et au-delà
# (l'anneau d'or en couvre 24).
ECART_NOEUD, ECART_BRANCHES, ECART_TEXTE, R_BRANCHES = 11.0, 7.0, 8.0, 36.0
# Entre deux blocs de libellés d'une même colonne, au moins AIR_LIBELLES du corps du libellé : sans cela, l'œil ne voit
# pas où finit un libellé (« Au nom / du peuple / Foucault / Thatcher », « Pouvoir » au téléphone, contrôle du 14/12/2026).
AIR_LIBELLES = 0.35
# Un texte reste à MARGE_CADRE au moins des bords gauche et droit de l'image (4,6 px au téléphone le plus étroit) : le
# contrôle ne regardait que le bord lui-même, et un mot plus large que sa colonne venait le toucher (« Proto-cuneiform »
# à 3,8 unités du bord de la vignette téléphone anglaise, « Academic indexing » à 13 px de celui de la carte anglaise).
MARGE_CADRE = 12.0
# Exceptions déclarées à cette règle, une par figure, avec leur motif ; jamais une tolérance générale. Annoncée à chaque
# passage ; signalée « à retirer » le jour où la figure tient sans elle.
TOLERANCES_AIR = {  # plancher abaissé (part du corps), le meilleur que la figure tienne ; motif ci-dessous
    ("le-pouvoir-de-machiavel-a-foucault", "telephone"): 0.10,
    ("comment-lecriture-a-transforme-la-pensee|en", "telephone"): 0.15,
}
MOTIFS_TOLERANCES_AIR = {
    ("le-pouvoir-de-machiavel-a-foucault", "telephone"):
        "vignette d'index au téléphone, format fixe 720 x 378 avec la bande des blocs ; quatre repères par côté en 32 px "
        "(12 px à 277 px, le minimum) ; aucune disposition ne sépare « Au nom / du peuple », « Foucault », « Thatcher » "
        "et « L'attraction / et les / conditions » sans couper le texte : 0,15 corps ne tient dans aucune disposition, 0,10 "
        "tient ; la figure de la page prend 340 de haut (14/12/2026)",
    ("comment-lecriture-a-transforme-la-pensee|en", "telephone"):
        "vignette d'index au téléphone, même format fixe ; « Proto-cuneiform » touchait presque le bord de l'image "
        "(3,8 unités) : coupé à son trait d'union pour rester à MARGE_CADRE, il ajoute une ligne à la colonne gauche ; "
        "0,20 corps ne tient dans aucune disposition, 0,15 tient (14/12/2026)",
}


class Dessin:
    def __init__(self) -> None:
        self.el: list[str] = []
        self.boites: list[tuple[str, float, float, float, float]] = []
        self.cercles: list[tuple[str, float, float, float]] = []  # nœuds des repères : nom, centre, rayon extérieur
        self.arcs: list = []  # dict (arc, ci-dessous) ou liste de points rognés aux nœuds (og_ressources_figures)
        self.fautes: list[str] = []  # défauts de construction (éventail impossible), sans boîte à comparer
        self.ecart_eventail = 0.0    # écart total des branches à l'éventail naturel, en degrés (departs)

    def texte(self, x, y, s, nom, taille, graisse, couleur, ancre="start", italique=False, espace=0.0, etiquette=""):
        w = largeur(s, nom, taille, graisse, italique) + espace * taille * max(len(s) - 1, 0)
        x0 = {"start": x, "middle": x - w / 2, "end": x - w}[ancre]
        fam = "Inter" if nom == "inter" else "Newsreader"
        st = ' font-style="italic"' if italique else ""
        ls = f' letter-spacing="{espace}em"' if espace else ""
        self.el.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{taille}" font-weight="{graisse}"'
                       f'{st}{ls} fill="{couleur}" text-anchor="{ancre}">{esc(s)}</text>')
        self.boites.append((etiquette or s, x0, y - taille * 0.78, x0 + w, y + taille * 0.24))
        return w

    def controle(self, W, H) -> list[str]:
        return list(self.defauts(W, H))

    def defauts(self, W, H):
        """Défauts un à un : la recherche de mise en page s'arrête au premier (chercher), le rapport les veut tous."""
        yield from self.fautes
        B = self.boites
        for i, a in enumerate(B):
            if a[1] < MARGE_CADRE or a[2] < 0 or a[3] > W - MARGE_CADRE or a[4] > H:  # à MARGE_CADRE des bords latéraux
                yield f"hors cadre : {a[0]!r}"
            for b in B[i + 1:]:
                if a[1] < b[3] and b[1] < a[3] and a[2] < b[4] and b[2] < a[4]:
                    yield f"chevauchement : {a[0]!r} / {b[0]!r}"
        yield from self.defauts_arcs_rognes(B)
        for k, a in enumerate(self.arcs):  # l'arc entier, hors de l'anneau du centre d'où il part
            if not isinstance(a, dict):  # arc rogné (og_ressources_figures) : defauts_arcs_rognes
                continue
            (sx, sy), m = a["depart"], ECART_TEXTE + a["sw"] / 2
            dehors = [p for p in a["pts"] if math.hypot(p[0] - sx, p[1] - sy) > a["r0"]]
            touche = next((b[0] for (px, py) in dehors for b in B if not b[0].startswith("noeud")
                           and b[1] - m < px < b[3] + m and b[2] - m < py < b[4] + m), None)
            if touche:
                yield f"arc vers {a['noeud']!r} traverse {touche!r}"
            for nom, x, y, r in self.cercles:  # aucun nœud qui n'est pas le sien : ni traversé, ni touché, ni frôlé
                if nom != a["noeud"]:
                    ecart = min(math.hypot(px - x, py - y) for px, py in a["pts"]) - r - a["sw"] / 2
                    if ecart < ECART_NOEUD:
                        yield f"arc vers {a['noeud']!r} à {ecart:.1f} du nœud {nom!r}"
            loin = [p for p in a["pts"][::2] if math.hypot(p[0] - sx, p[1] - sy) >= R_BRANCHES]
            for b in self.arcs[k + 1:]:  # branches du même centre : distinctes dès la sortie de l'anneau
                if not isinstance(b, dict) or b["depart"] != a["depart"]:
                    continue
                loin_b = [p for p in b["pts"][::2] if math.hypot(p[0] - sx, p[1] - sy) >= R_BRANCHES]
                ecart = min((math.hypot(p[0] - q[0], p[1] - q[1]) for p in loin for q in loin_b), default=99.0) \
                    - (a["sw"] + b["sw"]) / 2
                if ecart < ECART_BRANCHES:
                    yield f"branches {a['noeud']!r} et {b['noeud']!r} à {ecart:.1f}"

    def defauts_arcs_rognes(self, B):
        """Arcs de og_ressources_figures : listes de points déjà rognées aux deux nœuds qu'ils relient. Les nœuds d'un arc
        se reconnaissent à la géométrie (centre à moins du demi-côté de sa boîte plus 18 unités d'un bout). Trois règles :
        aucun texte touché (marge d'origine, 3 unités) ; aucun autre nœud frôlé ; deux arcs qui partent du même nœud
        ou y arrivent, distincts à R_BRANCHES de son centre et au-delà (14/12/2026 : le contrôle ignorait les nœuds, et
        les flèches en éventail de « Dette technologique » et du schéma de l'anthropie partaient confondues)."""
        noeuds = [((b[1] + b[3]) / 2, (b[2] + b[4]) / 2, (b[3] - b[1]) / 2, b[0]) for b in B if b[0].startswith("noeud")]
        rognes = [a for a in self.arcs if not isinstance(a, dict) and a]

        def siens(pts):
            return [n for n in noeuds for bx, by in (pts[0], pts[-1]) if math.hypot(bx - n[0], by - n[1]) < n[2] + 18]

        for k, pts in enumerate(rognes):
            touche = next((b[0] for (px, py) in pts for b in B if not b[0].startswith("noeud")
                           and b[1] - 3 < px < b[3] + 3 and b[2] - 3 < py < b[4] + 3), None)
            if touche:
                yield f"arc {k} traverse {touche!r}"
            propres = siens(pts)
            for n in noeuds:
                if n not in propres:
                    ecart = min(math.hypot(px - n[0], py - n[1]) for px, py in pts) - n[2] - 1.1
                    if ecart < ECART_NOEUD:
                        yield f"arc {k} à {ecart:.1f} du nœud {n[3]!r}"
            for j in range(k + 1, len(rognes)):
                for n in set(propres) & set(siens(rognes[j])):  # nœud commun : départ ou arrivée partagés
                    la = [p for p in pts[::2] if math.hypot(p[0] - n[0], p[1] - n[1]) >= R_BRANCHES]
                    lb = [p for p in rognes[j][::2] if math.hypot(p[0] - n[0], p[1] - n[1]) >= R_BRANCHES]
                    ecart = min((math.hypot(p[0] - q[0], p[1] - q[1]) for p in la for q in lb), default=99.0) - 2.2
                    if ecart < ECART_BRANCHES:
                        yield f"arcs {k} et {j} à {ecart:.1f} près du nœud {n[3]!r}"


# Éventail des branches (14/12/2026) : deux branches voisines partent à PAS_DEPART au moins l'une de l'autre (7 unités
# d'écart à 36 du centre) ; chacune part entre l'horizontale et sa corde, pour que toutes s'infléchissent dans le même
# sens, comme les courbes d'origine (tension) ; reg.kappa : la part de la corde prise d'elle-même.
PAS_DEPART, DROIT = math.radians(16), math.radians(12)


def tension(corde: float) -> float:
    """Départ le plus proche de la corde permis : toute la corde sous DROIT (un rayon presque horizontal se lit de même,
    droit ou courbe : quatre repères par côté autour de « Pourquoi obéit-on ? ») ; au-delà, 85 % de ce qui dépasse
    (une branche montante devenue droite rompait la famille des courbes, « L'écriture », essai du 14/12/2026)."""
    c = abs(corde)
    return math.copysign(c - 0.15 * max(0.0, c - DROIT), corde)


def bezier(cx, cy, qx, qy, nx, ny, n=120) -> list[tuple[float, float]]:
    return [((1 - t) ** 2 * cx + 2 * (1 - t) * t * qx + t * t * nx, (1 - t) ** 2 * cy + 2 * (1 - t) * t * qy + t * t * ny)
            for t in (s / n for s in range(n + 1))]


def point_de_controle(cx, cy, nx, ny, angle) -> tuple[float, float]:
    """Sur la demi-droite de départ, aux 7/10 de l'écart horizontal : la courbe garde la flèche des courbes d'origine."""
    dx = (nx - cx) * 0.7
    return cx + dx, cy + abs(dx) * math.tan(angle)


def departs(cx, cy, pos, obstacles, r0, kappa) -> tuple[list[float], str, float]:
    """Angles de départ des branches d'un côté (0 : horizontale vers l'extérieur, positif vers le bas), repères donnés
    du haut vers le bas ; rend aussi le défaut éventuel et l'écart total à l'éventail naturel, en degrés.
    Jusqu'au 14/12/2026 toutes partaient à l'horizontale, superposées, et la plus basse, contournant le libellé central,
    balayait le repère du milieu (« L'écriture » : l'arc du Sūtra du Diamant traversait le nœud de Platon). Désormais :
    chaque branche part entre l'horizontale et sa corde (tension), kappa de sa corde si rien ne l'en empêche ; une
    branche descendante, au plus à la pente qui laisse dégagé le libellé central, sous le centre ; deux voisines écartées
    de PAS_DEPART au moins, l'éventail naturel ramené dans les bornes que cet écart laisse atteignables (calcul exact :
    deux passes). Bornes incompatibles : défaut nommé, la recherche essaie une autre disposition des repères."""
    m, bornes, nat = ECART_TEXTE + 1.3 + 1, [], []  # demi-trait le plus épais, et une unité de jeu
    for nx, ny in pos:
        corde = math.atan2(ny - cy, abs(nx - cx))
        lo, hi = (tension(corde), 0.0) if corde <= 0 else (0.0, tension(corde))
        while hi >= 0 and corde > 0:  # la plus forte pente qui laisse dégagé le libellé central
            qx, qy = point_de_controle(cx, cy, nx, ny, hi)
            if not any(b[1] - m < px < b[3] + m and b[2] - m < py < b[4] + m for b in obstacles
                       for px, py in bezier(cx, cy, qx, qy, nx, ny, 60) if math.hypot(px - cx, py - cy) > r0):
                break
            hi -= math.radians(1)
        bornes.append((lo, hi))
        nat.append(min(max(kappa * corde, lo), hi))
    if any(lo > hi + 1e-9 for lo, hi in bornes):
        return nat, "branche descendante : aucune pente ne contourne le libellé central", 0.0
    n = len(bornes)  # bornes atteignables, exactes : la plus haute possible (L) et la plus basse possible (U) de chaque
    L, U = [0.0] * n, [0.0] * n  # branche, l'écart de PAS_DEPART tenu avec toutes les autres
    for i in range(n):
        L[i] = bornes[i][0] if i == 0 else max(bornes[i][0], L[i - 1] + PAS_DEPART)
    for i in range(n - 1, -1, -1):
        U[i] = bornes[i][1] if i == n - 1 else min(bornes[i][1], U[i + 1] - PAS_DEPART)
    if any(L[i] > U[i] + 1e-9 for i in range(n)):
        return nat, "éventail impossible : branches voisines à moins de 16° au départ", 0.0
    a = []  # l'éventail naturel ramené dans les bornes atteignables, du haut vers le bas (L[i] <= a[i] <= U[i] tenu)
    for i in range(n):
        a.append(max(min(max(nat[i], L[i]), U[i]), a[-1] + PAS_DEPART if a else -math.pi))
    return a, "", sum(abs(x - y) for x, y in zip(a, nat)) * 180 / math.pi


def arc(d: Dessin, cx, cy, nx, ny, typ: str, angle: float, noeud: str, rn: float) -> None:
    """Branche du centre vers un repère : courbe de Bézier quadratique qui quitte le centre sous son angle (departs)."""
    qx, qy = point_de_controle(cx, cy, nx, ny, angle)
    tiret = TRAITS[typ]
    sw = 2.6 if tiret else 2
    d.el.append(f'<path d="M {cx:.1f},{cy:.1f} Q {qx:.1f},{qy:.1f} {nx:.1f},{ny:.1f}" fill="none" stroke="{BLEU}" '
                f'stroke-opacity="0.6" stroke-width="{sw}"{tiret}/>')
    d.arcs.append({"noeud": noeud, "depart": (cx, cy), "r0": rn + 9 + 1.5, "sw": sw,
                   "pts": bezier(cx, cy, qx, qy, nx, ny)})


def constellation(d: Dessin, e: dict, ox, oy, W, H, t_genre, t_lib, t_centre, marge, reg, titres=True) -> None:
    n, date = int(e["escale"]), str(e["date_repere"])
    avant = sorted([r for r in e["renvois"] if int(r["escale"]) < n], key=lambda r: int(r["escale"]))
    apres = sorted([r for r in e["renvois"] if int(r["escale"]) > n], key=lambda r: int(r["escale"]))
    if not avant and not apres:
        fx, cotes = 0.5, []
    elif avant and apres:
        fx, cotes = 0.5, [(avant, 0.5 - reg.ecart), (apres, 0.5 + reg.ecart)]
    elif avant:
        fx, cotes = 0.74, [(avant, 0.74 - 1.4 * reg.ecart)]
    else:
        fx, cotes = 0.26, [(apres, 0.26 + 1.4 * reg.ecart)]
    cx, cy, rn = ox + W * fx, oy + H * reg.hauteur, 15
    d.el.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rn + 9}" fill="none" stroke="{OR}" stroke-width="3"/>')
    d.el.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rn - 3}" fill="{BLEU}"/>')
    d.boites.append(("noeud escale", cx - rn - 10, cy - rn - 10, cx + rn + 10, cy + rn + 10))
    yl = cy + rn + 14 + reg.air + t_centre  # sous le départ des arcs
    d.texte(cx, yl, f"Escale {n}", "inter", t_centre, 650, BLEU, "middle", etiquette="libelle escale")
    d.texte(cx, yl + t_centre * 1.25, date, "newsreader", round(t_centre * 1.15), 600, BLEU, "middle",
            etiquette="date escale")
    for liste, fxs in cotes:
        k, gauche = len(liste), int(liste[0]["escale"]) < n
        blocs = []
        for i, r in enumerate(liste):
            nx = ox + W * fxs + (W * reg.decal if (i % 2 and k > 2) else 0) * (1 if gauche else -1)
            if gauche:
                xa, ancre, dispo = nx - rn - 10, "end", nx - rn - 10 - (ox + marge)
            else:
                xa, ancre, dispo = nx + rn + 10, "start", ox + W - marge - (nx + rn + 10)
            lignes = couper(typo(r["titre"]), "inter", t_lib, 500, dispo) if titres else []
            blocs.append((r, nx, xa, ancre, lignes, t_genre * 1.2 + t_lib * 1.18 * len(lignes)))
        if k == 1:
            ys = [oy + max(H * 0.22, blocs[0][5] / 2 + 2)]
        else:  # hauteurs réelles des étiquettes : blocs empilés à écarts égaux, le nœud au milieu du sien
            ecart_v, y0, ys = (H - sum(b[5] for b in blocs)) / k, 0.0, []
            if ecart_v < AIR_LIBELLES * t_lib:
                d.fautes.append(f"libellés serrés : {ecart_v:.1f} entre deux blocs")
            y0 = oy + ecart_v / 2
            for b in blocs:
                ys.append(y0 + b[5] / 2)
                y0 += b[5] + ecart_v
        centre = [b for b in d.boites if b[0] in ("libelle escale", "date escale")]
        angles, faute, ecart_ev = departs(cx, cy, [(b[1], y) for b, y in zip(blocs, ys)], centre, rn + 10.5, reg.kappa)
        d.fautes += [faute] if faute else []
        d.ecart_eventail += ecart_ev
        for (r, nx, xa, ancre, lignes, h), ny, angle in zip(blocs, ys, angles):
            arc(d, cx, cy, nx, ny, r["type"], angle, f"noeud {r['escale']}", rn)
            # groupe du renvoi : layouts/shortcodes/escale-renvois.html en fait un lien si l'escale visée a sa page
            d.el.append(f'<g class="renvoi" data-escale="{r["escale"]}">')
            d.el.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="{rn}" {NOEUD}/>')
            d.boites.append((f"noeud {r['escale']}", nx - rn, ny - rn, nx + rn, ny + rn))
            d.cercles.append((f"noeud {r['escale']}", nx, ny, rn + 1))
            y = ny - h / 2 + t_genre * 0.9
            d.texte(xa, y, f"{NOMS[r['type']]} {r['escale']}", "inter", t_genre, 650, GENRE, ancre)
            for j, l in enumerate(lignes):
                d.texte(xa, y + t_genre * 1.2 + t_lib * 1.18 * j + 2, l, "inter", t_lib, 500, LIBELLE, ancre)
            d.el.append(f'</g><!--/renvoi-{r["escale"]}-->')


def route(d: Dessin, e: dict, ages: list[dict], x0, x1, y, t_age, t_bouts) -> None:
    n, gap = int(e["escale"]), 6
    total, x = x1 - x0 - gap * (len(ages) - 1), float(x0)
    nb = ages[-1]["a"]
    for a in ages:
        w = total * (a["a"] - a["de"] + 1) / nb
        dedans = a["de"] <= n <= a["a"]
        d.el.append(f'<line x1="{x:.1f}" y1="{y}" x2="{x + w:.1f}" y2="{y}" stroke="{BLEU if dedans else SEG}" '
                    f'stroke-width="{6 if dedans else 3}" stroke-linecap="round"/>')
        if dedans:
            xm = x + w * (n - a["de"] + 0.5) / (a["a"] - a["de"] + 1)
            d.el.append(f'<circle cx="{xm:.1f}" cy="{y}" r="12" fill="#FFFFFF" stroke="{OR}" stroke-width="2.5"/>')
            d.el.append(f'<circle cx="{xm:.1f}" cy="{y}" r="6.5" fill="{BLEU}"/>')
            d.boites.append(("noeud repere de route", xm - 14, y - 14, xm + 14, y + 14))  # « 250 » touchait l'or (escale 233)
            la = largeur(a["nom"], "inter", t_age, 650) + 0.12 * t_age * (len(a["nom"]) - 1)
            xc = min(max(x + w / 2, x0 + la / 2), x1 - la / 2)
            d.texte(xc, y + 14 + t_age, a["nom"], "inter", t_age, 650, BLEU, "middle", espace=0.12, etiquette="age")
        x += w + gap
    if t_bouts:
        d.texte(x0, y - 24, "1", "inter", t_bouts, 600, GENRE, "start", etiquette="bout 1")
        d.texte(x1, y - 24, str(nb), "inter", t_bouts, 600, GENRE, "end", etiquette="bout fin")


class Reglage(NamedTuple):
    ecart: float     # distance horizontale des colonnes de repères au centre (fraction de la largeur)
    air: float       # descente du libellé central
    decal: float     # décalage vers le centre du repère du milieu (rang impair, plus de deux repères d'un côté)
    hauteur: float   # hauteur du centre (fraction de la hauteur de la constellation)
    kappa: float     # part de la corde prise d'elle-même par le départ d'une branche (departs)


# Ordre de préférence (chercher) : le moins de lignes d'étiquettes ; puis l'éventail le plus proche de l'éventail
# naturel, par pas de 5° ; puis l'ordre de la liste : centre aux 0,40 de la hauteur (composition d'origine) avant 0,46,
# repère du milieu rapproché du centre (0,045, composition d'origine) avant la colonne droite, libellé central au plus
# près du centre d'abord, écart de 0,20 d'abord. Produit complet des écarts et des descentes du libellé central (jusqu'au
# 14/12/2026, huit couples choisis à la main : il manquait 0,20 avec le libellé plus bas, seule disposition où la
# branche basse contourne « L'écriture » sans couper « Sūtra / du Diamant » ni « Six critères », au téléphone).
BASE = [(e, a) for a in (0, 14, 28, 40, 52, 64) for e in (0.20, 0.17, 0.23, 0.14, 0.26)]
REGLAGES = [Reglage(e, a, dc, h, 0.4) for h in (0.40, 0.46) for dc in (0.045, 0.0) for e, a in BASE]
# Palier de secours, essayé seulement si rien ne passe : départs au plus près de la corde (tension). Une branche partie
# trop à plat balaie le repère voisin rapproché du centre (Machiavel et Hobbes, au téléphone, essai du 14/12/2026).
SECOURS = [r._replace(kappa=1.0) for r in REGLAGES]


def chercher(dessiner, W, H) -> tuple[Dessin, list[str]]:
    """Premier réglage sans collision, libellés à leur taille puis réduits de 3 px (un mot long ne se coupe pas :
    « Décolonisation », essai sur le livre du 11/12/2026) ; sinon le premier essai et ses défauts. « Sans collision »
    comprend, depuis le 14/12/2026, les arcs : aucun nœud étranger frôlé, branches distinctes dès la sortie de
    l'anneau, aucun texte touché (Dessin.controle)."""
    for palier in (REGLAGES, SECOURS):
        bons = []
        for reduc in (0, 3):
            for i, reg in enumerate(palier):
                d = Dessin()
                dessiner(d, reg, reduc)
                if next(d.defauts(W, H), None) is None:  # le moins de lignes d'étiquettes (« John Stuart Mill » d'un
                    bons.append((len(d.boites) + (1 if reduc else 0), reduc, round(d.ecart_eventail / 5), i, d))  # tenant),
        if bons:  # une réduction de 3 px valant une coupure ; puis l'éventail le plus naturel (par 5°) ; puis l'ordre
            return min(bons, key=lambda b: b[:4])[4], []  # brut-ok: choix d'une mise en page, aucune donnée publiée
    d = Dessin()
    dessiner(d, REGLAGES[0], 0)
    return d, d.controle(W, H)


def svg_page(d: Dessin, W, H, version: str, famille: str = "escale-constellation") -> str:
    """SVG en ligne de la page : largeur de la colonne, polices de la page ; deux versions (bureau, téléphone) dans le même
    document. Fond blanc opaque (règle du site du 11/11/2026, « toute figure a un fond blanc opaque », et direction
    « Constellation », « fond blanc pur ») : sans lui, les traits du motif de la page (background-anthropie) croisaient
    nœuds et branches, sur ordinateur (correction du 14/12/2026)."""
    return (f'<svg class="{famille}__{version}" viewBox="0 0 {W} {H}" focusable="false">' + DEFS
            + f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>' + "".join(d.el) + "</svg>")


def svg(d: Dessin, W, H, cadre=False) -> str:
    bord = (f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" fill="none" stroke="{BORDURE}" stroke-width="2"/>'
            if cadre else "")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{DEFS}'
            f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>{bord}' + "".join(d.el) + "</svg>")


def lignes_titre(titre: str) -> tuple[int, list[str]]:
    """Titre entier, jamais amputé (le sous-titre porte le propos : « engagement et innovation en histoire »).
    Le retour après le deux-points d'abord (titre, puis sous-titre), coupe équilibrée ; puis la plus grande taille, une
    quatrième ligne comptant pour 4 px de moins (« Hugo… » : 48 px en trois lignes plutôt que 52 px en quatre) ; arrêt
    nommé si rien ne tient à 36 px."""
    t, cands = typo(titre), []
    for taille in (52, 48, 44, 40, 36):
        variantes = []
        if "\u202f: " in t:
            a, b = t.split("\u202f: ", 1)
            variantes.append((0, couper(a + "\u202f:", "newsreader", taille, 620, 540)
                              + couper(b, "newsreader", taille, 620, 540)))
        variantes.append((1, couper(t, "newsreader", taille, 620, 540)))
        for prio, li in variantes:
            if len(li) <= 4 and all(largeur(x, "newsreader", taille, 620) <= 540 for x in li) \
                    and 128 + taille + taille * 1.16 * (len(li) - 1) + 52 <= 424:
                cands.append((prio, -(taille - (4 if len(li) == 4 else 0)), len(li), taille, li))
    if not cands:
        raise ValueError(f"titre trop long pour la carte, même à 36 px : {titre!r}")
    c = min(cands, key=lambda c: c[:3])  # brut-ok: choix d'une coupe de titre (priorité, taille, lignes), aucune donnée publiée
    return c[3], c[4]


def carte(titre: str, e: dict, ages: list[dict]) -> tuple[str, list[str]]:
    W, H = 1200, 630
    try:
        taille, lignes = lignes_titre(titre)
    except ValueError as x:
        return "", [str(x)]

    # La constellation prend la place que le titre laisse (titre court : plus de place aux renvois, « John Stuart Mill »
    # d'un tenant) ; quand elle empiète sur la colonne du surtitre, elle passe dessous.
    tw = max([largeur(x, "newsreader", taille, 620) for x in lignes] + [largeur("Texte intégral, en accès libre.", "newsreader", 26, 400, True)])
    ox = max(500, min(630, round(70 + tw + 60)))
    oy = 40 if ox >= 620 else 112
    sur = f"L’ODYSSÉE DES IDÉES · ESCALE {e['escale']} · {str(e['date_repere']).upper()}"
    t_sur = next((t for t in (22, 21, 20, 19, 18) if largeur(sur, "inter", t, 650) + 0.1 * t * (len(sur) - 1) <= 540), 18)

    def dessiner(d: Dessin, reg, reduc):  # surtitre dans la colonne du titre (escale 27, « v. −336/−335 »)
        d.texte(70, 92, sur, "inter", t_sur, 650, SURTITRE, espace=0.1, etiquette="surtitre")
        y = 128 + taille
        for li in lignes:
            d.texte(70, y, li, "newsreader", taille, 620, BLEU, etiquette="titre")
            y += taille * 1.16
        d.texte(70, y - taille * 1.16 + 52, "Texte intégral, en accès libre.", "newsreader", 26, 400, ACCROCHE,
                italique=True, etiquette="accroche")
        constellation(d, e, ox, oy, 1180 - ox, 424 - oy, 23 - reduc, 26 - reduc, 23, 0, reg)
        route(d, e, ages, 70, 1130, 474, 23, 23)
        d.el.append(f'<line x1="70" y1="540" x2="1130" y2="540" stroke="#9AA8BD" stroke-width="1.5"/>')
        d.texte(70, 588, "Stéphane Lalut", "inter", 27, 600, BLEU, etiquette="signature")
        d.texte(1130, 588, "stephane-lalut.com", "inter", 22, 500, DOMAINE, "end", etiquette="domaine")

    d, err = chercher(dessiner, W, H)
    return svg(d, W, H, cadre=True), err


def vignette(e: dict, ages: list[dict], telephone=False, temoin=False) -> tuple[str, list[str]]:
    d, err = dessin_vignette(e, ages, telephone, temoin)
    return svg(d, 720, 378), err


def dessin_vignette(e: dict, ages: list[dict], telephone=False, temoin=False) -> tuple[Dessin, list[str]]:
    """Dessin commun à la vignette d'index et à la constellation de la page de l'escale (même grammaire, mêmes tailles :
    la colonne du texte fait 536 à 664 px à partir de 600 px d'écran, 280 à 559 px en dessous)."""
    W, H = 720, 378

    def dessiner(d: Dessin, reg, reduc):
        if telephone:  # 32 px, soit 12 px à 277 px de large ; la nature et le numéro des renvois, sans leur titre
            constellation(d, e, 24, 10, 672, 262, 32, 32, 32, 6, reg, titres=False)
            route(d, e, ages, 44, 676, 318, 32, 0)
        else:
            constellation(d, e, 24, 12, 672, 278, 24 - reduc, 25 - reduc, 25, 6, reg)
            route(d, e, ages, 44, 676, 326, 23, 23)
        if temoin:  # copie exacte de la boîte du libellé de l'escale : chevauchement certain, quel que soit le réglage
            d.boites.append(("temoin", *next(x for x in d.boites if x[0] == "libelle escale")[1:]))

    return chercher(dessiner, W, H)


def charger_ages() -> list[dict]:
    a = json.loads(AGES_JSON.read_text(encoding="utf-8"))["ages"]
    if a[0]["de"] != 1 or any(a[i]["a"] + 1 != a[i + 1]["de"] for i in range(len(a) - 1)):
        sys.exit(f"ARRET : {AGES_JSON.name} : âges non contigus depuis l'escale 1")
    return a


def pages() -> list[tuple[Path, dict]]:
    out = []
    for f in sorted(CONTENT.rglob("*.md")):
        if f.name.endswith(".en.md"):
            continue
        t = f.read_text(encoding="utf-8")
        if not t.startswith("---") or "\nextrait:" not in t:
            continue
        fm = yaml.safe_load(t.split("---", 2)[1])
        if isinstance(fm, dict) and fm.get("extrait"):
            out.append((f, fm))
    return out


def verifier(f: Path, fm: dict, ages: list[dict]) -> dict:
    e = fm["extrait"]
    if e.get("livre") != "lodyssee-des-idees":
        sys.exit(f"ARRET : {f} : livre {e.get('livre')!r} sans route des âges (data/odyssee_ages.json ne vaut que pour "
                 "L'Odyssée) ; généraliser au premier extrait d'un autre livre (point 8 du modèle)")
    n = int(e["escale"])
    age = next(a["nom"] for a in ages if a["de"] <= n <= a["a"])
    if str(e.get("periode", "")).upper() != age:
        sys.exit(f"ARRET : {f} : periode {e.get('periode')!r} != âge du livre {age!r} pour l'escale {n}")
    for r in e["renvois"]:
        if r["type"] not in NOMS:
            sys.exit(f"ARRET : {f} : renvoi de type {r['type']!r}")
    if not re.fullmatch(r"images/og-[\w-]+\.jpg", str(fm.get("og_image", ""))):
        sys.exit(f"ARRET : {f} : og_image {fm.get('og_image')!r} hors de la forme images/og-X.jpg")
    return e


def rendre(travaux: list[tuple[Path, str, int, int]]) -> None:
    from PIL import Image
    from playwright.sync_api import sync_playwright
    css = "".join(
        f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,"
        f"{base64.b64encode((FONTS / d / fic).read_bytes()).decode('ascii')}) format('woff2');font-weight:100 900;"
        f"font-style:{st};}}"
        for fam, d, fic, st in [("Inter", "inter", "Inter-Variable.woff2", "normal"),
                                ("Newsreader", "newsreader", "Newsreader-Variable.woff2", "normal"),
                                ("Newsreader", "newsreader", "Newsreader-Italic-Variable.woff2", "italic")])
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pg = nav.new_page(viewport={"width": 1200, "height": 630}, device_scale_factor=1)
        pg.set_content(f"<!DOCTYPE html><html><head><style>{css}html,body{{margin:0;background:#fff}}svg{{display:block}}"
                       "</style></head><body><span style='font:600 20px Newsreader'>a</span><span style='font:italic 20px "
                       "Newsreader'>a</span><span style='font:600 20px Inter'>a</span></body></html>")
        pg.evaluate("async () => { await document.fonts.ready; }")
        manque = pg.evaluate("() => ['600 48px Newsreader','italic 26px Newsreader','650 24px Inter','500 25px Inter']"
                             ".filter(f => !document.fonts.check(f))")
        if manque:
            sys.exit(f"ARRET : polices non chargées dans le navigateur : {manque}")
        for out, s, W, H in travaux:
            pg.set_viewport_size({"width": W, "height": H})
            pg.evaluate("s => { document.body.innerHTML = s; }", s)
            pg.evaluate("async () => { await document.fonts.ready; }")
            png = pg.screenshot(clip={"x": 0, "y": 0, "width": W, "height": H})
            Image.open(io.BytesIO(png)).convert("RGB").save(out, "JPEG", quality=90, optimize=True, progressive=True)
            print(f"  {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}")
        nav.close()


def essai_livre(csv_path: str, ages: list[dict]) -> int:
    """Géométrie des trois images pour chaque escale du livre : titres et renvois de l'inventaire (lus dans l'EPUB)."""
    nb_err, vus = 0, 0
    with open(csv_path, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f, delimiter=";"):
            renvois = []
            for x in [x.strip() for x in row["renvois"].split(" · ") if x.strip()]:
                m = re.match(r"(Fil|Écho|Contraste) (\d+) (.+)$", x)
                if not m:
                    print(f"  escale {row['escale']} : renvoi illisible {x!r}")
                    nb_err += 1
                    continue
                renvois.append({"type": m.group(1).lower(), "escale": int(m.group(2)), "titre": m.group(3)})
            e = {"escale": int(row["escale"]), "date_repere": row["date_repere"], "renvois": renvois}
            vus += 1
            for nom, (_, err) in (("carte", carte(row["titre"], e, ages)), ("vignette", vignette(e, ages)),
                                  ("téléphone", vignette(e, ages, telephone=True))):
                if err:
                    nb_err += 1
                    print(f"  escale {row['escale']} ({nom}) : {err[0]}" + (f" (+{len(err) - 1})" if len(err) > 1 else ""))
    print(f"essai sur le livre : {vus} escales, {nb_err} image(s) en défaut")
    return 1 if nb_err else 0


CONSTELLATIONS = ROOT / "data" / "escales_constellations.json"


def ecrire_constellations(ages: list[dict]) -> list[str]:
    """data/escales_constellations.json : pour chaque escale publiée, ses numéros de renvois (garde de fraîcheur du
    gabarit) et deux SVG, bureau et téléphone. Réécrit seulement s'il change."""
    out, erreurs = {}, []
    for f, fm in pages():
        e = verifier(f, fm, ages)
        (db, eb), (dt, et) = dessin_vignette(e, ages), dessin_vignette(e, ages, telephone=True)
        erreurs += [f"constellation {e['escale']} : {m}" for m in eb + et]
        out[str(e["escale"])] = {"renvois": [int(r["escale"]) for r in e["renvois"]],
                                 "bureau": svg_page(db, 720, 378, "bureau"), "telephone": svg_page(dt, 720, 378, "telephone")}
    if erreurs:
        return erreurs
    texte = json.dumps({"_source": "écrit par scripts/og_escales.py ; ne pas modifier à la main", **dict(sorted(out.items()))},
                       ensure_ascii=False, indent=1) + "\n"
    if not CONSTELLATIONS.exists() or CONSTELLATIONS.read_text(encoding="utf-8") != texte:
        CONSTELLATIONS.write_text(texte, encoding="utf-8", newline="\n")
        print(f"  data/{CONSTELLATIONS.name} : {len(out)} escale(s)")
    return []


# ---------- Constellations des idées : pages à `constellation:` (« Idées et méthode », auteur 11/12/2026) ----------
# Arbitrage : D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-11_IDEES_METHODE_PILOTE_arbitrage.md. Même
# grammaire que les escales ; chaque repère : un libellé principal (auteur, notion, fonction), un second niveau (ressort,
# date), un trait (fil = filiation, écho = écho ou réappropriation, contraste = opposition) et l'ancre de sa section.
# Repères déclarés dans le front matter (chaque fragment vérifié dans la section de son ancre) ou dérivés du contenu
# (`derive: ressorts` : tableau des ressorts et titres datés ; `derive: verdicts` : verdicts des entrées de citations).
IDEES = ROOT / "data" / "idees_constellations.json"
LEGENDE = {"fil": "filiation", "écho": "écho, réappropriation", "contraste": "opposition"}


def cle_page(f: Path) -> str:
    """Clé d'une page dans data/idees_constellations.json : le nom de la page, suivi de « |en » pour sa version anglaise
    (les versions anglaises ont leur constellation depuis le 11/12/2026, dans les mots de la page anglaise)."""
    return f.parent.name + ("|en" if f.name.endswith(".en.md") else "")


def langue(f: Path) -> str:
    return "en" if f.name.endswith(".en.md") else "fr"


def pages_idees() -> list[tuple[Path, dict, str]]:
    out = []
    for f in sorted(CONTENT.rglob("*.md")):
        t = f.read_text(encoding="utf-8")
        if t.startswith("---") and "\nconstellation:" in t:
            fm = yaml.safe_load(t.split("---", 2)[1])
            if isinstance(fm, dict) and fm.get("constellation"):
                out.append((f, fm, t.split("---", 2)[2]))
    return out


def plat(s: str) -> str:
    """Texte lu comme le lecteur le voit : balises, codes de gabarit et adresses des liens Markdown retirés (un renvoi posé
    sur un mot ne coupe pas la phrase qui le porte : « four [coupled cost registers](…) », 11/12/2026)."""
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", str(s))
    s = html.unescape(re.sub(r"<[^>]+>|\{\{[^}]*\}\}", "", s)).replace("’", "'").replace("*", "").replace("ᵉ", "e")
    return re.sub(r"[\s\u00a0\u202f]+", " ", s).lower()


def ancre_auto(titre: str) -> str:
    """Ancre que Hugo donne à un titre sans {#…} (« L'infrastructure : publier… » → « linfrastructure-publier-… »)."""
    t = html.unescape(titre).replace("\u00a0", " ").replace("\u202f", " ").lower()
    return re.sub(r"\s+", "-", re.sub(r"[^\w\s-]", "", t).strip())


def sections(corps: str) -> dict[str, str]:
    out, cle, buf = {}, None, []
    for ligne in corps.split("\n"):
        m = re.match(r"^##\s+(.*?)\s*(?:\{#([^}]+)\})?\s*$", ligne)
        if m:
            if cle:
                out[cle] = "\n".join(buf)
            cle, buf = m.group(2) or ancre_auto(m.group(1)), [ligne]
        elif cle:
            buf.append(ligne)
    if cle:
        out[cle] = "\n".join(buf)
    return out


def derive_ressorts(corps: str) -> list[dict]:
    titres = {m.group(1): ((m.group(2) or "").strip(), m.group(3))
              for m in re.finditer(r"^## (\d{4}(?:-\d{4})?)(?: · ([^&{]+?))?&nbsp;:.*?\{#([^}]+)\}", corps, re.M)}
    lignes = re.findall(r'<td data-label="Ressort">([^<(]*)\(([^)]*)\)</td>', corps)
    if len(lignes) < 3:
        raise ValueError("tableau des ressorts introuvable ou trop court")
    out = []
    for ressort, dates in lignes:
        ressort = ressort.strip().replace("'", "’")
        date = dates.split(",")[-1].strip()  # « −1200, 1513 » : −1200, horizon mythique de la devise, n'est pas un auteur
        if date not in titres:
            raise ValueError(f"aucune section datée {date} pour le ressort « {ressort} »")
        nom, ancre = titres[date]
        second = f"{ressort[0].lower()}{ressort[1:]}, {date}" if nom else date
        out.append({"principal": nom or ressort, "second": second, "trait": "fil", "ancre": ancre, "carte": bool(nom)})
    return out


def derive_verdicts(corps: str) -> tuple[list[dict], str]:
    out, total, etab = [], 0, 0
    for s in re.split(r"^(?=## )", corps, flags=re.M):
        st = re.findall(r'statut="?([a-z]+)', s)
        m = re.match(r"## (.*?)\s*\{#([^}]+)\}", s)
        if not st or not m:
            continue
        auteur = html.unescape(m.group(1)).split("\u00a0")[0].split(" :")[0].strip()
        e = st.count("etablie")
        out.append({"principal": auteur, "second": f"{e} sur {len(st)} établie{'s' if e > 1 else ''}", "trait": "fil",
                    "ancre": m.group(2), "carte": True})
        total, etab = total + len(st), etab + e
    if not total:
        raise ValueError("aucun verdict lu")
    return out, f"{etab} établies sur {total}"


def lire_idees(f: Path, fm: dict, corps: str) -> dict:
    c, secs = fm["constellation"], sections(corps)
    texte = plat(" ".join([corps, str(fm.get("description", "")), str(fm.get("chapo", "")), fm["title"]]))

    def present(x: str, dans: str, ou: str) -> None:
        for frag in re.split(r"\s?: |, ", x):  # deux-points français (avec espace avant) et anglais (sans)
            frag = plat(frag.strip().strip(".").strip("«» "))
            if frag and frag not in dans:
                raise ValueError(f"« {frag} » absent {ou}")

    derive = c.get("derive")
    if derive == "ressorts":
        rep, centre = derive_ressorts(corps), c["centre"]
    elif derive == "verdicts":
        rep, centre = derive_verdicts(corps)
    elif derive:
        raise ValueError(f"dérivation inconnue {derive!r}")
    else:
        centre = c["centre"]
        rep = [{"principal": r["principal"], "second": r.get("second", ""), "trait": r.get("trait", "fil"),
                "ancre": r["ancre"], "carte": r.get("carte", True)} for r in c["reperes"]]
        for r in rep:  # chaque fragment se lit dans la section de son ancre
            if r["ancre"] not in secs:
                raise ValueError(f"ancre #{r['ancre']} absente de la page")
            present(r["principal"], plat(secs[r["ancre"]]), f"de la section #{r['ancre']}")
            present(r["second"], plat(secs[r["ancre"]]), f"de la section #{r['ancre']}")
    for r in rep:
        if r["ancre"] not in secs or r["trait"] not in TRAITS:
            raise ValueError(f"repère « {r['principal']} » : ancre ou trait inconnus")
    present(c["accroche"], texte, "du texte de la page (accroche)")
    if derive != "verdicts":
        present(centre, texte, "du texte de la page (centre)")
    if len(rep) < 3:
        raise ValueError("moins de trois repères : pas de constellation, un visuel simple (arbitrage du 11/12/2026)")
    cle = f"derive:{derive}" if derive else "".join(f"{r['principal']}|{r.get('second', '')}|{r['ancre']};" for r in c["reperes"])
    return {"centre": centre, "accroche": c["accroche"], "reperes": rep, "mobile": c.get("mobile", "principal"), "cle": cle,
            "page": cle_page(f)}


def blocs_corpus(lang: str = "fr") -> list[tuple[str, str, int]]:
    """Les blocs de /ressources/ dans la langue (index et pages de cette langue) ; en anglais, les blocs sans page anglaise
    ne figurent pas."""
    en = lang == "en"
    idx = yaml.safe_load((CONTENT / "ressources" / ("_index.en.md" if en else "_index.md")).read_text(encoding="utf-8")
                         .split("---", 2)[1])
    compte = {b["id"]: 0 for b in idx["blocs"]}
    for f in CONTENT.rglob("*.md"):
        if f.name.endswith(".en.md") != en:
            continue
        t = f.read_text(encoding="utf-8")
        m = re.search(r'^\s+bloc:\s*"?([\w-]+)', t, re.M)
        if t.startswith("---") and m and m.group(1) in compte:
            compte[m.group(1)] += 1
    return [(b["id"], (b.get("titre_barre") or b["titre"]).upper(), compte[b["id"]]) for b in idx["blocs"]
            if compte[b["id"]] or not en]


def constellation_idees(d, centre, noeuds, ox, oy, W, H, t_sec, t_pri, t_centre, marge, reg, complet=True,
                        air_libelles=None):
    """noeuds : (principal, second, trait, ancre). Chaque repère est un lien vers sa section (figure de la page)."""
    k = len(noeuds)
    gauche, droite = noeuds[:(k + 1) // 2], noeuds[(k + 1) // 2:]
    cotes = ([(gauche, 0.5 - reg.ecart, True), (droite, 0.5 + reg.ecart, False)] if droite
             else [(gauche, 0.74 - 1.4 * reg.ecart, True)])
    cx, cy, rn = ox + W * (0.5 if droite else 0.74), oy + H * reg.hauteur, 14
    d.el.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rn + 9}" fill="none" stroke="{OR}" stroke-width="3"/>')
    d.el.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rn - 2}" fill="{BLEU}"/>')
    d.boites.append(("noeud centre", cx - rn - 10, cy - rn - 10, cx + rn + 10, cy + rn + 10))
    n0 = len(d.boites)
    for j, l in enumerate(couper(typo(centre), "inter", t_centre, 650, 165)):
        d.texte(cx, cy + rn + 16 + reg.air + t_centre + j * t_centre * 1.2, l, "inter", t_centre, 650, BLEU, "middle",
                etiquette=f"centre {j}")
    bl = d.boites[n0:]  # un bloc à marge : le centre ne frôle pas les nœuds
    d.boites[n0:] = [("centre", min(b[1] for b in bl) - 8, min(b[2] for b in bl) - 8, max(b[3] for b in bl) + 8,
                      max(b[4] for b in bl) + 8)]
    for liste, fxs, a_gauche in cotes:
        kk, blocs = len(liste), []
        for i, (pri, sec, typ, ancre_s) in enumerate(liste):
            nx = ox + W * fxs + (W * reg.decal if (i % 2 and kk > 2) else 0) * (1 if a_gauche else -1)
            if a_gauche:
                xa, ancre, dispo = nx - rn - 10, "end", nx - rn - 10 - (ox + marge)
            else:
                xa, ancre, dispo = nx + rn + 10, "start", ox + W - marge - (nx + rn + 10)
            lp = couper(typo(pri), "inter", t_pri, 600, dispo)
            ls = couper(typo(sec), "inter", t_sec, 500, dispo) if (complet and sec) else []
            blocs.append((lp, ls, typ, ancre_s, nx, xa, ancre, t_pri * 1.18 * len(lp) + t_sec * 1.2 * len(ls)))
        if kk == 1:
            ys = [oy + max(H * 0.22, blocs[0][7] / 2 + 2)]
        else:
            ev, ys = (H - sum(b[7] for b in blocs)) / kk, []
            if ev < (AIR_LIBELLES if air_libelles is None else air_libelles) * t_pri:
                d.fautes.append(f"libellés serrés : {ev:.1f} entre deux blocs")
            y0 = oy + ev / 2
            for b in blocs:
                ys.append(y0 + b[7] / 2)
                y0 += b[7] + ev
        angles, faute, ecart_ev = departs(cx, cy, [(b[4], y) for b, y in zip(blocs, ys)],
                                          [b for b in d.boites if b[0] == "centre"], rn + 10.5, reg.kappa)
        d.fautes += [faute] if faute else []
        d.ecart_eventail += ecart_ev
        for (lp, ls, typ, ancre_s, nx, xa, ancre, h), ny, angle in zip(blocs, ys, angles):
            arc(d, cx, cy, nx, ny, typ, angle, f"noeud {lp[0]}", rn)
            d.el.append(f'<a href="#{esc(ancre_s)}" tabindex="-1"><g class="repere">')
            d.el.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="{rn}" {NOEUD}/>')
            d.boites.append((f"noeud {lp[0]}", nx - rn, ny - rn, nx + rn, ny + rn))
            d.cercles.append((f"noeud {lp[0]}", nx, ny, rn + 1))
            y = ny - h / 2 + t_pri * 0.85
            for j, l in enumerate(lp):
                d.texte(xa, y + t_pri * 1.18 * j, l, "inter", t_pri, 600, LIBELLE, ancre)
            y += t_pri * 1.18 * (len(lp) - 1) + t_sec * 1.2
            for j, l in enumerate(ls):
                d.texte(xa, y + t_sec * 1.2 * j, l, "inter", t_sec, 500, GENRE, ancre)
            d.el.append("</g></a>")


def bande_corpus(d, blocs, courant, x0, x1, y, t_lab) -> None:
    """La place de la page dans le corpus : les blocs de /ressources/, longueurs au nombre de pages (signature discrète,
    pas une mesure d'importance)."""
    total, x, n = x1 - x0 - 6 * (len(blocs) - 1), float(x0), sum(c for _, _, c in blocs)
    for bid, nom, c in blocs:
        w, dedans = total * c / n, bid == courant
        d.el.append(f'<line x1="{x:.1f}" y1="{y}" x2="{x + w:.1f}" y2="{y}" stroke="{BLEU if dedans else SEG}" '
                    f'stroke-width="{5 if dedans else 2.5}" stroke-linecap="round"/>')
        if dedans:
            la = largeur(nom, "inter", t_lab, 650) + 0.12 * t_lab * (len(nom) - 1)
            d.texte(min(max(x + w / 2, x0 + la / 2), x1 - la / 2), y + 12 + t_lab, nom, "inter", t_lab, 650, BLEU,
                    "middle", espace=0.12, etiquette="bloc")
        x += w + 6


def legende_traits(d, types, x1, y, t) -> None:
    """Sens des traits, seulement quand ils ne sont pas tous des filiations."""
    if set(types) <= {"fil"}:
        return
    x = x1
    for typ in reversed([k for k in ("fil", "écho", "contraste") if k in types]):
        x -= d.texte(x, y, LEGENDE[typ], "inter", t, 500, GENRE, "end", etiquette=f"legende {typ}") + 10
        d.el.append(f'<line x1="{x - 34:.1f}" y1="{y - t * 0.32:.1f}" x2="{x:.1f}" y2="{y - t * 0.32:.1f}" stroke="{BLEU}" '
                    f'stroke-opacity="0.6" stroke-width="{2.6 if TRAITS[typ] else 2}"{TRAITS[typ]}/>')
        d.boites.append((f"legende trait {typ}", x - 34, y - t * 0.6, x, y))
        x -= 60


def noeuds_de(idee: dict, telephone=False) -> list[tuple]:
    rep = idee["reperes"]
    if telephone and idee["mobile"] == "second":  # au téléphone, le second niveau (chercheur : ORCID, Zenodo…)
        return [(r["second"], r["principal"], r["trait"], r["ancre"]) for r in rep]
    if telephone:  # au téléphone, ce qui nomme (« Leibniz », pas « Leibniz : un marbre veiné ») ; la ligne des repères garde tout
        return [(r["principal"].split(" : ")[0], r["second"], r["trait"], r["ancre"]) for r in rep]
    return [(r["principal"], r["second"], r["trait"], r["ancre"]) for r in rep]


def dessin_idees(idee: dict, blocs, courant, telephone=False, page=False) -> tuple[Dessin, list[str]]:
    """page : figure de tête, sans la bande des blocs (la ligne d'appartenance la dit juste au-dessus), 720 x 300 ; au
    téléphone, 340 puis 380 de haut si rien ne tient en 300 (« Pouvoir » : quatre repères par côté en 32 px, libellés
    serrés, 14/12/2026) ; la hauteur retenue est dans d.hauteur (svg_page)."""
    noeuds = noeuds_de(idee, telephone)
    if page:
        for H in (300, 340, 380) if telephone else (300,):
            def dessiner_page(d, reg, reduc, H=H):
                if telephone:
                    constellation_idees(d, idee["centre"], noeuds, 24, 8, 672, H - 16, 26, 32, 32, 6, reg, complet=False)
                else:
                    constellation_idees(d, idee["centre"], noeuds, 24, 8, 672, 286, 22 - reduc, 25 - reduc, 25, 6, reg)
            d, err = chercher(dessiner_page, 720, H)
            d.hauteur = H
            if not err:
                break
        return d, err
    exception = TOLERANCES_AIR.get((idee.get("page"), "telephone" if telephone else "bureau"))

    def dessiner(d, reg, reduc, air=None):
        if telephone:  # le libellé principal seul, 32 px sans réduction : 12,3 px à 277 px (vignette d’index), recette du 11/12
            constellation_idees(d, idee["centre"], noeuds, 24, 10, 672, 280, 26, 32, 32, 6, reg, complet=False,
                                air_libelles=air)
            bande_corpus(d, blocs, courant, 44, 676, 326, 32)
        else:
            constellation_idees(d, idee["centre"], noeuds, 24, 12, 672, 286, 22 - reduc, 25 - reduc, 25, 6, reg)
            bande_corpus(d, blocs, courant, 44, 676, 330, 22)
    d, err = chercher(dessiner, 720, 378)
    if exception and not err:
        print(f"  exception sans objet, à retirer de TOLERANCES_AIR : {idee['page']}, vignette téléphone")
    elif exception:  # exception déclarée : seule la règle d'air entre libellés est levée, toutes les autres tiennent
        d, err = chercher(lambda d, reg, reduc: dessiner(d, reg, reduc, air=exception), 720, 378)
        print(f"  exception déclarée (TOLERANCES_AIR) : {idee['page']}, vignette téléphone, libellés serrés")
    return d, err


def carte_idees(titre: str, idee: dict, blocs, courant, surtitre: str) -> tuple[str, list[str]]:
    taille, lignes = lignes_titre(titre)
    tw = max([largeur(x, "newsreader", taille, 620) for x in lignes] + [largeur(idee["accroche"], "newsreader", 26, 400, True)])
    ox = max(500, min(630, round(70 + tw + 60)))
    oy = 40 if ox >= 620 else 112
    noeuds = [n for n, r in zip(noeuds_de(idee), idee["reperes"]) if r["carte"]][:6]  # carte : six repères au plus
    types = [n[2] for n in noeuds]

    def dessiner(d, reg, reduc):
        d.texte(70, 92, surtitre, "inter", 20, 650, SURTITRE, espace=0.1, etiquette="surtitre")
        y = 128 + taille
        for li in lignes:
            d.texte(70, y, li, "newsreader", taille, 620, BLEU, etiquette="titre")
            y += taille * 1.16
        for j, la in enumerate(couper(typo(idee["accroche"]), "newsreader", 26, 400, 540)):
            d.texte(70, y - taille * 1.16 + 52 + j * 32, la, "newsreader", 26, 400, ACCROCHE, italique=True,
                    etiquette=f"accroche {j}")
        constellation_idees(d, idee["centre"], noeuds, ox, oy, 1180 - ox, 402 - oy, 22 - reduc, 25 - reduc, 23, 0, reg)
        legende_traits(d, types, 1180, 440, 19)
        bande_corpus(d, blocs, courant, 70, 1130, 478, 21)
        d.el.append('<line x1="70" y1="540" x2="1130" y2="540" stroke="#9AA8BD" stroke-width="1.5"/>')
        d.texte(70, 588, "Stéphane Lalut", "inter", 27, 600, BLEU, etiquette="signature")  # sans licence (auteur, 11/12)
        d.texte(1130, 588, "stephane-lalut.com", "inter", 22, 500, DOMAINE, "end", etiquette="domaine")
    d, err = chercher(dessiner, 1200, 630)
    return svg(d, 1200, 630, cadre=True), err


def ecrire_idees(blocs) -> tuple[list[str], list]:
    """data/idees_constellations.json (figure de tête des pages) ; rend aussi les idées lues, pour les images."""
    out, erreurs, lues = {}, [], []
    for f, fm, corps in pages_idees():
        try:
            idee = lire_idees(f, fm, corps)
        except ValueError as x:
            erreurs.append(f"{cle_page(f)} : {x}")
            continue
        courant = (fm.get("ressource") or {}).get("bloc")
        bl = blocs[langue(f)]
        (db, eb), (dt, et) = dessin_idees(idee, bl, courant, page=True), dessin_idees(idee, bl, courant, True, page=True)
        erreurs += [f"{cle_page(f)} (figure) : {m}" for m in eb + et]
        out[cle_page(f)] = {"cle": idee["cle"], "centre": idee["centre"],
                              "reperes": [{k: r[k] for k in ("principal", "second", "ancre")} for r in idee["reperes"]],
                              "bureau": svg_page(db, 720, db.hauteur, "bureau", "constellation-idees"),
                              "telephone": svg_page(dt, 720, dt.hauteur, "telephone", "constellation-idees")}
        lues.append((f, fm, idee, courant))
    if erreurs:
        return erreurs, lues
    texte = json.dumps({"_source": "écrit par scripts/og_escales.py ; ne pas modifier à la main", **dict(sorted(out.items()))},
                       ensure_ascii=False, indent=1) + "\n"
    if not IDEES.exists() or IDEES.read_text(encoding="utf-8") != texte:
        IDEES.write_text(texte, encoding="utf-8", newline="\n")
        print(f"  data/{IDEES.name} : {len(out)} page(s)")
    return [], lues


def main() -> int:
    ages = charger_ages()
    if "--temoin" in sys.argv:
        e = verifier(*pages()[0], ages)
        _, err = vignette(e, ages, temoin=True)
        err = [m for m in err if "'temoin'" in m]  # le défaut injecté lui-même, pas un autre défaut de la disposition
        print("TEMOIN collision : " + (f"le contrôle MORD ({err[0]})" if err else "le contrôle NE MORD PAS"))
        mord = bool(err)
        f, fm, corps = pages_idees()[0]  # arcs (14/12/2026) : un nœud posé sur une branche, une branche doublée à 2 unités
        d, _ = dessin_idees(lire_idees(f, fm, corps), None, None, page=True)
        a = d.arcs[0]
        d.cercles.append(("temoin", *a["pts"][60], 15.0))
        n_mord = [m for m in d.controle(720, 300) if "'temoin'" in m]
        d.cercles.pop()
        d.arcs.append({**a, "noeud": "temoin", "pts": [(x + 2, y) for x, y in a["pts"]]})
        b_mord = [m for m in d.controle(720, 300) if m.startswith("branches") and "'temoin'" in m]
        for nom, m in (("nœud sur une branche", n_mord), ("branches confondues", b_mord)):
            print(f"TEMOIN {nom} : " + (f"le contrôle MORD ({m[0]})" if m else "le contrôle NE MORD PAS"))
            mord = mord and bool(m)
        for f, fm, corps in pages_idees():  # repère déclaré dont un fragment n'est pas dans sa section
            if fm["constellation"].get("reperes"):
                faux = {**fm, "constellation": {**fm["constellation"], "reperes": fm["constellation"]["reperes"] + [
                    {"principal": "Repère inventé", "ancre": fm["constellation"]["reperes"][0]["ancre"]}]}}
                try:
                    lire_idees(f, faux, corps)
                    print("TEMOIN repères : la vérification NE MORD PAS")
                    mord = False
                except ValueError as x:
                    print(f"TEMOIN repères : la vérification MORD ({x})")
                break
        return 0 if mord else 1
    if "--essai-livre" in sys.argv:
        return essai_livre(sys.argv[sys.argv.index("--essai-livre") + 1], ages)  # brut-ok: argument de ligne de commande, pas un rang
    erreurs = ecrire_constellations(ages)  # toutes les escales, à chaque passage : une page neuve relie les autres
    blocs = {"fr": blocs_corpus(), "en": blocs_corpus("en")}
    err_idees, idees = ecrire_idees(blocs)
    erreurs += err_idees
    if erreurs:
        print("ARRET :\n  " + "\n  ".join(erreurs))
        return 1
    if "--constellations" in sys.argv:
        return 0
    seule = next((a for a in sys.argv[1:] if a.endswith(".jpg")), None)
    travaux = []
    for f, fm in pages():
        nom = Path(fm.get("og_image", "")).name
        if seule and nom != seule:
            continue
        e = verifier(f, fm, ages)
        x = nom[3:-4]
        for sortie, (s, err), W, H in ((f"og-{x}.jpg", carte(fm["title"], e, ages), 1200, 630),
                                        (f"vig-{x}.jpg", vignette(e, ages), 720, 378),
                                        (f"vig-{x}-m.jpg", vignette(e, ages, telephone=True), 720, 378)):
            erreurs += [f"{sortie} : {m}" for m in err]
            travaux.append((OUT / sortie, s, W, H))
    for f, fm, idee, courant in idees:
        nom = Path(fm.get("og_image", "")).name
        if seule and nom != seule:
            continue
        if not re.fullmatch(r"og-[\w-]+\.jpg", nom):
            erreurs.append(f"{cle_page(f)} : og_image {fm.get('og_image')!r} hors de la forme images/og-X.jpg")
            continue
        x = nom[3:-4]
        bl = blocs[langue(f)]
        sur = ("RESOURCES · " if langue(f) == "en" else "RESSOURCES · ") + next(t for b, t, _ in bl if b == courant)
        (dv, ev), (dm, em) = dessin_idees(idee, bl, courant), dessin_idees(idee, bl, courant, True)
        for sortie, (s, err), W, H in ((f"og-{x}.jpg", carte_idees(fm["title"], idee, bl, courant, sur), 1200, 630),
                                        (f"vig-{x}.jpg", (svg(dv, 720, 378), ev), 720, 378),
                                        (f"vig-{x}-m.jpg", (svg(dm, 720, 378), em), 720, 378)):
            erreurs += [f"{sortie} : {m}" for m in err]
            travaux.append((OUT / sortie, s, W, H))
    if seule and not travaux:
        print(f"ARRET : aucune page à `extrait:` ou `constellation:` ne déclare og_image images/{seule}")
        return 1
    if erreurs:
        print("ARRET, aucune image écrite :\n  " + "\n  ".join(erreurs))
        return 1
    rendre(travaux)
    print(f"{len(travaux)} images écrites")
    return 0


if __name__ == "__main__":
    sys.exit(main())
