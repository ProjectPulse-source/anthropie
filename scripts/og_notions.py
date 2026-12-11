#!/usr/bin/env python3
"""Outils de dessin des anciennes cartes de texte (schéma en boîtes, vérification des libellés dans la page), employés
par scripts/og_ressources_texte.py pour ses deux dernières cartes. Les six cartes de notions qu'il produisait depuis le
02/11/2026 viennent depuis le 11/12/2026 de scripts/og_ressources_figures.py ; plus rien ne s'écrit d'ici.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import og_dossier_dette as og  # noqa: E402

X0, X1, HAUT, BAS = 660, 1126, 100, 424
FOND, TRAIT = (244, 241, 234), (214, 210, 205)


def plat(s: str) -> str:
    return s.replace("’", "'").replace(" ", " ").replace(" ", " ").lower()


def verifie(page: str, en: bool, libelles: list[str]) -> None:
    src = og.ROOT / "content" / page / ("_index.en.md" if en else "_index.md")
    texte = plat(src.read_text(encoding="utf-8"))
    for dossier in ("layouts/shortcodes", "layouts/partials"):
        for f in (og.ROOT / dossier).glob("*notion*"):
            texte += plat(f.read_text(encoding="utf-8"))
    for f in (og.ROOT / "static" / "img" / "figures").glob("spirale-anthropique-desktop*.svg"):
        texte += plat(f.read_text(encoding="utf-8"))
    absents = [x for x in libelles if plat(x) not in texte]
    if absents:
        og.fail("carte %s : libelles absents de la page : %s" % (page, absents))


def boite(d, x0, y0, x1, y1, txt, couleur, clair=False) -> None:
    d.rounded_rectangle([x0, y0, x1, y1], radius=6, fill=couleur if clair else FOND, outline=None if clair else TRAIT, width=2)
    d.rectangle([x0, y0, x0 + (x1 - x0), y0 + 4], fill=couleur)
    t = 19
    f = og.font("inter", t, 600)
    while d.textlength(txt, font=f) > x1 - x0 - 12 and t > 12:
        t -= 1
        f = og.font("inter", t, 600)
    d.text(((x0 + x1 - d.textlength(txt, font=f)) / 2, (y0 + y1) / 2 - t * 0.55), txt, font=f,
           fill=(255, 255, 255) if clair else og.INK)


def fleche(d, x, y0, y1) -> None:
    d.line([x, y0, x, y1 - 8], fill=og.GREY, width=3)
    d.polygon([(x - 8, y1 - 10), (x + 8, y1 - 10), (x, y1)], fill=og.GREY)


def rangee(d, y0, y1, noms, couleur, clair=False) -> None:
    n, g = len(noms), 12
    w = (X1 - X0 - g * (n - 1)) / n
    for i, t in enumerate(noms):
        x = X0 + i * (w + g)
        boite(d, x, y0, x + w, y1, t, couleur, clair)


def schema(etages):
    """etages : (libellés, couleur, plein). Un étage d'une boîte ou de plusieurs, reliés de haut en bas."""
    def dessin(d) -> None:
        h = 68
        n = len(etages)
        pas = (BAS - HAUT - h) / (n - 1)
        for i, (noms, col, plein) in enumerate(etages):
            y = HAUT + i * pas
            rangee(d, y, y + h, noms, col, plein)
            if i < n - 1:
                fleche(d, (X0 + X1) / 2, y + h + 6, y + pas - 6)
    return dessin




# Les six cartes de notions sont produites depuis le 11/12/2026 par scripts/og_ressources_figures.py (arbitrage définitif
# de l'auteur, « une logique de présentation par type de contenu ») ; ce fichier ne garde que les outils de dessin
# (verifie, schema) qu'emploie encore scripts/og_ressources_texte.py.
