#!/usr/bin/env python3
"""Volet « Appliquer » du dossier Promesses : une loi votée, les mesures qu'elle appelle, et les taux publiés.

Protocole : D:/PRO/06_PROMOTION/RECHERCHE_DOSSIER_PROMESSES_2026-10-05/FICHES_PREUVE.md, volet 3 (v2, gelée au commit
dfd0ec9 ; arbitrage PRO-20261005-164029). Test décisif du 06/10/2026 : test_decisif/appliquer/VERDICT.md (registre de
concordance loi par loi, 17 mutations) ; recalcul indépendant des comptes du baromètre par un second code, concordant.
  E1 — lois sans mesure réglementaire d'application, sessions 2017-2018 à 2024-2025, bornes [D/N ; (D+U)/N] ;
       « moins de la moitié » seulement si 2(D+U) < N dans CHAQUE session (sinon : valeurs par session).
  E2 — état des mesures au jour du relevé (repli : le baromètre ne publie que l'état courant).
  E3 — définitions avant taux : Sénat et Gouvernement, même session ; série longue du Sénat par segments.
Phase B de la refonte (12/10/2026 ; arbitrages APPLIQUER/ARBITRAGE_CE_APPLIQUER_PHASE_A.md et
ARBITRAGE_CE_RELECTURE_JURIDIQUE_PROMESSES_2026-10-12.md, section « Appliquer ») : compte PAR LOI en quatre statuts ; filtre
des « sans objet » portant un acte restreint à une référence en tête, témoin des écartés à motif nommé ; tri des
observations « sans objet » par règles écrites, cas ambigus « indéterminés » ; chaîne juridique complète (Constitution
art. 10, 13, 21, 22, 61 ; code civil art. 1er, al. 1 à 3) ; décisions du Conseil d'État sur le délai raisonnable ; bilan du
SGG relu dans la page rendue archivée ; série du Sénat : « + 4 points » et les deux valeurs de 2019-2020 citées.

Sources (scripts/sources_appliquer/) : extraits bruts du baromètre de l'application des lois (Assemblée nationale,
LexImpact ; données DILA), constitués par extraire_sources.py ; texte des pages citées des rapports du Sénat, avec
l'empreinte de chaque document ; registre de concordance ; articles de la Constitution et du code civil (Légifrance, API
PISTE) ; relevé de la page rendue du bilan du SGG au 30/06/2026 (Légifrance refuse les scripts : page lue dans Chrome le
05/11/2026, lignes recopiées et vérifiées par l'empreinte que le navigateur a calculée sur le texte rendu) ; quatre
décisions du Conseil d'État (ArianeWeb, pages publiques, 12/10/2026). Le générateur ne lit rien en direct.

Gardes (toutes ARRÊTENT, rien n'est écrit) :
  A1  Constitution (art. 10, 13, 21, 22, 61) et code civil, art. 1er : en vigueur, chaque citation retrouvée mot pour mot
      (FR Légifrance, EN traduction du Conseil constitutionnel) ; la paraphrase de l'art. 61, al. 1 (lois organiques) et
      celle de l'al. 1 du code civil adossées à leur texte ;
  A2  champ : lois de l'extrait = lois retenues + conventions écartées, par session ; registre = champ, loi par loi ;
  A3  « directe » du baromètre recalculée = registre ; effectifs du Sénat = effectifs annoncés par ses annexes (2017-2024)
      et par ses commissions (2024-2025, dont la somme = « 22 d'entre elles », p. 45) ;
  A4  « sous la moitié quelle que soit la source » : vrai dans toutes les sessions sauf une, où le baromètre seul dépasse ;
  A5  mesures : N = P + A + S + U par session ; cohérence avec le fichier des lois du même producteur, loi par loi ;
      A5 bis : « sans objet » commençant par un acte = référence d'acte retenue + écartés à MOTIF NOMMÉ (un écarté sans
      motif arrête) ; tri des observations : entré = classé + indéterminé, une observation qui relève de deux règles est
      indéterminée ; (13/12/2026, application des relectures) chaque écarté « Décret non pris » est classé « mesure non
      prise » par le tri (la page dit qu'ils figurent parmi les observations qui disent qu'un décret n'a pas été pris) ;
  A6  cas témoin 2025-138 : « sans objet » au baromètre avec un arrêté, loi classée « sans mesure à prendre », mesure en
      attente au SGG ;
  A7  citations des rapports du Sénat, du bilan du SGG (empreinte du relevé = empreinte calculée par le navigateur) et
      valeurs de série retrouvées mot pour mot ; totaux du SGG : mesures = reçues + en attente, taux recalculé = publié ;
      A7 bis : tout nombre d'une traduction figure dans l'original ;
  A8  statut des lois : chaque loi du champ dans un et un seul des quatre statuts, définis séparément ; somme = champ ;
      témoin du Sénat 2024-2025 : même nombre de lois (56) dans les deux sources ;
  A9  « + 4 points » de 2024-2025 = 66 − 62 (taux 2023-2024 hors mesures différées), et 62 ≠ 59 ;
  A10 décisions du Conseil d'État : empreinte du fichier archivé, chaque citation retrouvée mot pour mot ; la formule du
      délai raisonnable présente dans les trois décisions où la page la dit ; (13/12/2026) « [sic] » ajouté à l'affichage
      seulement, après un fragment présent UNE fois dans la citation brute (« deux cent euros », graphie de la décision
      n° 471646), la citation brute restant celle que la garde retrouve ;
  A12 (refaite le 13/12/2026, lot promesses-d, relecture _R1b P1-1) série du Sénat : exactement six définitions, chacune
      sur des sessions contiguës, FR et EN ; segment de lecture (5) de 2015-2016 à 2023-2024 ; « monte jusqu'à » : hausse
      stricte jusqu'au maximum ; maximum unique, en 2017-2018 ; dernière valeur sous le maximum ; « pas ininterrompue » :
      UNE seule hausse après le maximum (aucune ou deux : arrêt, phrase à réécrire). Ne vérifie pas la définition elle-même
      (elle tient aux citations des pages r13-623 p. 31, r14-495 p. 14, r15-650 p. 15, r16-677 p. 16, r17-510 p. 20,
      gardées par A7) ;
  A2-2526 bloc hors champ de la session 2025-2026 (extrait séparé) : mêmes règles que le champ (dates de la session,
      « hors conventions » dans les deux sens, cohérence loi par loi lois/mesures, un seul statut par loi) ; « moins de
      six mois de recul » : âge de la loi au relevé < SIX_MOIS jours. Ne vérifie rien contre le Sénat (pas de registre) ;
  A3 bis lois « sans mesure à prendre » : sans aucune mesure inscrite + mesures toutes « sans objet » = toutes ;
  E4 (13/12/2026, lot promesses-d, protocole RAPPORTS/PROTOCOLE_E4_DELAI_APPLIQUER.md) : délai de parution des mesures,
      lu dans la colonne « Délai d'application (en jours) » que le producteur publie pour chaque mesure appliquée (de la
      loi au référencement de l'acte dans l'échéancier) ; part = D6 / (P + U + A), dénominateur du producteur (décision de
      la session du 13/12/2026, contrôle des figures P1-1 : les U, appliquées sans acte ni délai, comptent au dénominateur
      comme chez le producteur, jamais dans une tranche de délai).
  E4a chaque mesure P (appliquée avec acte) porte un délai entier ≥ 0 ; par session, délais lus = P ; aucune mesure U
      (appliquée sans acte) ne porte de délai, si bien que les U du champ sont les « appliquées sans délai » du témoin.
      Ne vérifie pas que le délai est juste (valeur du producteur) ;
  E4b témoin du producteur : le fichier complet (2002-2026, tous états) résumé par extraire_sources.py
      (barometre_temoin_producteur.json) est celui de l'extrait (même empreinte, même nombre de lignes) et du relevé
      (même date) ; la page de statistiques archivée (empreinte) contient « 14 569 mesures », « 30 % » et « 8 mois et 18
      jours » ; NOS règles (SIX_MOIS, ETATS_DEN, médiane), rejouées sur l'histogramme des délais du fichier complet,
      retrouvent le compte de l'extracteur, puis les nombres du producteur : appliquées avec délai + appliquées sans
      délai (U) + en attente = 14 569 (un dénominateur sans les U ou avec les « sans objet » arrête), appliquées
      et non appliquées publiées, round(100 × D6 / 14 569) = 30, médiane à ±5 j de 8 mois et 18 jours (261,5 j, mois de
      30,4375 j). Ne vérifie pas la convention 182 contre 183 (le témoin tient aux deux : convention dite), ni le champ
      de la page (il ne porte que sur le fichier complet) ;
  E4c « dans <k> sessions sur <n>, moins de la moitié […] ; seule exception, <session> » : exactement UNE session où
      2·D6 ≥ P + U + A. Ne dit rien de l'écart à la moitié ;
  E4d « environ une sur trois » (total) : 0,30 ≤ D6 / (P + U + A) ≤ 0,36 ;
  E4e « la moitié des mesures prises ont attendu plus de <m> mois » : m = partie entière de la médiane / 30,4375, de 1 à
      16 (en lettres), médiane > m mois et, compté directement, au moins la moitié des délais > m mois ;
  E4f circulaire du 27/12/2022 archivée (empreinte) : les deux citations de la page (six mois ; entrée en vigueur
      différée) retrouvées mot pour mot. Ne vérifie pas que la circulaire est toujours en vigueur ;
  E4g délai moyen publié par le Sénat (protocole E4, « Confrontation au Sénat ») : pour chaque session, le texte du délai
      (« <m> mois et <j> jours ») et la session figurent ensemble dans un fragment de sa citation (citation gardée par A7) ;
      notre moyenne est calculée sur les délais entiers des mesures P de la session (au moins un). AUCUNE garde d'égalité :
      le Sénat compte les arrêtés, calcule ce délai sur les mesures prévues par la loi (notes des rapports n° 710 et
      n° 802) et arrête ses comptes au 31 mars suivant la session (le protocole supposait aussi qu'il excluait différées et
      éventuelles de ce délai : aucune pièce lue ne le dit, la page ne l'écrit plus) ;
  E4j moyenne du baromètre plus longue que le délai du Sénat, pour chaque session, même en mois de 31 jours (la page le dit ;
      mutation : délais de 2024-2025 au-delà de 190 j ramenés à 190 j).
  E4h sensibilité du seuil : à SIX_MOIS + REFERENCEMENT_J jours (six mois et la semaine de référencement de l'acte,
      méthode du producteur), la part à six mois du total change de moins de 5 points (ordre de grandeur inchangé). Ne
      dit rien session par session (valeurs publiées dans calcul.delais) ;
  E4i (13/12/2026, lettre R29) « que l'échéancier ne donne que pour <x> des <y> mesures parues » : x = mesures P dont
      l'échéancier porte une date prévue, y = P ; « ne … que » : 2x < y. Ne dit rien des mesures en attente (A_sans_date) ;
  Figures : version téléphone à parité avec la version détaillée (pied_figure.parite).
Autotest de mutation à chaque exécution (une mutation par garde, chacune doit arrêter sur SA garde).

Bilingue (06/10/2026) : un calcul, deux blocs (affichage, affichage_en) aux mêmes clés, deux jeux de tableaux, des figures
-en au même dessin ; la Constitution se cite en anglais dans la traduction du Conseil constitutionnel (garde A1) ; les
autres textes français en français, suivis de notre traduction (clés *_tr), dont chaque nombre doit figurer dans
l'original (garde A7 bis). Nombres et lettres : scripts/langue_generee.py (adopté le 12/10/2026 ; écart de sortie : le
séparateur des milliers passe de l'espace fine insécable à l'espace insécable du module, « 5 398 »).

Écrit : data/promesses_appliquer.json (+ static/), static/promesses_appliquer.csv, data/figures_appliquer.json,
static/img/appliquer-{statut,mesures,lois,serie,delai}[-en][-m].svg/.png. Rien n'est écrit à données identiques ;
--check calcule tout, figures comprises, et n'écrit rien.
"""
from __future__ import annotations

import collections
import copy
import csv
import hashlib
import html
import io
import json
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "sources_promesses_en"))
sys.path.insert(0, str(ROOT / "scripts"))
import constitution_en as cen  # noqa: E402
import langue_generee as lg  # noqa: E402
import pied_figure as pf  # noqa: E402

SRC = ROOT / "scripts" / "sources_appliquer"
PAGE_URL = "stephane-lalut.com/une-loi-votee-s-applique-t-elle-tout-de-suite/"
PAGE_URL_EN = "stephane-lalut.com/en/does-a-law-apply-as-soon-as-it-is-passed/"
OUT_DATA = ROOT / "data" / "promesses_appliquer.json"
OUT_STATIC = ROOT / "static" / "promesses_appliquer.json"
OUT_CSV = ROOT / "static" / "promesses_appliquer.csv"
OUT_FIGURES = ROOT / "data" / "figures_appliquer.json"
OUT_IMG = ROOT / "static" / "img"
CCIV = "legifrance_cc0765ea833ba2ee7901764e2b924cd6bebc1122f1273afe63316f12a6604f33.json"
# Du vote à l'entrée en vigueur (contre-expertise PRO-20261006-142218, P8) : promulgation (art. 10), suspendue par la
# saisine du Conseil constitutionnel (art. 61). Qui prend les mesures (arbitrage du 12/10/2026) : art. 21, 13 et 22.
CONST = {"art10": "legifrance_09785484a231a183e5290643bbb832eeab7a232b4102ab55206f6b4cfcb2a5bb.json",
         "art61": "legifrance_c14abed78a1e9932d2cf37f84e6366e03847a41174d17466b5f83b4a0a3d299c.json",
         "art21_exec": "legifrance_ec04bca269f2bb1d8d41a22541853096f4a2eef7091b31f154e05f8158502a28.json",
         "art13": "legifrance_48d68737de9c34143c355de92838a0155262914c3a30096cd639a481a095f95a.json",
         "art22": "legifrance_5df36cc8f355cedc1593866297e49997e9361af8053855a4ecc4c3e0a13ff496.json"}
# Activité d'EMC (/enseignants/emc/, avis entrant du 07/10/2026) : le contrôle de l'art. 61 se distingue selon le texte,
# facultatif pour une loi votée (al. 2), obligatoire pour une proposition de l'art. 11 (al. 1). Même pièce archivée.
CONST["art61_saisine"] = CONST["art61_rip"] = CONST["art61"]
CONST["art10_al2"] = CONST["art10"]
CONST["art21_regl"] = CONST["art21_exec"]
CIT_CONST = {"art10": "Le Président de la République promulgue les lois dans les quinze jours qui suivent la transmission au Gouvernement de la loi définitivement adoptée.",
             "art10_al2": "Il peut, avant l'expiration de ce délai, demander au Parlement une nouvelle délibération de la loi ou de certains de ses articles. Cette nouvelle délibération ne peut être refusée.",
             "art61": "la saisine du Conseil constitutionnel suspend le délai de promulgation.",
             "art61_saisine": "les lois peuvent être déférées au Conseil constitutionnel, avant leur promulgation, par le Président de la République, le Premier ministre, le Président de l'Assemblée nationale, le Président du Sénat ou soixante députés ou soixante sénateurs.",
             "art61_rip": "les propositions de loi mentionnées à l'article 11 avant qu'elles ne soient soumises au référendum",
             "art21_exec": "Il assure l'exécution des lois.",
             "art21_regl": "il exerce le pouvoir réglementaire",
             "art13": "Le Président de la République signe les ordonnances et les décrets délibérés en Conseil des ministres.",
             "art22": "Les actes du Premier ministre sont contresignés, le cas échéant, par les ministres chargés de leur exécution."}
# Paraphrases de la page adossées au texte (A1) : la saisine obligatoire des lois organiques (art. 61, al. 1) ; « sous
# réserve de l'article 13 » (art. 21).
PARAPHRASES = {"art61": ["Les lois organiques, avant leur promulgation,", "doivent être soumis au Conseil constitutionnel",
                         "peuvent être déférées au Conseil constitutionnel, avant leur promulgation",
                         "suspend le délai de promulgation"],
               "art21_exec": ["Sous réserve des dispositions de l'article 13", "Il assure l'exécution des lois",
                              "il exerce le pouvoir réglementaire"],
               # passe B2 (12/10/2026) : au fil du texte, une phrase par article ; la lettre intégrale passe en repli
               "art10": ["promulgue les lois dans les quinze jours qui suivent la transmission au Gouvernement",
                         "demander au Parlement une nouvelle délibération"],
               "art13": ["signe les ordonnances et les décrets délibérés en Conseil des ministres"],
               "art22": ["contresignés, le cas échéant, par les ministres chargés de leur exécution"]}
SESSIONS = ["%d-%d" % (a, a + 1) for a in range(2017, 2025)]
RELEVE = "13/12/2026"  # relevé du baromètre (lot promesses-d : 05/10/2026 -> 13/12/2026)
# 13/12/2026 (E4) : la date anglaise vit à côté de la française. Les sources et sous-titres des figures anglaises
# portaient encore « 5 October 2026 » en dur après le passage au relevé du 13/12 : un seul endroit désormais.
RELEVE_EN = "13 December 2026"
MOTS = {"un": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8, "neuf": 9, "dix": 10}
CONST_EN = {"art10": ("10", "The President of the Republic shall promulgate Acts of Parliament within fifteen days following the "
                             "final passage of an Act and its transmission to the Government."),
            "art10_al2": ("10", "He may, before the expiry of this time limit, ask Parliament to reopen debate on the Act or any "
                                "sections thereof. Such reopening of debate shall not be refused."),
            "art61": ("61", "referral to the Constitutional Council shall suspend the time allotted for promulgation."),
            "art61_saisine": ("61", "Acts of Parliament may be referred to the Constitutional Council, before their promulgation, by the "
                                    "President of the Republic, the Prime Minister, the President of the National Assembly, the "
                                    "President of the Senate, sixty Members of the National Assembly or sixty Senators."),
            "art61_rip": ("61", "Private Members' Bills mentioned in article 11 before they are submitted to referendum"),
            "art21_exec": ("21", "He shall ensure the implementation of legislation."),
            "art21_regl": ("21", "he shall have power to make regulations"),
            "art13": ("13", "The President of the Republic shall sign the Ordinances and Decrees deliberated upon in the Council of Ministers."),
            "art22": ("22", "Instruments of the Prime Minister shall be countersigned, where required, by the ministers responsible "
                            "for their implementation.")}
PARAPHRASES_EN = {"61": ["Institutional Acts, before their promulgation,", "be referred to the Constitutional Council",
                          "shall suspend the time allotted for promulgation"],
                  "10": ["shall promulgate Acts of Parliament within fifteen days following the final passage of an Act and its "
                         "transmission to the Government", "ask Parliament to reopen debate"],
                  "21": ["He shall ensure the implementation of legislation", "he shall have power to make regulations"],
                  "13": ["shall sign the Ordinances and Decrees deliberated upon in the Council of Ministers"],
                  "22": ["countersigned, where required, by the ministers responsible for their implementation"]}
# « hors conventions » (passe B2) : les lois que le baromètre marque « Loi autorisant la ratification d'accords
# internationaux » sont, d'après leur titre, celles qui autorisent la ratification ou l'approbation d'un accord
# international, ou l'adhésion à un tel accord ; garde A2 dans les deux sens.
CONV_TITRE = re.compile(r"autorisant (?:la ratification|l['’]approbation|l['’]adh[ée]sion)", re.I)

# Décisions du Conseil d'État (ArianeWeb, pages publiques, lues le 12/10/2026 ; curl sans en-tête imité, réponse 200).
CE = {"343188": ("ce_decision_2011-06-29_343188.html", "db9594c1b2025c48c76d0cc0c1d37277a39af68b7d097f33f5b93ef9c9d0a68d"),
      "429956": ("ce_decision_2021-01-21_429956.html", "07af6831a01ad03493fa0bba76695253f0e4758db1ff9f5dc0cffbccc32b3e0c"),
      "261694": ("ce_decision_2005-07-27_261694.html", "bb38e40ec0126fa4d1ed65887da3726f35f1eab6b3a89150917e6ec06593e498"),
      "441660": ("ce_decision_2021-05-27_441660.html", "621baccd9513b80a9a392983d95ad0c9fb4f046f2c32279be19ac0387bc711d5"),
      # 06/11/2026 : injonction assortie d'une astreinte (ArianeWeb, lue le 06/11/2026)
      "471646": ("ce_decision_2023-09-27_471646.html", "4103942bcc98006d7868599021f41458ac9fffd3b119c1ae026494f71b540ffd")}
PRINCIPE = ("L'exercice du pouvoir réglementaire comporte non seulement le droit mais aussi l'obligation de prendre dans un délai "
            "raisonnable les mesures qu'implique nécessairement l'application de la loi, hors le cas où le respect "
            "d'engagements internationaux de la France y ferait obstacle.")
CIT_CE = {  # clé -> (décision, citation exacte)
    "cit_ce_principe": ("441660", PRINCIPE),
    "cit_ce_arrete": ("429956", "Lorsqu'un décret pris pour l'application d'une loi renvoie lui-même à un arrêté la détermination de certaines mesures nécessaires à cette application, cet arrêté doit également intervenir dans un délai raisonnable."),
    "cit_ce_precision": ("441660", "ces dispositions ne sont pas suffisamment précises pour permettre leur entrée en vigueur en l'absence du décret d'application dont elles prévoient d'ailleurs l'intervention"),
    "cit_ce_injonction": ("441660", "d'enjoindre au Premier ministre de prendre ce décret dans un délai de six mois à compter de la notification de la présente décision"),
    "cit_ce_arrete_injonction": ("429956", "d'ordonner au garde des sceaux, ministre de la justice, de prendre l'arrêté prévu par l'article 9 du décret du 29 juin 2020 dans un délai de trois mois"),
    "cit_ce_reparation": ("261694", "les préjudices qui résultent du retard mis à prendre, au-delà d'un délai raisonnable, un décret nécessaire à l'application d'une loi ouvrent droit à réparation"),
    "cit_ce_nature": ("261694", "eu égard à la nature des mesures à prendre"),
    "cit_ce_exhaustif": ("343188", "l'article R. 1243-4 fixe de façon exhaustive et précise le contenu du dossier de demande d'autorisation"),
    "cit_ce_astreinte": ("471646", "Une astreinte de deux cent euros par jour est prononcée à l'encontre de l'Etat"),
    "cit_ce_loi2015": ("471646", "loi n° 2015-1776 du 28 décembre 2015 relative à l'adaptation de la société au vieillissement"),
    "cit_ce_pas_tenu": ("343188", "le ministre chargé de la santé n'était pas tenu de prendre l'arrêté prévu par ce dernier article"),
    # 13/12/2026 (relecture _R1a, P2-7) : l'injonction de mai 2021 était déjà sous astreinte (dispositif, art. 3)
    "cit_ce_astreinte_2021": ("441660", "Une astreinte de 200 euros par jour est prononcée à l'encontre de l'Etat s'il n'est pas justifié de l'exécution de la présente décision dans le délai mentionné à l'article 2"),
}
# 13/12/2026 (relecture FR, P1 l. 432 ; décision de la session) : « deux cent » est la graphie de la décision n° 471646.
# La citation brute reste celle que A10 retrouve ; l'affichage seul reçoit « [sic] », après un fragment qui doit figurer
# UNE fois dans la citation brute (sinon arrêt : le [sic] tomberait ailleurs ou nulle part).
SIC = {"cit_ce_astreinte": ("deux cent euros", "deux cent [sic] euros")}
PRINCIPE_DANS = ("343188", "429956", "441660")  # la page dit la formule reprise en 2011 et en 2021
# Noyau de la formule, commun aux trois décisions (2011 : « Considérant que l'exercice… ; », 2021 : « L'exercice… . »).
PRINCIPE_NOYAU = ("comporte non seulement le droit mais aussi l'obligation de prendre dans un délai raisonnable les mesures "
                  "qu'implique nécessairement l'application de la loi, hors le cas où le respect d'engagements internationaux "
                  "de la France y ferait obstacle")

# Bilan du SGG au 30/06/2026 : Légifrance refuse les scripts (403). Page rendue dans Chrome le 05/11/2026 ; douze lignes
# de document.body.innerText (21, 23, 25, 27, 33, 100, 130, 132, 134, 140, 147, 182) jointes par « \n » ; empreinte
# calculée DANS LE NAVIGATEUR sur ces lignes, puis comparée à celle du fichier recopié : identiques. Empreinte du texte
# rendu entier, pour mémoire : PAGE_SGG_SHA. Le relevé précédent (bilan au 31/12/2025, lu le 12/10/2026) reste archivé.
# ⚠ Pour la XVIe législature, le texte de la page reprend la date du bilan précédent (« au 31 décembre 2025 ») alors que
# ses chiffres ont changé (1 088 mesures et 87 % au 31/12/2025 ; 1 086 et 91 % ici) : la page le dit, au contact du taux.
SGG_FICHIER = "sgg_bilan_30-06-2026_page_rendue.txt"
SGG_SHA = "801a2800257c184e15bba2677e2024412fcb55f9a077c01d77e1b6b7dc1fdb1f"
PAGE_SGG_SHA = "ce32242c46c83496cec7db79d276bc12548af3e1e43f3c62e30e3a2d3f2275c0"
SGG_URL = "https://www.legifrance.gouv.fr/contenu/menu/bilan-semestriel-au-30-juin-2026"
SGG_DATE = ("30 juin 2026", "30 June 2026", "30/06/2026")

# E4 (13/12/2026) : délai de parution des mesures. Seuils en jours, au plus : six mois = 182 j, convention du producteur
# retrouvée par son témoin (E4b) — sur le fichier complet, 4 345 mesures appliquées au plus 182 j sur 14 569 « mesures »,
# 29,8 %, publié « 30 % » ; à 183 j le témoin tient encore (4 409, 30,3 %) : la convention 182 est écrite, le témoin ne la
# départage pas de 183. Un an = 365 j, deux ans = 730 j.
SIX_MOIS, UN_AN, DEUX_ANS = 182, 365, 730
# E4h (13/12/2026) : le délai du producteur court jusqu'au référencement de l'acte dans l'échéancier, « environ une
# semaine » après sa publication (méthode du producteur) ; sensibilité à six mois et une semaine : 182 + 7 = 189 j.
REFERENCEMENT_J = 7
SENSIBILITE_MAX_PTS = 5   # « ne change pas l'ordre de grandeur » : écart du total sous 5 points
# Durée d'un mois pour passer des « mois et jours » du producteur aux jours, et de la médiane aux mois : 365,25 / 12.
# « 8 mois et 18 jours » = 8 × 30,4375 + 18 = 261,5 j.
MOIS_J = 30.4375
# Dénominateur du producteur : ses « mesures » = appliquées + non appliquées (en attente) ; les « sans objet » sont hors du
# compte (le producteur fait de même, témoin E4b : 12 815 appliquées avec délai + 10 sans délai + 1 744 en attente =
# 14 569). Dans le champ de la page, P = appliquées AVEC acte (toutes portent un délai, E4a) et U = appliquées sans acte
# (aucune ne porte de délai, E4a : 5 au 13/12/2026). Décision de la session du 13/12/2026 (contrôle des figures, P1-1) :
# les U comptent au dénominateur, comme chez le producteur, et jamais au numérateur, faute de délai (non parues dans les
# six mois). Le commentaire précédent les disait hors du compte « sans effet sur l'arrondi » : c'était faux pour 2021-2022
# (210/591 = 35,5 %, « 36 % » ; 210/595 = 35,3 %, « 35 % »). Une seule constante pour le champ et pour le témoin, qui
# reçoit lui aussi ses appliquées sans délai en U : un dénominateur sans les U ne retrouve plus 14 569 (E4b).
ETATS_DEN = ("P", "U", "A")
TEMOIN_FICHIER = "barometre_temoin_producteur.json"
# Page de statistiques du producteur, lue par navigateur le 13/12/2026 (texte rendu, extraits verbatim, provenance en
# tête) ; empreinte du fichier archivé, fins de ligne LF.
STAT_FICHIER = "barometre_statistiques_page_rendue_20261213.txt"
STAT_SHA = "3ff211ab4c8e43af6b13ba152e6a66b5b817a6de413b5387a615227f264a3da0"
STAT_URL = "https://barometre.assemblee-nationale.fr/statistiques"
STAT_ATTENDU = ("14 569 mesures", "30 %", "8 mois et 18 jours")
# Circulaire de la Première ministre du 27/12/2022 relative à l'application des lois (NOR PRMX2237634C, JORF n° 0301 du
# 29/12/2022, texte n° 2) : Légifrance refuse les scripts, page lue par navigateur le 13/12/2026, extraits verbatim.
CIRC_FICHIER = "circulaire_2022-12-27_extrait.txt"
CIRC_SHA = "577965a4c31407671fb0a5912a0f69757b2329389e381afe7f5d56cfe8ec5443"
CIRC_URL = "https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000046828881"
CIT_CIRC = {"cit_circ_6mois": "sont élaborées et publiées dans un délai de six mois suivant la publication de la loi",
            "cit_circ_differee": "lorsque la loi ne prévoit pas une entrée en vigueur différée"}

