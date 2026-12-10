#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""update_empreinte_matieres.py -- empreinte matières de la France, pour la fiche AWP-04 (30/11/2026).

Origine : vérification contradictoire du message AWP-04 à un spécialiste du découplage (arbitrage
D:/CONTRE_EXPERTISE/2026-11-30_FIZAINE_AWP04/02_ARBITRAGE_2026-11-30.md) : la fiche rapproche deux comptabilités du
CARBONE (émissions des unités résidentes, empreinte) ; le même rapprochement existe pour les MATIÈRES et sert de témoin :
le déplacement spatial que le working paper décrit se lit-il aussi en tonnes de matières ?

Deux comptabilités, même producteur (Eurostat), même unité (milliers de tonnes), France :
- consommation intérieure apparente de matières (DMC, env_ac_mfa) = extraction intérieure + importations - exportations,
  les échanges comptés au poids des produits ;
- empreinte matières (RMC, env_ac_rme) = la même identité, les échanges comptés en équivalent matières premières (RME) :
  toutes les matières extraites dans le monde pour produire ce que la France importe. Estimations d'Eurostat par modèle.
Total et minerais métalliques (MF2), la catégorie de la transition (batteries, réseaux).

Fenêtre : de DEPART (2010, première année de la fenêtre de l'étude Insee Analyses n° 126 sur l'empreinte carbone que cite
la fiche) à la dernière année où les quatre composantes de l'empreinte sont publiées et où l'extraction intérieure et la
consommation apparente ne sont pas imputées (drapeau « i » : première estimation de l'année la plus récente).
IMPUTATION (décision de l'auteur, 10/12/2026 : « adopte la nouvelle série ») : depuis sa diffusion du 02/12/2026, qui a
révisé la série française (empreinte jusqu'à 5,6 %, importations 10,8 %, exportations 14,8 % ; extraction inchangée),
Eurostat marque « i » TOUTES les valeurs en équivalent matières premières. Elles sont retenues et la fiche le dit ;
l'ancienne règle (« années imputées exclues ») ne laissait plus aucune année et arrêtait le workflow depuis le 03/12.

TÉMOIN, bloquant : l'identité RMC = extraction intérieure + importations RME - exportations RME, recalculée chaque année
(total et MF2) depuis les trois composantes publiées, à 0,5 Mt près. Elle ne contrôle que la cohérence du jeu lu, pas le
modèle d'estimation d'Eurostat (limite écrite dans la fiche).
GARDES (chaque qualificatif de la fiche) : l'empreinte dépasse la consommation apparente chaque année ; la part de
l'empreinte couverte par les importations nettes : « son poids a diminué » (dernière année au moins 3 points sous la
première, ET moyenne des cinq dernières années au moins 2 points sous celle des cinq premières, pour qu'aucune année seule
ne fasse la baisse), « sans hausse durable » (aucune année plus de 2 points au-dessus de la première) ; « la baisse de ce
solde tient pour plus de la moitié aux combustibles fossiles » (sur la fenêtre, de même signe) ; minerais métalliques :
empreinte au moins trois fois la consommation apparente chaque année, extraction intérieure sous 1 % (« presque rien n'en
est extrait en France ») ; biomasse et minéraux non métalliques : rapport empreinte / consommation apparente à 0,15 de 1
la dernière année (« proche de 1 ») ; le rapport des combustibles fossiles est lu (jeton), jamais écrit.
Historique : vérification contradictoire du 30/11 (D:/CONTRE_EXPERTISE/2026-11-30_AWP04_MATIERES/02_ARBITRAGE_2026-11-30.md),
quatre grandes catégories (MF1 à MF4). Dans la série du 02/12, le solde net de la biomasse reste négatif (-21 % de son
empreinte en 2010, -19 % en 2024) ; aucune phrase ne dit qu'aucune catégorie ne montre de hausse. Une garde qui tombe
arrête tout ; rien n'est écrit.

Usage : python scripts/update_empreinte_matieres.py [--check] [--mutation=identite|hausse|plafond|ratio|extraction|fossiles|proche1]
Sorties : data/ et static/empreinte_matieres.json (blocs affichage, affichage_en), static/empreinte_matieres.csv
"""
from __future__ import annotations

import csv
import io
import json
import sys
import urllib.request
from datetime import date
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import releve_jeu as rj  # noqa: E402

RACINE = ICI.parent
OUT_DATA = RACINE / "data" / "empreinte_matieres.json"
OUT_STATIC = RACINE / "static" / "empreinte_matieres.json"
OUT_CSV = RACINE / "static" / "empreinte_matieres.csv"
API = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
DEPART = 2010
MATIERES = ("TOTAL", "MF1", "MF2", "MF3", "MF4")  # total ; biomasse, minerais métalliques, minéraux non métalliques, fossiles
COMPOSANTES = ("DE", "IMP_RME", "EXP_RME", "RMC")
LICENCE = "CC BY 4.0 — calcul Stéphane Lalut ; source Eurostat (env_ac_mfa, env_ac_rme), CC BY 4.0"
MUTATION = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--mutation=")), "")


class Arret(Exception):
    pass


def lire(jeu: str, indic: str, matiere: str) -> dict:
    """Série annuelle France en milliers de tonnes : {année: (valeur, drapeau)}."""
    url = f"{API}{jeu}?format=JSON&lang=en&geo=FR&unit=THS_T&material={matiere}&indic_env={indic}"
    req = urllib.request.Request(url, headers={"User-Agent": "anthropie-site-donnees/1.0"})
    d = json.load(urllib.request.urlopen(req, timeout=90))
    idx = {i: int(a) for a, i in d["dimension"]["time"]["category"]["index"].items()}
    st = d.get("status", {})
    return {idx[int(i)]: (float(v), st.get(i, "")) for i, v in d["value"].items()}


def fr(x: float, dec: int = 0) -> str:
    s = f"{x:,.{dec}f}".replace(",", " ").replace(".", ",")
    return s.replace(" ", "\u202f")


def en(x: float, dec: int = 0) -> str:
    return f"{x:,.{dec}f}"


def calculer() -> dict:
    s = {(m, c): lire("env_ac_rme", c, m) for m in MATIERES for c in COMPOSANTES}
    dmc = {m: lire("env_ac_mfa", "DMC", m) for m in MATIERES}
    if MUTATION == "identite":
        s[("TOTAL", "RMC")][DEPART] = (s[("TOTAL", "RMC")][DEPART][0] + 5000, "")
    # Imputation (10/12/2026) : depuis la diffusion du 02/12/2026, Eurostat marque « i » (valeur imputée) TOUTE la série
    # française en équivalent matières premières ; le drapeau dit la nature du modèle, plus une année provisoire. Ces
    # composantes sont retenues (la fiche le dit) ; l'extraction intérieure et la consommation apparente, comptes
    # nationaux, restent exclues quand elles sont imputées (première estimation de l'année la plus récente).
    annees = [a for a in range(DEPART, 2100)
              if all(a in s[k] for k in s) and all(s[(m, "DE")][a][1] != "i" for m in MATIERES)
              and all(a in dmc[m] and dmc[m][a][1] != "i" for m in MATIERES)]
    if not annees or annees[0] != DEPART or annees != list(range(DEPART, annees[-1] + 1)):
        raise Arret(f"fenêtre incomplète depuis {DEPART} : {annees}")
    fin = annees[-1]
    # Témoin : identité de l'empreinte, chaque année, total et minerais métalliques.
    for m in MATIERES:
        for a in annees:
            calc = s[(m, "DE")][a][0] + s[(m, "IMP_RME")][a][0] - s[(m, "EXP_RME")][a][0]
            if abs(calc - s[(m, "RMC")][a][0]) > 500:
                raise Arret(f"témoin : identité RMC rompue ({m}, {a}) : {calc:.0f} contre {s[(m, 'RMC')][a][0]:.0f}")
    mt = lambda m, c, a: s[(m, c)][a][0] / 1000  # noqa: E731
    rmc0, rmc1 = mt("TOTAL", "RMC", DEPART), mt("TOTAL", "RMC", fin)
    dmc0, dmc1 = dmc["TOTAL"][DEPART][0] / 1000, dmc["TOTAL"][fin][0] / 1000
    met_rmc0, met_rmc1 = mt("MF2", "RMC", DEPART), mt("MF2", "RMC", fin)
    met_dmc1 = dmc["MF2"][fin][0] / 1000
    met_de1 = mt("MF2", "DE", fin)
    # Part de l'empreinte couverte par les importations nettes (RMC - extraction intérieure), en %, par année.
    # Série du 02/12/2026 : 33,5 % en 2010, entre 32 et 35 % jusqu'en 2018, puis un recul jusqu'à 27,5 % en 2024. La
    # baisse se juge sur deux critères, pour qu'aucune année seule ne la fasse (l'ancienne série ne baissait qu'en 2023).
    part = {a: (mt("TOTAL", "RMC", a) - mt("TOTAL", "DE", a)) / mt("TOTAL", "RMC", a) * 100 for a in annees}
    if MUTATION == "hausse":
        part[fin] = part[DEPART] + 1
    entre = annees[1:-1]
    p_max_brut = max(part[a] for a in entre)
    if MUTATION == "plafond":
        p_max_brut = part[DEPART] + 4
    arrondi = lambda x: int(x + 0.5)  # noqa: E731  -- demi vers le haut, valeurs positives
    pdep, pfin, pmax = arrondi(part[DEPART]), arrondi(part[fin]), arrondi(p_max_brut)
    moy_debut = sum(part[a] for a in annees[:5]) / 5
    moy_fin = sum(part[a] for a in annees[-5:]) / 5
    ratios = {a: mt("MF2", "RMC", a) / (dmc["MF2"][a][0] / 1000) for a in annees}
    ratio = ratios[fin]
    rmin, rmax = min(ratios.values()), max(ratios.values())
    if MUTATION == "ratio":
        rmin = 1.5
    dom = {a: mt("MF2", "DE", a) / mt("MF2", "RMC", a) * 100 for a in annees}
    if MUTATION == "extraction":
        dom[DEPART] = 2.0
    # Gardes de prose.
    for a in annees:
        if not mt("TOTAL", "RMC", a) > dmc["TOTAL"][a][0] / 1000:
            raise Arret(f"garde « l'empreinte dépasse chaque année la consommation apparente » : {a}")
    if not (part[fin] <= part[DEPART] - 3 and moy_fin <= moy_debut - 2):
        raise Arret(f"garde « son poids a diminué » : {DEPART} {part[DEPART]:.1f} %, {fin} {part[fin]:.1f} % ; moyennes "
                    f"des cinq premières et cinq dernières années {moy_debut:.1f} et {moy_fin:.1f} %")
    if not p_max_brut <= part[DEPART] + 2:
        raise Arret(f"garde « sans hausse durable » : {p_max_brut:.1f} % entre-temps contre {part[DEPART]:.1f} % en {DEPART}")
    if not rmin >= 3:
        raise Arret(f"garde « plusieurs fois sa consommation apparente » : rapport minimal {rmin:.1f}")
    if not max(dom.values()) < 1:
        raise Arret(f"garde « presque rien n'en est extrait en France » : {max(dom.values()):.2f} %")
    # « la baisse de ce solde tient pour plus de la moitié, comptablement, aux combustibles fossiles » : sur la fenêtre, la
    # variation du solde net fossile (importations - exportations, RME) fait plus de la moitié de celle du solde net total,
    # de même signe (baisse). Série du 02/12/2026 : -53 Mt sur -85 Mt de 2010 à 2024.
    net = lambda m, a: mt(m, "IMP_RME", a) - mt(m, "EXP_RME", a)  # noqa: E731
    d_tot = net("TOTAL", fin) - net("TOTAL", DEPART)
    d_fos = net("MF4", fin) - net("MF4", DEPART)
    if MUTATION == "fossiles":
        d_fos = d_tot * 0.3
    if not (d_tot < 0 and d_fos < 0 and d_fos / d_tot > 0.5):
        raise Arret(f"garde « la baisse de ce solde tient pour plus de la moitié aux combustibles fossiles » : solde net "
                    f"{d_tot:.0f}, fossiles {d_fos:.0f} Mt")
    # « proche de 1 pour la biomasse et les minéraux non métalliques » ; le rapport des fossiles est un jeton.
    proche = {m: mt(m, "RMC", fin) / (dmc[m][fin][0] / 1000) for m in ("MF1", "MF3")}
    if MUTATION == "proche1":
        proche["MF1"] = 1.3
    if not all(abs(r - 1) <= 0.15 for r in proche.values()):
        raise Arret(f"garde « proche de 1 pour la biomasse et les minéraux non métalliques » : {proche}")
    fos_ratio = mt("MF4", "RMC", fin) / (dmc["MF4"][fin][0] / 1000)
    serie = []
    for m in MATIERES:
        for a in annees:
            for c in COMPOSANTES:
                serie.append({"annee": a, "matiere": m, "indicateur": c, "kt": round(s[(m, c)][a][0], 3)})
            serie.append({"annee": a, "matiere": m, "indicateur": "DMC", "kt": round(dmc[m][a][0], 3)})
    commun = {
        "annee_depart": str(DEPART), "annee": str(fin),
    }
    aff = dict(commun, rmc_depart=fr(rmc0), rmc=fr(rmc1), dmc_depart=fr(dmc0), dmc=fr(dmc1),
               part_depart=str(pdep), part_max=str(pmax), part=str(pfin), fossiles_ratio=fr(fos_ratio, 1),
               metaux_rmc=fr(met_rmc1), metaux_dmc=fr(met_dmc1), metaux_ratio=fr(ratio, 1),
               metaux_ratio_min=fr(rmin, 1), metaux_ratio_max=fr(rmax, 1))
    aff_en = dict(commun, rmc_depart=en(rmc0), rmc=en(rmc1), dmc_depart=en(dmc0), dmc=en(dmc1),
                  part_depart=str(pdep), part_max=str(pmax), part=str(pfin), fossiles_ratio=en(fos_ratio, 1),
                  metaux_rmc=en(met_rmc1), metaux_dmc=en(met_dmc1), metaux_ratio=en(ratio, 1),
                  metaux_ratio_min=en(rmin, 1), metaux_ratio_max=en(rmax, 1))
    return {"meta": {"source": "Eurostat, env_ac_mfa (DMC) et env_ac_rme (RMC et composantes), France, milliers de tonnes",
                     "fenetre": [DEPART, fin], "unite": "kt",
                     "definitions": "DMC : consommation intérieure apparente de matières (échanges au poids des produits). "
                                    "RMC : empreinte matières (échanges en équivalent matières premières, estimation "
                                    "d'Eurostat, imputée par Eurostat sur toute la période depuis sa diffusion du "
                                    "2 décembre 2026). MF2 : minerais métalliques bruts. Extraction et consommation "
                                    "apparente imputées (drapeau i, première estimation) exclues."},
            "serie": serie, "affichage": aff, "affichage_en": aff_en}


def csv_texte(serie: list) -> str:
    b = io.StringIO()
    w = csv.writer(b, lineterminator="\n")
    w.writerow(["annee", "matiere", "indicateur", "milliers_de_tonnes"])
    for r in serie:
        w.writerow([r["annee"], r["matiere"], r["indicateur"], r["kt"]])
    return b.getvalue()


def main() -> int:
    check = "--check" in sys.argv
    try:
        payload = calculer()
    except Arret as e:
        print("ARRÊT :", e)
        return 1
    a = payload["affichage"]
    print(f"Empreinte {a['annee_depart']}-{a['annee']} : {a['rmc_depart']} -> {a['rmc']} Mt ; DMC {a['dmc_depart']} -> "
          f"{a['dmc']} Mt ; importations nettes {a['part_depart']} % en {a['annee_depart']}, au plus {a['part_max']} % "
          f"entre-temps, "
          f"{a['part']} % en {a['annee']} ; minerais métalliques : {a['metaux_rmc']} Mt, {a['metaux_ratio']} fois la DMC "
          f"({a['metaux_ratio_min']} à {a['metaux_ratio_max']})")
    if check or MUTATION:
        print("contrôle seul : rien écrit")
        return 0
    releve = rj.releve(OUT_DATA, payload, date.today().isoformat())
    jeu = {"releve_le": releve, "_licence": LICENCE, **payload}
    texte = json.dumps(jeu, ensure_ascii=False, indent=1) + "\n"
    for p in (OUT_DATA, OUT_STATIC):
        p.write_text(texte, encoding="utf-8", newline="\n")
    OUT_CSV.write_text(csv_texte(payload["serie"]), encoding="utf-8-sig", newline="\n")
    print("écrit :", OUT_DATA.name, OUT_STATIC.name, OUT_CSV.name, "; relevé", releve)
    return 0


if __name__ == "__main__":
    sys.exit(main())
