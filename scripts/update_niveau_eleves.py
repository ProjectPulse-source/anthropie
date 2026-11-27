#!/usr/bin/env python3
"""update_niveau_eleves.py -- ressource « Le niveau des élèves baisse-t-il ? » (bloc École et lycée, deuxième onglet).

Découverte de la page (dépôt de pilotage de l'auteur, 06_PROMOTION/RECHERCHE_LYCEES_NIVEAU_2026-10-07, protocole écrit
avant calcul, commit 2986dfc ; verdict du 08/10/2026) : de 2015 à 2025, les jeunes de 15 ans ont reculé à PISA dans les
trois domaines ; en lecture et en sciences comme les autres pays de l'OCDE, en mathématiques plus que les trois quarts
d'entre eux ; la France perd aussi ses meilleurs élèves, et le sommet recule dans tous les milieux sociaux ; sur
la même génération, le test de positionnement de seconde ne baisse pas en mathématiques quand PISA baisse (rapprochement
fait par la DEPP elle-même). Question distincte, jamais reliée à la précédente : le recrutement des professeurs.

Entrée : l'extrait FIGÉ du calcul, scripts/sources_niveau_eleves/extrait_niveau.json (écrit par extrait_niveau.py du dépôt
de recherche, qui retrouve ses valeurs phares dans les sorties du calcul), contrôlé contre SHA256SUMS. Ce générateur ne
recalcule que des rapports simples ; il met en forme et GARDE : chaque qualificatif de la prose est une condition sur les
nombres (fonction gardes) ; si l'extrait la dément, arrêt.
Mise à jour : hors module de mise à jour pour l'instant ; rendez-vous de rattrapage : printemps 2027 (test de positionnement
de seconde 2026, note de la DEPP), puis PISA 2029 (publication prévue fin 2030). Relancer calc_niveau.py, calc_profs.py
et extrait_niveau.py dans le dossier de recherche, recopier l'extrait et son empreinte, relancer ce script.
Page en français seulement (exclusion déclarée : débat, programme et statistique français).

Usage : python scripts/update_niveau_eleves.py [--check] [--mutation=<nom>]  (noms : les branches de mutation())
Sorties : data/ et static/niveau_eleves.json, static/niveau_eleves.csv, data/figures_niveau.json,
          static/img/niveau-{baisse,sommet,seconde}.svg + .png
"""
from __future__ import annotations

import csv
import hashlib
import html
import io
import json
import re
import sys
from pathlib import Path

import pied_figure  # pied commun des figures détaillées (scripts/pied_figure.py)
import langue_generee as lg  # noqa: E402  -- comparaisons publiées à la précision affichée (organe commun)

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "scripts" / "sources_niveau_eleves"
OUT_DATA = ROOT / "data" / "niveau_eleves.json"
OUT_STATIC = ROOT / "static" / "niveau_eleves.json"
OUT_CSV = ROOT / "static" / "niveau_eleves.csv"
OUT_FIGURES = ROOT / "data" / "figures_niveau.json"
OUT_IMG = ROOT / "static" / "img"
PAGE_URL = "stephane-lalut.com/le-niveau-des-eleves-baisse-t-il/"

W = 720
FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
BLEU, ORANGE, GRIS, GRIS_CLAIR = "#184f95", "#eb6834", "#8a8781", "#c9c5c0"
INK, INK2, MUTED, GRID = "#26262f", "#55524f", pied_figure.ENCRE_ATTENUEE, "#dcd8d3"
# MUTED ne sert qu'au TEXTE (graduations, en-têtes, crédit) : encre atténuée de l'organe commun. Les marques grises
# (barres, points) gardent GRIS ; une valeur écrite dans la couleur de sa série passe par encre(). Aucun texte d'une
# figure détaillée sous pied_figure.POLICE_MIN (11), contrôle R6 et R7 de check-figures.
LICENCE = "Calcul Stéphane Lalut, CC BY 4.0 · " + PAGE_URL
DOM = ("lecture", "mathematiques", "sciences")
LIB = {"lecture": "Compréhension de l'écrit", "mathematiques": "Culture mathématique", "sciences": "Culture scientifique"}
COURT = {"lecture": "lect", "mathematiques": "math", "sciences": "sci"}
OC = "OECD average-35"
# Deux valeurs TRANSCRITES hors des extraits (27/11/2026, décisions inscrites dans A_ARBITRER.md du lot niveau-depp-2026),
# relues ce jour dans les pièces archivées du dossier de recherche (06_PROMOTION/RECHERCHE_LYCEES_NIVEAU_2026-10-07/pieces/,
# empreintes dans leurs SHA256SUMS.txt) ; une garde rapproche chacune de l'extrait (gardes(), mutations pirls_dif et
# timss_redoublants).
#  - pirls_dif_16_21 : pieces/protocole2/ni23-21_donnees.xlsx (c7763134...), feuille « Figure 2 », D4 = 2 ; la note écrit
#    « France 511 514 2 ». L'écart des scores arrondis de l'extrait (514 - 511) donnerait 3.
#  - timss_adv_maths_2015_sans_redoublants : pieces/depp/ni16-35_timssadv_maths.pdf (4201e4ef...), p. 3.
TRANSCRITES = {
    "pirls_dif_16_21": {
        "valeur": 2,
        "source": "DEPP, Note d'Information 23-21, figure 2 : variation du score de la France de 2016 à 2021, écart des "
                  "scores non arrondis (514 et 511 une fois arrondis)",
        "url": "https://doi.org/10.48464/ni-23-21"},
    # significativité publiée de cette variation : D4 non gras (le gras code la significativité), et la note écrit que
    # le score « enregistre une stabilité » ; le statut de la ligne PIRLS de la figure en découle (plus de silence si
    # une mise à jour publie une variation significative)
    "pirls_sig_16_21": {
        "valeur": False,
        "source": "DEPP, Note d'Information 23-21, figure 2 (écart 2016-2021 non significatif) et p. 1 (« le score de "
                  "la France enregistre une stabilité en 2021 »)",
        "url": "https://doi.org/10.48464/ni-23-21"},
    # variations 2019-2023 publiées par l'IEA (colonne « Difference from TIMSS 2023 », ligne 2019 : 1 et 4, soit -1 et
    # -4 de 2019 à 2023) ; pieces/protocole2/iea_timss2023_1-1-10_ach-g4m-trend-table.xlsx (a2fc8042...) et
    # ..._1-2-10_ach-g8m-trend-table.xlsx (a6199ace...). Même leçon que PIRLS (doctrine R3) : la figure porte l'écart publié.
    "timss_dif_19_23": {
        "valeur": {"TIMSS CM1 maths": -1, "TIMSS 4e maths": -4},
        "source": "IEA, TIMSS 2023, exhibits 1.1.10 (CM1, mathématiques) et 1.2.10 (quatrième, mathématiques) : "
                  "différence entre 2019 et 2023 publiée pour la France",
        "url": "https://timss2023.org/wp-content/uploads/2024/11/1-1-10_ach-g4m-trend-table.xlsx"},
    "timss_adv_maths_2015_sans_redoublants": {
        "valeur": 466,
        "source": "DEPP, Note d'Information 16-35, p. 3 : « si on exclut de l'échantillon français de 2015 les élèves "
                  "redoublant leur année de terminale, le score de la France ne gagne que trois points, passant de 463 "
                  "à 466 points »",
        "url": "https://doi.org/10.48464/ni-16-35"},
}


def log(msg: str) -> None:
    print(msg.encode("ascii", "replace").decode("ascii"))


def fail(msg: str) -> None:
    log("ECHEC : " + msg)
    log("Aucun fichier ecrit.")
    sys.exit(1)


def nb(v: float, dec: int = 1) -> str:
    s = ("%." + str(dec) + "f") % v
    s = s.replace(".", ",")
    ent, _, frac = s.partition(",")
    neg = ent.startswith("-")
    ent = ent.lstrip("-")
    groupes = []
    while len(ent) > 3:
        groupes.insert(0, ent[-3:])
        ent = ent[:-3]
    groupes.insert(0, ent)
    s = ("−" if neg else "") + " ".join(groupes) + ("," + frac if frac else "")  # signe moins typographique
    return s


LETTRES = {2: "deux", 3: "trois", 4: "quatre", 5: "cinq", 6: "six", 7: "sept", 8: "huit", 9: "neuf", 10: "dix"}