# Notre traduction des citations françaises hors Constitution ; chaque nombre doit figurer dans l'original (garde A7 bis).
TR = {
    "cit_cciv": "However, provisions whose implementation requires implementing measures do not enter into force until "
                "those measures themselves enter into force.",
    "cit_cciv_urg": "In case of urgency, laws whose promulgation decree so prescribes enter into force on their publication",
    "cit_sgg_1718": "On 31 March 2019, these 28 laws called for 461 implementing regulations and we adopted 393 of them, an "
                    "implementation rate of 85%",
    "cit_senat_1718": "It now stands at 78% - 86% if measures whose entry into force is deferred are excluded",
    "cit_senat_1819": "The overall implementation rate of laws calculated by the Senate is 72%",
    "cit_sgg_1819": "the departments of the General Secretariat of the Government arrive for their part at an overall rate of 82.4%",
    "cit_diverge": "The rate calculated by the Senate may differ from the one calculated by the Government for technical "
                   "reasons, of two kinds.",
    "cit_arretes": "the Senate carries out a comprehensive check of the implementing measures of laws, including the ministerial "
                   "orders (arrêtés) whose publication is provided for by the law. This is not the case for the General "
                   "Secretariat of the Government.",
    "cit_politique": "It may also differ for political reasons, in particular when the Senate considers that a decree adopted "
                     "does not respect the legislature's intent, and therefore that the expected measure has not been taken.",
    "cit_differees": "the Senate includes in its rate the measures expected for articles whose entry into force is deferred, "
                     "unlike the Government.",
    "cit_1213": "for the laws promulgated during the 2012-2013 parliamentary year, the implementation rate of laws stands at 90% "
                "(counting by number of laws) or about 64% (counting by number of measures), percentages calculated from the "
                "Senate's statistical database and which match exactly those calculated by the Government's departments",
    "cit_802_arretes": "Since 1 January 2024, the SGG has checked the publication of ministerial orders on condition that they "
                       "were expressly provided for by a legislative provision.",
    "cit_802_differees": "it was decided, for the 2024-2025 session, no longer to take into account measures deferred beyond "
                         "31 March 2026",
    "cit_802_appreciation": "Despite the convergence of methods, some divergences remain between the Senate and the SGG as to "
                            "the assessment of whether certain laws are effectively applied.",
    "cit_802_baisse": "since 2018 the Senate has witnessed an overall and steady decline in the average implementation rate of "
                      "the laws it adopts",
    "cit_802_36": "As at 31 March 2026, 36 of the 56 laws adopted during the 2024-25 session (64%) were fully applicable.",
    "cit_802_detail": "More precisely, 22 of them (39%) were directly applicable and 14 (25%) had received all the planned "
                      "implementing measures.",
    "cit_802_22": "More precisely, 22 of them (39%) were directly applicable",
    "cit_802_24": "the number of laws promulgated during the 2024-2025 session stands at 56, of which 24 directly applicable",
    "cit_802_66": "Overall implementation rate of laws 66% (+ 4 points)",
    "cit_802_394": "Number of implementing measures provided for 394 (- 233)",
    "cit_802_note": "The data taken into account are those of the measures provided for by the legislative provisions, "
                    "excluding optional measures and measures deferred beyond 31 March 2026.",
    "cit_2324_62": "If measures whose deferred entry into force the legislature has authorised are excluded, this "
                   "implementation rate stands at 62%",
    "cit_2020_62": "The overall implementation rate of laws measured by the Senate this year is 62%",
    "cit_2021_60": "a lower rate than that of the previous year (60%)",
    "cit_2021_62": "Including implementing measures adopted but not planned, this rate is 63% (62% for the previous year)",
    "cit_six_mois": "this year, for the first time, in order to measure the number of regulations adopted only at the end of "
                    "the six-month period the Government sets itself, the period used includes three months fewer for the "
                    "laws promulgated and three months more for the regulations adopted.",
    "cit_sgg16_def": "shows the implementation rate at 31 December 2025 of the laws which, among those passed between 1 July 2022 "
                     "and 9 June 2024, call for implementing decrees.",
    "cit_sgg17_def": "shows the implementation rate at 30 June 2026 of the laws which, among those promulgated between 18 July "
                     "2024 and 31 December 2025, call for implementing decrees or orders.",
    "cit_ce_principe": "The exercise of regulatory power entails not only the right but also the obligation to take, within a "
                       "reasonable time, the measures that the application of the law necessarily implies, except where "
                       "compliance with France's international commitments would prevent it.",
    "cit_ce_arrete": "Where a decree adopted for the application of a law itself refers to a ministerial order the "
                     "determination of certain measures necessary for that application, that order must also be issued "
                     "within a reasonable time.",
    "cit_ce_precision": "these provisions are not precise enough to allow their entry into force in the absence of the "
                        "implementing decree, whose adoption they moreover provide for",
    "cit_ce_injonction": "to order the Prime Minister to adopt this decree within six months of notification of this decision",
    "cit_ce_astreinte": "A penalty payment of two hundred euros per day is imposed on the State",
    "cit_ce_loi2015": "Law no. 2015-1776 of 28 December 2015 on the adaptation of society to ageing",
    "cit_ce_arrete_injonction": "to order the Keeper of the Seals, Minister of Justice, to adopt the order provided for by "
                                "article 9 of the decree of 29 June 2020 within three months",
    "cit_ce_reparation": "the losses resulting from the delay in adopting, beyond a reasonable time, a decree necessary for the "
                         "application of a law give rise to compensation",
    "cit_ce_nature": "having regard to the nature of the measures to be taken",
    "cit_ce_exhaustif": "article R. 1243-4 sets out exhaustively and precisely the content of the authorisation application file",
    "cit_ce_pas_tenu": "the minister responsible for health was not bound to adopt the order provided for by that article",
    # E4f (13/12/2026) : circulaire du 27/12/2022, notre traduction
    "cit_circ_6mois": "are drawn up and published within six months following the publication of the law",
    "cit_circ_differee": "where the law does not provide for a deferred entry into force",
    # 13/12/2026 (lot promesses-d) : segments 4 et 5 de la série (P1-1), délai moyen du Sénat (E4g), loi n° 2025-138,
    # astreinte de 2021 (P2-7), mesures éventuelles de 2020 (P2-1 de _R1b)
    "cit_1213_brut": "Raw rate (before adjustment) of implementation 56%",
    "cit_1213_ajuste": "After adjustment, the Senate's statistics fully match those of the General Secretariat of the Government",
    "cit_1314_ajuste": "The count by measure, after the appropriate adjustments, stands this year at around 55%",
    "cit_1415_ajuste": "The counts by measure, after the appropriate adjustments",
    "cit_1516_brut": "once refocused on implementing measures of a decree nature alone and after reintroducing the "
                     "\"spontaneous decrees\" adopted by the Government, the APLEG rate also comes close to 78%",
    "cit_1516_calendrier": "regulatory measures published up to and including 31 March 2017",
    "cit_1617_calendrier": "promulgated between 1 October 2016 and 30 September 2017",
    "cit_1617_arretes": "the Senate's calculations include all regulatory instruments, including ministerial orders (arrêtés)",
    "cit_delai_1719": "This average time of 5 months and 20 days nevertheless remains longer than that of 2018-2019, when it "
                      "stood at 5 months and 12 days, and above all that of 2017-2018, when it was 4 months and 11 days",
    "cit_delai_1922": "The average time taken to adopt regulatory implementing measures has improved for 2021-2022 compared "
                      "with the two previous sessions. This average time stands at 5 months and 20 days, against 6 months "
                      "and 9 days in 2020-2021 and 7 months and 1 day in 2019-2020",
    "cit_delai_2223": "The average time taken to adopt regulatory implementing measures stands for the 2022-2023 session at "
                      "5 months and 23 days",
    "cit_delai_2324": "The average time taken to adopt the regulatory implementing measures of laws has increased by more "
                      "than two months, standing for the 2023-2024 session at 7 months and 24 days",
    "cit_delai_2425": "The overall average time taken to publish the regulatory implementing measures of laws has fallen by "
                      "a little over a month, standing for the 2024-2025 session at 6 months and 21 days",
    "cit_802_2025138": "It is an important first step, but limited to patients suffering from ALS. As regards the other "
                       "serious neuro-progressive diseases covered by the law, the provisions remain inapplicable pending "
                       "a complete order, whose publication is expected in the course of 2026.",
    "cit_802_2025138_arrete": "Order of 5 February 2026 on the list of rapidly progressing pathologies causing severe and "
                              "irreversible disabilities referred to in article L. 146-7-1 of the Social Action and Families Code",
    "cit_ce_astreinte_2021": "A penalty payment of 200 euros per day is imposed on the State if it is not shown that this "
                             "decision has been executed within the time limit mentioned in article 2",
    "cit_eventuelles_37": "To this must also be added 37 optional measures, for which the adoption of an implementing measure "
                          "is an option offered by the legislature and not an obligation.",
}
SEGMENTS_EN = {
    1: "laws of the parliamentary year, cut-off on 30 September of the same year",
    2: "period shifted by three months to wait for the Government’s six-month deadline, ordinary session only",
    3: "‘new bounds’: laws from 14 July 2011 to 30 September 2012",
    # 13/12/2026 (contrôle des citations, session) : l'exclusion des différées et des arrêtés n'est écrite par le Sénat que
    # pour 2012-2013 ; pour 2013-2014 et 2014-2015, il écrit « après les ajustements adéquats », sans les nommer.
    4: "laws from 1 October to 30 September, cut-off on the following 31 March, rate adjusted to the Government’s counting "
       "conventions (excluding deferred measures and ministerial orders in 2012-2013; adjustments not detailed afterwards)",
    5: "same calendar, the Senate’s raw rate, ministerial orders and deferred measures included (from 2017-2018, a second "
       "rate excludes deferred measures)",
    6: "a single rate, excluding optional measures and measures deferred beyond 31 March 2026",
}


class Arret(Exception):
    pass


def log(m: str) -> None:
    print(m.encode("ascii", "replace").decode("ascii"))


def norm(s: str) -> str:
    s = s.replace("\u00a0", " ").replace("\u202f", " ").replace("\u2019", "'").replace("\u2013", "-")
    return re.sub(r"\s+", " ", s).strip()


def fr(n, dec=0) -> str:
    return lg.nombre(n, dec, "fr")


def en(n, dec=0) -> str:
    return lg.nombre(n, dec, "en")


def nombres(s: str) -> set:
    return {x.replace(",", ".") for x in re.findall(r"\d+(?:[.,]\d+)?", s)}


def session(d: str) -> str:
    a = int(d[:4]) if int(d[5:7]) >= 10 else int(d[:4]) - 1
    return "%d-%d" % (a, a + 1)


def texte_html(b: bytes) -> str:
    t = b.decode("utf-8", "replace")
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S | re.I)
    return norm(html.unescape(re.sub(r"<[^>]+>", " ", t)))


# ------------------------------------------------------------------ lecture
def csv_extrait(nom: str) -> tuple[str, list[list[str]]]:
    t = (SRC / nom).read_text(encoding="utf-8")
    tete, corps = t.split("\n", 1)
    return tete, list(csv.reader(io.StringIO(corps), delimiter=";"))


def lire() -> dict:
    j = json.loads((SRC / CCIV).read_text(encoding="utf-8"))
    c = j.get("contenu") or j.get("article")
    tl, L = csv_extrait("barometre_lois_extrait.csv")
    tm, M = csv_extrait("barometre_mesures_extrait.csv")
    # 13/12/2026 : bloc séparé de la session 2025-2026, hors du champ de la page (A2-2526)
    tl26, L26 = csv_extrait("barometre_lois_extrait_2025-2026.csv")
    tm26, M26 = csv_extrait("barometre_mesures_extrait_2025-2026.csv")
    reg = list(csv.DictReader(io.StringIO((SRC / "registre_concordance.csv").read_text(encoding="utf-8")), delimiter=";"))
    const = {}
    for k, f in CONST.items():
        a = json.loads((SRC / f).read_text(encoding="utf-8"))
        a = a.get("contenu") or a.get("article")
        const[k] = {"etat": a["etat"], "texte": norm(a["texte"]), "id": a["id"], "num": a.get("num")}
    sgg = (SRC / SGG_FICHIER).read_bytes().replace(b"\r\n", b"\n")
    ce = {}
    for num, (f, h) in CE.items():
        b = (SRC / f).read_bytes()
        ce[num] = {"sha": hashlib.sha256(b).hexdigest(), "texte": texte_html(b), "fichier": f}
    # E4 : pièces lues par navigateur ; seules les lignes de la pièce comptent pour les gardes, pas la provenance ni les
    # notes de la session (lignes « # »), où figurent aussi « 30 % » et la médiane recalculée.
    stat = (SRC / STAT_FICHIER).read_bytes().replace(b"\r\n", b"\n")
    circ = (SRC / CIRC_FICHIER).read_bytes().replace(b"\r\n", b"\n")
    piece = lambda b: norm(" ".join(l for l in b.decode("utf-8").split("\n") if not l.startswith("#")))  # noqa: E731
    return {"cciv": {"etat": c["etat"], "texte": norm(c["texte"]), "id": c["id"]}, "const": const,
            "lois": L, "mesures": M, "tetes": [tl, tm], "registre": reg,
            "lois_2526": L26, "mesures_2526": M26, "tetes_2526": [tl26, tm26],
            "effectifs": json.loads((SRC / "senat_effectifs.json").read_text(encoding="utf-8")),
            "pages": json.loads((SRC / "senat_pages.json").read_text(encoding="utf-8")),
            "sgg_sha": hashlib.sha256(sgg).hexdigest(), "sgg": norm(sgg.decode("utf-8")), "ce": ce,
            "temoin": json.loads((SRC / TEMOIN_FICHIER).read_text(encoding="utf-8")),
            "stat_sha": hashlib.sha256(stat).hexdigest(), "stat": piece(stat),
            "circ_sha": hashlib.sha256(circ).hexdigest(), "circ": piece(circ)}


# ------------------------------------------------------------------ citations (A7)
CIT_CCIV = ("Toutefois, l'entrée en vigueur de celles de leurs dispositions dont l'exécution nécessite des mesures "
            "d'application est reportée à la date d'entrée en vigueur de ces mesures.")
CIT_CCIV_URG = "En cas d'urgence, entrent en vigueur dès leur publication les lois dont le décret de promulgation le prescrit"
PARAPHRASE_CCIV = "entrent en vigueur à la date qu'ils fixent ou, à défaut, le lendemain de leur publication"
CITATIONS = {  # clé -> (page archivée, citation exacte) ; affichées par jeton
    "cit_sgg_1718": ("r18-542|539", "Au 31 mars 2019, ces 28 lois appelaient 461 mesures réglementaires d'application et nous en avons pris 393, soit un taux d'application de 85 %"),
    "cit_senat_1718": ("r18-542|5", "Il atteint désormais 78 % - 86 % si on exclut les mesures dont l'entrée en vigueur est différée"),
    "cit_senat_1819": ("r19-523|7", "Le taux global d'application des lois calculé par le Sénat est de 72 %"),
    "cit_sgg_1819": ("r19-523|13", "les services du Secrétariat général du Gouvernement parviennent pour leur part à un taux global de 82,4 %"),
    "cit_diverge": ("r19-523|13", "Le taux calculé par le Sénat peut diverger de celui calculé par le Gouvernement pour des raisons techniques, qui sont de deux ordres."),
    "cit_arretes": ("r19-523|13", "le Sénat effectue un contrôle global des mesures d'application des lois, en incluant les arrêtés dont la publication est prévue par la loi. Ce n'est pas le cas du secrétariat général du Gouvernement."),
    "cit_politique": ("r19-523|13", "Il peut également diverger pour des raisons politiques, notamment lorsque le Sénat considère qu'un décret pris ne respecte pas la volonté du législateur, et donc que la mesure attendue n'est pas prise."),
    "cit_differees": ("r19-523|13", "le Sénat intègre dans son taux les mesures attendues pour des articles dont l'entrée en vigueur est différée, à la différence du Gouvernement."),
    "cit_1213": ("r13-623|15", "pour les lois promulguées durant l'année parlementaire 2012-2013, le taux d'application des lois s'élève à 90 % (si on compte en nombre de lois) ou à environ 64 % (si on compte en nombre de mesures), pourcentages calculés à partir de la base statistique du Sénat et qui recoupent parfaitement ceux calculés par les services du Gouvernement"),
    "cit_802_arretes": ("r25-802|20", "Depuis le 1er janvier 2024, le SGG contrôle la parution des arrêtés sous réserve qu'ils aient été expressément prévus par une disposition législative."),
    "cit_802_differees": ("r25-802|20", "il a été décidé, pour la session 2024-2025, de ne plus prendre en compte les mesures différées au-delà du 31 mars 2026"),
    "cit_802_appreciation": ("r25-802|21", "En dépit de la convergence des méthodes, certaines divergences demeurent quant à l'appréciation de l'effectivité de l'application de certaines lois entre le Sénat et le SGG."),
    "cit_802_baisse": ("r25-802|21", "le Sénat assiste depuis 2018 à une réduction globale et constante du taux d'application moyen des lois qu'il adopte"),
    "cit_802_36": ("r25-802|45", "Au 31 mars 2026, 36 lois (soit 64 %) adoptées au cours de la session 2024-25 sur 56 étaient entièrement applicables."),
    "cit_802_detail": ("r25-802|45", "Plus précisément, 22 d'entre elles (soit 39 %) étaient d'application directe et 14 (soit 25 %) avaient fait l'objet de l'intégralité des mesures d'application prévues."),
    "cit_802_22": ("r25-802|45", "Plus précisément, 22 d'entre elles (soit 39 %) étaient d'application directe"),
    "cit_802_24": ("r25-802|271", "le nombre de lois promulguées lors de la session 2024-2025 s'établit à 56, dont 24 d'application directe"),
    "cit_802_66": ("r25-802|7", "Taux d'application global des lois 66 % (+ 4 points)"),
    "cit_802_394": ("r25-802|7", "Nombre de mesures d'application prévues 394 (- 233)"),  # juge interne du 13/12/2026, conclusion n° 15 : le volume, au contact du taux (le Sénat titre p. 47 « dans un contexte de chute drastique du nombre de mesures prévues »)
    "cit_802_note": ("r25-802|7", "Les données prises en compte sont celles des mesures prévues, non éventuelles et non différées au-delà du 31 mars 2026, par les dispositions législatives."),
    "cit_2324_62": ("r24-710|3", "Si l'on exclut les mesures dont le législateur a autorisé une entrée en vigueur différée, ce taux d'application s'élève à 62 %"),
    "cit_2020_62": ("r20-645|16", "Le taux global d'application des lois mesuré par le Sénat cette année est de 62 %"),
    "cit_2021_60": ("r21-658|3", "soit un taux inférieur à celui de l'année précédente (60 %)"),
    "cit_2021_62": ("r21-658|3", "En incluant les mesures d'application prises mais non prévues, ce taux est de 63 % (62 % pour l'année précédente)"),
    "cit_six_mois": ("r11-323|11", "cette année, pour la première fois, afin de ne mesurer le nombre de mesures réglementaires prises qu'à l'expiration du délai de six mois que s'impose à lui-même le Gouvernement, la période retenue comprend trois mois de moins pour les lois promulguées retenues et trois mois de plus pour les mesures réglementaires prises."),
    # 13/12/2026 (lot promesses-d, relecture _R1b, P1-1) : frontière des segments 4 et 5. Jusqu'en 2014-2015, le taux publié
    # est ajusté sur les conventions du Gouvernement (2012-2013 : brut 56 %, puis « après ajustement ») ; à partir de
    # 2015-2016, c'est le taux brut de la base du Sénat (APLEG), arrêtés compris.
    "cit_1213_brut": ("r13-623|31", "Taux brut (avant ajustement) de mise en application 56 %"),
    "cit_1213_ajuste": ("r13-623|31", "Après ajustement, les statistiques du Sénat recoupent pleinement celles du Secrétariat général du Gouvernement"),
    "cit_1314_ajuste": ("r14-495|14", "Le décompte par mesures, après les ajustements adéquats, tourne cette année aux alentours de 55 %"),
    "cit_1415_ajuste": ("r15-650|15", "Les décomptes par mesures, après les ajustements adéquats"),
    "cit_1516_brut": ("r16-677|16", "une fois recentré sur les seules mesures d'application de nature décrétale et après y avoir réintroduit les « décrets spontanés » pris par le Gouvernement, le taux APLEG avoisine lui aussi 78%"),
    "cit_1516_calendrier": ("r16-677|11", "mesures réglementaires parues jusqu'au 31 mars 2017 inclus"),
    "cit_1617_calendrier": ("r17-510|18", "promulguées entre le 1er octobre 2016 et le 30 septembre 2017"),
    "cit_1617_arretes": ("r17-510|20", "les calculs du Sénat intègrent l'ensemble des textes réglementaires, y compris les arrêtés"),
    # Délai moyen de parution des mesures publié par le Sénat (E4g) : fragments liant session et délai dans SEN_DELAI.
    "cit_delai_1719": ("r22-636|36", "Ce délai moyen de 5 mois et 20 jours reste cependant supérieur à celui de 2018-2019, où il s'établissait à 5 mois et 12 jours, et surtout à celui de 2017-2018, où il était de 4 mois et 11 jours"),
    "cit_delai_1922": ("r22-636|36", "Le délai moyen de prise des mesures règlementaires d'application est en amélioration pour 2021-2022 par rapport aux deux sessions précédentes. Ce délai moyen s'établit à 5 mois et 20 jours, contre 6 mois et 9 jours en 2020-2021 et 7 mois et 1 jour en 2019-2020"),
    "cit_delai_2223": ("r23-624|31", "Le délai moyen de prise des mesures règlementaires d'application s'établit pour la session 2022-2023 à 5 mois et 23 jours"),
    "cit_delai_2324": ("r24-710|48", "Le délai moyen de prise des mesures règlementaires d'application des lois a augmenté de plus de deux mois, en s'établissant pour la session 2023-2024 à 7 mois et 24 jours"),
    "cit_delai_2425": ("r25-802|71", "Le délai moyen global de publication des mesures réglementaires d'application des lois a diminué d'un peu plus d'un mois, en s'établissant pour la session 2024-2025 à 6 mois et 21 jours"),
    # Loi n° 2025-138 (relecture _R1a, P2-4 ; _R1b, § 7, point 8) : l'arrêté du 5 février 2026, que le baromètre porte en
    # observation d'une mesure « sans objet », est jugé partiel par le Sénat, qui dit la loi encore inapplicable pour partie.
    "cit_802_2025138_arrete": ("r25-802|24", "Arrêté du 5 février 2026 relatif à la liste des pathologies d'évolution rapide et causant des handicaps sévères et irréversibles visée à l'article L. 146-7-1 du code de l'action sociale et des familles"),
    "cit_802_2025138": ("r25-802|25", "Il constitue une première étape importante, mais limitée aux patients atteints de SLA. S'agissant des autres maladies neuro-évolutives graves visées par la loi, les dispositions restent inapplicables dans l'attente d'un arrêté complet, dont la publication est attendue courant 2026."),
    # Relecture _R1b, P2-1 : le Sénat ajoutait aux causes d'écart de 2020 les mesures éventuelles.
    "cit_eventuelles_37": ("r19-523|13", "Il faut également y ajouter 37 mesures éventuelles, pour lesquelles l'adoption d'une mesure d'application est une faculté offerte par le législateur et non une obligation."),
}
# E4g : délai moyen de parution publié par le Sénat, par session de la loi : (clé de la citation, texte du délai tel
# qu'écrit, fragment de la citation qui lie la session et le délai). Les sessions 2017-2018 à 2020-2021 sont redonnées par
# le rapport n° 636 (2022-2023), qui les compare à 2021-2022 : valeurs du producteur, rappelées par lui.
SEN_DELAI = {
    "2017-2018": ("cit_delai_1719", "4 mois et 11 jours", "2017-2018, où il était de 4 mois et 11 jours"),
    "2018-2019": ("cit_delai_1719", "5 mois et 12 jours", "2018-2019, où il s'établissait à 5 mois et 12 jours"),
    "2019-2020": ("cit_delai_1922", "7 mois et 1 jour", "7 mois et 1 jour en 2019-2020"),
    "2020-2021": ("cit_delai_1922", "6 mois et 9 jours", "6 mois et 9 jours en 2020-2021"),
    "2021-2022": ("cit_delai_1922", "5 mois et 20 jours", "est en amélioration pour 2021-2022 par rapport aux deux sessions précédentes. Ce délai moyen s'établit à 5 mois et 20 jours"),
    "2022-2023": ("cit_delai_2223", "5 mois et 23 jours", "pour la session 2022-2023 à 5 mois et 23 jours"),
    "2023-2024": ("cit_delai_2324", "7 mois et 24 jours", "pour la session 2023-2024 à 7 mois et 24 jours"),
    "2024-2025": ("cit_delai_2425", "6 mois et 21 jours", "pour la session 2024-2025 à 6 mois et 21 jours"),
}
CIT_SGG = {  # lignes du relevé de la page rendue du bilan du SGG au 30/06/2026
    "sgg16_def": "fait apparaître le taux d'application au 31 décembre 2025 des lois qui, parmi celles votées entre le 1er juillet 2022 et le 9 juin 2024, appellent des décrets d'application.",
    "sgg17_def": "fait apparaître le taux d'application au 30 juin 2026 des lois qui, parmi celles promulguées entre le 18 juillet 2024 et le 31 décembre 2025, appellent des décrets ou des arrêtés d'application.",
    "sgg16_total": "Total général 1086 993 93 91%",
    "sgg17_total": "Total général 518 345 173 67%",
    "sgg_2025_138": "Loi n° 2025-138 du 17 février 2025 pour améliorer la prise en charge de la sclérose latérale amyotrophique et d'autres maladies évolutives graves 1 0 1 0%",
}

# Série longue du Sénat : (session, valeur, page archivée, citation, segment). Valeurs telles que publiées ; 2009-2010
# est écartée de la figure (date d'arrêté non précisée dans la phrase), la republication arrondie de 2013 aussi.
SERIE = [
    ("2002-2003", 9.7, "cp20051201.html|html", "en 2002-2003 ( 9,7 % )", 1),
    ("2003-2004", 14.4, "cp20051201.html|html", "qui passe de 14,4 % en 2003-2004 à 16,4 % en 2004-2005", 1),
    ("2004-2005", 16.4, "cp20051201.html|html", "qui passe de 14,4 % en 2003-2004 à 16,4 % en 2004-2005", 1),
    ("2005-2006", 30, "appleg_06-syn|2", "en 2005-2006, à 30 %", 1),
    ("2006-2007", 32.1, "apleg_08-syn|1", "32,1 % en 2006-2007 à 24,6 % en 2007-2008", 1),
    ("2007-2008", 24.6, "apleg_08-syn|1", "32,1 % en 2006-2007 à 24,6 % en 2007-2008", 1),
    ("2008-2009", 27, "apleg_09-syn|2", "a atteint 27 % en 2008-2009", 1),
    ("2010-2011", 64, "r11-323|11", "346 mesures réglementaires sur les 540 prévues avaient été publiées, soit 64 %", 2),
    ("2011-2012", 66, "r12-654|8", "atteint en effet un taux global de 66 %", 3),
    ("2012-2013", 64, "r13-623|15", "ou à environ 64 % (si on compte en nombre de mesures)", 4),
    ("2013-2014", 55, "r14-495|5", "ce taux s'élève à 55 %", 4),
    ("2014-2015", 62, "r15-650|11", "mise en œuvre des mesures législatives) 62 %", 4),
    ("2015-2016", 71, "r16-677|11", "mesures législatives) 71 % (+ 9%)", 5),
    ("2016-2017", 73, "r17-510|18", "session parlementaire 2016-2017 73% (+2 points)", 5),
    ("2017-2018", 78, "r18-542|5", "Il atteint désormais 78 % - 86 % si on exclut", 5),
    ("2018-2019", 72, "r19-523|7", "Le taux global d'application des lois calculé par le Sénat est de 72 %", 5),
    ("2019-2020", 62, "r20-645|16", "est de 62 % - en retrait de dix points", 5),
    ("2020-2021", 57, "r21-658|3", "Le taux global d'application des lois calculé par le Sénat est de 57 %", 5),
    ("2021-2022", 65, "r22-636|3", "Le taux global d'application des lois calculé par le Sénat est de 65 %", 5),
    ("2022-2023", 64, "r23-624|3", "Le taux global d'application des lois calculé par le Sénat est de 64 %", 5),
    ("2023-2024", 59, "r24-710|3", "et s'établit à 59 %", 5),
    ("2024-2025", 66, "r25-802|7", "Taux d'application global des lois 66 % (+ 4 points)", 6),
]
# 18/11/2026 (A_ARBITRER.md du lot promesses-b, § 1, point 5, décision du § D) : la lecture du Sénat (« réduction globale
# et constante » du taux depuis 2018) s'éprouve sur sa propre série, dans le segment de même définition. La page dit
# l'accord (la baisse) et l'écart (une baisse qui n'est pas ininterrompue ; le « constante » du Sénat, ambigu, n'est
# pas réfuté : arbitrage du paquet n° 07) : la garde A12 arrête si l'un ou l'autre cesse d'être vrai.
# 13/12/2026 (lot promesses-d, relecture _R1b, P1-1, vérifiée à la pièce par la session) : la frontière des segments 4 et
# 5 passe entre 2014-2015 et 2015-2016, non entre 2016-2017 et 2017-2018. Le segment de lecture va donc de 2015-2016 à
# 2023-2024 ; il monte jusqu'à son maximum (2017-2018), puis baisse avec une seule remontée. A12 est une fonction
# (verifier_segment), appelée par calculer après A7 : elle arrête dans main et se fait mordre par l'autotest.
SEG_LECTURE_NUM = 5
SEG_LECTURE_BORNES = ("2015-2016", "2023-2024")
SEG_MAX_SESSION = "2017-2018"   # sommet attendu : SEGMENTS[5] date le second taux de 2017-2018 ; le Sénat, sa baisse de 2018
NB_SEGMENTS = 6                 # « six définitions » ; la légende des figures écrit « 1 à 6 »

