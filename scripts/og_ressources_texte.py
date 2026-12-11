#!/usr/bin/env python3
"""Cartes de partage et vignettes des deux versions anglaises d'« Idées et méthode » qui n'ont pas encore leur
constellation (chercheur indépendant, écriture). Toutes les autres pages de texte de /ressources/ ont quitté ce script le
11/12/2026 : scripts/og_ressources_figures.py (manifeste data/ressources_figures.yaml) et scripts/og_escales.py.
Libellés relus dans la page (og_notions.verifie). Écrit : static/images/{og,vig}-texte-<nom>-en.jpg.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import og_dossier_dette as og  # noqa: E402
import og_notions as n  # noqa: E402

SIGNE = "Stéphane Lalut · CC BY 4.0"




def frise(points: list[tuple[str, str]]):
    """Jalons également espacés : frise de lecture, sans échelle de temps."""
    def dessin(d) -> None:
        y = (n.HAUT + n.BAS) / 2 - 10
        d.line([n.X0 + 8, y, n.X1 - 8, y], fill=og.C1, width=4)
        pas = (n.X1 - n.X0 - 80) / (len(points) - 1)
        fd, fl = og.font("inter", 20, 600), og.font("inter", 18, 600)
        for i, (date, nom) in enumerate(points):
            x = n.X0 + 40 + i * pas
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=og.C2 if i == len(points) - 1 else og.C1)
            if date:
                d.text((x - d.textlength(date, font=fd) / 2, y - 48), date, font=fd, fill=og.GREY)
            mots = nom.split(" ")
            for k, m in enumerate(mots[:2] if len(mots) > 1 and d.textlength(nom, font=fl) > pas else [nom]):
                d.text((x - d.textlength(m, font=fl) / 2, y + 24 + k * 24), m, font=fl, fill=og.INK)
    return dessin










def cartes() -> list:
    return [
        ("chercheur-independant", True, "og-texte-chercheur-en.jpg", ["Independent", "researcher"],
         "Publishing citable work outside an institution.", "en/independent-researcher",
         n.schema([(["ORCID", "Zenodo", "SSRN", "HAL"], og.SEC, False), (["Citable work"], og.C1, True)]),
         ["ORCID", "Zenodo", "SSRN", "HAL", "citable"]),
        ("comment-lecriture-a-transforme-la-pensee", True, "og-texte-ecriture-en.jpg", ["How writing", "transformed thought"],
         "From the voice to artificial intelligence.", "en/how-writing-transformed-thought",
         frise([("", "Voice"), ("", "Writing"), ("", "Printing press"), ("", "Artificial intelligence")]),
         ["voice", "writing", "printing press", "artificial intelligence"]),
        # Plus ici (11/12/2026, arbitrage définitif de l'auteur, « une logique de présentation par type de contenu ») :
        # glossaire, Registre, neuf promesses, durées d'inscription, activité de Première et dossier IA, en français et en
        # anglais : scripts/og_ressources_figures.py, manifeste data/ressources_figures.yaml. Les pages à `constellation:`
        # (« Idées et méthode », FR) et à `extrait:` (escales) : scripts/og_escales.py. Restent ici les deux versions
        # anglaises d'« Idées et méthode » ci-dessus, jusqu'au passage de leur famille en anglais.
    ]


def main() -> int:
    seule = sys.argv[1] if len(sys.argv) > 1 else None  # une seule carte : son nom de fichier (les autres restent intactes)
    noms = [c[2] for c in cartes()]  # deux entrées pour un même fichier : la seconde efface la carte de la première, sans erreur
    doublons = sorted({x for x in noms if noms.count(x) > 1})  # (09/12/2026 : l'escale 250 avait écrasé la carte du dossier IA)
    if doublons:
        print("ARRET : plusieurs pages ecriraient la meme carte : " + ", ".join(doublons))
        return 1
    for page, en, nom, titre, accroche, url, dessin, libelles, *signe in cartes():
        if seule and nom != seule:
            continue
        n.verifie(page, en, libelles)
        og.carte(nom, titre, accroche, signe[0] if signe else SIGNE, "stephane-lalut.com/%s/" % url, dessin, [])
    return 0


if __name__ == "__main__":
    sys.exit(main())