# ------------------------------------------------------------------ données
def lire():
    noms = []
    for ligne in (SRC / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        h, nom_ = ligne.split()
        noms.append(nom_.lstrip("*"))
        if hashlib.sha256((SRC / nom_.lstrip("*")).read_bytes()).hexdigest() != h:
            fail("empreinte de %s differente de SHA256SUMS : extrait modifie hors du depot de recherche" % nom_)
    if sorted(noms) != ["extrait_niveau.json", "extrait_niveau_10.json", "extrait_niveau_11.json", "extrait_niveau_9.json"]:
        fail("SHA256SUMS ne couvre pas exactement les quatre extraits : %s" % noms)
    X = json.loads((SRC / "extrait_niveau.json").read_text(encoding="utf-8"))
    # Protocole 11 (27/11/2026, écrit à 20 h 31 avant le calcul) : effort déclaré et non-réponse, variante des seuls
    # répondants (N22) sur les données individuelles ; extrait = resultat_11.json du dépôt de recherche, à l'octet.
    X["p11"] = json.loads((SRC / "extrait_niveau_11.json").read_text(encoding="utf-8"))
    # Protocoles 9 et 10 (27/11/2026) : évaluations nationales de la DEPP au millésime 2026 (sixième, quatrième, seconde)
    # et CEDRE (mathématiques, sciences, français), extraits distincts écrits par calc_niveau_9.py et calc_niveau_10.py du
    # dépôt de recherche ; le premier extrait reste celui du 12/11/2026.
    X["p9"] = json.loads((SRC / "extrait_niveau_9.json").read_text(encoding="utf-8"))
    X["p10"] = json.loads((SRC / "extrait_niveau_10.json").read_text(encoding="utf-8"))
    return X


def calcul(X):
    P = X["pisa"]
    cl = X["echantillon_classes"]
    tot = sum(e["effectif"] for e in cl)
    part = lambda *noms: 100 * sum(e["effectif"] for e in cl if e["classe"] in noms) / tot
    p1 = {}
    for d, v in X["p1"].items():
        m0 = sum(v["avant"].values()) / len(v["avant"])
        m1 = sum(v["apres"].values()) / len(v["apres"])
        p1[d] = {"m0": m0, "m1": m1, "var": m1 / m0 - 1, "n0": len(v["avant"])}
    gen = {(g["evaluation"], g["domaine"]): g for g in X["depp_generations"]}
    return dict(
        P=P, X=X,
        # Audit du 05/11/2026 : ces parts venaient des EFFECTIFS BRUTS de l'echantillon (56 / 17 / 79 %), alors que la
        # page en tire « PISA parle bien de l'entree au lycee » -- une phrase sur la POPULATION representee. Parts
        # PONDEREES de la DEPP (NI 26-39, figure 10 : 64,9 / 23,2 / 2,7 / 9,0), deja dans l'extrait et seules lues ici.
        lycee=sum(X["p2_composition_sciences"]["parts_2025"][k] for k in ("b_seconde_gt", "c_seconde_pro_cap", "d_premiere")),
        seconde_gt=X["p2_composition_sciences"]["parts_2025"]["b_seconde_gt"],
        seconde_pro=X["p2_composition_sciences"]["parts_2025"]["c_seconde_pro_cap"],
        sec=X["seconde"], timss=X["timss_adv"], gen=gen, p1=p1, p2={int(a): v for a, v in X["p2"].items()},
        p3=X["p3"], p4=X["p4"], releve=max(X["releve_le"], X["p9"]["releve_le"], X["p10"]["releve_le"]),
        dn={k: {int(a): v for a, v in s.items()} for k, s in X["p9"]["series"].items()}, p9=X["p9"],
        ce={k: {int(a): v for a, v in s.items()} for k, s in X["p10"]["series"].items()}, p10=X["p10"],
        t3=X["p3_timss_pisa_maths"], t4=X["p4_timss_pisa_facteurs"], p5=X["p5_donnees_individuelles"],
        p6=X["p6_composition_conjointe"], p7=X["p7_controles"], p8=X["p8_premiere"],
        comp=X["p2_composition_sciences"], pct=X["p2_percentiles"], eff=X["p2_effort"], ae=X["p2_autres_evaluations"],
        tr={k: v["valeur"] for k, v in TRANSCRITES.items()}, p11=X["p11"],
    )


def mutation(c):
    m = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutation=")), None)
    if m == "maths":          # la baisse française en mathématiques serait dans la moyenne des pays
        c["P"] = json.loads(json.dumps(c["P"]))
        c["P"]["mathematiques"]["n2"]["france"] = c["P"]["mathematiques"]["n2"]["mediane"]
    elif m == "lecture":      # la lecture ne serait plus « à la limite » du premier quartile
        c["P"] = json.loads(json.dumps(c["P"]))
        c["P"]["lecture"]["n2"]["france"] = c["P"]["lecture"]["n2"]["mediane"]
    elif m == "sommet":       # la France perdrait au sommet comme la moyenne de l'OCDE
        c["P"] = json.loads(json.dumps(c["P"]))
        n = c["P"]["lecture"]["niveaux"]
        n["France"]["haut25"] = n["France"]["haut15"] + n[OC]["haut25"] - n[OC]["haut15"]
    elif m == "seconde":      # le test de seconde baisserait aussi en mathématiques
        c["sec"] = json.loads(json.dumps(c["sec"]))
        c["sec"]["GT maths"]["2024"] = c["sec"]["GT maths"]["2021"] - 3
    elif m == "lycee":        # moins de sept jeunes de 15 ans sur dix au lycée
        c["lycee"] = 65.0
    elif m == "recrutement":  # la sélectivité aurait monté en anglais
        c["p1"] = json.loads(json.dumps(c["p1"]))
        c["p1"]["anglais"]["var"] = 0.05
    elif m == "thermometres": # TIMSS 4e aurait baissé significativement de 2019 à 2023
        c["ae"] = json.loads(json.dumps(c["ae"]))
        c["ae"]["timss"]["TIMSS 4e maths"]["2019"]["sym"] = "p"
    elif m == "composition":  # la composition aurait contribué à la baisse au lieu de la masquer
        c["comp"] = dict(c["comp"], recompose_2025=c["comp"]["moyenne_2025"] + 5)
    elif m == "timss_pisa":   # la France serait au milieu des écarts TIMSS 4e / PISA
        c["t3"] = json.loads(json.dumps(c["t3"]))
        c["t3"]["rang"] = c["t3"]["n"] // 2
    elif m == "timss_pisa_lien":  # les évolutions TIMSS et PISA seraient fortement liées d'un pays à l'autre
        c["t3"] = dict(c["t3"], rho=0.7)
    elif m == "facteurs":     # l'effort déclaré rendrait compte de l'écart TIMSS / PISA
        c["t4"] = dict(c["t4"], N16="TIENT")
    elif m == "classes_micro":  # la répartition entre classes aurait contribué à la baisse en mathématiques
        c["p5"] = json.loads(json.dumps(c["p5"]))
        c["p5"]["N18"]["mathematiques"]["s"] = 0.6
    elif m == "quarts":       # le 90e percentile du quart défavorisé n'aurait presque pas reculé en lecture
        c["p5"] = json.loads(json.dumps(c["p5"]))
        c["p5"]["N19"]["lecture"]["1"][0] = -5.0
    elif m == "effort_micro":  # le recul de l'effort déclaré rendrait compte de la moitié de la baisse
        c["p5"] = json.loads(json.dumps(c["p5"]))
        c["p5"]["N21"]["mathematiques"] = 0.5
    elif m == "sciences_premiere":  # la première reculerait aussi en sciences : « ne baisse pas » deviendrait faux
        c["p5"] = json.loads(json.dumps(c["p5"]))
        a, b = c["p5"]["N18"]["sciences"]["classes"]["d_premiere"]
        c["p5"]["N18"]["sciences"]["classes"]["d_premiere"] = [a, a - 5]
    elif m == "conjointe":    # à composition conjointe de 2015, la baisse en mathématiques se réduirait de 8 points
        c["p6"] = json.loads(json.dumps(c["p6"]))
        x = c["p6"]["N22"]["central"]["mathematiques"]
        x["rec"] = x["m25"] + 8
    elif m == "ocde_moyenne":  # la moyenne de l'OCDE perdrait plus que la France en sciences
        c["P"] = json.loads(json.dumps(c["P"]))
        c["P"]["sciences"]["ocde35_dif2015"] = c["P"]["sciences"]["dif"]["2015"]["v"] - 5
    elif m == "mediane_quart":  # l'élève médian du quart le moins favorisé ne reculerait pas significativement en lecture
        c["p6"] = json.loads(json.dumps(c["p6"]))
        c["p6"]["N23"]["lecture"]["1"]["P50"] = [-3.0, 7.4]
    elif m == "non_reponse":  # la non-réponse sur le diplôme des parents n'aurait pas augmenté
        c["p6"] = json.loads(json.dumps(c["p6"]))
        a, b = c["p6"]["compo"]["diplome"]["manquant"]
        c["p6"]["compo"]["diplome"]["manquant"] = [a, a + 1]
    elif m == "escs_lecture":  # avec la profession des parents, l'écart ne se réduirait plus en lecture
        c["p7"] = json.loads(json.dumps(c["p7"]))
        c["p7"]["A"]["I1"]["lecture"]["d_ecart"] = [-5.0, 7.3]
    elif m == "escs_maths":   # avec la mesure composite, l'écart se réduirait significativement en mathématiques
        c["p7"] = json.loads(json.dumps(c["p7"]))
        c["p7"]["A"]["I2"]["mathematiques"]["d_ecart"] = [-20.0, 6.7]
    elif m == "quarts_hisei":  # avec la profession des parents, la médiane d'un quart ne reculerait pas
        c["p7"] = json.loads(json.dumps(c["p7"]))
        c["p7"]["A"]["I1"]["lecture"]["P50"]["1"] = [-2.0, 7.9]
    elif m == "sans_classe":  # sans la classe, la repondération n'effacerait plus la baisse en sciences
        c["p6"] = json.loads(json.dumps(c["p6"]))
        x = c["p6"]["N22"]["social_sans_classe"]["sciences"]
        x["rec"] = x["m25"]
    elif m == "cas_complets":  # sur les élèves à la famille renseignée, la repondération réduirait la baisse en lecture
        c["p7"] = json.loads(json.dumps(c["p7"]))
        x = c["p7"]["B"]["B3"]["lecture"]
        x["rec"] = x["m25"] + 3
    elif m == "pro_cap":      # la part de la seconde pro et du CAP n'aurait que peu augmenté
        c["p6"] = json.loads(json.dumps(c["p6"]))
        a, b = c["p6"]["compo"]["classe"]["c_seconde_pro_cap"]
        c["p6"]["compo"]["classe"]["c_seconde_pro_cap"] = [a, a * 1.2]
    elif m == "amortisseur":  # en France, le haut reculerait moins que le bas en mathématiques
        c["pct"] = json.loads(json.dumps(c["pct"]))
        c["pct"]["mathematiques"]["France"][4] = c["pct"]["mathematiques"]["France"][0] / 2
    elif m == "effort":       # la France ne serait que troisième pour la baisse de l'effort déclaré
        c["eff"] = dict(c["eff"], rang=3)
    elif m == "effort_n":     # le pays sans mesure de 2022 (Luxembourg) compterait de nouveau parmi les pays comparés
        c["eff"] = dict(c["eff"], n_pays=38)
    elif m == "premiere_sig":  # la variation de « première et après » deviendrait significative en sciences
        c["p8"] = json.loads(json.dumps(c["p8"]))
        c["p8"]["sciences"]["a_premiere_et_apres"]["ecart"]["significatif"] = True
    elif m == "premiere_reste":  # le reste de la catégorie compterait trente élèves ou plus en 2025
        c["p8"] = json.loads(json.dumps(c["p8"]))
        c["p8"]["sciences"]["c_reste"]["2025"]["n"] = 30
    elif m == "premiere_gt":  # la première générale et technologique ne serait plus plus basse en lecture
        c["p8"] = json.loads(json.dumps(c["p8"]))
        c["p8"]["lecture"]["b_premiere_gt"]["ecart"]["valeur"] = 0.5
    elif m == "bloc_saisi":   # une valeur saisie dans un repère du haut de page
        c["page_mut"] = ('fort: "Pas la même baisse récente"', 'fort: "Pas la même baisse récente, 3 points"')
    elif m == "bloc_saisi_seconde":  # une valeur saisie dans le résultat en une phrase de la section « seconde »
        c["page_mut"] = ("en mathématiques, il monte quand celui de PISA baisse.", "en mathématiques, il monte de 7 points quand celui de PISA baisse.")
    elif m in ("cedre_sciences", "cedre_maths"):   # protocole 10 (27/11/2026)
        c["ce"] = json.loads(json.dumps({k: {str(a): v for a, v in s.items()} for k, s in c["ce"].items()}))
        c["ce"] = {k: {int(a): v for a, v in s.items()} for k, s in c["ce"].items()}
        if m == "cedre_sciences":   # la baisse de 2024 des sciences en fin de collège ne serait plus significative
            c["ce"]["sciences college"][2024]["sig"] = False
        else:                       # la baisse de 2019 en fin d'école ne serait plus significative
            c["ce"]["mathematiques ecole"][2019]["sig"] = False
    elif m in ("nationales_fr", "nationales_ma", "plus_bas", "seconde_2026", "toulouse", "sensibilite_ma",
               "ma_2526"):   # protocole 9
        c["dn"] = {k: dict(v) for k, v in c["dn"].items()}
        c["p9"] = json.loads(json.dumps(c["p9"]))
        if m == "nationales_fr":    # la sixième n'aurait pas reculé en français depuis 2021
            c["dn"]["sixieme francais"][2026] = c["dn"]["sixieme francais"][2021]
        elif m == "nationales_ma":  # en mathématiques, les trois évaluations reculeraient toutes depuis 2021
            c["dn"]["sixieme mathematiques"][2026] -= 4
            c["dn"]["seconde_gt mathematiques"][2026] -= 8
            c["p9"]["seconde_deux_voies_phrases"]["ma_2019_2021"] = [4.0]
        elif m == "plus_bas":       # la seconde, deux voies, ne serait plus à son plus bas depuis 2019 en français
            c["dn"]["seconde_2v francais"][2026] = 252.0
        elif m == "seconde_2026":   # la seconde générale et technologique ne serait plus stable en français en 2026
            c["dn"]["seconde_gt francais"][2026] -= 4
        elif m == "sensibilite_ma":  # la seconde, deux voies, ne serait plus sous son niveau de 2019 en mathématiques
            c["p9"]["seconde_deux_voies_phrases"]["ma_2019_2026"] = [0.0]
        elif m == "ma_2526":        # la seconde, deux voies, ne perdrait rien en mathématiques de 2025 à 2026
            c["dn"]["seconde_2v mathematiques"][2025] = c["dn"]["seconde_2v mathematiques"][2026]
        else:                       # les résultats de 2026 incluraient l'académie de Toulouse
            c["p9"]["toulouse_absente_2026"] = False
    elif m == "pirls_dif":    # transcription fautive : la variation publiée de PIRLS s'écarterait des scores de l'extrait
        c["tr"] = dict(c["tr"], pirls_dif_16_21=9)
    elif m == "pirls_sig":    # la DEPP publierait la variation 2016-2021 de PIRLS comme significative
        c["tr"] = dict(c["tr"], pirls_sig_16_21=True)
    elif m == "timss_dif":    # transcription fautive : la variation publiée de TIMSS en CM1 s'écarterait des scores de l'extrait
        c["tr"] = dict(c["tr"], timss_dif_19_23=dict(c["tr"]["timss_dif_19_23"], **{"TIMSS CM1 maths": -9}))
    elif m == "timss_redoublants":  # la différence d'échantillon expliquerait une large part de la baisse de TIMSS Advanced
        c["tr"] = dict(c["tr"], timss_adv_maths_2015_sans_redoublants=c["timss"]["maths"]["2015"] + 40)
    elif m == "quarts_ecart":  # le 90e percentile reculerait 1,6 fois plus chez les favorisés que chez les défavorisés (lecture)
        c["p5"] = json.loads(json.dumps(c["p5"]))
        q = c["p5"]["N19"]["lecture"]
        q["4"][0] = 1.6 * q["1"][0]
    elif m == "effort_rep":   # parmi les seuls répondants, il ne demeurerait que 60 % de la baisse (« aux trois quarts » faux)
        c["p11"] = json.loads(json.dumps(c["p11"]))
        c["p11"]["N22"]["mathematiques"]["demeure"] = 0.60
    elif m == "effort_n21":   # non-réponse comptée comme une catégorie, la repondération réduirait la baisse (« tout entière » faux) ;
        # protocole 5 et témoin du protocole 11 mutés ensemble, pour que la garde de concordance passe et que celle de la phrase morde
        c["p5"] = json.loads(json.dumps(c["p5"]))
        c["p11"] = json.loads(json.dumps(c["p11"]))
        c["p5"]["N21"]["lecture"] = 0.05
        c["p11"]["N21_temoin"]["lecture"]["s"] = 0.05
    elif m == "pro_cap_score":  # le score 2025 de la seconde pro et du CAP serait au-dessus de la moyenne (« ce qui la réduit » faux)
        c["p5"] = json.loads(json.dumps(c["p5"]))
        x = c["p5"]["N18"]["mathematiques"]
        x["classes"]["c_seconde_pro_cap"][1] = x["m25"] + 5
    elif m is not None:
        fail("mutation inconnue : %s" % m)
    return m


FEN9 = {"sixieme": 2021, "quatrieme": 2023, "seconde_gt": 2021, "seconde_2v": 2021}   # PROTOCOLE_9.md, R9-4
DEB9 = {"sixieme": 2017, "quatrieme": 2023, "seconde_gt": 2019, "seconde_2v": 2019}


def variations_p9(c):
    """(évaluation, discipline) -> (depuis la fenêtre principale, depuis le début de la série, de 2025 à 2026), recalculés
    sur les séries de l'extrait 9. Seconde, deux voies, mathématiques : la DEPP n'écrit que 2025, 2026 et des variations
    (2019-2026, 2019-2021) ; la variation 2021-2026 s'en déduit, sans valeur lue sur un graphique."""
    dn, out = c["dn"], {}
    for ev in FEN9:
        for dom in ("francais", "mathematiques"):
            s = dn["%s %s" % (ev, dom)]
            if ev == "seconde_2v" and dom == "mathematiques":
                ph = c["p9"]["seconde_deux_voies_phrases"]
                out[(ev, dom)] = (-ph["ma_2019_2026"][0] + ph["ma_2019_2021"][0], -ph["ma_2019_2026"][0], s[2026] - s[2025])
            else:
                out[(ev, dom)] = (s[2026] - s[FEN9[ev]], s[2026] - s[DEB9[ev]] if DEB9[ev] in s else None, s[2026] - s[2025])
    return out


# ------------------------------------------------------------------ gardes : chaque qualificatif de la prose
def gardes(c):
    n = 0

    def g(cond, msg):
        nonlocal n
        n += 1
        if not cond:
            fail("garde : " + msg)

    # légende de la figure de composition (arbitrage 05, 27/11/2026) : à la répartition de 2015, plus d'élèves encore au
    # collège, « ce qui accroît la baisse calculée », et moins en seconde pro ou en CAP, « ce qui la réduit ». Le sens de
    # chaque effet est celui de (part 2015 - part 2025) x (score 2025 du groupe - moyenne 2025), vérifié dans les trois
    # domaines. Placées en tête pour que la mutation pro_cap_score les voie mordre avant les gardes par catégorie.
    pc0 = c["p6"]["compo"]["classe"]
    g(pc0["a_troisieme_et_moins"][0] > pc0["a_troisieme_et_moins"][1] and pc0["c_seconde_pro_cap"][0] < pc0["c_seconde_pro_cap"][1],
      "légende de composition : en 2015, plus d'élèves encore au collège et moins en seconde pro ou en CAP qu'en 2025")
    for d in DOM:
        n18 = c["p5"]["N18"][d]
        g(all(n18["classes"][k][1] < n18["m25"] for k in ("a_troisieme_et_moins", "c_seconde_pro_cap")),
          "légende de composition, %s : collège et seconde pro ou CAP sous la moyenne de 2025 (« accroît » / « réduit »)" % d)

    P = c["P"]
    # protocole 2, N11 : « les évaluations par classe ne montrent pas la baisse récente » ; « sur trente ans, elles baissent aussi »
    ae = c["ae"]
    for lib in ("TIMSS CM1 maths", "TIMSS 4e maths", "TIMSS CM1 sciences", "TIMSS 4e sciences"):
        s_ = ae["timss"][lib]
        g(s_[sorted(s_)[-2]]["sym"] == "", "%s : « aucune variation significative » sur la dernière période (aucun symbole de l'IEA)" % lib)
    g(not ae["pirls"]["2016"]["sup_2021"], "PIRLS : « aucune variation significative » de 2016 à 2021")
    g(ae["timss"]["TIMSS 4e maths"]["1995"]["sym"] == "p", "TIMSS 4e maths : 1995 significativement au-dessus de 2023")
    g(ae["pirls"]["2001"]["sup_2021"] and ae["pirls"]["2006"]["sup_2021"], "PIRLS : 2001 et 2006 significativement au-dessus de 2021")
    # figure des quatre évaluations : PIRLS porte la variation publiée par la DEPP (TRANSCRITES), écart des scores non
    # arrondis ; témoin : elle concorde à un point près avec les scores arrondis de l'extrait, et garde le même signe
    pd_, pa_ = c["tr"]["pirls_dif_16_21"], ae["pirls"]["2021"]["score"] - ae["pirls"]["2016"]["score"]
    g(abs(pd_ - pa_) <= 1 and pd_ * pa_ > 0,
      "PIRLS : la variation publiée 2016-2021 concorde, à un point près et par le signe, avec les scores de l'extrait")
    g(not c["tr"]["pirls_sig_16_21"],
      "PIRLS : « aucune de ces variations n'est significative » (significativité publiée par la DEPP, NI 23-21)")
    for k_, dp_ in c["tr"]["timss_dif_19_23"].items():
        s_ = ae["timss"][k_]
        da_ = s_["2023"]["score"] - s_[sorted(s_)[-2]]["score"]
        g(abs(dp_ - da_) <= 1 and (dp_ * da_ > 0 or dp_ == da_ == 0),
          "%s : la variation publiée par l'IEA concorde, à un point près et par le signe, avec les scores de l'extrait" % k_)
    # protocole 3, N12 : « l'un des quatre pays où l'écart TIMSS 4e / PISA est le plus défavorable » ; « ailleurs, souvent l'autre sens »
    p3 = c["t3"]
    g(p3["verdict"] == "TIENT" and all(v == "TIENT" for v in p3["variantes"].values()), "TIMSS / PISA : verdict robuste")
    g(p3["rang"] <= p3["n"] // 4 and p3["rang"] in LETTRES, "TIMSS / PISA : France dans le quart le plus défavorable")
    fr3 = p3["pays"]["France"]
    g(fr3["dT"] < 0 and fr3["dP"] < 0, "TIMSS / PISA : la France recule dans les deux")
    # 12/11/2026 (contradicteur externe) : le décompte « dans N pays, PISA évolue plus favorablement » est retiré de la
    # page et du jeu (points bruts de deux échelles) ; reste « peu liées », qui ne dépend pas de l'échelle (corrélation).
    g(p3["rho"] < 0.5, "TIMSS / PISA : « peu liées d'un pays à l'autre »")
    g(p3["verdict_sciences"] != "TIENT", "TIMSS / PISA : « le même test n'est pas concluant en sciences »")
    # protocole 4 : « elle y reste une fois pris en compte le niveau de départ » ; limite : aucun des facteurs testés
    t4 = c["t4"]
    g(t4["N13b"] == "TIENT" and t4["N17"] == "TIENT", "TIMSS / PISA : la France reste parmi les écarts défavorables après le niveau initial")
    g(t4["N13"] != "TIENT" and t4["N14"] != "RELATION LISIBLE" and t4["N15"] != "RELATION LISIBLE" and t4["N16"] != "TIENT",
      "TIMSS / PISA : « ni le niveau de départ, ni la couverture, ni la structure par classe, ni l'effort ne rendent compte »")
    # protocole 5 (données individuelles)
    p5 = c["p5"]
    for d in ("mathematiques", "lecture", "sciences"):
        x = p5["N18"][d]
        g(x["s"] < 0 and lg.depasse(x["m25"], x["rec"], 0), "données individuelles, %s : à la répartition entre classes de 2015, la baisse est plus forte (« atténue arithmétiquement »)" % d)
    for d in ("mathematiques", "lecture"):
        g(all(b < a for a, b in p5["N18"][d]["classes"].values()), "données individuelles, %s : « dans chacune des catégories, plus bas »" % d)
    sc = p5["N18"]["sciences"]["classes"]
    g([k for k, (a, b) in sc.items() if not b < a] == ["d_premiere"],
      "données individuelles, sciences : « plus bas en 2025 dans trois catégories sur quatre » (la quatrième : première et après)")
    # protocole 8 (VERDICT_8.md, 12/11/2026) : les trois affirmations sur « première et après » et la première GT
    p8 = c["p8"]
    g(not any(p8[d]["a_premiere_et_apres"]["ecart"]["significatif"] for d in ("sciences", "mathematiques")),
      "première et après : « en sciences comme en mathématiques, sa variation n'est pas significative »")
    g(all(p8[d]["c_reste"][a]["n"] < 30 for d in DOM for a in ("2015", "2025"))
      and p8["sciences"]["b_premiere_gt"]["ecart"]["valeur"] < 0 <= p8["sciences"]["a_premiere_et_apres"]["ecart"]["valeur"],
      "première et après : « elle dépend des quelques élèves hors voie générale et technologique » (moins de trente élèves "
      "chaque année ; sans eux, le signe s'inverse en sciences)")
    g(all(p8[d]["b_premiere_gt"]["ecart"]["valeur"] < 0 for d in DOM),
      "première générale et technologique : « le score moyen est plus bas en 2025 dans les trois domaines »")
    g(c["p6"]["compo"]["classe"]["d_premiere"][1] < 5
      and c["p6"]["compo"]["classe"]["d_premiere"][1] == min(v[1] for v in c["p6"]["compo"]["classe"].values()),
      "composition : « la petite catégorie première et après, environ 3 % des élèves »")
    g(p5["n19_tous"], "données individuelles : le haut recule « dans tous les milieux »")
    # « sans écart établi entre favorisés et défavorisés » (27/11/2026, au lieu de « à peu près autant », que le protocole 5
    # n'établit pas) : critère de PROTOCOLE_5.md, N19, un écart entre quart favorisé et quart défavorisé ne s'établit qu'à
    # un facteur 1,5 ; il n'est atteint ici dans aucun sens, ni en lecture ni en mathématiques
    # la page donne le recul du quart le plus favorisé et du plus défavorisé, « sans test de la différence entre ces
    # reculs » (arbitrage 05, 27/11/2026) ; la garde garde le critère du protocole 5 (N19) : au-delà d'un facteur 1,5, cette
    # phrase ne suffirait plus et la page serait à revoir
    for d in ("lecture", "mathematiques"):
        q = p5["N19"][d]
        a4, a1 = abs(q["4"][0]), abs(q["1"][0])
        g(all(q[k][0] < 0 for k in ("1", "2", "3", "4")) and max(a4, a1) < 1.5 * min(a4, a1),
          "données individuelles, %s : favorisés et défavorisés « sans test de la différence » (sous le facteur 1,5 du protocole 5)" % d)
    # protocole 11 : « la plus grande partie de la baisse demeure » (verdict TIENT) ; non-réponse comptée comme une
    # catégorie, « la baisse demeure tout entière » (s <= 0) ; seuls répondants, « aux trois quarts » (0,70 à 0,80)
    p11 = c["p11"]
    g(p11["v22"] == "TIENT", "effort, protocole 11 : « la plus grande partie de la baisse des scores demeure »")
    g(all(abs(p11["N21_temoin"][d]["s"] - p5["N21"][d]) < 1e-6 for d in ("mathematiques", "lecture")),
      "effort, protocole 11 : son témoin reproduit N21 du protocole 5 (même calcul, mêmes données)")
    g(all(0.70 <= p11["N22"][d]["demeure"] <= 0.80 for d in ("mathematiques", "lecture")),
      "effort, protocole 11 : parmi les seuls répondants, la baisse « demeure aux trois quarts »")
    g(p11["nonreponse_pct"]["2022"] > 2 * p11["nonreponse_pct"]["2025"],
      "effort, protocole 11 : la non-réponse recule nettement de 2022 à 2025 (la proportion qui demeure en dépend)")
    # « comptés comme une catégorie, la baisse demeure tout entière » (27/11/2026 ; remplace « plus des neuf dixièmes ») :
    # la repondération sur l'effort de 2022, non-réponse comprise, ne réduit la baisse dans aucun des deux domaines
    g(all(v <= 0 for v in p5["N21"].values()), "données individuelles : non-réponse comptée comme une catégorie, « la baisse demeure tout entière »")
    # contre-expertise de la page (10/10/2026, P1) : « la France perd davantage de points que la moyenne de l'OCDE »
    g(all(lg.depasse(P[d]["ocde35_dif2015"], P[d]["dif"]["2015"]["v"], 0) for d in DOM),
      "PISA 2015-2025 : la France perd davantage de points que la moyenne de l'OCDE dans les trois domaines")
    # protocole 6 : composition conjointe (classe, sexe, diplôme des parents, origine) ; médiane par quart social
    p6 = c["p6"]
    B7 = c["p7"]["B"]
    # 12/11/2026 (contradicteur externe ; VERDICT_7, B) : « revient a peu pres au niveau observe » est retire de la prose,
    # la robustesse ne tenant pas (cas complets) ; la page dit « la baisse n'en est pas reduite », gardee ci-dessous.
    g(p6["v22"] == "TIENT" and p6["v22_robuste"] and all(x["rec"] <= x["m25"] for x in p6["N22"]["central"].values()),
      "composition conjointe : la baisse « ne diminue pas » dans les trois domaines")
    variantes = [p6["N22"][k] for k in ("a_classe_x_diplome", "b_diplome_deux_groupes", "c_avec_profession")] + [B7[k] for k in ("B2", "B3", "B4")]
    g(all(v[d]["rec"] - v[d]["m25"] < 1 for v in variantes for d in ("mathematiques", "lecture", "sciences")),
      "composition conjointe : « dans les variantes calculées avec la classe, la baisse n'est jamais inférieure de plus "
      "d'un point à la baisse observée » (rec - m25 < 1 : écart à la baisse observée, non à la spécification centrale)")
    # 27/11/2026 (vérification contradictoire ; VERDICT_6, décomposition descriptive) : sans la classe, la repondération
    # sur le sexe, le diplôme et l'origine « ramène la baisse » en mathématiques et en lecture et « l'efface presque » en
    # sciences ; avec la classe, « les deux mouvements se compensent presque exactement ».
    sc, ce = p6["N22"]["social_sans_classe"], p6["N22"]["central"]
    dec, obs = (lambda x: x["m15"] - x["rec"]), (lambda x: x["m15"] - x["m25"])
    g(all(obs(sc[d]) - dec(sc[d]) >= 5 for d in ("mathematiques", "lecture"))
      and dec(sc["sciences"]) < 1.5 <= obs(sc["sciences"]) and all(abs(x["s"]) <= 0.1 for x in ce.values()),
      "composition sans la classe : baisse « ramenée » en mathématiques et en lecture, « presque effacée » en sciences ; "
      "avec la classe, « dont la repondération accroît la baisse » (garde du protocole 5, N18, plus haut), « les deux "
      "mouvements se compensent presque exactement »")
    g(all(B7["B3"][d]["rec"] <= B7["B3"][d]["m25"] for d in ("mathematiques", "lecture", "sciences")),
      "composition conjointe : sur les élèves à la famille renseignée, la repondération « ne réduit pas non plus la baisse »")
    g(B7["B5"]["ecart_max"] < 1, "composition conjointe : croisements retrouvés « à moins d'un point »")
    a_, b_ = p6["compo"]["origine"]["manquant"]
    g(b_ > 2 * a_, "composition conjointe : l'origine est bien plus souvent non renseignée en 2025")
    g(all(p6["N23"][d][q]["P50"][0] < 0 and abs(p6["N23"][d][q]["P50"][0]) > 1.96 * p6["N23"][d][q]["P50"][1]
          for d in ("lecture", "mathematiques") for q in "1234"),
      "médiane par quart social : l'élève médian « recule » dans chacun des quatre quarts, significativement")
    a, b = p6["compo"]["diplome"]["manquant"]
    g(b > 2 * a, "composition conjointe : le diplôme des parents est « bien plus souvent » non renseigné en 2025 qu'en 2015")
    # protocole 2, N8 : la composition masque la baisse (sciences)
    cp = c["comp"]
    D_ = cp["moyenne_2025"] - cp["moyenne_2015"]
    g(lg.depasse(cp["moyenne_2025"], cp["recompose_2025"], 0) and cp["recompose_2025"] - cp["moyenne_2015"] < D_,
      "composition : « à composition de 2015, la baisse serait plus forte »")
    pc = c["p6"]["compo"]["classe"]   # parts citées dans la prose : données individuelles (protocole 7 D)
    g(20 <= pc["a_troisieme_et_moins"][0] < 25 and pc["a_troisieme_et_moins"][1] < 10,
      "composition : « de près d'un quart à moins d'un dixième »")
    g(pc["c_seconde_pro_cap"][1] / pc["c_seconde_pro_cap"][0] > 1.5, "composition : la voie professionnelle « a nettement augmenté »")
    g(cp["moyenne_2025"] - cp["recompose_2025"] > 0, "composition : l'effet de répartition « relève » la moyenne")
    # protocole 2, N9 : dans l'OCDE, la baisse surtout en bas ; en France, tout le spectre (maths, sciences), le haut en lecture
    pct = c["pct"]
    for d in DOM:
        g(pct[d]["OCDE"][4] - pct[d]["OCDE"][0] > 10, "%s : OCDE « surtout en bas » (P90 recule bien moins que P10)" % d)
    for d in ("mathematiques", "sciences"):
        g(abs(pct[d]["France"][4] - pct[d]["France"][0]) <= 5, "%s : France « tout le spectre »" % d)
    g(pct["lecture"]["France"][4] - pct["lecture"]["France"][0] < -5, "lecture : France, « le haut davantage »")
    g(pct["mathematiques"]["France"][4] < 2 * pct["mathematiques"]["OCDE"][4], "maths : P90 France recule plus de deux fois plus que l'OCDE")
    for d in DOM:   # « dans la moyenne de l'OCDE, la baisse s'atténue quand on remonte la distribution »
        o_ = pct[d]["OCDE"]
        g(o_[0] < o_[2] < o_[4], "%s : OCDE, recul P10 > P50 > P90" % d)
    for d in ("lecture", "mathematiques"):   # « en France, le milieu et le haut reculent au moins autant que le bas »
        f_ = pct[d]["France"]
        g(f_[2] <= f_[0] and f_[4] <= f_[0], "%s : France, P50 et P90 reculent au moins autant que P10" % d)
    f_ = pct["lecture"]["France"]
    g(f_[2] <= 1.4 * f_[0] and f_[4] <= 1.4 * f_[0], "lecture : France, milieu et haut « bien davantage » que le bas")
    g(all(v < cp["s"] for v in cp["sensibilites"].values()), "composition : variantes « même sens, effet un peu plus fort »")
    f_ = pct["sciences"]["France"]
    g(f_[2] <= 0.65 * f_[0] and f_[4] <= 0.65 * f_[0], "sciences : France, « presque autant »")
    # protocole 2, N10 (descriptif) : « la plus forte baisse de l'effort déclaré des pays de l'OCDE », « deux fois la moyenne »
    ef = c["eff"]
    g(ef["rang"] == 1 and ef["france_sig"], "effort : « la plus forte baisse », significative")
    # 12/11/2026 : la prose ne cite plus le nombre de pays (« parmi les pays de l'OCDE mesurés aux deux dates ») ; le jeu
    # publié doit compter les seuls pays mesurés en 2022 et en 2025 : 37, Luxembourg exclu (calc_niveau_2.py, N10).
    g(ef["n_pays"] == 37, "effort : 37 pays mesurés aux deux dates dans le jeu publié (Luxembourg sans 2022)")
    g(1.8 <= ef["france_d"] / ef["ocde_d"] < 2.2, "effort : « deux fois la moyenne de l'OCDE »")
    for d in DOM:
        x = P[d]["dif"]["2015"]
        g(x["v"] < 0 and x["sig"], "%s : « baisse depuis 2015 » exige une baisse significative" % d)
        g(P[d]["dif"]["2022"]["v"] < 0, "%s : la baisse 2022-2025 doit être une baisse" % d)
    # « sur la série longue » : lecture et mathématiques significatives, sciences non
    g(P["lecture"]["dif"][str(P["lecture"]["premier_cycle"])]["sig"] and P["lecture"]["dif"][str(P["lecture"]["premier_cycle"])]["v"] < 0,
      "lecture : baisse significative depuis le premier cycle")
    g(P["mathematiques"]["dif"][str(P["mathematiques"]["premier_cycle"])]["sig"], "mathématiques : baisse significative depuis le premier cycle")
    g(not P["sciences"]["dif"][str(P["sciences"]["premier_cycle"])]["sig"], "sciences : « pas significatif depuis 2006 »")
    g(P["sciences"]["dif"]["2022"]["sig"] is False, "sciences : « l'évolution n'est pas significative » depuis 2022")
    g(P["lecture"]["dif"]["2022"]["sig"] and P["mathematiques"]["dif"]["2022"]["sig"], "lecture et maths : baisse significative depuis 2022")
    # N2 : mathématiques plus forte sous les trois variantes ; lecture à la limite ; sciences dans la moyenne
    m = P["mathematiques"]["n2"]
    g(lg.depasse(m["q1"], m["france"], 0) and all(lg.depasse(v["q1"], m["france"], 0) for v in m["variantes"].values()),
      "maths : « plus que les trois quarts des pays, quel que soit le groupe »")
    lec = P["lecture"]["n2"]
    g(lec["q1"] <= lec["france"] <= lec["q3"] and lec["france"] - lec["q1"] < 1.0, "lecture : « comme les autres, à la limite »")
    s = P["sciences"]["n2"]
    g(s["q1"] <= s["france"] <= s["q3"], "sciences : « comme les autres »")
    g(m["rang"] <= m["n"] // 4, "maths : rang dans le premier quart")
    # « l'écart au premier quartile est du même ordre que la marge d'erreur de la variation française » (maths)
    eq = m["q1"] - m["france"]
    g(0.5 <= eq / P["mathematiques"]["dif"]["2015"]["se"] <= 2.0, "maths : écart au premier quartile « du même ordre » que l'erreur type")
    # « en lecture et en mathématiques, l'essentiel s'est produit depuis 2018 » : la baisse 2018-2025 dépasse celle de
    # 2015-2018 (en sciences, les deux sous-périodes ne sont pas significatives : la phrase ne les couvre plus, 27/11/2026)
    for d in ("lecture", "mathematiques"):
        f_ = P[d]["france"]
        g(f_["2015"] - f_["2018"] < f_["2018"] - f_["2025"], "%s : « l'essentiel depuis 2018 »" % d)
    # « sans les N pays dont l'échantillon ne respecte pas toutes les normes » (nombre écrit en lettres)
    g(m["n"] - m["variantes"]["sans_asterisque"]["n"] in LETTRES, "nombre de pays à astérisque écrit en lettres")
    # « il ressemble à celui de l'OCDE » (hausse du bas, France moins de 1,5 fois l'OCDE) ; « plus que divisée par deux » en maths
    for d in ("lecture", "mathematiques"):
        f_, o_ = P[d]["niveaux"]["France"], P[d]["niveaux"][OC]
        g(0 < f_["bas25"] - f_["bas15"] < 1.5 * (o_["bas25"] - o_["bas15"]), "%s : hausse du bas « comme l'OCDE »" % d)
    fm = P["mathematiques"]["niveaux"]["France"]
    g(2.0 <= fm["haut15"] / fm["haut25"] < 2.5, "maths : « plus que divisée par deux »")
    # seconde : « retour au niveau de 2019 » en français (GT) ; « environ deux candidats par admis » dans au moins trois disciplines
    g(c["sec"]["GT francais"]["2025"] == c["sec"]["GT francais"]["2019"], "seconde : « retour au niveau de 2019 »")
    # N3 : le bas gonfle plus que le haut ne fond ; perte au sommet bien plus forte que l'OCDE en lecture et maths
    for d in DOM:
        f = P[d]["niveaux"]["France"]
        g(f["bas25"] - f["bas15"] > abs(f["haut25"] - f["haut15"]), "%s : « le bas gonfle plus que le haut ne fond »" % d)
    for d in ("lecture", "mathematiques"):
        f, o = P[d]["niveaux"]["France"], P[d]["niveaux"][OC]
        g(f["haut15"] - f["haut25"] > 2 * (o["haut15"] - o["haut25"]), "%s : « bien plus que l'OCDE » au sommet (plus du double)" % d)
    fl = P["lecture"]["niveaux"]["France"]
    g(2.5 <= fl["haut15"] / fl["haut25"] < 3.0, "lecture : « presque divisée par trois »")
    # écart social (protocole 7) : réduit avec l'indice de l'OCDE ; avec des mesures comparables entre 2015 et 2025,
    # réduit en lecture seulement, moins fortement ; non significatif en mathématiques et en sciences
    so = P["lecture"]["social"]["France"]
    g(so["var"] < 0 and so["var_sig"] and so["haut"]["2015"] - so["haut"]["2025"] > 2 * (so["bas"]["2015"] - so["bas"]["2025"]),
      "lecture, indice de l'OCDE : l'écart « passerait de … à … » (valeurs affichées ; aucune tendance tirée de cet indice)")
    p7 = c["p7"]["A"]
    sg = lambda v: abs(v[0]) > 1.96 * v[1]
    g(all(p7[i]["lecture"]["d_ecart"][0] < 0 and sg(p7[i]["lecture"]["d_ecart"])
          and abs(p7[i]["lecture"]["d_ecart"][0]) < abs(so["var"]) for i in ("I1", "I2")),
      "mesures comparables : en lecture, l'écart « se réduit aussi, moins fortement »")
    g(not any(sg(p7[i][d]["d_ecart"]) for i in ("I1", "I2") for d in ("mathematiques", "sciences")),
      "mesures comparables : « pas de réduction significative en mathématiques ni en sciences »")
    g(c["p7"]["a3"] == "TIENT" and c["p7"]["a4"] == "TIENT"
      and all(p7[i][d][p][q][0] < 0 and sg(p7[i][d][p][q]) for i in ("I1", "I2") for d in ("lecture", "mathematiques")
              for p in ("P90", "P50") for q in "1234"),
      "mesures comparables : le sommet et la médiane « reculent aussi dans chaque quart »")
    # échantillon : « près de huit sur dix au lycée »
    g(c["lycee"] >= 85, "« PISA mesure donc surtout, en France, les compétences d'élèves qui viennent d'entrer au lycée » : "
      "au moins 85 % des jeunes de 15 ans représentés sont au lycée")
    g(c["seconde_gt"] > 50, "« plus de la moitié en seconde générale et technologique »")
    # N4 : sens contraire en mathématiques, même sens en français ; DEPP : idem en standardisé
    sec = c["sec"]
    g(lg.depasse(sec["GT maths"]["2024"], sec["GT maths"]["2021"], 0) and P["mathematiques"]["dif"]["2022"]["v"] < 0,
      "seconde : « en mathématiques, le test de seconde monte quand PISA baisse »")
    g(lg.depasse(sec["GT francais"]["2021"], sec["GT francais"]["2024"], 0), "seconde : « en français, les deux baissent »")
    gen = c["gen"]
    tm = next(v for k, v in gen.items() if k[0].startswith("Tests") and k[1].startswith("Math"))
    tf = next(v for k, v in gen.items() if k[0].startswith("Tests") and k[1].startswith("Fran"))
    pm = next(v for k, v in gen.items() if k[0] == "PISA" and k[1].startswith("Culture"))
    pl = next(v for k, v in gen.items() if k[0] == "PISA" and k[1].startswith("Compr"))
    g(tm["d100"] > 0 > pm["d100"] and tf["d100"] < 0 and pl["d100"] < 0, "figure DEPP : signes des écarts standardisés")
    g(abs(tf["d100"]) < abs(pl["d100"]), "figure DEPP : « en français, la seconde baisse moins que PISA »")
    # TIMSS Advanced
    g(c["timss"]["maths"]["dif"] < 0 and c["timss"]["physique"]["dif"] < 0, "TIMSS Advanced : baisse")
    # « elle a vérifié […] que la différence d'échantillon n'explique que N points de la baisse » (DEPP, NI 16-35) :
    # au plus un dixième de la baisse publiée, et au moins deux points (accord de « points »)
    gain = c["tr"]["timss_adv_maths_2015_sans_redoublants"] - c["timss"]["maths"]["2015"]
    g(2 <= gain <= 0.1 * abs(c["timss"]["maths"]["dif"]),
      "TIMSS Advanced : la différence d'échantillon « n'explique que » quelques points de la baisse (un dixième au plus)")
    # P1 : sélectivité en baisse dans les cinq disciplines, seuil d'un tiers atteint en anglais seulement
    p1 = c["p1"]
    g(all(v["var"] < 0 for v in p1.values()), "P1 : « moins de candidats par admis dans les cinq disciplines »")
    g(min(-v["var"] for v in p1.values()) > 0.2, "P1 : « d'un quart à un tiers » (au moins un cinquième partout)")
    # P2/P3 : « de moitié » ; au secondaire plus que l'OCDE, l'inverse avec le primaire
    p2 = c["p2"]
    g(1.4 <= p2[max(p2)] / p2[min(p2)] <= 1.6, "P2 : « a augmenté de moitié »")
    # Protocole 9 (27/11/2026) : évaluations nationales de la DEPP, millésime 2026. Chaque qualificatif du chapô, de la
    # description, de la liste, de la grille, du paragraphe qui la suit, de la seconde 2026, de la synthèse, des questions
    # fréquentes et de « Réutiliser » est recalculé sur les séries (variations_p9), jamais lu dans les verdicts écrits de
    # l'extrait. Règles d'écriture de PROTOCOLE_9.md : « recul » ou « hausse » à deux points ou plus (R9-2).
    dn, p9, v9 = c["dn"], c["p9"], variations_p9(c)
    fr = {ev: v9[(ev, "francais")][0] for ev in FEN9}
    g(all(d <= -2 for d in fr.values()),
      "protocole 9 : « en français, les trois reculent » (depuis 2021, quatrième depuis 2023) -- lu : %s" % fr)
    ma = {ev: v9[(ev, "mathematiques")][0] for ev in FEN9}
    sens_ma = {"recul" if d <= -2 else ("hausse" if d >= 2 else "meme") for d in ma.values()}
    g(len(sens_ma) > 1 and sens_ma != {"recul"},
      "protocole 9 : « en mathématiques, elles ne vont pas dans le même sens », « mais pas toutes » -- lu : %s" % ma)
    # 27/11/2026 (vérification contradictoire, règle A) : toute variation se décrit, sans seuil de deux points ; la
    # grille écrit « 1 point de moins » pour la sixième (singulier : l'écart doit valoir exactement un point).
    g(ma["sixieme"] == -1 and ma["quatrieme"] <= -2 and ma["seconde_2v"] >= 2,
      "protocole 9, grille : sixième « 1 point de moins », quatrième « points de moins », seconde « points de plus »")
    s2f = dn["seconde_2v francais"]
    g(p9["seconde_deux_voies_phrases"]["fr_plus_bas_2019_2026"] and s2f[2026] == min(s2f.values()),
      "protocole 9 : seconde, deux voies, français « le plus bas depuis 2019 »")
    s6 = dn["sixieme francais"]
    g(s6[2020] == s6[2021] == max(s6.values()) and s6[2017] < s6[2020] and s2f[2019] < s2f[2021],
      "protocole 9 : en sixième et en seconde, le recul « suit une hausse jusqu'en 2020-2021 »")
    g(v9[("sixieme", "francais")][1] >= 2, "protocole 9 : « la sixième reste au-dessus de 2017 »")
    g(v9[("seconde_2v", "francais")][1] <= -1, "protocole 9 : la seconde, deux voies, « sous son niveau de 2019 »")
    # 27/11/2026 : la DEPP écrit la sixième « stable » de 2025 à 2026 (2026-E24, p. 61) ; la page décrit la variation
    # (règle A de la vérification contradictoire : aucun seuil) et attribue « stable » à la DEPP : « la quatrième perd
    # N points, la seconde N et la sixième 1, que la DEPP juge stable ».
    g(v9[("quatrieme", "mathematiques")][2] <= -2 and v9[("seconde_2v", "mathematiques")][2] <= -2
      and -1 <= v9[("sixieme", "mathematiques")][2] < 0,
      "protocole 9 : de 2025 à 2026, en mathématiques, « la quatrième perd N points, la seconde N et la sixième 1, que la "
      "DEPP juge stable »")
    ph9 = p9["seconde_deux_voies_phrases"]
    g(v9[("sixieme", "mathematiques")][1] >= 2 and ph9["ma_2019_2021"][0] >= 2 and v9[("seconde_2v", "mathematiques")][0] >= 2
      and v9[("seconde_2v", "mathematiques")][1] <= -2 and c["sec"]["GT maths"]["2019"] - c["sec"]["GT maths"]["2021"] >= 2,
      "protocole 9 (R9-4), mathématiques : « le sens dépend de l'année de départ » (sixième au-dessus de 2017 ; seconde, "
      "deux voies, recul de 2019 à 2021, hausse depuis 2021, sous 2019 en 2026 ; seconde GT plus haute en 2019 qu'en 2021)")
    sig9 = p9["occurrences_significati"]
    g(all(v == 0 for k, v in sig9.items() if "e26" not in k) and all(v <= 1 for k, v in sig9.items() if "e26" in k),
      "protocole 9 : « la DEPP ne publie aucun test de significativité » (seule occurrence admise : 2026-E26, p. 13, hors statistique)")
    g(p9["toulouse_absente_2026"] is True, "protocole 9 : « résultats de 2026 hors académie de Toulouse »")
    g(p9["seconde_items_repris_2026"] is True and abs(dn["seconde_gt francais"][2026] - dn["seconde_gt francais"][2025]) <= 1
      and dn["seconde_gt mathematiques"][2026] - dn["seconde_gt mathematiques"][2025] <= -2,
      "protocole 9, seconde 2026 : « épreuves reprises à l'identique », « stable en français », « en baisse » en mathématiques")
    g(all(p9["temoins"].values()), "protocole 9 : témoins du calcul (valeurs 2025 citées, étiquettes, texte de la seconde)")
    g(all({int(a): v for a, v in c["sec"][k].items()} == {a: v for a, v in dn[k9].items() if a < 2026}
          for k, k9 in (("GT francais", "seconde_gt francais"), ("GT maths", "seconde_gt mathematiques"),
                        ("Pro francais", "seconde_pro francais"))),
      "protocole 9 : la seconde 2019-2025 de l'extrait 9 est celle du premier extrait")
    # Protocole 10 (27/11/2026) : CEDRE. Chaque qualificatif (« baisse significative », « ne varie pas significativement »,
    # « hausse significative », passage à l'écran) est recalculé sur les séries et le gras lus par calc_niveau_10.py.
    ce, p10 = c["ce"], c["p10"]

    def evo(cle, a0, a1):
        return ce[cle][a1]["score"] - ce[cle][a0]["score"], ce[cle][a1]["sig"]
    d1, s1 = evo("mathematiques ecole", 2014, 2019)
    d0, s0 = evo("mathematiques college", 2008, 2014)
    d2, s2 = evo("mathematiques college", 2014, 2019)
    g(d1 < 0 and s1 and d0 < 0 and s0 and d2 < 0 and s2 and p10["N27_maths_baisse_2014_2019_deux_niveaux"],
      "CEDRE, mathématiques : baisse significative de 2014 à 2019 en fin d'école, de 2008 à 2014 et de 2014 à 2019 en fin de collège")
    d0, s0 = evo("sciences college", 2013, 2018)
    d1, s1 = evo("sciences college", 2018, 2024)
    g(d0 < 0 and s0 and d1 < 0 and s1, "CEDRE, sciences : baisses significatives en fin de collège en 2018 puis en 2024")
    g(not any(v["sig"] for v in ce["sciences ecole"].values()), "CEDRE, sciences : en fin d'école, « ne varie pas significativement »")
    d0, s0 = evo("francais ecole", 2015, 2021)
    g(d0 > 0 and s0 and not ce["francais college"][2021]["sig"],
      "CEDRE, français : hausse significative en fin d'école, aucune variation significative en fin de collège (2015-2021)")
    g(p10["maths_2019_passage_ecran"] is True, "CEDRE, mathématiques 2019 : passage à l'écran (réserve au contact)")
    th = p10["temoin_hcsp"]
    g(all(abs(th["calcule"][k] - th["hcsp"][k]) <= 0.03 for k in th["hcsp"]) and len(th["hcsp"]) == 3,
      "CEDRE : témoin du HCSP sur les valeurs transcrites des mathématiques")
    # CAPES (relecture R3, 27/11/2026) : la page nomme les « cinq disciplines suivies ici »
    g(sorted(c["p1"]) == ["anglais", "histoire-geographie", "lettres modernes", "mathematiques", "physique-chimie"],
      "CAPES : « les cinq disciplines suivies ici » (lettres modernes, mathématiques, histoire-géographie, anglais, physique-chimie)")
    # Effort déclaré : « plus des neuf dixièmes » de la baisse demeurent, non-réponses en catégorie à part (protocole 5,
    # N21). La relecture R1 (27/11/2026) relève que ce résultat tient à cette catégorie ; le calcul sur les seuls
    # répondants (protocole 2, N10, écarté par un contrôle écrit d'avance) n'est pas dans l'extrait : décision de l'auteur
    # (A_ARBITRER.md du lot niveau-depp-2026).
    g(all(1 - c["p5"]["N21"][d] >= 0.9 for d in ("mathematiques", "lecture")),
      "effort : « plus des neuf dixièmes » de la baisse demeurent, non-réponses en catégorie à part (N21)")
    # Blocs citables (12/11/2026, modèle : garde 6 de update_parcoursup.py) : les repères du haut de page et chaque
    # « résultat en une phrase » ne portent aucune VALEUR saisie, seulement des jetons. Les millésimes (1995-2025),
    # écrits en clair sur cette page depuis l'origine, restent permis, comme « CM1 » et les niveaux de PISA nommés
    # (« niveaux 5 et 6 », « niveau 2 ») et la population de PISA (« 15 ans ») : ce sont des noms, pas des valeurs.
    page = (ROOT / "content" / "le-niveau-des-eleves-baisse-t-il" / "_index.md").read_text(encoding="utf-8")
    if c.get("page_mut"):
        assert page.count(c["page_mut"][0]) == 1, "mutation : passage introuvable"
        page = page.replace(*c["page_mut"])
    blocs = [("résultat en une phrase", x) for x in re.findall(r'<div class="resultat-phrase">(.*?)</div>', page, flags=re.S)]
    blocs += [("repère du haut de page", x) for x in re.findall(r'^\s+(?:fort|texte|precision):\s*"(.*)"\s*$', page, flags=re.M)]
    g(len([b for b in blocs if b[0].startswith("rés")]) >= 4 and len([b for b in blocs if b[0].startswith("rep")]) == 9,
      "blocs citables : quatre « résultats en une phrase » au moins, trois repères de trois champs")
    for nom_, x in blocs:
        nu = re.sub(r"\{\{[<%].*?[%>]\}\}", " ", x, flags=re.S)
        nu = re.sub(r"\{[a-z_]+\.[a-z0-9_]+\}", " ", nu)
        nu = re.sub(r"<[^>]+>|&[a-z]+;|&#\d+;", " ", nu)
        nu = re.sub(r"\b(?:19|20)\d\d\b|niveaux? \d(?: et \d)?|\b15 ans\b", " ", nu)
        saisi = re.findall(r"\b\d[\d  ,.]*", nu)
        g(not saisi, "bloc citable sans valeur saisie (%s) -- lu : %s" % (nom_, ", ".join(saisi[:3])))
    return n


# ------------------------------------------------------------------ affichage
def affichage(c):
    P = c["P"]
    A = {}
    for d in DOM:
        k = COURT[d]
        f = P[d]["france"]
        A[k + "_15"] = nb(f["2015"], 0)
        A[k + "_25"] = nb(f["2025"], 0)
        A[k + "_v15"] = nb(-P[d]["dif"]["2015"]["v"], 0)
        A[k + "_v22"] = nb(-P[d]["dif"]["2022"]["v"], 0)
        a0 = str(P[d]["premier_cycle"])
        A[k + "_an0"] = a0
        A[k + "_0"] = nb(f[a0], 0)
        A[k + "_vlong"] = nb(-P[d]["dif"][a0]["v"], 0)
        A[k + "_ocde_v15"] = nb(-P[d]["ocde35_dif2015"], 0)
        n2 = P[d]["n2"]
        A[k + "_rang"] = str(n2["rang"])
        A[k + "_mieux"] = str(n2["n"] - n2["rang"])
        A[k + "_q1"] = nb(-n2["q1"], 0)
        A[k + "_med"] = nb(-n2["mediane"], 0)
        nv, no = P[d]["niveaux"]["France"], P[d]["niveaux"][OC]
        for kk in ("bas15", "bas25", "haut15", "haut25"):
            A[k + "_" + kk] = nb(nv[kk])
            A[k + "_o" + kk] = nb(no[kk])
        A[k + "_dbas"] = nb(nv["bas25"] - nv["bas15"], 0)
        so = P[d]["social"]["France"]
        A[k + "_ec15"] = nb(so["ecart"]["2015"], 0)
        A[k + "_ec25"] = nb(so["ecart"]["2025"], 0)
        A[k + "_qh"] = nb(so["haut"]["2015"] - so["haut"]["2025"], 0)
        A[k + "_qb"] = nb(so["bas"]["2015"] - so["bas"]["2025"], 0)
    A["math_ecart_q1"] = nb(P["mathematiques"]["n2"]["q1"] - P["mathematiques"]["n2"]["france"], 0)
    A["math_se"] = nb(P["mathematiques"]["dif"]["2015"]["se"], 0)
    A["n_ocde"] = str(P["mathematiques"]["n2"]["n"])
    A["n_etoile"] = LETTRES[P["mathematiques"]["n2"]["n"] - P["mathematiques"]["n2"]["variantes"]["sans_asterisque"]["n"]]
    A["n_autres"] = str(P["mathematiques"]["n2"]["n"] - 1)
    A["lycee"] = nb(c["lycee"], 0)
    A["seconde_gt"] = nb(c["seconde_gt"], 0)
    A["seconde_pro"] = nb(c["seconde_pro"], 0)
    sec = c["sec"]
    for cle, k in (("GT francais", "sf"), ("GT maths", "sm"), ("Pro francais", "pf"), ("Pro maths", "pm")):
        for a in ("2019", "2021", "2024", "2025"):
            A["%s_%s" % (k, a[2:])] = nb(sec[cle][a], 0)
    A["sm_v"] = nb(sec["GT maths"]["2024"] - sec["GT maths"]["2021"], 0)
    A["sf_v"] = nb(sec["GT francais"]["2021"] - sec["GT francais"]["2024"], 0)
    # Protocole 9 (27/11/2026) : évaluations nationales de la DEPP, millésime 2026 -- séries lues par calc_niveau_9.py dans
    # les tableurs de 2025 et le texte des documents de 2026 ; variations en valeur absolue, le sens est porté par le
    # verbe et gardé (gardes « protocole 9 »).
    dn = c["dn"]
    for cle, k in (("sixieme francais", "six_fr"), ("sixieme mathematiques", "six_ma"), ("quatrieme francais", "q4_fr"),
                   ("quatrieme mathematiques", "q4_ma"), ("seconde_gt francais", "sgt_fr"),
                   ("seconde_gt mathematiques", "sgt_ma"), ("seconde_2v francais", "s2v_fr"),
                   ("seconde_2v mathematiques", "s2v_ma"), ("seconde_pro francais", "spro_fr")):
        for a, v in dn[cle].items():
            A["%s_%s" % (k, str(a)[2:])] = nb(v, 0)
    # Protocole 10 (27/11/2026) : CEDRE, scores par discipline, niveau et année (valeur du jeton : score arrondi)
    for cle, k in (("mathematiques ecole", "ce_ma_e"), ("mathematiques college", "ce_ma_c"), ("sciences ecole", "ce_sc_e"),
                   ("sciences college", "ce_sc_c"), ("francais ecole", "ce_fr_e"), ("francais college", "ce_fr_c")):
        for a, v in c["ce"][cle].items():
            A["%s_%s" % (k, str(a)[2:])] = nb(v["score"], 0)
    for (ev, dom), (d_fen, d_deb, d_25) in variations_p9(c).items():
        k = {"sixieme": "six", "quatrieme": "q4", "seconde_gt": "sgt", "seconde_2v": "s2v"}[ev] + "_" + dom[:2]
        A[k + "_dfen"], A[k + "_d25"] = nb(abs(d_fen), 0), nb(abs(d_25), 0)
        if d_deb is not None:
            A[k + "_ddeb"] = nb(abs(d_deb), 0)
    # seconde, deux voies, mathématiques : recul de 2019 à 2021 écrit par la DEPP (2026-E27), fenêtre de sensibilité (R9-4)
    A["s2v_ma_d1921"] = nb(c["p9"]["seconde_deux_voies_phrases"]["ma_2019_2021"][0], 0)
    for (ev, dom), v in c["gen"].items():
        k = ("t" if ev.startswith("Tests") else "p") + ("m" if dom.startswith(("Math", "Culture")) else "f")
        A["g_" + k] = nb(abs(v["d100"]), 0)
    for d, t in c["timss"].items():
        A["timss_%s_95" % d[:4]] = str(t["1995"])
        A["timss_%s_15" % d[:4]] = str(t["2015"])
        A["timss_%s_v" % d[:4]] = str(-t["dif"])
    A["timss_redoub"] = str(c["tr"]["timss_adv_maths_2015_sans_redoublants"] - c["timss"]["maths"]["2015"])
    A["pirls_dif"] = nb(c["tr"]["pirls_dif_16_21"], 0)   # variation publiée par la DEPP (TRANSCRITES), sans signe
    p1 = c["p1"]
    A["p1_min"] = nb(-100 * max(v["var"] for v in p1.values()), 0)
    A["p1_max"] = nb(-100 * min(v["var"] for v in p1.values()), 0)
    p2 = c["p2"]
    A["contr_a0"], A["contr_a1"] = str(min(p2)), str(max(p2))
    A["contr_0"], A["contr_1"] = nb(p2[min(p2)]), nb(p2[max(p2)])
    A["nq_fr"] = nb(c["p3"]["France"]["secondaire"])
    A["nq_ocde"] = nb(c["p3"]["OECD average"]["secondaire"])
    # protocole 5
    p5 = c["p5"]
    for d, k in (("mathematiques", "math"), ("lecture", "lect"), ("sciences", "sci")):
        x = p5["N18"][d]
        A["p5_%s_obs" % k] = nb(x["m15"] - x["m25"], 0)
        A["p5_%s_rec" % k] = nb(x["m15"] - x["rec"], 0)
    for d, k in (("mathematiques", "math"), ("lecture", "lect")):
        a, b = p5["N18"][d]["classes"]["b_seconde_gt"]
        A["p5_%s_gt15" % k], A["p5_%s_gt25" % k], A["p5_%s_gtd" % k] = nb(a, 0), nb(b, 0), nb(a - b, 0)
        q = p5["N19"][d]
        vals = [-q[j][0] for j in ("1", "2", "3", "4")]
        A["p5_%s_q_min" % k], A["p5_%s_q_max" % k] = nb(min(vals), 0), nb(max(vals), 0)
        # quart le plus favorisé (4) et le plus défavorisé (1) : calc_niveau_5.py, l. 164-165 (arbitrage 05)
        A["p5_%s_q4" % k], A["p5_%s_q1" % k] = nb(-q["4"][0], 0), nb(-q["1"][0], 0)
    # protocole 11 : effort déclaré et non-réponse
    p11 = c["p11"]
    A["eff_nr22"], A["eff_nr25"] = nb(p11["nonreponse_pct"]["2022"], 0), nb(p11["nonreponse_pct"]["2025"], 0)
    A["eff_rep_math"], A["eff_rep_lect"] = (nb(100 * p11["N22"][d]["demeure"], 0) for d in ("mathematiques", "lecture"))
    # protocole 6
    p6 = c["p6"]
    for d, k in (("mathematiques", "math"), ("lecture", "lect"), ("sciences", "sci")):
        x = p6["N22"]["central"][d]
        A["p6_%s_rec" % k] = nb(x["m15"] - x["rec"], 0)
    # 27/11/2026 : baisse à la composition sociale de 2015 SANS la classe (décomposition descriptive du protocole 6)
    for d, k in (("mathematiques", "math"), ("lecture", "lect")):
        x = p6["N22"]["social_sans_classe"][d]
        A["sansc_%s" % k] = nb(x["m15"] - x["rec"], 0)
    A["p6_dipl_nr15"], A["p6_dipl_nr25"] = (nb(v, 0) for v in p6["compo"]["diplome"]["manquant"])
    A["p6_orig_nr15"], A["p6_orig_nr25"] = (nb(v, 0) for v in p6["compo"]["origine"]["manquant"])
    for d, k in (("mathematiques", "math"), ("lecture", "lect")):
        vals = [-p6["N23"][d][q]["P50"][0] for q in "1234"]
        A["p6_%s_med_min" % k], A["p6_%s_med_max" % k] = nb(min(vals), 0), nb(max(vals), 0)
    # protocole 3
    p3 = c["t3"]
    A["t3_n"] = str(p3["n"])
    A["t3_rang_l"] = LETTRES[p3["rang"]]
    A["t3_fr_dt"] = nb(-p3["pays"]["France"]["dT"], 0)
    A["t3_fr_dp"] = nb(-p3["pays"]["France"]["dP"], 0)
    # protocole 2
    ae = c["ae"]
    for lib, k in (("TIMSS CM1 maths", "tcm1"), ("TIMSS 4e maths", "t4e"), ("TIMSS CM1 sciences", "tcm1s"), ("TIMSS 4e sciences", "t4es")):
        for a, v in ae["timss"][lib].items():
            A["%s_%s" % (k, a[2:])] = str(v["score"])
    for a, v in ae["pirls"].items():
        A["pirls_" + a[2:]] = nb(v["score"], 0)
    cp = c["comp"]
    pc = c["p6"]["compo"]["classe"]   # données individuelles (protocole 7 D)
    # 12/11/2026 : au dixième, sinon « moins d'un dixième » s'affichait avec « 10 % » (9,5 au calcul)
    A["comp_retard15"], A["comp_retard25"] = (nb(v, 1) for v in pc["a_troisieme_et_moins"])
    A["comp_pro15"], A["comp_pro25"] = (nb(v, 0) for v in pc["c_seconde_pro_cap"])
    A["comp_prem25"] = nb(pc["d_premiere"][1], 0)
    i1 = c["p7"]["A"]["I1"]["lecture"]
    A["p7_lect_i1_15"], A["p7_lect_i1_25"] = nb(i1["ecart_2015"][0], 0), nb(i1["ecart_2025"][0], 0)
    pct = c["pct"]
    for d in DOM:
        k = COURT[d]
        A[k + "_p50"], A[k + "_op50"] = nb(-pct[d]["France"][2], 0), nb(-pct[d]["OCDE"][2], 0)
        A[k + "_p10"], A[k + "_p90"] = nb(-pct[d]["France"][0], 0), nb(-pct[d]["France"][4], 0)
        A[k + "_op10"], A[k + "_op90"] = nb(-pct[d]["OCDE"][0], 0), nb(-pct[d]["OCDE"][4], 0)
    ef = c["eff"]
    A["eff_22"], A["eff_25"] = nb(ef["france"]["2022"], 2), nb(ef["france"]["2025"], 2)
    A["eff_d"], A["eff_od"] = nb(-ef["france_d"], 2), nb(-ef["ocde_d"], 2)
    A["eff_n"] = str(ef["n_pays"])
    if not float(A["comp_retard25"].replace(",", ".").replace(" ", "")) < 10:
        fail("affichage : « moins d'un dixième » contredit par la part affichée (%s %%)" % A["comp_retard25"])
    return A


# ------------------------------------------------------------------ figures
def esc(s: str) -> str:
    return html.escape(s, quote=False)


def tete(fid, titre, desc, h):
    return ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" font-variant-numeric="tabular-nums" '
            'aria-labelledby="%s-t %s-d" font-family="%s">' % (W, h, fid, fid, FONT),
            '<title id="%s-t">%s</title><desc id="%s-d">%s</desc>' % (fid, esc(titre), fid, esc(desc)),
            '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, h),
            '<text x="0" y="18" font-size="14" font-weight="600" fill="%s">%s</text>' % (INK, esc(titre))]


def encre(col):
    """Couleur d'un TEXTE écrit dans la couleur de sa série : le gris de série (3,58:1 sur blanc, 3,26:1 sur une ligne
    teintée) ne se lit pas en texte, il prend l'encre atténuée ; l'orange (3,20:1 sur blanc, 2,92:1 sur une ligne
    teintée) prend l'orange foncé (11/11/2026). La marque (barre, point) garde GRIS ou ORANGE. Table des encres :
    organe commun, pied_figure.encre_texte (GRIS y rend l'encre atténuée, soit MUTED, comme avant ; BLEU inchangé)."""
    return pied_figure.encre_texte(col)


def pied(e, y0, source, note, licence=None):
    return pied_figure.pied(e, y0, W, [(source, INK2, "pied-source"), (note, INK2, "pied-note"),
                                       (licence or LICENCE, MUTED, "pied-licence")], GRID)


FIG = {
    "baisse": dict(
        titre="PISA, 2015-2025 : la France parmi les {n_ocde} pays de l'OCDE",
        source="OCDE, PISA 2025, volume I, tableaux I.B1.2a.36 à 38 (variation du score moyen entre 2015 et 2025)",
        note="Chaque point est un pays membre de l'OCDE ; la flèche signale un pays hors de l'échelle, en hausse. Bande bleue : la moitié centrale des pays (du premier au troisième quartile). Rangs sur estimations ponctuelles ; différences entre pays non testées.",
        montre="En lecture et en sciences, la baisse française est dans la moitié centrale des pays de l'OCDE, la lecture pratiquement à sa frontière ; en mathématiques, elle compte, sur les estimations ponctuelles, parmi le quart des plus fortes."),
    "composition": dict(
        titre="PISA 2015-2025 : trois mesures de la baisse, selon la composition retenue",
        source="OCDE, bases PISA 2015 et 2025 (données individuelles) ; calcul de l'auteur (valeurs plausibles, poids répliqués)",
        note="Baisse du score moyen, en points. Une baisse observée et deux standardisations descriptives, trois questions : aucune n'est « la vraie baisse », aucune ne mesure l'effet du redoublement.",
        montre="Trois mesures de la même baisse : observée ; plus forte à la répartition entre classes de 2015, où plus d'élèves de 15 ans étaient encore au collège (ce qui accroît la baisse calculée) et moins en seconde professionnelle ou en CAP (ce qui la réduit) ; non réduite à la composition de 2015 pour la classe, le sexe et la famille. Ces calculs décrivent, ils n'attribuent pas de cause."),
    "thermometres": dict(
        # espaces insécables dans « test de seconde » : la coupure du titre téléphone ne sépare pas le nom de l'épreuve
        titre="PISA, PIRLS, TIMSS et test de seconde : la variation de chacun en France",
        source="IEA (TIMSS 2023, rapport international) ; DEPP (PIRLS 2021, NI 23-21 ; test de positionnement de seconde, NI 26-22) ; OCDE (PISA 2025)",
        sous_titre="Chaque ligne dans sa propre échelle : lire le sens et la significativité de chaque variation, pas comparer les points de score.",
        # gabarit : valeurs posées par note_thermometres() depuis l'extrait (aucune saisie)
        note="Sciences absentes : ni PISA ({p_sci}) ni TIMSS ({t_sci}) n'y varient significativement. PIRLS : {pirls_v} selon la DEPP, sur les scores non arrondis ({pirls_a} et {pirls_b} une fois arrondis). Test de seconde : rentrées {s0} et {s1}, alignées sur PISA 2022 et 2025{s_suite}. Point plein : test de significativité publié ; point creux : aucun. Couleur : orange, baisse ; bleu, hausse ; gris, variation non significative.",
        montre="Sur les périodes comparées, différentes, PISA à 15 ans baisse significativement en lecture et en mathématiques ; PIRLS en CM1 et TIMSS en CM1 et en quatrième ne mettent pas en évidence de baisse significative ; le score du test d'entrée en seconde, sans test publié, baisse en français et monte en mathématiques de 2021 à 2024. Ces écarts de significativité ne prouvent pas que les tendances diffèrent."),
    "sommet": dict(
        titre="Les élèves en difficulté et les meilleurs élèves, 2015 et 2025",
        source="OCDE, PISA 2025, volume I, tableaux I.B1.2a.34 et 35 ; moyenne de l'OCDE sur 35 pays comparables",
        note="En % des élèves de 15 ans. En difficulté : sous le niveau 2. Meilleurs élèves : niveaux 5 et 6.",
        montre="La part des élèves en difficulté augmente en France à peu près comme dans l'OCDE ; la part des meilleurs élèves y baisse bien davantage, surtout en lecture."),
    "seconde": dict(
        titre="Test de seconde et PISA, cohortes largement correspondantes : écart 2021-2022 / 2024-2025",
        source="DEPP, Note d'Information 26-40, figure 11 web (tests de positionnement de seconde 2021 et 2024 ; PISA 2022 et 2025)",
        note="En centièmes d'écart-type (d de Cohen), calculé par la DEPP. Cohortes largement correspondantes, pas les mêmes élèves. Seconde : deux voies, sans test publié.",
        montre="En français, le test de seconde et PISA baissent tous les deux ; en mathématiques, le score du test de seconde monte quand PISA baisse. Les deux épreuves ne mesurent pas exactement les mêmes compétences, ni les mêmes élèves."),
}


def note_thermometres(c):
    """Note de la figure des quatre évaluations, valeurs tirées de l'extrait et de TRANSCRITES. Les affirmations sur les
    sciences sont gardées ailleurs (gardes « TIMSS … sciences : aucune variation significative » et « sciences :
    l'évolution n'est pas significative depuis 2022 »)."""
    ae, P = c["ae"], c["P"]
    per_t = sorted({"%s-%s" % (sorted(ae["timss"][k])[-2], max(ae["timss"][k])) for k in ("TIMSS CM1 sciences", "TIMSS 4e sciences")})
    if len(per_t) != 1 or P["sciences"]["dif"]["2022"]["sig"]:
        fail("note de la figure des quatre évaluations : périodes TIMSS sciences %s, ou PISA sciences significatif" % per_t)
    dv = c["tr"]["pirls_dif_16_21"]
    suite = sorted(a for a in c["dn"]["seconde_gt mathematiques"] if a > 2024)
    return FIG["thermometres"]["note"].format(
        p_sci="2022-2025", t_sci=per_t[0],   # même période que les lignes PISA de la figure
        pirls_v=("+" if dv > 0 else "") + nb(dv, 0), pirls_a=nb(c["ae"]["pirls"]["2016"]["score"], 0),
        pirls_b=nb(c["ae"]["pirls"]["2021"]["score"], 0), s0="2021", s1="2024",
        s_suite=" (pas les dernières publiées)" if suite else "")


def fig_thermometres(c, A):
    t = FIG["thermometres"]
    ae, P, sec = c["ae"], c["P"], c["sec"]
    lignes = []
    for lib, pop, k in (("PIRLS, compréhension de l'écrit", "CM1", None), ("TIMSS, mathématiques", "CM1", "TIMSS CM1 maths"),
                        ("TIMSS, mathématiques", "quatrième", "TIMSS 4e maths")):
        if k is None:
            a0, a1 = "2016", "2021"
            d = c["tr"]["pirls_dif_16_21"]   # variation publiée par la DEPP (scores non arrondis), voir TRANSCRITES
            sig = c["tr"]["pirls_sig_16_21"] or ae["pirls"][a0]["sup_2021"]
            st = ("hausse significative" if d > 0 else "baisse significative") if sig else "non significative"
        else:
            s_ = ae["timss"][k]
            a0, a1 = sorted(s_)[-2], "2023"
            d = c["tr"]["timss_dif_19_23"][k]   # variation publiée par l'IEA, voir TRANSCRITES
            st = "baisse significative" if s_[a0]["sym"] == "p" else ("hausse significative" if s_[a0]["sym"] == "q" else "non significative")
        lignes.append((lib, pop, "%s-%s" % (a0, a1), d, st))
    lignes.append(("Test de positionnement, mathématiques", "entrée en seconde GT", "2021-2024",
                   sec["GT maths"]["2024"] - sec["GT maths"]["2021"], "hausse observée, sans test"))
    lignes.append(("Test de positionnement, français", "entrée en seconde GT", "2021-2024",
                   sec["GT francais"]["2024"] - sec["GT francais"]["2021"], "baisse observée, sans test"))
    for d_, lib in (("mathematiques", "PISA, culture mathématique"), ("lecture", "PISA, compréhension de l'écrit")):
        x = P[d_]["dif"]["2022"]
        lignes.append((lib, "15 ans", "2022-2025", x["v"], "baisse significative" if x["sig"] and x["v"] < 0 else "non significative"))
    desc = "Tableau, variation comparée de chaque évaluation en France, dans sa propre échelle (la dernière période publiée ; pour le test de seconde, les rentrées alignées sur PISA) : " + " ; ".join(
        "%s (%s, %s) %s%s %s, %s" % (l, p, per, "+" if v > 0 else "", nb(v, 0), "point" if abs(v) < 2 else "points", st)
        for l, p, per, v, st in lignes) + "."
    dy = 16   # sous-titre (mise en garde : une échelle par ligne), entre le titre et l'en-tête du tableau
    h = 60 + dy + 34 * len(lignes) + 10
    e = tete("niv-t", t["titre"], desc, h + 52)
    e.append('<text x="0" y="36" font-size="11" fill="%s">%s</text>' % (MUTED, esc(t["sous_titre"])))
    cols = (0, 240, 395, 480, 545)
    for x, lib in zip(cols, ("Évaluation", "Élèves", "Période", "Variation", "Statut")):
        x = x + 6 if x == cols[0] else x   # en-tête aligné sur les libellés de sa colonne
        e.append('<text x="%d" y="%d" font-size="11" fill="%s" font-weight="600">%s</text>' % (x, 48 + dy, MUTED, esc(lib)))
    for i, (lib, pop, per, v, st) in enumerate(lignes):
        y = 60 + dy + 34 * i
        if i % 2 == 0:
            e.append('<rect x="0" y="%d" width="%d" height="34" fill="#f6f4f1"/>' % (y, W))
        col = ORANGE if st.startswith("baisse") else (BLEU if st.startswith("hausse") else GRIS)
        creux = "sans test" in st
        # contour de la marque orange en orange foncé : l'orange seul fait 2,92:1 sur la bande teintée (seuil 3:1)
        bord = encre(col) if col == ORANGE else col
        e.append('<text x="%d" y="%d" font-size="11.5" fill="%s">%s</text>' % (cols[0] + 6, y + 21, INK, esc(lib)))
        e.append('<text x="%d" y="%d" font-size="11" fill="%s">%s</text>' % (cols[1], y + 21, INK2, esc(pop)))
        e.append('<text x="%d" y="%d" font-size="11" fill="%s">%s</text>' % (cols[2], y + 21, INK2, per))
        e.append('<text x="%d" y="%d" font-size="11.5" fill="%s" font-weight="600">%s%s</text>' % (cols[3], y + 21, encre(col), "+" if v > 0 else "", nb(v, 0)))
        e.append('<rect x="%d" y="%d" width="10" height="10" rx="5" fill="%s" stroke="%s" stroke-width="1.6"/>'
                 % (cols[4], y + 12, "#ffffff" if creux else col, bord))
        e.append('<text x="%d" y="%d" font-size="11" fill="%s">%s</text>' % (cols[4] + 16, y + 21, INK, esc(st)))
    return pied(e, h + 2, t["source"], note_thermometres(c))


def baisses_composition(c):
    """Trois mesures de la baisse 2015-2025 par domaine : observée, à la répartition entre classes de 2015 (protocole 5),
    à la composition conjointe de 2015 -- classe, sexe, diplôme des parents, origine (protocole 6)."""
    N, J = c["p5"]["N18"], c["p6"]["N22"]["central"]
    out = []
    for d, lib in (("mathematiques", "Mathématiques"), ("lecture", "Compréhension de l'écrit"), ("sciences", "Culture scientifique")):
        m15 = N[d]["m15"]
        out.append((lib, m15 - N[d]["m25"], m15 - N[d]["rec"], m15 - J[d]["rec"]))
    return out


SERIES_COMPO = (("Baisse observée", GRIS), ("À la répartition entre classes de 2015", ORANGE),
                ("À la composition de 2015 (classe, sexe, famille)", GRIS_CLAIR))


def desc_composition(B):
    return "Baisse du score moyen PISA de 2015 à 2025 : observée, à la répartition entre classes de 2015, puis à la composition de 2015 pour la classe, le sexe et la famille : " + " ; ".join(
        "%s %s, %s, %s points" % (lib.lower(), nb(a, 0), nb(b, 0), nb(cj, 0)) for lib, a, b, cj in B) + "."


def fig_composition(c, A):
    t = FIG["composition"]
    B = baisses_composition(c)
    h = 300
    e = tete("niv-c", t["titre"], desc_composition(B), h + 52)
    X0, X1, vmax = 200, 680, 60
    sx = lambda v: X0 + (X1 - X0) * v / vmax
    for k, (lib, col) in enumerate(SERIES_COMPO):
        x = (0, 120, 360)[k]
        e.append('<rect x="%d" y="32" width="10" height="10" fill="%s"/>' % (x, col))
        e.append('<text x="%d" y="41" font-size="11" fill="%s">%s</text>' % (x + 14, INK2, esc(lib)))
    y_bas = 58 + 3 * 72
    for gv in range(0, vmax + 1, 10):
        e.append('<line x1="%.1f" y1="54" x2="%.1f" y2="%d" stroke="%s" stroke-width="0.6"/>' % (sx(gv), sx(gv), y_bas, GRID))
        e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="middle">%d</text>' % (sx(gv), y_bas + 14, MUTED, gv))
    for i, (lib, a, b, cj) in enumerate(B):
        y = 62 + 72 * i
        e.append('<text x="0" y="%d" font-size="11.5" fill="%s">%s</text>' % (y + 26, INK, esc(lib)))
        for k, (v, (_, col)) in enumerate(zip((a, b, cj), SERIES_COMPO)):
            yy = y + 20 * k
            e.append('<rect x="%d" y="%d" width="%.1f" height="16" fill="%s"/>' % (X0, yy, sx(v) - X0, col))
            e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" font-weight="600">%s</text>' % (sx(v) + 5, yy + 12, INK2 if col == GRIS_CLAIR else encre(col), nb(v, 0)))
    return pied(e, h + 2, t["source"], t["note"])


# Pays hors de l'échelle de la figure « baisse » (−70 à +20 points). Jusqu'au 11/11/2026 leur point était tracé au-delà
# du cadre : la figure annonçait 38 pays et en montrait 37 (contrôle indépendant de la géométrie). Ils sont signalés par
# une flèche au bord de l'échelle, avec leur nom et leur valeur. Le nom français se déclare ici : un pays nouveau hors
# de l'échelle arrête le générateur tant qu'il n'y est pas.
NOMS_HORS_ECHELLE = {"Turkiye": "Turquie"}


def hors_echelle(pays: dict, vmin: float, vmax: float) -> list:
    """[(nom français, valeur)] des pays, hors France, dont la variation sort de l'échelle par la droite."""
    out = []
    for p_, v in sorted(pays.items(), key=lambda kv: kv[1]):
        if p_ == "France" or vmin <= v <= vmax:
            continue
        if v < vmin:
            raise SystemExit("ECHEC : %s (%s) sort de l'echelle par la gauche : etendre l'axe de la figure « baisse »" % (p_, v))
        if p_ not in NOMS_HORS_ECHELLE:
            raise SystemExit("ECHEC : %s (%s) est hors de l'echelle : declarer son nom francais dans NOMS_HORS_ECHELLE" % (p_, v))
        out.append((NOMS_HORS_ECHELLE[p_], v))
    return out


def fig_baisse(c, A):
    t = {k: v.format(**A) for k, v in FIG["baisse"].items()}
    P = c["P"]
    desc = ("Pour chaque domaine, variation du score moyen PISA de 2015 à 2025 des %s pays de l'OCDE, France en orange. "
            "Lecture : France −%s points, médiane −%s, %se plus forte baisse. Mathématiques : France −%s, médiane −%s, %se plus forte baisse. "
            "Sciences : France −%s, médiane −%s, %se plus forte baisse." % (A["n_ocde"], A["lect_v15"], A["lect_med"], A["lect_rang"],
                                                    A["math_v15"], A["math_med"], A["math_rang"], A["sci_v15"], A["sci_med"], A["sci_rang"]))
    h = 292
    e = tete("niv-b", t["titre"], desc, h + 52)
    X0, X1 = 190, 700     # 170 avant le 11/11/2026 : à 11 px, la ligne de rang (183 de large) traversait la graduation −70
    vmin, vmax = -70, 20
    sx = lambda v: X0 + (X1 - X0) * (v - vmin) / (vmax - vmin)
    TOP = 50
    for gv in range(vmin, vmax + 1, 10):
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%s"/>'
                 % (sx(gv), TOP, sx(gv), TOP + 210, INK2 if gv == 0 else GRID, 1 if gv == 0 else 0.6))
        e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="middle">%s</text>'
                 % (sx(gv), TOP + 224, MUTED, ("+" if gv > 0 else "") + nb(gv, 0)))
    e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="middle">points de score, 2025 moins 2015</text>'
             % ((X0 + X1) / 2, TOP + 238, MUTED))
    for i, d in enumerate(DOM):
        y = TOP + 34 + i * 70
        n2 = P[d]["n2"]
        e.append('<text x="0" y="%d" font-size="11.5" fill="%s" font-weight="600">%s</text>' % (y + 4, INK, esc(LIB[d])))
        e.append('<rect x="%.1f" y="%d" width="%.1f" height="22" fill="%s" opacity="0.14"/>'
                 % (sx(n2["q1"]), y - 11, sx(n2["q3"]) - sx(n2["q1"]), BLEU))
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.6"/>'
                 % (sx(n2["mediane"]), y - 11, sx(n2["mediane"]), y + 11, BLEU))
        vus = {}
        for p_, v in sorted(n2["pays"].items(), key=lambda kv: kv[1]):
            if p_ == "France" or not vmin <= v <= vmax:
                continue
            b = round(v / 1.6)
            k = vus.get(b, 0)
            vus[b] = k + 1
            dy = (k % 3 - 1) * 5
            e.append('<circle cx="%.1f" cy="%.1f" r="3" fill="%s" opacity="0.75"/>' % (sx(v), y + dy, GRIS))
        hors = hors_echelle(n2["pays"], vmin, vmax)
        if hors:        # flèche au bord droit de l'échelle, nom et valeur au-dessus, alignés sur le bord du cadre
            e.append('<path d="M%.1f,%d L%.1f,%d L%.1f,%d Z" fill="%s" opacity="0.75"/>' % (X1 + 6, y - 4, X1 + 13, y, X1 + 6, y + 4, GRIS))
            e.append('<text x="720" y="%d" font-size="11" fill="%s" text-anchor="end">%s</text>'
                     % (y - 14, encre(GRIS), esc(", ".join("%s +%s" % (n_, nb(v, 0)) for n_, v in hors))))
        fr = n2["france"]
        e.append('<circle cx="%.1f" cy="%d" r="6" fill="%s" stroke="#ffffff" stroke-width="1.5"/>' % (sx(fr), y, ORANGE))
        e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="middle" font-weight="600">France %s</text>'
                 % (sx(fr), y - 16, encre(ORANGE), nb(fr, 0)))
        e.append('<text x="0" y="%d" font-size="11" fill="%s">%sᵉ plus forte baisse estimée sur %s</text>' % (y + 20, INK2, n2["rang"], n2["n"]))
    return pied(e, h + 2, t["source"], t["note"])