# 2019-2020 : 62 % dans le rapport de 2020 ; le rapport suivant écrit « (60 %) » pour l'année précédente, et donne aussi
# « 62 % pour l'année précédente » en incluant les mesures prises mais non prévues. Révision ou autre variante : non établi
# (arbitrage du 12/10/2026, Q6) ; les deux valeurs sont gardées avec leurs documents.
REVISION = ("2019-2020", 60, "r21-658|3", "soit un taux inférieur à celui de l'année précédente (60 %)")
SEGMENTS = {
    1: "lois de l'année parlementaire, arrêt au 30 septembre de la même année",
    2: "période décalée de trois mois pour attendre le délai de six mois du Gouvernement, session ordinaire seule",
    3: "« nouvelles bornes » : lois du 14 juillet 2011 au 30 septembre 2012",
    # 13/12/2026 : voir SEGMENTS_EN[4] (exclusion écrite pour 2012-2013 seulement) ; « conventions de calcul » (relecture
    # FR, P2 : « conventions » seul désigne sur la page les lois de ratification exclues des comptes).
    4: "lois du 1er octobre au 30 septembre, arrêt au 31 mars suivant, taux ajusté sur les conventions de calcul du "
       "Gouvernement (sans mesures différées ni arrêtés en 2012-2013 ; ajustements non détaillés ensuite)",
    5: "même calendrier, taux brut du Sénat, arrêtés et mesures différées compris (à partir de 2017-2018, un second taux "
       "exclut les différées)",
    6: "un seul taux, sans mesures éventuelles ni différées au-delà du 31 mars 2026",
}
# Pièces qui établissent les définitions des segments 4 et 5 (13/12/2026, P1-1) : citations gardées par A7, publiées dans
# le jeu (serie_senat_segments) avec leur document et leur page.
SEGMENTS_PREUVES = {4: ("cit_1213_brut", "cit_1213_ajuste", "cit_1314_ajuste", "cit_1415_ajuste"),
                    5: ("cit_1516_calendrier", "cit_1516_brut", "cit_1617_calendrier", "cit_1617_arretes", "cit_senat_1718")}


def verifier_segment(serie: list) -> dict:
    """A12 : nombre et contiguïté des définitions ; lecture du Sénat éprouvée sur le segment de même définition."""
    nums = [x[4] for x in serie]
    if not (set(nums) == set(SEGMENTS) == set(SEGMENTS_EN) == set(range(1, NB_SEGMENTS + 1))):
        raise Arret("A12 : %d definitions dans la serie (%s), %d en FR, %d en EN : « %d definitions » et la legende "
                    "« 1 a %d » sont a reecrire" % (len(set(nums)), sorted(set(nums)), len(SEGMENTS), len(SEGMENTS_EN),
                                                   NB_SEGMENTS, NB_SEGMENTS))
    runs = [n for i, n in enumerate(nums) if i == 0 or n != nums[i - 1]]
    if len(runs) != len(set(runs)) or runs != sorted(runs):
        raise Arret("A12 : segments non contigus ou hors d'ordre dans la serie : %s" % runs)
    seg = [x for x in serie if x[4] == SEG_LECTURE_NUM]
    if (seg[0][0], seg[-1][0]) != SEG_LECTURE_BORNES:
        raise Arret("A12 : segment de lecture du Senat de %s a %s, attendu de %s a %s"
                    % (seg[0][0], seg[-1][0], SEG_LECTURE_BORNES[0], SEG_LECTURE_BORNES[1]))
    vmax = max(x[1] for x in seg)
    a_max = [x[0] for x in seg if x[1] == vmax]
    if a_max != [SEG_MAX_SESSION]:
        raise Arret("A12 : maximum du segment %g %% en %s : attendu unique, en %s ; « monte jusqu'a … en %s » faux"
                    % (vmax, ", ".join(a_max), SEG_MAX_SESSION, SEG_MAX_SESSION))
    i_max = [x[0] for x in seg].index(SEG_MAX_SESSION)
    avant = seg[:i_max + 1]
    if any(b[1] <= a[1] for a, b in zip(avant, avant[1:])):
        raise Arret("A12 : « monte jusqu'a %g %% » faux : la serie ne croit pas strictement de %s a %s (%s)"
                    % (vmax, seg[0][0], SEG_MAX_SESSION, ", ".join("%g" % x[1] for x in avant)))
    if not seg[-1][1] < vmax:
        raise Arret("A12 : « puis baisse jusqu'a » faux : %s (%g %%) n'est pas sous le maximum (%g %%)"
                    % (seg[-1][0], seg[-1][1], vmax))
    apres = seg[i_max:]
    hausses = [(b[1] - a[1], a[1], b[1], b[0], a[0]) for a, b in zip(apres, apres[1:]) if b[1] > a[1]]
    if len(hausses) != 1:
        raise Arret("A12 : %d remontee(s) apres le maximum (%s) : « pas ininterrompue : le taux remonte de … a … » est a "
                    "reecrire" % (len(hausses), ", ".join("%s %g -> %g" % (h[3], h[1], h[2]) for h in hausses) or "aucune"))
    return {"debut": seg[0], "fin": seg[-1], "max": (SEG_MAX_SESSION, vmax), "remontee": hausses[0],
            "valeurs": [(x[0], x[1]) for x in seg]}

# B2 (arbitrage du 12/10/2026) : une observation « sans objet » compte comme portant la référence d'un acte si elle
# COMMENCE par une référence (« Arrêté du », « Décret du », « Décret n° ») ; le filtre large (le mot en tête) en rend
# compte : retenu + écarté, chaque écarté avec un motif nommé.
REF_ACTE = re.compile(r"\s*(?:Arr[êe]t[ée] du |D[ée]cret du |D[ée]cret n\s?°)")
LARGE_ACTE = re.compile(r"\s*(?:Arr[êe]t[ée]|D[ée]cret)\b")
MOTIFS_ECARTES = {"décret non pris": re.compile(r"\s*D[ée]cret non pris\b")}
# Q5 : tri de l'observation du producteur, par règles écrites ; une observation qui relève de zéro ou de plusieurs
# règles est « indéterminée ». Échantillon relu le 12/10/2026 (rapport de phase B, § 5). Jamais un reclassement juridique.
_AP = "['\u2019]"
TRI = [
    ("acte_en_tete", REF_ACTE.pattern),
    ("deja_appliquee", r"d[ée]j[àa] appliqu"),
    ("base_legale_modifiee", r"abrog|r[ée][ée]cri|supprim|obsol|modifi\w* .*renvoi"),
    ("aucune_mesure_necessaire", r"(?:pas|n" + _AP + r"est|n" + _AP + r"était|plus) n[ée]cessaire|aucune mesure r[ée]glementaire|"
                                 r"n" + _AP + r"appelle (?:pas|aucune)|pas d" + _AP + r"une mesure d" + _AP + r"application|"
                                 r"non n[ée]cessaire|ne n[ée]cessit\w* pas"),
    ("mesure_eventuelle_non_utilisee", r"[ée]ventuelle.*(?:pas été|non) utilis|pas prévu de prendre de texte pour cette mesure [ée]ventuelle"),
    ("mesure_non_prise", r"non pris|n" + _AP + r"(?:a|ont) (?:pas )?été pris|pas été pris|ne sera pas pris|renonc|abandonn"),
]
_TRI = [(k, re.compile(r, re.I)) for k, r in TRI]


def trier(obs: str) -> str:
    k = [n for n, r in _TRI if (r.match(obs) if n == "acte_en_tete" else r.search(obs))]
    return k[0] if len(k) == 1 else "indetermine"


def verifier_citations(S: dict) -> dict:
    P = S["pages"]
    out = {}
    for k, (pg, c) in CITATIONS.items():
        if pg not in P or norm(c) not in P[pg]["texte"]:
            raise Arret("A7 : citation %s absente de la page %s : %r" % (k, pg, c[:60]))
        out[k] = norm(c)
    if S["sgg_sha"] != SGG_SHA:
        raise Arret("A7 : releve du bilan du SGG : empreinte %s, attendue %s (empreinte calculee par le navigateur)"
                    % (S["sgg_sha"][:12], SGG_SHA[:12]))
    for k, c in CIT_SGG.items():
        if norm(c) not in S["sgg"]:
            raise Arret("A7 : extrait SGG %s introuvable" % k)
    for s, v, pg, c, _ in SERIE + [REVISION + (5,)]:
        if pg not in P or norm(c) not in P[pg]["texte"]:
            raise Arret("A7 : serie %s : citation absente de %s" % (s, pg))
        val = ("%g" % v).replace(".", ",")
        if not re.search(r"(?<![\d,])%s ?%%" % re.escape(val), norm(c)):
            raise Arret("A7 : serie %s : valeur %s absente de sa citation" % (s, val))
    return out


def totaux_sgg(S: dict) -> dict:
    """Totaux du bilan du SGG : mesures, reçues, en attente, taux ; mesures = reçues + attente, taux recalculé = publié."""
    out = {}
    for k in ("sgg16", "sgg17"):
        m = re.fullmatch(r"Total général (\d+) (\d+) (\d+) (\d+)%", norm(CIT_SGG[k + "_total"]))
        n, ok, att, t = map(int, m.groups())
        if n != ok + att or round(100 * ok / n) != t:
            raise Arret("A7 : SGG %s : %d != %d + %d ou taux %d != %d" % (k, n, ok, att, t, round(100 * ok / n)))
        out[k] = {"mesures": n, "recues": ok, "attente": att, "taux": t}
    return out


def verifier_ce(S: dict) -> dict:
    out = {}
    for num, (f, h) in CE.items():
        if S["ce"][num]["sha"] != h:
            raise Arret("A10 : decision %s : empreinte du fichier archive changee" % num)
    for k, (num, c) in CIT_CE.items():
        if norm(c) not in S["ce"][num]["texte"]:
            raise Arret("A10 : %s : citation absente de la decision %s : %r" % (k, num, c[:60]))
        out[k] = norm(c)
        if k in SIC:  # affichage seulement, après la vérification de la citation brute
            frag, rempl = SIC[k]
            if out[k].count(frag) != 1:
                raise Arret("A10 : %s : « %s » figure %d fois dans la citation brute : le [sic] n'a plus sa place"
                            % (k, frag, out[k].count(frag)))
            out[k] = out[k].replace(frag, rempl)
    for num in PRINCIPE_DANS:
        if norm(PRINCIPE_NOYAU) not in S["ce"][num]["texte"]:
            raise Arret("A10 : formule du delai raisonnable absente de la decision %s" % num)
    return out


# ------------------------------------------------------------------ E4 : délai de parution des mesures
def verifier_circulaire(S: dict) -> dict:
    """E4f : circulaire du 27/12/2022 archivée (empreinte), citations de la page retrouvées mot pour mot."""
    if S["circ_sha"] != CIRC_SHA:
        raise Arret("E4f : circulaire archivee : empreinte %s, attendue %s" % (S["circ_sha"][:12], CIRC_SHA[:12]))
    out = {}
    for k, c in CIT_CIRC.items():
        if norm(c) not in S["circ"]:
            raise Arret("E4f : %s : citation absente de la circulaire archivee : %r" % (k, c[:60]))
        out[k] = norm(c)
    return out


def den_producteur(c: dict) -> int:
    """Mesures à prendre, au sens du producteur : états de ETATS_DEN (appliquées + en attente)."""
    return sum(c.get(k, 0) for k in ETATS_DEN)


def comptes_delais(delais: list, c: dict) -> dict:
    """Un seul code pour le champ et pour le témoin : P, U, A, délais au plus SIX_MOIS, UN_AN, DEUX_ANS, dénominateur du
    producteur, médiane des délais des mesures appliquées (les U n'ont pas de délai : jamais dans une tranche)."""
    med = statistics.median(delais) if delais else None
    out = {"P": c.get("P", 0), "U": c.get("U", 0), "A": c.get("A", 0), "n_delais": len(delais), "den": den_producteur(c),
           "med": int(med) if med is not None and med == int(med) else med}  # 238, pas 238.0 ; une demi-journée reste
    for k, b in (("D6", SIX_MOIS), ("D12", UN_AN), ("D24", DEUX_ANS), ("D6s", SIX_MOIS + REFERENCEMENT_J)):
        out[k] = sum(1 for d in delais if d <= b)
    # E4g (13/12/2026) : moyenne des délais des mesures parues, en jours (le Sénat publie une moyenne, non une médiane)
    out["moy"] = round(sum(delais) / len(delais), 2) if delais else None
    return out


def sen_delai_jours(texte: str) -> tuple:
    """« <m> mois et <j> jour(s) » du Sénat -> (m, j). La convention de mois du Sénat n'est pas écrite (il publie aussi
    « 6 mois et 30 jours », impossible avec des mois de 30 jours) : l'équivalent en jours se donne à 30 j et à MOIS_J."""
    mm = re.fullmatch(r"(\d+) mois et (\d+) jours?", texte)
    if not mm:
        raise Arret("E4g : delai du Senat illisible : %r" % texte)
    return int(mm.group(1)), int(mm.group(2))


def verifier_delai_senat(cit: dict, delais: dict, e4: dict, dates_p: dict) -> dict:
    """E4g : citation lue (A7), session et délai liés dans un fragment de la citation, moyenne calculée sur des délais
    entiers. Aucune égalité attendue : champs différents (le Sénat compte les arrêtés, exclut différées et éventuelles,
    arrête ses comptes au 31 mars suivant la session ; le baromètre court jusqu'au relevé et au référencement de l'acte)."""
    out = {}
    for s, (cle, texte, fragment) in SEN_DELAI.items():
        c = cit.get(cle)
        if c is None or norm(fragment) not in c or s not in fragment or texte not in fragment:
            raise Arret("E4g : %s : delai « %s » non lie a sa session dans la citation %s" % (s, texte, cle))
        m, j = sen_delai_jours(texte)
        d = delais[s]
        if not d or not all(isinstance(x, int) and x >= 0 for x in d) or len(d) != e4[s]["P"]:
            raise Arret("E4g : %s : moyenne non calculable sur des delais entiers (%d delais, %d mesures P)"
                        % (s, len(d), e4[s]["P"]))
        moy = sum(d) / len(d)
        sen_j = m * MOIS_J + j
        # E4j (13/12/2026, second tour du juge) : la page écrit que la moyenne du baromètre est plus longue que le délai du
        # Sénat ; elle doit l'être pour chaque session, même avec des mois de 31 jours.
        if not moy > max(m * 31 + j, sen_j):
            raise Arret("E4j : %s : moyenne du barometre (%.0f j) pas plus longue que le delai du Senat (%s) : la page "
                        "dit « plus longue »" % (s, moy, texte))
        # Témoin du mécanisme (sans garde) : le Sénat arrête ses comptes au 31 mars suivant la session ; à date d'arrêt
        # égale, on ne garde que les mesures référencées au plus REFERENCEMENT_J jours après ce 31 mars.
        arret = date_iso("%d-03-31" % (int(s[5:]) + 1))
        avant = [x for x, dl in zip(d, dates_p[s]) if x <= (arret - date_iso(dl)).days + REFERENCEMENT_J]
        out[s] = {"texte": texte, "citation": cle, "document": CITATIONS[cle][0], "mois": m, "jours": j,
                  "senat_j_mois_30": m * 30 + j, "senat_j_mois_30_4375": round(sen_j, 2),
                  "moyenne_barometre_j": round(moy, 2), "n_mesures": len(d),
                  "ecart_j": round(moy - sen_j, 1),
                  "arret_senat": "31/03/%d" % (int(s[5:]) + 1),
                  "moyenne_avant_arret_senat_j": round(sum(avant) / len(avant), 2) if avant else None,
                  "n_mesures_avant_arret_senat": len(avant),
                  "ecart_avant_arret_j": round(sum(avant) / len(avant) - sen_j, 1) if avant else None}
    return out


def exceptions_moitie(lignes: dict) -> list:
    """Sessions où AU MOINS la moitié des mesures à prendre ont paru dans les six mois (2·D6 ≥ P + A) : la moitié exacte
    est une exception, « moins de la moitié » ne s'y dit pas."""
    return [s for s, x in lignes.items() if 2 * x["D6"] >= x["den"]]


