#!/usr/bin/env python3
"""update_langue_eleves.py -- ressource « Les élèves maîtrisent-ils moins bien la langue française ? » (bloc École et lycée,
troisième onglet).

Découverte de la page (dépôt de pilotage de l'auteur, 06_PROMOTION/RECHERCHE_LYCEES_LECTURE_2026-10-09, protocole écrit
avant calcul, commit ddab2bc ; verdict du 09/10/2026) : la langue des élèves ne recule pas d'un bloc. Les reculs les plus
anciens (orthographe et lecture en fin d'école, temps de lecture pour le plaisir à 15 ans) précèdent la généralisation
du smartphone chez les adolescents ; à la même dictée, l'orthographe des mots compte pour un dixième environ de la hausse des
erreurs, et la hausse de 1987 à 2007, seule détaillée par type, est surtout grammaticale (NI 08.38, tableau 4) ; PISA ne baisse qu'après 2012, quand PIRLS et CEDRE ne reculent pas
significativement sur des périodes qui recouvrent en partie cette baisse. Prose corrigée après la contre-expertise
PRO-20261009-202511 (arbitrage dans D:\PRO\.claude\external-audits). 25/11/2026 (lot corrections-radar-2411) : la page
disait le vocabulaire du collège et du lycée suivi par aucune série publique ; la DEPP compare le lexique de quatrième
depuis 2024, de sixième et de seconde depuis 2025 (séries courtes, sans test, de compétences et non d'étendue du
vocabulaire) ; millésime 2026 des évaluations nationales (sixième, quatrième, seconde, CP, CM1) lu dans l'extrait
complémentaire. 26/11/2026 (contre-expertise PRO-20261126-121229, L1 et L2, décisions de l'auteur) : la frise va jusqu'au
millésime 2026 et trace douze mesures (sixième et seconde GT jusqu'en 2026, quatrième depuis 2023) ; la note de la figure
de la dictée dit la correction centralisée à partir de 2007, dont la DEPP ne peut pas estimer directement l'effet éventuel.
29/11/2026 (point A16, décision de l'auteur) : lexique au début du CM2, 2024-2026 (Repères CM2, DT 2026-E23, et RERS 2025,
fiche 5.10), lu dans l'extrait complémentaire ; le recul de 2026, d'un point selon la DEPP, passe sous son seuil de
commentaire quand on retire l'académie de Toulouse, presque absente des résultats de 2026 (annexe I du DT).

Entrée : l'extrait FIGÉ du calcul, scripts/sources_langue_eleves/extrait_langue.json (écrit par extrait_langue.py du dépôt
de recherche, qui lit chaque valeur par une ancre dans les pièces archivées), contrôlé contre SHA256SUMS. Ce générateur
ne recalcule que des écarts et des tests simples ; il met en forme et GARDE : chaque qualificatif de la prose est une
condition sur les nombres (fonction gardes) ; si l'extrait la dément, arrêt.
Mise à jour : hors module de mise à jour ; rendez-vous de rattrapage : CEDRE maîtrise de la langue (cycle suivant de la
DEPP), évaluations de sixième et test de seconde (chaque automne), PISA 2029. Relancer extrait_langue.py (et calc_t7.py
pour PISA) dans le dossier de recherche, recopier l'extrait et son empreinte, relancer ce script.
Page en français seulement (exclusion déclarée : langue, programmes et statistique français).

Section « textes » : extrait_textes.json (Gate 0 de l'étude sur la langue offerte aux enfants, 10/10/2026).
Complément du 16/11/2026 : extrait_complement.json (relecture des sources de la reprise du 16/11 : PIRLS
2001-2011, NI 12.21 ; PISA 2000-2006, NI 08.08 ; vocabulaire au CP et au CM1, NI 25.15 et 26.18 ; numérique
de loisir, tableau I.B1.4.29 de l'OCDE), lu par ancre et contrôlé contre SHA256SUMS comme l'extrait figé.

Usage : python scripts/update_langue_eleves.py [--check] [--mutation=<nom>]  (noms : les branches de mutation())
Sorties : data/ et static/langue_eleves.json, static/langue_eleves.csv, data/figures_langue.json,
          static/img/langue-{chronologie,dictee,plaisir}.svg + .png, et leurs versions mobiles -m (composées pour le
          téléphone, servies par <picture> sous 600 px (mesure du 10/10 : à 768 px, la version mobile étirée doublait la hauteur) ; parité des valeurs contrôlée par parite_mobile)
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
import langue_generee as lg  # noqa: E402  -- extremums publiés à la précision affichée (organe commun)

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "scripts" / "sources_langue_eleves"
OUT_DATA = ROOT / "data" / "langue_eleves.json"
OUT_STATIC = ROOT / "static" / "langue_eleves.json"
OUT_CSV = ROOT / "static" / "langue_eleves.csv"
OUT_FIGURES = ROOT / "data" / "figures_langue.json"
OUT_IMG = ROOT / "static" / "img"
PAGE_URL = "stephane-lalut.com/les-eleves-maitrisent-ils-moins-bien-la-langue-francaise/"

W = 720
FONT = "Inter, 'Helvetica Neue', Arial, sans-serif"
BLEU, ORANGE, GRIS, GRIS_CLAIR = "#184f95", "#eb6834", "#8a8781", "#c9c5c0"
INK, INK2, MUTED, GRID = "#26262f", "#55524f", pied_figure.ENCRE_ATTENUEE, "#dcd8d3"
# MUTED ne sert qu'au TEXTE (graduations, populations, crédit) : encre atténuée de l'organe commun. Les marques grises
# (traits, ronds) gardent GRIS. Aucun texte d'une figure détaillée sous pied_figure.POLICE_MIN (11), contrôle R6 et R7.
LICENCE = "Calcul Stéphane Lalut, CC BY 4.0 · " + PAGE_URL
# Valeurs reprises sans calcul (figures « plaisir » et « écarts ») : « calcul » seulement quand un calcul a été fait
# (§ D du lot Langue de la reprise des ressources, délégation de l'auteur du 17/11/2026).
LICENCE_DONNEES = "Données : DEPP ; graphique : Stéphane Lalut, CC BY 4.0 · " + PAGE_URL
Q5, Q6 = "ST326Q05JA", "ST326Q06JA"
NIVEAUX_2023 = ("Sixième", "Quatrième", "Seconde générale et technologique", "Seconde professionnelle", "CAP")
DOMAINES_6E = ("Compréhension de l'écrit", "Lexique", "Compréhension de l'oral", "Grammaire", "Orthographe")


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
    return ("−" if neg else "") + " ".join(groupes) + ("," + frac if frac else "")


def nbp(v: float) -> str:
    """Précision publiée : la DEPP écrit « 18 » et « 3 » erreurs (sans décimale), « 10,7 » et « 2,1 » (une décimale)."""
    return nb(v, 0) if float(v) == int(v) else nb(v, 1)


# ------------------------------------------------------------------ données
def lire():
    for ligne in (SRC / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        h, nom_ = ligne.split()
        if hashlib.sha256((SRC / nom_.lstrip("*")).read_bytes()).hexdigest() != h:
            fail("empreinte de %s differente de SHA256SUMS : extrait modifie hors du depot de recherche" % nom_)
    X = json.loads((SRC / "extrait_langue.json").read_text(encoding="utf-8"))
    # Gate 0 de l'étude « langue offerte aux enfants » (06_PROMOTION/RECHERCHE_LANGUE_OFFERTE_2026-10-10/gate0,
    # extrait_textes.py) : recensement Emmanuelle et rappel du catalogue de la BnF, pour la section « textes »
    X["textes_offerts"] = json.loads((SRC / "extrait_textes.json").read_text(encoding="utf-8"))
    X["complement"] = json.loads((SRC / "extrait_complement.json").read_text(encoding="utf-8"))
    return X


def effectif(d: float) -> int:
    """Ouvrages par période pour détecter un écart de d écarts-types (bilatéral 5 %, puissance 80 %)."""
    from math import ceil
    from statistics import NormalDist
    z = NormalDist().inv_cdf(0.975) + NormalDist().inv_cdf(0.80)
    return ceil(2 * z * z / (d * d))


def calcul(X):
    sm = {int(a): v for a, v in X["smartphone_12_17"].items()}
    seuil = min(a for a, v in sm.items() if v > 50)
    P = X["pisa_lecture"]
    # PISA 2000 -> 2012 : test prudent (sans erreur de liaison, donc plus severe que le test de l'OCDE)
    d_00_12 = P["score"]["2012"] - P["score"]["2000"]
    se_00_12 = (P["et"]["2012"] ** 2 + P["et"]["2000"] ** 2) ** 0.5
    t7 = X["t7"]["questions"]
    return dict(X=X, sm=sm, seuil=seuil, P=P, d_00_12=d_00_12, se_00_12=se_00_12, q5=t7[Q5], q6=t7[Q6],
                dic=X["dictee"], lc=X["lecture_cm2"], ce=X["cedre_ecole"], cc=X["cedre_college"], six=X["sixieme"],
                pirls=X["pirls"], sec=X["seconde_francais"], oc=X["ocde_lecture_loisir"], cul=X["culture"],
                pr=X["pratiques_2023_ne_lit_pas_pour_plaisir"], releve=max(X["releve_le"], X["complement"]["releve_le"]),  # le plus récent des deux extraits (17/11/2026)
                dty=X["dictee_types_1987_2007"], cct=X["cedre_college_textes"], tx=X["textes_offerts"])


def mutation(c):
    m = next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--mutation=")), None)
    if not m:
        return None
    c["X"] = X = json.loads(json.dumps(c["X"]))
    if m == "lexicales":  # les erreurs lexicales auraient augmente autant que les autres
        X["dictee"]["lexicales"]["2021"] = 9.0
    elif m == "temps_lecture":  # le temps de lecture n'aurait pas baisse de 2000 a 2009
        X["ocde_lecture_loisir"]["heures_semaine"]["d2009_2000"] = -0.1
    elif m == "pisa_2012":  # PISA aurait deja recule entre 2000 et 2012
        X["pisa_lecture"]["score"]["2012"] = 480.0
    elif m == "cedre":  # la hausse de CEDRE fin d'ecole ne serait pas significative
        X["cedre_ecole"]["significatif"]["2021"] = False
    elif m == "joyread":
        X["ocde_lecture_loisir"]["joyread"]["variation"] = -0.02
    elif m == "pratiques":  # la seconde professionnelle lirait autant que la sixieme
        X["pratiques_2023_ne_lit_pas_pour_plaisir"]["Seconde professionnelle"] = 12.0
    elif m == "ecrans":  # la part des eleves a plus de 3 h aurait augmente
        X["t7"]["questions"][Q5]["c"]["part_plus_de_3h"]["2025"][0] = 40.0
    elif m == "non_reponse":
        X["t7"]["questions"][Q5]["a"]["2025"]["non_reponse"][0] = 13.0
    elif m == "lexique_ips":  # l'ecart social serait plus faible en lexique qu'ailleurs
        X["sixieme"]["satisfaisant_par_domaine_2025"]["Groupe d'IPS 5"]["Lexique"] = 40.0
    elif m == "seconde":
        X["seconde_francais"]["GT"]["2025"] = 272.0
    elif m == "culture_2018":  # la part des 15-24 ans qui lisent vingt livres ou plus aurait encore baisse de 2008 a 2018
        X["culture"]["vingt_livres_ou_plus"]["15_24"]["2018"] = 8
    elif m == "smartphone":
        X["smartphone_12_17"]["2013"] = 45.0
    elif m == "college":  # l'education prioritaire ne reculerait pas significativement en fin de college
        X["cedre_college"]["groupes_significatif"]["EP"]["2021"] = False
    elif m == "sixieme":
        X["sixieme"]["score_francais"]["2025"] = 249.0
    elif m == "pirls":
        X["pirls"]["2016"]["sup_2021"] = True
    elif m == "dictee_rythme":  # la hausse 2015-2021 serait aussi forte que 2007-2015
        X["dictee"]["total"]["2021"] = 21.3
    elif m == "citation":
        X["dictee"]["citations_depp"] = X["dictee"]["citations_depp"][:1]
    elif m == "tranches":  # la baisse se verrait aussi chez les eleves qui declarent peu d'ecran
        X["t7"]["questions"][Q5]["b"]["aucune_ou_1h"]["baisse_sig"] = True
    elif m == "grammaticales":  # la hausse 1987-2007 ne serait pas surtout grammaticale
        X["dictee_types_1987_2007"]["grammaticales"]["2007"] = 8.0  # meme total : la hausse passerait par la ponctuation
        X["dictee_types_1987_2007"]["ponctuation"]["2007"] = 3.7
    elif m == "emmanuelle":  # le francais aurait ete saisi dans la base Emmanuelle
        X["textes_offerts"]["emmanuelle"]["disciplines_saisies"].append("français")
    elif m == "rappel":  # le cadre par titre retrouverait Daniel et Valerie
        X["textes_offerts"]["temoins_bnf"]["daniel et valérie"]["r1"] = 5
    elif m == "part_lexicale":  # les erreurs lexicales porteraient le quart de la hausse
        X["dictee"]["lexicales"]["2021"] = 4.3
    elif m == "lexicales_stables":  # les erreurs lexicales n'augmenteraient presque pas (la prose dit qu'elles augmentent)
        X["dictee"]["lexicales"]["2021"] = 2.15
    elif m == "borne_haute":  # la borne haute ne ferait plus apparaitre de hausse
        X["t7"]["questions"][Q5]["c_bornes"]["haute"] = "indetermine"
    elif m == "dispersion_relative":  # l'ecart-type aurait augmente plus vite que la moyenne
        X["dictee"]["ecart_type"]["2021"] = 16.0
    elif m == "ecart_ep":  # le calcul des tableaux ne retrouverait pas l'ecart ecrit par la DEPP
        X["cedre_college"]["groupes"]["Public hors EP"]["2021"] = 245.0
    elif m == "ips":  # l'ecart selon l'indice social se serait creuse
        X["complement"]["cedre_college_indice_social"]["ecart_premier_quatrieme_quart_points"]["2021"] = 36.0
    elif m == "indice_2000":  # l'indice de plaisir aurait baisse de 2000 a 2009 chez les garcons
        X["complement"]["ocde_indice_plaisir_2000_2009"]["garcons"]["dif"] = -0.2
    elif m == "pirls_2001_2011":  # le test de 2001-2011 n'aurait pas ete publie non significatif
        X["complement"]["pirls_2001_2006_2011"]["ecarts_non_significatifs"] = False
    elif m == "pisa_2006":  # la DEPP n'aurait pas juge importante la baisse de 2000 a 2006
        X["complement"]["pisa_2000_2006_depp"]["baisse_importante"] = False
    elif m == "vocabulaire_cp":  # la comprehension de mots au CP aurait baisse
        X["complement"]["vocabulaire_primaire"]["cp_comprendre_mots_oral_points_2019_2025"] = -0.5
    elif m == "seconde_pro":  # la voie professionnelle n'aurait pas baisse depuis 2021
        X["seconde_francais"]["Pro"]["2025"] = 225.0
    elif m == "ocde_ecrans":  # une tranche ne baisserait pas significativement selon l'OCDE
        X["complement"]["ocde_numerique_loisir"]["avant_apres_ecole"]["dif"][1] = -0.2
    # Millésime 2026 (lot corrections-radar-2411, 25/11/2026) : un témoin par garde nouvelle
    elif m == "quatrieme_2026":  # le score de 2026 ne serait plus celui que donnent les écarts publiés
        X["complement"]["evaluations_nationales_2026"]["quatrieme"]["score_francais"]["2026"] = 245.0
    elif m == "lexique_4e":  # le lexique de quatrième ne baisserait pas en 2026
        X["complement"]["evaluations_nationales_2026"]["quatrieme"]["lexique_satisfaisant"]["2026"] = 67.5
    elif m == "seconde_2026":  # les deux voies ne seraient pas à leur plus bas en 2026
        X["complement"]["evaluations_nationales_2026"]["seconde"]["deux_voies"]["2026"] = 252.0
    elif m == "seconde_gt_2026":  # la voie GT ne serait plus au niveau de 2019
        X["complement"]["evaluations_nationales_2026"]["seconde"]["GT_2026"] = 266.0
    elif m == "seconde_pro_2026":  # la voie professionnelle ne serait pas à son plus bas
        X["complement"]["evaluations_nationales_2026"]["seconde"]["Pro"]["2026"] = 212.0
    elif m == "sixieme_2026":  # la sixième 2026 ne serait plus sous le sommet de 2020-2021
        X["complement"]["evaluations_nationales_2026"]["sixieme"]["score_francais"]["2026"] = 262.0
    elif m == "lexique_6e_ips":  # l'écart du lexique selon l'IPS ne serait plus le plus grand
        X["complement"]["evaluations_nationales_2026"]["sixieme"]["lexique_satisfaisant_2026"]["Groupe d'IPS 1"] = 30.0
    elif m == "lexique_2026":  # le lexique de seconde GT aurait monté en 2026
        X["complement"]["evaluations_nationales_2026"]["seconde"]["lexique_GT"]["2026"] = 56.5
    elif m == "cm1_2026":  # la recherche de synonymes en CM1 aurait progressé de 2023 à 2026
        X["complement"]["evaluations_nationales_2026"]["reperes"]["cm1_synonymes_points_2023_2026"] = 0.3
    elif m == "cm2_2026":  # le lexique de CM2 serait remonté en 2026 (la prose dit qu'il recule)
        X["complement"]["evaluations_nationales_2026"]["reperes"]["cm2_synonymes_famille_satisfaisant"]["2026"] = 74.2
    elif m == "cm2_toulouse":  # sans Toulouse, le recul atteindrait le seuil de commentaire (la prose dit « sous le seuil »)
        X["complement"]["evaluations_nationales_2026"]["reperes"]["cm2_variation_sans_toulouse_2025_2026"] = -1.2
    elif m == "cm2_sept":  # huit compétences stables sur neuf ne laisseraient pas les deux exceptions que la DEPP nomme
        X["complement"]["evaluations_nationales_2026"]["reperes"]["cm2_stables_2024_2026_nombre"] = 8
    elif m == "toulouse_saisie":  # les réponses de Toulouse au CP auraient été saisies en grande partie
        X["complement"]["evaluations_nationales_2026"]["reperes"]["cp_toulouse_taux_saisie_2026"] = 45.0
    elif m == "participation":  # un taux de participation sortirait de la fourchette écrite
        X["complement"]["evaluations_nationales_2026"]["sixieme"]["participation_francais_2026"] = 78.0
    elif m == "a_l_heure":  # les élèves « à l'heure » ne baisseraient pas significativement
        X["complement"]["cedre_college_age"]["a_l_heure"]["significatif_2021"] = False
    elif m == "composition":  # la moyenne baisserait autant que le groupe « à l'heure » (pas d'effet de répartition)
        X["complement"]["cedre_college_age"]["a_l_heure"]["score"]["2021"] = 252.0
    elif m == "pirls_sous_scores":  # la DEPP n'aurait pas publié de baisse significative des textes informatifs
        X["complement"]["pirls_2001_2011_sous_scores"]["textes_informatifs_baisse_significative"] = False
    elif m == "pisa_2009":  # PISA 2009 aurait rejoint le niveau de 2000 (« effacé en 2009 »)
        X["pisa_lecture"]["score"]["2009"] = 505.0
    else:
        fail("mutation inconnue : %s" % m)
    c.update(calcul(X))
    return m


def lexique_baisses(c):
    """Écart 2025-2026 des quatre taux de maîtrise satisfaisante en lexique du collège et du lycée (points ; positif =
    plus bas en 2026). Sixième 2025 : extrait figé (NI 26.21) ; le reste : extrait complémentaire du 25/11/2026."""
    ev = c["X"]["complement"]["evaluations_nationales_2026"]
    q4, se, s6 = ev["quatrieme"], ev["seconde"], ev["sixieme"]
    return {"sixième": round(c["six"]["satisfaisant_par_domaine_2025"]["Ensemble"]["Lexique"] - s6["lexique_satisfaisant_2026"]["Ensemble"], 1),
            "quatrième": round(q4["lexique_satisfaisant"]["2025"] - q4["lexique_satisfaisant"]["2026"], 1),
            "seconde GT": round(se["lexique_GT"]["2025"] - se["lexique_GT"]["2026"], 1),
            "seconde professionnelle": round(se["lexique_Pro_test_specifique_depuis_2025"]["2025"] - se["lexique_Pro_test_specifique_depuis_2025"]["2026"], 1)}


def participations(c):
    """Taux de participation des élèves en français, 2026 : sixième, quatrième, seconde GT, seconde professionnelle."""
    ev = c["X"]["complement"]["evaluations_nationales_2026"]
    return (ev["sixieme"]["participation_francais_2026"], ev["quatrieme"]["participation_francais_2026"],
            ev["seconde"]["participation_francais_2026"]["GT"], ev["seconde"]["participation_francais_2026"]["Pro"])


# ------------------------------------------------------------------ gardes : chaque qualificatif de la prose
def gardes(c):
    n = [0]
    cmp = c["X"]["complement"]  # extrait complémentaire (reprise du 16/11/2026)

    def g(cond, phrase):
        n[0] += 1
        if not cond:
            fail("garde : %s" % phrase)

    dic, lc, ce, cc, six, P, oc = c["dic"], c["lc"], c["ce"], c["cc"], c["six"], c["P"], c["oc"]
    tot, lx = dic["total"], dic["lexicales"]
    autres = {a: tot[a] - lx[a] for a in tot}
    # chronologie
    # Garde de transition (contrôle de géométrie de la frise, 18/11/2026) : le statut de PIRLS 2016-2021 vient du gras de
    # la NI 23.21 (« significativement supérieur à 2021 »), qui ne signale qu'une baisse ; une hausse significative serait
    # tracée en gris sans alerte. Condition de mort : statut lu d'un indicateur de significativité dans les deux sens.
    g(max(k for k in c["pirls"] if k.isdigit()) == "2021", "PIRLS sans cycle postérieur à 2021 (sinon, lire la"
      " significativité dans les deux sens avant de tracer)")
    g(c["seuil"] == 2013 and c["sm"][2011] < 25, "« en 2013, plus de la moitié des 12-17 ans » ; « en 2011, moins d'un quart »")
    g(dic["hausse_significative_1987_2007"] and 2007 < c["seuil"], "dictée : hausse significative des erreurs de 1987 à 2007, « avant le smartphone »")
    g(lc["stable_1987_1997"] and lc["baisse_significative_1997_2007"] and lc["score"]["2007"] < lc["score"]["1997"] <= lc["score"]["1987"] + 0.05,
      "lecture CM2 : « sans évolution significative de 1987 à 1997, en baisse significative de 1997 à 2007 »")
    hs = oc["heures_semaine"]
    g(hs["d2009_2000"] < 0 and abs(hs["d2009_2000"]) >= 1.96 * hs["d2009_2000_et"] and 2009 < c["seuil"],
      "temps de lecture pour le plaisir à 15 ans : baisse significative de 2000 à 2009, « avant le smartphone »")
    g(abs(hs["d2018_2009"]) < 1.96 * hs["d2018_2009_et"], "temps de lecture : « sans évolution significative de 2009 à 2018 »")
    g(abs(c["d_00_12"]) < 1.96 * c["se_00_12"], "PISA : « aucune baisse significative de 2000 à 2012 »")
    s = P["score"]
    g(s["2012"] > s["2015"] > s["2018"] > s["2022"] > s["2025"], "PISA : « recule à chaque enquête depuis 2012 »")
    v12 = P["variation_vers_2025"]["2012"], P["variation_vers_2025_et"]["2012"]
    g(v12[0] < 0 and abs(v12[0]) >= 1.96 * v12[1], "PISA : baisse significative de 2012 à 2025")
    g(not c["pirls"]["2016"]["sup_2021"] and c["pirls"]["2021"]["score"] >= c["pirls"]["2016"]["score"] - 5,
      "PIRLS : « sans recul significatif de 2016 à 2021 »")
    g(c["X"]["pirls_baisses_2016_significatives_a_5_10_15_ans"] and c["pirls"]["2016"]["score"] < c["pirls"]["2011"]["score"],
      "PIRLS : baisse significative de 2011 à 2016")
    pc = cmp["pirls_2001_2006_2011"]
    g(pc["ecarts_non_significatifs"] and all(pc["scores"][a] == c["pirls"][a]["score"] for a in ("2001", "2006", "2011")),
      "PIRLS : « sans évolution significative de 2001 à 2011 » (DEPP, NI 12.21), scores identiques à l'extrait")
    g(ce["significatif"]["2021"] and lg.depasse(ce["score"]["2021"], ce["score"]["2015"], 0) and ce["stable_2003_2015_declare"],
      "CEDRE fin d'école : « sans évolution significative de 2003 à 2015, en hausse significative en 2021 »")
    g(not cc["significatif"]["2021"] and abs(cc["score"]["2021"] - cc["score"]["2015"]) < 5, "CEDRE fin de collège : « sans évolution significative »")
    sf = six["score_francais"]
    g(lg.depasse(sf["2025"], sf["2017"], 0) and min(sf.values()) == sf["2017"] and max(sf.values()) == sf["2021"] == sf["2020"] and lg.depasse(sf["2021"], sf["2025"], 0),
      "sixième : « au-dessus de 2017, après un sommet en 2020-2021 »")
    gt = c["sec"]["GT"]
    g(abs(gt["2025"] - gt["2019"]) < 1 and gt["2021"] == max(gt.values()), "seconde GT : « revient en 2025 au niveau de 2019, après un sommet en 2020-2021 »")
    pro = c["sec"]["Pro"]
    g(pro["2025"] < pro["2021"] == max(pro.values()), "seconde professionnelle : « passe de 2021 à 2025 », plus bas en 2025, 2021 sommet de la série")
    L = lignes_chrono(c)
    g(len(L) == 12, "chronologie : « douze mesures »")
    g([seg[-1][:2] for lib, _, seg in L if "sixième" in lib or "quatrième" in lib or "(GT)" in lib] == [(2021, 2026), (2023, 2026), (2021, 2026)]
      and all(seg[-1][3] for lib, _, seg in L if "sixième" in lib or "quatrième" in lib or "(GT)" in lib),
      "chronologie : sixième et seconde GT en recul de 2021 à 2026, quatrième de 2023 à 2026 (« jusqu'au millésime 2026 »)")
    g(sum(1 for _, _, seg in L for u, v, sg, bs in seg if v < c["seuil"] - 1 and sg and bs) == 3, "chronologie : « trois reculs sont acquis avant » le smartphone")
    # 25/11/2026 (relecture des sources, P2-4) : « effacé en 2009 » ne tenait qu'avec l'erreur de liaison ; au test que la
    # page applique à 2000-2012 (sans erreur de liaison), 2009 reste sous 2000. La prose dit « en partie résorbé en 2009 ».
    # Contradicteur externe PRO-20261125-195657 : la trajectoire se dit sans dépendre du test (« remonte en partie en 2009,
    # retrouve en 2012 un niveau proche de celui de 2000 ») ; « proche » : moins d'un point d'écart, même valeur affichée.
    g(lg.depasse(s["2000"], s["2006"], 0) and lg.depasse(s["2009"], s["2006"], 0) and lg.depasse(s["2000"], s["2009"], 0)
      and abs(s["2012"] - s["2000"]) < 1 and nb(s["2012"], 0) == nb(s["2000"], 0) and cmp["pisa_2000_2006_depp"]["baisse_importante"],
      "PISA : « un recul de 2000 à 2006, que la DEPP jugeait important, remonte en partie en 2009 et retrouve en 2012 un niveau proche de celui de 2000 » (NI 08.08)")
    # Précision des erreurs lexicales (relecture P2-1, juges internes, contradicteur) : la NI 22.37 n'écrit pas la décimale
    # nulle (total de 2015 : « 18 » dans le texte, 18,0 dans ses données) ; la page lit « 3 » comme 3,0 et le dit.
    g(tot["2015"] == int(tot["2015"]) and lx["2021"] == int(lx["2021"]) and lx["2015"] == int(lx["2015"]),
      "dictée : « la note n'écrit pas la décimale nulle (total de 2015 : 18,0) ; la page lit de même les erreurs lexicales de 2015 et de 2021 »")
    # vocabulaire et dictée
    cit = set(dic["citations_depp"])
    g({"mots_usuels_neuf_sur_dix", "accords_baisse_1987_2015_seulement", "hausse_2015_2021_deux_fois_moindre"} <= cit,
      "dictée : citations de la DEPP (« neuf élèves sur dix », baisse des accords « sur 1987-2015 », hausse « deux fois moins forte »)")
    g(1.7 <= (tot["2015"] - tot["2007"]) / (tot["2021"] - tot["2015"]) <= 2.6, "dictée : hausse de 2015 à 2021 « deux fois moins forte » que de 2007 à 2015")
    # Refonte du 10/10 (arbitrage de phase A, C1) : plus de « bouge peu » (les erreurs lexicales montent de 43 %) ;
    # la prose dit la part de la HAUSSE (« environ un dixième »), et borne « grammaticales » à 1987-2007.
    h_tot, h_lex = tot["2021"] - tot["1987"], lx["2021"] - lx["1987"]
    g(h_lex > 0 and 0.07 <= h_lex / h_tot <= 0.14, "dictée : l'orthographe des mots compte pour « environ un dixième » de la hausse 1987-2021, et elle augmente")
    # dispersion (10/10/2026, evaluation OPTIMUM-04) : la prose dit LES DEUX MOITIES -- l'ecart-type monte, rapporte a la
    # moyenne il baisse ; une seule des deux serait fausse par omission
    et = dic["ecart_type"]
    g(lg.depasse(et["2021"], et["1987"], 1) and et["2021"] / tot["2021"] < et["1987"] / tot["1987"],
      "dictee : l'ecart-type « passe de … a … » (hausse absolue) et, « rapporte a la moyenne, il baisse »")
    g(1.8 <= autres["2021"] / autres["1987"] < 2.2, "dictée : les autres erreurs « ont presque doublé, ou doublé »")
    dty = c["dty"]
    g(dty["citation_depp"] == "principalement_grammaticales" and dty["lexicales"]["1987"] == lx["1987"] and dty["lexicales"]["2007"] == lx["2007"]
      and all(abs(sum(dty[k][a] for k in ("lexicales", "grammaticales", "ponctuation", "autres")) - tot[a]) <= 0.15 for a in ("1987", "2007")),
      "dictée : la décomposition de la NI 08.38 retrouve les totaux et les erreurs lexicales de la NI 22.37")
    gr = dty["grammaticales"]
    g(gr["2007"] - gr["1987"] >= 0.8 * (tot["2007"] - tot["1987"]) and dty["ponctuation"]["2007"] <= dty["ponctuation"]["1987"],
      "dictée : de 1987 à 2007, la hausse est « surtout grammaticale » (au moins les quatre cinquièmes), la ponctuation ne monte pas")
    g(dic["vingt_cinq_ou_plus"]["2021"] > 3.5 * dic["vingt_cinq_ou_plus"]["1987"], "dictée : la part à 25 erreurs ou plus « a quadruplé »")
    sat = six["satisfaisant_par_domaine_2025"]
    ecarts = {d: sat["Groupe d'IPS 5"][d] - sat["Groupe d'IPS 1"][d] for d in DOMAINES_6E}
    g(lg.extremum(ecarts, ecarts.get, 1) == "Lexique", "sixième 2025 : l'écart social est « le plus grand en lexique »")
    g(sat["Groupe d'IPS 5"]["Lexique"] > 2 * sat["Groupe d'IPS 1"]["Lexique"], "sixième 2025 : en lexique, « plus du double » dans les collèges favorisés")
    vp = cmp["vocabulaire_primaire"]
    g(vp["evalue_le_vocabulaire_sans_contexte"] and vp["evaluations_exhaustives_sans_test"]
      and vp["cp_comprendre_mots_oral_points_2019_2025"] > 0 and vp["cm1_synonymes_points_2023_2025"] < 0,
      "vocabulaire à l'école : au CP, la compréhension de mots à l'oral « augmente » de 2019 à 2025 ; en CM1, la recherche de synonymes « baisse » de 2023 à 2025 (DEPP, sans test)")
    # Millésime 2026 des évaluations nationales (DEPP, 18/11/2026) et lexique au collège et au lycée (lot
    # corrections-radar-2411, PLAN_E07.md, 25/11/2026) : écarts publiés par la DEPP rejoués, qualificatifs de la prose gardés.
    ev = cmp["evaluations_nationales_2026"]
    q4, se, s6, rp = ev["quatrieme"], ev["seconde"], ev["sixieme"], ev["reperes"]
    qs, qv = q4["score_francais"], q4["variation_publiee"]
    g(qs["2023"] + qv["2023_2025"] == qs["2025"] and qs["2023"] + qv["2023_2026"] == qs["2026"] and qs["2025"] + qv["2025_2026"] == qs["2026"]
      and qs["2023"] > qs["2024"] > qs["2025"] > qs["2026"] and q4["stable_2024_2025_declare"],
      "quatrième : « de 250 points en 2023 à 243 en 2026 », écarts publiés rejoués (−3 de 2023 à 2025, −7 de 2023 à 2026, −4 en 2026)")
    ql = q4["lexique_satisfaisant"]
    g(ql["2024"] == ql["2025"] and lg.depasse(ql["2025"], ql["2026"], 1) and round(ql["2025"] + q4["lexique_variation_publiee_2025_2026"], 1) == ql["2026"]
      and q4["epreuves_identiques_2024_2025"] and q4["lexique_repris_2025_2026"] and q4["lexique_test_specifique_questions"] == 15,
      "quatrième, lexique : même taux en 2024 et en 2025, plus bas en 2026, test de quinze questions repris à l'identique (DEPP)")
    dv, dvv = se["deux_voies"], se["deux_voies_variation_publiee"]
    g(dv["2021"] + dvv["2021_2026"] == dv["2026"] and dv["2025"] + dvv["2025_2026"] == dv["2026"] and dv["2026"] == min(dv.values())
      and dv["2021"] == max(dv.values()) and se["deux_voies_plus_bas_2019_2026_declare"] and se["items_repris_2025_2026"],
      "seconde, deux voies : « de 260 points en 2021 à 249 en 2026 » (−11 publié), « son plus bas niveau depuis 2019 » (DEPP)")
    gt_, pro_ = c["sec"]["GT"], c["sec"]["Pro"]
    g(abs(se["GT_2026"] - gt_["2019"]) <= 1 and se["GT_au_niveau_de_2019_declare"] and lg.depasse(gt_["2021"], se["GT_2026"], 0)
      and abs(se["GT_2026"] - gt_["2025"]) <= 1 and se["GT_stable_2025_2026_declare"],
      "seconde GT : « en 2026 au niveau de 2019 », sous le sommet de 2020-2021")
    g(se["Pro"]["2025"] == pro_["2025"] and se["Pro"]["2026"] < min(pro_.values()) and pro_["2019"] + se["Pro_variation_publiee_2019_2026"] == se["Pro"]["2026"],
      "seconde professionnelle : « de 219 en 2021 à 207 en 2026 », plus bas de la série, −3 depuis 2019 (DEPP)")
    sf_ = six["score_francais"]
    ss6 = s6["score_francais"]
    g(ss6["2025"] == sf_["2025"] and ss6["2026"] - sf_["2017"] == s6["variation_publiee_2017_2026"] and lg.depasse(ss6["2026"], sf_["2017"], 0)
      and lg.depasse(sf_["2021"], ss6["2026"], 0) and s6["stable_2025_2026_declare"] and s6["items_repris_2025_2026"],
      "sixième : « 255 points en 2026 (256 en 2025) », au-dessus de 2017, sous le sommet de 2020-2021")
    sl6, ei6, sat25 = s6["lexique_satisfaisant_2026"], s6["ecart_ips5_ips1_par_domaine_2026"], six["satisfaisant_par_domaine_2025"]
    g(lg.depasse(sat25["Ensemble"]["Lexique"], sl6["Ensemble"], 1) and s6["domaines_stables_2025_2026_declare"]
      and round(sl6["Groupe d'IPS 5"] - sl6["Groupe d'IPS 1"], 1) == ei6["Lexique"] and lg.extremum(ei6, ei6.get, 1) == "Lexique"
      and sl6["Groupe d'IPS 5"] > 2 * sl6["Groupe d'IPS 1"]
      and round(sat25["Groupe d'IPS 1"]["Lexique"] + s6["lexique_ips1_baisse_publiee_points"], 1) == sl6["Groupe d'IPS 1"],
      "sixième, lexique 2026 : écart selon l'IPS le plus grand des cinq domaines, « plus du double », recul d'un point dans les collèges les moins favorisés (DEPP)")
    lgt, lpro = se["lexique_GT"], se["lexique_Pro_test_specifique_depuis_2025"]
    bl = lexique_baisses(c)
    g(all(0 < b_ <= 2.05 for b_ in bl.values()) and lpro["2026"] < lpro["2025"] and lgt["2026"] < lgt["2025"],
      "lexique au collège et au lycée : « en 2026, les quatre taux sont un peu plus bas qu'en 2025 » (de quelques dixièmes à deux points)")
    g(rp["cp_comprendre_mots_entendus_points_2019_2026"] > 0 and rp["cp_stable_2025_2026_declare"] and rp["cm1_synonymes_points_2023_2026"] < 0
      and rp["cm1_meme_famille_points_2023_2026"] < 0 and rp["cm1_lexicales_stables_2025_2026_declare"]
      and all(n_ == 0 for k_, n_ in ev["occurrences_significati"].items() if k_ not in ("dt2026_e26", "dt2025_e14"))
      and all(ev["occurrences_significati"][k_] <= 1 for k_ in ("dt2026_e26", "dt2025_e14")),
      "vocabulaire à l'école : au CP, « comprendre des mots entendus » progresse de 2019 à 2026 ; en CM1, synonymes et mots de la même famille baissent de 2023 à 2026 ; stables par rapport à 2025 (DEPP, sans test)")
    # Lexique au début du CM2 (point A16, 29/11/2026) : trois taux 2024-2026 ; 2026 plus bas que 2025 à la précision
    # affichée ; recul publié d'au moins un point (la DEPP le commente), proche de l'écart des taux affichés (arrondis) ;
    # sans l'académie de Toulouse, recul plus faible et sous le seuil de commentaire ; « globalement stables » de 2024 à
    # 2026 (exceptions nommées, sans cette compétence) ; contenus identiques à 2025 ; « 3,4 % seulement » des réponses
    # de Toulouse saisies.
    # Relecture indépendante du 29/11 (P1) : le recul se compare dans un même tableau (annexe I : 1,1 sur l'ensemble,
    # 0,9 sans Toulouse ; le texte du DT dit 1,0, calculé sur des taux non arrondis) ; la lecture de la DEPP (« confirment
    # les tendances ») est dite ; « stable » s'appuie sur « sept des neuf compétences comparables » (DT, p. 5).
    cm2 = rp["cm2_synonymes_famille_satisfaisant"]
    v26, van, vht, seuil = (rp["cm2_variation_publiee_2025_2026"], rp["cm2_variation_annexe_2025_2026"],
                            rp["cm2_variation_sans_toulouse_2025_2026"], rp["cm2_seuil_commentaire_points"])
    g(sorted(cm2) == ["2024", "2025", "2026"] and lg.depasse(cm2["2025"], cm2["2026"], 1)
      and 0 < cm2["2025"] - cm2["2026"] <= 2.05
      and all(0.95 <= -v_ <= 1.15 for v_ in (v26, van))
      and abs((cm2["2026"] - cm2["2025"]) - van) <= 0.05
      and -seuil < vht < 0 and vht > van
      and rp["cm2_stables_2024_2026_nombre"] + 2 == rp["cm2_competences_comparables_francais"]
      and 1 <= rp["cm2_baisses_2025_2026_nombre"] < rp["cm2_competences_comparables_francais"]
      and rp["cm2_stables_2024_2026_declare"] and rp["cm2_contenus_identiques_2025_2026"]
      and rp["tendances_confirmees_sans_toulouse_declare"] and rp["cm2_arrondis_declare"],
      "lexique au début du CM2 : stable de 2024 à 2026 selon la DEPP (sept compétences sur neuf, deux exceptions nommées), "
      "« un peu plus basse en 2026 qu'en 2025 », recul « d'environ un point » (texte et annexe) ; sans l'académie de Toulouse, "
      "recul plus faible et sous le seuil de commentaire ; « confirment les tendances » (DEPP)")
    g(all(0 < rp[k_] < 10 for k_ in ("cp_toulouse_taux_saisie_2026", "cm1_toulouse_taux_saisie_2026", "cm2_toulouse_taux_saisie_2026")),
      "évaluations de début d'année : au CP, au CM1 et au CM2, les réponses de l'académie de Toulouse « n'ont été saisies qu'en "
      "très petite partie » (moins de 10 %)")
    parts = participations(c)
    g(all(80 <= p_ < 100 for p_ in parts) and ev["toulouse_absente_2026"],
      "évaluations de 2026 : « de 81 % à 91 % des élèves » les ont passées en français ; « l'académie de Toulouse n'a pas participé à ces trois évaluations »")
    # Fin de collège selon l'âge (relecture des sources, P2-6 et conclusion interdite n° 10) : les deux groupes baissent
    # significativement, la moyenne moins que chacun (à la précision affichée, une décimale) ; la moyenne pondérée des deux
    # groupes retrouve la moyenne publiée, témoin de la partition.
    ag = cmp["cedre_college_age"]
    ah, ar = ag["a_l_heure"], ag["en_retard"]
    d_h, d_r, d_m = (ah["score"]["2021"] - ah["score"]["2015"], ar["score"]["2021"] - ar["score"]["2015"],
                     cc["score"]["2021"] - cc["score"]["2015"])
    pond = {a: (ah["part"][a] * ah["score"][a] + ar["part"][a] * ar["score"][a]) / 100 for a in ("2015", "2021")}
    g(ah["significatif_2021"] and ar["significatif_2021"] and d_h < 0 and d_r < 0 and lg.depasse(-d_h, -d_m, 1) and lg.depasse(-d_r, -d_m, 1)
      and ar["part"]["2021"] < ar["part"]["2015"] and ah["score"]["2021"] > ar["score"]["2021"] and 85 < ah["part"]["2021"] < 90
      and all(abs(pond[a] - cc["score"][a]) < 0.3 for a in pond) and not cc["significatif"]["2021"],
      "CEDRE fin de collège : élèves « à l'heure » et en retard en baisse significative, la moyenne « sans évolution significative » et moins que chacun des deux, la part des élèves en retard ayant diminué (juge interne du 25/11 : la prose dit aussi que la composition de chaque groupe a changé)")
    ps = cmp["pirls_2001_2011_sous_scores"]
    g(ps["textes_informatifs_baisse_significative"] and ps["competences_complexes_baisse_significative"] and ps["filles_baisse_significative"],
      "PIRLS 2001-2011 : baisses significatives des textes informatifs, des compétences les plus complexes et du score des filles (NI 12.21)")
    # lecture pour le plaisir
    jr = oc["joyread"]
    g(jr["variation"] < 0 and abs(jr["variation"]) >= 1.96 * jr["variation_et"], "OCDE : le plaisir de lire baisse significativement de 2009 à 2018")
    ob = oc["lit_seulement_si_oblige"]
    g(ob["2009"] < 35 and ob["2018"] > 40, "OCDE : « je ne lis que si j'y suis obligé », « d'un tiers à plus de quatre sur dix »")
    ij = cmp["ocde_indice_plaisir_2000_2009"]
    # 26/11/2026 : la garde ne testait que l'absence de baisse ; la phrase dit désormais la hausse des garçons.
    g(ij["garcons"]["dif"] > 0 and ij["garcons"]["dif"] >= 1.96 * ij["garcons"]["se"] and abs(ij["filles"]["dif"]) < 1.96 * ij["filles"]["se"],
      "OCDE : de 2000 à 2009, l'indice de plaisir de lire « progresse significativement chez les garçons » et « n'évolue pas"
      " significativement chez les filles » (significativité publiée par l'OCDE, en gras au tableau II.B1.8.5 ; d'abord le"
      " temps, ensuite le goût)")
    pr = c["pr"]
    g(all(pr[a] < pr[b] for a, b in zip(NIVEAUX_2023[:3], NIVEAUX_2023[1:4])), "DEPP 2023 : la part qui ne lit pas pour le plaisir « croît de la sixième à la seconde professionnelle »")
    g(45 <= pr["Seconde professionnelle"] < 50 and 11 <= pr["Sixième"] < 14, "DEPP 2023 : « un élève de sixième sur huit », « près de la moitié » en seconde professionnelle")
    v20 = c["cul"]["vingt_livres_ou_plus"]["15_24"]
    g(v20["1988"] > v20["1997"] > v20["2008"], "Culture : les forts lecteurs de 15-24 ans reculent de 1988 à 2008")
    g(nb(v20["2018"], 0) == nb(v20["2008"], 0), "Culture : en 2018, la part des 15-24 ans qui lisent vingt livres ou plus « est la même » qu'en 2008")
    # écarts
    gs = cc["groupes_significatif"]
    g(gs["EP"]["2021"] and gs["Garçons"]["2021"] and lg.depasse(cc["groupes"]["EP"]["2015"], cc["groupes"]["EP"]["2021"], 0)
      and lg.depasse(cc["groupes"]["Garçons"]["2015"], cc["groupes"]["Garçons"]["2021"], 0), "CEDRE fin de collège : éducation prioritaire et garçons « en baisse significative »")
    ct, grp = c["cct"], cc["groupes"]
    ec = {a: grp["Public hors EP"][a] - grp["EP"][a] for a in ("2015", "2021")}
    g(all(round(ec[a]) == ct["ecart_hors_ep_ep_points"][a] for a in ec) and lg.depasse(ec["2021"], ec["2015"], 0) and ct["ecart_ep_dit_augmenter"]
      and not gs["Public hors EP"]["2021"] and not ct["test_de_l_ecart_publie"]
      and ct["ecart_filles_garcons_dit_augmenter"] and grp["Filles"]["2021"] - grp["Garçons"]["2021"] > grp["Filles"]["2015"] - grp["Garçons"]["2015"],
      "CEDRE fin de collège : l'écart avec le public hors éducation prioritaire « passe de 17 à 22 points », celui entre filles et garçons « augmente aussi » (DEPP), sans test publié")
    cis = cmp["cedre_college_indice_social"]
    g(cis["baisses_non_significatives_dans_chaque_quart"] and cis["ecart_premier_quatrieme_quart_points"]["2015"] == cis["ecart_premier_quatrieme_quart_points"]["2021"],
      "CEDRE fin de collège, selon l'indice social des collèges : baisse « non significative » dans chaque quart, écart « de … points en 2015 comme en 2021 » (NI 22.29)")
    g(not ce["secteurs_significatif"]["EP"]["2021"] and ce["secteurs_significatif"]["Public hors EP"]["2021"],
      "CEDRE fin d'école : « la hausse de 2021 est significative dans le public hors éducation prioritaire ; l'éducation prioritaire n'évolue pas significativement »")
    # textes offerts (Gate 0)
    em, tb = c["tx"]["emmanuelle"], c["tx"]["temoins_bnf"]
    g(len(em["disciplines_saisies"]) == 8 and "français" not in em["disciplines_saisies"] and em["francais_en_cours"]
      and not em["daniel_et_valerie_trouve"], "Emmanuelle : huit disciplines saisies, « pas le français », dont la saisie est annoncée en cours")
    g(all(tb[k]["periode"] == "1970s" and tb[k]["catalogue"] > 0 and tb[k]["r1"] == 0 for k in ("daniel et valérie", "rémi et colette")),
      "BnF : les méthodes des années 1970 sont au catalogue, « aucune n'est retrouvée » par le titre")
    g(0 < tb["taoki"]["r1"] < tb["taoki"]["catalogue"], "BnF : Taoki « retrouvé en partie »")
    g(effectif(0.5) > 3 * effectif(1.0), "précision : un écart deux fois plus petit demande « environ quatre fois plus » d'ouvrages")
    # écrans (PISA 2022-2025)
    for q in (c["q5"], c["q6"]):
        p = q["c"]["part_plus_de_3h"]
        g(p["2025"][0] < p["2022"][0], "PISA : la part des élèves à plus de 3 h de numérique de loisir « ne progresse pas, elle recule »")
        g(q["c_verdict"] == "indetermine", "PISA : verdict de substitution « indéterminé » (bornes de non-réponse)")
    cb = c["q5"]["c_bornes"]  # refonte du 10/10 (réserve 3) : l'indétermination se dit par les bornes calculées
    g(cb["haute"] == "compatible" and cb["centrale"] == "indetermine",
      "PISA : « s'ils passaient tous plus de trois heures devant un écran les jours de classe, cette part aurait augmenté »")
    a5 = c["q5"]["a"]
    r = a5["2025"]["non_reponse"][0] / a5["2022"]["non_reponse"][0]
    g(1.7 <= r < 2.0, "PISA : la non-réponse « a presque doublé »")
    ab, p3 = cmp["ocde_numerique_loisir"]["avant_apres_ecole"], c["q5"]["c"]["part_plus_de_3h"]
    g(all(d < 0 and abs(d) > 1.96 * e for d, e in zip(ab["dif"], ab["se"])) and abs(sum(ab["p2022"]) - p3["2022"][0]) < 0.1
      and abs(sum(ab["p2022"]) + sum(ab["dif"]) - p3["2025"][0]) < 0.1,
      "PISA : parmi les répondants, la part au-delà de trois heures avant et après l'école « baisse », baisse publiée par l'OCDE, significative dans chaque tranche (tableau I.B1.4.29), parts égales à celles du calcul")
    g(20 <= a5["2025"]["non_reponse"][0] < 25, "PISA 2025 : « près d'un élève sur quatre » ne répond pas")
    g(all(a5[an]["lecture_repondants"][0] - a5[an]["lecture_non_repondants"][0] > 80 for an in ("2022", "2025")),
      "PISA : les non-répondants ont des scores « très inférieurs »")
    b = c["q5"]["b"]
    g(b["3_a_5h"]["baisse_sig"] and b["plus_de_5h"]["baisse_sig"] and not b["aucune_ou_1h"]["baisse_sig"] and not b["1_a_3h"]["baisse_sig"],
      "PISA : la baisse 2022-2025 est significative chez ceux qui déclarent le plus d'écran, pas chez les autres")
    bw = c["q6"]["b"]
    g(bw["plus_de_5h"]["baisse_sig"] and not bw["3_a_5h"]["baisse_sig"],
      "PISA, week-end : « seule la tranche au-delà de cinq heures baisse significativement »")
    return n[0]


# ------------------------------------------------------------------ affichage
def affichage(c):
    A = {}
    dic, lc, ce, cc, six, P, oc = c["dic"], c["lc"], c["ce"], c["cc"], c["six"], c["P"], c["oc"]
    tot, lx = dic["total"], dic["lexicales"]
    for a in ("1987", "2007", "2015", "2021"):
        A["tot" + a[2:]] = nbp(tot[a])
        A["lex" + a[2:]] = nbp(lx[a])
        A["aut" + a[2:]] = nbp(round(tot[a] - lx[a], 1))
    A["tot15_1d"] = nb(tot["2015"], 1)  # précision des données de la NI 22.37 (une décimale), dite dans les sources
    et = dic["ecart_type"]
    A["et87"], A["et21"] = nb(et["1987"]), nb(et["2021"])
    A["cv87"], A["cv21"] = nb(et["1987"] / tot["1987"], 2), nb(et["2021"] / tot["2021"], 2)
    A["peu87"], A["peu21"] = nb(dic["deux_erreurs_ou_moins"]["1987"]), nb(dic["deux_erreurs_ou_moins"]["2021"])
    A["bcp87"], A["bcp21"] = nb(dic["vingt_cinq_ou_plus"]["1987"]), nb(dic["vingt_cinq_ou_plus"]["2021"])
    A["lcm2_07"] = nb(-lc["score"]["2007"], 2)
    # Audit du 05/11/2026 : la page ecrivait « ont perdu {lcm2_07} ecart-type de 1997 a 2007 » ; lcm2_07 est l'ecart a
    # 1987 (0,37). La perte de 1997 a 2007 est score[1997] - score[2007] (0,34).
    A["lcm2_97_07"] = nb(lc["score"]["1997"] - lc["score"]["2007"], 2)
    A["smart_seuil"] = str(c["seuil"])
    A["smart11"], A["smart13"] = nb(c["sm"][2011], 0), nb(c["sm"][c["seuil"]], 0)
    s = P["score"]
    for a in ("2000", "2012", "2018", "2022", "2025"):
        A["pisa" + a[2:]] = nb(s[a], 0)
    A["pisa_v12"] = nb(-P["variation_vers_2025"]["2012"], 0)
    pi = c["pirls"]
    A["pirls01"], A["pirls11"], A["pirls16"], A["pirls21"] = (nb(pi[a]["score"], 0) for a in ("2001", "2011", "2016", "2021"))
    A["pirls06"] = nb(pi["2006"]["score"], 0)
    A["ce03"], A["ce15"], A["ce21"] = nb(ce["score"]["2003"], 0), nb(ce["score"]["2015"], 0), nb(ce["score"]["2021"], 0)
    A["cc15"], A["cc21"] = nb(cc["score"]["2015"], 0), nb(cc["score"]["2021"], 0)
    g_ = cc["groupes"]
    A["ccep15"], A["ccep21"] = nb(g_["EP"]["2015"], 0), nb(g_["EP"]["2021"], 0)
    A["ccg15"], A["ccg21"] = nb(g_["Garçons"]["2015"], 0), nb(g_["Garçons"]["2021"], 0)
    A["ccec15"], A["ccec21"] = (nb(c["cct"]["ecart_hors_ep_ep_points"][a], 0) for a in ("2015", "2021"))
    A["ips_ecart"] = nb(c["X"]["complement"]["cedre_college_indice_social"]["ecart_premier_quatrieme_quart_points"]["2021"], 0)
    dty = c["dty"]
    A["gram87"], A["gram07"] = nbp(dty["grammaticales"]["1987"]), nbp(dty["grammaticales"]["2007"])
    # décomposition de la hausse (arbitrage de phase A, C1)
    A["h_tot"] = nb(tot["2021"] - tot["1987"])
    A["h_lex"] = nb(lx["2021"] - lx["1987"])
    A["h_tot0707"] = nb(tot["2007"] - tot["1987"])
    A["h_gram0707"] = nb(dty["grammaticales"]["2007"] - dty["grammaticales"]["1987"])
    sf = six["score_francais"]
    A["six17"], A["six21"], A["six25"] = nb(sf["2017"], 0), nb(sf["2021"], 0), nb(sf["2025"], 0)
    gt = c["sec"]["GT"]
    A["sec19"], A["sec21"], A["sec25"] = nb(gt["2019"], 0), nb(gt["2021"], 0), nb(gt["2025"], 0)
    pro = c["sec"]["Pro"]
    A["sec_pro21"], A["sec_pro25"] = nb(pro["2021"], 0), nb(pro["2025"], 0)
    sat = six["satisfaisant_par_domaine_2025"]
    A["lex_sat"] = nb(sat["Ensemble"]["Lexique"])
    A["lex_ips1"], A["lex_ips5"] = nb(sat["Groupe d'IPS 1"]["Lexique"]), nb(sat["Groupe d'IPS 5"]["Lexique"])
    vp = c["X"]["complement"]["vocabulaire_primaire"]
    A["voc_cp"] = nb(vp["cp_comprendre_mots_oral_points_2019_2025"])
    A["syn_cm1"] = nb(-vp["cm1_synonymes_points_2023_2025"])
    # Millésime 2026 (lot corrections-radar-2411, 25/11/2026) : unités et accords portés par le jeton quand la valeur varie
    ev = c["X"]["complement"]["evaluations_nationales_2026"]
    q4, se, s6, rp = ev["quatrieme"], ev["seconde"], ev["sixieme"], ev["reperes"]
    qs = q4["score_francais"]
    A["q4_23"], A["q4_25"], A["q4_26"] = nb(qs["2023"], 0), nb(qs["2025"], 0), nb(qs["2026"], 0)
    A["q4_v2326"] = lg.points(-q4["variation_publiee"]["2023_2026"], 0)
    ql = q4["lexique_satisfaisant"]
    A["q4_lex24"], A["q4_lex25"], A["q4_lex26"] = nb(ql["2024"]), nb(ql["2025"]), nb(ql["2026"])
    dv = se["deux_voies"]
    A["sec2v_21"], A["sec2v_26"] = nb(dv["2021"], 0), nb(dv["2026"], 0)
    A["sec2v_v21"] = lg.points(-se["deux_voies_variation_publiee"]["2021_2026"], 0)
    A["sec26"], A["sec_pro26"] = nb(se["GT_2026"], 0), nb(se["Pro"]["2026"], 0)
    A["six26"] = nb(s6["score_francais"]["2026"], 0)
    sl6 = s6["lexique_satisfaisant_2026"]
    A["lex_sat26"], A["lex_ips1_26"], A["lex_ips5_26"] = nb(sl6["Ensemble"]), nb(sl6["Groupe d'IPS 1"]), nb(sl6["Groupe d'IPS 5"])
    A["sec_lex_gt25"], A["sec_lex_gt26"] = nb(se["lexique_GT"]["2025"]), nb(se["lexique_GT"]["2026"])
    lp = se["lexique_Pro_test_specifique_depuis_2025"]
    A["sec_lex_pro25"], A["sec_lex_pro26"] = nb(lp["2025"]), nb(lp["2026"])
    bl = lexique_baisses(c)
    A["lex_baisse_min"], A["lex_baisse_max"] = nb(min(bl.values())), lg.points(max(bl.values()))
    A["voc_cp26"] = lg.points(rp["cp_comprendre_mots_entendus_points_2019_2026"])
    A["syn_cm1_26"] = lg.points(-rp["cm1_synonymes_points_2023_2026"])
    A["fam_cm1_26"] = lg.points(-rp["cm1_meme_famille_points_2023_2026"])
    cm2 = rp["cm2_synonymes_famille_satisfaisant"]  # lexique au début du CM2 (point A16, 29/11/2026)
    A["cm2_lex24"], A["cm2_lex25"], A["cm2_lex26"] = nb(cm2["2024"]), nb(cm2["2025"]), nb(cm2["2026"])
    A["cm2_lex_baisse_annexe"] = lg.points(-rp["cm2_variation_annexe_2025_2026"])
    A["cm2_lex_baisse_ht"] = lg.points(-rp["cm2_variation_sans_toulouse_2025_2026"])
    A["cm2_seuil"] = lg.points(rp["cm2_seuil_commentaire_points"])
    A["cm2_toulouse"] = nb(rp["cm2_toulouse_taux_saisie_2026"])
    A["cm2_stables_n"] = lg.lettres(rp["cm2_stables_2024_2026_nombre"])
    A["cm2_comparables_n"] = lg.lettres(rp["cm2_competences_comparables_francais"])
    A["cm2_baisses_n"] = lg.lettres(rp["cm2_baisses_2025_2026_nombre"])
    pa = participations(c)
    A["part_min"], A["part_max"] = nb(min(pa), 0), nb(max(pa), 0)
    ag = c["X"]["complement"]["cedre_college_age"]
    ah, ar = ag["a_l_heure"], ag["en_retard"]
    A["cc_heure_part21"] = nb(ah["part"]["2021"])
    A["cc_retard_part15"], A["cc_retard_part21"] = nb(ar["part"]["2015"]), nb(ar["part"]["2021"])
    A["cc_dh"] = nb(ah["score"]["2015"] - ah["score"]["2021"])
    A["cc_dr"] = nb(ar["score"]["2015"] - ar["score"]["2021"])
    A["cc_dm"] = nb(cc["score"]["2015"] - cc["score"]["2021"])
    hs = oc["heures_semaine"]
    A["h00"], A["h09"], A["h18"] = nb(hs["2000"]), nb(hs["2009"]), nb(hs["2018"])
    ob = oc["lit_seulement_si_oblige"]
    A["obl09"], A["obl18"] = nb(ob["2009"], 0), nb(ob["2018"], 0)
    pr = c["pr"]
    A["np6"], A["np4"], A["np2gt"], A["np2pro"], A["npcap"] = (nb(pr[k], 0) for k in NIVEAUX_2023)
    v20 = c["cul"]["vingt_livres_ou_plus"]["15_24"]
    A["cul88"], A["cul08"], A["cul18"] = nb(v20["1988"], 0), nb(v20["2008"], 0), nb(v20["2018"], 0)
    for q, k in ((c["q5"], "e"), (c["q6"], "w")):
        p = q["c"]["part_plus_de_3h"]
        A[k + "3h22"], A[k + "3h25"] = nb(p["2022"][0], 0), nb(p["2025"][0], 0)
    a5 = c["q5"]["a"]
    A["nr22"], A["nr25"] = nb(a5["2022"]["non_reponse"][0], 0), nb(a5["2025"]["non_reponse"][0], 0)
    A["nrs25"], A["reps25"] = nb(a5["2025"]["lecture_non_repondants"][0], 0), nb(a5["2025"]["lecture_repondants"][0], 0)
    b = c["q5"]["b"]
    A["d35"], A["d5p"] = nb(-b["3_a_5h"]["variation"], 0), nb(-b["plus_de_5h"]["variation"], 0)
    # Audit du 05/11/2026 : d35 et d5p valent pour les JOURS DE CLASSE (Q05) ; le week-end (Q06), la tranche 3-5 h ne
    # baisse pas significativement, seule la tranche au-dela de 5 h baisse. La prose le dit desormais.
    bw = c["q6"]["b"]
    A["w5p"] = nb(-bw["plus_de_5h"]["variation"], 0)
    em, tb = c["tx"]["emmanuelle"], c["tx"]["temoins_bnf"]
    A["emma_ndisc"], A["emma_notices"] = nb(len(em["disciplines_saisies"]), 0), nb(em["notices_base"], 0)
    A["dv_cat"], A["dv_r1"] = nb(tb["daniel et valérie"]["catalogue"], 0), nb(tb["daniel et valérie"]["r1"], 0)
    A["rc_cat"], A["rc_r1"] = nb(tb["rémi et colette"]["catalogue"], 0), nb(tb["rémi et colette"]["r1"], 0)
    A["taoki_cat"], A["taoki_r1"] = nb(tb["taoki"]["catalogue"], 0), nb(tb["taoki"]["r1"], 0)
    A["n_d05"], A["n_d1"] = nb(effectif(0.5), 0), nb(effectif(1.0), 0)
    j, mo, an = c["tx"]["releve_le"].split("-")[2], c["tx"]["releve_le"].split("-")[1], c["tx"]["releve_le"].split("-")[0]
    A["tx_date"] = "%d %s %s" % (int(j), ("janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre",
                                          "novembre", "décembre")[int(mo) - 1], an)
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


def pied(e, y0, source, note, licence=LICENCE):
    return pied_figure.pied(e, y0, W, [(source, INK2, "pied-source"), (note, INK2, "pied-note"),
                                       (licence, MUTED, "pied-licence")], GRID)


FIG = {
    "chronologie": dict(
        titre="La langue des élèves : quand chaque mesure recule, progresse ou n'évolue pas significativement",
        source="DEPP (Notes d'Information, documents de travail) ; OCDE (PISA 2018 et 2025 ; 21st-Century Readers) ; IEA (PIRLS) ; ministère de la Culture ; CREDOC",
        # 26/11/2026 (contrôleurs indépendants de la frise) : la réserve de la dictée accompagne son intervalle 1987-2007 ;
        # le champ des évaluations de 2026 est dit ; « GT » est développé ; l'indice de plaisir 2000-2009 dit la hausse
        # significative des garçons (OCDE, tableau II.B1.8.5 : +0,107, e.t. 0,039, en gras : significativité publiée par
        # l'OCDE, note de la feuille et mise en forme |écart / e.t.| > 1,96), que « sans baisse » taisait.
        note="Seul le sens de l'évolution est montré, pas son ampleur. Plein : test publié par le producteur, ou, pour PISA 2000-2012, test de l'auteur ; tirets : sans test. Ronds : bornes des intervalles, pas toutes les vagues d'enquête. Dictée : copies corrigées par les professeurs des élèves en 1987, de façon centralisée à partir de 2007 ; effet éventuel non directement estimable selon la DEPP. Évaluations nationales de 2026 : hors académie de Toulouse. GT : voie générale et technologique. PISA, compréhension de l'écrit : recul de 2000 à 2006 non\u00a0tracé. PISA, plaisir de lire (indice) : 2000-2009 non\u00a0tracé, hausse significative chez les garçons, sans évolution significative chez les filles (OCDE). Vingt livres ou plus, hors bandes dessinées : même part en 2018 qu'en 2008, non\u00a0tracée.",
        montre="Jusqu'au millésime 2026 : les reculs les plus anciens (dictée et lecture en CM2, temps de lecture pour le plaisir à 15 ans) précèdent 2013 ; PISA, revenu en 2012 à un niveau proche de celui de 2000, baisse significativement ensuite ; CEDRE et PIRLS ne reculent pas significativement sur leurs dernières périodes, quand l'évaluation de sixième et le test de positionnement de seconde, sans significativité publiée, baissent depuis leur sommet de 2020-2021, comme l'évaluation de quatrième depuis sa création en 2023."),
    "dictee": dict(
        titre="La même dictée en CM2 : nombre moyen d'erreurs",
        source="DEPP, Note d'Information 22.37 (dictée de 67 mots, 1987, 2007, 2015, 2021 ; secteur public) ; détail des autres erreurs, 1987 et 2007 : NI 08.38",
        note="Erreurs lexicales : orthographe des mots eux-mêmes. Autres erreurs : grammaire (accords, conjugaison), ponctuation, oublis (total moins lexicales). Copies corrigées par les professeurs des élèves en 1987, de façon centralisée à partir de 2007 : effet éventuel de ce changement non directement estimable selon la DEPP.",
        montre="De 1987 à 2021, l'orthographe des mots eux-mêmes ne compte que pour un dixième environ de la hausse des erreurs ; les autres erreurs ont presque doublé. Le détail par type d'erreur n'existe que pour 1987-2007 : la hausse y est surtout grammaticale."),
    "plaisir": dict(
        titre="Élèves qui déclarent ne pas lire pour leur plaisir, selon la classe (2023)",
        source="DEPP, Note d'Information 25.66, figure\u00a01.1\u00a0web (questionnaires des évaluations nationales, septembre 2023)",
        note="Une seule enquête : l'écart entre classes compare des élèves différents la même année, ce n'est pas une évolution dans le temps.",
        montre="Dans l'enquête de 2023, la part des élèves qui ne lisent pas pour leur plaisir est plus élevée en seconde qu'en sixième, et atteint près de la moitié en seconde professionnelle : des élèves différents la même année, pas une évolution."),
}


FIG["ecarts"] = dict(
    titre="Fin de collège : la moyenne ne baisse pas significativement, l'éducation prioritaire si",
    source="DEPP, Note d'Information 22.29 et tableaux de données (CEDRE, compétences langagières et littératie en fin de collège)",
    note="Score moyen fixé à 250 en 2015 ; valeur de 2021 en gras. Orange : baisse significative selon la DEPP ; gris : sans évolution significative. "
         "Aucun test de l'évolution des écarts entre groupes n'est publié.",
    montre="En fin de collège, le score de l'ensemble des élèves n'évolue pas significativement de 2015 à 2021, quand celui de "
           "l'éducation prioritaire et celui des garçons baissent significativement ; l'évolution des écarts entre groupes n'est pas testée.")

# Ordre et libellés des lignes de la figure des écarts (refonte du 10/10/2026, évaluation OPTIMUM-04)
ECARTS = (("Ensemble des élèves", None), ("Public hors éducation prioritaire", "Public hors EP"), ("Éducation prioritaire", "EP"),
          ("Privé", "Privé"), ("Filles", "Filles"), ("Garçons", "Garçons"))


def lignes_ecarts(c):
    cc = c["cc"]
    out = []
    for lib, k in ECARTS:
        s = cc["score"] if k is None else cc["groupes"][k]
        sig = cc["significatif"]["2021"] if k is None else cc["groupes_significatif"][k]["2021"]
        out.append((lib, s["2015"], s["2021"], sig))
    return out


def desc_ecarts(L):
    return "Score CEDRE en fin de collège, 2015 puis 2021 : " + " ; ".join(
        "%s %s puis %s%s" % (lib, nb(a), nb(b), ", baisse significative" if sg and b < a else ", sans évolution significative")
        for lib, a, b, sg in L) + "."


def fig_ecarts(c, A):
    t = FIG["ecarts"]
    L = lignes_ecarts(c)
    v0, v1, x0, x1 = 220, 265, 300, 690
    sx = lambda v: x0 + (x1 - x0) * (v - v0) / (v1 - v0)
    top, pas = 70, 38
    h = top + pas * len(L) + 40
    e = tete("lan-e", t["titre"], desc_ecarts(L), h + 52)
    for v in range(v0, v1 + 1, 5):
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="0.5"/>' % (sx(v), top - 16, sx(v), top + pas * len(L) - 10, GRID))
        e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="middle">%d</text>' % (sx(v), top + pas * len(L) + 6, MUTED, v))
    for i, (lib, a, b, sg) in enumerate(L):
        y = top + pas * i
        col = ORANGE if sg and b < a else GRIS
        e.append('<text x="0" y="%d" font-size="11.5" fill="%s"%s>%s</text>' % (y + 4, INK, ' font-weight="600"' if i == 0 else "", esc(lib)))
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="5"/>' % (sx(a), y, sx(b), y, col))
        e.append('<circle cx="%.1f" cy="%d" r="4.5" fill="#ffffff" stroke="%s" stroke-width="1.6"/>' % (sx(a), y, INK2))
        e.append('<circle cx="%.1f" cy="%d" r="5" fill="%s"/>' % (sx(b), y, col))
        # anneau de 2015 redessiné par-dessus le rond de 2021 : les deux marques restent visibles quand elles se
        # recouvrent (contrôle du rendu du 18/11/2026, « Filles »)
        e.append('<circle cx="%.1f" cy="%d" r="4.5" fill="none" stroke="%s" stroke-width="1.6"/>' % (sx(a), y, INK2))
        gauche, droite = (b, a) if b < a else (a, b)
        gras_g, gras_d = (' font-weight="600"', "") if b < a else ("", ' font-weight="600"')  # 2021 en gras
        e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="end"%s>%s</text>' % (sx(gauche) - 9, y + 4, INK2, gras_g, nb(gauche)))
        e.append('<text x="%.1f" y="%d" font-size="11" fill="%s"%s>%s</text>' % (sx(droite) + 9, y + 4, INK2, gras_d, nb(droite)))
    yl = top + pas * len(L) + 26
    e.append('<circle cx="6" cy="%d" r="4.5" fill="#ffffff" stroke="%s" stroke-width="1.6"/>' % (yl - 4, INK2))
    e.append('<text x="16" y="%d" font-size="11" fill="%s">2015</text>' % (yl, INK2))
    e.append('<circle cx="62" cy="%d" r="5" fill="%s"/>' % (yl - 4, GRIS))
    e.append('<text x="72" y="%d" font-size="11" fill="%s">2021</text>' % (yl, INK2))
    for k, (col, lib) in enumerate(((ORANGE, "baisse significative"), (GRIS, "sans évolution significative"))):
        e.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="5"/>' % (130 + 190 * k, yl - 4, 152 + 190 * k, yl - 4, col))
        e.append('<text x="%d" y="%d" font-size="11" fill="%s">%s</text>' % (158 + 190 * k, yl, INK2, lib))
    return pied(e, h + 2, t["source"], t["note"], LICENCE_DONNEES)


def statut(sig, baisse):
    """(couleur, plein) : plein = significativité publiée ; couleur = sens (orange recul, bleu hausse, gris sans évolution)."""
    if sig is None:
        return (ORANGE if baisse else BLEU), False
    if sig:
        return (ORANGE if baisse else BLEU), True
    return GRIS, True


def lignes_chrono(c):
    dic, lc, ce, cc, six, P, oc = c["dic"], c["lc"], c["ce"], c["cc"], c["six"], c["P"], c["oc"]
    pi, sf, gt, hs = c["pirls"], six["score_francais"], c["sec"]["GT"], oc["heures_semaine"]
    v12 = P["variation_vers_2025"]["2012"], P["variation_vers_2025_et"]["2012"]
    jr = oc["joyread"]
    v20 = c["cul"]["vingt_livres_ou_plus"]["15_24"]
    # 17/11/2026 (relecture des sources, R1 P0-1) : la DEPP a publié le test de PIRLS 2001-2006-2011, non
    # significatif (NI 12.21, p. 4) ; ces deux segments étaient codés « recul, sans test publié ».
    pns = c["X"]["complement"]["pirls_2001_2006_2011"]["ecarts_non_significatifs"]
    # 26/11/2026 (L2, décision de l'auteur) : millésime 2026 des évaluations nationales (extrait complémentaire, DEPP,
    # DT 2026-E24 et suivants), sixième et seconde GT jusqu'en 2026 depuis leur sommet de 2021, quatrième depuis sa
    # création en 2023 ; sans test publié (tirets), comme les autres évaluations nationales.
    en26 = c["X"]["complement"]["evaluations_nationales_2026"]
    s6_26, gt_26, q4s = en26["sixieme"]["score_francais"]["2026"], en26["seconde"]["GT_2026"], en26["quatrieme"]["score_francais"]
    L = [
        ("PIRLS, lecture", "CM1", [(2001, 2006, False if pns else None, pi["2006"]["score"] < pi["2001"]["score"]),
                                   (2006, 2011, False if pns else None, pi["2011"]["score"] < pi["2006"]["score"]),
                                   (2011, 2016, True, True), (2016, 2021, pi["2016"]["sup_2021"], pi["2021"]["score"] < pi["2016"]["score"])]),
        ("Dictée (erreurs en hausse = recul)", "CM2", [(1987, 2007, True, True), (2007, 2015, None, True), (2015, 2021, None, True)]),
        ("Lecture, épreuves de 1987", "CM2", [(1987, 1997, False, True), (1997, 2007, True, True)]),
        ("CEDRE, maîtrise de la langue", "CM2", [(2003, 2009, False if ce["stable_2003_2015_declare"] else None, False),
                                                 (2009, 2015, False if ce["stable_2003_2015_declare"] else None, False),
                                                 (2015, 2021, ce["significatif"]["2021"], lg.depasse(ce["score"]["2015"], ce["score"]["2021"], 0))]),
        ("Évaluation de début de sixième", "6e", [(2017, 2021, None, lg.depasse(sf["2017"], sf["2021"], 0)), (2021, 2026, None, lg.depasse(sf["2021"], s6_26, 0))]),
        ("Évaluation de début de quatrième", "4e", [(2023, 2026, None, lg.depasse(q4s["2023"], q4s["2026"], 0))]),
        ("CEDRE, langue et littératie", "3e", [(2015, 2021, cc["significatif"]["2021"], lg.depasse(cc["score"]["2015"], cc["score"]["2021"], 0))]),
        ("PISA, compréhension de l'écrit", "15 ans", [(2000, 2012, abs(c["d_00_12"]) >= 1.96 * c["se_00_12"], c["d_00_12"] < 0),
                                                       (2012, 2025, abs(v12[0]) >= 1.96 * v12[1], v12[0] < 0)]),
        ("PISA, temps de lecture-plaisir", "15 ans", [(2000, 2009, abs(hs["d2009_2000"]) >= 1.96 * hs["d2009_2000_et"], hs["d2009_2000"] < 0),
                                                       (2009, 2018, abs(hs["d2018_2009"]) >= 1.96 * hs["d2018_2009_et"], hs["d2018_2009"] < 0)]),
        ("PISA, plaisir de lire (indice)", "15 ans", [(2009, 2018, abs(jr["variation"]) >= 1.96 * jr["variation_et"], jr["variation"] < 0)]),
        ("Test d'entrée, français (GT)", "seconde", [(2019, 2021, None, lg.depasse(gt["2019"], gt["2021"], 0)), (2021, 2026, None, lg.depasse(gt["2021"], gt_26, 0))]),
        ("20 livres ou plus dans l'année", "15-24 ans", [(1988, 1997, None, lg.depasse(v20["1988"], v20["1997"], 0)), (1997, 2008, None, lg.depasse(v20["1997"], v20["2008"], 0))]),
    ]
    return L


def fig_chronologie(c, A):
    t = FIG["chronologie"]
    L = lignes_chrono(c)
    a0, a1, x0, x1 = 1985, 2026.5, 262, 704  # 26/11/2026 : une demi-année après le dernier rond, qui quitte le bord du fond
    sx = lambda a: x0 + (x1 - x0) * (a - a0) / (a1 - a0)
    top, pas = 74, 30
    h = top + pas * len(L) + 70
    mots = {(ORANGE, True): "recul significatif", (BLEU, True): "hausse significative", (GRIS, True): "sans évolution significative",
            (ORANGE, False): "recul, sans test publié", (BLEU, False): "hausse, sans test publié"}
    # 25/11/2026 (arbitrage final du contradicteur externe) : la description dit la dernière année tracée, et non plus
    # l'étendue de l'axe (« Frise 1985-2026 »), pour qui consulte le SVG isolément ; le dessin ne change pas.
    fin = max(v for _, _, seg in L for _, v, _, _ in seg)
    desc = "Frise des mesures jusqu'au millésime %d, une ligne par mesure, sens de chaque intervalle ; repère : %s, plus de la moitié des 12-17 ans équipés d'un smartphone. " % (fin, A["smart_seuil"]) + " ; ".join(
        "%s (%s) : %s" % (lib, pop, ", ".join("%d-%d %s" % (u, v, mots[statut(sg, bs)]) for u, v, sg, bs in seg)) for lib, pop, seg in L) + ". " + t["note"].split("tirets : sans test. ", 1)[1]
    e = tete("lan-c", t["titre"], desc, h + 52)
    xs = sx(c["seuil"])
    e.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="#f1efec"/>' % (xs, top - 22, x1 - xs, pas * len(L) + 22))
    e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.2"/>' % (xs, top - 22, xs, top + pas * len(L), INK2))
    e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="end">%s : plus de la moitié des 12-17 ans ont un smartphone →</text>'
             % (xs - 4, top - 28, INK2, A["smart_seuil"]))
    # 26/11/2026 (contrôleur du rendu) : la dernière année tracée se lit. Sur l'axe, « 2026 » chevaucherait « 2025 »
    # (fin de PISA) : il ferme la bande grise, en face du repère qui l'ouvre.
    if fin not in range(1990, 2026, 5):
        e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="middle">%d</text>' % (sx(fin), top - 28, INK2, fin))
    for a in range(1990, 2026, 5):
        e.append('<text x="%.1f" y="%d" font-size="11" fill="%s" text-anchor="middle">%d</text>' % (sx(a), top + pas * len(L) + 14, MUTED, a))
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="0.5"/>' % (sx(a), top - 10, sx(a), top + pas * len(L), GRID))
    for i, (lib, pop, seg) in enumerate(L):
        y = top + pas * i + 8
        e.append('<text x="0" y="%d" font-size="11" fill="%s">%s</text>' % (y + 4, INK, esc(lib)))
        e.append('<text x="%d" y="%d" font-size="11" fill="%s" text-anchor="end">%s</text>' % (x0 - 10, y + 4, MUTED, esc(pop)))
        for u, v, sg, bs in seg:
            col, plein = statut(sg, bs)
            e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%s"%s/>'
                     % (sx(u), y, sx(v), y, col, "4" if plein else "3", "" if plein else ' stroke-dasharray="5 3"'))
        for a in sorted({u for u, *_ in seg} | {v for _, v, *_ in seg}):
            e.append('<circle cx="%.1f" cy="%d" r="3.2" fill="#ffffff" stroke="%s" stroke-width="1.4"/>' % (sx(a), y, INK2))
    yl = top + pas * len(L) + 34
    x = 0
    for (col, plein), lib in ((( ORANGE, True), "recul significatif"), ((GRIS, True), "sans évolution significative"),
                              ((BLEU, True), "hausse significative"), ((ORANGE, False), "tirets : sens observé, sans test publié")):
        if plein:
            e.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="4"/>' % (x, yl, x + 22, yl, col))  # trait des tracés
        else:  # 19/11/2026 : deux tirets orange, un bleu (longueur des tirets tracés : 5) : les deux sens sans test
            e.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3" stroke-dasharray="5 3"/>' % (x, yl, x + 13, yl, ORANGE))
            e.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x + 16, yl, x + 21, yl, BLEU))
        e.append('<text x="%d" y="%d" font-size="11" fill="%s">%s</text>' % (x + 28, yl + 4, INK2, esc(lib)))
        x += 34 + int(5.2 * 11 / 10 * len(lib))   # 5,2 px par caractère à 10 px, portés à la police de 11 (7 px sortaient la 4e entrée du cadre, mesure du 11/10/2026)
    return pied(e, h + 2, t["source"], t["note"])


def fig_dictee(c, A):
    t = FIG["dictee"]
    tot, lx = c["dic"]["total"], c["dic"]["lexicales"]
    ans = ("1987", "2007", "2015", "2021")
    vmax = 25.0
    x0, bw, gap, base, hmax = 110, 90, 60, 300, 220
    sy = lambda v: hmax * v / vmax
    desc = "Barres empilées, nombre moyen d'erreurs à la même dictée en CM2 : " + " ; ".join(
        "%s : %s erreurs lexicales et %s autres erreurs, %s au total" % (a, nbp(lx[a]), nbp(round(tot[a] - lx[a], 1)), nbp(tot[a])) for a in ans) + "."
    h = base + 60
    e = tete("lan-d", t["titre"], desc, h + 52)
    for v in (0, 5, 10, 15, 20, 25):
        y = base - sy(v)
        e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="0.6"/>' % (x0 - 10, y, W - 40, y, GRID))
        e.append('<text x="%d" y="%.1f" font-size="11" fill="%s" text-anchor="end">%d</text>' % (x0 - 16, y + 3.5, MUTED, v))
    for i, a in enumerate(ans):
        x = x0 + i * (bw + gap)
        l, o = lx[a], tot[a] - lx[a]
        e.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="%s"/>' % (x, base - sy(l), bw, sy(l), BLEU))
        e.append('<rect x="%d" y="%.1f" width="%d" height="%.1f" fill="%s"/>' % (x, base - sy(l + o), bw, sy(o), ORANGE))
        yt = base - sy(l + o) - 6  # ligne de base du total ; cache blanc seulement si une ligne de grille traverse sa boîte
        if any(yt - 10 <= base - sy(g) <= yt + 3 for g in (0, 5, 10, 15, 20, 25)):
            e.append('<rect x="%.1f" y="%.1f" width="36" height="13" fill="#ffffff"/>' % (x + bw / 2 - 18, yt - 10))
        e.append('<text x="%.1f" y="%.1f" font-size="12" font-weight="600" fill="%s" text-anchor="middle">%s</text>' % (x + bw / 2, base - sy(l + o) - 6, INK, nbp(tot[a])))
        e.append('<text x="%.1f" y="%.1f" font-size="11" fill="#ffffff" text-anchor="middle">%s</text>' % (x + bw / 2, base - sy(l) / 2 + 4, nbp(l)))
        # Valeur dans le segment orange : l'encre que cette couleur demande (pied_figure.encre_sur, 11/11/2026 : le blanc
        # n'y faisait que 3,2:1) ; le segment bleu, juste au-dessus dans le code, garde le blanc.
        e.append('<text x="%.1f" y="%.1f" font-size="11" fill="%s" text-anchor="middle">%s</text>' % (x + bw / 2, base - sy(l) - sy(o) / 2 + 4, pied_figure.encre_sur(ORANGE), nbp(round(o, 1))))
        e.append('<text x="%.1f" y="%d" font-size="11.5" fill="%s" text-anchor="middle">%s</text>' % (x + bw / 2, base + 16, INK2, a))
    yl = base + 40
    for k, (col, lib) in enumerate(((BLEU, "Erreurs lexicales (orthographe des mots)"), (ORANGE, "Autres erreurs (grammaire, ponctuation, oublis)"))):
        e.append('<rect x="%d" y="%d" width="12" height="12" fill="%s"/>' % (k * 300, yl - 10, col))
        e.append('<text x="%d" y="%d" font-size="11" fill="%s">%s</text>' % (k * 300 + 18, yl, INK2, esc(lib)))
    return pied(e, h + 2, t["source"], t["note"])


def fig_plaisir(c, A):
    t = FIG["plaisir"]
    pr = c["pr"]
    libs = {"Sixième": "Sixième", "Quatrième": "Quatrième", "Seconde générale et technologique": "Seconde générale et technol.",
            "Seconde professionnelle": "Seconde professionnelle", "CAP": "Première année de CAP"}
    x0, x1, top, pas = 200, 640, 44, 40
    sx = lambda v: (x1 - x0) * v / 60
    desc = "Barres, part des élèves qui déclarent ne pas lire pour leur plaisir en 2023 : " + " ; ".join(
        "%s %s %%" % (libs[k], nb(pr[k], 0)) for k in NIVEAUX_2023) + "."
    h = top + pas * len(NIVEAUX_2023) + 10
    e = tete("lan-p", t["titre"], desc, h + 52)
    for i, k in enumerate(NIVEAUX_2023):
        y = top + pas * i
        e.append('<text x="0" y="%d" font-size="11.5" fill="%s">%s</text>' % (y + 18, INK, esc(libs[k])))
        e.append('<rect x="%d" y="%d" width="%.1f" height="22" fill="%s"/>' % (x0, y + 4, sx(pr[k]), BLEU))
        e.append('<text x="%.1f" y="%d" font-size="12" font-weight="600" fill="%s">%s %%</text>' % (x0 + sx(pr[k]) + 8, y + 20, INK, nb(pr[k], 0)))
    return pied(e, h + 2, t["source"], t["note"], LICENCE_DONNEES)


# ------------------------------------------------------------------ figures mobiles (refonte du 10/10, arbitrage C5)
# Composées pour le téléphone, pas réduites : viewBox de WM unités, affiché vers 270 px à un écran de 390 px, donc
# aucune police sous FS_MIN unités (≈ 12 px affichés). Mêmes valeurs que la version détaillée (parite_mobile).
WM, FS_MIN = 300, 13.5
LICENCE_M = "Calcul Stéphane Lalut, CC BY 4.0 · stephane-lalut.com"  # l'URL de la page ne se coupe pas en 300 unités
LICENCE_DONNEES_M = "Données : DEPP ; graphique : Stéphane Lalut, CC BY 4.0 · stephane-lalut.com"


# Coupure des lignes : organe commun (03/11/2026, cinq copies locales ramenées à pied_figure.coupe ; l'une
# rejetait « ; CREDOC » en début de ligne).
coupe = pied_figure.coupe


def tete_m(fid, titre, desc, h):
    e = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" font-variant-numeric="tabular-nums" '
         'aria-labelledby="%s-t %s-d" font-family="%s">' % (WM, h, fid, fid, FONT),
         '<title id="%s-t">%s</title><desc id="%s-d">%s</desc>' % (fid, esc(titre), fid, esc(desc)),
         '<rect width="%d" height="%d" fill="#ffffff"/>' % (WM, h)]
    for k, ligne in enumerate(coupe(titre, 30)):
        e.append('<text x="0" y="%d" font-size="17" font-weight="600" fill="%s">%s</text>' % (20 + 22 * k, INK, esc(ligne)))
    return e, 20 + 22 * len(coupe(titre, 30))


def pied_m(e, y0, source, note, licence=LICENCE_M):
    """Renvoie (svg, hauteur) ; le pied se coupe en lignes courtes."""
    e.append('<line x1="0" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (y0, WM, y0, GRID))
    y = y0 + 4
    for tx, col in ((source, INK2), (note, INK2), (licence, MUTED)):
        for ligne in coupe(tx, 38):
            y += 17
            e.append('<text x="0" y="%.1f" font-size="%s" fill="%s">%s</text>' % (y, FS_MIN, col, esc(ligne)))
        y += 4
    e.append("</svg>")
    return e, y + 6


def finir_m(e, h_vraie):
    s = "\n".join(e)
    return re.sub(r'viewBox="0 0 %d \d+"' % WM, 'viewBox="0 0 %d %d"' % (WM, h_vraie), s, count=1).replace(
        '<rect width="%d" height="0"' % WM, '<rect width="%d" height="%d"' % (WM, h_vraie), 1)


def fig_dictee_m(c, A):
    t = FIG["dictee"]
    tot, lx = c["dic"]["total"], c["dic"]["lexicales"]
    ans = ("1987", "2007", "2015", "2021")
    sx = lambda v: 222 * v / 22.0
    desc = "Barres horizontales empilées, nombre moyen d'erreurs à la même dictée en CM2 : " + " ; ".join(
        "%s : %s erreurs lexicales et %s autres erreurs, %s au total" % (a, nbp(lx[a]), nbp(round(tot[a] - lx[a], 1)), nbp(tot[a])) for a in ans) + "."
    e, y = tete_m("lan-dm", t["titre"], desc, 0)
    y += 14
    for k, (col, lib) in enumerate(((BLEU, "Erreurs lexicales (orthographe des mots)"), (ORANGE, "Autres erreurs (grammaire, ponctuation, oublis)"))):
        for j, ligne in enumerate(coupe(lib, 32)):
            if j == 0:
                e.append('<rect x="0" y="%d" width="14" height="14" fill="%s"/>' % (y - 12, col))
            e.append('<text x="22" y="%d" font-size="%s" fill="%s">%s</text>' % (y, FS_MIN, INK2, esc(ligne)))
            y += 18
        y += 2
    y += 10
    for a in ans:
        l, o = lx[a], round(tot[a] - lx[a], 1)
        e.append('<text x="0" y="%d" font-size="15" font-weight="600" fill="%s">%s</text>' % (y + 4, INK, a))
        y += 12
        e.append('<rect x="0" y="%d" width="%.1f" height="26" fill="%s"/>' % (y, sx(l), BLEU))
        e.append('<rect x="%.1f" y="%d" width="%.1f" height="26" fill="%s"/>' % (sx(l), y, sx(o), ORANGE))
        e.append('<text x="%.1f" y="%d" font-size="16" font-weight="600" fill="%s">%s</text>' % (sx(l + o) + 6, y + 19, INK, nbp(tot[a])))
        y += 26 + 18
        e.append('<text x="0" y="%d" font-size="%s" fill="%s">lexicales %s · autres %s</text>' % (y, FS_MIN, INK2, nbp(l), nbp(o)))
        y += 22
    e, h = pied_m(e, y + 4, t["source"], t["note"])
    return finir_m(e, h)


def fig_plaisir_m(c, A):
    t = FIG["plaisir"]
    pr = c["pr"]
    libs = {"Sixième": "Sixième", "Quatrième": "Quatrième", "Seconde générale et technologique": "Seconde générale et technologique",
            "Seconde professionnelle": "Seconde professionnelle", "CAP": "Première année de CAP"}
    sx = lambda v: 240 * v / 60
    desc = "Barres, part des élèves qui déclarent ne pas lire pour leur plaisir en 2023 : " + " ; ".join(
        "%s %s %%" % (libs[k], nb(pr[k], 0)) for k in NIVEAUX_2023) + "."
    e, y = tete_m("lan-pm", t["titre"], desc, 0)
    y += 14
    for k in NIVEAUX_2023:
        e.append('<text x="0" y="%d" font-size="14.5" fill="%s">%s</text>' % (y + 4, INK, esc(libs[k])))
        y += 10
        e.append('<rect x="0" y="%d" width="%.1f" height="22" fill="%s"/>' % (y, sx(pr[k]), BLEU))
        e.append('<text x="%.1f" y="%d" font-size="16" font-weight="600" fill="%s">%s %%</text>' % (sx(pr[k]) + 6, y + 17, INK, nb(pr[k], 0)))
        y += 22 + 24
    e, h = pied_m(e, y, t["source"], t["note"], LICENCE_DONNEES_M)
    return finir_m(e, h)


def fig_chronologie_m(c, A):
    """Deux panneaux à axes propres : les mesures commencées avant le repère (axe 1985-2026), puis celles commencées depuis (axe calculé)."""
    t = FIG["chronologie"]
    L = lignes_chrono(c)
    mots = {(ORANGE, True): "recul significatif", (BLEU, True): "hausse significative", (GRIS, True): "sans évolution significative",
            (ORANGE, False): "recul, sans test publié", (BLEU, False): "hausse, sans test publié"}
    fin = max(v for _, _, seg in L for _, v, _, _ in seg)
    desc = "Frise en deux panneaux, mesures jusqu'au millésime %d, une ligne par mesure, sens de chaque intervalle ; repère : %s, plus de la moitié des 12-17 ans équipés d'un smartphone. " % (fin, A["smart_seuil"]) + " ; ".join(
        "%s (%s) : %s" % (lib, pop, ", ".join("%d-%d %s" % (u, v, mots[statut(sg, bs)]) for u, v, sg, bs in seg)) for lib, pop, seg in L) + ". " + t["note"].split("tirets : sans test. ", 1)[1]
    longues = [r for r in L if min(u for u, *_ in r[2]) < c["seuil"]]  # partage au repère (forme, 18/11/2026)
    recentes = [r for r in L if min(u for u, *_ in r[2]) >= c["seuil"]]
    a0_rec = int(min(c["seuil"], min(min(u for u, *_ in r[2]) for r in recentes))) - 1  # un an avant la première borne ou le repère
    e, y = tete_m("lan-cm", "Quand chaque mesure de la langue recule, progresse ou n'évolue pas significativement", desc, 0)
    y += 8
    for col, plein, lib in ((ORANGE, True, "recul significatif"), (GRIS, True, "sans évolution significative"),
                            (BLEU, True, "hausse significative"), (ORANGE, False, "tirets : sens observé, sans test publié")):
        y += 20
        if plein:
            e.append('<line x1="0" y1="%d" x2="24" y2="%d" stroke="%s" stroke-width="6"/>' % (y - 5, y - 5, col))  # trait des tracés
        else:  # 19/11/2026 : un tiret orange, un tiret bleu, chacun de la longueur des tirets tracés (7) : les deux sens sans test
            for xa, xb, cl in ((0, 7, ORANGE), (11, 18, BLEU)):
                e.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="4.5"/>' % (xa, y - 5, xb, y - 5, cl))
        e.append('<text x="32" y="%d" font-size="%s" fill="%s">%s</text>' % (y, FS_MIN, INK2, lib))
    y += 22  # 19/11/2026 : repère dans la légende, échantillon = trait vertical et fond de la frise
    e.append('<rect x="0" y="%d" width="24" height="20" fill="#f1efec"/>' % (y - 15))
    e.append('<line x1="0.7" y1="%d" x2="0.7" y2="%d" stroke="%s" stroke-width="1.4"/>' % (y - 15, y + 5, INK2))
    for k, ligne in enumerate(("%s : plus de la moitié des 12-17 ans" % A["smart_seuil"], "ont un smartphone (trait vertical)")):
        e.append('<text x="32" y="%d" font-size="%s" fill="%s">%s</text>' % (y + 18 * k, FS_MIN, INK2, ligne))
    y += 18
    for titre_p, rows, a0, a1, pas_ax, repere in (("Mesures commencées avant %s" % A["smart_seuil"], longues, 1985, 2026.5, 10, True),
                                                  ("Mesures commencées depuis %s" % A["smart_seuil"], recentes, a0_rec, 2026.5, 5, False)):
        y += 34
        e.append('<text x="0" y="%d" font-size="15.5" font-weight="600" fill="%s">%s</text>' % (y, INK, titre_p))
        y += 10
        x0, x1 = 6, WM - 6
        sx = lambda a, a0=a0, a1=a1: x0 + (x1 - x0) * (a - a0) / (a1 - a0)
        haut = 48 * len(rows) + 8
        xs = sx(c["seuil"])
        for i in range(len(rows)):  # repère 2013 dans la seule bande des barres : il ne barre aucun libellé
            yb = y + 48 * i + 36
            e.append('<rect x="%.1f" y="%d" width="%.1f" height="20" fill="#f1efec"/>' % (xs, yb - 10, x1 - xs))
            e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.4"/>' % (xs, yb - 10, xs, yb + 10, INK2))
        for i, (lib, pop, seg) in enumerate(rows):
            yl = y + 48 * i + 20
            e.append('<text x="0" y="%d" font-size="14" fill="%s">%s <tspan fill="%s">· %s</tspan></text>' % (yl, INK, esc(lib), MUTED, esc(pop)))
            yb = yl + 16
            for u, v, sg, bs in seg:
                col, plein = statut(sg, bs)
                e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="%s"%s/>'
                         % (sx(u), yb, sx(v), yb, col, "6" if plein else "4.5", "" if plein else ' stroke-dasharray="7 4"'))
            for a in sorted({u for u, *_ in seg} | {v for _, v, *_ in seg}):
                e.append('<circle cx="%.1f" cy="%d" r="3.6" fill="#ffffff" stroke="%s" stroke-width="1.5"/>' % (sx(a), yb, INK2))
        y += haut
        graduations = list(range(a0 + (pas_ax - a0 % pas_ax) % pas_ax, int(a1) + 1, pas_ax))
        # 26/11/2026 (contrôleur du rendu) : la dernière année tracée d'un panneau remplace la dernière graduation quand
        # aucun rond n'y tombe et qu'elle en est proche (panneau « depuis 2013 » : 2026 au lieu de 2025), alignée à droite.
        fin_p = max(v for _, _, seg in rows for _, v, _, _ in seg)
        bornes_p = {b for _, _, seg in rows for u, v, *_ in seg for b in (u, v)}
        fin_lue = fin_p not in graduations and graduations[-1] not in bornes_p and 0 < fin_p - graduations[-1] < pas_ax / 2
        if fin_lue:
            graduations[-1] = fin_p
        for a in graduations:
            if fin_lue and a == fin_p:
                e.append('<text x="%.1f" y="%d" font-size="%s" fill="%s" text-anchor="end">%d</text>' % (WM - 2, y + 18, FS_MIN, MUTED, a))
            else:
                e.append('<text x="%.1f" y="%d" font-size="%s" fill="%s" text-anchor="middle">%d</text>' % (sx(a), y + 18, FS_MIN, MUTED, a))
        y += 24
        # 19/11/2026 : le repère (arbitrage du 10/10, « dire ce que 2013 désigne ») est dit dans la légende, plus ici
    e, h = pied_m(e, y + 14, t["source"], t["note"])
    return finir_m(e, h)


def fig_ecarts_m(c, A):
    t = FIG["ecarts"]
    L = lignes_ecarts(c)
    v0, v1, x0, x1 = 220, 265, 34, WM - 34
    sx = lambda v: x0 + (x1 - x0) * (v - v0) / (v1 - v0)
    e, y = tete_m("lan-em", "Fin de collège : pas de baisse significative en moyenne, une baisse significative en éducation prioritaire", desc_ecarts(L), 0)
    y += 10
    for col, plein, lib in ((ORANGE, True, "baisse significative"), (GRIS, True, "sans évolution significative")):
        y += 20
        e.append('<line x1="0" y1="%d" x2="24" y2="%d" stroke="%s" stroke-width="5"/>' % (y - 5, y - 5, col))
        e.append('<text x="32" y="%d" font-size="%s" fill="%s">%s</text>' % (y, FS_MIN, INK2, lib))
    y += 20
    e.append('<text x="0" y="%d" font-size="%s" fill="%s">anneau : 2015</text>' % (y, FS_MIN, INK2))
    y += 18
    e.append('<text x="0" y="%d" font-size="%s" fill="%s">rond plein, valeur en gras : 2021</text>' % (y, FS_MIN, INK2))
    y += 14
    for i, (lib, a, b, sg) in enumerate(L):
        col = ORANGE if sg and b < a else GRIS
        y += 36  # un groupe = son libellé et son trait, serrés ; l'air va ENTRE les groupes
        e.append('<text x="0" y="%d" font-size="14.5" fill="%s"%s>%s</text>' % (y, INK, ' font-weight="600"' if i == 0 else "", esc(lib)))
        y += 18
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="6"/>' % (sx(a), y, sx(b), y, col))
        e.append('<circle cx="%.1f" cy="%d" r="5" fill="#ffffff" stroke="%s" stroke-width="1.6"/>' % (sx(a), y, INK2))
        e.append('<circle cx="%.1f" cy="%d" r="5.5" fill="%s"/>' % (sx(b), y, col))
        e.append('<circle cx="%.1f" cy="%d" r="5" fill="none" stroke="%s" stroke-width="1.6"/>' % (sx(a), y, INK2))
        gauche, droite = (b, a) if b < a else (a, b)
        gras_g, gras_d = (' font-weight="600"', "") if b < a else ("", ' font-weight="600"')  # 2021 en gras
        e.append('<text x="%.1f" y="%d" font-size="%s" fill="%s" text-anchor="end"%s>%s</text>' % (sx(gauche) - 11, y + 5, FS_MIN, INK2, gras_g, nb(gauche)))
        e.append('<text x="%.1f" y="%d" font-size="%s" fill="%s"%s>%s</text>' % (sx(droite) + 11, y + 5, FS_MIN, INK2, gras_d, nb(droite)))
    e, h = pied_m(e, y + 22, t["source"], t["note"], LICENCE_DONNEES_M)
    return finir_m(e, h)


def parite_mobile(figs):
    """Les figures mobiles portent les mêmes valeurs et les mêmes intervalles que la version détaillée (R5 : comparaison
    sur les SORTIES, pas sur les fonctions qui les écrivent)."""
    for fid in ("chronologie", "dictee", "plaisir", "ecarts"):
        d, m = figs["langue-%s.svg" % fid], figs["langue-%s-m.svg" % fid]
        desc = lambda s: html.unescape(re.search(r"<desc[^>]*>(.*?)</desc>", s).group(1))
        corps = lambda s: desc(s).split("smartphone. ", 1)[1] if fid == "chronologie" else desc(s).split(" : ", 1)[1]
        nums = lambda s: sorted(re.findall(r"\d+(?:,\d+)?", corps(s)))
        if nums(d) != nums(m):
            fail("parite mobile : %s -- valeurs differentes entre version detaillee et mobile" % fid)
        tailles = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', m)]
        if min(tailles) < FS_MIN:
            fail("parite mobile : %s -- police %.1f sous le minimum %.1f" % (fid, min(tailles), FS_MIN))
        if not re.search(r'viewBox="0 0 %d \d+"' % WM, m):
            fail("parite mobile : %s -- viewBox inattendu" % fid)


def fiches(figs):
    out = []
    for fid in ("chronologie", "dictee", "plaisir", "ecarts"):
        svg = figs["langue-%s.svg" % fid]
        titre = html.unescape(re.search(r"<title[^>]*>(.*?)</title>", svg).group(1))
        cart = [pied_figure.lire(svg, "pied-source"), pied_figure.lire(svg, "pied-note")]
        out.append(dict(id=fid, fichier="langue-" + fid, titre=titre, montre=FIG[fid]["montre"], source=cart[0], precaution=cart[1]))
    return {"fr": out}


def csv_texte(c):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["tableau", "variable", "cle", "valeur", "unite"])
    X = c["X"]
    for k in ("total", "lexicales", "ecart_type", "deux_erreurs_ou_moins", "vingt_cinq_ou_plus"):
        for a, v in sorted(X["dictee"][k].items()):
            w.writerow(["depp_dictee_cm2", k, a, v, "erreurs (moyenne)" if k in ("total", "lexicales") else
                        "erreurs (ecart-type, NI 22.37 tableau 1)" if k == "ecart_type" else "% des eleves"])
    for k in ("lexicales", "grammaticales", "ponctuation", "autres"):
        for a, v in sorted(X["dictee_types_1987_2007"][k].items()):
            w.writerow(["depp_dictee_cm2_types_ni08_38", k, a, v, "erreurs (moyenne)"])
    for a, v in sorted(X["cedre_college_textes"]["ecart_hors_ep_ep_points"].items()):
        w.writerow(["depp_cedre_fin_college", "ecart public hors EP - EP (texte de la DEPP)", a, v, "points ; evolution sans test publie"])
    for a, v in sorted(X["lecture_cm2"]["score"].items()):
        w.writerow(["depp_lecture_cm2_epreuves_1987", "score", a, v, "ecart-type de 1987"])
    for a, v in sorted(X["cedre_ecole"]["score"].items()):
        w.writerow(["depp_cedre_fin_ecole", "score", a, v, "points (250 en 2003)" + (" ; evolution significative" if X["cedre_ecole"]["significatif"][a] else "")])
    for g_, s in X["cedre_college"]["groupes"].items():
        for a, v in sorted(s.items()):
            w.writerow(["depp_cedre_fin_college", g_, a, v, "points (250 en 2015)" + (" ; evolution significative" if X["cedre_college"]["groupes_significatif"][g_][a] else "")])
    for a, v in sorted(X["cedre_college"]["score"].items()):
        w.writerow(["depp_cedre_fin_college", "ensemble", a, v, "points (250 en 2015)"])
    for a, v in sorted(X["sixieme"]["score_francais"].items()):
        w.writerow(["depp_sixieme_francais", "score", a, v, "points (250 en 2017)"])
    for g_, s in X["sixieme"]["satisfaisant_par_domaine_2025"].items():
        for d, v in s.items():
            w.writerow(["depp_sixieme_2025_maitrise_satisfaisante", g_ + " / " + d, "2025", v, "% des eleves"])
    for voie, s in X["seconde_francais"].items():
        for a, v in sorted(s.items()):
            w.writerow(["depp_test_seconde_francais", voie, a, v, "points (250 en 2019)"])
    for a, v in sorted(X["pirls"].items()):
        w.writerow(["iea_pirls_france_cm1", "score", a, v["score"], "points PIRLS"])
    for a, v in sorted(X["pisa_lecture"]["score"].items()):
        w.writerow(["ocde_pisa_lecture_france", "score", a, round(v, 2), "points PISA (erreur type %s)" % round(X["pisa_lecture"]["et"][a], 2)])
    for k, v in X["ocde_lecture_loisir"]["heures_semaine"].items():
        w.writerow(["ocde_temps_lecture_plaisir_france", k, "", round(v, 3), "heures par semaine"])
    for k, v in X["ocde_lecture_loisir"]["joyread"].items():
        w.writerow(["ocde_indice_plaisir_de_lire_france", k, "", round(v, 4), "indice (OCDE = 0 en 2009)"])
    for k, v in X["ocde_lecture_loisir"]["lit_seulement_si_oblige"].items():
        w.writerow(["ocde_lit_seulement_si_oblige_france", k, "", round(v, 2), "% des eleves"])
    for k, s in X["culture"].items():
        if isinstance(s, dict):
            for pop, v in s.items():
                for a, x in sorted(v.items()):
                    w.writerow(["culture_pratiques_culturelles", k + " / " + pop, a, x, "% (enquetes 1988-2018, hors bandes dessinees ; serie du DEPS, 2020)"])
    for a, v in sorted(X["smartphone_12_17"].items()):
        w.writerow(["credoc_smartphone_12_17_ans", "equipes", a, v, "%"])
    for k, v in X["pratiques_2023_ne_lit_pas_pour_plaisir"].items():
        w.writerow(["depp_2023_ne_lit_pas_pour_son_plaisir", k, "2023", round(v, 2), "% des eleves"])
    for q, lib in ((Q5, "jours_de_classe"), (Q6, "week_end")):
        r = X["t7"]["questions"][q]
        for an in ("2022", "2025"):
            a = r["a"][an]
            w.writerow(["pisa_numerique_loisir_" + lib, "non_reponse", an, round(a["non_reponse"][0], 2), "% des eleves (calcul)"])
            for t_, v in a["tranches"].items():
                w.writerow(["pisa_numerique_loisir_" + lib, t_ + " / part", an, round(v["part"][0], 2), "% des repondants (calcul)"])
                w.writerow(["pisa_numerique_loisir_" + lib, t_ + " / lecture", an, round(v["lecture"][0], 2), "points PISA (calcul)"])
    cx = X["complement"]  # extrait complémentaire (reprise du 16-17/11/2026)
    vp = cx["vocabulaire_primaire"]
    w.writerow(["depp_reperes_cp_comprendre_des_mots_a_l_oral", "evolution du taux de maitrise", "2019-2025", vp["cp_comprendre_mots_oral_points_2019_2025"], "points (NI 26.18 ; evaluation exhaustive, sans test)"])
    w.writerow(["depp_reperes_cm1_trouver_des_synonymes", "evolution du taux de maitrise", "2023-2025", vp["cm1_synonymes_points_2023_2025"], "points (NI 26.18 ; evaluation exhaustive, sans test)"])
    # Millésime 2026 des évaluations nationales (lot corrections-radar-2411, 25/11/2026)
    ev = cx["evaluations_nationales_2026"]
    q4, se, s6, rp = ev["quatrieme"], ev["seconde"], ev["sixieme"], ev["reperes"]
    for a, v in sorted(q4["score_francais"].items()):
        w.writerow(["depp_quatrieme_francais", "score", a, v, "points (250 en 2023 par construction ; DT 2025-E14 et 2026-E26 ; evaluation exhaustive, sans test)"])
    for a, v in sorted(q4["lexique_satisfaisant"].items()):
        w.writerow(["depp_quatrieme_lexique", "maitrise satisfaisante (test specifique de 15 questions)", a, v, "% des eleves (DT 2025-E14 et 2026-E26 ; sans test)"])
    w.writerow(["depp_sixieme_francais", "score", "2026", s6["score_francais"]["2026"], "points (250 en 2017 ; DT 2026-E24)"])
    for d, v in s6["satisfaisant_par_domaine_2026_ensemble"].items():
        w.writerow(["depp_sixieme_2026_maitrise_satisfaisante", "Ensemble / " + d, "2026", v, "% des eleves (DT 2026-E24)"])
    for g_, v in s6["lexique_satisfaisant_2026"].items():
        if g_ != "Ensemble":
            w.writerow(["depp_sixieme_2026_maitrise_satisfaisante", g_ + " / Lexique", "2026", v, "% des eleves (DT 2026-E24, tableau 19 ; groupes d'IPS : 20 % des colleges chacun)"])
    for a, v in sorted(se["deux_voies"].items()):
        w.writerow(["depp_test_seconde_francais", "deux voies", a, v, "points (250 en 2019 ; DT 2026-E27)"])
    w.writerow(["depp_test_seconde_francais", "GT", "2026", se["GT_2026"], "points (250 en 2019 ; DT 2026-E27)"])
    w.writerow(["depp_test_seconde_francais", "Pro", "2026", se["Pro"]["2026"], "points (250 en 2019 ; DT 2026-E27)"])
    for voie, k in (("GT (domaine lexique)", "lexique_GT"), ("Pro (test specifique, depuis 2025)", "lexique_Pro_test_specifique_depuis_2025")):
        for a, v in sorted(se[k].items()):
            w.writerow(["depp_seconde_lexique", voie + " / maitrise satisfaisante", a, v, "% des eleves (DT 2026-E27 ; sans test)"])
    w.writerow(["depp_reperes_cp_comprendre_des_mots_entendus", "evolution du taux de maitrise", "2019-2026", rp["cp_comprendre_mots_entendus_points_2019_2026"], "points (DT 2026-E19 ; libelle 2025 : comprendre des mots a l'oral ; sans test)"])
    w.writerow(["depp_reperes_cm1_trouver_des_synonymes", "evolution du taux de maitrise", "2023-2026", rp["cm1_synonymes_points_2023_2026"], "points (DT 2026-E22 ; sans test)"])
    w.writerow(["depp_reperes_cm1_trouver_des_mots_de_la_meme_famille", "evolution du taux de maitrise", "2023-2026", rp["cm1_meme_famille_points_2023_2026"], "points (DT 2026-E22 ; sans test)"])
    for a, v in sorted(rp["cm2_synonymes_famille_satisfaisant"].items()):
        w.writerow(["depp_reperes_cm2_synonymes_et_mots_de_la_meme_famille", "maitrise satisfaisante (debut de CM2)", a, v, "% des eleves (2024 : RERS 2025, fiche 5.10 ; 2025 et 2026 : DT 2026-E23 ; sans test)"])
    w.writerow(["depp_reperes_cm2_synonymes_et_mots_de_la_meme_famille", "evolution publiee", "2025-2026", rp["cm2_variation_publiee_2025_2026"], "points (DT 2026-E23, p. 29 ; l'annexe I donne -1,1 par arrondis)"])
    w.writerow(["depp_reperes_cm2_synonymes_et_mots_de_la_meme_famille", "evolution sans l'academie de Toulouse", "2025-2026", rp["cm2_variation_sans_toulouse_2025_2026"], "points (DT 2026-E23, annexe I)"])
    for niv, v in zip(("sixieme", "quatrieme", "seconde GT", "seconde Pro"), participations({"X": X, "six": X["sixieme"]})):
        w.writerow(["depp_evaluations_2026_participation", niv + " / francais", "2026", v, "% des eleves (hors academie de Toulouse, absente en 2026)"])
    for grp, lib in (("a_l_heure", "eleves a l'heure"), ("en_retard", "eleves en retard")):
        s_ = cx["cedre_college_age"][grp]
        for a in ("2015", "2021"):
            w.writerow(["depp_cedre_fin_college", lib + " / part", a, s_["part"][a], "% des eleves (NI 22.29, figure 3)"])
            w.writerow(["depp_cedre_fin_college", lib + " / score", a, s_["score"][a], "points (250 en 2015)" + (" ; evolution significative" if a == "2021" and s_["significatif_2021"] else "")])
    for a, v in sorted(cx["cedre_college_indice_social"]["ecart_premier_quatrieme_quart_points"].items()):
        w.writerow(["depp_cedre_fin_college", "ecart 4e quart - 1er quart d'indice social des colleges (texte de la DEPP)", a, v, "points ; baisses non significatives dans chaque quart (NI 22.29)"])
    for k, v in cx["ocde_indice_plaisir_2000_2009"].items():
        if isinstance(v, dict):
            w.writerow(["ocde_indice_plaisir_de_lire_france", "evolution 2000-2009 / " + k, "2000-2009", v["dif"], "indice (erreur type %s ; PISA 2018 vol. II, tab. II.B1.8.5)" % v["se"]])
    on = cx["ocde_numerique_loisir"]
    for lib in ("avant_apres_ecole", "week_end"):
        for t_, p, d_, e in zip(on["tranches"], on[lib]["p2022"], on[lib]["dif"], on[lib]["se"]):
            w.writerow(["ocde_numerique_loisir_" + lib, t_ + " / part", "2022", p, "% des repondants (OCDE, tab. I.B1.4.29)"])
            w.writerow(["ocde_numerique_loisir_" + lib, t_ + " / evolution", "2022-2025", d_, "points de %% (erreur type %s ; OCDE, tab. I.B1.4.29)" % e])
    pc = cx["pirls_2001_2006_2011"]
    w.writerow(["iea_pirls_france_cm1", "ecarts 2001-2006-2011", "2001-2011", "non significatifs", "test publie par la DEPP (NI 12.21)"])
    w.writerow(["depp_pisa_2006_lecture", "comparaison 2000-2006", "2000-2006", "baisse importante", "qualification de la DEPP (NI 08.08 ; lecture domaine mineur)"])
    tx = X["textes_offerts"]
    w.writerow(["emmanuelle_manuels_recenses", "disciplines saisies", tx["releve_le"], len(tx["emmanuelle"]["disciplines_saisies"]),
                "disciplines (" + ", ".join(tx["emmanuelle"]["disciplines_saisies"]) + ") ; francais : saisie en cours"])
    w.writerow(["emmanuelle_manuels_recenses", "notices de la base", tx["releve_le"], tx["emmanuelle"]["notices_base"], "notices"])
    for k, v in tx["temoins_bnf"].items():
        w.writerow(["bnf_rappel_cadre_par_titre", k + " / notices au catalogue (" + v["periode"] + ")", tx["releve_le"], v["catalogue"], "notices"])
        w.writerow(["bnf_rappel_cadre_par_titre", k + " / retrouvees par titre lecture + niveau (" + v["periode"] + ")", tx["releve_le"], v["r1"], "notices"])
    for d in (0.5, 1.0):
        w.writerow(["precision_comparaison_de_periodes", "ouvrages par periode pour un ecart de %s ecart-type" % nb(d), "", effectif(d),
                    "ouvrages (bilateral 5 %, puissance 80 %)"])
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
    log("Dictee CM2 : %s -> %s erreurs (lexicales %s -> %s) ; PISA lecture 2012-2025 : -%s ; seuil smartphone %s"
        % (A["tot87"], A["tot21"], A["lex87"], A["lex21"], A["pisa_v12"], A["smart_seuil"]))
    import cairosvg
    figs = {"langue-chronologie.svg": fig_chronologie(c, A), "langue-dictee.svg": fig_dictee(c, A), "langue-plaisir.svg": fig_plaisir(c, A),
            "langue-chronologie-m.svg": fig_chronologie_m(c, A), "langue-dictee-m.svg": fig_dictee_m(c, A), "langue-plaisir-m.svg": fig_plaisir_m(c, A),
            "langue-ecarts.svg": fig_ecarts(c, A), "langue-ecarts-m.svg": fig_ecarts_m(c, A)}
    parite_mobile(figs)
    ecarts = pied_figure.controler_page((ROOT / "content" / "les-eleves-maitrisent-ils-moins-bien-la-langue-francaise" / "_index.md").read_text(encoding="utf-8"), figs)
    if ecarts:
        fail("page : " + " ; ".join(ecarts))
    if check:  # 19/11/2026 : après la parité téléphone et les hauteurs déclarées par la page
        log("--check : %d gardes passees (%d cles d'affichage), parite et hauteurs de la page controlees, rien ecrit." % (n, len(A)))
        return 0
    X = c["X"]
    payload = {"meta": {"page": "https://" + PAGE_URL, "licence": "CC BY 4.0",
                        "champ": "France ; élèves de CP, CM1, CM2, sixième, quatrième, troisième, seconde ; jeunes de 15 ans (PISA) ; 15-24 ans (enquêtes Pratiques culturelles)",
                        "source_calcul": "calcul de l'auteur (protocole écrit avant calcul) ; extrait figé scripts/sources_langue_eleves/ (SHA256SUMS)"},
               **{k: v for k, v in X.items() if k not in ("releve_le",)},
               "affichage": A}
    if OUT_DATA.exists():
        try:
            prev = json.loads(OUT_DATA.read_text(encoding="utf-8"))
            same = {k: v for k, v in prev.items() if k not in ("releve_le", "_licence")} == json.loads(json.dumps(payload, ensure_ascii=False))
            if same and all((OUT_IMG / f).exists() and (OUT_IMG / f).read_text(encoding="utf-8") == s for f, s in figs.items()) \
                    and OUT_CSV.exists() and OUT_CSV.read_text(encoding="utf-8-sig") == csv_texte(c) \
                    and OUT_FIGURES.exists() \
                    and OUT_FIGURES.read_text(encoding="utf-8") == json.dumps(fiches(figs), ensure_ascii=False, indent=1) + "\n":
                # (10/10/2026) les fiches « Réutiliser » entrent dans la comparaison : sans elles, une légende corrigée
                # n'était jamais réécrite, et le script disait « rien écrit » sur une sortie périmée.
                log("Donnees et figures identiques : rien ecrit (releve_le conserve : %s)." % prev["releve_le"])
                return 0
        except (ValueError, KeyError):
            pass
    payload = {"releve_le": c["releve"],
               "_licence": "CC BY 4.0 — calcul Stéphane Lalut ; sources DEPP, OCDE (PISA), IEA (PIRLS), ministère de la Culture, CREDOC", **payload}
    txt = json.dumps(payload, ensure_ascii=False, indent=1)
    OUT_DATA.write_text(txt, encoding="utf-8")
    OUT_STATIC.write_text(txt, encoding="utf-8")
    OUT_CSV.write_text(csv_texte(c), encoding="utf-8-sig", newline="\n")
    for f, s in figs.items():
        (OUT_IMG / f).write_text(s, encoding="utf-8")
        cairosvg.svg2png(url=str(OUT_IMG / f), write_to=str(OUT_IMG / f.replace(".svg", ".png")),
                         output_width=900 if f.endswith("-m.svg") else 1440, background_color="white")
    OUT_FIGURES.write_text(json.dumps(fiches(figs), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    log("Ecrit : data/ et static/langue_eleves.json, static/langue_eleves.csv, data/figures_langue.json, %d figures SVG + PNG" % len(figs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