def fig_sommet(c, A):
    t = FIG["sommet"]
    P = c["P"]
    desc = ("Barres, en %% des élèves, 2015 puis 2025. Lecture, sous le niveau 2 : France %s puis %s, OCDE %s puis %s ; "
            "niveaux 5-6 : France %s puis %s, OCDE %s puis %s. Mathématiques, sous le niveau 2 : France %s puis %s, OCDE %s puis %s ; "
            "niveaux 5-6 : France %s puis %s, OCDE %s puis %s."
            % (A["lect_bas15"], A["lect_bas25"], A["lect_obas15"], A["lect_obas25"], A["lect_haut15"], A["lect_haut25"],
               A["lect_ohaut15"], A["lect_ohaut25"], A["math_bas15"], A["math_bas25"],
               nb(P["mathematiques"]["niveaux"][OC]["bas15"]), nb(P["mathematiques"]["niveaux"][OC]["bas25"]),
               A["math_haut15"], A["math_haut25"], A["math_ohaut15"], A["math_ohaut25"]))
    h = 300
    e = tete("niv-s", t["titre"], desc, h + 52)
    # légende
    for k, (lib, col, op) in enumerate((("France 2015", BLEU, 0.4), ("France 2025", BLEU, 1.0), ("OCDE 2015", GRIS, 0.4), ("OCDE 2025", GRIS, 1.0))):
        e.append('<rect x="%d" y="32" width="11" height="11" fill="%s" opacity="%s"/>' % (k * 120, col, op))
        e.append('<text x="%d" y="42" font-size="11" fill="%s">%s</text>' % (k * 120 + 15, INK2, lib))
    panneaux = [("lecture", "bas", ("Lecture", "en difficulté")), ("lecture", "haut", ("Lecture", "meilleurs élèves")),
                ("mathematiques", "bas", ("Mathématiques", "en difficulté")), ("mathematiques", "haut", ("Mathématiques", "meilleurs élèves"))]
    BAS, HMAX, vmax = 268, 170, 40.0
    for i, (d, cote, lib) in enumerate(panneaux):
        x0 = 8 + i * 178
        e.append('<text x="%d" y="70" font-size="11" fill="%s" font-weight="600">%s</text>' % (x0, INK, esc(lib[0])))
        e.append('<text x="%d" y="84" font-size="11" fill="%s">%s</text>' % (x0, INK2, esc(lib[1])))
        f, o = P[d]["niveaux"]["France"], P[d]["niveaux"][OC]
        barres = [(f[cote + "15"], BLEU, 0.4), (f[cote + "25"], BLEU, 1.0), (o[cote + "15"], GRIS, 0.4), (o[cote + "25"], GRIS, 1.0)]
        for j, (v, col, op) in enumerate(barres):
            x = x0 + j * 36 + (8 if j >= 2 else 0)
            hh = HMAX * v / vmax
            e.append('<rect x="%d" y="%.1f" width="30" height="%.1f" fill="%s" opacity="%s"/>' % (x, BAS - hh, hh, col, op))
            e.append('<text x="%d" y="%.1f" font-size="11" fill="%s" text-anchor="middle">%s</text>' % (x + 15, BAS - hh - 4, INK, nb(v)))
        e.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s"/>' % (x0, BAS, x0 + 160, BAS, GRID))
    return pied(e, h + 2, t["source"], t["note"])