def mois_median(med: float, delais: list) -> int:
    """E4e : m tel que « la moitié des mesures prises ont attendu plus de m mois » soit vrai et s'écrive en lettres."""
    m = int(med // MOIS_J)
    if not 1 <= m <= 16:
        raise Arret("E4e : mediane %s j = %d mois entiers : hors de 1 a 16, ne s'ecrit plus en lettres" % (med, m))
    if not med > m * MOIS_J or 2 * sum(1 for d in delais if d > m * MOIS_J) < len(delais):
        raise Arret("E4e : « la moitie des mesures prises ont attendu plus de %d mois » faux (mediane %s j)" % (m, med))
    return m


def _nombre_fr(s: str) -> int:
    return int(s.replace(" ", ""))


def verifier_temoin(S: dict) -> dict:
    """E4b : le témoin du producteur. Le fichier complet des mesures (résumé par extraire_sources.py) est celui de
    l'extrait et du relevé ; NOS règles, rejouées sur ses délais, retrouvent les indicateurs que le producteur publie."""
    T = S["temoin"]
    if T.get("version") != RELEVE:
        raise Arret("E4b : temoin du producteur du %s, releve du %s" % (T.get("version"), RELEVE))
    m = re.search(r"sha256 ([0-9a-f]{64}) ; (\d+) mesures au fichier complet", S["tetes"][1])
    if not m or (T.get("sha256"), T.get("lignes")) != (m.group(1), int(m.group(2))):
        raise Arret("E4b : temoin et extrait des mesures ne viennent pas du meme fichier complet")
    if S["stat_sha"] != STAT_SHA:
        raise Arret("E4b : page de statistiques archivee : empreinte %s, attendue %s" % (S["stat_sha"][:12], STAT_SHA[:12]))
    st = S["stat"]
    for x in STAT_ATTENDU:
        if x not in st:
            raise Arret("E4b : page de statistiques : %r introuvable" % x)
    nb3 = r"(\d{1,3}(?: \d{3})*)"
    mN = re.search(nb3 + r" mesures ; " + nb3 + r" mesures appliquées \(\d+ % \) ; " + nb3 + r" mesures non appliquées", st)
    mP = re.search(r"(\d+) % des mesures appliquées dans un délai de 6 mois", st)
    mM = re.search(r"Délai médian : ((\d+) mois et (\d+) jours)", st)
    if not (mN and mP and mM):
        raise Arret("E4b : page de statistiques : mesures, part a six mois ou delai median illisible")
    N, N_app, N_non = (_nombre_fr(mN.group(i)) for i in (1, 2, 3))
    pct, mois, jours = int(mP.group(1)), int(mM.group(2)), int(mM.group(3))
    hist = T["histogramme_delais_appliquees"]
    delais = sorted(int(d) for d, n in hist.items() for _ in range(n))
    if (len(delais) != T["appliquees_avec_delai"] or T["appliquees_avec_delai"] + T["appliquees_sans_delai"] != T["appliquees"]
            or sum(T["etats"].values()) != T["lignes"]):
        raise Arret("E4b : temoin : appliquees != avec delai + sans delai, ou etats != lignes du fichier complet")
    # 13/12/2026 : les appliquées du témoin se partagent comme dans le champ, avec délai (P) et sans délai (U) ; ETATS_DEN
    # décide seul lesquelles entrent au dénominateur, pour le témoin comme pour le champ.
    k = comptes_delais(delais, {"P": T["appliquees_avec_delai"], "U": T["appliquees_sans_delai"], "A": T["en_attente"],
                                "S": T["sans_objet"]})
    if (k["D6"], k["med"]) != (T["appliquees_delai_au_plus_six_mois"], T["mediane_delai_appliquees_j"]):
        raise Arret("E4b : temoin rejoue par le generateur (%d au plus %d j, mediane %s) != extracteur (%d, %s)"
                    % (k["D6"], SIX_MOIS, k["med"], T["appliquees_delai_au_plus_six_mois"], T["mediane_delai_appliquees_j"]))
    if k["den"] != N:
        raise Arret("E4b : mesures a prendre selon nos regles %d, le producteur publie %d mesures : nos regles ne sont plus "
                    "les siennes" % (k["den"], N))
    if (T["appliquees"], T["en_attente"]) != (N_app, N_non):
        raise Arret("E4b : appliquees %d et en attente %d, le producteur publie %d et %d"
                    % (T["appliquees"], T["en_attente"], N_app, N_non))
    if round(100 * k["D6"] / k["den"]) != pct:
        raise Arret("E4b : %d / %d au plus %d j = %.1f %%, le producteur publie %d %%"
                    % (k["D6"], k["den"], SIX_MOIS, 100 * k["D6"] / k["den"], pct))
    cible = mois * MOIS_J + jours
    if abs(k["med"] - cible) > 5:
        raise Arret("E4b : mediane %s j, le producteur publie %d mois et %d jours (%.1f j)" % (k["med"], mois, jours, cible))
    d183 = sum(n for d, n in hist.items() if int(d) <= SIX_MOIS + 1)  # pour la ligne de garde : convention dite
    return {"N": N, "appliquees": N_app, "non_appliquees": N_non, "pct": pct, "mois": mois, "jours": jours,
            "med_texte": mM.group(1), "cible_j": cible, "D6": k["D6"], "med": k["med"], "den": k["den"],
            "sans_objet": T["sans_objet"], "appliquees_sans_delai": T["appliquees_sans_delai"], "lignes": T["lignes"],
            "sha256": T["sha256"], "pct_183": round(100 * d183 / k["den"]), "D183": d183}


# ------------------------------------------------------------------ calcul et gardes
# Commissions permanentes de l'Assemblée nationale (libellé du baromètre -> nom court FR, EN) ; « speciale » regroupe les
# commissions spéciales, une par loi. Toute autre valeur arrête (C0).
COMMISSIONS = {
    "lois": ("Commission des lois constitutionnelles", "des lois", "Law"),
    "sociales": ("Commission des affaires sociales", "des affaires sociales", "Social Affairs"),
    "economiques": ("Commission des affaires économiques", "des affaires économiques", "Economic Affairs"),
    "finances": ("Commission des finances", "des finances", "Finance"),
    "developpement": ("Commission du développement durable", "du développement durable", "Sustainable Development"),
    "culturelles": ("Commission des affaires culturelles", "des affaires culturelles", "Cultural Affairs and Education"),
    "defense": ("Commission de la défense", "de la défense", "Defence"),
    "etrangeres": ("Commission des affaires étrangères", "des affaires étrangères", "Foreign Affairs"),
    "speciale": ("Commission spéciale", "spéciales", "special"),
}


def classe_mesure(etat: str, acte: str) -> str:
    """Classe d'une mesure, une seule règle pour le champ et pour le bloc 2025-2026 : P appliquée avec un identifiant
    d'acte, U appliquée sans identifiant ou état inconnu, A en attente, S sans objet."""
    if etat == "appliqué":
        return "P" if acte.strip() else "U"
    return {"en attente d'application": "A", "sans objet": "S"}.get(etat, "U")


def predicats_statut(directe: bool, sans_ech: bool, na: int, napp: int, att: int) -> dict:
    """Les quatre statuts d'une loi (A8), définis séparément ; une loi doit en vérifier un et un seul."""
    return {"directe": directe, "sans_echeancier": sans_ech, "attente": att > 0,
            "toutes": not directe and not sans_ech and na > 0 and att == 0 and napp == na}


def date_iso(d: str):
    import datetime
    return datetime.date(int(d[:4]), int(d[5:7]), int(d[8:10]))


def bloc_2526(S: dict) -> dict:
    """A2-2526 : session 2025-2026, HORS du champ de la page (extrait séparé), comptée avec les règles du champ : dates de
    la session, « hors conventions » (drapeau du producteur ET définition par le titre, dans les deux sens), cohérence loi
    par loi lois/mesures, statut unique ; lois de moins de SIX_MOIS jours au relevé. Aucune part à six mois."""
    L, M = S["lois_2526"], S["mesures_2526"]
    h, hm = L[0], M[0]
    iConv, iDir, iSE = (h.index("Loi autorisant la ratification d'accords internationaux"), h.index("Loi d'application directe"),
                        h.index("Loi sans échéancier"))
    iNa, iNapp = h.index("Nombre de mesures à appliquer"), h.index("Nombre de mesures appliquées")
    iEtat, iActe = hm.index("État"), hm.index("Identifiant décret")
    hors = [l[0] for l in L[1:] if session(l[0]) != "2025-2026"]
    if hors:
        raise Arret("A2-2526 : %d loi(s) du bloc hors de la session 2025-2026 (%s)" % (len(hors), hors[0]))
    champ, conv = {}, 0
    for l in L[1:]:
        if l[iConv] == "oui":
            conv += 1
            if not CONV_TITRE.search(l[1]):
                raise Arret("A2-2526 : convention ecartee dont le titre n'autorise ni ratification, ni approbation, ni "
                            "adhesion : %s" % l[1][:60])
            continue
        if CONV_TITRE.search(l[1]):
            raise Arret("A2-2526 : loi retenue dont le titre autorise une ratification, une approbation ou une adhesion : %s"
                        % l[1][:60])
        champ[l[2]] = {"date": l[0], "directe": l[iDir] == "oui", "sans_ech": l[iSE] == "oui", "na": int(l[iNa]),
                       "napp": int(l[iNapp]), "titre": l[1]}
    if len(L) - 1 != len(champ) + conv:
        raise Arret("A2-2526 : bloc %d lois != retenues %d + conventions %d" % (len(L) - 1, len(champ), conv))
    cl, par_loi = collections.Counter(), collections.defaultdict(collections.Counter)
    for m in M[1:]:
        if m[1] not in champ:  # même règle que A5 dans le champ
            if m[1] in {l[2] for l in L[1:]}:
                raise Arret("A2-2526 : mesure rattachee a une convention ecartee")
            raise Arret("A2-2526 : mesure d'une loi hors du bloc")
        cl[classe_mesure(m[iEtat], m[iActe])] += 1
        par_loi[m[1]][m[iEtat]] += 1
    statut = collections.Counter()
    releve = date_iso("%s-%s-%s" % (RELEVE[6:], RELEVE[3:5], RELEVE[:2]))
    moins6 = []
    for j, v in champ.items():
        pl = par_loi[j]
        if v["na"] != pl["appliqué"] + pl["en attente d'application"] or v["napp"] != pl["appliqué"]:
            raise Arret("A2-2526 : %s : fichier des lois (%d/%d) != mesures (%d appliquees, %d en attente)"
                        % (v["titre"][:40], v["napp"], v["na"], pl["appliqué"], pl["en attente d'application"]))
        vrais = [k for k, b in predicats_statut(v["directe"], v["sans_ech"], v["na"], v["napp"],
                                                pl["en attente d'application"]).items() if b]
        if len(vrais) != 1:
            raise Arret("A2-2526 : %s : %d statut(s) %s" % (v["titre"][:40], len(vrais), vrais))
        statut[vrais[0]] += 1
        if (releve - date_iso(v["date"])).days < SIX_MOIS:
            moins6.append(v["date"])
    return {"N": len(champ), "conventions": conv, "statut": dict(statut), "mesures": sum(cl.values()), "cl": dict(cl),
            "moins6": len(moins6), "moins6_depuis": min(moins6) if moins6 else None, "releve": RELEVE,
            "seuil_j": SIX_MOIS}


def calculer(S: dict) -> tuple[dict, list[str]]:
    g = []
    cc = S["cciv"]["texte"]
    if S["cciv"]["etat"] != "VIGUEUR" or not all(norm(x) in cc for x in (CIT_CCIV, CIT_CCIV_URG, PARAPHRASE_CCIV)):
        raise Arret("A1 : code civil, art. 1 : texte non en vigueur, phrase du report, de l'urgence ou de l'al. 1 introuvable")
    for k, c in CIT_CONST.items():
        if S["const"][k]["etat"] != "VIGUEUR" or norm(c) not in S["const"][k]["texte"]:
            raise Arret("A1 : Constitution %s : texte non en vigueur ou citation introuvable" % k)
    for k, xs in PARAPHRASES.items():
        if not all(norm(x) in S["const"][k]["texte"] for x in xs):
            raise Arret("A1 : Constitution %s : paraphrase sans appui dans le texte" % k)
    try:
        tcen = cen.texte()
        cit_en = {"cit_" + k: cen.citer(a, c, tcen) for k, (a, c) in CONST_EN.items()}
        for a, xs in PARAPHRASES_EN.items():
            for x in xs:
                cen.citer(a, x, tcen)
    except ValueError as e:
        raise Arret("A1 : %s" % e)
    g.append("A1 : Constitution art. 10, 13, 21, 22 et 61 (FR Legifrance, EN Conseil constitutionnel), code civil art. 1 (al. 1 a 3)")
    cit = verifier_citations(S)
    sgg = totaux_sgg(S)
    cce = verifier_ce(S)
    g.append("A10 : %d decisions du Conseil d'Etat (empreintes), %d citations retrouvees mot pour mot ; formule du delai "
             "raisonnable dans %d decisions" % (len(CE), len(CIT_CE), len(PRINCIPE_DANS)))
    ccirc = verifier_circulaire(S)
    g.append("E4f : circulaire du 27/12/2022 (empreinte du fichier archive), %d citations retrouvees mot pour mot" % len(ccirc))
    orig = dict(cit, **cce, **ccirc, cit_cciv=norm(CIT_CCIV), cit_cciv_urg=norm(CIT_CCIV_URG),
                cit_sgg16_def=norm(CIT_SGG["sgg16_def"]), cit_sgg17_def=norm(CIT_SGG["sgg17_def"]))
    for k, tr in TR.items():
        if k not in orig:
            raise Arret("A7 bis : traduction %s sans original" % k)
        if not nombres(tr) <= nombres(orig[k]):
            raise Arret("A7 bis : %s : nombres de la traduction absents de l'original : %s" % (k, nombres(tr) - nombres(orig[k])))
    g.append("A7 : %d citations du Senat, %d extraits du SGG (releve a l'empreinte du navigateur ; totaux recalcules), "
             "%d valeurs de serie retrouvees mot pour mot" % (len(CITATIONS), len(CIT_SGG), len(SERIE) + 1))
    sen5 = verifier_segment(SERIE)
    g.append("A12 : %d definitions, segments contigus ; segment de lecture de %s a %s : %s ; maximum unique %g %% en %s ; une "
             "seule remontee apres lui (%s -> %s, %g -> %g %%)"
             % (len(SEGMENTS), sen5["debut"][0], sen5["fin"][0], ", ".join("%g" % v for _, v in sen5["valeurs"]),
                sen5["max"][1], sen5["max"][0], sen5["remontee"][4], sen5["remontee"][3], sen5["remontee"][1],
                sen5["remontee"][2]))

    # --- E1 : champ
    L = S["lois"]
    h = L[0]
    iD, iT, iJ, iConv, iDir, iSE = 0, 1, 2, h.index("Loi autorisant la ratification d'accords internationaux"), \
        h.index("Loi d'application directe"), h.index("Loi sans échéancier")
    iNa, iNapp = h.index("Nombre de mesures à appliquer"), h.index("Nombre de mesures appliquées")
    iCom = h.index("Libellé de la commission de l'Assemblée saisie au fond")
    champ, ecartees = {}, collections.Counter()
    entree = collections.Counter()
    for l in L[1:]:
        s = session(l[iD])
        entree[s] += 1
        if l[iConv] == "oui":
            ecartees[s] += 1
            continue
        champ[l[iJ]] = {"session": s, "date": l[iD], "directe": l[iDir] == "oui", "sans_ech": l[iSE] == "oui", "na": int(l[iNa]),
                        "napp": int(l[iNapp]), "titre": l[iT], "com": l[iCom].strip()}
    N = collections.Counter(v["session"] for v in champ.values())
    for s in SESSIONS:
        if entree[s] != N[s] + ecartees[s]:
            raise Arret("A2 : %s entre %d != retenu %d + ecarte %d" % (s, entree[s], N[s], ecartees[s]))
    reg = S["registre"]
    rj = {r["jorf"]: r for r in reg}
    if set(rj) != set(champ):
        raise Arret("A2 : registre et champ du barometre different (%d lois hors registre, %d hors champ)"
                    % (len(set(champ) - set(rj)), len(set(rj) - set(champ))))
    hors_def = [l[iT][:50] for l in L[1:] if l[iConv] == "oui" and not CONV_TITRE.search(l[iT])]
    dans_def = [v["titre"][:50] for v in champ.values() if CONV_TITRE.search(v["titre"])]
    if hors_def or dans_def:  # la page définit « hors conventions » par l'objet de la loi
        raise Arret("A2 : « hors conventions » != lois autorisant ratification, approbation ou adhesion : %d ecartee(s) hors "
                    "definition %s, %d loi(s) du champ dans la definition %s" % (len(hors_def), hors_def[:1], len(dans_def),
                                                                                dans_def[:1]))
    g.append("A2 : %d lois au champ, %d conventions ecartees (toutes, et elles seules, autorisent ratification, approbation "
             "ou adhesion), registre identique loi par loi" % (len(champ), sum(ecartees.values())))

    # --- E1 : classements
    for j, v in champ.items():
        if (rj[j]["directe_baro"] == "oui") != v["directe"]:
            raise Arret("A3 : %s : « directe » du registre != barometre" % rj[j]["num_loi"])
        if v["directe"] and v["na"] != 0:
            raise Arret("A3 : %s classee directe avec %d mesure(s) a appliquer" % (rj[j]["num_loi"], v["na"]))
    E = S["effectifs"]
    Dsen = collections.Counter(r["session"] for r in reg if r["directe_senat"] == "oui")
    for s in SESSIONS[:-1]:
        if Dsen[s] != E[s]["annonces"]["directe"]:
            raise Arret("A3 : %s : Senat %d lois directes au registre, %d annoncees" % (s, Dsen[s], E[s]["annonces"]["directe"]))
    somme = 0
    for k, t in E["2024-2025"]["annonces_commissions"].items():
        m = re.search(r"(\d+|%s) (?:étaient|était) d.application directe" % "|".join(MOTS), t)
        if not m:
            raise Arret("A3 : 2024-2025 : effectif de commission illisible (%s)" % k)
        somme += int(m.group(1)) if m.group(1).isdigit() else MOTS[m.group(1)]
    if not (somme == Dsen["2024-2025"] == 22 and "22 d'entre elles" in cit["cit_802_22"]):
        raise Arret("A3 : 2024-2025 : commissions %d, registre %d, synthese 22" % (somme, Dsen["2024-2025"]))
    g.append("A3 : directes du barometre recalculees = registre ; effectifs du Senat = annonces (2024-2025 : %d par commissions)" % somme)
    lignes = []
    for s in SESSIONS:
        rs = [r for r in reg if r["session"] == s]
        D = sum(1 for r in rs if r["directe_baro"] == "oui" and r["directe_senat"] == "oui")
        U = sum(1 for r in rs if r["directe_baro"] != r["directe_senat"])
        if s == "2024-2025":  # « dont 24 » (p. 271) sans liste nominative : 2 lois non identifiées, en U
            U += 24 - Dsen[s]
        Db = sum(1 for r in rs if r["directe_baro"] == "oui")
        lignes.append({"session": s, "N": N[s], "D": D, "U": U, "baro": Db, "senat": Dsen[s],
                       "senat_publie": 24 if s == "2024-2025" else Dsen[s], "conventions": ecartees[s]})
    contraires = [x for x in lignes if 2 * (x["D"] + x["U"]) >= x["N"]]
    if not contraires:
        raise Arret("A4 : la phrase « moins de la moitie » tiendrait dans chaque session : la page dit le contraire, a reecrire")
    ct = contraires[0]
    if not 2 * ct["baro"] > ct["N"]:
        raise Arret("A4 : %s : le barometre seul ne depasse pas la moitie" % ct["session"])
    if any(2 * x["D"] > x["N"] for x in lignes):
        raise Arret("A4 : une majorite inverse serait a dire")
    # Phrase de la page : « Dans <nautres> sessions sur <nsessions>, les lois d'application directe restent sous la moitié,
    # quelle que soit la source ; en <ct>, le baromètre en compte plus de la moitié. »
    if len(contraires) != 1 or any(2 * max(x["baro"], x["senat_publie"], x["D"] + x["U"]) >= x["N"] for x in lignes if x is not ct):
        raise Arret("A4 : « dans les autres sessions, sous la moitie quelle que soit la source » faux")
    ndesacc = sum(1 for r in reg if r["directe_baro"] != r["directe_senat"])
    g.append("A4 : %s : barometre %d/%d, seule session au-dessus de la moitie ; %d lois classees differemment"
             % (ct["session"], ct["baro"], ct["N"], ndesacc))

    # --- E2 : mesures
    M = S["mesures"]
    hm = M[0]
    iLoi, iEtat, iActe, iObs, iObj, iDP = 1, hm.index("État"), hm.index("Identifiant décret"), \
        hm.index("Objectif initial de publication, observations"), hm.index("Objet"), hm.index("Date prévue")
    if "Délai d'application (en jours)" not in hm:
        raise Arret("E4a : colonne « Delai d'application (en jours) » absente du fichier des mesures")
    iDel = hm.index("Délai d'application (en jours)")
    delais = collections.defaultdict(list)   # E4 : délais publiés des mesures P, par session
    dates_p = collections.defaultdict(list)  # E4g : date de la loi de chaque mesure P, dans l'ordre de delais
    delai_illisible = []
    cl = collections.defaultdict(collections.Counter)
    par_loi = collections.defaultdict(collections.Counter)
    obs_acte = collections.Counter()
    obs_large = 0
    ecartes = []
    tri = collections.Counter()
    nS = 0
    differ_A = collections.Counter()
    differ_sans_date = 0
    A_sans_date = 0
    P_date = 0              # E4i : mesures P dont l'échéancier porte une date prévue
    U_avec_delai = []       # E4a : une mesure U (appliquée sans acte) qui porterait un délai
    cas = []
    for m in M[1:]:
        if m[iLoi] not in champ:
            if m[iLoi] in {l[iJ] for l in L[1:]}:
                raise Arret("A5 : mesure rattachee a une convention ecartee")
            raise Arret("A5 : mesure d'une loi hors extrait")
        s = champ[m[iLoi]]["session"]
        e = m[iEtat]
        c = classe_mesure(e, m[iActe])
        cl[s][c] += 1
        par_loi[m[iLoi]][e] += 1
        if c == "P":  # E4a (vérifiée après les gardes existantes) : délai entier ≥ 0, sinon la mesure est relevée
            v = m[iDel].strip()
            if re.fullmatch(r"\d+", v):
                delais[s].append(int(v))
                dates_p[s].append(champ[m[iLoi]]["date"])
            else:
                delai_illisible.append("%s, mesure n° %s : %r" % (champ[m[iLoi]]["titre"][:40], m[2], v))
            P_date += bool(m[iDP].strip())
        if c == "U" and m[iDel].strip():
            U_avec_delai.append("%s, mesure n° %s : %r" % (champ[m[iLoi]]["titre"][:40], m[2], m[iDel].strip()))
        if c == "S":
            nS += 1
            tri[trier(m[iObs])] += 1
            if LARGE_ACTE.match(m[iObs]):
                obs_large += 1
                if REF_ACTE.match(m[iObs]):
                    obs_acte[s] += 1
                else:
                    motif = [k for k, r in MOTIFS_ECARTES.items() if r.match(m[iObs])]
                    if not motif:
                        raise Arret("A5 bis : observation « sans objet » commencant par un acte, sans reference ni motif nomme : %r"
                                    % m[iObs][:60])
                    ecartes.append({"session": s, "loi": champ[m[iLoi]]["titre"][:60], "observation": m[iObs].strip(),
                                    "motif": motif[0]})
        if c == "A":
            sans_date = not m[iDP].strip()
            A_sans_date += sans_date
            if re.search(r"\bdiff[ée]r[ée]e?s?\b", m[iObs] + " " + m[iObj], re.I):  # pas « différent », « différer »
                differ_A[s] += 1
                differ_sans_date += sans_date
        if champ[m[iLoi]]["titre"].startswith("LOI n° 2025-138 "):
            cas.append((e, m[iObs], m[iLoi]))
    for j, v in champ.items():
        pl = par_loi[j]
        if v["na"] != pl["appliqué"] + pl["en attente d'application"] or v["napp"] != pl["appliqué"]:
            raise Arret("A5 : %s : fichier des lois (%d/%d) != mesures (%d appliquees, %d en attente)"
                        % (rj[j]["num_loi"], v["napp"], v["na"], pl["appliqué"], pl["en attente d'application"]))
    nmes = len(M) - 1
    if nmes != sum(sum(c.values()) for c in cl.values()):
        raise Arret("A5 : bilan des mesures")
    if obs_large != sum(obs_acte.values()) + len(ecartes):
        raise Arret("A5 bis : filtre large %d != retenu %d + ecarte %d" % (obs_large, sum(obs_acte.values()), len(ecartes)))
    if sum(tri.values()) != nS or tri["acte_en_tete"] != sum(obs_acte.values()):
        raise Arret("A5 bis : tri des « sans objet » : entre %d, classe + indetermine %d ; acte en tete %d != filtre %d"
                    % (nS, sum(tri.values()), tri["acte_en_tete"], sum(obs_acte.values())))
    # Phrase de la page : l'observation dit « le plus souvent » déjà appliquée, base légale modifiée ou aucune mesure nécessaire.
    if not 2 * (tri["deja_appliquee"] + tri["base_legale_modifiee"] + tri["aucune_mesure_necessaire"]) > nS:
        raise Arret("A5 bis : « le plus souvent » (deja appliquee, base legale, aucune mesure) faux : a reecrire")
    # 13/12/2026 (relecture FR, P2 l. 223/227) : la page dit que les écartés « Décret non pris » figurent parmi les
    # observations qui disent qu'un décret n'a pas été pris (tri « mesure_non_prise »).
    hors = [e["observation"][:50] for e in ecartes if trier(e["observation"]) != "mesure_non_prise"]
    if hors:
        raise Arret("A5 bis : %d ecarte(s) « Decret non pris » hors de la regle « mesure non prise » du tri (%r) : « elles "
                    "figurent parmi celles qui disent qu'un decret n'a pas ete pris » faux" % (len(hors), hors[0]))
    g.append("A5 : %d mesures, N = P + A + S + U ; coherence loi par loi avec le fichier des lois du meme producteur" % nmes)
    g.append("A5 bis : « sans objet » commencant par un acte : %d = %d references + %d ecartes a motif nomme ; tri : %d = "
             "%d classes + %d indetermines ; les %d ecartes parmi les %d « mesure non prise »"
             % (obs_large, sum(obs_acte.values()), len(ecartes), nS, nS - tri["indetermine"], tri["indetermine"],
                len(ecartes), tri["mesure_non_prise"]))

    # --- A8 : statut des lois, quatre prédicats définis séparément
    statut = collections.defaultdict(collections.Counter)
    statut_loi = {}
    for j, v in champ.items():
        att = par_loi[j]["en attente d'application"]
        pred = predicats_statut(v["directe"], v["sans_ech"], v["na"], v["napp"], att)
        vrais = [k for k, b in pred.items() if b]
        if len(vrais) != 1:
            raise Arret("A8 : %s : %d statut(s) %s" % (rj[j]["num_loi"], len(vrais), vrais))
        statut[v["session"]][vrais[0]] += 1
        statut_loi[j] = vrais[0]
    for s in SESSIONS:
        if sum(statut[s].values()) != N[s]:
            raise Arret("A8 : %s : statuts %d != champ %d" % (s, sum(statut[s].values()), N[s]))
    tse = sum(statut[s]["sans_echeancier"] for s in SESSIONS)
    if tse != 1:  # la page écrit « une n'avait pas d'échéancier »
        raise Arret("A8 : %d lois sans echeancier : la phrase « une n'avait pas d'echeancier » est a reecrire" % tse)
    m36 = re.search(r"sur (\d+) étaient", cit["cit_802_36"])
    if not m36 or int(m36.group(1)) != N["2024-2025"]:
        raise Arret("A8 : 2024-2025 : le Senat compte %s lois, le barometre %d : « sur les memes lois » faux"
                    % (m36.group(1) if m36 else "?", N["2024-2025"]))
    g.append("A8 : statut des lois : chaque loi dans un seul des quatre statuts, somme = champ par session ; 2024-2025 : %d lois "
             "dans les deux sources" % N["2024-2025"])
    # A8 bis (passe B2, panel « après » ; libellé requalifié en B3) : part des lois en attente parmi les lois que le baromètre
    # classe avec au moins une mesure à prendre, en attente ou prise (en attente + toutes reçues ; la loi sans échéancier hors
    # des deux). Rapport entre deux catégories du baromètre à la date du relevé, pas un besoin initial de mesures : une loi
    # classée « sans mesure à prendre » peut en avoir prévu une (2025-138, garde A6).
    # Phrase de la page : « soit <pct> : environ une sur deux ».
    l_att = sum(statut[s]["attente"] for s in SESSIONS)
    l_mes = l_att + sum(statut[s]["toutes"] for s in SESSIONS)
    if not 0.45 <= l_att / l_mes <= 0.55:
        raise Arret("A8 bis : %d lois en attente sur %d classees avec au moins une mesure a prendre (%.1f %%) : « environ une "
                    "sur deux » faux"
                    % (l_att, l_mes, 100 * l_att / l_mes))
    g.append("A8 bis : %d lois en attente sur %d classees avec au moins une mesure a prendre, en attente ou prise (%.1f %%), "
             "« environ une sur deux »"
             % (l_att, l_mes, 100 * l_att / l_mes))

    if not (cas and all(e == "sans objet" and re.match(r"\s*Arr[êe]t[ée] du", o) for e, o, _ in cas)
            and statut_loi[cas[0][2]] == "directe"):
        raise Arret("A6 : cas 2025-138 : le barometre ne la porte plus « sans objet » avec un arrete, ou la loi n'est plus "
                    "« sans mesure a prendre » : texte a revoir")
    g.append("A6 : 2025-138 : %d mesure(s) « sans objet » portant un arrete au barometre, loi sans mesure a prendre ; "
             "en attente au SGG (bilan au %s)" % (len(cas), SGG_DATE[2]))
    # A3 bis (13/12/2026, relecture _R1a, P2-3) : les lois « sans mesure à prendre » se partagent entre celles dont
    # l'échéancier n'inscrit aucune mesure et celles dont toutes les mesures sont « sans objet » (contre-exemple possible :
    # 2025-138) ; toute autre composition arrête.
    dirs = [j for j, s_ in statut_loi.items() if s_ == "directe"]
    dir_vide = [j for j in dirs if not sum(par_loi[j].values())]
    dir_so = [j for j in dirs if sum(par_loi[j].values()) and set(par_loi[j]) == {"sans objet"}]
    if len(dir_vide) + len(dir_so) != len(dirs):
        autre = [j for j in dirs if j not in dir_vide and j not in dir_so]
        raise Arret("A3 bis : %d loi(s) « sans mesure a prendre » ni vides ni toutes « sans objet » : %s %s"
                    % (len(autre), rj[autre[0]]["num_loi"], dict(par_loi[autre[0]])))
    g.append("A3 bis : %d lois sans mesure a prendre = %d sans aucune mesure inscrite + %d dont toutes les mesures sont "
             "« sans objet »" % (len(dirs), len(dir_vide), len(dir_so)))
    tot = collections.Counter()
    for s in SESSIONS:
        tot.update(cl[s])
    if not tot["A"] > 0 or not cl["2017-2018"]["A"] > 0:
        raise Arret("A5 : « des mesures attendent encore » faux")

    # --- A9 : « + 4 points » du Sénat en 2024-2025
    v66 = int(re.search(r"(\d+) % \(\+ (\d+) points\)", cit["cit_802_66"]).group(1))
    p4 = int(re.search(r"\(\+ (\d+) points\)", cit["cit_802_66"]).group(1))
    v62 = int(re.search(r"s'élève à (\d+) %", cit["cit_2324_62"]).group(1))
    v59 = [v for s, v, *_ in SERIE if s == "2023-2024"][0]
    if v66 - v62 != p4 or v62 == v59:
        raise Arret("A9 : « + %d points » : %d - %d ; taux 2023-2024 de la serie %g" % (p4, v66, v62, v59))
    g.append("A9 : « + %d points » = %d - %d (2023-2024 hors mesures differees), et non %d - %g" % (p4, v66, v62, v66, v59))

    # --- A2-2526 (13/12/2026) : session 2025-2026, hors du champ de la page, mêmes règles
    b26 = bloc_2526(S)
    g.append("A2-2526 : session 2025-2026 hors champ : %d lois hors conventions (%d conventions ecartees, definition tenue "
             "dans les deux sens), statuts %s, %d mesures %s, coherence loi par loi ; %d lois de moins de %d j au %s"
             % (b26["N"], b26["conventions"], b26["statut"], b26["mesures"], b26["cl"], b26["moins6"], SIX_MOIS, RELEVE))

    # --- C0-C3 (06/11/2026, question de deux lecteurs : « de quoi parlent les lois en attente ? ») : commission de
    # l'Assemblée saisie au fond, telle que le baromètre la donne pour chaque loi ; le domaine du texte, non un thème
    # inventé ni le ministère chargé des mesures.
    com_l, com_m = collections.Counter(), collections.Counter()
    for j, stt in statut_loi.items():
        if stt != "attente":
            continue
        c = champ[j]["com"]
        cle = next((k for k, (debut, _f, _e) in COMMISSIONS.items() if c.startswith(debut)), None)
        if cle is None:
            raise Arret("C0 : commission saisie au fond inconnue ou absente pour %s : %r" % (rj[j]["num_loi"], c))
        com_l[cle] += 1
        com_m[cle] += par_loi[j]["en attente d'application"]
    # C1 : conservation. Pour les lois, identité par construction ; pour les mesures, deux chemins du même fichier. Elle ne
    # témoigne de rien d'indépendant (aucune mutation propre) : elle empêche une perte silencieuse au regroupement.
    if sum(com_l.values()) != l_att or sum(com_m.values()) != tot["A"]:
        raise Arret("C1 : commissions : %d lois et %d mesures, contre %d lois en attente et %d mesures en attente"
                    % (sum(com_l.values()), sum(com_m.values()), l_att, tot["A"]))
    rang = sorted(com_l, key=lambda k: -com_l[k])  # brut-ok: comptes entiers, rang publié avec ses valeurs
    top = rang[:4]
    if "speciale" in top or 2 * sum(com_l[k] for k in top) <= l_att or (len(rang) > 4 and com_l[rang[3]] == com_l[rang[4]]):
        raise Arret("C2 : « relevent surtout de quatre commissions » faux ou ambigu : %s" % [(k, com_l[k]) for k in rang])
    rm = sorted(com_m, key=lambda k: -com_m[k])  # brut-ok: comptes entiers
    if rm[0] == "speciale" or com_m[rm[0]] == com_m[rm[1]]:
        raise Arret("C3 : « en porte la plus grande part » faux ou partage : %s" % [(k, com_m[k]) for k in rm[:3]])
    g.append("C0-C3 : %d lois en attente par commission saisie au fond (%s) ; %d mesures, plus grande part : %s (%d)"
             % (l_att, ", ".join("%s %d" % (k, com_l[k]) for k in rang), tot["A"], rm[0], com_m[rm[0]]))

    # --- E4 : délai de parution des mesures (protocole du 13/12/2026). Placé après les gardes existantes : leurs mutations
    # arrêtent toujours sur leur garde ; les mutations E4 ne touchent que les délais, le témoin et la circulaire.
    if delai_illisible:
        raise Arret("E4a : %d mesure(s) appliquee(s) avec acte sans delai entier publie, dont %s"
                    % (len(delai_illisible), delai_illisible[0]))
    for s in SESSIONS:
        if len(delais[s]) != cl[s].get("P", 0):
            raise Arret("E4a : %s : %d delais lus pour %d mesures appliquees avec acte" % (s, len(delais[s]), cl[s].get("P", 0)))
    if U_avec_delai:  # les U du champ doivent être les « appliquées sans délai » du témoin (E4b)
        raise Arret("E4a : %d mesure(s) appliquee(s) sans acte avec un delai publie, dont %s : U n'est plus « appliquee sans "
                    "delai », le temoin ne vaut plus pour le denominateur" % (len(U_avec_delai), U_avec_delai[0]))
    g.append("E4a : %d mesures appliquees avec acte, chacune avec un delai entier publie ; delais lus = P dans chaque session ; "
             "%d appliquees sans acte (U), aucune avec un delai" % (tot["P"], tot.get("U", 0)))
    tem = verifier_temoin(S)
    g.append("E4b : temoin du producteur (fichier complet du %s, %d mesures, meme empreinte que l'extrait) : nos regles "
             "retrouvent %d = %d appliquees + %d en attente (« sans objet » hors du compte, %d), %d au plus %d j = %d %% "
             "(publie %d %%), mediane %s j pour « %s » (%.1f j) ; a %d j : %d %% aussi (convention dite)"
             % (RELEVE, tem["lignes"], tem["den"], tem["appliquees"], tem["non_appliquees"], tem["sans_objet"], tem["D6"],
                SIX_MOIS, round(100 * tem["D6"] / tem["den"]), tem["pct"], tem["med"], tem["med_texte"], tem["cible_j"],
                SIX_MOIS + 1, tem["pct_183"]))
    e4 = {s: comptes_delais(delais[s], cl[s]) for s in SESSIONS}
    tous = sorted(d for s in SESSIONS for d in delais[s])
    e4_tot = comptes_delais(tous, tot)
    # Phrase de la page : « dans <k> sessions sur <n>, moins de la moitié des mesures à prendre ont paru dans les six mois ;
    # seule exception, <session> (<pct>) ».
    exc = exceptions_moitie(e4)
    if len(exc) != 1:
        raise Arret("E4c : %d session(s) ou au moins la moitie des mesures a prendre ont paru dans les six mois (%s) : la "
                    "phrase « seule exception » est a reecrire" % (len(exc), ", ".join(exc) or "aucune"))
    g.append("E4c : %s seule session a au moins la moitie dans les six mois (%d/%d) ; %d sessions sous la moitie"
             % (exc[0], e4[exc[0]]["D6"], e4[exc[0]]["den"], len(SESSIONS) - 1))
    # Phrase de la page : « environ une sur trois » (total des huit sessions).
    p6 = e4_tot["D6"] / e4_tot["den"]
    if not 0.30 <= p6 <= 0.36:
        raise Arret("E4d : %d / %d = %.1f %% dans les six mois : « environ une sur trois » faux"
                    % (e4_tot["D6"], e4_tot["den"], 100 * p6))
    g.append("E4d : %d / %d = %.1f %% dans les six mois, « environ une sur trois »" % (e4_tot["D6"], e4_tot["den"], 100 * p6))
    # Phrase de la page : « la moitié des mesures prises ont attendu plus de <m> mois ».
    mois = mois_median(e4_tot["med"], tous)
    g.append("E4e : mediane %s j des %d mesures prises > %d mois (%.1f j) ; au moins la moitie au-dela"
             % (e4_tot["med"], len(tous), mois, mois * MOIS_J))
    # E4g (13/12/2026) : délai moyen publié par le Sénat, confronté à notre moyenne sur les mesures parues de la session.
    sen_d = verifier_delai_senat(cit, delais, e4, dates_p)
    g.append("E4g : delai moyen du Senat lu et lie a sa session pour %d sessions ; nos moyennes sur delais entiers : %s"
             % (len(sen_d), ", ".join("%s %s j (Senat %s)" % (s, round(x["moyenne_barometre_j"]), x["texte"])
                                      for s, x in sen_d.items())))
    # E4h (13/12/2026) : sensibilité à la semaine de référencement ; garde sur le total seulement.
    p6s = e4_tot["D6s"] / e4_tot["den"]
    if not abs(100 * p6s - 100 * p6) < SENSIBILITE_MAX_PTS:
        raise Arret("E4h : a %d j, %.1f %% dans les six mois contre %.1f %% a %d j : ecart de %.1f points, l'ordre de "
                    "grandeur change" % (SIX_MOIS + REFERENCEMENT_J, 100 * p6s, 100 * p6, SIX_MOIS, 100 * (p6s - p6)))
    g.append("E4h : a %d j (six mois + %d j de referencement), %.1f %% contre %.1f %% a %d j : ecart %.1f points (< %d)"
             % (SIX_MOIS + REFERENCEMENT_J, REFERENCEMENT_J, 100 * p6s, 100 * p6, SIX_MOIS, 100 * (p6s - p6),
                SENSIBILITE_MAX_PTS))
    # E4i (13/12/2026, lettre R29/E30) : « que l'échéancier ne donne que pour <x> des <y> mesures parues ».
    if not 2 * P_date < tot["P"]:
        raise Arret("E4i : date prevue pour %d des %d mesures parues : « que l'echeancier ne donne que pour … » faux"
                    % (P_date, tot["P"]))
    g.append("E4i : date prevue pour %d des %d mesures parues (%.1f %%), « ne … que »" % (P_date, tot["P"], 100 * P_date / tot["P"]))

    r = {"com": {"lois": dict(com_l), "mesures": dict(com_m), "rang": rang, "rang_mesures": rm},
         "lignes": lignes, "ct": ct, "ndesacc": ndesacc, "nregistre": len(reg), "conventions": sum(ecartees.values()),
         "cl": {s: dict(cl[s]) for s in SESSIONS}, "tot": dict(tot), "nmes": nmes, "obs_acte": dict(obs_acte),
         "obs_large": obs_large, "ecartes": ecartes, "tri": dict(tri), "nS": nS,
         "differ_A": dict(differ_A), "differ_sans_date": differ_sans_date, "A_sans_date": A_sans_date, "P_date": P_date,
         "cas_2025_138": cas[0][1].strip(), "citations": cit, "cit_ce": cce, "cit_en": cit_en, "sgg": sgg,
         "statut": {s: dict(statut[s]) for s in SESSIONS}, "N": dict(N), "plus4": (v66, v62, p4, v59),
         "cit_circ": ccirc, "sen5": sen5, "b26": b26, "dir_vide": len(dir_vide), "dir_so": len(dir_so),
         "e4": {"sessions": e4, "total": e4_tot, "exception": exc[0], "mois": mois, "temoin": tem,
                "sous_moitie": len(SESSIONS) - len(exc), "senat": sen_d}}
    return r, g


def _cles_communes(r: dict, lang: str) -> dict:
    """Valeurs calculées, mêmes clés dans les deux langues (nombres par langue_generee)."""
    nb = fr if lang == "fr" else en
    lt = lambda n: lg.lettres(n, lang)  # noqa: E731
    def _entier(v):  # 18/11/2026 : « %d » tronquait sans bruit une valeur décimale ; elle arrête désormais
        if float(v) != int(v):
            raise Arret("pct : valeur non entiere %r, que %%d tronquerait" % (v,))
        return int(v)
    pct = (lambda v: "%d %%" % _entier(v)) if lang == "fr" else (lambda v: "%d%%" % _entier(v))
    t, ct, cl, st = r["tot"], r["ct"], r["cl"], r["statut"]
    l25 = r["lignes"][-1]
    tst = collections.Counter()
    for s in SESSIONS:
        tst.update(st[s])
    tri = collections.Counter(r["tri"])
    # E4 (13/12/2026) : parts entières (garde pct), médiane en jours (une décimale seulement si elle tombe sur une
    # demi-journée), mois en lettres (E4e), nombres du producteur lus dans sa page (E4b).
    e4, et, tem = r["e4"]["sessions"], r["e4"]["total"], r["e4"]["temoin"]
    p4 = lambda x, k="D6": pct(round(100 * x[k] / x["den"]))  # noqa: E731
    jours = lambda v: nb(v, 0 if v == int(v) else 1)  # noqa: E731
    def mois_jours_en(m, j):
        return "%d %s and %d %s" % (m, "month" if m == 1 else "months", j, "day" if j == 1 else "days")
    if lang == "fr":
        prod_med = tem["med_texte"]
    else:
        prod_med = mois_jours_en(tem["mois"], tem["jours"])
    # 13/12/2026 (lot promesses-d) : segment de lecture du Sénat (A12), délai du Sénat et nos moyennes (E4g), sensibilité
    # (E4h), session 2025-2026 hors champ (A2-2526). Clés de session compactes (« 2122 » pour 2021-2022), comme e4_1718_pct.
    s5, b26 = r["sen5"], r["b26"]
    court = lambda s: s[2:4] + s[7:9]  # noqa: E731
    sen_d = r["e4"]["senat"]
    jour_entier = lambda v: nb(int(v + 0.5))  # noqa: E731  # moyenne arrondie au jour, demi-jour vers le haut
    delai_senat = {}
    for s, x in sen_d.items():
        delai_senat["sen_delai_" + court(s)] = x["texte"] if lang == "fr" else mois_jours_en(x["mois"], x["jours"])
        delai_senat["e4_moy_" + court(s)] = jour_entier(x["moyenne_barometre_j"])
    return {
        **delai_senat,
        "e4_pct6_189": p4(et, "D6s"),
        "sen5_seg_debut": s5["debut"][0], "sen5_seg_fin": s5["fin"][0], "sen5_seg_debut_val": pct(s5["debut"][1]),
        "sen5_max": pct(s5["max"][1]), "sen5_max_session": s5["max"][0],
        "s2526_N": nb(b26["N"]), "s2526_att": nb(b26["statut"].get("attente", 0)), "s2526_mes": nb(b26["mesures"]),
        "s2526_mes_att": nb(b26["cl"].get("A", 0)), "s2526_mes_app": nb(b26["cl"].get("P", 0)),
        "s2526_moins6": nb(b26["moins6"]),
        "L_dir_vide": nb(r["dir_vide"]), "L_dir_so": lt(r["dir_so"]),
        "e4_d6": nb(et["D6"]), "e4_den": nb(et["den"]), "e4_pct6": p4(et), "e4_pct12": p4(et, "D12"),
        "e4_pct24": p4(et, "D24"), "e4_med_j": jours(et["med"]), "e4_n_delais": nb(et["n_delais"]), "e4_med_mois": lt(r["e4"]["mois"]),
        "e4_sous_moitie": lt(r["e4"]["sous_moitie"]), "e4_nsessions": lt(len(SESSIONS)),
        "e4_exc_session": r["e4"]["exception"], "e4_exc_pct": p4(e4[r["e4"]["exception"]]),
        "e4_1718_pct": p4(e4["2017-2018"]), "e4_2425_pct": p4(e4["2024-2025"]),
        "e4_2425_d6": nb(e4["2024-2025"]["D6"]), "e4_2425_den": nb(e4["2024-2025"]["den"]),
        "e4_prod_mesures": nb(tem["N"]), "e4_prod_pct": pct(tem["pct"]), "e4_prod_med": prod_med,
        **{"com%d" % (i + 1): COMMISSIONS[k][1 if lang == "fr" else 2] for i, k in enumerate(r["com"]["rang"][:4])},
        **{"com%d_n" % (i + 1): nb(r["com"]["lois"][k]) for i, k in enumerate(r["com"]["rang"][:4])},
        "com_m": COMMISSIONS[r["com"]["rang_mesures"][0]][1 if lang == "fr" else 2],
        "com_m_n": nb(r["com"]["mesures"][r["com"]["rang_mesures"][0]]),
        "nmes": nb(r["nmes"]), "P": nb(t.get("P", 0)), "A": nb(t.get("A", 0)), "S": nb(t.get("S", 0)), "U": nb(t.get("U", 0)),
        "A_pct": nb(100 * t.get("A", 0) / r["nmes"], 1),
        "A_1718": nb(cl["2017-2018"].get("A", 0)), "N_1718": nb(sum(cl["2017-2018"].values())),
        "A_2425": nb(cl["2024-2025"].get("A", 0)), "N_2425": nb(sum(cl["2024-2025"].values())),
        "differ_A": nb(sum(r["differ_A"].values())), "differ_1819": nb(r["differ_A"].get("2018-2019", 0)),
        "differ_1920": nb(r["differ_A"].get("2019-2020", 0)), "differ_sans_date": nb(r["differ_sans_date"]),
        "A_sans_date": nb(r["A_sans_date"]),
        "obs_acte": nb(sum(r["obs_acte"].values())), "obs_acte_2425": nb(r["obs_acte"].get("2024-2025", 0)),
        "obs_large": nb(r["obs_large"]), "obs_ecartes": lt(len(r["ecartes"])),
        "nS": nb(r["nS"]), "tri_deja": nb(tri["deja_appliquee"]), "tri_base": nb(tri["base_legale_modifiee"]),
        "tri_acte": nb(tri["acte_en_tete"]), "tri_aucune": nb(tri["aucune_mesure_necessaire"]),
        "tri_event": nb(tri["mesure_eventuelle_non_utilisee"]), "tri_nonprise": lt(tri["mesure_non_prise"]),
        "tri_indet": nb(tri["indetermine"]),
        "cas_2025_138": r["cas_2025_138"],
        "nlois": nb(r["nregistre"]), "conventions": nb(r["conventions"]), "ndesacc": nb(r["ndesacc"]),
        "ct_session": ct["session"], "ct_baro": nb(ct["baro"]), "ct_senat": nb(ct["senat"]), "ct_N": nb(ct["N"]),
        "s25_baro": nb(l25["baro"]), "s25_senat": nb(l25["senat"]), "s25_publie": nb(l25["senat_publie"]),
        "s25_N": nb(l25["N"]),
        # L_se (13/12/2026, décision de la session : la somme du chapô se fait) : accordé à « loi » en français (« une ») ;
        # A8 arrête si les lois sans échéancier ne sont plus une, la phrase « … et une n'avait pas d'échéancier » étant au
        # singulier.
        "L_dir": nb(tst["directe"]), "L_att": nb(tst["attente"]), "L_tout": nb(tst["toutes"]),
        "L_se": "une" if lang == "fr" and tst["sans_echeancier"] == 1 else lt(tst["sans_echeancier"]),
        "P_date": nb(r["P_date"]),
        "L_mes": nb(tst["attente"] + tst["toutes"]),
        "L_att_pct_mes": pct(round(100 * tst["attente"] / (tst["attente"] + tst["toutes"]))),
        "L_att_1718": nb(st["2017-2018"].get("attente", 0)), "L_N_1718": nb(r["N"]["2017-2018"]),
        "s25_dir": nb(st["2024-2025"].get("directe", 0)), "s25_tout": nb(st["2024-2025"].get("toutes", 0)),
        "s25_dirtout": nb(st["2024-2025"].get("directe", 0) + st["2024-2025"].get("toutes", 0)),
        "nsessions": lt(len(SESSIONS)), "nautres": lt(len(SESSIONS) - 1), "nsegments": lt(len(SEGMENTS)),
        # sen5_debut : début de la BAISSE (= maximum, 2017-2018), valeur inchangée pour la phrase en place (« de 2017-2018
        # à 2023-2024, la série confirme la baisse, de 78 % à 59 % ») ; le début du segment est sen5_seg_debut(_val).
        "sen5_debut": pct(s5["max"][1]), "sen5_fin": pct(s5["fin"][1]),
        "sen5_de": pct(s5["remontee"][1]), "sen5_a": pct(s5["remontee"][2]), "sen5_session": s5["remontee"][3],
        "sen5_session_de": s5["remontee"][4],
        "sgg16_taux": pct(r["sgg"]["sgg16"]["taux"]), "sgg17_taux": pct(r["sgg"]["sgg17"]["taux"]),
        "sgg16_n": nb(r["sgg"]["sgg16"]["mesures"]), "sgg17_n": nb(r["sgg"]["sgg17"]["mesures"]),
        "s1718_hd": pct(int(re.search(r"- (\d+) % si on exclut", r["citations"]["cit_senat_1718"]).group(1))),
        "sgg1718": pct(int(re.search(r"taux d'application de (\d+) %", r["citations"]["cit_sgg_1718"]).group(1))),
        "plus4": nb(r["plus4"][2]), "s2324_hd": pct(r["plus4"][1]), "s2324": pct(r["plus4"][3]), "s2425": pct(r["plus4"][0]),
    }


def affichage(r: dict) -> dict:
    A = _cles_communes(r, "fr")
    A.update({
        "releve": RELEVE,
        # 17/11/2026 (lot promesses-b, relecture P1-7) : deux pages du Sénat lues le 12/10, la décision n° 471646 le 06/11
        # 13/12/2026 (lettre, anomalie 6) : dix pages des rapports du Sénat lues le 13/12/2026 (meta.dates)
        "releve_le": RELEVE + " (baromètre de l'application des lois) ; rapports du Sénat lus les 06/10, 12/10 et 13/12/2026 ; "
                     "bilan du SGG au 30/06/2026, page lue le 05/11/2026 ; décisions du Conseil d'État lues les 12/10 et "
                     "06/11/2026",
    })
    for k, cle in (("senat_1819", "cit_senat_1819"), ("sgg_1819", "cit_sgg_1819")):
        m = re.search(r"(\d+(?:,\d+)?) %", r["citations"][cle])
        A[k] = m.group(1) + " %"
    A.update(r["citations"])
    A.update(r["cit_ce"])
    A.update(r["cit_circ"])
    A["cit_cciv"] = norm(CIT_CCIV)
    A["cit_cciv_urg"] = norm(CIT_CCIV_URG)
    for k, c in CIT_CONST.items():
        A["cit_" + k] = norm(c)
    A["cit_sgg16_def"] = norm(CIT_SGG["sgg16_def"])
    A["cit_sgg17_def"] = norm(CIT_SGG["sgg17_def"])
    A.update({k + "_tr": v for k, v in TR.items()})
    return A


def affichage_en(r: dict, A_fr: dict) -> dict:
    A = _cles_communes(r, "en")
    A.update({
        "releve": RELEVE_EN,
        "releve_le": RELEVE_EN + " (barometer of the application of laws); Senate reports read on 6 and 12 October and "
                                 "13 December 2026; "
                     "General Secretariat of the Government report at 30 June 2026, page read on 5 November 2026; Conseil "
                     "d'État decisions read on 12 October and 6 November 2026",
    })
    for k in ("senat_1819", "sgg_1819"):
        A[k] = A_fr[k].replace(" ", "").replace(",", ".")
    const = {"cit_" + k for k in CONST_EN}
    for k, v in A_fr.items():  # citations françaises : l'original, suivi de sa traduction (_tr)
        if k.startswith("cit_") and k not in const:
            A[k] = v
    A.update(r["cit_en"])
    A.update({k + "_tr": v for k, v in TR.items()})
    return A


STATUTS = ("attente", "toutes", "directe", "sans_echeancier")


def segments_delai(x: dict) -> list:
    """Parts d'une barre de la figure des délais, dans l'ordre : au plus six mois, six mois à un an, un à deux ans, plus
    de deux ans, appliquées sans délai publié (U), encore en attente. Somme = mesures à prendre (P + U + A) ; arrêt sinon."""
    segs = [x["D6"], x["D12"] - x["D6"], x["D24"] - x["D12"], x["P"] - x["D24"], x["U"], x["A"]]
    if sum(segs) != x["den"]:
        raise Arret("E4 : segments du delai %d != mesures a prendre %d" % (sum(segs), x["den"]))
    return segs


def _lignes_delai(r: dict, lang: str) -> list:
    """Tableau sous la figure des délais : nombre et part des mesures à prendre, délai médian des mesures parues."""
    nb = fr if lang == "fr" else en
    gab = "%s (%d %%)" if lang == "fr" else "%s (%d%%)"
    out = []
    for s, x in list(r["e4"]["sessions"].items()) + [("Total", r["e4"]["total"])]:
        med = x["med"]
        out.append([s, nb(x["den"])] + [gab % (nb(v), round(100 * v / x["den"])) for v in segments_delai(x)]
                   + [nb(med, 0 if med == int(med) else 1)])
    return out


def _tableaux(r: dict, lang: str) -> dict:
    nb = fr if lang == "fr" else en
    sur = "sur" if lang == "fr" else "out of"
    lois = []
    for x in r["lignes"]:
        b = "%d %s %d" % (x["D"], sur, x["N"]) if x["U"] == 0 else (
            ("de %d à %d sur %d" if lang == "fr" else "%d to %d out of %d") % (x["D"], x["D"] + x["U"], x["N"]))
        autre = " (%d dans une autre page du même rapport)" if lang == "fr" else " (%d on another page of the same report)"
        lois.append([x["session"], str(x["N"]), str(x["baro"]),
                     str(x["senat"]) + (autre % x["senat_publie"] if x["senat_publie"] != x["senat"] else ""), b])
    mes = [[s, nb(sum(r["cl"][s].values()))] + [nb(r["cl"][s].get(k, 0)) for k in "PASU"] for s in SESSIONS]
    mes.append(["Total", nb(r["nmes"])] + [nb(r["tot"].get(k, 0)) for k in "PASU"])
    st = [[s, nb(r["N"][s])] + [nb(r["statut"][s].get(k, 0)) for k in STATUTS] for s in SESSIONS]
    tt = collections.Counter()
    for s in SESSIONS:
        tt.update(r["statut"][s])
    st.append(["Total", nb(sum(r["N"][s] for s in SESSIONS))] + [nb(tt[k]) for k in STATUTS])
    g = r["sgg"]
    if lang == "fr":
        serie = [[s, ("%g" % v).replace(".", ",") + " %", SEGMENTS[seg], pg.split("|")[0]] for s, v, pg, _, seg in SERIE]
        serie.insert(17, [REVISION[0], "60 % (rapport suivant ; variante non établie)", SEGMENTS[5], REVISION[2].split("|")[0]])
        taux = [["Secrétariat général du Gouvernement, bilan semestriel, XVIe législature",
                 "lois votées du 1er juillet 2022 au 9 juin 2024 qui appellent des décrets d'application",
                 "décrets (%s mesures)" % nb(g["sgg16"]["mesures"]),
                 "bilan du %s (le texte du bilan dit « au 31 décembre 2025 »)" % SGG_DATE[0], "%d %%" % g["sgg16"]["taux"]],
                ["Secrétariat général du Gouvernement, bilan semestriel, XVIIe législature",
                 "lois promulguées du 18 juillet 2024 au 31 décembre 2025 qui appellent des décrets ou des arrêtés d'application",
                 "décrets ou arrêtés (%s mesures)" % nb(g["sgg17"]["mesures"]), SGG_DATE[0], "%d %%" % g["sgg17"]["taux"]],
                ["Sénat, rapport sur la session 2024-2025", "lois de la session 2024-2025 (du 1er octobre au 30 septembre)",
                 "mesures prévues, non éventuelles et non différées au-delà du 31 mars 2026", "31 mars 2026",
                 "%d %%" % r["plus4"][0]]]
        return {
            "statut": {"entetes": ["Session", "Lois promulguées (hors conventions)", "Au moins une mesure en attente",
                                   "Toutes mesures prises", "Sans mesure à prendre", "Sans échéancier"], "lignes": st},
            "lois": {"entetes": ["Session", "Lois promulguées (hors conventions)", "D'application directe selon le baromètre",
                                 "Selon le Sénat", "Bornes : directes pour les deux sources, puis en comptant les classements divergents"],
                     "lignes": lois},
            "mesures": {"entetes": ["Session de la loi", "Mesures", "Acte publié identifié", "En attente", "Indiquées sans objet",
                                    "Statut incomplet"], "lignes": mes},
            "serie": {"entetes": ["Session", "Taux publié par le Sénat", "Définition (segment)", "Document"], "lignes": serie},
            # « Comptes arrêtés au » (relecture FR, P2 : « arrêté » est aussi l'acte d'un ministre)
            "taux": {"entetes": ["Producteur et document", "Lois couvertes", "Mesures comptées", "Comptes arrêtés au", "Taux publié"],
                     "lignes": taux},
            "delai": {"entetes": ["Session de la loi", "Mesures à prendre (appliquées ou en attente)", "Parues dans les six mois",
                                  "De six mois à un an", "D'un à deux ans", "Après plus de deux ans",
                                  "Appliquées, délai non publié", "Encore en attente",
                                  "Délai médian des mesures parues (jours)"], "lignes": _lignes_delai(r, "fr")},
        }
    serie = [[s, ("%g" % v) + "%", SEGMENTS_EN[seg], pg.split("|")[0]] for s, v, pg, _, seg in SERIE]
    serie.insert(17, [REVISION[0], "60% (next year's report; variant not established)", SEGMENTS_EN[5], REVISION[2].split("|")[0]])
    taux = [["General Secretariat of the Government, half-yearly report, 16th legislature",
             "laws passed from 1 July 2022 to 9 June 2024 that call for implementing decrees",
             "decrees (%s measures)" % nb(g["sgg16"]["mesures"]),
             "report of %s (the report’s text says “at 31 December 2025”)" % SGG_DATE[1], "%d%%" % g["sgg16"]["taux"]],
            ["General Secretariat of the Government, half-yearly report, 17th legislature",
             "laws promulgated from 18 July 2024 to 31 December 2025 that call for implementing decrees or orders",
             "decrees or orders (%s measures)" % nb(g["sgg17"]["mesures"]), SGG_DATE[1], "%d%%" % g["sgg17"]["taux"]],
            ["Senate, report on the 2024-2025 session", "laws of the 2024-2025 session (from 1 October to 30 September)",
             "planned measures, excluding optional measures and measures deferred beyond 31 March 2026", "31 March 2026",
             "%d%%" % r["plus4"][0]]]
    return {
        "statut": {"entetes": ["Session", "Laws promulgated (excluding treaties)", "At least one measure pending",
                               "All measures taken", "No measure to take", "No schedule"], "lignes": st},
        "lois": {"entetes": ["Session", "Laws promulgated (excluding treaties)", "Directly applicable according to the barometer",
                             "According to the Senate", "Bounds: directly applicable for both sources, then counting divergent classifications"],
                 "lignes": lois},
        "mesures": {"entetes": ["Session of the law", "Measures", "Identified published instrument", "Pending",
                                "Classified “not applicable” (sans objet)", "Incomplete status"], "lignes": mes},
        "serie": {"entetes": ["Session", "Rate published by the Senate", "Definition (segment)", "Document"], "lignes": serie},
        "taux": {"entetes": ["Producer and document", "Laws covered", "Measures counted", "Data as at", "Published rate"],
                 "lignes": taux},
        # « time », non « delay » (décision de la session : « delay » dit le retard, que la page n'affirme pas)
        "delai": {"entetes": ["Session of the law", "Measures to be taken (applied or pending)", "Published within six months",
                              "Six months to one year", "One to two years", "More than two years",
                              "Applied, time not published", "Still pending",
                              "Median time to publication, published measures (days)"], "lignes": _lignes_delai(r, "en")},
    }


def tableaux(r: dict) -> dict:
    return _tableaux(r, "fr")


def tableaux_en(r: dict) -> dict:
    return _tableaux(r, "en")


# ------------------------------------------------------------------ figures
W = 720
BLEU, ORANGE, GRIS, GRIS_CLAIR = "#184f95", "#eb6834", "#8a8781", "#c9c5c0"
# MUTED ne colore que du texte (graduations, numéros de segment, licence) : encre atténuée de l'organe commun, jamais
# recopiée. Les marques grises (barres, carrés de légende) gardent GRIS et GRIS_CLAIR.
INK, INK2, MUTED, GRID = "#0A0A0E", "#52514e", pf.ENCRE_ATTENUEE, "#e1e0d9"
FS_D = pf.POLICE_MIN      # plus petite police d'une figure détaillée (720 de large)
FONT = "system-ui, -apple-system, Segoe UI, sans-serif"
LICENCES = {"fr": "Compilation Stéphane Lalut, CC BY 4.0 · " + PAGE_URL, "en": "Compiled by Stéphane Lalut, CC BY 4.0 · " + PAGE_URL_EN}
LICENCES_M = {"fr": "Compilation Stéphane Lalut, CC BY 4.0 · stephane-lalut.com",
              "en": "Compiled by Stéphane Lalut, CC BY 4.0 · stephane-lalut.com"}
LANG = "fr"
COUL_STATUT = {"attente": ORANGE, "toutes": BLEU, "directe": GRIS_CLAIR, "sans_echeancier": GRIS}
# Figure des délais (E4, 13/12/2026) : le bleu de la charte pour « dans les six mois », deux bleus plus clairs de même
# teinte pour les tranches suivantes, gris au-delà de deux ans, orange pour « encore en attente ». Rampe passée à
# validate_palette.js --ordinal (fond blanc) : même teinte, clarté monotone, écarts de clarté tenus ; contraste des
# marques sur blanc 4,88:1 et 3,02:1 (au moins 3:1). Écart de couleur entre bleus voisins 12,5 (OKLab ×100) : le plus
# grand possible pour trois bleus de cette teinte dont le plus clair tient 3:1 (recherche exhaustive du 13/12/2026), sous
# le plancher catégoriel de 15 ; d'où un filet blanc entre segments, la légende dans l'ordre des barres et le tableau.
BLEU_6_12, BLEU_12_24 = "#2570d0", "#6497d8"
# 13/12/2026 (décision de la session, P1-1) : un segment « délai non publié » (U, appliquées sans acte), en gris clair,
# entre « plus de deux ans » et « encore en attente » ; 1 à 4 mesures par session, à peine visibles (dit en note ; « trop
# peu pour se voir », démenti par la tranche de 2021-2022, corrigé le 13/12/2026 sur le contrôle C4, P2).
# 14/12/2026 (A_ARBITRER § 4 ; contre-expertise du 14/12, point 4 : un dictionnaire des catégories avant les couleurs).
# Un code pour toute la page, fondé sur le sens, jamais sur la figure :
#   bleu        : publié (mesure dont l'acte est identifié ; loi dont toutes les mesures sont prises ; délai) ;
#   contour     : blanc cerné de gris, lois non directes pour les deux sources, dans la figure des classements (« les
#                 autres » sur la page, garde A11) ;
#   orange      : en attente ;
#   gris clair  : aucune mesure à prendre ou « sans objet » (loi d'application directe, quelle que soit la source ;
#                 mesure indiquée sans objet) ;
#   gris        : information indisponible ou divergente (loi sans échéancier ; mesure « appliquée » sans acte, dite
#                 « statut incomplet » ou « délai non publié » selon la figure : les mêmes mesures, la même couleur ;
#                 classement divergent des deux sources) ;
#   gris foncé  : délai de plus de deux ans (la rampe des bleus ne tient pas un quatrième pas à 3:1, voir plus haut).
# Avant : le gris clair désignait les lois d'application directe dans « statut » et les lois NON directes dans « lois » ;
# les mesures sans acte étaient en gris dans « mesures » et en gris clair dans « délai ».
# 14/12/2026 (contrôles des figures C1 et C2, P2) : les lois NON directes des deux sources ne sont ni « publiées » ni
# « en attente » : en bleu, elles donnaient au bleu un second sens. Elles sont dessinées en blanc cerné de gris (CONTOUR),
# et le bleu ne dit plus que « publié ». marque() rend les attributs d'une marque, contour compris.
CONTOUR = "contour"


def marque(col) -> str:
    return 'fill="#ffffff" stroke="%s" stroke-width="1"' % GRIS if col == CONTOUR else 'fill="%s"' % col


def trait_moitie(x1, y1, x2, y2) -> str:
    """Trait noir de la moitié, sur un liseré blanc (14/12/2026, contrôle des figures C1 : 2,35:1 seulement sur le bleu
    foncé ; le liseré le détache de tout segment, clair ou foncé)."""
    l = '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"/>'
    return l % (x1, y1, x2, y2, "#ffffff", 4) + l % (x1, y1, x2, y2, INK, 2)


GRIS_FONCE = "#403e3a"   # 14/12/2026 : à plus de 15 (OKLab ×100) du bleu et du gris (contrôle des figures C1, P3-4 ; #5f5c57 en était à 14,4 et 14,8)
COUL_DELAI = (BLEU, BLEU_6_12, BLEU_12_24, GRIS_FONCE, GRIS, ORANGE)


def nb(n) -> str:
    return en(n) if LANG == "en" else fr(n)


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def txt(x, y, s, size=11, fill=INK2, anchor="start", weight=None) -> str:
    w = ' font-weight="%s"' % weight if weight else ""
    return '<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="%s"%s>%s</text>' % (x, y, size, fill, anchor, w, esc(s))


def cadre(H, ident, titre, sous, desc) -> list[str]:
    return ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" font-variant-numeric="tabular-nums" '
            'aria-labelledby="%s-t %s-d" font-family="%s">' % (W, H, ident, ident, FONT),
            '<title id="%s-t">%s</title><desc id="%s-d">%s</desc>' % (ident, esc(titre), ident, esc(desc)),
            '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H),
            txt(0, 18, titre, 13, INK, weight="600"), txt(0, 36, sous, 12, INK2)]


def blocs_pied(src, note, mobile=False) -> list:
    return [(src, INK2, "pied-source"), (note, INK2, "pied-note"), ((LICENCES_M if mobile else LICENCES)[LANG], MUTED, "pied-licence")]


def legende(e, y, items) -> None:
    x = 0
    for col, lab in items:
        e.append('<rect x="%d" y="%d" width="11" height="11" %s/>' % (x, y - 9, marque(col)))
        e.append(txt(x + 16, y, lab, FS_D, INK2))
        x += 16 + 0.62 * FS_D * len(lab) + 18


_SEG_FR, _SEG_EN = lg.lettres(len(SEGMENTS), "fr"), lg.lettres(len(SEGMENTS), "en")
T = {
    "fr": {"src0": "Baromètre de l'application des lois (Assemblée nationale, LexImpact ; échéanciers du Gouvernement publiés par la\u00a0DILA), état\u00a0au\u00a0" + RELEVE,
           "note0": "Lois promulguées par session (1er\u00a0oct.-30\u00a0sept.), hors conventions. Statuts tirés des étiquettes du baromètre : "
                    "« en attente » ne veut pas dire « en retard » ; « sans mesure à prendre » dépend de l'étiquette « sans objet » et "
                    "ne prouve pas que la loi ne prévoyait aucune mesure.",
           "t0": "Les lois promulguées d'octobre 2017 à\u00a0septembre\u00a02025 attendent-elles encore une\u00a0mesure\u00a0?",
           "s0": "nombre de lois par session ; statuts administratifs à la date du relevé (%s)" % RELEVE,
           "l0": ["au moins une mesure en attente", "toutes mesures prises", "sans mesure à prendre", "sans échéancier"],
           "e0": "{a} en attente sur {n} lois",
           "d0": "Barres horizontales, une par session de 2017-2018 à 2024-2025, lois promulguées hors conventions, par statut au {r} : "
                 "{liste}. Les valeurs sont dans le tableau sous la figure.",
           "d0s": "{s}\u00a0: {n} lois, dont {a} avec au moins une mesure en attente, {t} toutes mesures prises, {d} sans mesure à prendre{e}",
           "d0e": ", {x} sans échéancier",
           "src1": "Baromètre de l'application des lois (Assemblée nationale, LexImpact ; échéanciers du Gouvernement publiés par la\u00a0DILA), état\u00a0au\u00a0" + RELEVE,
           # 13/12/2026 (relecture _R1a, P2-5) : le champ des mesures change en 2024 (r25-802 p. 20, cit_802_arretes)
           # 13/12/2026 (application des relectures) : « indicateur d'efficacité » (une « mesure » est ici un acte) ; statut
           # incomplet dit en note (contrôle des figures, P3 : trop peu pour se voir) ; « terme à terme » insécable.
           # 13/12/2026 (contrôle C4, P2) : « à peine visibles » (note1, note4, FR et EN) ; les 4 mesures de 2021-2022 font
           # 2,4 px au bureau et se voient.
           "note1": "Mesures des lois promulguées par session (1er\u00a0oct.-30\u00a0sept.), hors conventions. État à la date du relevé : ni un "
                    "taux historique, ni un indicateur d'efficacité. Statut incomplet : {U} mesures, à\u00a0peine visibles. "
                    "Depuis le 1er\u00a0janvier 2024, le Gouvernement contrôle aussi la parution des arrêtés prévus par la loi "
                    "(Sénat) : les sessions ne se comparent pas terme\u00a0à\u00a0terme.",
           "t1": "Les mesures d'application des lois, par session de la loi", "s1": "nombre de mesures recensées et leur état au %s" % RELEVE,
           "d1": "Barres horizontales, une par session de 2017-2018 à 2024-2025 : mesures avec un acte publié identifié, en attente, "
                 "indiquées sans objet, statut incomplet. Au total {nmes} mesures, dont {A} en attente. Par session : {liste}. "
                 "Les valeurs sont dans le tableau sous la figure.",
           "d1s": "{s}\u00a0: {n} mesures, dont {a} en attente",
           "l1": ["acte publié identifié", "en attente", "indiquées sans objet", "statut incomplet"],
           "attente": "{} en attente", "e1": "{a} en attente sur {n} mesures",
           "src2": "Baromètre de l'application des lois (état\u00a0au\u00a0%s) ; rapports annuels du Sénat sur l'application des lois" % RELEVE,
           # 14/12/2026 : « Gris » (le gris foncé désigne désormais, sur la page, les délais de plus de deux ans) ; le trait noir
           # est déjà dit par le sous-titre.
           "note2": "Gris : lois que le baromètre et le Sénat classent différemment. 2024-2025 : le Sénat compte {senat} lois "
                    "d'application directe dans sa synthèse et {publie} ailleurs dans le même rapport ; les {ecart} de plus, sans liste "
                    "nominative, sont en gris.",
           "t2": "Les lois classées d'application directe, selon deux sources",
           "s2": "nombre de lois promulguées, hors conventions ; trait noir : la moitié des lois de la session",
           "d2": "Barres horizontales, une par session : lois d'application directe pour les deux sources, lois classées différemment "
                 "par le baromètre et par le Sénat, lois qu'aucune des deux ne classe d'application directe. Par session : {liste}. En {ct_session}, le baromètre "
                 "compte {ct_baro} lois d'application directe sur {ct_N}. Les valeurs sont dans le tableau sous la figure.",
           "d2s": "{s}\u00a0: {n} lois, {d} {directes} pour les deux sources, {u} {classees} différemment",
           "l2": ["application directe (les deux sources)", "classement divergent", "non directes (les deux sources)"],
           "lois": "{} lois",
           "e2": "{d} {wd}, {u} {wu}, sur {n}",
           "src3": "Sénat, bilans annuels de l'application des lois, 2003-2026 (taux tels que publiés, page citée dans le tableau)",
           "note3": "%s définitions successives : ne pas relier les segments. Deux valeurs pour une session et une rupture de "
                    "définition sont deux faits distincts. 2009-2010 non représentée : date d'arrêt des comptes du taux non établie."
                    % _SEG_FR.capitalize(),
           "t3": "Le taux d'application des lois publié par le Sénat, 2002-2003 à 2024-2025",
           "s3": "en %% des mesures attendues ; %s définitions successives, fonds alternés : un segment ne se compare pas à un autre" % _SEG_FR,
           "d3": "Points par session, regroupés en %s segments séparés par des ruptures de définition : {liste}. Pour 2019-2020, le "
                 "rapport suivant écrit 60 %% (cercle vide). Les valeurs, leur document et leur définition sont dans le tableau sous "
                 "la figure." % _SEG_FR,
           "d3s": "{s} : {v} % (segment {g})",
           "pct": "{} %", "leg3": "1 à 6 : segments (définitions dans le tableau) ; cercle vide : 2019-2020 selon le rapport suivant",
           "leg3m": "1 à 6 : segments ; cercle vide : 2019-2020 selon le rapport suivant",
           # E4 (13/12/2026) : délai de parution des mesures
           "t4": "Combien de temps les mesures d'application ont-elles mis à paraître ?",
           "s4": "part des mesures à prendre des lois de chaque session, selon le délai de parution ; état au %s" % RELEVE,
           "src4": "Baromètre de l'application des lois (délai publié par mesure, de la loi au référencement de l'acte dans "
                   "l'échéancier)",
           # 13/12/2026 : « les mesures différées comptent ici comme non parues » n'était vrai que des différées encore en
           # attente (E4_GENERATEUR.md, § 7, point 11) ; champ des arrêtés changé en 2024 (P2-5 de _R1a), comme note1.
           # 13/12/2026 (décision de la session) : phrase de champ comme les autres figures ; U au dénominateur ; recul
           # inégal d'une session à l'autre.
           "note4": "Lois promulguées par session (1er\u00a0oct.-30\u00a0sept.), hors conventions. Six mois : délai que la "
                    "circulaire du 27 décembre 2022 fixe au Gouvernement, sauf entrée en vigueur différée ; les mesures "
                    "différées ne sont pas mises à part ici. Mesures « sans objet » hors du compte, comme chez le producteur ; "
                    "délai non publié : {U} mesures « appliquées » sans acte identifié, comptées comme chez le producteur, à "
                    "peine visibles. Recul inégal : une mesure encore en attente peut paraître plus tard, et les sessions "
                    "récentes, 2024-2025 surtout, ont moins de recul ; leur répartition au-delà d'un an n'est pas définitive. "
                    "Arrêtés prévus par la loi suivis par le Gouvernement depuis 2024 seulement : les sessions ne se comparent "
                    "pas terme\u00a0à\u00a0terme.",
           "l4": ["dans les six mois", "de six mois à un an", "d'un à deux ans", "plus de deux ans", "délai non publié",
                  "encore en attente", "la moitié des mesures à prendre"],
           "e4": "{} dans les six mois",
           "d4": "Barres horizontales empilées, une par session de 2017-2018 à 2024-2025, en part des mesures à prendre "
                 "(appliquées ou en attente) au {r} : parues dans les six mois, de six mois à un an, d'un à deux ans, après "
                 "plus de deux ans, appliquées sans délai publié, encore en attente ; un trait noir marque la moitié. Par "
                 "session : {liste}. Une seule session atteint la moitié dans les six mois : {exc}. Les sessions récentes, "
                 "2024-2025 surtout, ont moins de recul. Les valeurs sont dans le tableau sous la figure.",
           "d4s": "{s} : {den} mesures à prendre, {p6} parues dans les six mois, {pa} encore en attente"},
    "en": {"src0": "Barometer of the application of laws (National Assembly, LexImpact; Government implementation schedules published by DILA), status\u00a0at\u00a0" + RELEVE_EN.replace(" ", "\u00a0"),
           "note0": "Laws promulgated per session (1\u00a0Oct.-30\u00a0Sept.), excluding treaties. Statuses from the barometer’s labels: "
                    "“pending” does not mean “late”; “no measure to take” depends on the “not applicable” label and does not prove "
                    "that the law provided for no measure.",
           "t0": "Laws promulgated in France from Oct. 2017 to Sept. 2025: still waiting for a measure?",
           "s0": "number of laws per session; administrative statuses as at " + RELEVE_EN,
           "l0": ["at least one measure pending", "all measures taken", "no measure to take", "no schedule"],
           "e0": "{a} pending out of {n} laws",
           "d0": "Horizontal bars, one per session from 2017-2018 to 2024-2025, laws promulgated excluding treaties, by status at {r}: "
                 "{liste}. The values are in the table below the figure.",
           "d0s": "{s}: {n} laws, {a} with at least one measure pending, {t} with all measures taken, {d} with no measure to take{e}",
           "d0e": ", {x} with no schedule",
           "src1": "Barometer of the application of laws (National Assembly, LexImpact; Government implementation schedules published by DILA), status\u00a0at\u00a0" + RELEVE_EN.replace(" ", "\u00a0"),
           "note1": "Measures of the laws promulgated per session (1\u00a0Oct.-30\u00a0Sept.), excluding treaties. Status at the date "
                    "of the barometer reading: neither a historical rate nor an indicator of effectiveness. Incomplete status: "
                    "{U} measures, barely visible. Since 1\u00a0January 2024, the Government has also monitored the "
                    "publication of ministerial orders provided for by law (Senate): sessions cannot be compared like for like.",
           "t1": "Implementing measures of French laws, by session of the\u00a0law", "s1": "number of measures listed and their status at " + RELEVE_EN,
           "d1": "Horizontal bars, one per session from 2017-2018 to 2024-2025: measures with an identified published instrument, "
                 "pending, classified as “not applicable”, incomplete status. In total {nmes} measures, {A} of them pending. By "
                 "session: {liste}. The values are in the table below the figure.",
           "d1s": "{s}: {n} measures, {a} pending",
           "l1": ["identified published instrument", "pending", "classified as “not applicable”", "incomplete status"],
           "attente": "{} pending", "e1": "{a} pending out of {n} measures",
           "src2": "Barometer of the application of laws (status at %s); Senate annual reports on the application of laws" % RELEVE_EN,
           "note2": "Grey: laws that the barometer and the Senate classify differently. 2024-2025: the Senate counts {senat} "
                    "directly applicable laws in its summary and {publie} elsewhere in the same report; the {ecart} extra laws, which "
                    "it does not name, are in grey.",
           "t2": "Laws classified as directly applicable, according to two sources",
           "s2": "number of laws promulgated, excluding treaties; black\u00a0line: half of the session’s laws",
           "d2": "Horizontal bars, one per session: laws directly applicable for both sources, laws classified differently by the "
                 "barometer and the Senate, laws that neither source classifies as directly applicable. By session: {liste}. In {ct_session}, the barometer counts "
                 "{ct_baro} directly applicable laws out of {ct_N}. The values are in the table below the figure.",
           "d2s": "{s}: {n} laws, {d} directly applicable for both sources, {u} classified differently",
           "l2": ["directly applicable (both sources)", "divergent classification", "not directly applicable (both sources)"],
           "lois": "{} laws",
           "e2": "{d} direct, {u} divergent, out of {n}",
           "src3": "French Senate, annual reports on the application of laws, 2003-2026 (rates as published, page cited in the table)",
           "note3": "%s successive definitions: do not join the segments. Two values for one session and a change of definition are "
                    "two distinct facts. 2009-2010 not shown: cut-off date of the rate not established." % _SEG_EN.capitalize(),
           "t3": "The implementation rate of laws as published by the French Senate, 2002-2003 to 2024-2025",
           "s3": "in %% of expected measures; %s successive definitions, alternating backgrounds: segments cannot be compared "
                 "with one another" % _SEG_EN,
           "d3": "Points by session, grouped in %s segments separated by changes of definition: {liste}. For 2019-2020, the next "
                 "year’s report gives 60%% (open circle). The values, their document and their definition are in the table below the "
                 "figure." % _SEG_EN,
           "d3s": "{s}: {v}% (segment {g})",
           "pct": "{}%", "leg3": "1 to 6: segments (definitions in the table); open circle: 2019-2020 according to the next year’s report",
           "leg3m": "1 to 6: segments; open circle: 2019-2020 according to the next year’s report",
           # E4 (13/12/2026): time to publication of implementing measures (« time », not « delay »: session decision)
           "t4": "How long did the implementing measures of French laws take to be published?",
           "s4": "share of the measures to be taken for each session’s laws, by time to publication; status at " + RELEVE_EN,
           "src4": "Barometer of the application of laws (time published for each measure, from the law to the listing of "
                   "the instrument in the implementation schedule)",
           "note4": "Laws promulgated per session (1\u00a0Oct.-30\u00a0Sept.), excluding treaties. Six months: the time limit "
                    "that the circular of 27 December 2022 sets for the Government, except for deferred entry into force; "
                    "deferred measures are not set apart here. Measures classified “not applicable” (sans objet) are left out "
                    "of the count, as the producer does; time not published: {U} measures “applied” with no identified "
                    "instrument, counted as the producer does, barely visible. Unequal elapsed time: a measure still "
                    "pending may be published later, and less time has elapsed for recent sessions, 2024-2025 above all; "
                    "their breakdown beyond one year is not final. Ministerial orders provided for by law monitored by the "
                    "Government only since 2024: sessions cannot be compared like for like.",
           "l4": ["within six months", "six months to one year", "one to two years", "more than two years", "time not published",
                  "still pending", "half of the measures to be taken"],
           "e4": "{} within six months",
           "d4": "Stacked horizontal bars, one per session from 2017-2018 to 2024-2025, as a share of the measures to be taken "
                 "(applied or pending) at {r}: published within six months, from six months to one year, from one to two "
                 "years, after more than two years, applied with no time published, still pending; a black line marks half. "
                 "By session: {liste}. A single session reaches half within six months: {exc}. Less time has elapsed for "
                 "recent sessions, 2024-2025 above all. The values are in the table below the figure.",
           "d4s": "{s}: {den} measures to be taken, {p6} published within six months, {pa} still pending"},
}