def fig_seconde(c, A):
    t = FIG["seconde"]
    desc = ("Barres horizontales, écart standardisé entre les cohortes de 2021-2022 et celles de 2024-2025. Français : test de seconde −%s, "
            "PISA lecture −%s. Mathématiques : test de seconde +%s, PISA −%s." % (A["g_tf"], A["g_pf"], A["g_tm"], A["g_pm"]))
    h = 250
    e = tete("niv-g", t["titre"], desc, h + 52)
    X0, X1 = 330, 690
    vmin, vmax = -25, 15
    sx = lambda v: X0 + (X1 - X0) * (v - vmin) / (vmax - vmin)
    TOP = 52
    for gv in range(vmin, vmax + 1, 5):
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%s"/>'
                 % (sx(gv), TOP, sx(gv), TOP + 160, INK2 if gv == 0 else GRID, 1 if gv == 0 else 0.6))
        e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="middle">%s</text>'
                 % (sx(gv), TOP + 174, MUTED, ("+" if gv > 0 else "") + nb(gv, 0)))
    gen = c["gen"]
    lignes = []
    for ev, dom, lib in (("Tests de positionnement de seconde", "Français", "Test de seconde, français"),
                         ("PISA", "Compréhension de l'écrit", "PISA, compréhension de l'écrit"),
                         ("Tests de positionnement de seconde", "Mathématiques", "Test de seconde, mathématiques"),
                         ("PISA", "Culture mathématique", "PISA, culture mathématique")):
        v = next(x for k, x in gen.items() if k[0] == ev and k[1] == dom)
        lignes.append((lib, v["d100"], ev == "PISA"))
    for i, (lib, v, pisa) in enumerate(lignes):
        y = TOP + 8 + i * 38 + (12 if i >= 2 else 0)
        e.append('<text x="0" y="%d" font-size="11.5" fill="%s">%s</text>' % (y + 15, INK, esc(lib)))
        x = min(sx(0), sx(v))
        e.append('<rect x="%.1f" y="%d" width="%.1f" height="22" fill="%s"/>' % (x, y, abs(sx(v) - sx(0)), ORANGE if pisa else BLEU))
        e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="%s">%s%s</text>'
                 % (sx(v) + (6 if v > 0 else -6), y + 15, INK, "start" if v > 0 else "end", "+" if v > 0 else "", nb(v, 0)))
    return pied(e, h + 2, t["source"], t["note"], CREDIT_SECONDE)