# 18/11/2026 (seconde passe des contrôleurs, C4) : espace insécable avant « ; » dans les descriptions françaises.
SEP_DESC = {"fr": "\u00a0; ", "en": "; "}


def _note_u(r: dict, cle: str) -> str:
    """Note de pied qui porte le nombre de mesures au statut incomplet (U), lu dans le calcul (13/12/2026)."""
    return T[LANG][cle].format(U=nb(r["tot"].get("U", 0)))


def _desc_statut(r: dict, A: dict) -> str:
    L = T[LANG]
    parts = []
    for s in SESSIONS:
        st = r["statut"][s]
        e = L["d0e"].format(x=nb(st["sans_echeancier"])) if st.get("sans_echeancier") else ""
        parts.append(L["d0s"].format(s=s, n=nb(r["N"][s]), a=nb(st.get("attente", 0)), t=nb(st.get("toutes", 0)),
                                     d=nb(st.get("directe", 0)), e=e))
    return L["d0"].format(r=A["releve"], liste=SEP_DESC[LANG].join(parts))


def _desc_mesures(r: dict, A: dict) -> str:
    L = T[LANG]
    liste = SEP_DESC[LANG].join(L["d1s"].format(s=s, n=nb(sum(r["cl"][s].values())), a=nb(r["cl"][s].get("A", 0))) for s in SESSIONS)
    return L["d1"].format(liste=liste, **A)


def _desc_lois(r: dict, A: dict) -> str:
    L = T[LANG]
    # 13/12/2026 (contrôle des figures, P3) : pour 2024-2025, la desc dit que 2 des lois au classement divergent ne sont pas
    # nommées par le Sénat (« dont 24 » sans liste nominative).
    sans_nom = " (dont {e} que le Sénat ne nomme pas)" if LANG == "fr" else " ({e} of them not named by the Senate)"
    liste = SEP_DESC[LANG].join(L["d2s"].format(s=x["session"], n=x["N"], d=x["D"], u=x["U"],
                                             directes="directe" if x["D"] < 2 else "directes",
                                             classees="classée" if x["U"] < 2 else "classées")
                                + (sans_nom.format(e=nb(x["senat_publie"] - x["senat"])) if x["senat_publie"] != x["senat"] else "")
                                for x in r["lignes"])
    return L["d2"].format(liste=liste, **A)


def _val_serie(v) -> str:
    return ("%g" % v) if LANG == "en" else ("%g" % v).replace(".", ",")


def _desc_serie() -> str:
    L = T[LANG]
    return L["d3"].format(liste=SEP_DESC[LANG].join(L["d3s"].format(s=s, v=_val_serie(v), g=g) for s, v, _, _, g in SERIE))


def _barres(e, rows, x0, x1, y0, pas, vmax, graduations, moitie=False) -> None:
    X = lambda v: x0 + v / vmax * (x1 - x0)  # noqa: E731
    for v in graduations:
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (X(v), y0 - 4, X(v), y0 + pas * len(rows) + 2, GRID))
        e.append(txt(X(v), y0 + pas * len(rows) + 16, nb(v), FS_D, MUTED, "middle"))
    for i, (lab, segs, etiq, n) in enumerate(rows):
        y = y0 + i * pas
        e.append(txt(0, y + 15, lab, FS_D, INK))
        a = 0
        for v, col in segs:
            if v:
                e.append('<rect x="%.1f" y="%d" width="%.1f" height="20" %s/>' % (X(a), y, X(a + v) - X(a), marque(col)))
            a += v
        if moitie:
            e.append(trait_moitie(X(n / 2), y - 3, X(n / 2), y + 23))
        e.append(txt(X(a) + 4, y + 14, etiq, FS_D, INK2))


def _barres_m(ident, titre, desc, sous, leg, rows, vmax, src, note, moitie=False) -> str:
    """Version téléphone (300 de large, police jamais sous 13,5) : par session, le libellé, la barre, puis l'étiquette en gras.
    moitie : le trait noir de la moitié des lois, comme en version détaillée (11/11/2026 : le sous-titre l'annonçait,
    la version téléphone ne le dessinait pas)."""
    e, y = pf.tete_mobile(ident, titre, desc, INK, FONT, 30)
    for l in pf.coupe(sous, 36):
        y += 18
        e.append('<text x="0" y="%d" font-size="13.5" fill="%s">%s</text>' % (y, INK2, esc(l)))
    y += 6
    for col, lab in leg:
        y += 19
        e.append('<rect x="0" y="%d" width="12" height="12" %s/>' % (y - 11, marque(col)))
        e.append('<text x="17" y="%d" font-size="13.5" fill="%s">%s</text>' % (y, INK2, esc(lab)))
    y += 10
    for lab, segs, etiq, n in rows:
        y += 18
        e.append('<text x="0" y="%d" font-size="13.5" fill="%s">%s</text>' % (y, INK, esc(lab)))
        y += 5
        a = 0
        for v, col in segs:
            if v:
                e.append('<rect x="%.1f" y="%d" width="%.1f" height="14" %s/>' % (300 * a / vmax, y, 300 * v / vmax, marque(col)))
            a += v
        if moitie:
            e.append(trait_moitie(300 * n / 2 / vmax, y - 3, 300 * n / 2 / vmax, y + 17))
        y += 14 + 16
        e.append('<text x="0" y="%d" font-size="13.5" font-weight="600" fill="%s">%s</text>' % (y, INK2, esc(etiq)))
        y += 6
    return pf.pied_mobile(e, y + 8, blocs_pied(src, note, True), GRID)


def _rows_statut(r):
    L = T[LANG]
    return [(s, [(r["statut"][s].get(k, 0), COUL_STATUT[k]) for k in STATUTS],
             L["e0"].format(a=nb(r["statut"][s].get("attente", 0)), n=nb(r["N"][s])), r["N"][s]) for s in SESSIONS]


def fig_statut(r: dict, A: dict) -> str:
    L = T[LANG]
    e = cadre(330, "at", L["t0"], L["s0"], _desc_statut(r, A))
    legende(e, 58, list(zip([COUL_STATUT[k] for k in STATUTS], L["l0"])))
    _barres(e, _rows_statut(r), 78, W - 150, 74, 28, 70, range(0, 71, 10))
    return pf.pied(e, 330 + 2, W, blocs_pied(L["src0"], L["note0"]), GRID)


def fig_statut_m(r: dict, A: dict) -> str:
    L = T[LANG]
    return _barres_m("atm", L["t0"], _desc_statut(r, A), L["s0"], list(zip([COUL_STATUT[k] for k in STATUTS], L["l0"])),
                     _rows_statut(r), 70, L["src0"], L["note0"])


def _rows_mesures(r, mobile):
    L = T[LANG]
    out = []
    for s in SESSIONS:
        c = r["cl"][s]
        n = sum(c.values())
        et = L["e1"].format(a=nb(c.get("A", 0)), n=nb(n)) if mobile else L["attente"].format(nb(c.get("A", 0)))
        out.append((s, [(c.get(k, 0), col) for k, col in (("P", BLEU), ("A", ORANGE), ("S", GRIS_CLAIR), ("U", GRIS))], et, n))
    return out


def fig_mesures(r: dict, A: dict) -> str:
    L = T[LANG]
    e = cadre(330, "am", L["t1"], L["s1"], _desc_mesures(r, A))
    legende(e, 58, list(zip((BLEU, ORANGE, GRIS_CLAIR, GRIS), L["l1"])))
    _barres(e, _rows_mesures(r, False), 78, W - 46, 74, 28, 1000, range(0, 1001, 250))
    return pf.pied(e, 330 + 2, W, blocs_pied(L["src1"], _note_u(r, "note1")), GRID)


def fig_mesures_m(r: dict, A: dict) -> str:
    L = T[LANG]
    return _barres_m("amm", L["t1"], _desc_mesures(r, A), L["s1"], list(zip((BLEU, ORANGE, GRIS_CLAIR, GRIS), L["l1"])),
                     _rows_mesures(r, True), 1000, L["src1"], _note_u(r, "note1"))


def _rows_lois(r, mobile):
    L = T[LANG]
    out = []
    for x in r["lignes"]:
        # Accord en nombre : en français, 0 et 1 prennent le singulier (« 1 divergente », « 0 divergente » ; relevé du
        # contrôle indépendant, 11/11/2026 : la figure écrivait « 1 divergentes »). Le gabarit anglais ignore wd et wu.
        wd = "directe" if x["D"] in (0, 1) else "directes"
        wu = "divergente" if x["U"] in (0, 1) else "divergentes"
        et = L["e2"].format(d=x["D"], u=x["U"], n=x["N"], wd=wd, wu=wu) if mobile else L["lois"].format(x["N"])
        out.append((x["session"], [(x["D"], GRIS_CLAIR), (x["U"], GRIS), (x["N"] - x["D"] - x["U"], CONTOUR)], et, x["N"]))
    return out


def _note2(r: dict) -> str:
    """Pied de la figure des lois : les deux effectifs du Sénat pour 2024-2025 (synthèse et autre page du même rapport)."""
    l25 = r["lignes"][-1]
    return T[LANG]["note2"].format(senat=nb(l25["senat"]), publie=nb(l25["senat_publie"]),
                                   ecart=nb(l25["senat_publie"] - l25["senat"]))


def fig_lois(r: dict, A: dict) -> str:
    L = T[LANG]
    e = cadre(330, "al", L["t2"], L["s2"], _desc_lois(r, A))
    legende(e, 58, list(zip((GRIS_CLAIR, GRIS, CONTOUR), L["l2"])))
    _barres(e, _rows_lois(r, False), 78, W - 60, 74, 28, 70, range(0, 71, 10), moitie=True)
    return pf.pied(e, 330 + 2, W, blocs_pied(L["src2"], _note2(r)), GRID)


def fig_lois_m(r: dict, A: dict) -> str:
    L = T[LANG]
    return _barres_m("alm", L["t2"], _desc_lois(r, A), L["s2"], list(zip((GRIS_CLAIR, GRIS, CONTOUR), L["l2"])),
                     _rows_lois(r, True), 70, L["src2"], _note2(r), moitie=True)


def fig_serie(r: dict, A: dict) -> str:
    sess = ["%d-%d" % (a, a + 1) for a in range(2002, 2025)]
    # x1 laisse à droite la demi-largeur du libellé de la dernière session, centré sous son point (à 11 px, W - 10 le
    # faisait sortir du cadre).
    x0, x1, y0, y1 = 40, W - 18, 74, 272
    bw = (x1 - x0) / len(sess)
    X = lambda s: x0 + (sess.index(s) + 0.5) * bw  # noqa: E731
    Y = lambda v: y1 - v / 100 * (y1 - y0)  # noqa: E731
    L = T[LANG]
    e = cadre(330, "as", L["t3"], L["s3"], _desc_serie())
    for v in range(0, 101, 25):
        e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (x0, Y(v), x1, Y(v), GRID))
        e.append(txt(x0 - 6, Y(v) + 4, L["pct"].format(v), FS_D, MUTED, "end"))
    segs = collections.OrderedDict()
    for s, v, _, _, seg in SERIE:
        segs.setdefault(seg, []).append((s, v))
    for k, (seg, pts) in enumerate(segs.items()):
        xa, xb = X(pts[0][0]) - bw / 2 + 1, X(pts[-1][0]) + bw / 2 - 1
        if k % 2 == 0:
            e.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="#f3f2ee"/>' % (xa, y0, xb - xa, y1 - y0))
        e.append(txt((xa + xb) / 2, y0 - 6, str(seg), FS_D, INK2, "middle", "600"))
        if len(pts) > 1:
            e.append('<polyline fill="none" stroke="%s" stroke-width="1.6" points="%s"/>'
                     % (BLEU, " ".join("%.1f,%.1f" % (X(s), Y(v)) for s, v in pts)))
        for s, v in pts:
            e.append('<circle cx="%.1f" cy="%.1f" r="3.4" fill="%s"/>' % (X(s), Y(v), BLEU))
    # 13/12/2026 (contrôle des figures, P3) : le cercle vide (60 %) chevauchait le point plein (62 %). Décalé de 4 px à
    # droite, il se posait sur le segment vers 2020-2021 et se lisait comme un point du tracé (contrôles C3 N2, C4) :
    # décalé de 8 px à GAUCHE, il ne touche plus le point plein (1,4 px de blanc entre leurs bords, contour compris), reste
    # à 2,9 px du segment qui arrive de 2018-2019, à l'écart du segment sortant, et dans le pas de sa session (28,8 px).
    e.append('<circle cx="%.1f" cy="%.1f" r="3.4" fill="#ffffff" stroke="%s" stroke-width="1.4"/>' % (X(REVISION[0]) - 8, Y(REVISION[1]), BLEU))
    # Sessions repérées sous l'axe. À 11 px, un libellé (« 2024-2025 ») est plus large que deux pas de session : la
    # dernière session, à deux pas de « 2022-2023 », passe sur une seconde ligne au lieu de la toucher. Largeur estimée
    # par excès (0,62 em par caractère : les polices système les plus larges) ; le rendu tranche.
    larg, x_prec, bas = 0.62 * FS_D * len(sess[0]), None, False
    for s in sess:
        a = int(s[:4])
        if a % 5 == 2 or s == "2024-2025":
            bas = x_prec is not None and not bas and X(s) - x_prec < larg + 8
            e.append(txt(X(s), y1 + (30 if bas else 16), s, FS_D, MUTED, "middle"))
            x_prec = X(s)
    # Légende sur sa propre ligne, à gauche : sous la dernière session, à droite, elle se lisait à la suite de son libellé.
    e.append(txt(0, y1 + 46, L["leg3"], FS_D, INK2))
    return pf.pied(e, 330 + 2, W, blocs_pied(L["src3"], L["note3"]), GRID)