# ------------------------------------------------------------------ figures mobiles (refonte du 10/10/2026)
# Composées pour le téléphone, pas réduites (règle 13 du CLAUDE.md du site ; modèle : update_langue_eleves.py) : viewBox
# de WM unités, affiché vers 270 px à 390 px d'écran, aucune police sous FS_MIN (≈ 12 px affichés). Parité des valeurs
# avec la version détaillée contrôlée par parite_mobile, sur les sorties.
WM, FS_MIN = 300, 13.5
LICENCE_M = "Calcul Stéphane Lalut, CC BY 4.0 · stephane-lalut.com"
# Figure seconde : l'écart standardisé est un calcul de la DEPP, repris tel quel (contre-expertise de la page, P2 6.2)
CREDIT_SECONDE = "Graphique Stéphane Lalut d'après le calcul de la DEPP (NI 26-40, figure 11 web), CC BY 4.0"   # « fig. » coupait la ligne


# Coupure des lignes : organe commun (03/11/2026, cinq copies locales ramenées à pied_figure.coupe ; l'une
# rejetait « ; CREDOC » en début de ligne).
coupe = pied_figure.coupe


def tete_m(fid, titre, desc):
    e = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d 0" role="img" font-variant-numeric="tabular-nums" '
         'aria-labelledby="%s-t %s-d" font-family="%s">' % (WM, fid, fid, FONT),
         '<title id="%s-t">%s</title><desc id="%s-d">%s</desc>' % (fid, esc(titre), fid, esc(desc)),
         '<rect width="%d" height="0" fill="#ffffff"/>' % WM]
    lignes = coupe(titre, 30)
    for k, ligne in enumerate(lignes):
        e.append('<text x="0" y="%d" font-size="17" font-weight="600" fill="%s">%s</text>' % (20 + 22 * k, INK, esc(ligne)))
    return e, 20 + 22 * len(lignes)


def finir_m(e, y0, source, note, licence=None):
    e.append('<line x1="0" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (y0, WM, y0, GRID))
    y = y0 + 4
    for tx, col in ((source, INK2), (note, INK2), (licence or LICENCE_M, MUTED)):
        for ligne in coupe(tx, 38):
            y += 17
            e.append('<text x="0" y="%.1f" font-size="%s" fill="%s">%s</text>' % (y, FS_MIN, col, esc(ligne)))
        y += 4
    e.append("</svg>")
    h = y + 6
    s = "\n".join(e)
    return s.replace('viewBox="0 0 %d 0"' % WM, 'viewBox="0 0 %d %d"' % (WM, h), 1).replace(
        '<rect width="%d" height="0"' % WM, '<rect width="%d" height="%d"' % (WM, h), 1)


def fig_thermometres_m(c, A):
    t = FIG["thermometres"]
    svg_d = fig_thermometres(c, A)
    desc = html.unescape(re.search(r"<desc[^>]*>(.*?)</desc>", svg_d).group(1))
    lignes = [m for m in re.findall(r"([^;:]+?) \(([^,]+), (\d{4}-\d{4})\) ([+−-]?\d+) points?, ([^;.]+)", desc)]
    if len(lignes) != desc.split(") : ", 1)[1].count(" ; ") + 1:   # l'introduction de la description a son propre « ; »
        fail("figure des quatre évaluations, version téléphone : %d lignes lues dans la description" % len(lignes))
    e, y = tete_m("niv-tm", FIG["thermometres"]["titre"], desc)
    for ligne in coupe(t["sous_titre"], 38):
        y += 17
        e.append('<text x="0" y="%d" font-size="%s" fill="%s">%s</text>' % (y, FS_MIN, MUTED, esc(ligne)))
    y += 6
    for lib, pop, per, v, st in lignes:
        col = ORANGE if st.startswith("baisse") else (BLEU if st.startswith("hausse") else GRIS)
        bord = encre(col) if col == ORANGE else col
        creux = "sans test" in st
        y += 30
        e.append('<text x="0" y="%d" font-size="14.5" fill="%s">%s</text>' % (y, INK, esc(lib.strip())))
        y += 19
        e.append('<text x="0" y="%d" font-size="%s" fill="%s">%s · %s</text>' % (y, FS_MIN, INK2, esc(pop), per))
        e.append('<text x="%d" y="%d" font-size="16" font-weight="600" fill="%s" text-anchor="end">%s</text>' % (WM, y, encre(col), v))
        y += 19
        e.append('<circle cx="6" cy="%d" r="5" fill="%s" stroke="%s" stroke-width="1.6"/>' % (y - 5, "#ffffff" if creux else col, bord))
        e.append('<text x="18" y="%d" font-size="%s" fill="%s">%s</text>' % (y, FS_MIN, INK, esc(st.strip())))
    return finir_m(e, y + 16, t["source"], note_thermometres(c))


def fig_baisse_m(c, A):
    t = {k: v.format(**A) for k, v in FIG["baisse"].items()}
    P = c["P"]
    desc = html.unescape(re.search(r"<desc[^>]*>(.*?)</desc>", fig_baisse(c, A)).group(1))
    e, y = tete_m("niv-bm", t["titre"], desc)
    x0, x1, vmin, vmax = 8, WM - 8, -70, 20
    sx = lambda v: x0 + (x1 - x0) * (v - vmin) / (vmax - vmin)
    y += 8
    e.append('<rect x="0" y="%d" width="22" height="12" fill="%s" opacity="0.14"/>' % (y + 6, BLEU))
    e.append('<line x1="11" y1="%d" x2="11" y2="%d" stroke="%s" stroke-width="1.6"/>' % (y + 4, y + 20, BLEU))
    e.append('<text x="30" y="%d" font-size="%s" fill="%s">moitié centrale, trait : médiane</text>' % (y + 17, FS_MIN, INK2))
    y += 26
    e.append('<circle cx="11" cy="%d" r="6" fill="%s"/>' % (y + 6, ORANGE))
    e.append('<text x="30" y="%d" font-size="%s" fill="%s">France · gris : autres pays</text>' % (y + 11, FS_MIN, INK2))
    y += 18
    for d in DOM:
        n2 = P[d]["n2"]
        y += 34
        e.append('<text x="0" y="%d" font-size="15" font-weight="600" fill="%s">%s</text>' % (y, INK, esc(LIB[d])))
        y += 18
        e.append('<text x="0" y="%d" font-size="%s" fill="%s">France %s · %sᵉ plus forte baisse estimée</text>' % (y, FS_MIN, encre(ORANGE), nb(n2["france"], 0), n2["rang"]))
        y += 22
        e.append('<rect x="%.1f" y="%d" width="%.1f" height="24" fill="%s" opacity="0.14"/>' % (sx(n2["q1"]), y - 12, sx(n2["q3"]) - sx(n2["q1"]), BLEU))
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.6"/>' % (sx(n2["mediane"]), y - 12, sx(n2["mediane"]), y + 12, BLEU))
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (sx(0), y - 14, sx(0), y + 14, INK2))
        vus = {}
        for p_, v in sorted(n2["pays"].items(), key=lambda kv: kv[1]):
            if p_ == "France" or not vmin <= v <= vmax:
                continue
            b = round(v / 3.0)
            k = vus.get(b, 0)
            vus[b] = k + 1
            e.append('<circle cx="%.1f" cy="%.1f" r="3" fill="%s" opacity="0.75"/>' % (sx(v), y + (k % 3 - 1) * 6, GRIS))
        e.append('<circle cx="%.1f" cy="%d" r="6.5" fill="%s" stroke="#ffffff" stroke-width="1.5"/>' % (sx(n2["france"]), y, ORANGE))
        y += 14
        hors = hors_echelle(n2["pays"], vmin, vmax)
        if hors:        # flèche au bord droit, nom et valeur sur leur propre ligne, sous elle
            e.append('<path d="M%.1f,%d L%.1f,%d L%.1f,%d Z" fill="%s" opacity="0.75"/>' % (x1 + 1, y - 18, x1 + 8, y - 14, x1 + 1, y - 10, GRIS))
            y += 14
            e.append('<text x="%d" y="%d" font-size="%s" fill="%s" text-anchor="end">%s</text>'
                     % (WM, y, FS_MIN, encre(GRIS), esc(", ".join("%s +%s" % (n_, nb(v, 0)) for n_, v in hors))))
    y += 6
    for gv in range(-60, vmax + 1, 20):  # la dernière étiquette s'aligne à droite : centrée, elle sortait du cadre
        e.append('<text x="%.1f" y="%d" font-size="%s" fill="%s" text-anchor="%s">%s</text>' % (sx(gv), y + 12, FS_MIN, MUTED, "end" if gv == vmax else "middle", ("+" if gv > 0 else "") + nb(gv, 0)))
    y += 30
    e.append('<text x="0" y="%d" font-size="%s" fill="%s">points de score, 2025 moins 2015</text>' % (y, FS_MIN, MUTED))
    return finir_m(e, y + 14, t["source"], t["note"])