def fig_serie_m(r: dict, A: dict) -> str:
    """Version téléphone : une ligne par session, le point sur une échelle de 0 à 100 %, la valeur en gras ; segments en fonds
    alternés, numérotés à droite ; la valeur de 2019-2020 du rapport suivant en cercle vide, sur sa propre ligne."""
    L = T[LANG]
    e, y = pf.tete_mobile("asm", L["t3"], _desc_serie(), INK, FONT, 30)
    for l in pf.coupe(L["s3"], 36):
        y += 18
        e.append('<text x="0" y="%d" font-size="13.5" fill="%s">%s</text>' % (y, INK2, esc(l)))
    xa, xb = 84, 214
    X = lambda v: xa + v / 100 * (xb - xa)  # noqa: E731
    y += 24
    for v in (0, 50, 100):
        e.append('<text x="%.1f" y="%d" font-size="13.5" fill="%s" text-anchor="middle">%s</text>'
                 % (X(v), y, MUTED, esc(L["pct"].format(v))))
    y += 6
    pas = 19
    lignes = [(s, v, seg, False) for s, v, _, _, seg in SERIE]
    lignes.insert(17, (REVISION[0], REVISION[1], 5, True))
    for k, seg in enumerate(SEGMENTS):
        grp = [x for x in lignes if x[2] == seg]
        if k % 2 == 0:
            e.append('<rect x="0" y="%d" width="300" height="%d" fill="#f3f2ee"/>' % (y, pas * len(grp)))
        e.append('<text x="298" y="%d" font-size="13.5" fill="%s" text-anchor="end">%s</text>' % (y + 14, MUTED, seg))
        for s, v, _, rev in grp:
            if not rev:
                e.append('<text x="2" y="%d" font-size="13.5" fill="%s">%s</text>' % (y + 14, INK, esc(s)))
            e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (xa, y + 9.5, xb, y + 9.5, GRID))
            if rev:
                e.append('<circle cx="%.1f" cy="%.1f" r="4" fill="#ffffff" stroke="%s" stroke-width="1.5"/>' % (X(v), y + 9.5, BLEU))
            else:
                e.append('<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (X(v), y + 9.5, BLEU))
            e.append('<text x="%d" y="%d" font-size="13.5" font-weight="600" fill="%s">%s</text>'
                     % (xb + 10, y + 14, INK2, esc(L["pct"].format(_val_serie(v)))))
            y += pas
    y += 6
    for l in pf.coupe(L["leg3m"], 38):
        y += 17
        e.append('<text x="0" y="%d" font-size="13.5" fill="%s">%s</text>' % (y, INK2, esc(l)))
    return pf.pied_mobile(e, y + 10, blocs_pied(L["src3"], L["note3"], True), GRID)


def _pct_delai(x: dict, k: str = "D6") -> str:
    return T[LANG]["pct"].format(round(100 * x[k] / x["den"]))


def _desc_delai(r: dict, A: dict) -> str:
    L = T[LANG]
    parts = [L["d4s"].format(s=s, den=nb(x["den"]), p6=_pct_delai(x), pa=_pct_delai(x, "A"))
             for s, x in r["e4"]["sessions"].items()]
    return L["d4"].format(r=A["releve"], liste=SEP_DESC[LANG].join(parts), exc=r["e4"]["exception"])


def _barre_delai(e, x: dict, xa: float, largeur: float, y: float, h: float) -> None:
    """Une barre empilée à 100 % des mesures à prendre ; filet blanc d'un pixel entre segments ; trait noir à la moitié."""
    a, segs = 0, segments_delai(x)
    dernier = max(i for i, v in enumerate(segs) if v)
    for i, (v, col) in enumerate(zip(segs, COUL_DELAI)):
        if v:
            x1, x2 = xa + largeur * a / x["den"], xa + largeur * (a + v) / x["den"]
            w = max(x2 - x1 - (1 if i < dernier else 0), 1)
            e.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%d" fill="%s"/>' % (x1, y, w, h, col))
        a += v
    xm = xa + largeur / 2
    e.append(trait_moitie(xm, y - 3, xm, y + h + 3))


def fig_delai(r: dict, A: dict) -> str:
    L = T[LANG]
    x0, x1, y0, pas = 78, 552, 94, 28
    X = lambda v: x0 + v / 100 * (x1 - x0)  # noqa: E731
    e = cadre(350, "ad", L["t4"], L["s4"], _desc_delai(r, A))
    # Légende sur deux lignes, dans l'ordre des segments ; le trait noir en dernier.
    for y, items in ((58, list(zip(COUL_DELAI[:3], L["l4"][:3]))), (76, list(zip(COUL_DELAI[3:], L["l4"][3:6])))):
        x = 0
        for col, lab in items:
            e.append('<rect x="%d" y="%d" width="11" height="11" fill="%s"/>' % (x, y - 9, col))
            e.append(txt(x + 16, y, lab, FS_D, INK2))
            x += 16 + 0.62 * FS_D * len(lab) + 18
    e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="2"/>' % (x + 5, 76 - 11, x + 5, 76 + 2, INK))
    e.append(txt(x + 16, 76, L["l4"][6], FS_D, INK2))
    yb = y0 + pas * len(SESSIONS)
    for v in range(0, 101, 25):
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (X(v), y0 - 4, X(v), yb + 2, GRID))
        e.append(txt(X(v), yb + 16, L["pct"].format(v), FS_D, MUTED, "middle"))
    for i, (s, x) in enumerate(r["e4"]["sessions"].items()):
        y = y0 + i * pas
        e.append(txt(0, y + 15, s, FS_D, INK))
        _barre_delai(e, x, x0, x1 - x0, y, 20)
        e.append(txt(X(100) + 6, y + 14, L["e4"].format(_pct_delai(x)), FS_D, INK2))
    return pf.pied(e, yb + 26, W, blocs_pied(L["src4"], _note_u(r, "note4")), GRID)


def fig_delai_m(r: dict, A: dict) -> str:
    """Version téléphone : légende en colonne, par session le libellé, la barre à 100 %, puis la part à six mois en gras."""
    L = T[LANG]
    e, y = pf.tete_mobile("adm", L["t4"], _desc_delai(r, A), INK, FONT, 30)
    for l in pf.coupe(L["s4"], 36):
        y += 18
        e.append('<text x="0" y="%d" font-size="13.5" fill="%s">%s</text>' % (y, INK2, esc(l)))
    y += 6
    for col, lab in zip(COUL_DELAI, L["l4"][:6]):
        y += 19
        e.append('<rect x="0" y="%d" width="12" height="12" fill="%s"/>' % (y - 11, col))
        e.append('<text x="17" y="%d" font-size="13.5" fill="%s">%s</text>' % (y, INK2, esc(lab)))
    y += 19
    e.append('<line x1="6" y1="%d" x2="6" y2="%d" stroke="%s" stroke-width="2"/>' % (y - 12, y + 2, INK))
    e.append('<text x="17" y="%d" font-size="13.5" fill="%s">%s</text>' % (y, INK2, esc(L["l4"][6])))
    y += 10
    for s, x in r["e4"]["sessions"].items():
        y += 18
        e.append('<text x="0" y="%d" font-size="13.5" fill="%s">%s</text>' % (y, INK, esc(s)))
        y += 5
        _barre_delai(e, x, 0, 300, y, 14)
        y += 14 + 16
        e.append('<text x="0" y="%d" font-size="13.5" font-weight="600" fill="%s">%s</text>'
                 % (y, INK2, esc(L["e4"].format(_pct_delai(x)))))
        y += 6
    return pf.pied_mobile(e, y + 8, blocs_pied(L["src4"], _note_u(r, "note4"), True), GRID)


MONTRE = {
    "fr": {"statut": "Au {releve}, selon le baromètre, {L_att} des {nlois} lois promulguées d'octobre 2017 à septembre 2025, hors "
                     "conventions, comportaient encore au moins une mesure classée « en attente » ; {L_tout} avaient reçu toutes leurs "
                     "mesures, {L_dir} étaient classées sans mesure à prendre et une n'avait pas d'échéancier.",
           "mesures": "Au {releve}, sur les {nmes} mesures d'application recensées par le baromètre pour les lois promulguées "
                      "d'octobre 2017 à septembre 2025, {P} ont un acte publié identifié, {A} sont en attente, {S} sont indiquées "
                      "sans objet et {U} ont un statut incomplet.",
           "lois": "Les lois d'application directe restent sous la moitié dans {nautres} sessions sur {nsessions}, quelle que soit "
                   "la source ; en {ct_session}, le baromètre en compte {ct_baro} sur {ct_N}. Les deux sources classent "
                   "différemment {ndesacc} des {nlois} lois.",
           "serie": "Le taux publié par le Sénat repose sur {nsegments} définitions successives depuis 2002-2003 : les segments ne "
                    "se lisent pas comme une seule série.",
           "delai": "Au {releve}, selon le délai que le baromètre publie pour chaque mesure, {e4_d6} des {e4_den} mesures à "
                    "prendre (appliquées ou en attente) des lois promulguées d'octobre 2017 à septembre 2025, hors conventions, "
                    "avaient paru dans les six mois suivant la loi ({e4_pct6}) ; moins de la moitié dans {e4_sous_moitie} "
                    "sessions sur {e4_nsessions}, la seule exception étant {e4_exc_session} ({e4_exc_pct})."},
    "en": {"statut": "On {releve}, according to the barometer, {L_att} of the {nlois} laws promulgated in France from October 2017 "
                     "to September 2025, excluding treaties, still had at least one measure classified as pending; {L_tout} had "
                     "received all their measures, {L_dir} were classified as having no measure to take "
                     "and one had no schedule.",
           "mesures": "On {releve}, of the {nmes} implementing measures listed by the barometer for the laws promulgated in France "
                      "from October 2017 to September 2025, {P} have an identified published instrument, {A} are pending, {S} are "
                      "classified as “not applicable” (sans objet) and {U} have an incomplete status.",
           "lois": "Directly applicable laws stay below half in {nautres} sessions out of {nsessions}, whatever the source; in "
                   "{ct_session}, the barometer counts {ct_baro} out of {ct_N}. The two sources classify {ndesacc} of the {nlois} "
                   "laws differently.",
           "serie": "The rate published by the French Senate rests on {nsegments} successive definitions since 2002-2003: the "
                    "segments do not read as a single series.",
           "delai": "On {releve}, according to the time to publication that the barometer publishes for each measure, {e4_d6} of "
                    "the {e4_den} "
                    "measures to be taken (applied or pending) for the laws promulgated in France from October 2017 to "
                    "September 2025, excluding treaties, had been published within six months of the law ({e4_pct6}); fewer "
                    "than half in {e4_sous_moitie} sessions out of {e4_nsessions}, the only exception being {e4_exc_session} "
                    "({e4_exc_pct})."},
}
FIGS = ("statut", "mesures", "lois", "serie", "delai")


def fiches(figs: dict, A: dict, A_en: dict) -> dict:
    """Fiches « Réutiliser » : titre, source et précaution LUS dans le SVG servi (classes du pied commun)."""
    res = {}
    for lang, suf, AA in (("fr", "", A), ("en", "-en", A_en)):
        out = []
        for ident in FIGS:
            fichier = "appliquer-%s%s" % (ident, suf)
            svg = figs[fichier + ".svg"]
            titre = html.unescape(re.search(r"<title[^>]*>(.*?)</title>", svg).group(1))
            src, note, lic = pf.lire(svg, "pied-source"), pf.lire(svg, "pied-note"), pf.lire(svg, "pied-licence")
            if not src or not note or lic.replace(" ", " ") != LICENCES[lang]:
                raise Arret("fiche %s : pied illisible" % fichier)
            out.append(dict(id=ident, fichier=fichier, titre=titre, montre=MONTRE[lang][ident].format(**AA), source=src,
                            precaution=note))
        res[lang] = out
    return res


def csv_texte(r: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["serie", "session", "categorie", "valeur", "unite", "source"])
    for s in SESSIONS:
        for k in STATUTS:
            w.writerow(["lois_statut", s, k, r["statut"][s].get(k, 0), "lois", "barometre, etat au %s" % RELEVE])
    for x in r["lignes"]:
        for k, lab in (("N", "lois_promulguees_hors_conventions"), ("baro", "lois_directes_barometre"),
                       ("senat", "lois_directes_senat_liste"), ("D", "lois_directes_deux_sources"),
                       ("U", "lois_classement_incertain")):
            w.writerow(["lois", x["session"], lab, x[k], "lois", "barometre %s ; rapports du Senat" % RELEVE])
    for s in SESSIONS:
        for k, lab in (("P", "acte_publie_identifie"), ("A", "en_attente"), ("S", "sans_objet"), ("U", "statut_incomplet")):
            w.writerow(["mesures", s, lab, r["cl"][s].get(k, 0), "mesures", "barometre, etat au %s" % RELEVE])
    for k in [k for k, _ in TRI] + ["indetermine"]:
        w.writerow(["sans_objet_tri_observation", "2017-2025", k, r["tri"].get(k, 0), "mesures",
                    "barometre, etat au %s ; tri par regles ecrites (generateur), pas un reclassement" % RELEVE])
    for s, v, pg, _, seg in SERIE:
        w.writerow(["taux_senat", s, "segment_%d" % seg, v, "%", "Senat, %s" % pg.replace("|", " p. ")])
    w.writerow(["taux_senat", REVISION[0], "segment_5_rapport_suivant", REVISION[1], "%", "Senat, %s" % REVISION[2].replace("|", " p. ")])
    for k, leg in (("sgg16", "XVIe legislature, decrets"), ("sgg17", "XVIIe legislature, decrets ou arretes")):
        w.writerow(["taux_sgg", leg, "taux_bilan_30-06-2026", r["sgg"][k]["taux"], "%", "SGG, bilan semestriel au %s" % SGG_DATE[2]])
    for k in r["com"]["rang"]:
        w.writerow(["lois_en_attente_par_commission", "2017-2025", COMMISSIONS[k][0], r["com"]["lois"][k], "lois",
                    "Barometre de l'application des lois, commission de l'Assemblee saisie au fond"])
        w.writerow(["mesures_en_attente_par_commission", "2017-2025", COMMISSIONS[k][0], r["com"]["mesures"][k], "mesures",
                    "Barometre de l'application des lois, commission de l'Assemblee saisie au fond"])
    # E4 (13/12/2026) : délai de parution, par session de la loi et pour les huit sessions ; seuils au plus 182, 365, 730 j
    src = ("barometre, delai publie par mesure (de la loi au referencement de l'acte), etat au %s ; mesures a prendre = "
           "appliquees (avec ou sans acte identifie) + en attente, comme chez le producteur" % RELEVE)
    for s, x in list(r["e4"]["sessions"].items()) + [("2017-2025", r["e4"]["total"])]:
        for k, v in zip(("a_prendre", "parues_6_mois", "parues_6_12_mois", "parues_12_24_mois", "parues_plus_24_mois",
                         "appliquees_delai_non_publie", "en_attente"), [x["den"]] + segments_delai(x)):
            w.writerow(["mesures_delai", s, k, v, "mesures", src])
        w.writerow(["mesures_delai", s, "mediane_delai_parues", x["med"], "jours", src])
        # 13/12/2026 : moyenne des délais des mesures parues (confrontée au délai moyen du Sénat, E4g) et sensibilité du
        # seuil de six mois à la semaine de référencement (E4h)
        w.writerow(["mesures_delai", s, "moyenne_delai_parues", x["moy"], "jours", src])
        w.writerow(["mesures_delai", s, "parues_6_mois_et_%d_jours" % REFERENCEMENT_J, x["D6s"], "mesures", src])
    for s, x in r["e4"]["senat"].items():  # tel que publié : « <m> mois et <j> jours », en deux lignes, sans conversion
        for k in ("mois", "jours"):
            w.writerow(["delai_moyen_senat", s, "publie_%s" % k, x[k], k, "Senat, %s p. %s" % tuple(x["document"].split("|"))])
    return buf.getvalue()


def autotest(S: dict) -> list[str]:
    out = []
    hl = S["lois"][0]
    hm = S["mesures"][0]
    iObs = hm.index("Objectif initial de publication, observations")

    def reclasse(m):  # 2017-1754 : appliquée après ses décrets -> « directe » au registre
        for r in m["registre"]:
            if r["num_loi"] == "2017-1754":
                r["directe_baro"] = "oui"

    def convention(m):
        i = hl.index("Loi autorisant la ratification d'accords internationaux")
        for l in m["lois"][1:]:
            if l[i] == "oui":
                l[i] = "non"
                return

    def attente(m):
        for l in m["mesures"][1:]:
            if l[hm.index("État")] == "appliqué":
                l[hm.index("État")] = "en attente d'application"
                return

    def citation(m):
        k = "r19-523|13"
        m["pages"][k] = dict(m["pages"][k], texte=m["pages"][k]["texte"].replace("82,4 %", "84,2 %"))

    def sous_moitie(m):  # 2018-2019 : 4 lois « directes » au baromètre reclassées non directes, partout
        n = 0  # cohérente avec les effectifs annoncés, pour que seule A4 puisse la voir
        for r in m["registre"]:
            if r["session"] == "2018-2019" and r["directe_baro"] == "oui" and n < 4:
                if r["directe_senat"] == "oui":
                    m["effectifs"]["2018-2019"]["annonces"]["directe"] -= 1
                r["directe_baro"], r["directe_senat"] = "non", "non"
                n += 1
                for l in m["lois"][1:]:
                    if l[2] == r["jorf"]:
                        l[hl.index("Loi d'application directe")] = "non"

    def sans_echeancier(m):  # une loi qui attend une mesure, déclarée aussi « sans échéancier » : deux statuts (A8)
        att = {l[1] for l in m["mesures"][1:] if l[hm.index("État")] == "en attente d'application"}
        for l in m["lois"][1:]:
            if l[2] in att:
                l[hl.index("Loi sans échéancier")] = "oui"
                return

    def ecarte_sans_motif(m):  # un « sans objet » qui commence par « Décret » sans référence ni motif connu (A5 bis)
        for l in m["mesures"][1:]:
            if l[hm.index("État")] == "sans objet" and not LARGE_ACTE.match(l[iObs]):
                l[iObs] = "Décret simple, sans référence"
                return

    def sgg_altere(m):  # le relevé du SGG modifié après coup : l'empreinte du navigateur ne tient plus (A7)
        m["sgg_sha"] = hashlib.sha256(m["sgg"].replace("91%", "92%").encode("utf-8")).hexdigest()

    def plus4(m):  # le taux 2023-2024 hors différées à 63 % dans la page ET dans le script : A7 passe, A9 mord
        k = "r24-710|3"
        m["pages"][k] = dict(m["pages"][k], texte=m["pages"][k]["texte"].replace("s'élève à 62 %", "s'élève à 63 %"))
        CITATIONS["cit_2324_62"] = ("r24-710|3", CITATIONS["cit_2324_62"][1].replace("62 %", "63 %"))
        TR["cit_2324_62"] = TR["cit_2324_62"].replace("62%", "63%")

    def ce_principe(m):  # la formule du délai raisonnable retirée de la décision de 2011 (A10)
        m["ce"]["343188"] = dict(m["ce"]["343188"], texte=m["ce"]["343188"]["texte"].replace("délai raisonnable", "délai"))

    def titre_convention(m):  # une loi écartée dont le titre n'autorise ni ratification, ni approbation, ni adhésion (A2)
        i = hl.index("Loi autorisant la ratification d'accords internationaux")
        for l in m["lois"][1:]:
            if l[i] == "oui":
                l[1] = "LOI n° 2099-1 relative a un objet interne"
                return

    def moitie(m):  # 40 lois en attente (hors 2017-2018) reçoivent toutes leurs mesures, fichier des lois tenu à jour (A8 bis)
        iE, iNapp = hm.index("État"), hl.index("Nombre de mesures appliquées")
        lois = {l[2]: l for l in m["lois"][1:]}
        att = collections.defaultdict(list)
        for l in m["mesures"][1:]:
            if l[iE] == "en attente d'application" and session(lois[l[1]][0]) != "2017-2018":
                att[l[1]].append(l)
        for j in sorted(att)[:40]:
            for l in att[j]:
                l[iE] = "appliqué"
            lois[j][iNapp] = str(int(lois[j][iNapp]) + len(att[j]))

    def paraphrase(m):  # l'al. 1 de l'art. 61 ne mentionne plus les lois organiques : la paraphrase de la page tombe (A1)
        m["const"]["art61"] = dict(m["const"]["art61"], texte=m["const"]["art61"]["texte"].replace("Les lois organiques, ", ""))

    iCom = hl.index("Libellé de la commission de l'Assemblée saisie au fond")

    def attente_par_loi(m):
        iE = hm.index("État")
        c = collections.Counter(l[1] for l in m["mesures"][1:] if l[iE] == "en attente d'application")
        return {l[2]: (l, c[l[2]]) for l in m["lois"][1:] if c[l[2]]}

    def com_inconnue(m):  # une loi en attente sans commission reconnue (C0)
        l, _ = next(iter(attente_par_loi(m).values()))
        l[iCom] = "Commission inconnue"

    def speciales(m):  # vingt lois en attente passées en commission spéciale : elle entre dans les quatre premières (C2)
        for l, _ in list(attente_par_loi(m).values())[:20]:
            l[iCom] = "Commission spéciale chargée d'un essai"

    def egalite_mesures(m):  # des lois des affaires sociales déplacées jusqu'à égaliser deux commissions en mesures (C3)
        ap = attente_par_loi(m)
        def nom(l):
            return next(k for k, (d, _f, _e) in COMMISSIONS.items() if l[iCom].strip().startswith(d))
        tot = collections.Counter()
        for l, n in ap.values():
            tot[nom(l)] += n
        soc = [(l, n) for l, n in ap.values() if nom(l) == "sociales"]
        for cible in [k for k in tot if k not in ("sociales", "speciale")]:
            if (tot["sociales"] - tot[cible]) % 2:
                continue
            s = (tot["sociales"] - tot[cible]) // 2
            atteint = {0: []}
            for i, (l, n) in enumerate(soc):
                for v, chemin in list(atteint.items()):
                    if v + n <= s and v + n not in atteint:
                        atteint[v + n] = chemin + [i]
            if s in atteint:
                texte = next(d for k, (d, _f, _e) in COMMISSIONS.items() if k == cible)
                for i in atteint[s]:
                    soc[i][0][iCom] = texte
                return
        raise Arret("autotest : egalite de mesures introuvable")

    # --- E4 (13/12/2026) : mutations des délais (extrait), du témoin, de la circulaire et des règles
    iE, iA, iDel = hm.index("État"), hm.index("Identifiant décret"), hm.index("Délai d'application (en jours)")
    iConv = hl.index("Loi autorisant la ratification d'accords internationaux")

    def mesures_p(m, garder):  # mesures appliquées avec acte des lois du champ dont la session vérifie garder(session)
        ses = {l[2]: session(l[0]) for l in m["lois"][1:] if l[iConv] != "oui"}
        return [l for l in m["mesures"][1:] if l[1] in ses and garder(ses[l[1]]) and l[iE] == "appliqué" and l[iA].strip()]

    def delai_non_entier(m):  # E4a
        mesures_p(m, lambda s: True)[0][iDel] = "12,5"

    def sous_moitie_1718(m):  # 2017-2018 : toutes ses mesures parues dans les six mois passent à 400 j (E4c : aucune exception)
        for l in mesures_p(m, lambda s: s == "2017-2018"):
            if int(l[iDel]) <= SIX_MOIS:
                l[iDel] = "400"

    def seconde_moitie(m):  # 2018-2019 : ses délais au-delà de six mois ramenés à 100 j (E4c : deux exceptions)
        for l in mesures_p(m, lambda s: s == "2018-2019"):
            if int(l[iDel]) > SIX_MOIS:
                l[iDel] = "100"

    def den_sans_objet(m):  # dénominateur avec les « sans objet », pour le champ comme pour le témoin (E4b)
        globals()["ETATS_DEN"] = ETATS_DEN + ("S",)

    # --- 13/12/2026 (application des relectures et de la décision P1-1) : U au dénominateur, U sans délai, écartés parmi
    # les « non pris », [sic] de la citation de 2023, date prévue des mesures parues
    def den_sans_u(m):  # dénominateur sans les U (règle d'avant la décision) : le témoin ne retrouve plus 14 569 (E4b)
        globals()["ETATS_DEN"] = tuple(k for k in ETATS_DEN if k != "U")

    def u_avec_delai(m):  # une mesure appliquée sans acte reçoit un délai publié (E4a)
        for l in m["mesures"][1:]:
            if l[iE] == "appliqué" and not l[iA].strip():
                l[iDel] = "100"
                return
        raise Arret("autotest : aucune mesure U dans l'extrait")

    def ecarte_hors_non_pris(m):  # un écarté « Décret non pris » qui relève aussi d'une autre règle du tri (A5 bis)
        for l in m["mesures"][1:]:
            if l[iE] == "sans objet" and l[iObs].strip() == "Décret non pris.":
                l[iObs] = "Décret non pris, mesure déjà appliquée par un texte existant."
                return
        raise Arret("autotest : écarté « Décret non pris. » introuvable")

    def sic_absent(m):  # la graphie de la décision devient « deux cents », dans la décision ET dans la citation (A10)
        num, c = CIT_CE["cit_ce_astreinte"]
        CIT_CE["cit_ce_astreinte"] = (num, c.replace("deux cent ", "deux cents "))
        m["ce"][num] = dict(m["ce"][num], texte=m["ce"][num]["texte"].replace("deux cent euros", "deux cents euros"))

    def dates_prevues(m):  # toutes les mesures parues reçoivent une date prévue (E4i)
        iDP = hm.index("Date prévue")
        for l in mesures_p(m, lambda s: True):
            l[iDP] = "2020-01-01"

    def total_hors(m):  # hors 2017-2018, les mesures parues dans les six mois passent à 400 j : total sous 30 % (E4d)
        for l in mesures_p(m, lambda s: s != "2017-2018"):
            if int(l[iDel]) <= SIX_MOIS:
                l[iDel] = "400"

    def mediane_longue(m):  # délais de 183 à 517 j portés à 600 j : D6 inchangé, médiane au-delà de seize mois (E4e)
        for l in mesures_p(m, lambda s: True):
            if SIX_MOIS < int(l[iDel]) < 518:
                l[iDel] = "600"

    def circulaire(m):  # la citation de la page ne figure plus dans la circulaire archivée (E4f)
        CIT_CIRC["cit_circ_6mois"] = CIT_CIRC["cit_circ_6mois"].replace("six mois", "trois mois")

    def stat_alteree(m):  # page de statistiques modifiée après archivage : l'empreinte ne tient plus (E4b)
        m["stat_sha"] = hashlib.sha256(m["stat"].replace("30 %", "31 %").encode("utf-8")).hexdigest()

    def seuil_183(m):  # seuil changé dans le générateur seul : le témoin rejoué ne vaut plus celui de l'extracteur (E4b)
        globals()["SIX_MOIS"] = SIX_MOIS + 1

    # --- 13/12/2026 (lot promesses-d) : A12 refaite, A7 et A10 étendues, A3 bis, A2-2526, E4g, E4h
    def serie_valeur(m, sess, nouv):  # valeur d'un point changée DANS la page archivée ET dans SERIE : A7 passe
        i = [x[0] for x in SERIE].index(sess)
        s_, v, pg, c, seg = SERIE[i]
        val, nval = ("%g" % v).replace(".", ","), ("%g" % nouv).replace(".", ",")
        c2 = re.sub(r"(?<![\d,])%s( ?%%)" % re.escape(val), lambda mm: nval + mm.group(1), c, count=1)
        t = m["pages"][pg]["texte"]
        if t.count(norm(c)) != 1:
            raise Arret("autotest : citation de serie %s non unique dans sa page" % sess)
        m["pages"][pg] = dict(m["pages"][pg], texte=t.replace(norm(c), norm(c2)))
        SERIE[i] = (s_, nouv, pg, c2, seg)

    def serie_segment(sess, seg):
        i = [x[0] for x in SERIE].index(sess)
        SERIE[i] = SERIE[i][:4] + (seg,)

    def seg_borne(m):  # 2015-2016 rendue au segment 4 : le segment de lecture ne commence plus en 2015-2016 (A12)
        serie_segment("2015-2016", 4)

    def seg_sept(m):  # une septième définition (A12 : « six définitions », légende « 1 à 6 »)
        serie_segment("2024-2025", 7)

    def max_double(m):  # 2016-2017 à 78 % comme 2017-2018 : maximum non unique (A12)
        serie_valeur(m, "2016-2017", 78)

    def fin_haute(m):  # 2023-2024 à 80 % : la dernière valeur n'est plus sous le maximum (A12, via le maximum)
        serie_valeur(m, "2023-2024", 80)

    def monte_pas(m):  # 2016-2017 à 70 % : la série ne monte plus strictement jusqu'au maximum (A12)
        serie_valeur(m, "2016-2017", 70)

    def deux_remontees(m):  # 2022-2023 à 66 % : seconde hausse après le maximum (A12)
        serie_valeur(m, "2022-2023", 66)

    def sans_remontee(m):  # 2021-2022 à 56 %, 2022-2023 à 55 %, 2023-2024 à 54 % : plus aucune hausse après le maximum (A12)
        for sess, v in (("2021-2022", 56), ("2022-2023", 55), ("2023-2024", 54)):
            serie_valeur(m, sess, v)

    def cit_segment(m):  # la pièce du taux brut de 2012-2013 altérée (A7)
        k = "r13-623|31"
        m["pages"][k] = dict(m["pages"][k], texte=m["pages"][k]["texte"].replace("application 56 %", "application 58 %"))

    def ce_astreinte_2021(m):  # l'astreinte de 2021 changée dans la décision archivée (A10)
        m["ce"]["441660"] = dict(m["ce"]["441660"], texte=m["ce"]["441660"]["texte"].replace(
            "Une astreinte de 200 euros", "Une astreinte de 300 euros"))

    iEt = hm.index("État")

    def directe_autre_etat(m):  # une loi « sans mesure à prendre » dont une mesure passe à un état inconnu (A3 bis)
        dirs = {l[2] for l in m["lois"][1:] if l[hl.index("Loi d'application directe")] == "oui"
                and not l[1].startswith("LOI n° 2025-138 ")}
        for l in m["mesures"][1:]:
            if l[1] in dirs and l[iEt] == "sans objet":
                l[iEt] = "abandonné"
                return
        raise Arret("autotest : aucune loi directe avec mesure")

    h26 = S["lois_2526"][0]

    def conv_2526(m):  # bloc 2025-2026 : une convention dont le drapeau tombe (A2-2526, définition par le titre)
        i = h26.index("Loi autorisant la ratification d'accords internationaux")
        for l in m["lois_2526"][1:]:
            if l[i] == "oui":
                l[i] = "non"
                return

    def coherence_2526(m):  # bloc 2025-2026 : une mesure en attente devenue appliquée, fichier des lois inchangé (A2-2526)
        hm26 = m["mesures_2526"][0]
        for l in m["mesures_2526"][1:]:
            if l[hm26.index("État")] == "en attente d'application":
                l[hm26.index("État")] = "appliqué"
                return

    def delai_senat(m):  # le délai du Sénat de 2021-2022 changé dans SEN_DELAI seul : plus dans sa citation (E4g)
        c, _t, f = SEN_DELAI["2021-2022"]
        SEN_DELAI["2021-2022"] = (c, "5 mois et 21 jours", f)

    def semaine(m):  # délais de 190 à 213 j ramenés à 185 j : D6 et médiane inchangés, part à 189 j + 5 points (E4h)
        for l in mesures_p(m, lambda s: True):
            if SIX_MOIS + REFERENCEMENT_J < int(l[iDel]) <= 213:
                l[iDel] = "185"

    def moyenne_courte(m):  # délais de 2024-2025 au-delà de 190 j ramenés à 190 j : parts à 182 et 189 j inchangées (E4j)
        for l in mesures_p(m, lambda s: s == "2024-2025"):
            if int(l[iDel]) > 190:
                l[iDel] = "190"

    sauve_serie, sauve_sen = list(SERIE), dict(SEN_DELAI)
    sauve_glob, sauve_circ = {"ETATS_DEN": ETATS_DEN, "SIX_MOIS": SIX_MOIS}, dict(CIT_CIRC)
    sauve_cit, sauve_tr, sauve_ce = dict(CITATIONS), dict(TR), dict(CIT_CE)
    for nom, mut, pref in (("commission inconnue", com_inconnue, "C0"), ("commission speciale dans les quatre premieres", speciales, "C2"),
                           ("deux commissions a egalite de mesures", egalite_mesures, "C3"),
                           ("2017-1754 reclassee directe", reclasse, "A3"), ("convention reintegree", convention, "A2"),
                           ("mesure appliquee -> en attente", attente, "A5"), ("citation SGG alteree", citation, "A7"),
                           ("2018-2019 sous la moitie", sous_moitie, "A4"),
                           ("loi en attente et sans echeancier", sans_echeancier, "A8"),
                           ("sans objet « Decret » sans motif", ecarte_sans_motif, "A5 bis"),
                           ("releve SGG modifie", sgg_altere, "A7"), ("2023-2024 hors differees a 63 %", plus4, "A9"),
                           ("formule du delai raisonnable retiree", ce_principe, "A10"),
                           ("art. 61 al. 1 sans lois organiques", paraphrase, "A1"),
                           ("convention au titre hors definition", titre_convention, "A2"),
                           ("40 lois en attente completees", moitie, "A8 bis"),
                           ("delai d'une mesure non entier", delai_non_entier, "E4a"),
                           ("2017-2018 sous la moitie", sous_moitie_1718, "E4c"),
                           ("2018-2019 au-dessus de la moitie", seconde_moitie, "E4c"),
                           ("denominateur avec les sans objet", den_sans_objet, "E4b"),
                           ("denominateur sans les U", den_sans_u, "E4b"),
                           ("mesure U avec un delai publie", u_avec_delai, "E4a"),
                           ("ecarte « Decret non pris » classe ailleurs", ecarte_hors_non_pris, "A5 bis"),
                           ("[sic] sans sa graphie dans la citation", sic_absent, "A10"),
                           ("date prevue pour toutes les mesures parues", dates_prevues, "E4i"),
                           ("page de statistiques alteree", stat_alteree, "E4b"),
                           ("seuil a 183 j dans le generateur seul", seuil_183, "E4b"),
                           ("total sous 30 %", total_hors, "E4d"),
                           ("mediane au-dela de seize mois", mediane_longue, "E4e"),
                           ("citation de la circulaire alteree", circulaire, "E4f"),
                           ("2015-2016 au segment 4", seg_borne, "A12"), ("septieme definition", seg_sept, "A12"),
                           ("2016-2017 a 78 % (maximum double)", max_double, "A12"),
                           ("2023-2024 a 80 % (fin au-dessus du maximum)", fin_haute, "A12"),
                           ("2016-2017 a 70 % (ne monte plus)", monte_pas, "A12"),
                           ("2022-2023 a 66 % (deux remontees)", deux_remontees, "A12"),
                           ("2021-2024 a 56, 55, 54 % (aucune remontee)", sans_remontee, "A12"),
                           ("piece du taux brut 2012-2013 alteree", cit_segment, "A7"),
                           ("astreinte de 2021 alteree", ce_astreinte_2021, "A10"),
                           ("loi directe avec une mesure a l'etat inconnu", directe_autre_etat, "A3 bis"),
                           ("convention 2025-2026 sans drapeau", conv_2526, "A2-2526"),
                           ("mesure 2025-2026 appliquee sans le fichier des lois", coherence_2526, "A2-2526"),
                           ("delai du Senat 2021-2022 altere", delai_senat, "E4g"),
                           ("delais de 190 a 213 j ramenes a 185 j", semaine, "E4h"),
                           ("moyenne 2024-2025 sous le delai du Senat", moyenne_courte, "E4j")):
        m = copy.deepcopy(S)
        try:
            mut(m)
            calculer(m)
            raise Arret("mutation %s : aucune garde n'a mordu, controle ABSENT" % nom)
        except Arret as e:
            if not str(e).startswith(pref + " ") or str(e).startswith("mutation"):
                raise Arret("mutation %s : attendu %s, obtenu : %s" % (nom, pref, str(e)[:90]))
            out.append("%s -> %s" % (nom, str(e)[:130]))
        finally:
            CITATIONS.clear()
            CITATIONS.update(sauve_cit)
            TR.clear()
            TR.update(sauve_tr)
            CIT_CE.clear()
            CIT_CE.update(sauve_ce)
            globals().update(sauve_glob)
            CIT_CIRC.clear()
            CIT_CIRC.update(sauve_circ)
            SERIE[:] = sauve_serie
            SEN_DELAI.clear()
            SEN_DELAI.update(sauve_sen)
    # E4 : cas limites des gardes de verdict, sur données fictives (règle 8 d'« Aller au bout »).
    if exceptions_moitie({"x": {"D6": 5, "den": 10}, "y": {"D6": 4, "den": 10}}) != ["x"]:
        raise Arret("E4c : la moitie exacte n'est pas comptee comme exception, controle ABSENT")
    for med, attendu in ((7 * MOIS_J, None), (20, None), (17 * MOIS_J + 1, None), (238, 7)):
        try:
            v = mois_median(med, [med] * 3)
        except Arret:
            v = None
        if v != attendu:
            raise Arret("E4e : cas limite mediane %s j : %s au lieu de %s, controle ABSENT" % (med, v, attendu))
    out.append("cas limites E4c (moitie exacte = exception) et E4e (mediane = 7 mois pile, 20 j, 17 mois : arret ; 238 j : 7)")
    # 13/12/2026 : conservation des segments de la figure des délais (somme = mesures à prendre, U compris).
    try:
        segments_delai({"D6": 1, "D12": 1, "D24": 1, "P": 1, "U": 1, "A": 0, "den": 1})
        raise Arret("E4 : segments du delai : une barre qui depasse ses mesures a prendre n'arrete pas, controle ABSENT")
    except Arret as e:
        if "ABSENT" in str(e) or not str(e).startswith("E4 : segments"):
            raise
    out.append("cas limite : segments du delai dont la somme depasse les mesures a prendre -> arret")
    sauve = TR["cit_senat_1819"]  # traduction faussée : un nombre absent de l'original doit arrêter (A7 bis)
    TR["cit_senat_1819"] = sauve.replace("72%", "73%")
    try:
        calculer(S)
        raise Arret("mutation traduction faussee : aucune garde n'a mordu, controle ABSENT")
    except Arret as e:
        if not str(e).startswith("A7 bis"):
            raise
        out.append("traduction faussee -> %s" % str(e)[:70])
    finally:
        TR["cit_senat_1819"] = sauve
    # Règle du tri : une observation qui relève de deux règles est indéterminée, jamais classée.
    if trier("Décret non pris, mesure déjà appliquée par un autre texte") != "indetermine":
        raise Arret("tri : une observation a deux regles a ete classee, controle ABSENT")
    out.append("tri : observation a deux regles -> indetermine")
    return out