def fig_composition_m(c, A):
    t = FIG["composition"]
    B = baisses_composition(c)
    e, y = tete_m("niv-cm", "PISA 2015-2025 : trois mesures de la baisse", desc_composition(B))
    sx = lambda v: 220 * v / 60.0
    for lib, col in SERIES_COMPO:
        y += 22
        e.append('<rect x="0" y="%d" width="14" height="14" fill="%s"/>' % (y - 12, col))
        lignes = coupe(lib, 32)
        for k, l2 in enumerate(lignes):
            e.append('<text x="22" y="%d" font-size="%s" fill="%s">%s</text>' % (y + 18 * k, FS_MIN, INK2, esc(l2)))
        y += 18 * (len(lignes) - 1)
    y += 8
    for lib, a, b, cj in B:
        y += 34
        e.append('<text x="0" y="%d" font-size="15" font-weight="600" fill="%s">%s</text>' % (y, INK, esc(lib)))
        for v, (_, col) in zip((a, b, cj), SERIES_COMPO):
            y += 8
            e.append('<rect x="0" y="%d" width="%.1f" height="18" fill="%s"/>' % (y, sx(v), col))
            e.append('<text x="%.1f" y="%d" font-size="15" font-weight="600" fill="%s">%s</text>' % (sx(v) + 6, y + 14, INK2 if col == GRIS_CLAIR else encre(col), nb(v, 0)))
            y += 18
    return finir_m(e, y + 20, t["source"], t["note"])


def fig_sommet_m(c, A):
    t = FIG["sommet"]
    P = c["P"]
    desc = html.unescape(re.search(r"<desc[^>]*>(.*?)</desc>", fig_sommet(c, A)).group(1))
    e, y = tete_m("niv-sm", t["titre"], desc)
    sx = lambda v: 200 * v / 40.0
    for k, (lib, col, op) in enumerate((("France 2015", BLEU, 0.4), ("France 2025", BLEU, 1.0), ("OCDE 2015", GRIS, 0.4), ("OCDE 2025", GRIS, 1.0))):
        if k % 2 == 0:
            y += 22
        x = 0 if k % 2 == 0 else 150
        e.append('<rect x="%d" y="%d" width="14" height="14" fill="%s" opacity="%s"/>' % (x, y - 12, col, op))
        e.append('<text x="%d" y="%d" font-size="%s" fill="%s">%s</text>' % (x + 20, y, FS_MIN, INK2, lib))
    panneaux = [("lecture", "bas", "Lecture : élèves en difficulté"), ("lecture", "haut", "Lecture : meilleurs élèves"),
                ("mathematiques", "bas", "Mathématiques : en difficulté"), ("mathematiques", "haut", "Mathématiques : meilleurs élèves")]
    for d, cote, lib in panneaux:
        f, o = P[d]["niveaux"]["France"], P[d]["niveaux"][OC]
        y += 34
        e.append('<text x="0" y="%d" font-size="15" font-weight="600" fill="%s">%s</text>' % (y, INK, esc(lib)))
        for v, col, op in ((f[cote + "15"], BLEU, 0.4), (f[cote + "25"], BLEU, 1.0), (o[cote + "15"], GRIS, 0.4), (o[cote + "25"], GRIS, 1.0)):
            y += 6
            e.append('<rect x="0" y="%d" width="%.1f" height="16" fill="%s" opacity="%s"/>' % (y, sx(v), col, op))
            e.append('<text x="%.1f" y="%d" font-size="%s" fill="%s">%s</text>' % (sx(v) + 6, y + 13, FS_MIN, INK, nb(v)))
            y += 16
    return finir_m(e, y + 20, t["source"], t["note"])


def fig_seconde_m(c, A):
    t = FIG["seconde"]
    desc = html.unescape(re.search(r"<desc[^>]*>(.*?)</desc>", fig_seconde(c, A)).group(1))
    e, y = tete_m("niv-gm", "Test de seconde et PISA, cohortes largement correspondantes", desc)
    x0, x1, vmin, vmax = 8, WM - 30, -25, 15
    sx = lambda v: x0 + (x1 - x0) * (v - vmin) / (vmax - vmin)
    gen = c["gen"]
    y += 8
    e.append('<text x="0" y="%d" font-size="%s" fill="%s">écart 2021-2022 / 2024-2025, en</text>' % (y + 12, FS_MIN, INK2))
    e.append('<text x="0" y="%d" font-size="%s" fill="%s">centièmes d\'écart-type</text>' % (y + 29, FS_MIN, INK2))
    y += 34
    top = y
    for i, (ev, dom, lib) in enumerate((("Tests de positionnement de seconde", "Français", "Test de seconde, français"),
                                        ("PISA", "Compréhension de l'écrit", "PISA, compréhension de l'écrit"),
                                        ("Tests de positionnement de seconde", "Mathématiques", "Test de seconde, mathématiques"),
                                        ("PISA", "Culture mathématique", "PISA, culture mathématique"))):
        v = next(x for k, x in gen.items() if k[0] == ev and k[1] == dom)["d100"]
        y += 30 + (10 if i == 2 else 0)
        e.append('<text x="0" y="%d" font-size="14.5" fill="%s">%s</text>' % (y, INK, esc(lib)))
        y += 8
        xa = min(sx(0), sx(v))
        e.append('<rect x="%.1f" y="%d" width="%.1f" height="20" fill="%s"/>' % (xa, y, abs(sx(v) - sx(0)), ORANGE if ev == "PISA" else BLEU))
        e.append('<text x="%.1f" y="%d" font-size="15" font-weight="600" fill="%s" text-anchor="%s">%s%s</text>'
                 % (sx(v) + (6 if v > 0 else -6), y + 15, INK, "start" if v > 0 else "end", "+" if v > 0 else "", nb(v, 0)))
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (sx(0), y - 3, sx(0), y + 23, INK2))  # zéro : dans la bande de la barre seulement, il ne barre aucun libellé
        y += 20
    return finir_m(e, y + 22, t["source"], t["note"], CREDIT_SECONDE)