def figures(r: dict, A: dict, A_en: dict) -> dict:
    global LANG
    figs = {}
    for LANG, suf, AA in (("fr", "", A), ("en", "-en", A_en)):
        for ident, f, fm in (("statut", fig_statut, fig_statut_m), ("mesures", fig_mesures, fig_mesures_m),
                             ("lois", fig_lois, fig_lois_m), ("serie", fig_serie, fig_serie_m),
                             ("delai", fig_delai, fig_delai_m)):
            n = "appliquer-%s%s" % (ident, suf)
            figs[n + ".svg"] = f(r, AA)
            figs[n + "-m.svg"] = fm(r, AA)
    LANG = "fr"
    # Ordinaux français en exposant dans les figures françaises (organe commun, 14/12/2026, A_ARBITRER § 6).
    return {n: (pf.ordinaux(s) if "-en" not in n else s) for n, s in figs.items()}


def parite(figs: dict) -> list[str]:
    ecarts = []
    for n in [x for x in figs if x.endswith("-m.svg")]:
        corps = re.sub(r'<text class="pied-[a-z]+"[^>]*>[^<]*</text>', "", figs[n])  # pied : texte, pas des valeurs
        ecarts += ["%s : %s" % (n, x) for x in pf.parite(figs[n.replace("-m.svg", ".svg")], corps, pf.POLICE_M)]
    return ecarts


# A11 (passe B3, contre-expertise du rendu, P0) : un statut courant du baromètre ne dit pas ce qu'une loi « appelait ». La
# loi 2025-138, classée « sans mesure à prendre », prévoyait un arrêté (A6). Formules interdites, FR et EN, dans la prose
# et dans les sorties ; les citations des producteurs (« appellent des décrets », SGG) et les règles du tri ne sont pas
# visées par ces motifs.
PAGE_FR = ROOT / "content" / "une-loi-votee-s-applique-t-elle-tout-de-suite" / "_index.md"
PAGE_EN = ROOT / "content" / "une-loi-votee-s-applique-t-elle-tout-de-suite" / "_index.en.md"
PORTEE_INTERDITES = [re.compile(x, re.I) for x in (
    r"n['’]appel\w*\s+(?:aucune|pas)\b", r"\bappel\w*\s+au\s+moins\s+une\b", r"\bqui\s+appel\w*\s+(?:une|des)\s+mesures?\b",
    r"avaient\s+une\s+mesure\s+à\s+attendre", r"\bcall(?:s|ed|ing)?\s+for\s+(?:none|no\b|at\s+least|a\s+measure|measures)",
    r"had\s+a\s+measure\s+to\s+wait\s+for")]


def garde_portee(textes: dict) -> None:
    trouve = ["%s : %r" % (nom, m.group(0)) for nom, t in textes.items() for r in PORTEE_INTERDITES for m in r.finditer(html.unescape(t))]
    if trouve:
        raise Arret("A11 : statut courant du barometre dit comme besoin initial : " + " ; ".join(trouve[:4]))


def main() -> int:
    try:
        return _main()
    except Arret as e:
        log("ARRET : " + str(e))
        log("Aucun fichier ecrit.")
        return 1


def _main() -> int:
    S = lire()
    r, g = calculer(S)
    for m in autotest(S):
        log("autotest : la mutation a mordu : " + m)
    A = affichage(r)
    A_en = affichage_en(r, A)
    if set(A) != set(A_en):
        raise Arret("blocs affichage et affichage_en : cles differentes (%s)" % sorted(set(A) ^ set(A_en)))
    figs = figures(r, A, A_en)
    ec = parite(figs)
    if ec:
        raise Arret("figures telephone : " + " ; ".join(ec[:4]))
    # Témoin de la parité : une valeur faussée dans une figure téléphone doit être vue.
    faux = re.sub(r'(font-weight="600" fill="[^"]+">)(\d+)', lambda m: m.group(1) + str(int(m.group(2)) + 900),
                  figs["appliquer-statut-m.svg"], count=1)
    if faux == figs["appliquer-statut-m.svg"] or not pf.parite(figs["appliquer-statut.svg"], faux, pf.POLICE_M):
        raise Arret("figures telephone : la parite n'a pas vu une valeur faussee, controle ABSENT")
    for n in [x for x in figs if x.endswith("-m.svg")]:
        for x in pf.hors_cadre(figs[n], pf.LARGEUR_M):
            log("estimation hors cadre (le rendu tranche) : %s : %s" % (n, x))
    g.append("Figures : %d versions telephone a parite avec la version detaillee (FR et EN) ; temoin : valeur faussee vue"
             % len([x for x in figs if x.endswith("-m.svg")]))
    fi = fiches(figs, A, A_en)
    csvt = csv_texte(r)
    payload = {
        "releve_le": "2026-12-13",
        "_licence": "CC BY 4.0 — compilation Stéphane Lalut ; sources Assemblée nationale et LexImpact (échéanciers du Gouvernement publiés par la DILA), Sénat, "
                    "Secrétariat général du Gouvernement, Légifrance, Conseil d'État",
        "meta": {"page": "https://" + PAGE_URL,
                 "protocole": "fiches de preuve v2, volet Appliquer, E1 à E3 ; phase B de la refonte du 12/10/2026 ; E4 (délai de "
                              "parution des mesures), protocole du lot promesses-d du 13/12/2026",
                 "dates": "baromètre : version du " + RELEVE + " ; rapports du Sénat : pages lues le 06/10/2026 (deux pages ajoutées le "
                          "12/10/2026) ; bilan du SGG au 30/06/2026 : page rendue lue le 05/11/2026 ; décisions du Conseil d'État : "
                          "lues le 12/10/2026 (la n° 471646, le 06/11/2026) ; page de statistiques du baromètre et circulaire "
                          "du 27/12/2022 : lues le 13/12/2026 ; rapports du Sénat : dix pages ajoutées le 13/12/2026 "
                          "(segments 4 et 5 de la série, délai moyen de parution, loi n° 2025-138) ; extrait séparé de la "
                          "session 2025-2026 : même version du baromètre ; releve_le = date de la dernière lecture d'une source",
                 "sources": {"barometre": S["tetes"], "barometre_2025_2026_hors_champ": S["tetes_2526"],
                             "code_civil_art1": S["cciv"]["id"],
                             "constitution": {k: S["const"][k]["id"] for k in ("art10", "art13", "art21_exec", "art22", "art61")},
                             "senat_pages": {k: v["sha256_document"] for k, v in S["pages"].items()},
                             "sgg_bilan": {"date": SGG_DATE[2], "url": SGG_URL, "releve": SGG_FICHIER, "sha256_releve": SGG_SHA,
                                           "sha256_texte_rendu_entier": PAGE_SGG_SHA,
                                           "canal": "page rendue dans Chrome le 05/11/2026 (Légifrance refuse les "
                                                    "scripts) ; empreinte des lignes relevées calculée dans le navigateur"},
                             "conseil_etat": {num: {"fichier": f, "sha256": h,
                                                    "url": "https://www.conseil-etat.fr/fr/arianeweb/CE/decision/%s/%s"
                                                           % (re.search(r"(\d{4}-\d\d-\d\d)", f).group(1), num)}
                                              for num, (f, h) in CE.items()},
                             "barometre_temoin": {"fichier": TEMOIN_FICHIER, "fichier_complet": S["temoin"]["fichier"],
                                                  "sha256_fichier_complet": S["temoin"]["sha256"],
                                                  "lignes": S["temoin"]["lignes"], "version": S["temoin"]["version"]},
                             "barometre_statistiques": {"url": STAT_URL, "fichier": STAT_FICHIER, "sha256": STAT_SHA,
                                                        "canal": "page rendue par navigateur le 13/12/2026, extraits verbatim"},
                             "circulaire_2022_12_27": {"url": CIRC_URL, "fichier": CIRC_FICHIER, "sha256": CIRC_SHA,
                                                       "nor": "PRMX2237634C", "jorf": "n° 0301 du 29/12/2022, texte n° 2",
                                                       "canal": "page rendue par navigateur le 13/12/2026 (Légifrance "
                                                                "refuse les scripts), extraits verbatim"}},
                 "definitions": {
                     "session": "lois promulguées (date de la loi) du 1er octobre au 30 septembre suivant",
                     "directe": "loi classée d'application directe : par le baromètre quand son échéancier ne comporte, à la "
                                "date du relevé, aucune mesure autre que « sans objet » (un statut courant, pas la preuve que la "
                                "loi ne prévoyait aucune mesure : voir 2025-138) ; par le Sénat dans ses annexes",
                     "statut_loi": "attente : au moins une mesure « en attente d'application » ; toutes : non directe, avec "
                                   "échéancier, toutes ses mesures à appliquer appliquées ; directe : « Loi d'application directe » ; "
                                   "sans_echeancier : « Loi sans échéancier » (baromètre)",
                     "U_lois": "lois classées différemment par les deux sources, même quand une règle explique l'écart",
                     "P": "mesure à l'état « appliqué » avec un identifiant d'acte", "A": "mesure « en attente d'application »",
                     "S": "mesure indiquée « sans objet »", "U_mesures": "mesure « appliquée » sans identifiant d'acte (et sans délai publié, garde E4a)",
                     "sans_objet_avec_acte": "observation « sans objet » qui COMMENCE par la référence d'un acte (« Arrêté du », "
                                             "« Décret du », « Décret n° ») ; les écartés du filtre large sont listés avec leur motif",
                     "tri_observations": "tri de l'observation du producteur par règles écrites (regles_tri) ; zéro ou plusieurs "
                                         "règles = indéterminé ; jamais un reclassement juridique",
                     "delai": "« Délai d'application (en jours) » publié par le producteur pour chaque mesure appliquée : de la "
                              "loi au référencement de l'acte dans l'échéancier (environ une semaine après sa publication, "
                              "méthode du producteur)",
                     "mesures_a_prendre": "P + U + A (dénominateur du producteur : ses « mesures » = appliquées + non "
                                          "appliquées) ; les U, appliquées sans acte identifié ni délai publié, comptent au "
                                          "dénominateur, jamais dans une tranche de délai ; « sans objet » hors du compte",
                     "seuils_delai": "dans les six mois : au plus %d j ; un an : au plus %d j ; deux ans : au plus %d j ; "
                                     "un mois = %s j (365,25 / 12)" % (SIX_MOIS, UN_AN, DEUX_ANS, MOIS_J),
                     "differees": "les mesures à entrée en vigueur différée ne sont pas mises à part : encore en attente, elles "
                                  "comptent comme non parues, alors que la circulaire du 27/12/2022 les excepte du délai de "
                                  "six mois (la part à six mois n'est donc pas le taux de respect de la circulaire) ; parues, "
                                  "elles comptent à leur délai depuis la loi ; les mesures retirées de l'échéancier ou devenues "
                                  "« sans objet » en cours de route sortent du compte, dans un sens inconnu",
                     "sensibilite_delai": "à six mois et %d jours (semaine de référencement de l'acte, méthode du "
                                          "producteur) : parues_6_mois_et_%d_jours ; garde E4h sur le total"
                                          % (REFERENCEMENT_J, REFERENCEMENT_J),
                     "moyenne_delai": "moyenne des délais publiés des mesures parues de la session (calcul.delais), confrontée "
                                      "au délai moyen que publie le Sénat (calcul.delais.senat) : champs différents (le Sénat "
                                      "compte les arrêtés, calcule ce délai sur les mesures prévues par la loi, arrête ses comptes "
                                      "au 31 mars suivant la session et compte jusqu'à la publication ; le baromètre court jusqu'au relevé "
                                      "et jusqu'au référencement de l'acte) : accord ou écart dit, jamais additionné ; la "
                                      "convention de mois du Sénat n'est pas écrite (équivalents à 30 j et à %s j)" % MOIS_J,
                     "segments_serie": "segment 4 (2012-2013 à 2014-2015) : taux publiés ajustés sur les conventions de calcul "
                                       "du Gouvernement ; segment 5 (2015-2016 à 2023-2024) : taux bruts de la base du Sénat, "
                                       "arrêtés et mesures différées compris ; pièces dans serie_senat_segments",
                     "session_2025_2026": "lois publiées du 1er octobre 2025 au 30 septembre 2026, HORS du champ de la page "
                                          "(2017-2025) ; mêmes règles ; aucune part à six mois (moins de six mois de recul pour "
                                          "une partie des lois au relevé)"},
                 "limites": "l'état de chaque mesure à une date passée ne se reconstitue pas sans historique daté des "
                            "échéanciers ; le délai publié par mesure donne seulement, au jour du relevé, la part des mesures "
                            "parues dans un délai donné (les mesures encore en attente comptent comme non parues ; les sessions "
                            "récentes ont moins de recul) ; délai médian des seules mesures parues ; les taux du Sénat et du "
                            "Gouvernement ne se comparent pas entre eux ni d'un segment de définition à l'autre"},
        "gardes": g,
        "calcul": {"lois": r["lignes"], "lois_statut": r["statut"], "mesures": r["cl"], "total_mesures": r["tot"],
                   "sans_objet_avec_acte": r["obs_acte"], "sans_objet_filtre_large": r["obs_large"],
                   "sans_objet_ecartes": r["ecartes"], "sans_objet_tri": r["tri"], "regles_tri": dict(TRI),
                   "attente_mention_differe": r["differ_A"], "attente_differe_sans_date_prevue": r["differ_sans_date"],
                   "attente_sans_date_prevue": r["A_sans_date"], "parues_avec_date_prevue": r["P_date"],
                   "sgg_bilan_30_06_2026": r["sgg"],
                   "senat_2024_2025_plus4": {"taux": r["plus4"][0], "taux_2023_2024_hors_differees": r["plus4"][1],
                                             "points": r["plus4"][2], "taux_2023_2024_serie": r["plus4"][3]},
                   "delais": {"sessions": r["e4"]["sessions"], "total": r["e4"]["total"],
                              "exception_moitie": r["e4"]["exception"], "mois_mediane_entiers": r["e4"]["mois"],
                              "temoin_producteur": {k: v for k, v in r["e4"]["temoin"].items()},
                              "senat": r["e4"]["senat"],
                              "seuil_sensibilite_j": SIX_MOIS + REFERENCEMENT_J},
                   "lois_sans_mesure_a_prendre": {"total": r["dir_vide"] + r["dir_so"],
                                                  "sans_aucune_mesure_inscrite": r["dir_vide"],
                                                  "mesures_toutes_sans_objet": r["dir_so"]},
                   "session_2025_2026_hors_champ": r["b26"]},
        "serie_senat": [{"session": s, "valeur": v, "document": pg, "citation": norm(c), "segment": seg,
                         "definition": SEGMENTS[seg]} for s, v, pg, c, seg in SERIE],
        "serie_senat_segments": {str(k): {"definition": SEGMENTS[k], "definition_en": SEGMENTS_EN[k],
                                          "sessions": [x[0] for x in SERIE if x[4] == k],
                                          "pieces": [{"cle": c, "document": CITATIONS[c][0], "citation": norm(CITATIONS[c][1])}
                                                     for c in SEGMENTS_PREUVES.get(k, ())]}
                                 for k in sorted(SEGMENTS)},
        "serie_senat_2019_2020_rapport_suivant": {"valeur": REVISION[1], "document": REVISION[2], "citation": norm(REVISION[3]),
                                                  "statut": "révision ou autre variante : non établi"},
        "tableaux": tableaux(r),
        "tableaux_en": tableaux_en(r),
        "affichage": A,
        "affichage_en": A_en,
    }
    txt_json = json.dumps(payload, ensure_ascii=False, indent=1, default=str)
    # A11 : portée des catégories, sur la prose des deux pages et sur toutes les sorties (jetons, JSON, CSV, figures, fiches).
    textes = {"page FR": PAGE_FR.read_text(encoding="utf-8"), "page EN": PAGE_EN.read_text(encoding="utf-8"),
              "JSON": txt_json, "CSV": csvt, "fiches": json.dumps(fi, ensure_ascii=False)}
    textes.update(figs)
    garde_portee(textes)
    for nom, cle, ajout in (("page FR « n'appelaient aucune »", "page FR", " 144 lois n'appelaient aucune mesure."),
                            ("figure EN « called for none »", "appliquer-statut-en.svg", "<desc>144 called for none</desc>"),
                            ("JSON « appelaient au moins une »", "JSON", "254 lois qui appelaient au moins une mesure"),
                            ("fiches EN « called for at least one »", "fiches", "254 laws that called for at least one")):
        try:
            garde_portee(dict(textes, **{cle: textes[cle] + ajout}))
            raise Arret("mutation %s : aucune garde n'a mordu, controle ABSENT" % nom)
        except Arret as e:
            if not str(e).startswith("A11 "):
                raise
            log("autotest : la mutation a mordu : %s -> %s" % (nom, str(e)[:90]))
    g.append("A11 : portee des categories : aucune formule de besoin initial (FR et EN) dans les deux pages et les sorties ; "
             "%d textes lus" % len(textes))
    if "--check" in sys.argv[1:]:
        for x in g:
            log("OK " + x)
        log("--check : %d gardes tenues, rien ecrit." % len(g))
        return 0
    import cairosvg
    same = (OUT_DATA.exists() and OUT_DATA.read_text(encoding="utf-8") == txt_json and OUT_CSV.exists()
            and OUT_CSV.read_text(encoding="utf-8-sig") == csvt
            and all((OUT_IMG / n).exists() and (OUT_IMG / n).read_text(encoding="utf-8") == s for n, s in figs.items())
            and all((OUT_IMG / n.replace(".svg", ".png")).exists() for n in figs)
            and OUT_FIGURES.exists() and json.loads(OUT_FIGURES.read_text(encoding="utf-8")) == fi)
    if same:
        log("Donnees et figures identiques : rien ecrit.")
        return 0
    OUT_DATA.write_text(txt_json, encoding="utf-8")
    OUT_STATIC.write_text(txt_json, encoding="utf-8")
    OUT_CSV.write_text(csvt, encoding="utf-8-sig", newline="\n")
    for n, s in figs.items():
        (OUT_IMG / n).write_text(s, encoding="utf-8")
        cairosvg.svg2png(url=str(OUT_IMG / n), write_to=str(OUT_IMG / n.replace(".svg", ".png")),
                         output_width=900 if n.endswith("-m.svg") else 1440, background_color="white")
    OUT_FIGURES.write_text(json.dumps(fi, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for x in g:
        log("OK " + x)
    log("Ecrit : data/promesses_appliquer.json, static/promesses_appliquer.{json,csv}, data/figures_appliquer.json, "
        "%d figures SVG + PNG (FR, EN, detail et telephone)" % len(figs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