def parite_mobile(figs):
    for fid in ("thermometres", "baisse", "composition", "sommet", "seconde"):
        d, m = figs["niveau-%s.svg" % fid], figs["niveau-%s-m.svg" % fid]
        # valeurs dessinées (textes) de la version mobile : chacune doit figurer dans la description de la détaillée
        desc_d = html.unescape(re.search(r"<desc[^>]*>(.*?)</desc>", d).group(1))
        nombres_d = set(re.findall(r"\d+(?:,\d+)?", desc_d))
        # Texte de la série orange : écrit dans son encre (encre(ORANGE)) ; les deux couleurs sont lues, sinon la ligne
        # « France −43 · 11ᵉ… » de la figure baisse sortirait du contrôle sans rien signaler (11/11/2026).
        textes_m = re.findall(r'<text [^>]*font-weight="600"[^>]*>([^<]*)</text>', m) + re.findall(
            r'<text [^>]*fill="(?:%s|%s)"[^>]*>([^<]*)</text>' % (re.escape(ORANGE), re.escape(encre(ORANGE))), m)
        dessines = set(n for tx in textes_m for n in re.findall(r"\d+(?:,\d+)?", html.unescape(tx)) if not re.fullmatch(r"(19|20)\d\d", n))
        manquants = dessines - nombres_d
        if manquants:
            fail("parite mobile : %s -- valeurs dessinees absentes de la version detaillee : %s" % (fid, sorted(manquants)))
        tailles = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', m)]
        if min(tailles) < FS_MIN:
            fail("parite mobile : %s -- police %.1f sous le minimum %.1f" % (fid, min(tailles), FS_MIN))


def fiches(figs):
    out = []
    for fid in ("thermometres", "baisse", "composition", "seconde", "sommet"):
        svg = figs["niveau-%s.svg" % fid]
        titre = html.unescape(re.search(r"<title[^>]*>(.*?)</title>", svg).group(1))
        cart = [pied_figure.lire(svg, "pied-source"), pied_figure.lire(svg, "pied-note")]
        # la précaution de la fiche « Réutiliser » reprend le sous-titre quand la figure en a un (mise en garde sur les
        # échelles, sortie de la note le 27/11/2026), puis la note
        prec = " ".join(x for x in (FIG[fid].get("sous_titre"), cart[1]) if x)
        out.append(dict(id=fid, fichier="niveau-" + fid, titre=titre, montre=FIG[fid]["montre"], source=cart[0], precaution=prec))
    return {"fr": out}


def csv_texte(c):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["tableau", "variable", "cle", "valeur", "unite"])
    P = c["P"]
    for d in DOM:
        for a, v in sorted(P[d]["france"].items()):
            w.writerow(["pisa_score_moyen_france", d, a, round(v, 2), "points PISA"])
        for a, v in sorted(P[d]["ocde35"].items()):
            w.writerow(["pisa_score_moyen_ocde35", d, a, round(v, 2), "points PISA"])
        for p_, v in sorted(P[d]["n2"]["pays"].items()):
            w.writerow(["pisa_variation_2015_2025_pays_ocde", d, p_, round(v, 2), "points PISA"])
        for zone in ("France", OC):
            for k in ("bas15", "bas25", "haut15", "haut25"):
                w.writerow(["pisa_niveaux_" + ("france" if zone == "France" else "ocde35"), d, k, round(P[d]["niveaux"][zone][k], 2),
                            "% des eleves (bas : sous le niveau 2 ; haut : niveaux 5-6)"])
            so = P[d]["social"][zone]
            for a in sorted(so["ecart"]):
                w.writerow(["pisa_ecart_social_" + ("france" if zone == "France" else "ocde35"), d, a, round(so["ecart"][a], 2),
                            "points (quart haut moins quart bas du statut economique, social et culturel)"])
    for e_ in c["X"]["echantillon_classes"]:
        w.writerow(["pisa_2025_echantillon_france_classe", e_["classe"], "effectif", e_["effectif"], "eleves"])
    for cle, s in c["sec"].items():
        for a, v in sorted(s.items()):
            w.writerow(["test_positionnement_seconde_score_moyen", cle, a, v, "points (echelle 250/50 en 2019)"])
    # protocole 9 : 2026 (DT 2026-E27, hors academie de Toulouse) et les deux voies reunies (valeurs ecrites par la DEPP)
    t26 = "points (echelle 250/50 en 2019 ; 2026 : DT 2026-E27, hors academie de Toulouse ; sans test publie)"
    for cle9, cle in (("seconde_gt francais", "GT francais"), ("seconde_gt mathematiques", "GT maths"),
                      ("seconde_pro francais", "Pro francais")):
        w.writerow(["test_positionnement_seconde_score_moyen", cle, "2026", c["dn"][cle9][2026], t26])
    for cle9, cle in (("seconde_2v francais", "Deux voies francais"), ("seconde_2v mathematiques", "Deux voies maths")):
        for a, v in sorted(c["dn"][cle9].items()):
            w.writerow(["test_positionnement_seconde_score_moyen", cle, str(a), v, t26 + " ; valeurs ecrites dans le texte de la DEPP"])
    for cle, s in c["ce"].items():   # protocole 10 : CEDRE
        disc, niv = cle.split()
        for a, v in sorted(s.items()):
            w.writerow(["cedre_score_moyen", "%s / %s" % (disc, "fin d'ecole (CM2)" if niv == "ecole" else "fin de college (troisieme)"),
                        str(a), v["score"], "points (echelle 250/50 la premiere annee de la serie) ; evolution depuis l'evaluation precedente "
                        + ("significative" if v["sig"] else "non significative ou premiere annee") + " (DEPP)"])
    for cle9, tab, ref in (("sixieme francais", "depp_debut_sixieme_score_moyen", "2017"), ("sixieme mathematiques", "depp_debut_sixieme_score_moyen", "2017"),
                           ("quatrieme francais", "depp_debut_quatrieme_score_moyen", "2023"), ("quatrieme mathematiques", "depp_debut_quatrieme_score_moyen", "2023")):
        for a, v in sorted(c["dn"][cle9].items()):
            w.writerow([tab, cle9.split()[1], str(a), v, "points (echelle 250/50 en %s ; evaluation exhaustive, sans test publie ; NI 26-21, DT 2026-E24 et E26 ; 2026 hors academie de Toulouse)" % ref])
    for (ev, dom), v in c["gen"].items():
        w.writerow(["depp_ecart_generations_2021_2024", ev + " / " + dom, "100 x d de Cohen", v["d100"], "centiemes d'ecart-type"])
    for d, t in c["timss"].items():
        for a in ("1995", "2015"):
            w.writerow(["timss_advanced_terminale_s_france", d, a, t[a], "points TIMSS"])
    for d, v in c["X"]["p1"].items():
        for s, (po, pr, ad) in sorted(v["brut"].items()):
            w.writerow(["capes_externe_postes_presents_admis", d, s, "%d/%d/%d" % (po, pr, ad), "postes/presents/admis"])
    for a, v in sorted(c["p2"].items()):
        w.writerow(["contractuels_second_degre_public", "part", a, v, "% des personnels a mission d'enseignement"])
    for z, v in c["p3"].items():
        for k, x in v.items():
            w.writerow(["ocde_non_pleinement_qualifies", z, k, round(x, 2), "% des enseignants (ETP, public)"])
    for z in ("france", "ocde"):
        for a, v in sorted(c["p4"][z].items()):
            w.writerow(["pisa_manque_enseignants_declare", z, a, round(v, 2), "% des eleves (chef d'etablissement : enseignement entrave)"])
    for k, v in sorted(c["t3"]["pays"].items()):
        w.writerow(["timss4e_2019_2023_pisa_2022_2025_maths", k, "dT", round(v["dT"], 2), "points TIMSS"])
        w.writerow(["timss4e_2019_2023_pisa_2022_2025_maths", k, "dP", round(v["dP"], 2), "points PISA"])
        w.writerow(["timss4e_2019_2023_pisa_2022_2025_maths", k, "G", round(v["G"], 4), "ecart standardise (z(dP) - z(dT))"])
    cp = c["comp"]
    for an in ("2015", "2025"):
        for k, v in cp["parts_" + an].items():
            w.writerow(["pisa_sciences_composition_par_classe", k, an, round(v, 2), "% de l'echantillon"])
            w.writerow(["pisa_sciences_score_par_classe", k, an, round(cp["scores_" + an][k], 2), "points PISA"])
    w.writerow(["pisa_sciences_composition_par_classe", "score_2025_aux_parts_2015", "2025", round(cp["recompose_2025"], 2), "points PISA (calcul)"])
    for d, x in c["p5"]["N18"].items():
        w.writerow(["pisa_donnees_individuelles_score_moyen", d, "2015", round(x["m15"], 2), "points PISA (calcul)"])
        w.writerow(["pisa_donnees_individuelles_score_moyen", d, "2025", round(x["m25"], 2), "points PISA (calcul)"])
        w.writerow(["pisa_donnees_individuelles_score_moyen", d, "2025_aux_parts_2015", round(x["rec"], 2), "points PISA (calcul)"])
        for k, (a, b) in x["classes"].items():
            w.writerow(["pisa_donnees_individuelles_score_par_classe", d + " " + k, "2015", round(a, 2), "points PISA (calcul)"])
            w.writerow(["pisa_donnees_individuelles_score_par_classe", d + " " + k, "2025", round(b, 2), "points PISA (calcul)"])
    for d, x in c["p6"]["N22"]["central"].items():
        w.writerow(["pisa_donnees_individuelles_score_moyen", d, "2025_composition_2015_classe_sexe_diplome_origine", round(x["rec"], 2), "points PISA (calcul)"])
    for d, v in c["p6"]["N23"].items():
        for q, x in v.items():
            w.writerow(["pisa_variation_mediane_par_quart_social_2015_2025", d, "quart %s" % q, round(x["P50"][0], 2), "points PISA (calcul, erreur type %s)" % round(x["P50"][1], 2)])
    for d, v in c["pct"].items():
        for z in ("France", "OCDE"):
            for p_, x in zip((10, 25, 50, 75, 90), v[z]):
                w.writerow(["pisa_variation_percentiles_2015_2025_" + z.lower(), d, "P%d" % p_, round(x, 2), "points PISA"])
    for a, v in c["eff"]["france"].items():
        w.writerow(["pisa_indice_effort_declare_france", "indice (1 a 10)", a, v, "DEPP, NI 26-40"])
    for lib, s_ in c["ae"]["timss"].items():
        for a, v in sorted(s_.items()):
            w.writerow(["timss_france", lib, a, v["score"], "points TIMSS" + {"p": " (significativement au-dessus de 2023)",
                                                                              "q": " (significativement au-dessous de 2023)"}.get(v["sym"], "")])
    for a, v in sorted(c["ae"]["pirls"].items()):
        w.writerow(["pirls_france_cm1", "lecture", a, v["score"], "points PIRLS" + (" (significativement au-dessus de 2021)" if v["sup_2021"] else "")])
    w.writerow(["pirls_france_cm1_variation_publiee", "lecture", "2016-2021", c["tr"]["pirls_dif_16_21"],
                "points PIRLS (DEPP, écart des scores non arrondis ; %s)"
                % ("significatif" if c["ae"]["pirls"]["2016"]["sup_2021"] else "non significatif")])
    return buf.getvalue()


# ------------------------------------------------------------------ main
def main() -> int:
    check = "--check" in sys.argv[1:] or any(a.startswith("--mutation") for a in sys.argv[1:])
    c = calcul(lire())
    m = mutation(c)
    n = gardes(c)
    if m:
        fail("mutation %s : aucune garde n'a mordu" % m)
    A = affichage(c)
    log("PISA 2015-2025 : lecture -%s, maths -%s (%se/%s), sciences -%s ; lycee %s %% des jeunes de 15 ans representes"
        % (A["lect_v15"], A["math_v15"], A["math_rang"], A["n_ocde"], A["sci_v15"], A["lycee"]))
    if check:
        log("--check : %d gardes passees (%d cles d'affichage), rien ecrit." % (n, len(A)))
        return 0
    import cairosvg
    figs = {"niveau-thermometres.svg": fig_thermometres(c, A), "niveau-baisse.svg": fig_baisse(c, A), "niveau-composition.svg": fig_composition(c, A), "niveau-sommet.svg": fig_sommet(c, A), "niveau-seconde.svg": fig_seconde(c, A),
            "niveau-thermometres-m.svg": fig_thermometres_m(c, A), "niveau-baisse-m.svg": fig_baisse_m(c, A), "niveau-composition-m.svg": fig_composition_m(c, A), "niveau-sommet-m.svg": fig_sommet_m(c, A), "niveau-seconde-m.svg": fig_seconde_m(c, A)}
    parite_mobile(figs)
    ecarts = pied_figure.controler_page((ROOT / "content" / "le-niveau-des-eleves-baisse-t-il" / "_index.md").read_text(encoding="utf-8"), figs)
    if ecarts:
        fail("page : " + " ; ".join(ecarts))
    P = c["P"]
    payload = {"meta": {"page": "https://" + PAGE_URL, "licence": "CC BY 4.0",
                        "champ": "France ; jeunes de 15 ans (PISA), élèves entrant en seconde (DEPP), terminale S (TIMSS Advanced), concours externes du second degré public",
                        "source_calcul": "calcul de l'auteur (protocole écrit avant calcul) ; extrait figé scripts/sources_niveau_eleves/ (SHA256SUMS)"},
               "pisa": {d: {"france": P[d]["france"], "ocde35": P[d]["ocde35"], "variation_2015_2025": P[d]["dif"]["2015"],
                            "variation_2022_2025": P[d]["dif"]["2022"], "pays_ocde_2015_2025": P[d]["n2"]["pays"],
                            "niveaux": P[d]["niveaux"], "ecart_social": P[d]["social"]} for d in DOM},
               "test_positionnement_seconde": c["sec"],
               "evaluations_nationales_depp_2026": {k: c["p9"][k] for k in ("protocole", "sources", "series",
                                                                             "seconde_deux_voies_phrases",
                                                                             "toulouse_absente_2026", "verdicts")},
               "cedre": {k: c["p10"][k] for k in ("protocole", "sources", "series", "verdicts", "maths_2019_passage_ecran",
                                                   "temoin_hcsp")},
               "depp_ecart_generations": c["X"]["depp_generations"],
               "timss_advanced": c["timss"],
               "valeurs_transcrites": TRANSCRITES,
               "protocole_3_timss_pisa_maths": c["t3"],
               "protocole_5_donnees_individuelles": c["p5"],
               "protocole_6_composition_conjointe": c["p6"],
               "protocole_7_controles": c["p7"],
               "protocole_2": {"composition_sciences": c["comp"], "percentiles": c["pct"], "effort_declare": c["eff"],
                               "autres_evaluations": c["ae"]},
               "recrutement": {"capes_externe": c["X"]["p1"], "contractuels": c["X"]["p2"], "non_pleinement_qualifies_ocde": c["p3"],
                               "manque_enseignants_declare_pisa": c["p4"]},
               "affichage": A}
    if OUT_DATA.exists():
        try:
            prev = json.loads(OUT_DATA.read_text(encoding="utf-8"))
            same = {k: v for k, v in prev.items() if k not in ("releve_le", "_licence")} == json.loads(json.dumps(payload, ensure_ascii=False))
            if same and all((OUT_IMG / f).exists() and (OUT_IMG / f).read_text(encoding="utf-8") == s for f, s in figs.items()) \
                    and OUT_CSV.exists() and OUT_CSV.read_text(encoding="utf-8-sig") == csv_texte(c) \
                    and OUT_FIGURES.exists() \
                    and OUT_FIGURES.read_text(encoding="utf-8") == json.dumps(fiches(figs), ensure_ascii=False, indent=1) + "\n":
                # (10/10/2026) fiches « Réutiliser » comparées aussi : sans elles, une légende corrigée n'était jamais réécrite.
                log("Donnees et figures identiques : rien ecrit (releve_le conserve : %s)." % prev["releve_le"])
                return 0
        except (ValueError, KeyError):
            pass
    payload = {"releve_le": c["releve"],
               "_licence": "CC BY 4.0 — calcul Stéphane Lalut ; sources OCDE (PISA, Regards sur l'éducation), DEPP, IEA", **payload}
    txt = json.dumps(payload, ensure_ascii=False, indent=1)
    OUT_DATA.write_text(txt, encoding="utf-8")
    OUT_STATIC.write_text(txt, encoding="utf-8")
    OUT_CSV.write_text(csv_texte(c), encoding="utf-8-sig", newline="\n")
    for f, s in figs.items():
        (OUT_IMG / f).write_text(s, encoding="utf-8")
        cairosvg.svg2png(url=str(OUT_IMG / f), write_to=str(OUT_IMG / f.replace(".svg", ".png")), output_width=900 if f.endswith("-m.svg") else 1440, background_color="white")
    OUT_FIGURES.write_text(json.dumps(fiches(figs), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    log("Ecrit : data/ et static/niveau_eleves.json, static/niveau_eleves.csv, data/figures_niveau.json, %d figures SVG + PNG" % len(figs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
