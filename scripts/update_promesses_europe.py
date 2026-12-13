#!/usr/bin/env python3
"""Prolongement « Europe » du dossier Promesses : ce que la France peut décider dans l'Union européenne.

Protocole : D:/PRO/06_PROMOTION/RECHERCHE_DOSSIER_PROMESSES_2026-10-05/FICHES_PREUVE.md, « Prolongement U » (gelé au
commit 324c9cd ; champ de U-E2 fixé avant calcul au commit a650e9c). Tests décisifs : test_decisif/europe/ (U-E1, U-E2,
U-E3, U-E4 ; commits 1ec0c07, aa11c84).

Entrées (script LOCAL ; il s'arrête si elles manquent) :
  U-E1, U-E2  le TFUE consolidé (JO C 202 du 07/06/2016, XHTML de Cellar, empreintes vérifiées), lu et qualifié par
              les fonctions des tests décisifs (test_u_e1.py, test_u_e2.py), importées ici et non recopiées ;
  U-E3        le relevé de la recherche des votes du Conseil de l'UE fait dans le navigateur le 06/10/2026 (le site refuse
              les scripts ; méthode : test_u_e3_conseil.js), TRANSCRIT ci-dessous, et le jeu SWP / GESIS (DOI
              10.7802/2560) que le script relit pour contrôler la transcription pays par pays ;
  U-E4        le tableau d'affichage du marché unique (Commission), transcrit d'une capture (test_u_e4.py, qui le contrôle) ;
  phase B     (12/10/2026) les articles du TUE et du TFUE cités par la page et le protocole n° 36, FR et EN (Cellar,
              archivés dans sondes/europe/tfue/, empreintes) ; pour les cinq actes où la France n'a pas voté pour, la
              note « Voting result » du Conseil (PDF, sondes/europe/conseil_votes/) et l'acte publié (EUR-Lex, FR et EN,
              sondes/europe/eurlex_actes/) ; les pages FR et EN (garde de prose U9) ;
  population  (12/12/2026) la décision (UE, Euratom) 2025/2427 du Conseil (annexe III de son règlement intérieur :
              population de chaque État pour la majorité qualifiée, applicable au 1er janvier 2026), XHTML de Cellar
              FR et EN archivé dans sondes/europe/conseil_population/ (SHA256SUMS.txt, PROVENANCE.txt), RELU par le
              script, rien de transcrit ;
  série       (12/12/2026) le déficit de transposition de la France et la moyenne de l'Union, 24 éditions du tableau
              d'affichage (mai 2009 - novembre 2025) : valeurs TRANSCRITES des éditions archivées et CONTRÔLÉES (chacune
              rapprochée du « last report » de l'édition suivante, relecture _R2 du 12/12/2026), fichier archivé dans
              sondes/europe/transposition_serie/ avec les conclusions du Conseil européen de mars 2007, RELUES (objectif
              de 1 %), et la page « Transposition » de la Commission relevée le 12/12/2026, où la date limite des
              notifications est RELUE (U14) ; SHA256SUMS.txt, PROVENANCE.txt.

Gardes (toutes ARRÊTENT ; le texte servi n'est relu que par U9) :
  U1  typologie complète et citée (contrôles de test_u_e1) ;
  U2  bases qualifiées sans unité non classée, concordance exacte avec le témoin du Conseil (test_u_e2) ;
  U2 bis (17/11/2026) les règles de procédure 293(1) et 294(9), qui imposent l'unanimité sans fonder d'acte, sortent du
      compte des bases à l'unanimité avec leur motif (publiés dans calcul.bases.ecartes) ; l'une d'elles absente de la
      liste brute arrête (mutation dans l'autotest) ;
  U3  TÉMOIN : sur la période commune (22/12/2009 - 28/03/2023), les comptes « contre » et « abstention » de chaque État,
      recalculés du jeu SWP, égalent la transcription du relevé du Conseil, aux seuls écarts expliqués près (acte du
      28/03/2023 absent de SWP ; deux fiches SWP sans titre du 17/05/2021 démenties par le registre des documents) ;
      tout autre écart arrête ; les règles de vote du relevé totalisent ses entrées (1 622 + 132 + 1) ; passe B2 : les deux
      fiches du 17/05/2021 cherchées au Conseil (récapitulatif des actes de mai 2021 relu : aucune séance ce jour, une seule
      procédure écrite, PESC ; dans SWP, rien d'autre qu'elles entre les votes du 10 et du 26/05 que rend la recherche du
      Conseil) ;
  U4  la liste des actes de la France est cohérente avec ses comptes ; le total des votes est écrit en borne ;
  U5  transposition : contrôles de test_u_e4 (moyennes dans le texte de la Commission, cohérence 11 / 1 022) ;
  U6  chaque citation des traités ajoutée en phase B retrouvée mot pour mot, FR et EN, dans le texte archivé (13/12/2026 :
      TUE, art. 4, § 2, identité nationale ; art. 48, § 4 ; art. 50, § 1, pour la section sur la primauté, qui ne cite la
      jurisprudence qu'en paraphrase) ; passe B3 :
      les phrases que la page résume sans les citer (TFUE 238, § 3, FR et EN ; TFUE 168, § 4, FR, traité complet archivé)
      et la citation anglaise du TUE, art. 16, § 4, relues dans le texte archivé ;
  U7  citations SWP 2021 et 2024 et inventaire Polidori 2014 relus dans les PDF archivés ;
  U8  les cinq actes : décompte qui totalise les États membres du moment et contient la position de la France ; note du
      Conseil (procédure, date du vote) et acte publié (numéro, date, « décision du Conseil du <date du vote> ») relus ;
      décompte recalculé depuis le jeu SWP pour les votes qu'il couvre (les deux votes postérieurs n'ont pas de second
      jeu : passe B3, leur COMPOSITION État par État, transcrite, est relue dans l'annexe en image de la note, pictogramme
      par pictogramme ; un vote déplacé à total constant arrête) ;
  U9  GARDE DE PROSE (pages FR et EN, jetons résolus) : « amender … unanimité » jamais sans « sauf » / « except » dans la
      phrase (art. 293, § 1 : exceptions) ; aucune formule de classement verbal (« moins / plus souvent que ») ; « pour
      dans tous les autres cas » seulement si la France n'a aucune non-participation. Justification R2 : remplace la
      promesse « U4 interdit le classement » de l'en-tête antérieur, qui ne lisait aucune phrase ; une fonction, quatre
      mutations. Condition de mort : la page ne cite plus l'art. 293 ni de comparaison entre États.
  U10 (12/12/2026) POPULATION AU CONSEIL, lue dans l'annexe III archivée (FR et EN, empreintes) : 27 États, total
      « EU 27 », seuil « Seuil (65 %) » ; la somme des 27 redonne le total, chaque part calculée reste à 0,005 point du
      pourcentage indicatif imprimé, le seuil vaut 65 % du total à l'unité, le considérant 3 (révision annuelle d'après
      l'Office statistique de l'Union) et l'année d'application se lisent, l'anglais donne les mêmes nombres ;
  U11 qualificatifs de la section « Selon quelle règle le Conseil décide-t-il ? » : seuil de l'annexe = 65 % du TUE,
      art. 16, § 4 (quinze membres, quatre États, lus dans le texte archivé ; 72 % du TFUE, art. 238, § 2, lu dans la
      citation relue par U6) ; la France seule et France + Allemagne sous 35 %, France + Allemagne + Italie au-dessus,
      trois États ne suffisant pas (« un quatrième État ») et le moins peuplé des autres les gardant au-dessus ; la
      France et les trois États les moins peuplés sous 35 %. Valeurs jugées exactes ET affichées (deux décimales).
      Figure à cinq lignes (12/12/2026) : verdict de chaque ligne CALCULÉ en nombres entiers d'habitants
      (verdict_blocage : bloque par la population au-delà de total − seuil de l'annexe, avec au moins quatre États, ou
      par le nombre à treize États) et égal au verdict publié (ATTENDUS_BLOCAGE) ; la règle passe d'abord sept essais sur
      données fictives (quatre petits pays, trois grands, quatre dont trois grands, treize États, douze petits États,
      population égale au seuil, un habitant de plus).
  U12 bis (12/12/2026) hausse d'une édition à l'autre, en points, sur les valeurs publiées : la France (tr_def − tr_prec)
      monte, et plus que la moyenne de l'Union (tr_def_ue − tr_prec_ue) ; jetons tr_hausse_pts et tr_hausse_pts_ue.
  U12 ter (12/12/2026) « le double » : RETIRÉE le même jour, avec sa phrase (vraie sur les seules valeurs arrondies :
      rapport de 1,25 à 3,5 sur les valeurs exactes) ; la page donne les deux hausses côte à côte.
  U13 bis (12/12/2026) « La France perd son avance sur la moyenne européenne » (intertitre ; la phrase antérieure, « La
      France rejoint la moyenne européenne en perdant son avance », est retirée le même jour) : la France strictement sous
      la moyenne à l'édition précédente, à égalité ou au-dessus à la dernière ; jetons tr_ecart_prec (moyenne − France à
      l'édition précédente) et tr_ecart_prec_pt (accord de « point », langue_generee.point).
  U13 ter (12/12/2026) « La France rejoint donc une moyenne qui s'est elle-même dégradée » : trois formulations, trois
      conditions sur les taux publiés, vérifiées séparément, chacune arrêtant sur la phrase qui tombe : (a) « perd son
      avance » = U13 bis ; (b) « rejoint » : égalité exacte de la France et de la moyenne à la dernière édition (au-dessus,
      il faudrait « dépasse ») ; (c) « s'est elle-même dégradée » : la moyenne de l'Union monte strictement d'une édition
      à l'autre.
  U14 (12/12/2026) date limite des notifications : page « Transposition » de la Commission relevée le 12/12/2026, archivée
      dans sondes/europe/transposition_serie/ (empreinte) ; la phrase « considers all transposition notifications made by
      … for directives with a transposition deadline on or before … » se lit une fois, l'échéance égale tr_date, la date
      des notifications lui est postérieure ; jeton tr_notif.
  U15 (12/12/2026) robustesse du décompte aux doublons : part des entrées où la France vote pour (jeton fr_pour_pct) et
      même part sans les 8 entrées en double (fr_pour_pct_sd), en nombres entiers, arrondies au dixième : même valeur,
      sinon arrêt (« sans les doublons, la part reste de … » tombe) ; vote de la France sur les doublons transcrit
      (RELEVE["doublons_vote_france"], qui doit totaliser les doublons) ; témoin : dans le jeu SWP, toute fiche identique
      à une autre dans tous ses champs compte la France « pour ».
  U12 (12/12/2026) SÉRIE DE LA TRANSPOSITION (empreinte, 13 champs par ligne, dates croissantes, France manquante
      seulement avec le motif « non obtenu ») : la dernière édition redonne exactement les valeurs publiées (ue4.FR :
      déficit, conformité, retard moyen, France et Union) ; l'édition précédente est cohérente avec le texte de la
      Commission : hausse de la France (120 %) dans l'intervalle permis par les arrondis à une décimale, moyenne de
      l'Union lue (« up from 0.8% last year ») ;
  U13 objectif de 1 % relu dans les conclusions de mars 2007 (FR et EN, égal à ue4.OBJECTIF) ; qualificatifs de la
      prose et de la figure, sur les valeurs publiées (dixièmes) : la France sous la moyenne dans plus de la moitié des
      éditions comparées ; la dernière édition atteint la moyenne, à égalité, au-dessus de l'objectif, la première depuis
      l'édition calculée (au moins une édition entre) ; minimum et maximum uniques ; rythme semestriel puis annuel, un
      seul changement ; palier final des directives suivies (« environ 1 000 depuis 2016 ») d'au moins trois éditions.
      Figure : aucun libellé ne mord une courbe ni un point (_mord ; check-figures ne juge pas les tracés).
Autotest (chaque mutation doit arrêter SA garde) : vote de la France et compte d'un État altérés (U3), domaine retiré
(U1), écart SWP modifié (U7), séance du 17/05/2021 injectée et fiche SWP retirée (U3, passe B2), citations FR et EN altérées (U6), décomptes 2014 et 2026 et date d'un acte altérés (U8),
deux phrases résumées altérées (U6, passe B3), composition de 2025 et de 2026 altérée à total constant (U8, passe B3),
quatre phrases fautives injectées (U9) ; population : empreinte altérée, Allemagne + 1 habitant, pourcentage
indicatif altéré, anglais divergent mais cohérent en soi (U10), France gonflée au-delà de 35 %, France + Allemagne
au-delà de 35 %, trois États suffisant à bloquer, cinq États requis (verdict de la ligne 4), seuil de l'annexe relevé en
habitants (verdict de la ligne 2), cinq règles fautives arrêtées par les essais fictifs (« ≥ » au lieu de « > », règle des
quatre ou des treize États oubliée, seuil décalé d'un habitant, nombre décalé d'un État) (U11) ; série : fichier altéré
(empreinte), France 2025 altérée, France 2024 à un dixième près dans les deux sens, Union 2024 altérée (U12), Union 2024
montée autant que la France (U12 bis), France déjà à la moyenne en 2024
et France 2025 encore sous la moyenne (U13 bis), France 2025 au-dessus de la moyenne ((b) tombe, (a) et (c) tiennent),
Union 2024 égale à l'Union 2025 ((c) tombe), France 2025 sous la moyenne ((a) et (b) tombent) (U13 ter) ; doublons
comptés « contre » la France, part de la France modifiée jusqu'à diverger, doublons mal décomptés, fiche SWP en double où
la France vote contre (U15) ; page de la Commission altérée, échéance différente de tr_date, phrase des
notifications retirée (U14), six éditions passées au-dessus, France 2025
sous puis au-dessus de la moyenne, France et Union 2025 à l'objectif, aucune édition antérieure à la moyenne, minimum
atteint deux fois, rythme interrompu, palier des directives rompu, conclusions de 2007 altérées (U13). Figures
téléphone : parité avec la version détaillée (pied_figure.parite).

Écrit : data/promesses_europe.json (+ static/), static/promesses_europe.csv, data/figures_europe.json,
static/img/europe-votes(-en)(-m).svg/.png, europe-blocage(-en)(-m).svg/.png et europe-transposition(-en)(-m).svg/.png.
Rien n'est écrit à données identiques ;
--check n'écrit rien. Sortie ASCII.
"""
from __future__ import annotations

import copy
import csv
import hashlib
import html
import io
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PRO = ROOT.parents[1]
RECH = PRO / "06_PROMOTION" / "RECHERCHE_DOSSIER_PROMESSES_2026-10-05"
TESTS = RECH / "test_decisif" / "europe"
SWP = RECH / "sondes" / "europe" / "swp" / "2023-04-12_ceu_vote_full_voting.csv"
sys.path.insert(0, str(TESTS))
import test_u_e1 as ue1  # noqa: E402
import test_u_e2 as ue2  # noqa: E402
import test_u_e4 as ue4  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pied_figure as pf  # noqa: E402
import langue_generee as lg  # noqa: E402

PAGE_URL = "stephane-lalut.com/ce-que-la-france-peut-decider-dans-l-union-europeenne/"
PAGE_URL_EN = "stephane-lalut.com/en/what-can-france-decide-in-the-european-union/"
OUT_DATA = ROOT / "data" / "promesses_europe.json"
OUT_STATIC = ROOT / "static" / "promesses_europe.json"
OUT_CSV = ROOT / "static" / "promesses_europe.csv"
OUT_FIGURES = ROOT / "data" / "figures_europe.json"
OUT_IMG = ROOT / "static" / "img"

# --- U-E3 : relevé du Conseil, 06/10/2026 (recherche publique des votes, 1 755 entrées, 22/12/2009 - 01/10/2026), prolongé
# le 12/12/2026 au navigateur, même méthode (1 789 entrées, jusqu'au 11/12/2026 ; totaux annoncés retrouvés depuis la France et
# l'Allemagne ; période d'octobre reproduite à l'identique, État par État) : LOTS\europe-1212\SOURCES\RELEVE_CONSEIL_2026-12-12.md.
RELEVE = {"date": "2026-12-12", "entrees": 1789, "doublons": 8, "debut": "2009-12-22", "fin": "2026-12-11",
          "regles": {"Majorité qualifiée": 1655, "Unanimité": 133, "Majorité qualifiée sans proposition de la Commission": 1},
          # Vote de la France sur les 8 entrées en double : relevé du 06/10/2026 (VERDICT_U_E3.md, réserve 1 : « Toutes
          # sont des votes unanimes « pour » »), inchangé au 12/12/2026 (RELEVE_CONSEIL_2026-12-12.md : « 8 (inchangé ;
          # tous antérieurs au 01/10/2026) »). TRANSCRIT ; témoin : le jeu SWP, qui porte les mêmes doublons (U15).
          "doublons_vote_france": {"pour": 8, "contre": 0, "abstention": 0, "ne_participe_pas": 0}}
# État -> (contre, abstention, ne participe pas) sur tout le relevé ; puis (contre, abstention) sur la période commune.
TOUT = dict(x.split(":") for x in (
    "AT:36/74/0 BE:8/50/0 BG:20/52/1 CY:13/1/1 CZ:19/55/3 DE:33/48/0 DK:30/12/160 EE:7/26/3 EL:7/7/1 ES:19/14/2 "
    "FI:19/11/1 FR:2/3/0 HR:4/12/1 HU:79/48/4 IE:5/12/107 IT:18/13/2 LT:6/7/3 LU:15/20/0 LV:7/20/3 MT:15/17/0 "
    "NL:41/25/1 PL:57/41/4 PT:9/19/0 RO:9/11/3 SE:41/14/2 SI:6/15/0 SK:23/36/4 UK:56/118/72").split())
TOUT = {k: tuple(int(n) for n in v.split("/")) for k, v in TOUT.items()}
FENETRE = dict(x.split(":") for x in (
    "AT:30/40 BE:7/25 BG:15/24 CY:13/1 CZ:17/29 DE:27/33 DK:26/8 EE:6/15 EL:6/4 ES:11/10 FI:10/6 FR:1/2 HR:2/10 "
    "HU:37/34 IE:5/11 IT:10/7 LT:6/5 LU:11/16 LV:5/12 MT:14/8 NL:38/19 PL:31/30 PT:6/14 RO:7/10 SE:31/9 SI:4/12 "
    "SK:13/16 UK:56/118").split())
FENETRE = {k: tuple(int(n) for n in v.split("/")) for k, v in FENETRE.items()}
FIN_TEMOIN = "2023-03-28"
# Écarts expliqués entre le relevé et le témoin (VERDICT_U_E3.md) : (État, champ) -> écart Conseil - SWP.
ECARTS_EXPLIQUES = {("PL", 0): +1, ("BG", 1): +1, ("IT", 1): +1, ("RO", 1): +1,  # acte du 28/03/2023, absent de SWP
                    ("FR", 0): -2}  # deux fiches SWP sans titre du 17/05/2021, démenties par le registre des documents
# --- Passe B2 (12/10/2026, question du panel « après ») : ces deux fiches SWP cherchées dans les publications du Conseil.
# (1) Récapitulatif mensuel des actes du Conseil de mai 2021 (ST 8962/21 INIT, 28/06/2021, PDF archivé dans conseil_votes/) :
# séances des 6, 10, 20, 26 et 27-28 mai, aucune le 17 ; le 17 mai, un seul acte, par procédure écrite, une décision PESC
# (mesures restrictives, cyberattaques) ; aucune procédure écrite législative dans le mois. (2) Recherche des votes du
# Conseil, lue dans le navigateur le 12/10/2026 (France, toutes positions) : du 01/05 au 15/06/2021, votes le 10/05 puis le
# 26/05, aucun entre les deux ; fenêtre du 14 au 21/05 : « 0 result(s) found ». (2) est TRANSCRIT ; la garde (U3) relit (1)
# et vérifie dans le jeu SWP qu'entre ces deux dates il n'y a que les fiches écartées.
MAI21 = {"pdf": "ST-8962-2021-INIT_en.pdf", "sha": "3a4db0c32db356110482068afd3c685a27582bba857c310a957150f3cda63790",
         "date": "2021-05-17", "avant": "2021-05-10", "apres": "2021-05-26"}


def texte_mai21() -> str:
    import fitz
    p = CONSEIL_DIR / MAI21["pdf"]
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != MAI21["sha"]:
        raise Arret("U3 : récapitulatif des actes de mai 2021 absent ou modifié (%s)" % p.name)
    return re.sub(r"\s+", " ", " ".join(pg.get_text() for pg in fitz.open(p)))


def verifier_17mai(texte: str, rows: list) -> str:
    """Les deux fiches SWP écartées : aucune séance du Conseil ni acte législatif le 17/05/2021 dans le récapitulatif du
    Conseil, et, dans SWP, rien d'autre qu'elles entre les deux votes qui encadrent ce jour dans la recherche du Conseil."""
    if "MONTHLY SUMMARY OF COUNCIL ACTS - MAY 2021" not in texte:
        raise Arret("U3 : le récapitulatif archivé n'est pas celui de mai 2021")
    seances = re.findall(r"meeting of the Council of the European Union \([^)]*\) held in \w+ on ([0-9-]+) May 2021", texte)
    jour = int(MAI21["date"][-2:])
    if not seances or any(int(s.split("-")[0]) <= jour <= int(s.split("-")[-1]) for s in seances):
        raise Arret("U3 : le récapitulatif de mai 2021 porte une séance du Conseil le %s (%s)" % (MAI21["date"], seances))
    ecrites = re.findall(r"Written procedure completed on %d May 2021 CM \S+ (.{0,300})" % jour, texte)
    if len(ecrites) != 1 or "(CFSP)" not in ecrites[0]:
        raise Arret("U3 : le %s, le récapitulatif ne porte plus une seule procédure écrite PESC (%d)" % (MAI21["date"], len(ecrites)))
    i = texte.find("Written procedures NON LEGISLATIVE ACTS")
    if i < 0 or re.search(r"(?<!NON )LEGISLATIVE ACTS", texte[i:]):
        raise Arret("U3 : le récapitulatif de mai 2021 porte une procédure écrite législative")
    entre = [r for r in rows if MAI21["avant"] < r["decisionDate"] < MAI21["apres"]]
    if (len(entre) != -ECARTS_EXPLIQUES[("FR", 0)] or any(r["decisionDate"] != MAI21["date"] or r["countryCodeAgainstGrouped"] != "FR"
                                                         or r["docTitle"] != "NA" for r in entre)):
        raise Arret("U3 : entre le %s et le %s, SWP ne porte pas exactement les fiches écartées (%d fiches)" % (MAI21["avant"], MAI21["apres"], len(entre)))
    return ("U3 : fiches SWP du %s cherchées au Conseil : aucune séance ce jour (séances %s mai), une procédure écrite PESC, "
            "aucune procédure écrite législative ; SWP n'a que ces %d fiches entre le %s et le %s"
            % (MAI21["date"], ", ".join(seances), len(entre), MAI21["avant"], MAI21["apres"]))
# --- Les cinq actes où la France n'a pas voté pour, LUS À LA SOURCE le 12/10/2026 (phase B, arbitrage de la
# contre-expertise de phase A) : résultat de vote publié par le Conseil (note « Voting result » du registre public, PDF
# archivé ; décompte lu dans son annexe, une image, et recoupé sur la page de recherche des votes du Conseil, lue dans le
# navigateur) et acte publié au Journal officiel (EUR-Lex, XHTML de Cellar archivé, FR et EN). Le décompte est
# TRANSCRIT ; la garde U8 relit dans les fichiers archivés ce qui s'y lit en texte (procédure, date du vote, numéro et
# date de l'acte, « décision du Conseil du … ») et, pour les trois actes antérieurs à mars 2023, recalcule le décompte
# depuis le jeu SWP. Les deux actes postérieurs n'ont pas de second jeu : ils sont « documentés à la source ».
# (vote, position, titre FR, titre EN, (pour, contre, abstention, ne participe pas), note du Conseil, CELEX,
#  acte FR, acte EN, date de l'acte, procédure)
ACTES = [
    ("2014-02-17", "contre", "Règlement sur les vins aromatisés", "Regulation on aromatised wine products",
     (27, 1, 0, 0), "ST-6595-2014-INIT", "32014R0251", "règlement (UE) n° 251/2014", "Regulation (EU) No 251/2014", "2014-02-26", "2011/0231 (COD)"),
    ("2014-05-08", "abstention", "Directive modifiant la directive 2001/110/CE relative au miel", "Directive amending Council Directive 2001/110/EC relating to honey",
     (24, 2, 2, 0), "ST-9727-2014-INIT", "32014L0063", "directive 2014/63/UE", "Directive 2014/63/EU", "2014-05-15", "2012/0260 (COD)"),
    ("2015-10-01", "abstention", "Règlement sur le commerce des produits dérivés du phoque", "Regulation on trade in seal products",
     (23, 1, 4, 0), "ST-12596-2015-INIT", "32015R1775", "règlement (UE) 2015/1775", "Regulation (EU) 2015/1775", "2015-10-06", "2015/0028 (COD)"),
    ("2025-07-08", "abstention", "Décision sur l'accord d'interprétation du traité sur la Charte de l'énergie", "Decision on the agreement on the interpretation of the Energy Charter Treaty",
     (22, 1, 4, 0), "ST-11350-2025-INIT", "32025D1904", "décision (UE) 2025/1904", "Decision (EU) 2025/1904", "2025-09-10", "2024/0148 (COD)"),
    ("2026-02-23", "contre", "Règlement sur la notion de « pays tiers sûr »", "Regulation on the “safe third country” concept",
     (23, 3, 0, 1), "ST-6628-2026-INIT", "32026R0463", "règlement (UE) 2026/463", "Regulation (EU) 2026/463", "2026-02-24", "2025/0132 (COD)"),
]
FR_ACTES = [(a[0], a[1], a[2], a[3]) for a in ACTES]
CONSEIL_DIR = RECH / "sondes" / "europe" / "conseil_votes"
ACTES_DIR = RECH / "sondes" / "europe" / "eurlex_actes"
CONSEIL_SHA = {"ST-6595-2014-INIT": "98f7cae82c4db176cf580f9d6c38ec6aa4f3f7fda99eb27f0f420c99dafa6c75",
               "ST-9727-2014-INIT": "c575a52481b6c473885b1fa3f86c40aaa9a88a469c15ca7d9743b555ec093bea",
               "ST-12596-2015-INIT": "68f95e58fcf4c778018bc29a0d0891e9526a9405c6934dcbc3f2143f18253f65",
               "ST-11350-2025-INIT": "7f6749b61a6fa6a384e5cee1d1d8cbe99c9a9bde197efd923e6f63735ac10241",
               "ST-6628-2026-INIT": "7b6d26f36b0beda9b65ce7bf1466e03cb6bca73e43408de487d77a4b0fe85b39"}
ACTES_SHA = {"32014R0251": ("d400b28a552c1951d599fd3e1eb983cbfb78c3eff20712c90f422f68e83ec497", "eb80ce751563ef2351c1e4b33d2aed8220cac85c6c53e9a0fba6f4355246c7cb"),
             "32014L0063": ("c2d48bae93704ca7186238104b85658b6ec32c1943213f86c68245bc30889090", "b7cfdff91624e7d7f599935867deb81f4554c6ab93f0ba17ba502fe8618237a9"),
             "32015R1775": ("cfac2f56a38e522d9b745629d6042e90b1547ceca952a42da83d7de33f784dbb", "b742cb28fe80c86f9156008032433a6683e9976e531e8ff370e5c011239b3a04"),
             "32025D1904": ("180661aebda2ed8b8f50c24e9b05c3c79a4ed3f436e045d4c0c4956056923f69", "fbd13cd91a3977629d4c8d7e9acc2809d909d2133aa0275613046a2916f39520"),
             "32026R0463": ("7de35b3eb7af3e6c89d86095996537be342b73ae19d632bfd10c8729b3b2c9e0", "4ea6a673354c4be49071badc37273d6706e826bfb5af94ca939c9f2bb9f40ef2")}
DEBUT_DOUBLE_MAJORITE = "2014-11-01"  # TUE art. 16, § 4 et protocole n° 36, art. 3 (relus par la garde U6)
# --- Passe B3 (12/10/2026, arbitrage de la contre-expertise du rendu, U8 renforcée) : pour les deux votes sans second jeu
# (2025, 2026), la COMPOSITION État par État, transcrite de l'annexe de la note du Conseil (une image, page 2 du PDF
# archivé, lue à l'œil le 12/10/2026) ; la garde U8 relit les pictogrammes de vote de cette image, pixel par pixel
# (vert pour, rouge contre, jaune abstention, aucun pictogramme coloré = ne participe pas), dans l'ordre protocolaire
# du Conseil (deux colonnes), et s'arrête au moindre écart avec la transcription. Un total juste ne suffit plus : un vote
# déplacé entre deux catégories à total constant arrête (mutation de l'autotest). L'extraction n'est pas fiable sur les
# annexes de 2014-2015 (mise en page différente) : ces trois votes restent contrôlés par le jeu SWP.
# R2 : une fonction de lecture, aucune dépendance nouvelle (fitz déjà importé) ; condition de mort : la page ne publie
# plus le décompte des votes de 2025 et 2026, ou un second jeu indépendant les couvre État par État.
ORDRE_CONSEIL = (("BE", "BG", "CZ", "DK", "DE", "EE", "IE", "EL", "ES", "FR", "HR", "IT", "CY", "LV"),
                 ("LT", "LU", "HU", "MT", "NL", "AT", "PL", "PT", "RO", "SI", "SK", "FI", "SE"))
COMPOSITION = {"ST-11350-2025-INIT": {"contre": ("HU",), "abstention": ("CZ", "FR", "MT", "AT"), "np": ()},
               "ST-6628-2026-INIT": {"contre": ("ES", "FR", "PT"), "abstention": (), "np": ("DK",)}}


def lire_annexe(pdf: Path) -> dict:
    """Pictogrammes de vote de l'annexe (page 2, image unique) : {État: "pour" | "contre" | "abstention" | "np"}.
    Colonnes de vote = bandes verticales les plus colorées de chaque moitié ; pictogrammes = segments verticaux d'une même
    couleur ; rang = écart au premier pictogramme divisé par le pas médian. Toute ambiguïté arrête (jamais de valeur par
    défaut silencieuse : un rang en double ou hors grille est une erreur)."""
    import fitz
    import statistics
    d = fitz.open(pdf)
    imgs = d[1].get_images(full=True)
    if len(imgs) != 1:
        raise Arret("U8 : %s : %d images en page 2 (1 attendue)" % (pdf.name, len(imgs)))
    pix = fitz.Pixmap(d, imgs[0][0])
    if pix.alpha or pix.n != 3:
        pix = fitz.Pixmap(fitz.csRGB, pix, 0)
    W, H, n, s = pix.width, pix.height, pix.n, pix.samples

    def cls(i, j):
        o = (j * W + i) * n
        r, g, b = s[o], s[o + 1], s[o + 2]
        if g > 120 and r < 150 and b < 100 and g - r > 40:
            return "pour"
        if r > 180 and g < 90 and b < 90:
            return "contre"
        if r > 200 and g > 170 and b < 80:
            return "abstention"
        return None
    y0, y1 = int(H * 0.40), int(H * 0.85)
    cnt = [sum(1 for j in range(y0, y1) if cls(i, j)) for i in range(W)]
    colonnes = []
    for a, b in ((0, W // 2), (W // 2, W)):
        m = max(range(a, b), key=lambda i: cnt[i])  # brut-ok: lecture de pixels d'une image, l'ambiguite y est controlee a part
        lo = hi = m
        while lo > a and cnt[lo - 1] >= 0.5 * cnt[m]:
            lo -= 1
        while hi < b - 1 and cnt[hi + 1] >= 0.5 * cnt[m]:
            hi += 1
        runs, cur = [], None
        for j in range(y0, y1):
            c = [cls(i, j) for i in range(lo, hi + 1)]
            # Couleur majoritaire de la ligne de pixels : unique et au-dessus de 40 %, sinon aucune (fond). Deux couleurs
            # à égalité au-dessus du seuil = lecture ambiguë : arrêt (ce `max(key=c.count)` prenait la première en silence).
            compte = {k_: c.count(k_) for k_ in ("pour", "contre", "abstention")}
            haut = [k_ for k_, v in compte.items() if v == max(compte.values()) and v >= 0.4 * len(c)]
            if len(haut) > 1:
                raise Arret("annexe : ligne de pixels %d partagee entre %s, lecture ambigue" % (j, " et ".join(haut)))
            k = haut[0] if haut else None
            if cur and cur[0] == k:
                cur[2] = j
            else:
                if cur and cur[0] and cur[2] - cur[1] >= 7:
                    runs.append(cur)
                cur = [k, j, j]
        if cur and cur[0] and cur[2] - cur[1] >= 7:
            runs.append(cur)
        colonnes.append([(r[0], (r[1] + r[2]) / 2) for r in runs])
    ys = [y for col in colonnes for _, y in col]
    pas = statistics.median([b - a for col in colonnes for (_, a), (_, b) in zip(col, col[1:])])
    haut = min(ys)
    lu = {}
    for col, etats in zip(colonnes, ORDRE_CONSEIL):
        for k, y in col:
            rang = (y - haut) / pas
            if abs(rang - round(rang)) > 0.25 or not 0 <= round(rang) < len(etats) or etats[round(rang)] in lu:
                raise Arret("U8 : %s : pictogramme hors grille (y = %.0f, pas %.1f)" % (pdf.name, y, pas))
            lu[etats[round(rang)]] = k
    return {e: lu.get(e, "np") for col in ORDRE_CONSEIL for e in col}

# --- Citations des traités ajoutées en phase B (12/10/2026) : textes de Cellar archivés (JO C 202 du 07/06/2016, FR et EN,
# empreintes vérifiées), chaque phrase retrouvée mot pour mot (garde U6). clé : (fichier FR, sha FR, phrase FR,
# fichier EN, sha EN, phrase EN). Répertoire tfue/ (FR) et tfue/en/ (EN) de la sonde.
TFUE_DIR = RECH / "sondes" / "europe" / "tfue"
_F = {"tue4": ("tue_art4.xhtml", "4019e93305fc002c4ce5ea5a65ec38457268500ec2f5c0635e6094c5a3019d25", "arttue4.xhtml", "5e6bbe07535d607a94a3c0dc10e0fd809d2e1fff30f021f9c1bf745c5eb90598"),
      "tue5": ("tue_art5.xhtml", "371423cfa765c569bbb6980157ce5c9945036272d8e7662f7a3e531a90645840", "arttue5.xhtml", "9e7aa733135dca312cc36463c60c7ebb92f5c41e484da9d70abd5f90b4c07afe"),
      "tue16": ("tue_art16.xhtml", "9a2b31eca99ed0cbd3948a331d2351cfa3022576eb88df85281c04a7fdf842c0", "arttue16.xhtml", "4fc20ceebf6057fd31bcda4d8df15c1564ff6a6b0c79ccc485ab7a77b719691a"),
      "tue17": ("tue_art17.xhtml", "231d8d634374156305785afdee695ad752c9511176ba8a32adca919b32f77ab7", "arttue17.xhtml", "63c761bbefbe368ac5b7b1580f97eb3d7b67031cadabb781b3ddf524a1900ae3"),
      "2": ("art2.xhtml", "ebca98d73eaaa34ed97dca66b944c959d32b2673302c9b85d6ebb0e4ac273095", "art2.xhtml", "b53b68d7e26334a6a9f57cfee091334d8982acf30acd312371a62c1e872d4900"),
      "18": ("art18.xhtml", "81ab9448c1054a782c1926aca2aaa7092e6a61c9ea0b4fa4f398103ff68bea30", "art18.xhtml", "521e7f96d80e6f4c303b1e9d3dbbd7f7f2773046ec39aa55550bde491e96cfee"),
      "76": ("art76.xhtml", "db75f76bef826e105693969a0c143c476e4cc6c83dff4a086d322f81fb98452c", "art76.xhtml", "0677c31ea628a8f5f9b3193d0678b11e1c6426390a5886cc8525fd7fdf836a39"),
      "238": ("art238.xhtml", "d18f3cd348e29df43b1da824d62da8b864a67d0f20cd67a1dbe4b3c68744f745", "art238.xhtml", "cf62de7ef4b9dd33f9b2680c83af3169010c92c43a2cc89616ffefb7860cde1b"),
      "241": ("art241.xhtml", "0ed6d4fc6337a47e6f1b67125291946c335c6a33f15858b3680db2be283af08f", "art241.xhtml", "1c6f09b862030de0e7b974d18826262f849378a5d8f9f45a176664931efd0f2a"),
      "293": ("art293.xhtml", "66ff550ab458457690c3a6d6f4bc5703ba633bc91adcc86def55c84abf57852a", "art293.xhtml", "02abc65c92b2fca7695c21b29b34f887b4caf49ea5a4befd81ed9789aff7902a"),
      "294": ("art294.xhtml", "008fd767d317c9cd77b7d1e8a994dd0e005a68e28af3aee8bc46ace5d100bab3", "art294.xhtml", "f28e77b2eb8a2d684aa8ef5d561da0d02bc6fb27187c3b24684c8f8e4cf68d3e"),
      "tue15": ("tue_art15.xhtml", "fc407122bc62cbb556b24078ab925299abc9b002fefc4ef97e3a36d1978ca36e", "arttue15.xhtml", "fe12a3e23407f7ad895b55cb9265e482975e127d94fa493f23fd19e646de56a6"),
      "288": ("art288.xhtml", "2b8a537515a628443be5144133bc98ab1fd0cf8f6130e853405efa078c655838", "art288.xhtml", "ef4f449b6aca9f1a85211972a6a24dc2bd70c65ea097d7a97b18a46717d160ec"),
      "p36": ("protocole36.xhtml", "a8acc5216ac00e3fd81433d03677284686ee3d8492d6b606546671b876a39ba4", "protocol36.xhtml", "51608d1fd040ea38f7e85f80075c5083e98ebfd9c3c7511030c514c9bccc1265"),
      # 13/12/2026, primauté (section « Et si une décision française se heurte au droit de l'Union ? ») : TUE, art. 48 et
      # 50, Cellar, expressions FR (.0002) et EN (.0005) du JO C 202/2016, archivés le 13/12/2026.
      "tue48": ("tue_art48.xhtml", "70d215a161221a4cbd903fb9366a8925e928584de6ea06dfde3ff9df8eb8b65f", "arttue48.xhtml", "ba84e3e5f9385857dd663e7356dfc30f28ff8532aa27a537031a0d2276170c1a"),
      "tue50": ("tue_art50.xhtml", "ded3abffeab92ba7ec8ae4a1bb30cd51f65fa6c846986c14543c80d26921d220", "arttue50.xhtml", "5e2ec536f1aef2dfa033b6e444e390228509369ba516b87879c78611a16834c2")}
CITS = {
    "cit_tue4_1": ("tue4", "toute compétence non attribuée à l'Union dans les traités appartient aux États membres",
                   "competences not conferred upon the Union in the Treaties remain with the Member States"),
    "cit_tue5_2": ("tue5", "l'Union n'agit que dans les limites des compétences que les États membres lui ont attribuées dans les traités pour atteindre les objectifs que ces traités établissent",
                   "the Union shall act only within the limits of the competences conferred upon it by the Member States in the Treaties to attain the objectives set out therein"),
    "cit_tue4_2": ("tue4", "la sécurité nationale reste de la seule responsabilité de chaque État membre",
                   "national security remains the sole responsibility of each Member State"),
    "cit_tue4_3": ("tue4", "Les États membres prennent toute mesure générale ou particulière propre à assurer l'exécution des obligations découlant des traités ou résultant des actes des institutions de l'Union",
                   "The Member States shall take any appropriate measure, general or particular, to ensure fulfilment of the obligations arising out of the Treaties or resulting from the acts of the institutions of the Union"),
    "cit_18": ("18", "Dans le domaine d'application des traités, et sans préjudice des dispositions particulières qu'ils prévoient, est interdite toute discrimination exercée en raison de la nationalité",
               "Within the scope of application of the Treaties, and without prejudice to any special provisions contained therein, any discrimination on grounds of nationality shall be prohibited"),
    "cit_2_5b": ("2", "ne peuvent pas comporter d'harmonisation des dispositions législatives et réglementaires des États membres",
                 "shall not entail harmonisation of Member States' laws or regulations"),
    "cit_17_2": ("tue17", "Un acte législatif de l'Union ne peut être adopté que sur proposition de la Commission, sauf dans les cas où les traités en disposent autrement",
                 "Union legislative acts may only be adopted on the basis of a Commission proposal, except where the Treaties provide otherwise"),
    "cit_294_2": ("294", "La Commission présente une proposition au Parlement européen et au Conseil",
                  "The Commission shall submit a proposal to the European Parliament and the Council"),
    "cit_241": ("241", "Si la Commission ne soumet pas de proposition, elle en communique les raisons au Conseil",
                "If the Commission does not submit a proposal, it shall inform the Council of the reasons"),
    "cit_76": ("76", "sur initiative d'un quart des États membres", "on the initiative of a quarter of the Member States"),
    "cit_293_1": ("293", "le Conseil ne peut amender la proposition que statuant à l'unanimité, sauf dans les cas visés à l'article 294, paragraphes 10 et 13, aux articles 310, 312, 314 et à l'article 315, deuxième alinéa",
                  "it may amend that proposal only by acting unanimously, except in the cases referred to in paragraphs 10 and 13 of Article 294, in Articles 310, 312 and 314 and in the second paragraph of Article 315"),
    "cit_293_2": ("293", "Tant que le Conseil n'a pas statué, la Commission peut modifier sa proposition tout au long des procédures conduisant à l'adoption d'un acte de l'Union",
                  "As long as the Council has not acted, the Commission may alter its proposal at any time during the procedures leading to the adoption of a Union act"),
    "cit_238_4": ("238", "Les abstentions des membres présents ou représentés ne font pas obstacle à l'adoption des délibérations du Conseil qui requièrent l'unanimité",
                  "Abstentions by Members present in person or represented shall not prevent the adoption by the Council of acts which require unanimity"),
    "cit_16_4": ("tue16", "au moins 55 % des membres du Conseil, comprenant au moins quinze d'entre eux et représentant des États membres réunissant au moins 65 % de la population de l'Union",
                 "at least 55 % of the members of the Council, comprising at least fifteen of them and representing Member States comprising at least 65 % of the population of the Union"),
    "cit_tue15": ("tue15", "Il n'exerce pas de fonction législative", "It shall not exercise legislative functions"),
    "cit_16_7": ("tue16", "Un comité des représentants permanents des gouvernements des États membres est responsable de la préparation des travaux du Conseil",
                 "A Committee of Permanent Representatives of the Governments of the Member States shall be responsible for preparing the work of the Council"),
    "cit_288": ("288", "La directive lie tout État membre destinataire quant au résultat à atteindre, tout en laissant aux instances nationales la compétence quant à la forme et aux moyens",
                "A directive shall be binding, as to the result to be achieved, upon each Member State to which it is addressed, but shall leave to the national authorities the choice of form and methods"),
    "cit_238_2": ("238", "au moins 72 % des membres du Conseil, représentant des États membres réunissant au moins 65 % de la population de l'Union",
                  "at least 72 % of the members of the Council, representing Member States comprising at least 65 % of the population of the Union"),
    # 13/12/2026, primauté : identité nationale (TUE, art. 4, § 2), révision ordinaire (art. 48, § 4), retrait (art. 50, § 1).
    "cit_tue4_2id": ("tue4", "inhérente à leurs structures fondamentales politiques et constitutionnelles",
                     "inherent in their fundamental structures, political and constitutional"),
    "cit_48_4a": ("tue48", "d'un commun accord", "by common accord"),
    "cit_48_4b": ("tue48", "conformément à leurs règles constitutionnelles respectives",
                  "in accordance with their respective constitutional requirements"),
    "cit_50_1": ("tue50", "conformément à ses règles constitutionnelles", "in accordance with its own constitutional requirements"),
}
# Protocole n° 36 : phrases non citées mais relues (la page les résume ; elles doivent rester dans le texte archivé).
P36_LU = {"fr": ["Jusqu'au 31 octobre 2014, les dispositions suivantes sont en vigueur", "les voix des membres sont affectées de la pondération suivante",
                 "Entre le 1 er novembre 2014 et le 31 mars 2017, lorsqu'une délibération doit être prise à la majorité qualifiée, un membre du Conseil peut demander"],
          "en": ["Until 31 October 2014, the following provisions shall remain in force", "members' votes shall be weighted as follows",
                 "Between 1 November 2014 and 31 March 2017, when an act is to be adopted by qualified majority, a member of the Council may request"]}
# Passe B3 (12/10/2026) : phrases que la page résume sans les citer (TFUE 238, § 3 ; TFUE 168, § 4, français seulement :
# le traité complet archivé est l'expression française du JO C 202, l'anglais de l'art. 168 n'est pas archivé) et la
# citation anglaise du TUE, art. 16, § 4 (TUE16_EN, jusqu'ici servie sans relecture). Chacune doit rester dans le texte
# archivé, sinon U6 arrête. Condition de mort : la page ne mentionne plus la règle des États participants ni l'art. 168.
JO_COMPLET = (TFUE_DIR / "jo_c202_2016_complet.xhtml", "4db565fae7fc3d23be314fd341e0d11917bf7aae4716d7107f48fc5f777bf8fe")
B3_LU = {("238", "fr"): ["dans les cas où, en application des traités, tous les membres du Conseil ne prennent pas part au vote",
                         "au moins 55 % des membres du Conseil représentant les États membres participants",
                         "plus de 35 % de la population des États membres participants, plus un membre"],
         ("238", "en"): ["in cases where, under the Treaties, not all the members of the Council participate in voting",
                         "at least 55 % of the members of the Council representing the participating Member States",
                         "more than 35 % of the population of the participating Member States, plus one member"],
         ("tue16", "en"): ["A blocking minority must include at least four Council members"],
         ("jo", "fr"): ["Par dérogation à l'article 2, paragraphe 5, et à l'article 6, point a), et conformément à l'article 4, paragraphe 2, point k)",
                        "des mesures fixant des normes élevées de qualité et de sécurité des organes et substances d'origine humaine, du sang et des dérivés du sang",
                        "des mesures fixant des normes élevées de qualité et de sécurité des médicaments et des dispositifs à usage médical"]}
# --- C2 (07/10/2026, contre-expertise PRO-20261007-102607) : publications de la SWP qui chiffraient déjà les votes de la
# France. Citées mot pour mot (garde U7 sur le texte des PDF archivés), nos décomptes posés à côté sur la même fenêtre.
PUB_SWP = RECH / "sondes" / "europe" / "publications_swp"
SWP_PUBS = {
    "swp21": ("SWP_WP5_2021-12_Mintel_vonOndarza_Consensus_per_video.pdf",
              "c3310458f4fff66f5d8c62c3edd39596b9d7ceb5495d4361487d5d4fb83fe234",
              "France has only been outvoted once and abstained twice in all public votes since 2010", "2010-01-01", "2021-12-31"),
    "swp24": ("SWP_Comment_2024-16_vonOndarza_Stuerzer.pdf",
              "b8efc2ea800f45c8d18f48e9e5979694b591ad6dc0bca07a8637331174e0bd9d",
              "France, which was only outvoted five times in the entire observation period", "2010-01-01", "2023-09-30"),
}
POLIDORI = ("Polidori_2014_Unanimity_Lisbon_Eurostudium3w.pdf",
            "ad05d58bb183f9b5fd23b151df5cf189d0fd9838dad577cda087dc444eea5e16",
            "are 68 (13 as to TEU; 55 as to TFEU)")  # C4 : autre périmètre (Conseil européen compris), pas un témoin
SWP24_ANNONCE = 5  # « five times », lu dans la citation ci-dessus (la garde vérifie le mot)


def verifier_swp() -> tuple[str, dict]:
    import fitz
    vals = {}
    for k, (f, sha, cit, deb, fin) in SWP_PUBS.items():
        p = PUB_SWP / f
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != sha:
            raise Arret("U7 : publication SWP absente ou modifiée (%s)" % f)
        t = re.sub(r"\s+", " ", " ".join(pg.get_text() for pg in fitz.open(p))).replace("- ", "")
        if cit not in t:
            raise Arret("U7 : citation introuvable dans %s : %s" % (f, cit))
        sel = [a for a in FR_ACTES if deb <= a[0] <= fin]
        vals[k] = {"contre": sum(a[1] == "contre" for a in sel), "abst": sum(a[1] == "abstention" for a in sel)}
    if (vals["swp21"]["contre"], vals["swp21"]["abst"]) != (1, 2) or "once and abstained twice" not in SWP_PUBS["swp21"][2]:
        raise Arret("U7 : la phrase de 2021 (« once », « twice ») ne correspond plus au relevé 2010-2021 : %s" % vals["swp21"])
    if "five times" not in SWP_PUBS["swp24"][2]:
        raise Arret("U7 : le nombre annoncé par la SWP en 2024 ne se lit plus dans la citation")
    ecart = SWP24_ANNONCE - (vals["swp24"]["contre"] + vals["swp24"]["abst"])
    if ecart != -ECARTS_EXPLIQUES[("FR", 0)]:
        raise Arret("U7 : écart SWP 2024 (%d) différent des deux entrées SWP écartées (%d)" % (ecart, -ECARTS_EXPLIQUES[("FR", 0)]))
    p = PUB_SWP / POLIDORI[0]
    if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != POLIDORI[1]:
        raise Arret("U7 : inventaire de 2014 absent ou modifié")
    if POLIDORI[2] not in re.sub(r"\s+", " ", " ".join(pg.get_text() for pg in fitz.open(p))):
        raise Arret("U7 : le compte de l'inventaire de 2014 ne se lit plus dans le PDF")
    vals["polidori_tfue"] = re.search(r"(\d+) as to TFEU", POLIDORI[2]).group(1)
    return "U7 : citations SWP 2021 et 2024 retrouvées ; écart 2024 égal aux entrées écartées (%d)" % ecart, vals


# ------------------------------------------------------------------ U6 : citations des traités ajoutées en phase B
def texte_archive(p: Path, sha: str, garde: str) -> str:
    """Texte d'un fichier archivé (XHTML ou HTML), empreinte vérifiée ; balises retirées, espaces normalisés
    (l'espace insécable du JO devient une espace : « 55 % »)."""
    if not p.is_file():
        raise Arret("%s : fichier archivé absent (%s)" % (garde, p))
    b = p.read_bytes()
    if hashlib.sha256(b).hexdigest() != sha:
        raise Arret("%s : empreinte changée (%s)" % (garde, p.name))
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", b.decode("utf-8"))))


def textes_traite() -> dict:
    out = {}
    for k, (ffr, sfr, fen, sen) in _F.items():
        out[(k, "fr")] = texte_archive(TFUE_DIR / ffr, sfr, "U6")
        out[(k, "en")] = texte_archive(TFUE_DIR / "en" / fen, sen, "U6")
    out[("jo", "fr")] = texte_archive(JO_COMPLET[0], JO_COMPLET[1], "U6")
    return out


def citations_traite(tx: dict, cits: dict = None, lu: dict = None) -> tuple[dict, dict]:
    """Chaque phrase citée par la page, retrouvée mot pour mot dans le texte archivé, FR et EN ; sinon arrêt."""
    cits = CITS if cits is None else cits
    A, E = {}, {}
    for cle, (f, pfr, pen) in cits.items():
        for lang, p, d in (("fr", pfr, A), ("en", pen, E)):
            if p not in tx[(f, lang)]:
                raise Arret("U6 : citation %s (%s) introuvable dans le texte archivé : %s" % (cle, lang, p[:60]))
            d[cle] = p.replace(" %", " %") if lang == "fr" else p.replace(" %", "%")
    for lang in ("fr", "en"):
        for p in P36_LU[lang]:
            if p not in tx[("p36", lang)]:
                raise Arret("U6 : protocole n° 36 (%s), phrase introuvable : %s" % (lang, p[:60]))
    if "1 er novembre 2014" not in tx[("tue16", "fr")] or "31 mars 2017" not in tx[("tue16", "fr")]:
        raise Arret("U6 : TUE, art. 16 : dates de la transition introuvables")
    for (f, lang), phrases in (B3_LU if lu is None else lu).items():
        for p in phrases:
            if p not in tx[(f, lang)]:
                raise Arret("U6 : %s (%s), phrase résumée par la page introuvable : %s" % (f, lang, p[:60]))
    return A, E


# ------------------------------------------------------------------ U8 : les cinq actes, relus dans les pièces archivées
def membres(d: str) -> int:
    """États membres à la date d'un vote : 28 du 1er juillet 2013 au 31 janvier 2020, 27 sinon dans le relevé."""
    return 28 if "2013-07-01" <= d <= "2020-01-31" else 27


def controler_composition(st: str, cpt: tuple, pos: str, compo: dict) -> dict:
    """U8, passe B3 : composition transcrite = comptes transcrits, France à sa place, et = pictogrammes lus dans l'annexe."""
    etats = [e for col in ORDRE_CONSEIL for e in col]
    autres = set(compo["contre"]) | set(compo["abstention"]) | set(compo["np"])
    if len(autres) != len(compo["contre"]) + len(compo["abstention"]) + len(compo["np"]) or not autres <= set(etats):
        raise Arret("U8 : %s : composition transcrite incohérente (doublon ou État inconnu)" % st)
    trans = {e: ("contre" if e in compo["contre"] else "abstention" if e in compo["abstention"] else "np" if e in compo["np"] else "pour")
             for e in etats}
    comptes = tuple(sum(v == k for v in trans.values()) for k in ("pour", "contre", "abstention", "np"))
    if comptes != cpt:
        raise Arret("U8 : %s : composition transcrite %s, décompte transcrit %s" % (st, comptes, cpt))
    if trans["FR"] != pos:
        raise Arret("U8 : %s : la France est « %s » dans la composition, « %s » dans l'acte" % (st, trans["FR"], pos))
    lu = lire_annexe(CONSEIL_DIR / (st + ".pdf"))
    ecarts = ["%s transcrit %s, lu %s" % (e, trans[e], lu[e]) for e in etats if trans[e] != lu[e]]
    if ecarts:
        raise Arret("U8 : %s : composition État par État contredite par l'annexe : %s" % (st, "; ".join(ecarts)))
    return trans


def controler_actes(actes: list, sw_rows: list, composition: dict = None) -> list[dict]:
    import fitz
    composition = COMPOSITION if composition is None else composition
    res = []
    for (vote, pos, tfr, ten, cpt, st, celex, afr, aen, dacte, proc) in actes:
        if sum(cpt) != membres(vote):
            raise Arret("U8 : %s : décompte %s ne totalise pas %d États" % (vote, cpt, membres(vote)))
        if cpt[{"contre": 1, "abstention": 2}[pos]] < 1:
            raise Arret("U8 : %s : la position de la France (%s) est absente du décompte" % (vote, pos))
        p = CONSEIL_DIR / (st + ".pdf")
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest() != CONSEIL_SHA[st]:
            raise Arret("U8 : note du Conseil %s absente ou modifiée" % st)
        t = re.sub(r"\s+", " ", " ".join(pg.get_text() for pg in fitz.open(p)))
        a, m, j = vote.split("-")
        if "Voting result" not in t or proc not in t or ("%d %s %s" % (int(j), MOIS_EN[int(m)], a)) not in t:
            raise Arret("U8 : note %s : « Voting result », procédure %s ou date du vote introuvable" % (st, proc))
        sfr, sen = ACTES_SHA[celex]
        xfr = texte_archive(ACTES_DIR / (celex + "_fra.html"), sfr, "U8").replace("1 er ", "1er ")
        xen = texte_archive(ACTES_DIR / (celex + "_eng.html"), sen, "U8")
        num = re.findall(r"\d{4}/\d+|\d+/\d{4}", aen)[-1]
        if num not in xfr or num not in xen:
            raise Arret("U8 : %s : numéro de l'acte %s introuvable" % (celex, num))
        if ("du %s" % date_fr(dacte)) not in xfr or ("of %s" % date_en(dacte)) not in xen:
            raise Arret("U8 : %s : date de l'acte %s introuvable" % (celex, dacte))
        if ("décision du Conseil du %s" % date_fr(vote)) not in xfr or ("decision of the Council of %s" % date_en(vote)) not in xen:
            raise Arret("U8 : %s : « décision du Conseil du %s » introuvable dans l'acte publié" % (celex, date_fr(vote)))
        temoin = None
        if vote <= FIN_TEMOIN:
            cand = [r for r in sw_rows if r["decisionDate"] == vote and "FR" in (
                (r["countryCodeAgainstGrouped"] or "") + "|" + (r["countryCodeAbstainedGrouped"] or "")).split("|")]
            if len(cand) != 1:
                raise Arret("U8 : %s : %d entrées SWP pour la France ce jour-là (1 attendue)" % (vote, len(cand)))
            r = cand[0]
            n = lambda k: len([c for c in (r[k] or "").split("|") if c and c != "NA"])  # noqa: E731
            temoin = (n("countryCodeInFavourGrouped"), n("countryCodeAgainstGrouped"), n("countryCodeAbstainedGrouped"),
                      n("countryCodeNotParticipatingGrouped"))
            if temoin != cpt:
                raise Arret("U8 : %s : décompte transcrit %s, jeu SWP %s" % (vote, cpt, temoin))
        elif st not in composition:
            raise Arret("U8 : %s : vote sans second jeu et sans composition État par État transcrite" % vote)
        if st in composition:
            controler_composition(st, cpt, pos, composition[st])
        res.append({"vote": vote, "temoin": temoin is not None, "pondere": vote < DEBUT_DOUBLE_MAJORITE,
                    "composition": st in composition})
    return res


# ------------------------------------------------------------------ U9 : garde de prose (pages FR et EN, jetons résolus)
PAGE_FR = ROOT / "content" / "ce-que-la-france-peut-decider-dans-l-union-europeenne" / "_index.md"
PAGE_EN = PAGE_FR.with_name("_index.en.md")


def resoudre(src: str, d: dict) -> str:
    """Texte de la page avec ses jetons remplacés par leurs valeurs (corps et front matter) ; balises et entités ôtées."""
    s = re.sub(r'\{\{<\s*ue-val\s+"([a-z_0-9]+)"\s*>\}\}', lambda m: str(d.get(m.group(1), "")), src)
    s = re.sub(r"\{ue\.([a-z_0-9]+)\}", lambda m: str(d.get(m.group(1), "")), s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s)).replace(" ", " ")
    return re.sub(r"[ \t]+", " ", s)


INTERDITS = {"fr": [(r"(?:moins|plus) souvent que", "classement verbal")],
             "en": [(r"(?:less|more) often than", "verbal ranking")]}


def garde_prose(textes: dict, fr_np: int) -> list[str]:
    """textes : {"fr": texte résolu, "en": texte résolu}. Rend la liste des fautes ; vide = conforme.
    1. « amender … unanimité » jamais sans « sauf » (« except ») dans la même phrase (art. 293, § 1 : exceptions) ;
    2. aucune formule de classement verbal entre États (fiche U, clause « sans classement verbal ») ;
    3. « pour dans tous les autres cas » suppose que la France n'a jamais été non participante (fr_np = 0)."""
    fautes = []
    for lang, t in textes.items():
        for ph in re.split(r"(?<=[.;!?])\s+|\n+", t):
            if lang == "fr" and re.search(r"amend\w*[^.;]*unanimit", ph, re.I) and "sauf" not in ph:
                fautes.append("fr : « amender … unanimité » sans « sauf » : %s" % ph.strip()[:90])
            if lang == "en" and re.search(r"amend\w*[^.;]*unanim", ph, re.I) and "except" not in ph:
                fautes.append("en : 'amend … unanimously' without 'except': %s" % ph.strip()[:90])
        for rx, motif in INTERDITS[lang]:
            if re.search(rx, t, re.I):
                fautes.append("%s : %s (%s)" % (lang, motif, re.search(rx, t, re.I).group(0)))
        tous = {"fr": "pour dans tous les autres cas", "en": "in favour in every other case"}[lang]
        if tous in t and fr_np != 0:
            fautes.append("%s : « %s » alors que la France a %d non-participation(s)" % (lang, tous, fr_np))
    return fautes


NOMS = {"AT": ("Autriche", "Austria"), "BE": ("Belgique", "Belgium"), "BG": ("Bulgarie", "Bulgaria"), "CY": ("Chypre", "Cyprus"),
        "CZ": ("Tchéquie", "Czechia"), "DE": ("Allemagne", "Germany"), "DK": ("Danemark", "Denmark"), "EE": ("Estonie", "Estonia"),
        "EL": ("Grèce", "Greece"), "ES": ("Espagne", "Spain"), "FI": ("Finlande", "Finland"), "FR": ("France", "France"),
        "HR": ("Croatie", "Croatia"), "HU": ("Hongrie", "Hungary"), "IE": ("Irlande", "Ireland"), "IT": ("Italie", "Italy"),
        "LT": ("Lituanie", "Lithuania"), "LU": ("Luxembourg", "Luxembourg"), "LV": ("Lettonie", "Latvia"), "MT": ("Malte", "Malta"),
        "NL": ("Pays-Bas", "Netherlands"), "PL": ("Pologne", "Poland"), "PT": ("Portugal", "Portugal"), "RO": ("Roumanie", "Romania"),
        "SE": ("Suède", "Sweden"), "SI": ("Slovénie", "Slovenia"), "SK": ("Slovaquie", "Slovakia"), "UK": ("Royaume-Uni", "United Kingdom")}
MOIS_FR = ["", "janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
MOIS_EN = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
CH_FR = {0: "aucune fois", 1: "une fois", 2: "deux fois", 3: "trois fois", 4: "quatre fois", 5: "cinq fois"}
CH_EN = {0: "never", 1: "once", 2: "twice", 3: "three times", 4: "four times", 5: "five times"}


class Arret(Exception):
    pass


def log(m: str) -> None:
    print(m.encode("ascii", "replace").decode("ascii"))


def fr(n: float, dec: int = 0) -> str:
    return ("{:,.%df}" % dec).format(n).replace(",", "\u202f").replace(".", ",")


def date_fr(iso: str) -> str:
    a, m, j = iso.split("-")
    return "%s %s %s" % ("1er" if j == "01" else str(int(j)), MOIS_FR[int(m)], a)


def date_en(iso: str) -> str:
    a, m, j = iso.split("-")
    return "%d %s %s" % (int(j), MOIS_EN[int(m)], a)


# ------------------------------------------------------------------ U-E1, U-E2 (fonctions des tests décisifs)
def typologie() -> dict:
    s = ue1.lire()
    err = ue1.verifier(s)
    if err:
        raise Arret("U1 : %s" % err[0])
    return s


# Relecture des sources du 17/11/2026 (lot « promesses-a », P1-1) : deux paragraphes du TFUE imposent l'unanimité au
# Conseil pour AMENDER une proposition de la Commission (293, § 1) ou retenir des amendements du Parlement qu'elle
# désapprouve (294, § 9) ; ils ne fondent aucun acte, comme 238(4), que test_u_e2 écarte déjà (« règle générale de vote du
# Conseil »). La page dit écarter « les articles qui décrivent la procédure » : ils sortent du compte des bases, avec leur
# motif, publié dans le jeu (calcul.bases.ecartes). Condition de mort : test_u_e2 les écarte lui-même.
ECARTS_UNA_PROCEDURE = {
    "293(1)": "règle de procédure : amendement par le Conseil de la proposition de la Commission",
    "294(9)": "règle de procédure : amendements du Parlement ayant reçu un avis négatif de la Commission",
}


def exclure_procedure(una_brut: set) -> set:
    """U2 bis : les règles de procédure sortent du compte des bases ; si l'une manque à la liste brute, la source ou le
    classement de test_u_e2 a changé, et le compte publié ne serait plus celui que la page décrit."""
    absents = sorted(set(ECARTS_UNA_PROCEDURE) - set(una_brut))
    if absents:
        raise Arret("U2 bis : règle(s) de procédure %s absente(s) de la liste brute de l'unanimité : relire test_u_e2" % absents)
    return set(una_brut) - set(ECARTS_UNA_PROCEDURE)


def bases() -> dict:
    _, rel = ue2.lire()
    q, nc = ue2.qualifier(rel)
    if nc:
        raise Arret("U2 : unités non classées %s" % nc)
    plo = {x["unite"] for x in q if x["plo"] == "base"} | {u for u, v in ue2.RENVOI_PLO.items() if v[0] == "base"}
    cond = set(ue2.CONDITIONNEL_PLO) | {u for u, v in ue2.RENVOI_PLO.items() if v[0] == "conditionnel"}
    una = exclure_procedure({x["unite"] for x in q if x["una_q"] == "base"})
    seul_nous, seul_tem = ue2.comparer(plo | cond, ue2.temoin())
    if seul_nous or seul_tem:
        raise Arret("U2 : écart au témoin du Conseil (%s / %s)" % (seul_nous, seul_tem))
    art = lambda S: len({u.split(",")[0].split("(")[0] for u in S})  # noqa: E731
    return {"plo": sorted(plo), "cond": sorted(cond), "una": sorted(una), "plo_art": art(plo), "una_art": art(una),
            "mixtes": sorted(plo & una), "ecartes_plo": len(ue2.ECARTS_PLO),
            "ecartes_una": len(ue2.ECARTS_UNA) + len(ECARTS_UNA_PROCEDURE),
            "ecartes": {"plo": dict(sorted(ue2.ECARTS_PLO.items())),
                        "una": dict(sorted({**ue2.ECARTS_UNA, **ECARTS_UNA_PROCEDURE}.items()))},
            "temoin": len(ue2.temoin()), "q": {x["unite"]: (x["plo"], x["una_q"]) for x in q}}


# ------------------------------------------------------------------ U-E3
def swp_fenetre() -> dict:
    if not SWP.is_file():
        raise Arret("U3 : jeu SWP absent (%s)" % SWP)
    out = {k: [0, 0] for k in NOMS}
    for r in csv.DictReader(open(SWP, encoding="utf-8")):
        for i, k in enumerate(("countryCodeAgainstGrouped", "countryCodeAbstainedGrouped")):
            for c in (r[k] or "").split("|"):
                if c and c != "NA":
                    out[c][i] += 1
    return {k: tuple(v) for k, v in out.items()}


def temoin_votes(fen: dict, sw: dict) -> list[str]:
    ecarts = []
    for c in NOMS:
        for i in (0, 1):
            d = fen.get(c, (0, 0))[i] - sw.get(c, (0, 0))[i]
            if d != ECARTS_EXPLIQUES.get((c, i), 0):
                ecarts.append("%s %s : relevé %d, SWP %d" % (c, ("contre", "abstention")[i], fen.get(c, (0, 0))[i], sw.get(c, (0, 0))[i]))
    return ecarts


def votes(tout: dict, fen: dict, sw: dict) -> dict:
    e = temoin_votes(fen, sw)
    if e:
        raise Arret("U3 : écart non expliqué au témoin SWP : %s" % "; ".join(e[:3]))
    fr_c, fr_a, fr_n = tout["FR"]
    if (fr_c, fr_a) != (sum(1 for a in FR_ACTES if a[1] == "contre"), sum(1 for a in FR_ACTES if a[1] == "abstention")):
        raise Arret("U4 : la liste des actes de la France ne correspond pas aux comptes")
    ident = sum(1 for c in NOMS if fen.get(c) == sw.get(c))
    return {"etats_identiques": ident, "fr_contre": fr_c, "fr_abst": fr_a, "fr_np": fr_n,
            "fr_pour": RELEVE["entrees"] - fr_c - fr_a - fr_n}


# ------------------------------------------------------------------ U15 : robustesse du décompte aux doublons (12/12/2026)
# La page donne la part des entrées où la France vote pour, puis la même part sans les 8 entrées en double : le résultat
# ne dépend pas du traitement des doublons. Arrondi au dixième en nombres entiers (demi vers le haut), jamais sur des
# flottants. Justification R2 : un test de méthode publié (« sans les doublons, la part reste de … ») ; condition de mort :
# la page ne donne plus la part sans les doublons, ou le Conseil retire ses entrées en double (RELEVE["doublons"] = 0).
PHRASE_DOUBLONS = "sans les doublons, la part reste de …"


def _dixieme_pct(p: int, n: int) -> int:
    """Part p / n en pour cent, arrondie au dixième (demi vers le haut), rendue en dixièmes entiers : 1784 / 1789 -> 997."""
    if n <= 0 or not 0 <= p:
        raise Arret("U15 : part incalculable (%d sur %d)" % (p, n))
    return (2000 * p + n) // (2 * n)


def parts_france(V: dict, D: dict | None = None) -> dict:
    """U15 : part des entrées où la France vote pour (fr_pour / entrées), et la même part sans les entrées en double
    ((fr_pour − doublons où la France vote pour) / (entrées − doublons)). Les deux s'arrondissent à la même valeur au
    dixième, sinon arrêt. D : vote de la France sur les doublons (RELEVE["doublons_vote_france"], transcrit) ; il doit
    totaliser les doublons du relevé, et aucun compte de la France ne peut être inférieur à sa part dans les doublons."""
    D = RELEVE["doublons_vote_france"] if D is None else D
    n, k = RELEVE["entrees"], RELEVE["doublons"]
    if sum(D.values()) != k:
        raise Arret("U15 : vote de la France sur les doublons (%s) ne totalisant pas les %d doublons du relevé" % (D, k))
    p, p_sd, n_sd = V["fr_pour"], V["fr_pour"] - D["pour"], n - k
    t, t_sd = _dixieme_pct(p, n), _dixieme_pct(p_sd, n_sd)
    if t != t_sd:
        raise Arret("U15 : la phrase « %s » tombe : %d sur %d = %s %%, sans les doublons %d sur %d = %s %% (vote de la "
                    "France sur les doublons : %s)" % (PHRASE_DOUBLONS, p, n, fr(t / 10, 1), p_sd, n_sd, fr(t_sd / 10, 1), D))
    comptes = {"pour": V["fr_pour"], "contre": V["fr_contre"], "abstention": V["fr_abst"], "ne_participe_pas": V["fr_np"]}
    if any(D[c] > comptes[c] for c in comptes):
        raise Arret("U15 : doublons (%s) incompatibles avec les comptes de la France (%s)" % (D, comptes))
    return {"pct": t / 10, "pct_sd": t_sd / 10, "pour": p, "entrees": n, "pour_sd": p_sd, "entrees_sd": n_sd}


def temoin_doublons(rows: list) -> dict:
    """U15, témoin : le jeu SWP (période commune, jusqu'au 28/03/2023) porte les mêmes doublons que le Conseil
    (VERDICT_U_E3.md). Toute fiche SWP identique à une autre dans TOUS ses champs (hors identifiant voteProc) compte la
    France « pour », sinon arrêt. Portée : l'identité se lit sur les champs de SWP, qui n'a pas le numéro de document ;
    ses groupes en double contiennent donc ceux du Conseil (8) et davantage (fiches sans titre, « NA ») : le témoin
    vérifie la France sur un surensemble. Il ne dit pas lesquelles sont les 8 du Conseil, ni si elles sont unanimes."""
    champs = [c for c in rows[0] if c != "voteProc"]
    groupes = {}
    for r in rows:
        groupes.setdefault(tuple(r[c] for c in champs), []).append(r)
    doubles = [g for g in groupes.values() if len(g) > 1]
    hors_pour = [g[0] for g in doubles if "FR" not in g[0]["countryCodeInFavourGrouped"].split("|")]
    if hors_pour:
        r = hors_pour[0]
        raise Arret("U15 : témoin SWP : fiche en double où la France ne vote pas pour (%s, %s, contre %s, abstention %s, "
                    "ne participe pas %s) : « toutes des votes « pour » » ne tient plus"
                    % (r["decisionDate"], r["docTitle"][:60], r["countryCodeAgainstGrouped"],
                       r["countryCodeAbstainedGrouped"], r["countryCodeNotParticipatingGrouped"]))
    titres = [g for g in doubles if g[0]["docTitle"] != "NA"]
    return {"groupes": len(doubles), "excedent": sum(len(g) - 1 for g in doubles),
            "groupes_titres": len(titres), "excedent_titres": sum(len(g) - 1 for g in titres)}


def autotest_parts(V: dict, rows: list) -> list[str]:
    """Mutations de U15 : chacune doit arrêter SA garde (début du message vérifié)."""
    out = []

    def doit_arreter(nom, f, attendu):
        try:
            f()
        except Arret as x:
            if not str(x).startswith(attendu):
                raise Arret("mutation %s : arrêtée par une autre garde (%s)" % (nom, x))
            out.append("%s -> %s" % (nom, attendu))
            return
        raise Arret("mutation %s : « %s » n'a pas mordu, contrôle ABSENT" % (nom, attendu))

    k = RELEVE["doublons"]
    doit_arreter("doublons comptés « contre » la France (%d)" % k,
                 lambda: parts_france(V, {"pour": 0, "contre": k, "abstention": 0, "ne_participe_pas": 0}),
                 "U15 : la phrase")
    # Part modifiée : France pour à 1 756 entrées sur 1 789 (fictif) : 98,2 % avec les doublons, 98,1 % sans.
    doit_arreter("part de la France modifiée pour diverger (1 756 pour)", lambda: parts_france(dict(V, fr_pour=1756)),
                 "U15 : la phrase")
    doit_arreter("doublons du relevé mal décomptés (7 au lieu de %d)" % k,
                 lambda: parts_france(V, {"pour": k - 1, "contre": 0, "abstention": 0, "ne_participe_pas": 0}),
                 "U15 : vote de la France")
    r = next(x for x in rows if x["decisionDate"] == "2016-10-18")  # fiche titrée, France pour
    pour = [c for c in r["countryCodeInFavourGrouped"].split("|") if c != "FR"]
    faux = dict(r, countryCodeInFavourGrouped="|".join(pour), countryCodeAgainstGrouped="FR")
    m = rows + [dict(faux, voteProc=faux["voteProc"] + "-a"), dict(faux, voteProc=faux["voteProc"] + "-b")]
    doit_arreter("témoin SWP : fiche en double où la France vote contre", lambda: temoin_doublons(m), "U15 : témoin SWP")
    return out


# ------------------------------------------------------------------ figures
W = 720
BLEU, GRIS, GRIS_CLAIR = "#184f95", "#8a8f98", "#c9cdd3"
# MUTED ne colore que du texte (décomptes des États, licence) : encre atténuée de l'organe commun, jamais recopiée.
INK, INK2, MUTED, GRID = "#0A0A0E", "#52514e", pf.ENCRE_ATTENUEE, "#e1e0d9"
FONT = "system-ui, -apple-system, Segoe UI, sans-serif"
LICENCES = {"fr": "Compilation Stéphane Lalut, CC BY 4.0 · " + PAGE_URL, "en": "Compiled by Stéphane Lalut, CC BY 4.0 · " + PAGE_URL_EN}
LANG = "fr"
T = {
    "fr": {"t": "Nombre brut de votes contre et d'abstentions — durées et champs de participation différents",
           "s": "par État membre, votes publics du Conseil de l'UE sur des actes législatifs, du {debut} au {fin}",
           "d": "Barres horizontales par État membre, triées par total : votes contre (foncé) et abstentions (clair). {liste}. Sur {entrees} votes publiés.",
           "src": "Conseil de l'UE, recherche des résultats de vote (relevé du {releve}) ; contrôle : SWP / GESIS, doi 10.7802/2560, du {debut} au {fin_temoin}",
           "note": "Comptes bruts, pas un classement d'influence : Royaume-Uni jusqu'à son retrait (2020), Croatie depuis son adhésion (2013) ; le Danemark et l'Irlande ne participent pas à certains actes.",
           "contre": "contre", "abst": "abstention", "etat": "{nom} : {c} contre, {a} abstention{s}"},
    "en": {"t": "Raw number of votes against and abstentions — different lengths of membership and scopes of participation",
           "s": "by Member State, public votes of the Council of the EU on legislative acts, {debut} to {fin}",
           "d": "Horizontal bars by Member State, sorted by total: votes against (dark) and abstentions (light). {liste}. Out of {entrees} published votes.",
           "src": "Council of the EU, voting results search (retrieved {releve}); check: SWP / GESIS, doi 10.7802/2560, {debut} to {fin_temoin}",
           "note": "Raw counts, not a ranking of influence: United Kingdom until its withdrawal (2020), Croatia since its accession (2013); Denmark and Ireland do not take part in some acts.",
           "contre": "against", "abst": "abstention", "etat": "{nom}: {c} against, {a} abstention{s}"},
}


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def txt(x, y, s, size=11, fill=INK2, anchor="start", weight=None) -> str:
    w = ' font-weight="%s"' % weight if weight else ""
    return '<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="%s"%s>%s</text>' % (x, y, size, fill, anchor, w, esc(s))


def _ordre(tout: dict) -> list[str]:
    return sorted(NOMS, key=lambda c: (-(tout[c][0] + tout[c][1]), NOMS[c][0]))


def _desc(tout: dict, A: dict) -> str:
    L = T[LANG]
    liste = "; ".join(L["etat"].format(nom=NOMS[c][0 if LANG == "fr" else 1], c=tout[c][0], a=tout[c][1],
                                       s="" if tout[c][1] < 2 else "s") for c in _ordre(tout))
    return L["d"].format(liste=liste, **A)


def _pied_blocs(A: dict) -> list:
    L = T[LANG]
    return [(L["src"].format(**A), INK2, "pied-source"), (L["note"], INK2, "pied-note"), (LICENCES[LANG], MUTED, "pied-licence")]


def fig_votes(tout: dict, A: dict) -> str:
    L = T[LANG]
    ordre = _ordre(tout)
    hb, gap = 15, 4
    titre = pf.coupe(L["t"], 92)
    y_s = 18 + 18 * len(titre)
    y_leg = y_s + 12
    y0 = y_leg + 24
    H = y0 + len(ordre) * (hb + gap) + 6
    e = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" font-variant-numeric="tabular-nums" '
         'aria-labelledby="ev-t ev-d" font-family="%s">' % (W, H, FONT),
         '<title id="ev-t">%s</title><desc id="ev-d">%s</desc>' % (esc(L["t"]), esc(_desc(tout, A))),
         '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H)]
    for k, l in enumerate(titre):
        e.append(txt(0, 18 + 18 * k, l, 14, INK, weight="600"))
    e.append(txt(0, y_s, L["s"].format(**A), 12, INK2))
    x0, wmax = 130, 520
    vmax = max(tout[c][0] + tout[c][1] for c in ordre)
    e.append('<rect x="%d" y="%d" width="12" height="10" fill="%s"/>' % (x0, y_leg, INK2))
    e.append(txt(x0 + 16, y_leg + 9, L["contre"], 11, INK2))
    e.append('<rect x="%d" y="%d" width="12" height="10" fill="%s"/>' % (x0 + 90, y_leg, GRIS_CLAIR))
    e.append(txt(x0 + 106, y_leg + 9, L["abst"], 11, INK2))
    for k, c in enumerate(ordre):
        y = y0 + k * (hb + gap)
        contre, abst, _ = tout[c]
        estfr = c == "FR"
        col = BLEU if estfr else INK2
        nom = NOMS[c][0 if LANG == "fr" else 1]
        e.append(txt(x0 - 8, y + 11, nom, 11, INK if estfr else INK2, "end", "600" if estfr else None))
        wc, wa = wmax * contre / vmax, wmax * abst / vmax
        e.append('<rect x="%d" y="%d" width="%.1f" height="%d" fill="%s"/>' % (x0, y, wc, hb, col))
        e.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s"/>' % (x0 + wc, y, wa, hb, "#9db5d8" if estfr else GRIS_CLAIR))
        e.append(txt(x0 + wc + wa + 6, y + 11, "%d · %d" % (contre, abst), pf.POLICE_MIN, INK if estfr else MUTED, "start", "600" if estfr else None))
    return pf.pied(e, H + 2, W, _pied_blocs(A), GRID)


def fig_votes_m(tout: dict, A: dict) -> str:
    """Version téléphone (300 de large, police jamais sous 13,5) : une ligne par État, nom, barre et nombres."""
    L = T[LANG]
    e, y = pf.tete_mobile("evm", L["t"], _desc(tout, A), INK, FONT, 30)
    for l in pf.coupe(L["s"].format(**A), 36):
        y += 18
        e.append('<text x="0" y="%d" font-size="13.5" fill="%s">%s</text>' % (y, INK2, esc(l)))
    y += 12
    e.append('<rect x="0" y="%d" width="12" height="12" fill="%s"/>' % (y, INK2))
    e.append('<text x="17" y="%d" font-size="13.5" fill="%s">%s</text>' % (y + 11, INK2, esc(L["contre"])))
    e.append('<rect x="110" y="%d" width="12" height="12" fill="%s"/>' % (y, GRIS_CLAIR))
    e.append('<text x="127" y="%d" font-size="13.5" fill="%s">%s</text>' % (y + 11, INK2, esc(L["abst"])))
    y += 22
    ordre = _ordre(tout)
    vmax = max(tout[c][0] + tout[c][1] for c in ordre)
    x0, wmax = 112, 118
    for c in ordre:
        contre, abst, _ = tout[c]
        estfr = c == "FR"
        nom = NOMS[c][0 if LANG == "fr" else 1]
        e.append('<text x="%d" y="%d" font-size="13.5" fill="%s" text-anchor="end"%s>%s</text>'
                 % (x0 - 6, y + 13, INK if estfr else INK2, ' font-weight="600"' if estfr else "", esc(nom)))
        wc, wa = wmax * contre / vmax, wmax * abst / vmax
        e.append('<rect x="%d" y="%d" width="%.1f" height="14" fill="%s"/>' % (x0, y + 2, wc, BLEU if estfr else INK2))
        e.append('<rect x="%.1f" y="%d" width="%.1f" height="14" fill="%s"/>' % (x0 + wc, y + 2, wa, "#9db5d8" if estfr else GRIS_CLAIR))
        e.append('<text x="%.1f" y="%d" font-size="13.5" fill="%s"%s>%s</text>'
                 % (x0 + wc + wa + 5, y + 13, INK if estfr else MUTED, ' font-weight="600"' if estfr else "", esc("%d · %d" % (contre, abst))))
        y += 21
    blocs = _pied_blocs(A)
    blocs[-1] = (LICENCES[LANG].split(" · ")[0] + " · stephane-lalut.com", MUTED, "pied-licence")  # l'URL longue ne se coupe pas a 300
    return pf.pied_mobile(e, y + 6, blocs, GRID)


# ------------------------------------------------------------------ figure « europe-blocage » (12/12/2026, refaite le même jour)
# Arbitrage d'une vérification contradictoire : trois barres cumulées laissaient croire que dépasser 35 % suffit à bloquer,
# ou que trois grands États bloquent. Cinq lignes, un verdict par ligne, sous une hypothèse imprimée en sous-titre
# (majorité qualifiée ordinaire, les Vingt-Sept participent, tous les autres États votent pour). Quatre lignes
# cumulatives (la France, puis l'Allemagne, l'Italie et l'État le moins peuplé des autres), puis, après un léger espace,
# une cinquième qui teste une autre coalition (la France et les trois États les moins peuplés) ; la note le dit. Une barre
# par ligne, empilée État par État : la France en bleu, tout autre État en gris de marque (#8a8f98, 3,3:1 sur blanc), noms
# dans les segments à l'encre que demande pf.encre_sur ; un filet blanc sépare deux segments, sauf derrière un segment de
# moins de 4 px, qu'il effacerait. Échelle de 0 à 50 %, trait du seuil à 35 % (encre, 1,5 px : pas un filet de
# rattachement), interrompu là où il traverserait un texte. À droite, dans une colonne fixe hors de l'échelle : la part et
# le nombre d'États, puis le verdict ; seul « bloque » est mis en valeur (encre foncée, gras), les autres verdicts sont en
# encre atténuée, aucun orange. Verdicts CALCULÉS en nombres entiers d'habitants (verdict_blocage, garde U11), jamais
# écrits à la main : la figure imprime le verdict que rend le calcul.
TB = {
    "fr": {"t": "Minorité de blocage au Conseil en {annee} : part de la population et nombre d'États",
           "hyp": "Hypothèse : majorité qualifiée ordinaire, les Vingt-Sept participent, tous les autres États votent pour. "
                  "Exemples théoriques, sans prévision d'alliance.",
           "leg": ("France", "autres États"),
           "etats": "{n} État{s}",
           "unite": ("État", "États"),
           "groupe5": ("France et les trois États les moins peuplés", "({liste})"),
           "verdicts": {"bloque": ("bloque", None), "non": ("ne bloque pas", None), "etats": ("ne bloque pas", "{n_l} seulement"),
                        "population": ("ne bloque pas", "population insuffisante")},
           "deux_points": "\u00a0: ",
           "seuil": ("plus de {sb} % : minorité de blocage,", "avec au moins {quatre} États"),  # coupé à la virgule
           "src": "Conseil de l'UE, décision (UE, Euratom) {numero} du {date}, annexe III ; calcul de l'auteur, en habitants",
           "note": "Les quatre premières lignes s'additionnent ; la dernière teste une autre coalition. Règle générale (TUE, "
                   "art. 16, § 4) : un texte est adopté avec au moins {membres} États sur {n} représentant au moins "
                   "{seuil_pct} % de la population ; il est bloqué si au moins {quatre_c} États qui ne votent pas pour "
                   "réunissent plus de {sb} % de la population, ou si au moins {bloc_c} États, quelle que soit leur "
                   "population, ne votent pas pour. Une abstention compte comme un vote qui ne soutient pas le texte. Quand "
                   "des États ne prennent pas part au vote, le calcul se fait sur les seuls participants (TFUE, art. 238, "
                   "§ 3) ; quand le Conseil ne statue ni sur proposition de la Commission ni sur celle du haut "
                   "représentant, il faut {sp} % des membres et {seuil_pct} % de la population. Population fixée chaque année par le Conseil d'après Eurostat.",
           "ligne_d": "{lib}, {etats} : {part} %, {verdict}",
           "d": "Cinq barres horizontales, une par groupe d'États qui ne votent pas pour, sur une échelle de 0 à 50 % de la "
                "population de l'Union prise en compte au Conseil en {annee} ({total} habitants) ; ligne verticale à "
                "{sb} %. {hyp} Les quatre premières lignes s'additionnent : {l1} ; {l2} ; {l3} ; {l4}. La dernière teste "
                "une autre coalition : {l5}. Calcul en habitants : un groupe bloque par la population s'il en réunit plus "
                "de {marge} (total moins le seuil de {seuil_hab}), avec au moins {quatre} États ; {bloc_l} États bloquent "
                "quelle que soit leur population."},
    "en": {"t": "Blocking minority in the Council in {annee}: share of the population and number of States",
           "hyp": "Assumption: ordinary qualified majority, all twenty-seven Member States take part, all other States "
                  "vote in favour. Theoretical examples, not a forecast of alliances.",
           "leg": ("France", "other States"),
           "etats": "{n} State{s}",
           "unite": ("State", "States"),
           "groupe5": ("France and the three least populous States", "({liste})"),
           "verdicts": {"bloque": ("blocks", None), "non": ("does not block", None), "etats": ("does not block", "only {n_l}"),
                        "population": ("does not block", "population too small")},
           "deux_points": ": ",
           "seuil": ("more than {sb}%: blocking minority,", "with at least {quatre} States"),
           "src": "Council Decision (EU, Euratom) {numero} of {date}, Annex III; author's calculation, in inhabitants",
           "note": "The first four rows are cumulative; the last one tests a different coalition. General rule (TEU, "
                   "Art.\u00a016(4)): an act is adopted with at least {membres} of the {n} States representing at least {seuil_pct}% "
                   "of the population; it is blocked if at least {quatre_c} States not voting in favour bring together more "
                   "than {sb}% of the population, or if at least {bloc_c} States, whatever their population, do not vote "
                   "in favour. An abstention counts as a vote that does not support the act. When some States do not take "
                   "part in the vote, the calculation covers the participating States only (TFEU, Art.\u00a0238(3)); when the "
                   "Council acts on a proposal from neither the Commission nor the High Representative, {sp}% of the members "
                   "and {seuil_pct}% of the population are required. Population "
                   "set each year by the Council on the basis of Eurostat data.",
           "ligne_d": "{lib}, {etats}: {part}%, {verdict}",
           "d": "Five horizontal bars, one per group of States not voting in favour, on a scale from 0 to 50% of the "
                "Union's population counted in the Council in {annee} ({total} inhabitants); vertical line at {sb}%. "
                "{hyp} The first four rows are cumulative: {l1}; {l2}; {l3}; {l4}. The last one tests a different "
                "coalition: {l5}. Calculation in inhabitants: a group blocks through population if it brings together "
                "more than {marge} (total minus the threshold of {seuil_hab}), with at least {quatre} States; {bloc_l} "
                "States block whatever their population."},
}


def _lignes_fig(C: dict) -> list[dict]:
    """Les cinq lignes de calculer_population, avec leurs textes dans la langue courante : libellé (tête, et liste
    entre parenthèses pour la coalition non cumulative), nombre d'États, verdict (calculé, traduit ici seulement)."""
    i = 0 if LANG == "fr" else 1
    L = TB[LANG]
    out = []
    for k, l in enumerate(C["lignes"]):
        n = l["n"]
        if l["cumul"]:
            tete, paren = (NOMS[l["etats"][0]][i] if k == 0 else "+ " + NOMS[l["etats"][-1]][i]), None
        else:
            tete = L["groupe5"][0]
            paren = L["groupe5"][1].format(liste=", ".join(NOMS[c][i] for c in l["etats"][1:]))
        tv, motif = L["verdicts"][l["verdict"]]
        motif = motif.format(n_l=lg.compte(n, L["unite"][0], L["unite"][1], LANG)) if motif else None
        out.append(dict(l, tete=tete, paren=paren, lib_d=tete + (" " + paren if paren else ""),
                        etats_t=L["etats"].format(n=n, s="" if n == 1 else "s"),
                        verdict_t=tv + (L["deux_points"] + motif if motif else ""),
                        verdict_2=[tv + L["deux_points"].rstrip(), motif] if motif else [tv]))
    return out


def _vals_blocage(C: dict, P: dict) -> dict:
    """Valeurs mises en forme pour la figure, dans la langue courante (FR : virgule ; EN : point)."""
    f2 = (lambda x: fr(x, 2)) if LANG == "fr" else (lambda x: "%.2f" % x)
    fe = fr if LANG == "fr" else (lambda x: "{:,}".format(x))
    L = TB[LANG]
    V = {"annee": P["annee"], "total": fe(P["total"]), "sb": C["seuil_blocage"], "quatre": lg.lettres(C["bloc_min"], LANG),
         "bloc_l": lg.lettres(C["bloc_nombre"], LANG), "numero": POP["numero"],
         "date": (date_fr if LANG == "fr" else date_en)(POP["date"]), "membres": C["membres_qmv"], "n": len(P["pop"]),
         "seuil_pct": P["seuil_pct"], "sp": C["sp_pct"], "quatre_c": C["bloc_min"], "bloc_c": C["bloc_nombre"], "marge": fe(C["marge"]), "seuil_hab": fe(P["seuil"]),
         "hyp": L["hyp"]}
    for k, l in enumerate(_lignes_fig(C), 1):
        V["l%d" % k] = L["ligne_d"].format(lib=l["lib_d"], etats=l["etats_t"], part=f2(l["part"]), verdict=l["verdict_t"])
    return V


def _pct(x: float) -> str:
    return fr(x, 2) + " %" if LANG == "fr" else "%.2f%%" % x


def _larg(s: str, taille: float, gras: bool = False) -> float:
    """Chasse APPROCHÉE (marge large) pour placer et éviter ; la mesure vraie est celle de check-figures (R1)."""
    return len(s) * taille * (0.62 if gras else 0.57)


def _trait_seuil(x: float, y1: float, y2: float, boites: list, ep: float = 1.5) -> list[str]:
    """Trait vertical du seuil, interrompu là où il traverserait un texte (boîtes (x1, y1, x2, y2), marge de 3)."""
    coupes = sorted((b[1] - 3, b[3] + 3) for b in boites if b[0] - 3 <= x <= b[2] + 3)
    segs, y = [], y1
    for a, b in coupes:
        if a > y:
            segs.append((y, min(a, y2)))
        y = max(y, b)
    if y < y2:
        segs.append((y, y2))
    return ['<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s"/>' % (x, a, x, b, INK, ep)
            for a, b in segs if b - a > 1]


def _place_nom(x1: float, x2: float, larg: float, xs: float) -> float | None:
    """Abscisse du nom d'un segment [x1, x2] : au début, ou juste après la ligne du seuil si elle le traverserait ;
    None s'il ne tient pas (le segment reste sans nom : le libellé de la ligne le nomme)."""
    if x1 - 4 <= xs <= x1 + larg + 4:
        x1 = xs + 6
    return x1 if x1 + larg <= x2 else None


def _barre(e: list, l: dict, P: dict, x0: float, wmax: float, echelle: float, yb: float, hb: float, xs: float,
           taille: float, marges: tuple = (6, 5)) -> None:
    """Barre d'une ligne, empilée État par État (France en bleu, tout autre État en gris), noms dans les segments où ils
    tiennent sans croiser le trait du seuil."""
    i = 0 if LANG == "fr" else 1
    xc = x0
    for j, c in enumerate(l["etats"]):
        w = wmax * (100 * P["pop"][c] / P["total"]) / echelle
        coul = BLEU if c == "FR" else GRIS
        filet = 1 if j < len(l["etats"]) - 1 and w >= 4 else 0
        e.append('<rect x="%.2f" y="%.1f" width="%.2f" height="%s" fill="%s"/>' % (xc, yb, w - filet, hb, coul))
        nom = NOMS[c][i]
        xn = _place_nom(xc + marges[0], xc + w - marges[1], _larg(nom, taille), xs)
        if xn is not None:
            e.append(txt(xn, yb + hb / 2 + 0.36 * taille, nom, taille, pf.encre_sur(coul)))
        xc += w


def _pied_blocage(V: dict) -> list:
    L = TB[LANG]
    return [(L["src"].format(**V), INK2, "pied-source"), (L["note"].format(**V), INK2, "pied-note"),
            (LICENCES[LANG], MUTED, "pied-licence")]


def _entete_blocage(ident: str, L: dict, V: dict, largeur: int) -> list[str]:
    return ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d 0" role="img" font-variant-numeric="tabular-nums" '
            'aria-labelledby="%s-t %s-d" font-family="%s">' % (largeur, ident, ident, FONT),
            '<title id="%s-t">%s</title><desc id="%s-d">%s</desc>' % (ident, esc(L["t"].format(**V)), ident, esc(L["d"].format(**V))),
            '<rect width="%d" height="0" fill="#ffffff"/>' % largeur]


def fig_blocage(C: dict, P: dict) -> str:
    """Version détaillée (720 de large) : libellés à gauche, barres de 0 à 50 %, colonne de droite hors de l'échelle
    (part et nombre d'États, puis verdict)."""
    L, V = TB[LANG], _vals_blocage(C, P)
    x0, xr, echelle = 172, W - 216, 50.0
    wmax = xr - 16 - x0
    X = lambda v: x0 + wmax * v / echelle  # noqa: E731
    e = _entete_blocage("eb", L, V, W)
    titre = pf.coupe(L["t"].format(**V), 92)
    for k, l in enumerate(titre):
        e.append(txt(0, 18 + 18 * k, l, 14, INK, weight="600"))
    y = 18 + 18 * len(titre)
    hyp = pf.coupe(L["hyp"], 112)
    for k, l in enumerate(hyp):
        e.append(txt(0, y + 16 * k, l, 12, INK2))
    y_leg, x = y + 16 * (len(hyp) - 1) + 16, x0
    for coul, lib in zip((BLEU, GRIS), L["leg"]):
        e.append('<rect x="%.1f" y="%d" width="12" height="10" fill="%s"/>' % (x, y_leg, coul))
        e.append(txt(x + 16, y_leg + 9, lib, 11, INK))
        x += 16 + _larg(lib, 11) + 18
    xs = X(C["seuil_blocage"])
    lab = [l for part in L["seuil"] for l in pf.coupe(part.format(**V), 60)]
    y_lab = y_leg + 34
    for k, l in enumerate(lab):
        e.append(txt(xs, y_lab + 14 * k, l, 12, INK, "middle"))
    y0 = y_lab + 14 * (len(lab) - 1) + 14
    hb, pas, ecart = 30, 44, 14
    yb = y0
    for k, l in enumerate(_lignes_fig(C)):
        yb = y0 + k * pas + (0 if l["cumul"] else ecart)
        libs = [(s, True) for s in pf.coupe(l["tete"], 26)] + ([(l["paren"], False)] if l["paren"] else [])
        for j, (s, gras) in enumerate(libs):
            yy = yb + hb / 2 + 4.3 + 14 * (j - (len(libs) - 1) / 2)
            e.append(txt(x0 - 10, yy, s, 12 if gras else 11, INK if gras else INK2, "end", "600" if gras else None))
        _barre(e, l, P, x0, wmax, echelle, yb, hb, xs, 11)
        val = _pct(l["part"])
        e.append(txt(xr, yb + 12, val, 12, INK, "start", "600"))
        e.append(txt(xr + _larg(val, 12, True) + 6, yb + 12, l["etats_t"], 12, INK2))
        bloque = l["verdict"] == "bloque"
        e.append(txt(xr, yb + 27, l["verdict_t"], 12, INK if bloque else MUTED, "start", "600" if bloque else None))
    y_ax = yb + hb + 12
    e.extend(_trait_seuil(xs, y_lab + 14 * (len(lab) - 1) + 6, y_ax + 4, []))
    e.append('<line x1="%d" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (x0, y_ax, X(echelle), y_ax, GRID))
    for t in range(0, int(echelle) + 1, 10):
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (X(t), y_ax, X(t), y_ax + 4, GRID))
        e.append(txt(X(t), y_ax + 17, (str(t) + (" %" if LANG == "fr" else "%")), pf.POLICE_MIN, MUTED, "middle"))
    return pf.pied(e, y_ax + 26, W, _pied_blocage(V), GRID)


def part_groupe(P: dict, codes) -> float:
    return 100 * sum(P["pop"][c] for c in codes) / P["total"]


def fig_blocage_m(C: dict, P: dict) -> str:
    """Version téléphone (300 de large, police jamais sous 13,5) : par ligne, le libellé et le nombre d'États, la barre et
    sa part dans une colonne fixe à droite de l'échelle, puis le verdict."""
    L, V = TB[LANG], _vals_blocage(C, P)
    fs = pf.POLICE_M
    wmax, echelle = 236, 50.0
    X = lambda v: wmax * v / echelle  # noqa: E731
    e, y = pf.tete_mobile("ebm", L["t"].format(**V), L["d"].format(**V), INK, FONT, 30)
    y -= 6
    for l in pf.coupe(L["hyp"], 36):
        y += 18
        e.append(txt(0, y, l, fs, INK2))
    y += 12
    x = 0
    for coul, lib in zip((BLEU, GRIS), L["leg"]):
        e.append('<rect x="%.1f" y="%d" width="12" height="12" fill="%s"/>' % (x, y, coul))
        e.append(txt(x + 17, y + 11, lib, fs, INK))
        x += 17 + _larg(lib, fs) + 20
    y += 22
    xs = X(C["seuil_blocage"])
    for l in [l for part, n in zip(L["seuil"], (22, 28)) for l in pf.coupe(part.format(**V), n)]:
        y += 18
        e.append(txt(xs, y, l, fs, INK, "middle"))
    # Trait du seuil : continu de son libellé jusqu'à la dernière barre cumulative, interrompu là où un texte le croiserait
    # (un verdict trop long y passe sur deux lignes, tête puis motif) ; la coalition à part, sous un léger espace, a son
    # propre repère, limité à sa barre (ses libellés, plus longs, croiseraient un trait continu).
    y_trait = y + 6
    y += 8
    boites, y_fin = [], y_trait
    for l in _lignes_fig(C):
        if not l["cumul"]:
            y += 14
        libs = [(s, True) for s in pf.coupe(l["tete"], 26)] + ([(l["paren"], False)] if l["paren"] else [])
        for j, (s, gras) in enumerate(libs):
            y += 18
            e.append(txt(0, y, s, fs, INK if gras else INK2, "start", "600" if gras else None))
            boites.append((0, y - 0.75 * fs, _larg(s, fs, gras), y + 0.25 * fs))
            if j == 0:
                e.append(txt(300, y, l["etats_t"], fs, INK2, "end"))
                boites.append((300 - _larg(l["etats_t"], fs), y - 0.75 * fs, 300, y + 0.25 * fs))
        yb = y + 6
        _barre(e, l, P, 0, wmax, echelle, yb, 22, xs, fs, (4, 3))
        e.append(txt(X(echelle) + 6, yb + 16, _pct(l["part"]), fs, INK, "start", "600"))
        if l["cumul"]:
            y_fin = yb + 22 + 4
        else:
            e.extend(_trait_seuil(xs, yb - 2, yb + 22 + 2, []))
        y = yb + 22
        bloque = l["verdict"] == "bloque"
        verdict = [l["verdict_t"]] if (not l["cumul"] or _larg(l["verdict_t"], fs, bloque) + 3 < xs) else l["verdict_2"]
        for s in verdict:
            y += 18
            e.append(txt(0, y, s, fs, INK if bloque else MUTED, "start", "600" if bloque else None))
            if l["cumul"]:
                boites.append((0, y - 0.75 * fs, _larg(s, fs, bloque), y + 0.25 * fs))
        y += 8
    y_ax = y + 4
    e.extend(_trait_seuil(xs, y_trait, y_fin, [b for b in boites if b[3] < y_fin]))
    e.append('<line x1="0" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (y_ax, X(echelle), y_ax, GRID))
    for t in range(0, int(echelle) + 1, 10):
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (X(t), y_ax, X(t), y_ax + 4, GRID))
        e.append(txt(X(t), y_ax + 19, str(t) + ((" %" if LANG == "fr" else "%") if t == echelle else ""), fs, MUTED,
                     "start" if t == 0 else "middle"))
    blocs = _pied_blocage(V)
    blocs[-1] = (LICENCES[LANG].split(" · ")[0] + " · stephane-lalut.com", MUTED, "pied-licence")  # l'URL longue ne se coupe pas a 300
    return pf.pied_mobile(e, y_ax + 28, blocs, GRID)


# ------------------------------------------------------------------ figure « europe-transposition » (12/12/2026)
# Deux lignes avec leurs points, une par édition du tableau d'affichage : la France en bleu (points pleins), la moyenne de
# l'Union en gris de marque (points évidés : les deux séries se distinguent aussi sans la couleur, et là où elles sont
# égales le point bleu reste cerclé de gris). Aucun trait sur l'édition où la France manque : un trou, jamais une
# interpolation. Abscisses aux dates de référence réelles. Repères : objectif de 1 % en tirets (relu dans les conclusions
# de mars 2007, U13), libellé au bout du filet ; filet vertical discret entre la dernière édition semestrielle et la
# première annuelle. Valeurs de la dernière édition au bout des lignes. Aucun libellé ne mord une ligne ni un point :
# garde _mord ci-dessous (check-figures juge textes, marques et filets, pas les tracés). Valeurs : calculer_serie (U13).
TT = {
    "fr": {"t": "Déficit de transposition des directives du marché unique, France et moyenne de l'Union",
           "s": "part des directives dont l'échéance est passée et qui ne sont pas transposées, par édition du tableau "
                "d'affichage, de {debut} à {fin}",
           "france": "France", "ue": "moyenne de l'Union", "ue_court": "moyenne",
           "obj": "objectif fixé par le Conseil européen en {obj_an} : {obj} %",
           "rythme": ("éditions semestrielles,", "puis annuelles"),
           "src": "Commission européenne, tableaux d'affichage du marché intérieur puis du marché unique ({n} éditions, "
                  "{an0}-{an1}) ; compilation de l'auteur",
           "note": "Série reconstituée par l'auteur à partir de {n} éditions du tableau d'affichage de la Commission. Le "
                   "nombre de directives suivies (environ {dir0} en {dir0_an}, environ {dir1} depuis {dir1_an}), le rythme "
                   "et la composition de l'Union ont changé : la série situe la France par rapport à la moyenne à chaque "
                   "date, elle ne mesure pas une évolution à périmètre constant.{manque}",
           "manque": " Aucune donnée pour la France en {mois}.", "nd": "aucune donnée",
           "d": "Deux courbes, par édition du tableau d'affichage de la Commission ({n} éditions, de {debut} à {fin}) : "
                "déficit de transposition des directives du marché unique de la France (en bleu, points pleins) et "
                "moyenne de l'Union (en gris, points évidés), en pourcentage des directives dont l'échéance est passée et "
                "qui ne sont pas transposées. Ligne en tirets à {obj} % : objectif fixé par le Conseil européen en "
                "{obj_an}. Filet vertical entre {r0} et {r1} : éditions semestrielles, puis annuelles. Valeurs en %, "
                "France puis moyenne de l'Union : {liste}. Sur les {comp} éditions où les deux valeurs existent, la France "
                "est sous la moyenne dans {sous}, à égalité dans {egal} et au-dessus dans {dessus}."},
    "en": {"t": "Transposition deficit of Single Market directives, France and EU average",
           "s": "share of directives whose deadline has passed and which have not been transposed, by edition of the "
                "scoreboard, from {debut} to {fin}",
           "france": "France", "ue": "EU average", "ue_court": "average",
           "obj": "target set by the European Council in {obj_an}: {obj}%",
           "rythme": ("half-yearly editions,", "then annual"),
           "src": "European Commission, Internal Market Scoreboard then Single Market Scoreboard ({n} editions, "
                  "{an0}-{an1}); compiled by the author",
           "note": "Series compiled by the author from {n} editions of the Commission's scoreboard. The number of "
                   "directives monitored (about {dir0} in {dir0_an}, about {dir1} since {dir1_an}), the frequency and the "
                   "membership of the Union have changed: the series places France relative to the average at each date; "
                   "it does not measure a change on a constant basis.{manque}",
           "manque": " No data for France in {mois}.", "nd": "no data",
           "d": "Two lines, by edition of the Commission's scoreboard ({n} editions, from {debut} to {fin}): France's "
                "transposition deficit of Single Market directives (blue, filled dots) and the EU average (grey, hollow "
                "dots), as a percentage of directives whose deadline has passed and which have not been transposed. "
                "Dashed line at {obj}%: target set by the European Council in {obj_an}. Vertical line between {r0} and "
                "{r1}: half-yearly editions, then annual. Values in %, France then EU average: {liste}. In the {comp} "
                "editions where both values exist, France is below the average in {sous}, equal to it in {egal} and "
                "above it in {dessus}."},
}


def _vals_tr(S: list, C: dict, O: dict) -> dict:
    """Valeurs mises en forme pour la figure, dans la langue courante."""
    L = TT[LANG]
    f1 = (lambda x: fr(x, 1)) if LANG == "fr" else (lambda x: "%.1f" % x)
    sep, et, pv = (" : ", " et ", " ; ") if LANG == "fr" else (": ", " and ", "; ")
    liste = pv.join("%s%s%s%s%s" % (mois_an(s, LANG), sep, f1(s["fr"]) if s["fr"] is not None else L["nd"], et, f1(s["ue"]))
                    for s in S)
    manque = (L["manque"].format(mois=lg.enumere([mois_an(s, LANG) for s in C["manquantes"]], LANG))
              if C["manquantes"] else "")
    mil = (lambda n: fr(n)) if LANG == "fr" else (lambda n: "{:,}".format(n))
    return {"debut": mois_an(S[0], LANG), "fin": mois_an(S[-1], LANG), "n": C["n"], "an0": S[0]["an"], "an1": S[-1]["an"],
            "obj": ("%g" % O["pct"]).replace(".", "," if LANG == "fr" else "."), "obj_an": O["an"],
            "r0": mois_an(C["rythme"][0], LANG), "r1": mois_an(C["rythme"][1], LANG), "liste": liste,
            "comp": C["comp"], "sous": C["sous"], "egal": C["egal"], "dessus": C["dessus"],
            "dir0": mil(C["dir0"]), "dir0_an": C["dir0_an"], "dir1": mil(C["dir1"]), "dir1_an": C["dir1_an"],
            "manque": manque}


def _pc(v: float) -> str:
    return fr(v, 1) + " %" if LANG == "fr" else "%.1f%%" % v


def _boite(x: float, y: float, s: str, taille: float, ancre: str = "start", gras: bool = False) -> tuple:
    l = _larg(s, taille, gras)
    g = x if ancre == "start" else (x - l if ancre == "end" else x - l / 2)
    return (g, y - 0.75 * taille, g + l, y + 0.25 * taille)


def _mord(b: tuple, segs: list, pts: list, marge: float = 1.5) -> bool:
    """La boîte (approchée, large) d'un texte touche-t-elle un segment des tracés ou un point (cx, cy, r) ?"""
    x1, y1, x2, y2 = b[0] - marge, b[1] - marge, b[2] + marge, b[3] + marge
    if any(math.hypot(cx - min(max(cx, x1), x2), cy - min(max(cy, y1), y2)) < r for cx, cy, r in pts):
        return True
    for ax, ay, bx, by in segs:
        n = max(2, int(math.hypot(bx - ax, by - ay)))
        if any(x1 <= ax + (bx - ax) * i / n <= x2 and y1 <= ay + (by - ay) * i / n <= y2 for i in range(n + 1)):
            return True
    return False


def _series_tr(e: list, S: list, X, Y, rf: float, ru: float, ep_f: float, ep_u: float) -> tuple[list, list]:
    """Lignes puis points : Union (toutes les éditions), France par tronçons sans trou. Rend (segments, points)."""
    pl = lambda xy, c, ep: '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (  # noqa: E731
        " ".join("%.1f,%.1f" % p for p in xy), c, ep)
    xy_u = [(X(_an_decimal(s)), Y(s["ue"])) for s in S]
    runs, cur = [], []
    for s in S:
        if s["fr"] is None:
            runs, cur = (runs + [cur] if cur else runs), []
        else:
            cur.append((X(_an_decimal(s)), Y(s["fr"])))
    runs += [cur] if cur else []
    e.append(pl(xy_u, GRIS, ep_u))
    for r in runs:
        if len(r) > 1:
            e.append(pl(r, BLEU, ep_f))
    for x, y in xy_u:
        e.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="#ffffff" stroke="%s" stroke-width="1.3"/>' % (x, y, ru, GRIS))
    for r in runs:
        for x, y in r:
            e.append('<circle cx="%.1f" cy="%.1f" r="%s" fill="%s"/>' % (x, y, rf, BLEU))
    segs = [p + q for p, q in zip(xy_u, xy_u[1:])] + [p + q for r in runs for p, q in zip(r, r[1:])]
    pts = [(x, y, ru + 0.7) for x, y in xy_u] + [(x, y, rf) for r in runs for x, y in r]
    return segs, pts


def _graduation(v: float, avec_pct: bool = True) -> str:
    s = ("%g" % v).replace(".", "," if LANG == "fr" else ".")
    return s + ((" %" if LANG == "fr" else "%") if avec_pct else "")


def _verifier_libelles(nom: str, libelles: list, segs: list, pts: list) -> None:
    for b, s in libelles:
        if _mord(b, segs, pts):
            raise Arret("figure %s : le libellé « %s » mord une courbe ou un point" % (nom, s))


def _pied_tr(V: dict) -> list:
    L = TT[LANG]
    return [(L["src"].format(**V), INK2, "pied-source"), (L["note"].format(**V), INK2, "pied-note"),
            (LICENCES[LANG], MUTED, "pied-licence")]


def fig_transposition(S: list, C: dict, O: dict) -> str:
    """Version détaillée (720 de large)."""
    L, V = TT[LANG], _vals_tr(S, C, O)
    x0, x1, a0, a1 = 46, 586, float(S[0]["an"]), float(S[-1]["an"] + 1)
    X = lambda a: x0 + (x1 - x0) * (a - a0) / (a1 - a0)  # noqa: E731
    titre = pf.coupe(L["t"], 92)
    e = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d 0" role="img" font-variant-numeric="tabular-nums" '
         'aria-labelledby="et-t et-d" font-family="%s">' % (W, FONT),
         '<title id="et-t">%s</title><desc id="et-d">%s</desc>' % (esc(L["t"]), esc(L["d"].format(**V))),
         '<rect width="%d" height="0" fill="#ffffff"/>' % W]
    for k, l in enumerate(titre):
        e.append(txt(0, 18 + 18 * k, l, 14, INK, weight="600"))
    y = 18 + 18 * (len(titre) - 1)
    for l in pf.coupe(L["s"].format(**V), 104):
        y += 16
        e.append(txt(0, y, l, 12, INK2))
    # légende des deux séries : trait et point de chaque courbe
    y_leg, xl = y + 24, x0
    for nom, coul, plein, ep in ((L["france"], BLEU, True, 2), (L["ue"], GRIS, False, 1.5)):
        e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="%s"/>' % (xl, y_leg - 4, xl + 22, y_leg - 4, coul, ep))
        e.append('<circle cx="%d" cy="%.1f" r="3.2" fill="%s"%s/>' % (xl + 11, y_leg - 4, coul if plein else "#ffffff",
                                                                     "" if plein else ' stroke="%s" stroke-width="1.3"' % GRIS))
        e.append(txt(xl + 28, y_leg, nom, 11, INK))
        xl += 28 + _larg(nom, 11) + 24
    vmax = max([s["ue"] for s in S] + [s["fr"] for s in S if s["fr"] is not None])
    top = math.ceil((vmax + 0.35) * 2) / 2  # place libre en haut pour le libellé du rythme
    yt, k = y_leg + 16, 120
    Y = lambda v: yt + (top - v) * k  # noqa: E731
    y0 = Y(0)
    for i in range(int(top * 2) + 1):
        v = i / 2
        if v not in (0, O["pct"]):
            e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (x0, Y(v), x1, Y(v), GRID))
        e.append(txt(x0 - 6, Y(v) + 4, _graduation(v), pf.POLICE_MIN, MUTED, "end"))
    e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (x0, y0, x1, y0, GRIS_CLAIR))
    for a in range(int(a0), int(a1) + 1):
        e.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s"/>' % (X(a), y0, X(a), y0 + 4, GRIS_CLAIR))
    for a in range(int(a0), int(a1), 2):
        e.append(txt(X(a + 0.5), y0 + 17, str(a), pf.POLICE_MIN, MUTED, "middle"))
    libelles = []
    # filet du rythme : entre la dernière édition semestrielle et la première annuelle, libellé au-dessus, deux lignes
    xr = X((_an_decimal(C["rythme"][0]) + _an_decimal(C["rythme"][1])) / 2)
    for i, l in enumerate(L["rythme"]):
        e.append(txt(xr, yt + 11 + 13 * i, l, 11, MUTED, "middle"))
        libelles.append((_boite(xr, yt + 11 + 13 * i, l, 11, "middle"), l))
    e.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s"/>' % (xr, yt + 31, xr, y0, GRIS_CLAIR))
    # objectif : filet en tirets sur toute la largeur, libellé au bout, centré sur le filet
    yo = Y(O["pct"])
    e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="1.2" stroke-dasharray="5 4"/>'
             % (x0, yo, x1, yo, INK2))
    # coupé pour que l'année reste avec « en » / « in » : « objectif fixé par / le Conseil européen / en 2007 : 1 % »
    lob = pf.coupe(L["obj"].format(**V), 19 if LANG == "fr" else 17)
    for i, l in enumerate(lob):
        e.append(txt(x1 + 7, yo + 5 + 13 * i, l, 11, INK2))
        libelles.append((_boite(x1 + 7, yo + 5 + 13 * i, l, 11), l))
    haut_obj, bas_obj = yo + 5 - 0.75 * 11 - 5, yo + 5 + 13 * (len(lob) - 1) + 0.25 * 11 + 5
    segs, pts = _series_tr(e, S, X, Y, 3, 3.2, 2, 1.5)
    # valeurs de la dernière édition, au bout des lignes : à droite du point, hors du bloc de l'objectif, sans se mordre
    der = S[-1]
    xd, places = X(_an_decimal(der)) + 8, []
    for s, coul, gras, yv in ((L["france"] + " " + _pc(der["fr"]), BLEU, "600", Y(der["fr"])),
                              (L["ue_court"] + " " + _pc(der["ue"]), MUTED, None, Y(der["ue"]))):
        dessus = yv <= yo
        yb = min(yv + 4, haut_obj - 0.25 * 12) if dessus else max(yv + 4, bas_obj + 0.75 * 12)
        while any(abs(yb - p) < 14 for p in places):
            yb += -14 if dessus else 14
        places.append(yb)
        e.append(txt(xd, yb, s, 12, coul, "start", gras))
        libelles.append((_boite(xd, yb, s, 12, "start", bool(gras)), s))
    _verifier_libelles("europe-transposition" + ("" if LANG == "fr" else "-en"), libelles, segs, pts)
    return pf.pied(e, y0 + 26, W, _pied_tr(V), GRID)


def fig_transposition_m(S: list, C: dict, O: dict) -> str:
    """Version téléphone (300 de large, police jamais sous 13,5) : objectif nommé dans la légende (son libellé ne tient
    pas au bout du filet sur 300), valeurs de la dernière édition à droite du point, en gras dans la couleur de la série."""
    L, V = TT[LANG], _vals_tr(S, C, O)
    fs = pf.POLICE_M
    x0, x1, a0, a1 = 30, 250, float(S[0]["an"]), float(S[-1]["an"] + 1)
    X = lambda a: x0 + (x1 - x0) * (a - a0) / (a1 - a0)  # noqa: E731
    e, y = pf.tete_mobile("etm", L["t"], L["d"].format(**V), INK, FONT, 30)
    y -= 6
    for l in pf.coupe(L["s"].format(**V), 36):
        y += 18
        e.append('<text x="0" y="%d" font-size="%s" fill="%s">%s</text>' % (y, fs, INK2, esc(l)))
    y += 26
    xl = 0
    for nom, coul, plein, ep in ((L["france"], BLEU, True, 2), (L["ue"], GRIS, False, 1.5)):
        e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="%s"/>' % (xl, y - 4.5, xl + 20, y - 4.5, coul, ep))
        e.append('<circle cx="%d" cy="%.1f" r="3" fill="%s"%s/>' % (xl + 10, y - 4.5, coul if plein else "#ffffff",
                                                                   "" if plein else ' stroke="%s" stroke-width="1.3"' % GRIS))
        e.append('<text x="%d" y="%d" font-size="%s" fill="%s">%s</text>' % (xl + 26, y, fs, INK, esc(nom)))
        xl = 98
    y += 22
    e.append('<line x1="0" y1="%.1f" x2="20" y2="%.1f" stroke="%s" stroke-width="1.2" stroke-dasharray="5 4"/>' % (y - 4.5, y - 4.5, INK2))
    lob = pf.coupe(L["obj"].format(**V), 32)
    for i, l in enumerate(lob):
        e.append('<text x="26" y="%d" font-size="%s" fill="%s">%s</text>' % (y + 17 * i, fs, INK2, esc(l)))
    y += 17 * (len(lob) - 1)
    vmax = max([s["ue"] for s in S] + [s["fr"] for s in S if s["fr"] is not None])
    top = math.ceil((vmax + 0.35) * 2) / 2
    yt, k = y + 16, 95
    Y = lambda v: yt + (top - v) * k  # noqa: E731
    y0 = Y(0)
    for i in range(int(top * 2) + 1):
        v = i / 2
        if v not in (0, O["pct"]):
            e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (x0, Y(v), x1, Y(v), GRID))
        e.append('<text x="%d" y="%.1f" font-size="%s" fill="%s" text-anchor="end">%s</text>'
                 % (x0 - 5, Y(v) + 5, fs, MUTED, esc(_graduation(v, i == int(top * 2)))))
    e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (x0, y0, x1, y0, GRIS_CLAIR))
    for a in range(int(a0), int(a1) + 1):
        e.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s"/>' % (X(a), y0, X(a), y0 + 3, GRIS_CLAIR))
    for a in range(int(a0), int(a1), 4):
        e.append('<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="middle">%d</text>' % (X(a + 0.5), y0 + 19, fs, MUTED, a))
    libelles = []
    xr = X((_an_decimal(C["rythme"][0]) + _an_decimal(C["rythme"][1])) / 2)
    for i, l in enumerate(L["rythme"]):
        e.append('<text x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="middle">%s</text>' % (xr, yt + 13 + 17 * i, fs, MUTED, esc(l)))
        libelles.append((_boite(xr, yt + 13 + 17 * i, l, fs, "middle"), l))
    e.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s"/>' % (xr, yt + 37, xr, y0, GRIS_CLAIR))
    yo = Y(O["pct"])
    e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="1.2" stroke-dasharray="5 4"/>' % (x0, yo, x1, yo, INK2))
    segs, pts = _series_tr(e, S, X, Y, 2.4, 2.6, 1.8, 1.3)
    der = S[-1]
    xd, places = X(_an_decimal(der)) + 6, []
    for v, coul in ((der["fr"], BLEU), (der["ue"], MUTED)):
        yb = Y(v) + 5
        while any(abs(yb - p) < 17 for p in places):
            yb -= 17
        places.append(yb)
        e.append('<text x="%.1f" y="%.1f" font-size="%s" fill="%s" font-weight="600">%s</text>' % (xd, yb, fs, coul, esc(_pc(v))))
        libelles.append((_boite(xd, yb, _pc(v), fs, "start", True), _pc(v)))
    _verifier_libelles("europe-transposition" + ("" if LANG == "fr" else "-en") + "-m", libelles, segs, pts)
    blocs = _pied_tr(V)
    blocs[-1] = (LICENCES[LANG].split(" · ")[0] + " · stephane-lalut.com", MUTED, "pied-licence")  # l'URL longue ne se coupe pas a 300
    return pf.pied_mobile(e, y0 + 30, blocs, GRID)


# ------------------------------------------------------------------ affichage
TUE16 = (RECH / "sondes" / "europe" / "tfue" / "tue_art16.xhtml", "9a2b31eca99ed0cbd3948a331d2351cfa3022576eb88df85281c04a7fdf842c0",
         "Une minorité de blocage doit inclure au moins quatre membres du Conseil")


def citation_tue16() -> str:
    """TUE, art. 16, § 4 (XHTML de Cellar, empreinte vérifiée) : la phrase citée par la page, mot pour mot."""
    import hashlib
    b = TUE16[0].read_bytes()
    if hashlib.sha256(b).hexdigest() != TUE16[1]:
        raise Arret("U2 : empreinte du TUE, art. 16, changée")
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", b.decode("utf-8"))))
    if TUE16[2] not in t:
        raise Arret("U2 : citation du TUE, art. 16, § 4, introuvable")
    return TUE16[2]


# Texte anglais officiel du TFUE et du TUE (même JO C 202, expression anglaise de Cellar, téléchargée le 06/10/2026).
EN_DIR = RECH / "sondes" / "europe" / "tfue" / "en"
EN_SHA = {"2": "b53b68d7e26334a6a9f57cfee091334d8982acf30acd312371a62c1e872d4900",
          "3": "2a579b28498f2f4520f374c3aba5dc8a8aee4b04bc1c34451f358bf2ff9d5faf",
          "4": "56392afb9746318b086731d8bb1ec51ce88939b2dbdf6f41839b72a2e9fba440",
          "5": "1a52a53bbe83d2f2075f46cf4729e4582d569d58ba67d14c74728bc0d361a576",
          "6": "c26a6161fd8c60d02b12cc190643ac5da233f453591569f2ecf60f34338cade3",
          "tue16": "4fc20ceebf6057fd31bcda4d8df15c1564ff6a6b0c79ccc485ab7a77b719691a"}
TUE16_EN = "A blocking minority must include at least four Council members"


def paragraphes_en(art: str) -> list[str]:
    import hashlib
    b = (EN_DIR / ("art%s.xhtml" % art)).read_bytes()
    if hashlib.sha256(b).hexdigest() != EN_SHA[art]:
        raise Arret("U1 : empreinte du texte anglais, art. %s, changée" % art)
    x = b.decode("utf-8")
    return [ue1.normal(html.unescape(re.sub(r"<[^>]+>", "", p))) for p in re.findall(r'<p class="normal">(.*?)</p>', x, re.S)]


def typologie_en(typ: dict) -> dict:
    """Mêmes listes, même nombre de domaines, mêmes lettres que le texte français ; sinon arrêt."""
    out = {"listes": [], "paragraphes": {}}
    for l in typ["listes"]:
        ps = paragraphes_en(l["article"])
        debut = 0 if l["paragraphe"] is None else next(i for i, p in enumerate(ps) if p.startswith(l["paragraphe"] + ". "))
        items, i = [], debut + 1
        while i + 1 < len(ps) and re.fullmatch(r"\(?[a-z]\)", ps[i]):  # « (a) » en anglais, « a) » en français
            items.append(ps[i + 1])
            i += 2
        if len(items) != len(l["domaines"]):
            raise Arret("U1 : art. %s, %d domaines en anglais pour %d en français" % (l["article"], len(items), len(l["domaines"])))
        out["listes"].append(items)
    for k in typ["paragraphes"]:
        art, par = k.split(".")
        p = next((p for p in paragraphes_en(art) if p.startswith(par + ". ")), None)
        if not p:
            raise Arret("U1 : paragraphe %s absent du texte anglais" % k)
        out["paragraphes"][k] = p[len(par) + 2:].strip()
    t16 = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", (EN_DIR / "arttue16.xhtml").read_bytes().decode("utf-8"))))
    if TUE16_EN not in t16:
        raise Arret("U2 : citation anglaise du TUE, art. 16, introuvable")
    return out


def double_deficit() -> int:
    """Nombre d'États que la Commission range à double déficit élevé, lu dans son texte (la France doit y figurer)."""
    m = re.search(r"(\d+) Member States \(([^)]*)\) combine both a high transposition deficit", ue4.texte_page())
    if not m or "France" not in m.group(2):
        raise Arret("U5 : liste des États à double déficit illisible ou sans la France")
    return int(m.group(1))


def hausses_fr(t: str | None = None) -> tuple[int, float]:
    """Stabilisation du 19/11/2026. Deux nombres de la page lus dans le texte de la Commission (même édition que tr_date) :
    la hausse du déficit de transposition de la France sur l'édition précédente (« worrying rise »), et celle de sa durée
    moyenne de retard. La garde exige aussi ce que la page en dit : la citation « France and Hungary (N%) » mot pour mot,
    et la hausse française en tête des hausses que la Commission juge modérées, celle de la Hongrie seule au-dessus
    (« la deuxième hausse après celle de la Hongrie, la plus forte des hausses que la Commission juge modérées ; seule celle de la Hongrie est plus marquée »)."""
    t = ue4.texte_page() if t is None else t
    m = re.search(r"Some of them are even seeing a worrying rise: ([^.]*)\.", t)
    pct = [int(p) for e, p in re.findall(r"([^,:()]+?) \((\d+)%\)", m.group(1)) if "France" in e] if m else []
    if len(pct) != 1 or "France and Hungary (%d%%)" % pct[0] not in t:
        raise Arret("U5 bis : hausse « worrying rise » de la France illisible, ou citation « France and Hungary » changée")
    r = re.search(r"The increase stayed moderate: from [0-9.]+ months for [A-Z][a-z]+ to ([0-9.]+) months for France\. "
                  r"Only Hungary.s increase is sharper: [0-9.]+ months\.", t)
    if not r:
        raise Arret("U5 bis : hausse du retard moyen de la France illisible, ou plus en tête des hausses « moderate », "
                    "ou la Hongrie n'est plus seule au-dessus")
    return pct[0], float(r.group(1))


# ------------------------------------------------------------------ U10, U11 : population au Conseil (12/12/2026)
# Section « Selon quelle règle le Conseil décide-t-il ? » : la majorité qualifiée compte la population de chaque État
# (TUE, art. 16, § 4), fixée chaque année par le Conseil dans l'annexe III de son règlement intérieur. Source : décision
# (UE, Euratom) 2025/2427 du Conseil du 17/11/2025, applicable à partir du 1er janvier 2026 (CELEX 32025D2427), XHTML de
# Cellar FR et EN téléchargé le 12/12/2026 (URL et négociation de contenu : PROVENANCE.txt du dossier d'archive). Les 27
# populations, le total et le seuil sont LUS dans le fichier, jamais transcrits. Mise à jour annuelle : archiver la
# décision de l'année suivante après sa publication au JO, remplacer les quatre lignes de POP (fichiers, empreintes,
# numéro, date, date de lecture) ; registre data/sources_maj.json, entrée « conseil-population » (mode manuel).
POP_DIR = RECH / "sondes" / "europe" / "conseil_population"
POP = {"celex": "32025D2427", "numero": "2025/2427", "date": "2025-11-17", "lu_le": "2026-12-12",
       "fr": ("32025D2427_fra.xhtml", "58fb69e8e2dbd09b4999cf3b1ca5c3991a97f50e05120cbb5805b30dae6d514c",
              "http://publications.europa.eu/resource/cellar/13522885-cb32-11f0-8da2-01aa75ed71a1.0009.03/DOC_1"),
       "en": ("32025D2427_eng.xhtml", "bf770fa944b0a4e638311c6b845eaea0238b5c8f658f901f317b6d653f902569",
              "http://publications.europa.eu/resource/cellar/13522885-cb32-11f0-8da2-01aa75ed71a1.0006.03/DOC_1")}
# Libellés tels que le JO les imprime dans chaque langue (« l'Union » porte une apostrophe typographique : préfixes).
POP_LIB = {"fr": {"entete": "Pourcentage indicatif de la population de l", "total": "EU 27", "seuil": r"Seuil \((\d+) %\)",
                  "annuel": ("avec effet au 1 er janvier de chaque année", "Office statistique de l"),
                  "applicable": r"applicable à partir du 1 er janvier (\d{4})", "acte": "(UE, Euratom) 2025/2427"},
           "en": {"entete": "Indicative percentage of the population of the Union", "total": "EU-27", "seuil": r"Threshold \((\d+) %\)",
                  "annuel": ("with effect from 1 January each year", "Statistical Office of the European Union"),
                  "applicable": r"shall apply from 1 January (\d{4})", "acte": "(EU, Euratom) 2025/2427"}}
GROUPE = ("FR", "DE", "IT")  # les trois groupes de la figure : la France, puis avec l'Allemagne, puis avec l'Italie


def _cellule(c: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", c)).replace(" ", " ").replace(" ", " ").split())


def _entier_annexe(s: str, lang: str) -> int:
    """« 68 635 943 » (et « 293 905 933 » suivi du guillemet fermant de l'acte modificatif) ; rien d'autre."""
    m = re.fullmatch(r"(\d{1,3}(?: \d{3})*)\s*[»”’\"]?\.?", s)  # FR « », EN ’ (guillemet de l'acte modificatif)
    if not m:
        raise Arret("U10 : annexe III (%s) : nombre illisible « %s »" % (lang, s))
    return int(m.group(1).replace(" ", ""))


def lire_population(lang: str, b: bytes | None = None) -> dict:
    """Annexe III de la décision archivée (empreinte vérifiée) : {pop, pct, total, seuil, seuil_pct, annee}.
    Toute ligne inattendue, tout État absent ou en double, tout nombre illisible arrête : jamais de valeur par défaut."""
    f, sha, _ = POP[lang]
    if b is None:
        p = POP_DIR / f
        if not p.is_file():
            raise Arret("U10 : annexe III (%s) absente : %s" % (lang, p))
        b = p.read_bytes()
    if hashlib.sha256(b).hexdigest() != sha:
        raise Arret("U10 : empreinte de l'annexe III (%s) changée : %s" % (lang, f))
    x, L = b.decode("utf-8"), POP_LIB[lang]
    texte = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x))).replace(" ", " ")
    rows = [[_cellule(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
            for r in re.findall(r'<tr class="oj-table">(.*?)</tr>', x, re.S)]
    if not rows or any(len(r) != 3 for r in rows) or not rows[0][2].startswith(L["entete"]):
        raise Arret("U10 : annexe III (%s) : tableau illisible (%d lignes)" % (lang, len(rows)))
    noms = {v[0 if lang == "fr" else 1]: k for k, v in NOMS.items() if k != "UK"}
    pop, pct, total, seuil, seuil_pct = {}, {}, None, None, None
    for nom, n, pc in rows[1:]:
        s = re.fullmatch(L["seuil"], nom)
        if nom in noms and noms[nom] not in pop and re.fullmatch(r"\d+,\d\d", pc):
            pop[noms[nom]], pct[noms[nom]] = _entier_annexe(n, lang), float(pc.replace(",", "."))
        elif nom == L["total"] and not pc and total is None:
            total = _entier_annexe(n, lang)
        elif s and not pc and seuil is None:
            seuil, seuil_pct = _entier_annexe(n, lang), int(s.group(1))
        else:
            raise Arret("U10 : annexe III (%s) : ligne inattendue ou en double « %s | %s | %s »" % (lang, nom, n, pc))
    if set(pop) != set(noms.values()) or total is None or seuil is None:
        raise Arret("U10 : annexe III (%s) : %d États sur %d, total %s, seuil %s" % (lang, len(pop), len(noms), total, seuil))
    if not all(a in texte for a in L["annuel"]):
        raise Arret("U10 : considérant 3 (révision annuelle d'après l'Office statistique de l'Union) introuvable (%s)" % lang)
    a = re.search(L["applicable"], texte)
    if not a or L["acte"] not in texte or (date_fr if lang == "fr" else date_en)(POP["date"]) not in texte:
        raise Arret("U10 : identité de l'acte, date du %s ou date d'application introuvable (%s)" % (POP["date"], lang))
    return {"pop": pop, "pct": pct, "total": total, "seuil": seuil, "seuil_pct": seuil_pct, "annee": int(a.group(1))}


def controler_population(Pfr: dict, Pen: dict) -> None:
    """U10 : somme des 27 = total imprimé ; part calculée à 0,005 point du pourcentage indicatif ; seuil = 65 % du total à
    l'unité ; l'anglais donne exactement les mêmes nombres (contrôle des deux expressions de l'acte, l'une par l'autre)."""
    for lang, P in (("fr", Pfr), ("en", Pen)):
        s = sum(P["pop"].values())
        if s != P["total"]:
            raise Arret("U10 : somme des 27 populations (%s) %d, total imprimé %d" % (lang, s, P["total"]))
        for c, n in sorted(P["pop"].items()):
            if abs(100 * n / P["total"] - P["pct"][c]) > 0.005 + 1e-9:
                raise Arret("U10 : part calculée de %s (%s) %.4f %%, pourcentage indicatif imprimé %.2f %%"
                            % (NOMS[c][0], lang, 100 * n / P["total"], P["pct"][c]))
        if abs(P["seuil"] - P["seuil_pct"] * P["total"] / 100) >= 1:
            raise Arret("U10 : seuil imprimé (%s) %d, %d %% du total %d" % (lang, P["seuil"], P["seuil_pct"], P["total"]))
    diff = [k for k in ("pop", "pct", "total", "seuil", "seuil_pct", "annee") if Pfr[k] != Pen[k]]
    if diff:
        raise Arret("U10 : l'anglais ne donne pas les mêmes nombres que le français (%s)" % ", ".join(diff))


def regles_traite() -> dict:
    """Règles de la majorité qualifiée lues dans le TUE, art. 16, § 4, FR et EN : phrases citées par la page, retrouvées
    dans le texte archivé par U6 (cit_16_4), citation_tue16 et typologie_en (TUE16, TUE16_EN) dans le même passage."""
    nombre = lambda mot, lang: next((n for n in range(1, 17) if lg.lettres(n, lang) == mot), None)  # noqa: E731
    out = {}
    for lang, cit, bloc, rq, rb in (
            ("fr", CITS["cit_16_4"][1], TUE16[2],
             r"au moins (\d+) % des membres du Conseil, comprenant au moins (\w+) d.entre eux .* au moins (\d+) % de la population",
             r"au moins (\w+) membres du Conseil"),
            ("en", CITS["cit_16_4"][2], TUE16_EN,
             r"at least (\d+) % of the members of the Council, comprising at least (\w+) of them .* at least (\d+) % of the population",
             r"at least (\w+) Council members")):
        m, b = re.search(rq, cit), re.search(rb, bloc)
        if not m or not b or nombre(m.group(2), lang) is None or nombre(b.group(1), lang) is None:
            raise Arret("U11 : règles du TUE, art. 16, § 4 (%s) illisibles" % lang)
        out[lang] = {"membres_pct": int(m.group(1)), "membres_min": nombre(m.group(2), lang), "pop_pct": int(m.group(3)),
                     "bloc_min": nombre(b.group(1), lang)}
    # TFUE, art. 238, § 2 (citation cit_238_2, relue par U6) : part des membres quand le Conseil ne statue pas sur
    # proposition de la Commission (note de la figure « europe-blocage »).
    for lang, cit, rx in (("fr", CITS["cit_238_2"][1], r"au moins (\d+)\s*% des membres du Conseil, représentant"),
                          ("en", CITS["cit_238_2"][2], r"at least (\d+)\s*% of the members of the Council, representing")):
        m = re.search(rx, cit)
        if not m:
            raise Arret("U11 : TFUE, art. 238, § 2 (%s) : part des membres illisible" % lang)
        out[lang]["sp_pct"] = int(m.group(1))
    if out["fr"] != out["en"]:
        raise Arret("U11 : TUE, art. 16, § 4 : le français et l'anglais ne donnent pas les mêmes règles (%s)" % out)
    return out["fr"]


# Verdict publié de chaque ligne de la figure « europe-blocage » (et de MONTRE_POP), dans l'ordre des lignes : la France ;
# + l'Allemagne ; + l'Italie ; + l'État le moins peuplé des autres ; la France et les trois États les moins peuplés.
# « non » : ni assez de population ni assez d'États ; « etats » : population suffisante, trop peu d'États ;
# « population » : assez d'États, population insuffisante ; « bloque ». Un verdict calculé différent arrête (U11).
ATTENDUS_BLOCAGE = ("non", "non", "etats", "bloque", "population")
VERDICT_CSV = {"bloque": "bloque", "non": "ne_bloque_pas", "etats": "ne_bloque_pas_trop_peu_d_etats",
               "population": "ne_bloque_pas_population_insuffisante"}


def verdict_blocage(pop: int, n: int, total: int, seuil: int, bloc_min: int, bloc_nombre: int) -> str:
    """Verdict d'un groupe de n États qui ne votent pas pour, réunissant pop habitants (hypothèse : tous les États
    participent, les autres votent pour). Calcul en NOMBRES ENTIERS d'habitants, jamais en pourcentages : le oui garde
    total − pop habitants et doit en réunir au moins le seuil imprimé dans l'annexe III ; le groupe bloque donc par la
    population s'il réunit STRICTEMENT plus de total − seuil habitants (452 162 974 − 293 905 933 = 158 257 041 en 2026),
    à condition de compter au moins bloc_min États (TUE, art. 16, § 4) ; il bloque par le nombre s'il compte au moins
    bloc_nombre États, quelle que soit sa population. Rend « bloque », « etats », « population » ou « non »."""
    if n >= bloc_nombre:
        return "bloque"
    par_population = pop > total - seuil
    if par_population:
        return "bloque" if n >= bloc_min else "etats"
    return "population" if n >= bloc_min else "non"


def essais_blocage(total: int, seuil: int, bloc_min: int, bloc_nombre: int, f=None) -> list[str]:
    """U11, essais sur données FICTIVES (groupes inventés, total et seuil de l'annexe) : la règle doit rendre, pour
    chacun, le verdict prévu, sinon arrêt. Ils sont le témoin de verdict_blocage : chaque règle fautive (« ≥ » au lieu de
    « > », règle des quatre États ou des treize États oubliée, seuil décalé d'un habitant, nombre décalé d'un État) est
    arrêtée par l'un d'eux (mutations de autotest_pop)."""
    f = verdict_blocage if f is None else f
    marge, bm, bn = total - seuil, bloc_min, bloc_nombre
    petit, grand = 500_000, 70_000_000  # habitants, fictifs
    essais = [("%s petits pays" % lg.lettres(bm, "fr"), bm * petit, bm, "population"),
              ("%s grands" % lg.lettres(bm - 1, "fr"), (bm - 1) * grand, bm - 1, "etats"),
              ("%s dont %s grands" % (lg.lettres(bm, "fr"), lg.lettres(bm - 1, "fr")), (bm - 1) * grand + petit, bm, "bloque"),
              ("%s États qui ne votent pas pour, quelle que soit leur population" % lg.lettres(bn, "fr"), bn * petit, bn, "bloque"),
              ("%s petits États" % lg.lettres(bn - 1, "fr"), (bn - 1) * petit, bn - 1, "population"),
              ("population égale au seuil : %s habitants hors du oui" % format(marge, ",").replace(",", " "), marge, bm, "population"),
              ("un habitant de plus : %s hors du oui" % format(marge + 1, ",").replace(",", " "), marge + 1, bm, "bloque")]
    if not (bn - 1) * petit < marge < (bm - 1) * grand:
        raise Arret("U11 : essais fictifs mal construits pour ces totaux (petits et grands pays à revoir)")
    out = []
    for nom, pop, n, attendu in essais:
        v = f(pop, n, total, seuil, bm, bn)
        if v != attendu:
            raise Arret("U11 : essai fictif « %s » : verdict %s, attendu %s" % (nom, v, attendu))
        out.append("%s -> %s" % (nom, "bloque" if v == "bloque" else "ne bloque pas (%s)" % v))
    return out


def calculer_population(P: dict, R: dict) -> dict:
    """U11 : parts et verdicts des cinq lignes de la figure, minorité de blocage par le nombre, et chaque qualificatif de
    la prose. Un « sous » ou un « au-dessus » se juge sur la valeur exacte ET sur la valeur affichée (deux décimales) ; le
    verdict d'une ligne, en nombres entiers d'habitants (verdict_blocage), doit être celui que la page publie
    (ATTENDUS_BLOCAGE) ; la règle passe d'abord les essais fictifs (essais_blocage)."""
    tot = P["total"]
    part = lambda codes: 100 * sum(P["pop"][c] for c in codes) / tot  # noqa: E731
    sous = lambda v, s: v < s and round(v, 2) < s  # noqa: E731
    dessus = lambda v, s: v > s and round(v, 2) > s  # noqa: E731
    if P["seuil_pct"] != R["pop_pct"]:
        raise Arret("U11 : seuil de l'annexe III (%d %%) différent du TUE, art. 16, § 4 (%d %%)" % (P["seuil_pct"], R["pop_pct"]))
    sb = 100 - P["seuil_pct"]  # minorité de blocage : plus de 35 % de la population
    n = len(P["pop"])
    membres = max(R["membres_min"], math.ceil(R["membres_pct"] * n / 100))  # quinze, et 55 % de 27 = 14,85
    bloc_nombre = n - membres + 1
    v = {"fr": part(["FR"]), "de": part(["DE"]), "it": part(["IT"]), "frde": part(["FR", "DE"]), "frdeit": part(GROUPE)}
    autres = sorted((c for c in P["pop"] if c not in GROUPE), key=lambda c: (P["pop"][c], c))
    petits = sorted((c for c in P["pop"] if c != "FR"), key=lambda c: (P["pop"][c], c))[:3]
    if not sous(v["fr"], sb):
        raise Arret("U11 : la France seule n'est plus sous %d %% (%.2f %%)" % (sb, v["fr"]))
    if not sous(v["frde"], sb):
        raise Arret("U11 : France et Allemagne ne sont plus sous %d %% (%.2f %%)" % (sb, v["frde"]))
    if not dessus(v["frdeit"], sb):
        raise Arret("U11 : France, Allemagne et Italie ne dépassent plus %d %% (%.2f %%)" % (sb, v["frdeit"]))
    if not len(GROUPE) < R["bloc_min"]:
        raise Arret("U11 : trois États suffisent à une minorité de blocage (TUE : au moins %d) : « un quatrième État » "
                    "serait faux" % R["bloc_min"])
    v4 = part(list(GROUPE) + autres[:1])
    if not dessus(v4, sb):
        raise Arret("U11 : avec le moins peuplé des autres États (%s), France, Allemagne et Italie ne dépassent plus %d %%"
                    % (NOMS[autres[0]][0], sb))
    v3p = part(["FR"] + petits)
    if not sous(v3p, sb):
        raise Arret("U11 : la France et les trois États les moins peuplés (%s) dépassent %d %%" % (", ".join(petits), sb))
    manque = round(sb - round(v["fr"], 2), 2)  # sur la part affichée : « 35 − 15,18 = 19,82 » se vérifie à la lecture
    # Les cinq lignes de la figure : verdict calculé en habitants, comparé au verdict publié ligne par ligne.
    essais = essais_blocage(tot, P["seuil"], R["bloc_min"], bloc_nombre)
    lignes = []
    for k, codes in enumerate((["FR"], ["FR", "DE"], list(GROUPE), list(GROUPE) + autres[:1], ["FR"] + petits)):
        pop = sum(P["pop"][c] for c in codes)
        lignes.append({"etats": codes, "cumul": k < 4, "population": pop, "n": len(codes), "part": 100 * pop / tot,
                       "verdict": verdict_blocage(pop, len(codes), tot, P["seuil"], R["bloc_min"], bloc_nombre)})
    for k, (l, att) in enumerate(zip(lignes, ATTENDUS_BLOCAGE), 1):
        if l["verdict"] != att:
            raise Arret("U11 : verdict de la ligne %d (%s, %d États, %d habitants) : %s calculé, %s publié"
                        % (k, "+".join(l["etats"]), l["n"], l["population"], l["verdict"], att))
    return dict(v, seuil_blocage=sb, membres_qmv=membres, bloc_nombre=bloc_nombre, bloc_min=R["bloc_min"], manque=manque,
                avec_plus_petit=v4, plus_petit=autres[0], france_trois_petits=v3p, trois_petits=petits,
                marge=tot - P["seuil"], sp_pct=R["sp_pct"], lignes=lignes, essais=essais)


def autotest_pop(b_fr: bytes, Pfr: dict, Pen: dict, R: dict) -> list[str]:
    """Mutations des gardes U10 et U11 : chacune doit arrêter SA garde (début du message vérifié)."""
    out = []

    def doit_arreter(nom, f, attendu):
        try:
            f()
        except Arret as x:
            if not str(x).startswith(attendu):
                raise Arret("mutation %s : arrêtée par une autre garde (%s)" % (nom, x))
            out.append("%s -> %s" % (nom, attendu))
            return
        raise Arret("mutation %s : « %s » n'a pas mordu, contrôle ABSENT" % (nom, attendu))

    m = copy.deepcopy(Pfr)
    m["pop"]["FR"] = sum(n for c, n in m["pop"].items() if c != "FR")  # la moitié de l'Union
    m["total"] = sum(m["pop"].values())
    doit_arreter("population de la France gonflée au-delà de 35 %", lambda: calculer_population(m, R), "U11 : la France seule")
    alt = b_fr.replace("68 635 943".encode("utf-8"), "68 635 944".encode("utf-8"), 1)
    if alt == b_fr:
        raise Arret("autotest : la population de la France ne se lit plus dans l'archive (mutation sans effet)")
    doit_arreter("empreinte du fichier altérée (France + 1 habitant)", lambda: lire_population("fr", alt), "U10 : empreinte")
    m = copy.deepcopy(Pfr)
    m["pop"]["DE"] += 1
    doit_arreter("Allemagne + 1 habitant (somme des 27 différente du total)", lambda: controler_population(m, Pen), "U10 : somme")
    m = copy.deepcopy(Pfr)
    m["pct"]["IT"] = round(m["pct"]["IT"] + 0.01, 2)
    doit_arreter("pourcentage indicatif de l'Italie + 0,01", lambda: controler_population(m, Pen), "U10 : part")
    m = copy.deepcopy(Pen)
    m["pop"]["MT"] += 1000
    m["total"] += 1000
    m["seuil"] = round(m["seuil_pct"] * m["total"] / 100)
    doit_arreter("anglais : Malte + 1 000 et total + 1 000 (cohérent en soi)", lambda: controler_population(Pfr, m), "U10 : l'anglais")
    m = copy.deepcopy(Pfr)
    m["pop"]["DE"], m["pop"]["ES"] = m["pop"]["DE"] + m["pop"]["ES"], 0  # total inchangé
    doit_arreter("France et Allemagne au-delà de 35 % (Espagne versée à l'Allemagne)", lambda: calculer_population(m, R),
                 "U11 : France et Allemagne")
    doit_arreter("traité : trois États suffiraient à bloquer", lambda: calculer_population(Pfr, dict(R, bloc_min=3)),
                 "U11 : trois États")
    # Verdicts des cinq lignes (figure « europe-blocage ») : un verdict calculé qui n'est plus celui publié arrête.
    doit_arreter("traité : cinq États requis (la ligne « + Malte » ne bloquerait plus)",
                 lambda: calculer_population(Pfr, dict(R, bloc_min=5)), "U11 : verdict de la ligne 4")
    m = copy.deepcopy(Pfr)
    m["seuil"] = m["total"] - (m["pop"]["FR"] + m["pop"]["DE"]) + 1  # en habitants : France + Allemagne > total − seuil
    doit_arreter("seuil de l'annexe relevé en habitants : France et Allemagne au-delà de total − seuil",
                 lambda: calculer_population(m, R), "U11 : verdict de la ligne 2")
    # Essais fictifs : chaque règle fautive doit être arrêtée par l'un d'eux (témoin de verdict_blocage).
    C = calculer_population(Pfr, R)
    fautives = (("« ≥ » au lieu de « > » (population égale au seuil comptée comme bloquante)",
                 lambda p, n, t, s, bm, bn: verdict_blocage(p + 1, n, t, s, bm, bn)),
                ("règle des quatre États oubliée", lambda p, n, t, s, bm, bn: verdict_blocage(p, n, t, s, 1, bn)),
                ("règle des treize États oubliée", lambda p, n, t, s, bm, bn: verdict_blocage(p, n, t, s, bm, 10 ** 6)),
                ("seuil décalé d'un habitant (plus de total − seuil + 1)",
                 lambda p, n, t, s, bm, bn: verdict_blocage(p - 1, n, t, s, bm, bn)),
                ("nombre décalé d'un État (douze suffiraient)", lambda p, n, t, s, bm, bn: verdict_blocage(p, n, t, s, bm, bn - 1)))
    for nom, f in fautives:
        doit_arreter("règle fautive : " + nom, lambda f=f: essais_blocage(Pfr["total"], Pfr["seuil"], C["bloc_min"],
                                                                         C["bloc_nombre"], f), "U11 : essai fictif")
    return out


def tokens_population(A: dict, E: dict, P: dict, C: dict) -> None:
    """Jetons de la section : FR à virgule décimale (milliers en espace fine insécable), EN à point (milliers en virgule)."""
    for d, lang in ((A, "fr"), (E, "en")):
        f2 = (lambda x: fr(x, 2)) if lang == "fr" else (lambda x: "%.2f" % x)
        d["pop_annee"] = str(P["annee"])
        d["pop_fr"], d["pop_de"], d["pop_it"] = f2(C["fr"]), f2(C["de"]), f2(C["it"])
        d["pop_frde"], d["pop_frdeit"], d["pop_manque"] = f2(C["frde"]), f2(C["frdeit"]), f2(C["manque"])
        d["pop_seuil_blocage"], d["pop_seuil"] = str(C["seuil_blocage"]), str(P["seuil_pct"])
        d["pop_n_etats_bloc"], d["pop_n_etats_bloc_l"] = str(C["bloc_nombre"]), lg.lettres(C["bloc_nombre"], lang)
        d["pop_total"] = fr(P["total"]) if lang == "fr" else "{:,}".format(P["total"])
        d["pop_decision"] = ("décision (UE, Euratom) %s du Conseil" % POP["numero"] if lang == "fr"
                             else "Council Decision (EU, Euratom) %s" % POP["numero"])
        # Figure « europe-blocage » à cinq lignes (12/12/2026) : quatrième ligne et coalition des trois moins peuplés ;
        # seuil en habitants (total − seuil de l'annexe) sur lequel se calculent les verdicts.
        i = 0 if lang == "fr" else 1
        fe = fr if lang == "fr" else (lambda x: "{:,}".format(x))
        d["pop_avec_plus_petit"], d["pop_plus_petit"] = f2(C["avec_plus_petit"]), NOMS[C["plus_petit"]][i]
        d["pop_fr_petits"], d["pop_petits"] = f2(C["france_trois_petits"]), ", ".join(NOMS[c][i] for c in C["trois_petits"])
        d["pop_marge"], d["pop_seuil_hab"] = fe(C["marge"]), fe(P["seuil"])
        d["pop_bloc_min_l"] = lg.lettres(C["bloc_min"], lang)


# ------------------------------------------------------------------ U12, U13 : série du déficit de transposition (12/12/2026)
# Section « transposition » : le déficit de la France et la moyenne de l'Union, édition par édition du tableau d'affichage
# de la Commission (24 éditions, référence du 11/05/2009 au 30/11/2025). Aucun fichier de série n'est publié (la page de
# téléchargement ne porte que des listes de directives) : les valeurs sont TRANSCRITES des éditions archivées (PDF, fiches
# France, pages archivées par l'archive web de l'Union, rapport Power BI pour 2025), puis CONTRÔLÉES : chaque valeur
# « dernière édition » rapprochée du « last report » de l'édition suivante quand elle existe (relecture _R2 du 12/12/2026,
# LOTS\europe-1212\SOURCES\RELECTURE_R2.md, section 3). Fichier archivé dans sondes/europe/transposition_serie/
# (SHA256SUMS.txt, PROVENANCE.txt) avec les conclusions du Conseil européen de mars 2007, où l'objectif de 1 % est RELU.
# Série figée : une édition nouvelle s'ajoute au fichier (empreinte remplacée ici), et la dernière ligne doit alors
# redonner ue4.FR (U12). Seul le déficit de transposition est publié en série : les colonnes conformité et retard moyen
# du fichier, incomplètes avant 2014 (et une incohérence de la Commission sur le retard de 2018-2019), ne servent qu'à
# la garde de la dernière édition.
TR_DIR = RECH / "sondes" / "europe" / "transposition_serie"
TR_SERIE = ("SERIE_TRANSPOSITION_FR_UE.csv", "687a7c7bf89bbaf49bcaade5c05bcc0e8bc76c5f2fbeed42048426a1be4efbed")
TR_COLONNES = ["edition", "date_reference", "rythme", "fr_deficit_transposition_pct", "ue_deficit_transposition_pct",
               "fr_deficit_conformite_pct", "ue_deficit_conformite_pct", "fr_retard_moyen_mois", "ue_retard_moyen_mois",
               "directives_en_vigueur", "source_fr", "source_ue", "note"]
# Conclusions de la présidence, Conseil européen de Bruxelles des 8 et 9 mars 2007 (7224/1/07 REV 1), point 9.
TR_CE2007 = {"fr": ("CE_2007-03_conclusions_ST-7224-2007-REV-1_fr.pdf",
                    "13b841fc81016ca8a54be658615662aa4bddd0b091fda7f655a5ff4ccfef8a24",
                    r"atteindre progressivement un objectif de (\d+) % d.ici (\d{4})", r"les 8 et 9 mars (\d{4})"),
             "en": ("CE_2007-03_conclusions_ST-7224-2007-REV-1_en.pdf",
                    "a7b1a75aa518dcbcdc301ac2f371bdc3cb0a085174557d482847e6a250f2283d",
                    r"progressively to (\d+) % by (\d{4})", r"Brussels, 8/9 March (\d{4})")}
TR_JOUR_INCONNU = 15  # « 2011-11 » (tableau n° 24, introuvable) : jour inconnu, placé au milieu du mois (< 1 px à l'échelle)
# U14 : page « Transposition of Single Market directives » du tableau d'affichage, édition de l'échéance du 30/11/2025,
# relevée en ligne le 12/12/2026 (texte de la page ; copie à l'identique de LOTS\europe-1212\SOURCES\transposition\,
# PROVENANCE.txt du dossier d'archive). Elle donne la date limite des notifications prises en compte par l'édition.
TR_PAGE = ("page_transposition_en_ligne_2026-12-12.txt", "5ae5477fcb7c8bf1a48a7b6bf668c1c82759e9cbaec8108c1d33c3dc24b79388")
TR_NOTIF_RX = (r"considers all transposition notifications made by (\d{1,2}) ([A-Z][a-z]+) (\d{4}) for directives with a "
               r"transposition deadline on or before (\d{1,2}) ([A-Z][a-z]+) (\d{4})")


def _dixiemes(v: float) -> int:
    """Valeurs publiées à une décimale : toute comparaison se fait en dixièmes entiers, jamais sur des flottants."""
    return int(round(v * 10))


def _an_decimal(s: dict) -> float:
    import datetime
    d = datetime.date(s["an"], s["mois"], s["jour"] or TR_JOUR_INCONNU)
    debut, fin = datetime.date(s["an"], 1, 1), datetime.date(s["an"] + 1, 1, 1)
    return s["an"] + (d - debut).days / (fin - debut).days


def mois_an(s: dict, lang: str) -> str:
    return "%s %d" % ((MOIS_FR if lang == "fr" else MOIS_EN)[s["mois"]], s["an"])


def lire_serie(b: bytes | None = None) -> list[dict]:
    """U12 : série archivée (empreinte vérifiée). Toute colonne inattendue, toute valeur illisible, toute date hors d'ordre,
    toute valeur de la France manquante sans le motif « non obtenu » arrête : jamais de valeur par défaut."""
    f, sha = TR_SERIE
    if b is None:
        p = TR_DIR / f
        if not p.is_file():
            raise Arret("U12 : série de la transposition absente : %s" % p)
        b = p.read_bytes()
    if hashlib.sha256(b).hexdigest() != sha:
        raise Arret("U12 : empreinte de la série de la transposition changée : %s" % f)
    # Grammaire du fichier (archivé tel quel, sans guillemets) : le séparateur est un « ; » collé à ses deux voisins ; les
    # « ; » des textes libres (sources, notes) sont tous entourés d'espaces (« UE-27 ; perimetre »). Une ligne qui ne
    # donne pas exactement 13 champs selon cette règle arrête (ci-dessous) : aucune coupe devinée.
    rows = [re.split(r"(?<! );(?! )", l) for l in b.decode("utf-8").splitlines() if l.strip()]
    if not rows or rows[0] != TR_COLONNES:
        raise Arret("U12 : colonnes de la série inattendues : %s" % (rows[0] if rows else "fichier vide"))

    def val(s: str, motif: str, quoi: str):
        if s == "":
            return None
        if not re.fullmatch(motif, s):
            raise Arret("U12 : valeur illisible « %s » (%s)" % (s, quoi))
        return float(s)

    S = []
    for r in rows[1:]:
        if len(r) != len(TR_COLONNES):
            raise Arret("U12 : ligne de %d champs au lieu de %d : %s" % (len(r), len(TR_COLONNES), r[:2]))
        d = dict(zip(TR_COLONNES, r))
        m = re.fullmatch(r"(\d{4})-(\d{2})(?:-(\d{2}))?", d["date_reference"])
        if not m or d["rythme"] not in ("semestriel", "annuel") or not d["source_fr"] or not d["source_ue"]:
            raise Arret("U12 : date, rythme ou source manquant ou illisible (%s)" % d["edition"])
        q = d["date_reference"]
        s = {"edition": d["edition"], "date": q, "an": int(m.group(1)), "mois": int(m.group(2)),
             "jour": int(m.group(3)) if m.group(3) else None, "rythme": d["rythme"],
             "fr": val(d["fr_deficit_transposition_pct"], r"\d\.\d", "France, " + q),
             "ue": val(d["ue_deficit_transposition_pct"], r"\d\.\d", "Union, " + q),
             "fr_conf": val(d["fr_deficit_conformite_pct"], r"\d\.\d", "conformité France, " + q),
             "ue_conf": val(d["ue_deficit_conformite_pct"], r"\d\.\d", "conformité Union, " + q),
             "fr_mois": val(d["fr_retard_moyen_mois"], r"\d{1,2}\.\d", "retard France, " + q),
             "ue_mois": val(d["ue_retard_moyen_mois"], r"\d{1,2}\.\d", "retard Union, " + q),
             "directives": int(val(d["directives_en_vigueur"], r"\d{3,4}", "directives, " + q) or 0) or None,
             "source_fr": d["source_fr"], "source_ue": d["source_ue"], "note": d["note"]}
        if s["ue"] is None:
            raise Arret("U12 : moyenne de l'Union manquante (%s)" % q)
        absent = s["source_fr"].startswith("non obtenu")
        if (s["fr"] is None) != absent:
            raise Arret("U12 : valeur de la France %s (%s)" % ("manquante sans le motif « non obtenu »" if s["fr"] is None
                                                               else "présente alors que la source dit « non obtenu »", q))
        S.append(s)
    if len(S) < 3:
        raise Arret("U12 : série trop courte (%d éditions)" % len(S))
    ordre = [_an_decimal(s) for s in S]
    if any(b_ <= a for a, b_ in zip(ordre, ordre[1:])):
        raise Arret("U12 : dates de référence hors d'ordre ou en double")
    if len({mois_an(s, "fr") for s in S}) != len(S):
        raise Arret("U12 : deux éditions du même mois : le libellé « mois année » serait ambigu")
    return S


def controler_serie(S: list, tr: dict, hausse: int, texte: str) -> dict:
    """U12 : la dernière édition redonne EXACTEMENT les valeurs que le générateur publie déjà (test_u_e4, ue4.FR) ; la
    précédente est cohérente avec ce qu'en dit la Commission dans le même texte : hausse de la France (« worrying rise »,
    hausses_fr) et moyenne de l'Union (« up from 0.8% last year »).
    Tolérance de la hausse : les deux déficits sont publiés à une décimale, chacun vaut donc sa valeur à 0,05 point près ;
    la hausse publiée (un pourcentage entier, lui-même arrondi à 0,5 point près) doit tomber dans l'intervalle des hausses
    que permettent ces arrondis, (n − 0,05) / (p + 0,05) − 1 à (n + 0,05) / (p − 0,05) − 1. Un intervalle et non la
    valeur centrale : une valeur juste ne peut pas être rejetée par l'arrondi, et un dixième de plus ou de moins sur
    l'édition précédente sort de l'intervalle (mutations de l'autotest)."""
    der, prec = S[-1], S[-2]
    attendu = {"date": tr["date_arrete"], "fr": tr["deficit_transposition"][0], "ue": tr["deficit_transposition"][1],
               "fr_conf": tr["deficit_conformite"][0], "ue_conf": tr["deficit_conformite"][1],
               "fr_mois": tr["retard_moyen_mois"][0], "ue_mois": tr["retard_moyen_mois"][1]}
    ecarts = ["%s %s au lieu de %s" % (k, der[k], v) for k, v in attendu.items() if der[k] != v]
    if ecarts:
        raise Arret("U12 : dernière édition de la série différente des valeurs publiées (%s)" % "; ".join(ecarts))
    p, n = prec["fr"], der["fr"]
    if p is None or _dixiemes(p) <= 0:
        raise Arret("U12 : hausse de la France incalculable (édition précédente %s)" % p)
    lo, hi = 100 * ((n - 0.05) / (p + 0.05) - 1), 100 * ((n + 0.05) / (p - 0.05) - 1)
    if not lo - 0.5 <= hausse <= hi + 0.5:
        raise Arret("U12 : hausse publiée par la Commission (%d %%) incompatible avec la série : de %.1f à %.1f %% "
                    "donnent %.1f à %.1f %%" % (hausse, p, n, lo, hi))
    if "up from %.1f%% last year" % prec["ue"] not in texte:
        raise Arret("U12 : moyenne de l'Union de l'édition précédente (%.1f %%) absente du texte de la Commission "
                    "(« up from …%% last year »)" % prec["ue"])
    return {"hausse_publiee": hausse, "hausse_centrale": round(100 * (n / p - 1), 1), "intervalle": (round(lo, 1), round(hi, 1))}


def hausses_edition(S: list, tr: dict) -> dict:
    """U12 bis : hausse du déficit de transposition d'une édition à l'autre, en points de pourcentage, sur les valeurs
    publiées (dixièmes entiers) : France tr_def − tr_prec, Union tr_def_ue − tr_prec_ue (dernière édition = valeurs
    publiées, garde U12). La page dit que le retard de la France a augmenté, et plus que la moyenne : hausse de la France
    positive et STRICTEMENT supérieure à celle de l'Union, sinon arrêt."""
    hfr = _dixiemes(tr["deficit_transposition"][0]) - _dixiemes(S[-2]["fr"])
    hue = _dixiemes(tr["deficit_transposition"][1]) - _dixiemes(S[-2]["ue"])
    if not 0 < hfr or not hfr > hue:
        raise Arret("U12 bis : la France ne monte plus plus que la moyenne de l'Union d'une édition à l'autre "
                    "(France %+.1f, Union %+.1f point)" % (hfr / 10, hue / 10))
    return {"fr": hfr / 10, "ue": hue / 10}


PHRASE_AVANCE = "La France perd son avance sur la moyenne européenne"
PHRASE_REJOINT = "La France rejoint donc une moyenne qui s'est elle-même dégradée"


def avance_perdue(S: list) -> dict:
    """U13 bis, branche (a) de U13 ter : « La France perd son avance sur la moyenne européenne » (intertitre). Sur les
    valeurs publiées (dixièmes entiers) : la France STRICTEMENT sous la moyenne de l'Union à l'édition précédente
    (l'avance), à égalité ou au-dessus à la dernière (l'avance perdue) ; sinon arrêt. Écart initial (tr_ecart_prec) :
    moyenne − France à l'édition précédente, donc strictement positif quand la garde tient."""
    t, prec, der = _dixiemes, S[-2], S[-1]
    if prec["fr"] is None or der["fr"] is None or not t(prec["fr"]) < t(prec["ue"]) or not t(der["fr"]) >= t(der["ue"]):
        raise Arret("U13 bis : la phrase « %s » tombe : édition précédente, France %s contre %s ; dernière, France %s "
                    "contre %s (il faut France < moyenne, puis France >= moyenne)"
                    % (PHRASE_AVANCE, prec["fr"], prec["ue"], der["fr"], der["ue"]))
    return {"ecart_prec": (t(prec["ue"]) - t(prec["fr"])) / 10}


def rejoint_moyenne(S: list) -> None:
    """U13 ter (b) : « rejoint » dans « La France rejoint donc une moyenne… ». Sur les valeurs publiées (dixièmes
    entiers) de la dernière édition : égalité EXACTE de la France et de la moyenne de l'Union. Au-dessus, « perd son
    avance » resterait vrai (U13 bis) mais il faudrait « dépasse » ; en dessous, les deux tombent. L'avance de l'édition
    précédente, que suppose « donc », est la garde U13 bis : les deux se vérifient séparément."""
    t, der = _dixiemes, S[-1]
    if der["fr"] is None or t(der["fr"]) != t(der["ue"]):
        raise Arret("U13 ter (b) : « rejoint » tombe, et avec lui la phrase « %s » : dernière édition, France %s contre "
                    "%s (il faut l'égalité exacte des taux publiés ; au-dessus, il faudrait « dépasse »)"
                    % (PHRASE_REJOINT, der["fr"], der["ue"]))


def moyenne_degradee(S: list) -> dict:
    """U13 ter (c) : « une moyenne qui s'est elle-même dégradée ». Sur les valeurs publiées (dixièmes entiers) : la
    moyenne de l'Union monte STRICTEMENT de l'édition précédente à la dernière (un déficit de transposition plus élevé
    est une dégradation) ; sinon arrêt. Indépendante de la position de la France."""
    t, prec, der = _dixiemes, S[-2], S[-1]
    if not t(der["ue"]) > t(prec["ue"]):
        raise Arret("U13 ter (c) : « s'est elle-même dégradée » tombe, et avec lui la phrase « %s » : moyenne de "
                    "l'Union %s à l'édition précédente, %s à la dernière (il faut une hausse stricte)"
                    % (PHRASE_REJOINT, prec["ue"], der["ue"]))
    return {"ue_prec": prec["ue"], "ue_der": der["ue"]}


def _date_page_en(j: str, mois: str, a: str) -> str:
    """« 5 », « December », « 2025 » -> « 2025-12-05 » ; mois inconnu ou date impossible : arrêt."""
    import datetime
    try:
        return datetime.date(int(a), MOIS_EN.index(mois), int(j)).isoformat()
    except ValueError:
        raise Arret("U14 : date illisible dans la page de la Commission : « %s %s %s »" % (j, mois, a)) from None


def lire_notification(texte: str, tr: dict) -> dict:
    """U14, lecture : la phrase de la Commission, une seule fois ; ses deux dates, la date limite des notifications et
    l'échéance des directives prises en compte. L'échéance doit être celle de l'édition publiée (tr_date) ; la date des
    notifications doit lui être postérieure (la page du site dit « quelques jours après l'échéance »)."""
    m = re.findall(TR_NOTIF_RX, re.sub(r"\s+", " ", texte))  # \s couvre l'espace insécable (str Unicode)
    if len(m) != 1:
        raise Arret("U14 : phrase « considers all transposition notifications made by ... on or before ... » %s dans la "
                    "page de la Commission" % ("absente" if not m else "présente %d fois" % len(m)))
    notif, ech = _date_page_en(*m[0][:3]), _date_page_en(*m[0][3:])
    if ech != tr["date_arrete"]:
        raise Arret("U14 : échéance de la page de la Commission (%s) différente de tr_date (%s) : la date des "
                    "notifications ne serait pas celle de l'édition publiée" % (ech, tr["date_arrete"]))
    if not notif > ech:
        raise Arret("U14 : date limite des notifications (%s) non postérieure à l'échéance (%s)" % (notif, ech))
    return {"notif": notif, "echeance": ech}


def notification(tr: dict, b: bytes | None = None) -> dict:
    """U14 : page de la Commission archivée (empreinte vérifiée, sinon arrêt), puis lire_notification."""
    f, sha = TR_PAGE
    if b is None:
        p = TR_DIR / f
        if not p.is_file():
            raise Arret("U14 : page de la Commission absente : %s" % p)
        b = p.read_bytes()
    if hashlib.sha256(b).hexdigest() != sha:
        raise Arret("U14 : empreinte de la page de la Commission changée : %s" % f)
    return lire_notification(b.decode("utf-8"), tr)


def objectif_ce2007(b: dict | None = None) -> dict:
    """U13 : objectif de déficit de transposition RELU dans les conclusions archivées du Conseil européen de mars 2007,
    FR et EN (empreintes vérifiées) ; les deux langues donnent le même objectif, la même échéance, la même année, et
    l'objectif est celui que la Commission applique (test_u_e4, ue4.OBJECTIF)."""
    import fitz
    out = {}
    for lang, (f, sha, rx, rdate) in TR_CE2007.items():
        x = (b or {}).get(lang)
        if x is None:
            p = TR_DIR / f
            if not p.is_file():
                raise Arret("U13 : conclusions du Conseil européen de mars 2007 (%s) absentes : %s" % (lang, p))
            x = p.read_bytes()
        if hashlib.sha256(x).hexdigest() != sha:
            raise Arret("U13 : empreinte des conclusions du Conseil européen de mars 2007 (%s) changée" % lang)
        t = re.sub(r"\s+", " ", " ".join(pg.get_text() for pg in fitz.open(stream=x, filetype="pdf")))
        m, d = re.search(rx, t), re.search(rdate, t)
        if not m or not d:
            raise Arret("U13 : objectif ou date introuvable dans les conclusions de mars 2007 (%s)" % lang)
        out[lang] = {"pct": float(m.group(1)), "echeance": int(m.group(2)), "an": int(d.group(1))}
    if out["fr"] != out["en"] or out["fr"]["pct"] != ue4.OBJECTIF:
        raise Arret("U13 : objectif de 2007 différent entre les langues ou de celui de la Commission (%s ; %s)"
                    % (out, ue4.OBJECTIF))
    return out["fr"]


def calculer_serie(S: list, objectif: float) -> dict:
    """U13 : décomptes de la série et chaque qualificatif de la prose et de la figure. Comparaisons sur les valeurs
    publiées (dixièmes entiers) : « sous », « égale », « au-dessus » se lisent sur les nombres que le lecteur voit."""
    t = _dixiemes
    comp = [s for s in S if s["fr"] is not None]
    sous = [s for s in comp if t(s["fr"]) < t(s["ue"])]
    egal = [s for s in comp if t(s["fr"]) == t(s["ue"])]
    dessus = [s for s in comp if t(s["fr"]) > t(s["ue"])]
    der = S[-1]
    if der["fr"] is None:
        raise Arret("U13 : dernière édition sans valeur pour la France")
    # gardes de prose, dans l'ordre où une mutation doit les faire mordre (autotest)
    if not 2 * len(sous) > len(comp):
        raise Arret("U13 : la France n'est plus sous la moyenne dans plus de la moitié des éditions comparées (%d sur %d)"
                    % (len(sous), len(comp)))
    if not t(der["fr"]) >= t(der["ue"]):
        raise Arret("U13 : la dernière édition n'atteint plus la moyenne (%.1f contre %.1f)" % (der["fr"], der["ue"]))
    if t(der["fr"]) != t(der["ue"]):
        raise Arret("U13 : la dernière édition n'est plus à égalité avec la moyenne (%.1f contre %.1f)" % (der["fr"], der["ue"]))
    if not t(der["fr"]) > t(objectif):
        raise Arret("U13 : la France n'est plus au-dessus de l'objectif de %s %% à la dernière édition (%.1f)"
                    % (fr(objectif), der["fr"]))
    avant = [s for s in comp[:-1] if t(s["fr"]) >= t(s["ue"])]
    if not avant:
        raise Arret("U13 : aucune édition antérieure où la France atteint la moyenne : « pour la première fois depuis » "
                    "serait faux")
    dern = avant[-1]
    entre = [s for s in comp if _an_decimal(dern) < _an_decimal(s) < _an_decimal(der)]
    if not entre or any(t(s["fr"]) >= t(s["ue"]) for s in entre):
        raise Arret("U13 : la dernière édition n'est pas la première à atteindre la moyenne depuis %s" % mois_an(dern, "fr"))
    # minimum et maximum : « son année » suppose une seule édition
    mn, mx = min(t(s["fr"]) for s in comp), max(t(s["fr"]) for s in comp)
    s_mn, s_mx = [s for s in comp if t(s["fr"]) == mn], [s for s in comp if t(s["fr"]) == mx]
    if len(s_mn) != 1 or len(s_mx) != 1:
        raise Arret("U13 : minimum ou maximum de la France atteint à plusieurs éditions (%d, %d) : « son année » serait ambiguë"
                    % (len(s_mn), len(s_mx)))
    # rythme : semestriel, puis annuel, un seul changement (filet vertical de la figure)
    ry = [s["rythme"] for s in S]
    k = ry.index("annuel") if "annuel" in ry else 0
    if k == 0 or set(ry[:k]) != {"semestriel"} or set(ry[k:]) != {"annuel"}:
        raise Arret("U13 : rythme des éditions : pas une suite semestrielle puis annuelle (%s)" % ", ".join(ry))
    # note de la figure : « environ 1 500 en 2011, environ 1 000 depuis 2016 » (centaines arrondies)
    cent = lambda n: int(math.floor(n / 100 + 0.5)) * 100  # noqa: E731
    dirs = [s for s in S if s["directives"]]
    j = len(dirs) - 1
    while j > 0 and cent(dirs[j - 1]["directives"]) == cent(dirs[-1]["directives"]):
        j -= 1
    if not dirs or len(dirs) - j < 3 or cent(dirs[0]["directives"]) == cent(dirs[-1]["directives"]) \
            or any(not s["directives"] for s in S if _an_decimal(s) >= _an_decimal(dirs[j])):
        raise Arret("U13 : nombre de directives suivies : « environ … depuis … » ne se lit plus dans la série")
    return {"n": len(S), "comp": len(comp), "sous": len(sous), "egal": len(egal), "dessus": len(dessus),
            "min": mn / 10, "min_an": s_mn[0]["an"], "max": mx / 10, "max_an": s_mx[0]["an"],
            "sup1": sum(1 for s in comp if t(s["fr"]) > t(objectif)), "dern_egal": dern, "entre": len(entre),
            "manquantes": [s for s in S if s["fr"] is None], "rythme": (S[k - 1], S[k]),
            "dir0": cent(dirs[0]["directives"]), "dir0_an": dirs[0]["an"],
            "dir1": cent(dirs[-1]["directives"]), "dir1_an": dirs[j]["an"]}


def autotest_serie(b: bytes, S: list, tr: dict, hausse: int, texte: str, b_ce: dict, b_page: bytes) -> list[str]:
    """Mutations des gardes U12, U12 bis, U13, U13 bis, U13 ter et U14 : chacune doit arrêter SA garde (début du
    message vérifié) ; pour U13 ter, les branches qui doivent tenir sont vérifiées aussi."""
    out = []

    def doit_arreter(nom, f, attendu):
        try:
            f()
        except Arret as x:
            if not str(x).startswith(attendu):
                raise Arret("mutation %s : arrêtée par une autre garde (%s)" % (nom, x))
            out.append("%s -> %s" % (nom, attendu))
            return
        raise Arret("mutation %s : « %s » n'a pas mordu, contrôle ABSENT" % (nom, attendu))

    alt = b.replace(b"2025-11-30;annuel;1.1;1.1", b"2025-11-30;annuel;1.2;1.1", 1)
    if alt == b:
        raise Arret("autotest : la ligne de 2025 ne se lit plus dans l'archive (mutation sans effet)")
    doit_arreter("série : France 2025 à 1,2 dans le fichier (empreinte)", lambda: lire_serie(alt), "U12 : empreinte")
    m = copy.deepcopy(S)
    m[-1]["fr"] = 1.2
    doit_arreter("série : France 2025 à 1,2 au lieu de 1,1", lambda: controler_serie(m, tr, hausse, texte),
                 "U12 : dernière édition")
    m = copy.deepcopy(S)
    m[-2]["fr"] = round(m[-2]["fr"] - 0.1, 1)
    doit_arreter("série : France 2024 diminuée d'un dixième (hausse publiée démentie)",
                 lambda: controler_serie(m, tr, hausse, texte), "U12 : hausse")
    m = copy.deepcopy(S)
    m[-2]["fr"] = round(m[-2]["fr"] + 0.1, 1)
    doit_arreter("série : France 2024 augmentée d'un dixième", lambda: controler_serie(m, tr, hausse, texte), "U12 : hausse")
    m = copy.deepcopy(S)
    m[-2]["ue"] = round(m[-2]["ue"] - 0.1, 1)
    doit_arreter("série : Union 2024 diminuée d'un dixième", lambda: controler_serie(m, tr, hausse, texte), "U12 : moyenne")
    m = copy.deepcopy(S)
    h = hausses_edition(S, tr)
    m[-2]["ue"] = round(tr["deficit_transposition"][1] - h["fr"], 1)  # l'Union monte autant que la France
    doit_arreter("série : Union 2024 à %s (même hausse que la France, %s point)" % (fr(m[-2]["ue"], 1), fr(h["fr"], 1)),
                 lambda: hausses_edition(m, tr), "U12 bis : la France ne monte plus")
    # U13 bis : « perd son avance ». Les deux branches : pas d'avance à l'édition précédente, avance gardée à la
    # dernière.
    m = copy.deepcopy(S)
    m[-2]["fr"] = m[-2]["ue"]
    doit_arreter("série : France déjà à la moyenne en 2024 (%s)" % fr(m[-2]["fr"], 1), lambda: avance_perdue(m),
                 "U13 bis : la phrase")
    m = copy.deepcopy(S)
    m[-1]["fr"] = round(m[-1]["ue"] - 0.1, 1)
    doit_arreter("série : France 2025 encore sous la moyenne (avance gardée)", lambda: avance_perdue(m), "U13 bis : la phrase")
    # U13 ter : trois formulations, trois conditions, vérifiées SÉPARÉMENT. Chaque mutation dit ce qui doit tomber ET ce
    # qui doit tenir : une garde qui tomberait avec sa voisine ne serait pas séparée.
    gardes_13 = (("(a) « perd son avance »", avance_perdue, "U13 bis : la phrase"),
                 ("(b) « rejoint »", rejoint_moyenne, "U13 ter (b) : « rejoint » tombe"),
                 ("(c) « s'est elle-même dégradée »", moyenne_degradee, "U13 ter (c) : « s'est elle-même dégradée » tombe"))

    def mutation_13(nom, m, tombent):
        tiennent = [g for g in gardes_13 if g[0][:3] not in tombent]
        for g_nom, f, _ in tiennent:
            try:
                f(m)
            except Arret as x:
                raise Arret("mutation %s : %s devait tenir, elle tombe avec sa voisine (%s)" % (nom, g_nom, x))
        reste = " ; %s tien%s" % (", ".join(g[0][:3] for g in tiennent), "nent" if len(tiennent) > 1 else "t")
        for g_nom, f, attendu in gardes_13:
            if g_nom[:3] in tombent:
                doit_arreter("%s : %s%s" % (nom, g_nom, reste), lambda: f(m), attendu)
    # Valeurs tirées de la série (moyenne de la dernière édition ± un dixième), pour rester des mutations voulues quand une
    # édition s'ajoute ; au 12/12/2026 : France 2025 à 1,2, Union 2024 à 1,1, France 2025 à 1,0.
    an_d, an_p = S[-1]["an"], S[-2]["an"]
    m = copy.deepcopy(S)
    m[-1]["fr"] = round(S[-1]["ue"] + 0.1, 1)
    mutation_13("série : France %d à %s (au-dessus de la moyenne)" % (an_d, fr(m[-1]["fr"], 1)), m, ("(b)",))
    m = copy.deepcopy(S)
    m[-2]["ue"] = S[-1]["ue"]
    mutation_13("série : Union %d à %s (la moyenne ne monte plus)" % (an_p, fr(m[-2]["ue"], 1)), m, ("(c)",))
    m = copy.deepcopy(S)
    m[-1]["fr"] = round(S[-1]["ue"] - 0.1, 1)
    mutation_13("série : France %d à %s (sous la moyenne)" % (an_d, fr(m[-1]["fr"], 1)), m, ("(a)", "(b)"))
    # U14 : page de la Commission altérée (empreinte), échéance différente de tr_date, phrase absente
    alt = b_page.replace(b"made by 5 December 2025", b"made by 6 December 2025", 1)
    if alt == b_page:
        raise Arret("autotest : la phrase des notifications ne se lit plus dans la page archivée (mutation sans effet)")
    doit_arreter("page de la Commission : notifications au 6 décembre (empreinte)", lambda: notification(tr, alt),
                 "U14 : empreinte")
    t_page = b_page.decode("utf-8")
    doit_arreter("page de la Commission : échéance différente de tr_date",
                 lambda: lire_notification(t_page, dict(tr, date_arrete="2024-11-30")), "U14 : échéance")
    doit_arreter("page de la Commission : phrase des notifications retirée",
                 lambda: lire_notification(t_page.replace("considers all transposition", "considers transposition"), tr),
                 "U14 : phrase")
    m = copy.deepcopy(S)
    for s in [s for s in m if s["fr"] is not None and _dixiemes(s["fr"]) < _dixiemes(s["ue"])][:6]:
        s["fr"] = round(s["ue"] + 0.1, 1)
    doit_arreter("série : six éditions passées au-dessus de la moyenne", lambda: calculer_serie(m, 1.0),
                 "U13 : la France n'est plus sous la moyenne")
    m = copy.deepcopy(S)
    m[-1]["fr"] = round(m[-1]["ue"] - 0.1, 1)
    doit_arreter("série : France 2025 sous la moyenne", lambda: calculer_serie(m, 1.0), "U13 : la dernière édition n'atteint")
    m = copy.deepcopy(S)
    m[-1]["ue"] = round(m[-1]["fr"] - 0.1, 1)
    doit_arreter("série : France 2025 au-dessus de la moyenne", lambda: calculer_serie(m, 1.0), "U13 : la dernière édition n'est plus à égalité")
    m = copy.deepcopy(S)
    m[-1]["fr"] = m[-1]["ue"] = 1.0
    doit_arreter("série : France et Union 2025 à 1,0", lambda: calculer_serie(m, 1.0), "U13 : la France n'est plus au-dessus de l'objectif")
    m = copy.deepcopy(S)
    for s in m[:-1]:
        if s["fr"] is not None and _dixiemes(s["fr"]) >= _dixiemes(s["ue"]):
            s["fr"] = round(s["ue"] - 0.1, 1)
    doit_arreter("série : aucune édition antérieure à la moyenne", lambda: calculer_serie(m, 1.0), "U13 : aucune édition antérieure")
    m = copy.deepcopy(S)
    i17 = next(i for i, s in enumerate(m) if s["an"] == 2017)
    m[i17]["fr"] = min(s["fr"] for s in m if s["fr"] is not None)
    doit_arreter("série : minimum de la France atteint deux fois", lambda: calculer_serie(m, 1.0), "U13 : minimum ou maximum")
    m = copy.deepcopy(S)
    m[i17]["rythme"] = "semestriel"
    doit_arreter("série : édition annuelle de 2017 marquée semestrielle", lambda: calculer_serie(m, 1.0), "U13 : rythme")
    # « environ 1 000 depuis 2016 » : l'année est calculée (une valeur altérée au milieu du palier la déplace, la phrase
    # reste vraie) ; la garde exige un palier final d'au moins trois éditions : 1 150 en 2024 le réduit à une seule.
    m = copy.deepcopy(S)
    m[-2]["directives"] = 1150
    doit_arreter("série : 1 150 directives en 2024 (plus de palier final)", lambda: calculer_serie(m, 1.0),
                 "U13 : nombre de directives")
    alt = dict(b_ce, fr=b_ce["fr"][:-200] + b_ce["fr"][-200:].replace(b"0", b"1", 1))
    if alt["fr"] == b_ce["fr"]:
        raise Arret("autotest : mutation des conclusions de 2007 sans effet")
    doit_arreter("conclusions de mars 2007 altérées (empreinte)", lambda: objectif_ce2007(alt), "U13 : empreinte des conclusions")
    # garde des libellés de la figure : un libellé posé sur une courbe, puis sur un point, doit arrêter ; un libellé à
    # l'écart, non (sinon la garde rejetterait tout, ou rien)
    doit_arreter("figure : libellé posé sur une courbe", lambda: _verifier_libelles(
        "témoin", [((0, 0, 40, 10), "x")], [(20, -5, 22, 15)], []), "figure témoin : le libellé")
    doit_arreter("figure : libellé posé sur un point", lambda: _verifier_libelles(
        "témoin", [((0, 0, 40, 10), "x")], [], [(42, 5, 3)]), "figure témoin : le libellé")
    _verifier_libelles("témoin", [((0, 0, 40, 10), "x")], [(0, 20, 40, 30)], [(50, 5, 3)])
    return out


def _lettres_tr(n: int, lang: str) -> str:
    """Variante en lettres des décomptes de la série, pour la prose (« dix-sept éditions sur vingt-trois ») :
    langue_generee.lettres s'arrête à seize (règle typographique des nombres isolés) ; au-delà, jusqu'à trente, la
    variante est demandée pour la prose. Au-delà de trente : chiffres."""
    if n <= 16:
        return lg.lettres(n, lang)
    fr_ = ["dix-sept", "dix-huit", "dix-neuf", "vingt", "vingt et un", "vingt-deux", "vingt-trois", "vingt-quatre",
           "vingt-cinq", "vingt-six", "vingt-sept", "vingt-huit", "vingt-neuf", "trente"]
    en_ = ["seventeen", "eighteen", "nineteen", "twenty", "twenty-one", "twenty-two", "twenty-three", "twenty-four",
           "twenty-five", "twenty-six", "twenty-seven", "twenty-eight", "twenty-nine", "thirty"]
    return (fr_ if lang == "fr" else en_)[n - 17] if n <= 30 else lg.nombre(n, 0, lang)


def tokens_serie(A: dict, E: dict, S: list, C: dict, H: dict, AP: dict, N: dict) -> None:
    """Jetons tr_s_* (série), tr_prec* (édition précédente), tr_hausse_pts* (hausse d'une édition à l'autre, en points,
    hausses_edition, U12 bis), tr_ecart_prec (avance de la France à l'édition précédente, moyenne − France, U13 bis) et
    son accord de « point » (tr_ecart_prec_pt, langue_generee.point : singulier sous 2 en français, pluriel sauf 1 en
    anglais), tr_notif (date limite des notifications prises en compte par la dernière édition, U14) : FR à virgule,
    EN à point ; décomptes en chiffres et variante en lettres (_l) pour la prose."""
    for d, lang in ((A, "fr"), (E, "en")):
        f1 = (lambda x: fr(x, 1)) if lang == "fr" else (lambda x: "%.1f" % x)
        for k in ("n", "comp", "sous", "egal", "dessus", "sup1"):
            d["tr_s_" + k], d["tr_s_%s_l" % k] = str(C[k]), _lettres_tr(C[k], lang)
        d["tr_s_debut"], d["tr_s_fin"] = mois_an(S[0], lang), mois_an(S[-1], lang)
        d["tr_s_min"], d["tr_s_min_an"] = f1(C["min"]), str(C["min_an"])
        d["tr_s_max"], d["tr_s_max_an"] = f1(C["max"]), str(C["max_an"])
        d["tr_s_dern_egal"] = mois_an(C["dern_egal"], lang)
        d["tr_prec"], d["tr_prec_ue"] = f1(S[-2]["fr"]), f1(S[-2]["ue"])
        d["tr_hausse_pts"], d["tr_hausse_pts_ue"] = f1(H["fr"]), f1(H["ue"])
        d["tr_ecart_prec"], d["tr_ecart_prec_pt"] = f1(AP["ecart_prec"]), lg.point(AP["ecart_prec"], 1, lang)
        d["tr_notif"] = (date_fr if lang == "fr" else date_en)(N["notif"])


def source_serie(s: dict, zone: str) -> str:
    """Source d'une valeur, autonome sur sa ligne : « même fiche / page / document » de la colonne Union est remplacé par
    la pièce de la colonne France qu'il désigne."""
    src = s["source_fr"] if zone == "fr" else s["source_ue"]
    if zone == "ue":
        piece = re.match(r"[^ ,;(]+", s["source_fr"]).group(0)
        src = re.sub(r"^meme (fiche|page|document)", piece, src)
    return "Commission européenne, tableau d'affichage, édition « %s » : %s" % (s["edition"], src)


def affichage(typ, B, V, tr) -> tuple[dict, dict]:
    ex, pa, ap = (typ["listes"][0], typ["listes"][1], typ["listes"][2])
    joindre = lambda L, et: ", ".join(L[:-1]) + " " + et + " " + L[-1]  # noqa: E731
    dom = lambda l: [d["domaine"].rstrip(";.") for d in l["domaines"]]  # noqa: E731
    deb, fin = RELEVE["debut"], RELEVE["fin"]
    A = {"exclusives": joindre(dom(ex), "et"), "n_exclusives": str(len(ex["domaines"])),
         "partagees": joindre(dom(pa), "et"), "n_partagees": str(len(pa["domaines"])),
         "appui": joindre(dom(ap), "et"), "n_appui": str(len(ap["domaines"])),
         "cit_2_1": typ["paragraphes"]["2.1"], "cit_2_2": typ["paragraphes"]["2.2"], "cit_2_5": typ["paragraphes"]["2.5"],
         "cit_4_3": typ["paragraphes"]["4.3"], "cit_3_2": typ["paragraphes"]["3.2"],
         "n_plo": str(len(B["plo"])), "n_plo_art": str(B["plo_art"]), "n_una": str(len(B["una"])), "n_una_art": str(B["una_art"]),
         "n_cond": str(len(B["cond"])), "n_temoin": str(B["temoin"]),
         "debut": date_fr(deb), "fin": date_fr(fin), "entrees": fr(RELEVE["entrees"]), "entrees_min": fr(RELEVE["entrees"] - RELEVE["doublons"]),
         "doublons": str(RELEVE["doublons"]), "fr_contre": CH_FR[V["fr_contre"]], "fr_abst": CH_FR[V["fr_abst"]],
         "fr_c": str(V["fr_contre"]), "fr_a": str(V["fr_abst"]), "fr_pour": fr(V["fr_pour"]),
         "de_c": str(TOUT["DE"][0]), "de_a": str(TOUT["DE"][1]), "nl_c": str(TOUT["NL"][0]), "pl_c": str(TOUT["PL"][0]),
         "hu_c": str(TOUT["HU"][0]), "it_c": str(TOUT["IT"][0]), "es_c": str(TOUT["ES"][0]), "uk_c": str(TOUT["UK"][0]),
         "qmv": fr(RELEVE["regles"]["Majorité qualifiée"]), "una": fr(RELEVE["regles"]["Unanimité"]),
         "releve": date_fr(RELEVE["date"]),
         "tr_date": date_fr(tr["date_arrete"]), "tr_def": fr(tr["deficit_transposition"][0], 1), "tr_def_ue": fr(tr["deficit_transposition"][1], 1),
         "tr_retard": str(tr["directives_en_retard"][0]), "tr_dues": fr(tr["directives_dues"]),
         "tr_conf": fr(tr["deficit_conformite"][0], 1), "tr_conf_ue": fr(tr["deficit_conformite"][1], 1),
         "tr_mois": fr(tr["retard_moyen_mois"][0], 1), "tr_mois_ue": fr(tr["retard_moyen_mois"][1], 1),
         "tr_inf": fr(tr["duree_infractions_mois"][0], 1), "tr_inf_ue": fr(tr["duree_infractions_mois"][1], 1),
         "tr_double": {9: "neuf", 8: "huit", 10: "dix", 7: "sept"}.get(double_deficit(), str(double_deficit())),
         "tr_hausse": str(hausses_fr()[0]), "tr_mois_hausse": fr(hausses_fr()[1], 1),
         "cit_tue16": citation_tue16(), "etats_identiques": str(V["etats_identiques"]), "etats_total": str(len(NOMS))}
    te_ = typologie_en(typ)
    dom_en = lambda L: [d.rstrip(";.") for d in L]  # noqa: E731
    jen = lambda L: ", ".join(L[:-1]) + (", and " if len(L) > 2 else " and ") + L[-1]  # noqa: E731  virgule de série (relecture du 12/12/2026)
    E = {"exclusives": jen(dom_en(te_["listes"][0])), "partagees": jen(dom_en(te_["listes"][1])), "appui": jen(dom_en(te_["listes"][2])),
         "cit_2_1": te_["paragraphes"]["2.1"], "cit_2_2": te_["paragraphes"]["2.2"], "cit_2_5": te_["paragraphes"]["2.5"],
         "cit_4_3": te_["paragraphes"]["4.3"], "cit_3_2": te_["paragraphes"]["3.2"],
         "n_exclusives": A["n_exclusives"], "n_partagees": A["n_partagees"], "n_appui": A["n_appui"],
         "n_plo": A["n_plo"], "n_plo_art": A["n_plo_art"], "n_una": A["n_una"], "n_una_art": A["n_una_art"], "n_cond": A["n_cond"],
         "n_temoin": A["n_temoin"], "debut": date_en(deb), "fin": date_en(fin), "entrees": "{:,}".format(RELEVE["entrees"]),
         "entrees_min": "{:,}".format(RELEVE["entrees"] - RELEVE["doublons"]), "doublons": A["doublons"],
         "fr_contre": CH_EN[V["fr_contre"]], "fr_abst": CH_EN[V["fr_abst"]], "fr_c": A["fr_c"], "fr_a": A["fr_a"],
         "fr_pour": "{:,}".format(V["fr_pour"]), "de_c": A["de_c"], "de_a": A["de_a"], "nl_c": A["nl_c"], "pl_c": A["pl_c"],
         "hu_c": A["hu_c"], "it_c": A["it_c"], "es_c": A["es_c"], "uk_c": A["uk_c"],
         "qmv": "{:,}".format(RELEVE["regles"]["Majorité qualifiée"]), "una": "{:,}".format(RELEVE["regles"]["Unanimité"]),
         "releve": date_en(RELEVE["date"]), "tr_date": date_en(tr["date_arrete"]),
         "tr_def": "%.1f" % tr["deficit_transposition"][0], "tr_def_ue": "%.1f" % tr["deficit_transposition"][1],
         "tr_retard": A["tr_retard"], "tr_dues": "{:,}".format(tr["directives_dues"]),
         "tr_conf": "%.1f" % tr["deficit_conformite"][0], "tr_conf_ue": "%.1f" % tr["deficit_conformite"][1],
         "tr_mois": "%.1f" % tr["retard_moyen_mois"][0], "tr_mois_ue": "%.1f" % tr["retard_moyen_mois"][1],
         "tr_inf": "%.1f" % tr["duree_infractions_mois"][0], "tr_inf_ue": "%.1f" % tr["duree_infractions_mois"][1],
         "tr_double": {9: "nine", 8: "eight", 10: "ten", 7: "seven"}.get(double_deficit(), str(double_deficit())),
         "tr_hausse": str(hausses_fr()[0]), "tr_mois_hausse": "%.1f" % hausses_fr()[1],
         "cit_tue16": TUE16_EN, "etats_identiques": str(V["etats_identiques"]), "etats_total": str(len(NOMS))}
    return A, E


# Instruments que nomment le livre et les programmes : (unités du TFUE, libellé FR, libellé EN).
INSTRUMENTS = [
    (["114(1)"], "Marché intérieur (rapprochement des législations)", "Internal market (approximation of laws)"),
    (["113, al. 1"], "Fiscalité indirecte (TVA, accises)", "Indirect taxation (VAT, excise duties)"),
    (["207(2)"], "Politique commerciale : cadre de mise en œuvre", "Commercial policy: implementing framework"),
    (["207(4)"], "Politique commerciale : certains accords", "Commercial policy: certain agreements"),
    (["192(1)"], "Environnement", "Environment"),
    (["192(2)"], "Environnement : dispositions fiscales, aménagement du territoire, énergie", "Environment: fiscal provisions, town and country planning, energy mix"),
    (["43(2)"], "Agriculture et pêche : organisation commune des marchés", "Agriculture and fisheries: common market organisation"),
    (["78(2)"], "Asile", "Asylum"),
    (["79(2)"], "Immigration", "Immigration"),
    (["153(2)"], "Politique sociale", "Social policy"),
    (["311, al. 3"], "Ressources propres de l'Union", "The Union's own resources"),
    (["312(2)"], "Cadre financier pluriannuel", "Multiannual financial framework"),
]


def tableaux(typ, B, tr) -> tuple[dict, dict]:
    t, te = {}, {}
    lignes, le = [], []
    for l, (cfr, cen) in zip(typ["listes"], (("Exclusive (art. 3, § 1)", "Exclusive (art. 3(1))"), ("Partagée (art. 4, § 2)", "Shared (art. 4(2))"),
                                             ("Appui, coordination, complément (art. 6)", "Competence to support, coordinate or supplement (art. 6)"))):
        for d in l["domaines"]:
            lignes.append([cfr, d["domaine"].rstrip(";.")])
    t["competences"] = {"entetes": ["Catégorie", "Domaine (texte du traité)"], "lignes": lignes}
    te_ = typologie_en(typ)
    te["competences"] = {"entetes": ["Category", "Area (text of the Treaty)"],
                         "lignes": [[c, d.rstrip(";.")] for c, L in zip(("Exclusive (art. 3(1))", "Shared (art. 4(2))", "Competence to support, coordinate or supplement (art. 6)"), te_["listes"]) for d in L]}
    li, lie = [], []
    for unites, lfr, len_ in INSTRUMENTS:
        u = unites[0]
        plo, una = B["q"].get(u, (None, None))
        if u not in B["q"]:
            raise Arret("U2 : instrument %s absent du relevé" % u)
        r_fr = "unanimité au Conseil" if una == "base" and plo != "base" else ("procédure législative ordinaire (majorité qualifiée)" if plo == "base" and una != "base" else "les deux, selon les mesures")
        r_en = "unanimity in the Council" if una == "base" and plo != "base" else ("ordinary legislative procedure (qualified majority)" if plo == "base" and una != "base" else "both, depending on the measure")
        # Notation française (relecture du 12/12/2026) : « art. 114, § 1 », comme le reste de la page ; « al. » reste.
        art = "art.\u00a0" + re.sub(r"\((\d+)\)", lambda m: ", §\u00a0" + m.group(1), u)
        # Affichage anglais (relecture du 12/12/2026) : « al. » est l'abréviation française d'« alinéa ».
        art_en = "art. " + re.sub(r", al\. (\d)", lambda m: ", %s paragraph" % {"1": "first", "2": "second", "3": "third"}[m.group(1)], u)
        li.append([lfr, art, r_fr])
        lie.append([len_, art_en, r_en])
    t["instruments"] = {"entetes": ["Matière", "Base (TFUE)", "Règle au Conseil"], "lignes": li}
    te["instruments"] = {"entetes": ["Area", "Legal basis (TFEU)", "Rule in the Council"], "lignes": lie}
    t["france"] = {"entetes": ["Date", "Vote de la France", "Acte"], "lignes": [[date_fr(d), v, a] for d, v, a, _ in FR_ACTES]}
    te["france"] = {"entetes": ["Date", "France's vote", "Act"], "lignes": [[date_en(d), {"contre": "against", "abstention": "abstention"}[v], b] for d, v, _, b in FR_ACTES]}
    t["etats"] = {"entetes": ["État membre", "Contre", "Abstention", "Ne participe pas"],
                  "lignes": [[NOMS[c][0], str(TOUT[c][0]), str(TOUT[c][1]), str(TOUT[c][2])] for c in sorted(NOMS, key=lambda c: NOMS[c][0])]}
    te["etats"] = {"entetes": ["Member State", "Against", "Abstention", "Not taking part"],
                   "lignes": [[NOMS[c][1], str(TOUT[c][0]), str(TOUT[c][1]), str(TOUT[c][2])] for c in sorted(NOMS, key=lambda c: NOMS[c][1])]}
    rows = [("Déficit de transposition (directives non transposées)", "Transposition deficit (directives not transposed)", "%s %%", tr["deficit_transposition"]),
            ("Directives en retard", "Overdue directives", "%s", tr["directives_en_retard"]),
            ("En retard de plus de deux ans", "Overdue by more than two years", "%s", tr["en_retard_2_ans"]),
            ("Retard moyen (mois)", "Average delay (months)", "%s", tr["retard_moyen_mois"]),
            ("Déficit de conformité (procédures pour transposition incorrecte)", "Conformity deficit (proceedings for incorrect transposition)", "%s %%", tr["deficit_conformite"]),
            ("Durée des procédures d'infraction pour retard (mois)", "Duration of infringement proceedings for late transposition (months)", "%s", tr["duree_infractions_mois"])]
    f1 = lambda v: fr(v, 1) if isinstance(v, float) else str(v)  # noqa: E731
    t["transposition"] = {"entetes": ["Indicateur, au %s" % date_fr(tr["date_arrete"]), "France", "Moyenne de l'UE"],
                          "lignes": [[a, m % f1(v[0]), m % f1(v[1])] for a, _, m, v in rows]}
    te["transposition"] = {"entetes": ["Indicator, as at %s" % date_en(tr["date_arrete"]), "France", "EU average"],
                           "lignes": [[b, (m.replace(" %%", "%%") % v[0]), (m.replace(" %%", "%%") % v[1])] for _, b, m, v in rows]}
    return t, te


MONTRE = {"fr": "Dans les votes publics du Conseil de l'Union européenne sur des actes législatifs, du {debut} au {fin}, la France a voté contre {fr_contre} et s'est abstenue {fr_abst} ; elle a voté pour dans tous les autres cas.",
          "en": "In the public votes of the Council of the European Union on legislative acts, from {debut} to {fin}, France voted against {fr_contre} and abstained {fr_abst}; it voted in favour in every other case."}


# Figure « europe-blocage » (cinq lignes) : chaque verdict (« ne bloque pas », « bloque », « il manque un quatrième
# État », « population insuffisante ») est une garde de calculer_population (U11, verdicts de ligne calculés en habitants
# et comparés à ATTENDUS_BLOCAGE) ; « dépasse le seuil », un qualificatif sur la part affichée (même garde).
MONTRE_POP = {"fr": "Hypothèse : majorité qualifiée ordinaire, les Vingt-Sept participent, tous les autres États votent pour. "
                    "En {pop_annee}, la France seule ({pop_fr} % de la population de l'Union prise en compte au Conseil) "
                    "ne bloque pas un texte, ni avec l'Allemagne ({pop_frde} %) ; avec l'Allemagne et l'Italie "
                    "({pop_frdeit} %), la population dépasse le seuil de {pop_seuil_blocage} %, mais il manque un "
                    "quatrième État ; une fois ajouté l'État le moins peuplé, {pop_plus_petit} ({pop_avec_plus_petit} %, "
                    "{pop_bloc_min_l} États), le groupe bloque. La France et les trois États les moins peuplés ({pop_petits}), "
                    "qui réunissent ensemble {pop_fr_petits} %, ne bloquent pas : population insuffisante.",
              "en": "Assumption: ordinary qualified majority, all twenty-seven Member States take part, all other States vote "
                    "in favour. In {pop_annee}, France alone ({pop_fr}% of the Union's population counted in the Council) does "
                    "not block an act, nor does it together with Germany ({pop_frde}%); with Germany and Italy ({pop_frdeit}%), the "
                    "population exceeds the {pop_seuil_blocage}% threshold, but a fourth State is missing; once the least "
                    "populous State, {pop_plus_petit}, is added ({pop_avec_plus_petit}%, {pop_bloc_min_l} States), the group blocks. "
                    "France and the three least populous States ({pop_petits}) together account for {pop_fr_petits}% and do not "
                    "block: population too small."}


# Figure « europe-transposition » : « sous », « à égalité », « au-dessus », « atteint la moyenne », « pour la première
# fois depuis » sont des gardes de calculer_serie (U13) ; la valeur de la dernière édition, de controler_serie (U12).
MONTRE_TR = {"fr": "Par édition du tableau d'affichage de la Commission, de {tr_s_debut} à {tr_s_fin}, le déficit de "
                   "transposition de la France est sous la moyenne de l'Union dans {tr_s_sous} des {tr_s_comp} éditions "
                   "comparées, à égalité dans {tr_s_egal} et au-dessus dans {tr_s_dessus} ; en {tr_s_fin}, il atteint la "
                   "moyenne, à {tr_def} %, pour la première fois depuis {tr_s_dern_egal}.",
             "en": "By edition of the Commission's scoreboard, from {tr_s_debut} to {tr_s_fin}, France's transposition "
                   "deficit is below the EU average in {tr_s_sous} of the {tr_s_comp} editions compared, equal to it in "
                   "{tr_s_egal} and above it in {tr_s_dessus}; in {tr_s_fin}, it reaches the average, at {tr_def}%, for "
                   "the first time since {tr_s_dern_egal}."}


def fiches(figs, A, E):
    """Fiches « Réutiliser » : titre, source et précaution LUS dans le SVG servi (classes du pied commun)."""
    res = {}
    for lang, suf, AA in (("fr", "", A), ("en", "-en", E)):
        res[lang] = []
        for ident, base, montre in (("votes", "europe-votes", MONTRE), ("blocage", "europe-blocage", MONTRE_POP),
                                    ("transposition", "europe-transposition", MONTRE_TR)):
            svg = figs["%s%s.svg" % (base, suf)]
            titre = html.unescape(re.search(r"<title[^>]*>(.*?)</title>", svg).group(1))
            src, note, lic = pf.lire(svg, "pied-source"), pf.lire(svg, "pied-note"), pf.lire(svg, "pied-licence")
            if not src or not note or lic.replace("\u00a0", " ") != LICENCES[lang]:
                raise Arret("fiche %s%s : pied illisible" % (base, suf))
            res[lang].append(dict(id=ident, fichier=base + suf, titre=titre, montre=montre[lang].format(**AA), source=src,
                                  precaution=note))
    return res


def source_population(P: dict) -> str:
    return ("Conseil de l'UE, décision (UE, Euratom) %s du %s, annexe III du règlement intérieur (CELEX %s), applicable à "
            "partir du 1er janvier %d" % (POP["numero"], date_fr(POP["date"]), POP["celex"], P["annee"]))


def serie_longue(S: list) -> list[dict]:
    """Série du déficit de transposition en format long : une ligne par édition et par zone, avec sa source ; la valeur
    de la France manquante reste vide (None), jamais zéro, et sa source dit pourquoi."""
    return [{"date_reference": s["date"], "edition": s["edition"], "rythme": s["rythme"], "zone": z,
             "indicateur": "deficit_transposition_pct", "valeur": s[k], "source": source_serie(s, k)}
            for s in S for k, z in (("fr", "France"), ("ue", "moyenne_UE"))]


def csv_texte(B, P: dict = None, C: dict = None, ST: list = None) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["serie", "cle", "variable", "valeur", "source"])
    for c in sorted(NOMS):
        for i, v in enumerate(("contre", "abstention", "ne_participe_pas")):
            w.writerow(["votes_conseil_2009_2026", c, v, TOUT[c][i], "Conseil de l'UE, recherche des résultats de vote, relevé du %s" % RELEVE["date"]])
    for (vote, pos, tfr, ten, cpt, st, celex, afr, aen, dacte, proc) in ACTES:
        w.writerow(["votes_france_hors_pour", vote, pos, tfr, "Conseil de l'UE, note %s ; acte %s (CELEX %s) du %s ; procédure %s" % (st, afr, celex, dacte, proc)])
        for i, v in enumerate(("pour", "contre", "abstention", "ne_participe_pas")):
            w.writerow(["decompte_conseil_actes_france", vote, v, cpt[i], "Conseil de l'UE, note %s" % st])
    for u in B["plo"]:
        w.writerow(["bases_tfue", u, "procedure_legislative_ordinaire", "base", "TFUE consolidé, JO C 202 du 07/06/2016"])
    for u in B["cond"]:
        w.writerow(["bases_tfue", u, "procedure_legislative_ordinaire", "conditionnelle", "TFUE"])
    for u in B["una"]:
        w.writerow(["bases_tfue", u, "unanimite_au_conseil", "base", "TFUE"])
    tr = ue4.FR
    for k in ("deficit_transposition", "directives_en_retard", "en_retard_2_ans", "retard_moyen_mois", "deficit_conformite", "duree_infractions_mois"):
        w.writerow(["transposition_%s" % tr["date_arrete"], k, "France", tr[k][0], "Commission, tableau d'affichage du marché unique"])
        w.writerow(["transposition_%s" % tr["date_arrete"], k, "moyenne_UE", tr[k][1], "Commission, tableau d'affichage du marché unique"])
    if P is not None:
        serie, src = "population_conseil_%d" % P["annee"], source_population(P)
        for c in sorted(P["pop"], key=lambda c: -P["pop"][c]):
            w.writerow([serie, c, "population", P["pop"][c], src])
            w.writerow([serie, c, "part_population_ue_pct", "%.2f" % (100 * P["pop"][c] / P["total"]), "calcul de l'auteur ; " + src])
            w.writerow([serie, c, "pourcentage_indicatif_conseil", "%.2f" % P["pct"][c], src])
        w.writerow([serie, "UE27", "population", P["total"], src])
        w.writerow([serie, "UE27", "seuil_majorite_qualifiee_%d_pct" % P["seuil_pct"], P["seuil"], src])
        w.writerow([serie, "UE27", "minorite_blocage_population_plus_de", C["marge"], "calcul de l'auteur (total moins seuil) ; " + src])
        # Les cinq lignes de la figure « europe-blocage » : clé « groupe:… » (la clé « FR » seule est celle de l'État).
        hyp = "hypothèse : majorité qualifiée ordinaire, les 27 participent, les autres États votent pour"
        for l in C["lignes"]:
            cle = "groupe:" + "+".join(l["etats"])
            w.writerow([serie, cle, "population", l["population"], "calcul de l'auteur ; " + src])
            w.writerow([serie, cle, "nombre_etats", l["n"], "calcul de l'auteur ; " + src])
            w.writerow([serie, cle, "part_population_ue_pct", "%.2f" % l["part"], "calcul de l'auteur ; " + src])
            w.writerow([serie, cle, "verdict_minorite_blocage", VERDICT_CSV[l["verdict"]],
                        "calcul de l'auteur en habitants, TUE art. 16 § 4 ; %s ; %s" % (hyp, src)])
    if ST is not None:
        serie = "deficit_transposition_%d_%d" % (ST[0]["an"], ST[-1]["an"])
        for r in serie_longue(ST):
            w.writerow([serie, r["date_reference"], r["zone"], "" if r["valeur"] is None else "%.1f" % r["valeur"], r["source"]])
    return buf.getvalue()


def autotest(sw):
    out = []
    for nom, mut in (("vote FR altéré", lambda f: dict(f, FR=(f["FR"][0] + 1, f["FR"][1]))),
                     ("compte d'un État altéré", lambda f: dict(f, DE=(f["DE"][0], f["DE"][1] - 1)))):
        if not temoin_votes(mut(dict(FENETRE)), sw):
            raise Arret("mutation %s : U3 n'a pas mordu, contrôle ABSENT" % nom)
        out.append(nom + " -> U3")
    s = ue1.lire()
    del s["listes"][0]["domaines"][1]
    if not ue1.verifier(s):
        raise Arret("mutation domaine retiré : U1 n'a pas mordu")
    out.append("domaine retiré -> U1")
    try:  # 294(9) absent de la liste brute : U2 bis doit arrêter
        exclure_procedure({"293(1)", "113, al. 1"})
    except Arret as e:
        if not str(e).startswith("U2 bis"):
            raise
    else:
        raise Arret("mutation règle de procédure retirée : U2 bis n'a pas mordu, contrôle ABSENT")
    out.append("règle de procédure retirée de la liste brute -> U2 bis")
    return out


def main() -> int:
    try:
        return _main()
    except Arret as e:
        log("ARRET : " + str(e))
        log("Aucun fichier ecrit.")
        return 1


def table_actes(lang: str) -> dict:
    """Les cinq actes : date du vote, position, acte, décompte au Conseil, acte publié, second jeu, liens primaires."""
    fr = lang == "fr"
    dt = date_fr if fr else date_en
    lignes = []
    for (vote, pos, tfr, ten, cpt, st, celex, afr, aen, dacte, proc) in ACTES:
        p, c, a, n = cpt
        if fr:
            dec = "%d pour, %d contre, %d abstention%s" % (p, c, a, "s" if a > 1 else "") + (", %d ne participe pas" % n if n else "")
            pub = "%s du %s" % (afr, dt(dacte))
            tem = "SWP : même décompte" if vote <= FIN_TEMOIN else "aucun (vote postérieur au jeu SWP)"
            liens = [{"t": "résultat du Conseil", "u": "https://data.consilium.europa.eu/doc/document/%s/fr/pdf" % st},
                     {"t": "EUR-Lex", "u": "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:%s" % celex}]
            lignes.append([dt(vote), pos, tfr, dec, pub, tem, liens])
        else:
            dec = "%d in favour, %d against, %d abstention%s" % (p, c, a, "" if a == 1 else "s") + (", %d not taking part" % n if n else "")
            pub = "%s of %s" % (aen, dt(dacte))
            tem = "SWP: same count" if vote <= FIN_TEMOIN else "none (the vote postdates the SWP dataset)"
            liens = [{"t": "Council result", "u": "https://data.consilium.europa.eu/doc/document/%s/en/pdf" % st},
                     {"t": "EUR-Lex", "u": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:%s" % celex}]
            lignes.append([dt(vote), {"contre": "against", "abstention": "abstention"}[pos], ten, dec, pub, tem, liens])
    ent = (["Date du vote", "Vote de la France", "Acte", "Décompte au Conseil", "Acte publié", "Second jeu", "Documents"] if fr
           else ["Date of the vote", "France's vote", "Act", "Count in the Council", "Published act", "Second dataset", "Documents"])
    return {"entetes": ent, "lignes": lignes}


def tokens_phase_b(A: dict, E: dict, RA: list, B: dict) -> None:
    regles = RELEVE["regles"]
    if sum(regles.values()) != RELEVE["entrees"]:
        raise Arret("U3 : les règles de vote (%s) ne totalisent pas les %d entrées" % (regles, RELEVE["entrees"]))
    for d, lang, dt in ((A, "fr", date_fr), (E, "en", date_en)):
        d["fin_temoin"] = dt(FIN_TEMOIN)
        d["qmv_sp"] = lg.lettres(regles["Majorité qualifiée sans proposition de la Commission"], lang)
        d["doublons_l"] = lg.lettres(RELEVE["doublons"], lang)
        d["n_cond_min"] = lg.lettres(len(B["cond"]), lang)
        d["n_cond"] = d["n_cond_min"].capitalize()
        d["n_ponderes"] = lg.lettres(sum(r["pondere"] for r in RA), lang)
        d["n_actes_temoin"] = lg.lettres(sum(r["temoin"] for r in RA), lang)
        d["n_actes_source"] = lg.lettres(len(RA) - sum(r["temoin"] for r in RA), lang)
        d["n_actes"] = lg.lettres(len(RA), lang)
        d["n_ponderes_maj"] = d["n_ponderes"].capitalize()
        d["fr_c_l"] = lg.lettres(sum(a[1] == "contre" for a in ACTES), lang)
        d["fr_a_l"] = lg.lettres(sum(a[1] == "abstention" for a in ACTES), lang)
        d["dm_debut"] = dt(DEBUT_DOUBLE_MAJORITE)
        d["dm_fin_ancien"] = dt("2014-10-31")
        d["dm_option_fin"] = dt("2017-03-31")
        d["tr_double"] = lg.lettres(double_deficit(), lang)


def autotest_b(tx: dict, sw_rows: list, A: dict, E: dict, textes: dict, fr_np: int, t_mai21: str) -> list[str]:
    """Mutations des gardes nouvelles de la phase B : chacune doit arrêter SA garde."""
    out = []

    def doit_arreter(nom, f, garde):
        try:
            f()
        except Arret as x:
            if not str(x).startswith(garde):
                raise Arret("mutation %s : arrêtée par une autre garde (%s)" % (nom, x))
            out.append("%s -> %s" % (nom, garde))
            return
        raise Arret("mutation %s : %s n'a pas mordu, contrôle ABSENT" % (nom, garde))

    c2 = dict(CITS)
    c2["cit_293_1"] = (c2["cit_293_1"][0], c2["cit_293_1"][1].replace("sauf dans", "y compris dans"), c2["cit_293_1"][2])
    doit_arreter("citation de l'art. 293 altérée", lambda: citations_traite(tx, c2), "U6")
    c3 = dict(CITS)
    c3["cit_tue4_1"] = (c3["cit_tue4_1"][0], c3["cit_tue4_1"][1], c3["cit_tue4_1"][2].replace("remain with", "belong to"))
    doit_arreter("citation anglaise du TUE, art. 4 altérée", lambda: citations_traite(tx, c3), "U6")
    l2 = copy.deepcopy(B3_LU)
    l2[("238", "fr")][0] = l2[("238", "fr")][0].replace("ne prennent pas part", "prennent part")
    doit_arreter("TFUE 238, § 3 : règle des États participants altérée", lambda: citations_traite(tx, None, l2), "U6")
    l3 = copy.deepcopy(B3_LU)
    l3[("jo", "fr")][2] = l3[("jo", "fr")][2].replace("médicaments", "denrées")
    doit_arreter("TFUE 168, § 4 : médicaments altérés", lambda: citations_traite(tx, None, l3), "U6")
    m = copy.deepcopy(ACTES)
    m[4] = m[4][:4] + ((22, 3, 0, 1),) + m[4][5:]
    doit_arreter("décompte de 2026 altéré (total faux)", lambda: controler_actes(m, sw_rows), "U8")
    m = copy.deepcopy(ACTES)
    m[0] = m[0][:4] + ((26, 1, 1, 0),) + m[0][5:]
    doit_arreter("décompte de 2014 altéré (total juste)", lambda: controler_actes(m, sw_rows), "U8")
    m = copy.deepcopy(ACTES)
    m[3] = m[3][:9] + ("2025-09-11",) + m[3][10:]
    doit_arreter("date de l'acte de 2025 altérée", lambda: controler_actes(m, sw_rows), "U8")
    # passe B3 : composition altérée À TOTAL CONSTANT (les comptes 22/1/4/0 et 23/3/0/1 restent justes)
    k = copy.deepcopy(COMPOSITION)
    k["ST-11350-2025-INIT"]["abstention"] = ("CZ", "FR", "MT", "BE")  # AT abstention -> pour, BE pour -> abstention
    doit_arreter("2025 : un vote de « pour » à « abstention », un autre d'« abstention » à « pour » (total constant)",
                 lambda: controler_actes(ACTES, sw_rows, k), "U8")
    k = copy.deepcopy(COMPOSITION)
    k["ST-6628-2026-INIT"]["contre"] = ("ES", "FR", "IT")  # PT contre -> pour, IT pour -> contre
    doit_arreter("2026 : un vote de « contre » à « pour », un autre de « pour » à « contre » (total constant)",
                 lambda: controler_actes(ACTES, sw_rows, k), "U8")

    seance = t_mai21.replace("Written procedures", "3794th meeting of the Council of the European Union (Education) held in Brussels on 17 May 2021 Written procedures", 1)
    doit_arreter("séance du Conseil le 17 mai 2021 ajoutée au récapitulatif", lambda: verifier_17mai(seance, sw_rows), "U3")
    sans = [r for r in sw_rows if r["voteProc"] != "http://data.consilium.europa.eu/id/votingprocedure/4782"]
    doit_arreter("une des deux fiches SWP du 17 mai 2021 retirée", lambda: verifier_17mai(t_mai21, sans), "U3")

    def prose(t, np_):
        f = garde_prose(t, np_)
        if f:
            raise Arret("U9 : " + f[0])
    doit_arreter("« le Conseil ne peut amender la proposition qu'à l'unanimité » (fr, sans sauf)",
                 lambda: prose(dict(textes, fr=textes["fr"] + "\nLe Conseil ne peut amender la proposition qu'à l'unanimité.\n"), fr_np), "U9")
    doit_arreter("'the Council may amend it only unanimously' (en, without except)",
                 lambda: prose(dict(textes, en=textes["en"] + "\nThe Council may amend the proposal only unanimously.\n"), fr_np), "U9")
    doit_arreter("classement verbal ajouté", lambda: prose(dict(textes, fr=textes["fr"] + "\nLa France vote contre moins souvent que l'Allemagne.\n"), fr_np), "U9")
    doit_arreter("non-participation de la France", lambda: prose(textes, 1), "U9")
    return out


def _main() -> int:
    check = "--check" in sys.argv[1:]
    g = []
    typ = typologie()
    g.append("U1 : typologie complète et citée (%s exclusives, %s partagées, %s d'appui)" % tuple(len(l["domaines"]) for l in typ["listes"]))
    B = bases()
    g.append("U2 : %d bases PLO (%d articles), %d conditionnelles, %d bases à l'unanimité (%d articles ; U2 bis : règles de procédure %s écartées) ; témoin du Conseil : concordance exacte"
             % (len(B["plo"]), B["plo_art"], len(B["cond"]), len(B["una"]), B["una_art"], ", ".join(sorted(ECARTS_UNA_PROCEDURE))))
    sw = swp_fenetre()
    V = votes(TOUT, FENETRE, sw)
    g.append("U3 : relevé du Conseil concordant avec SWP pays par pays (écarts expliqués seulement) ; règles de vote %s = %d entrées"
             % (" + ".join(str(v) for v in RELEVE["regles"].values()), RELEVE["entrees"]))
    g.append("U4 : France %d contre, %d abstentions, %d pour (liste des actes cohérente)" % (V["fr_contre"], V["fr_abst"], V["fr_pour"]))
    err = ue4.controles(ue4.FR, ue4.texte_page())
    if err:
        raise Arret("U5 : %s" % err[0])
    g.append("U5 : transposition contrôlée par le texte de la Commission")
    hz = hausses_fr()
    t_ue4 = ue4.texte_page()
    for nom, mut in (("France retirée de la « worrying rise »", t_ue4.replace("France and Hungary", "Hungary")),
                     ("France plus en tête des hausses modérées", re.sub(r"months for France\. Only", "months for Spain. Only", t_ue4)),
                     ("Hongrie plus seule au-dessus", t_ue4.replace("Only Hungary", "Only Hungary and Poland"))):
        try:
            hausses_fr(mut)
        except Arret:
            log("autotest : la mutation a mordu : " + nom + " -> U5 bis")
        else:
            raise Arret("U5 bis : la mutation « %s » n'a pas mordu, contrôle ABSENT" % nom)
    g.append("U5 bis : hausse du déficit de la France (%d %%) et de son retard moyen (+%s mois) lues dans le texte de la "
             "Commission ; citation « France and Hungary » et rang parmi les hausses « moderate » vérifiés" % (hz[0], fr(hz[1], 1)))
    tx = textes_traite()
    CA, CE = citations_traite(tx)
    g.append("U6 : %d citations des traités (TUE 4, 5, 15, 16, 17, 48, 50 ; TFUE 2, 18, 76, 238, 241, 288, 293, 294) retrouvées mot pour mot, FR et EN ; protocole n° 36 relu ; TFUE 238, § 3 et 168, § 4 relus (phrases résumées)" % len(CITS))
    sw_rows = list(csv.DictReader(open(SWP, encoding="utf-8")))
    RA = controler_actes(ACTES, sw_rows)
    g.append("U8 : %d actes relus (note du Conseil, acte publié FR et EN) ; %d décomptes recoupés par SWP, %d documentés à la source, composition État par État relue dans l'annexe (%d)"
             % (len(RA), sum(r["temoin"] for r in RA), len(RA) - sum(r["temoin"] for r in RA), sum(r["composition"] for r in RA)))
    t_mai21 = texte_mai21()
    g.append(verifier_17mai(t_mai21, sw_rows))
    PF = parts_france(V)
    TD = temoin_doublons(sw_rows)
    g.append("U15 : France pour %d sur %d entrées = %s %% ; sans les %d doublons (France pour sur chacun, relevé transcrit) "
             "%d sur %d = %s %% : même valeur au dixième, « %s » tient ; témoin SWP : %d fiches en double (%d groupes, dont "
             "%d titrés, %d fiches), France pour sur toutes"
             % (PF["pour"], PF["entrees"], fr(PF["pct"], 1), RELEVE["doublons"], PF["pour_sd"], PF["entrees_sd"],
                fr(PF["pct_sd"], 1), PHRASE_DOUBLONS, TD["excedent"], TD["groupes"], TD["groupes_titres"],
                TD["excedent_titres"]))
    for m in autotest_parts(V, sw_rows):
        log("autotest : la mutation a mordu : " + m)
    for m in autotest(sw):
        log("autotest : la mutation a mordu : " + m)
    A, E = affichage(typ, B, V, ue4.FR)
    A.update(CA)
    E.update(CE)
    tokens_phase_b(A, E, RA, B)
    # U15 : part des entrées où la France vote pour, avec et sans les doublons (FR à virgule, EN à point)
    A["fr_pour_pct"], A["fr_pour_pct_sd"] = fr(PF["pct"], 1), fr(PF["pct_sd"], 1)
    E["fr_pour_pct"], E["fr_pour_pct_sd"] = "%.1f" % PF["pct"], "%.1f" % PF["pct_sd"]
    msg, sv = verifier_swp()
    g.append(msg)
    sauve = ECARTS_EXPLIQUES[("FR", 0)]
    try:  # mutation : un écart expliqué différent doit arrêter U7
        ECARTS_EXPLIQUES[("FR", 0)] = -1
        verifier_swp()
        raise RuntimeError("U7 : la mutation « écart modifié » n'a pas mordu")
    except Arret:
        log("autotest : la mutation a mordu : écart SWP modifié -> U7")
    finally:
        ECARTS_EXPLIQUES[("FR", 0)] = sauve
    for d, lang in ((A, "fr"), (E, "en")):
        d["swp21_cit"], d["swp24_cit"] = SWP_PUBS["swp21"][2], SWP_PUBS["swp24"][2]
        d["swp21_contre"] = lg.lettres(sv["swp21"]["contre"], lang)
        d["swp21_abst"] = lg.lettres(sv["swp21"]["abst"], lang)
        d["swp24_nonpour"] = lg.lettres(sv["swp24"]["contre"] + sv["swp24"]["abst"], lang)
        d["swp24_ecart"] = lg.lettres(-ECARTS_EXPLIQUES[("FR", 0)], lang)
        d["swp24_annonce"] = lg.lettres(SWP24_ANNONCE, lang)
        d["polidori_tfue"] = sv["polidori_tfue"]
    for d, dt in ((A, date_fr), (E, date_en)):
        if MAI21["avant"][:4] != MAI21["apres"][:4]:
            raise Arret("U3 : les deux votes qui encadrent le %s ne sont pas de la même année (« entre le … et le … »)" % MAI21["date"])
        # « entre le 10 mai et le 26 mai 2021 » : la première date sans l'année, la même que celle de la seconde
        d["ecart_date"], d["ecart_avant"], d["ecart_apres"] = dt(MAI21["date"]), dt(MAI21["avant"]).rsplit(" ", 1)[0], dt(MAI21["apres"])
    # U10, U11 : population au Conseil (12/12/2026)
    Pfr, Pen = lire_population("fr"), lire_population("en")
    controler_population(Pfr, Pen)
    g.append("U10 : annexe III de la décision %s relue FR et EN (empreintes) : 27 États, somme = total %d, parts à 0,005 point "
             "des pourcentages indicatifs, seuil %d %% = %d, considérant 3 et application au 1er janvier %d lus ; l'anglais "
             "donne les mêmes nombres" % (POP["numero"], Pfr["total"], Pfr["seuil_pct"], Pfr["seuil"], Pfr["annee"]))
    RQ = regles_traite()
    CP = calculer_population(Pfr, RQ)
    g.append("U11 : seuil %d %% = TUE 16(4) ; France %.2f %%, France + Allemagne %.2f %% sous %d %% ; avec l'Italie %.2f %%, "
             "au-dessus, à trois États pour %d requis ; + %s %.2f %% ; France + trois moins peuplés (%s) %.2f %% sous %d %% ; "
             "par le nombre : %d - %d + 1 = %d États"
             % (Pfr["seuil_pct"], CP["fr"], CP["frde"], CP["seuil_blocage"], CP["frdeit"], CP["bloc_min"], CP["plus_petit"],
                CP["avec_plus_petit"], ", ".join(CP["trois_petits"]), CP["france_trois_petits"], CP["seuil_blocage"],
                len(Pfr["pop"]), CP["membres_qmv"], CP["bloc_nombre"]))
    g.append("U11 : verdicts en habitants (bloque au-delà de %d - %d = %d, avec au moins %d États ; ou %d États) : %s ; "
             "essais fictifs tenus : %s"
             % (Pfr["total"], Pfr["seuil"], CP["marge"], CP["bloc_min"], CP["bloc_nombre"],
                " ; ".join("%s (%d État%s, %d hab.) %s" % ("+".join(l["etats"]), l["n"], "s" if l["n"] > 1 else "", l["population"], l["verdict"])
                           for l in CP["lignes"]), " ; ".join(CP["essais"])))
    for m in autotest_pop((POP_DIR / POP["fr"][0]).read_bytes(), Pfr, Pen, RQ):
        log("autotest : la mutation a mordu : " + m)
    tokens_population(A, E, Pfr, CP)
    # U12, U13 : série du déficit de transposition (12/12/2026)
    ST = lire_serie()
    HZ = controler_serie(ST, ue4.FR, hz[0], t_ue4)
    OBJ = objectif_ce2007()
    CS = calculer_serie(ST, OBJ["pct"])
    g.append("U12 : série de la transposition relue (empreinte), %d éditions de %s à %s ; dernière édition = valeurs publiées "
             "(%.1f / %.1f ; conformité %.1f / %.1f ; retard %.1f / %.1f mois) ; édition précédente : France %.1f, hausse "
             "centrale %.1f %%, intervalle des arrondis %.1f à %.1f %%, hausse publiée %d %% ; Union %.1f lue dans le texte "
             "de la Commission"
             % (CS["n"], ST[0]["date"], ST[-1]["date"], ST[-1]["fr"], ST[-1]["ue"], ST[-1]["fr_conf"], ST[-1]["ue_conf"],
                ST[-1]["fr_mois"], ST[-1]["ue_mois"], ST[-2]["fr"], HZ["hausse_centrale"], HZ["intervalle"][0],
                HZ["intervalle"][1], HZ["hausse_publiee"], ST[-2]["ue"]))
    g.append("U13 : objectif %g %% d'ici %d relu (conclusions du Conseil européen de mars %d, FR et EN) ; %d éditions comparées : "
             "France sous la moyenne %d, égale %d, au-dessus %d ; minimum %.1f (%d), maximum %.1f (%d) ; au-dessus de %g %% : %d ; "
             "dernière édition à égalité et au-dessus de l'objectif, première à atteindre la moyenne depuis %s (%d éditions "
             "entre) ; rythme semestriel jusqu'à %s, annuel depuis %s ; directives : environ %d en %d, environ %d depuis %d"
             % (OBJ["pct"], OBJ["echeance"], OBJ["an"], CS["comp"], CS["sous"], CS["egal"], CS["dessus"], CS["min"],
                CS["min_an"], CS["max"], CS["max_an"], OBJ["pct"], CS["sup1"], CS["dern_egal"]["date"], CS["entre"],
                CS["rythme"][0]["date"], CS["rythme"][1]["date"], CS["dir0"], CS["dir0_an"], CS["dir1"], CS["dir1_an"]))
    b_ce = {lang: (TR_DIR / TR_CE2007[lang][0]).read_bytes() for lang in TR_CE2007}
    HE = hausses_edition(ST, ue4.FR)
    g.append("U12 bis : hausse d'une édition à l'autre : France %s - %s = %s point, Union %s - %s = %s point ; la France "
             "monte plus que la moyenne" % (fr(ue4.FR["deficit_transposition"][0], 1), fr(ST[-2]["fr"], 1), fr(HE["fr"], 1),
                                            fr(ue4.FR["deficit_transposition"][1], 1), fr(ST[-2]["ue"], 1), fr(HE["ue"], 1)))
    AP = avance_perdue(ST)
    g.append("U13 bis : édition précédente, France %s sous la moyenne %s (écart %s %s) ; dernière, France %s, moyenne %s : "
             "« %s » tient"
             % (fr(ST[-2]["fr"], 1), fr(ST[-2]["ue"], 1), fr(AP["ecart_prec"], 1), lg.point(AP["ecart_prec"], 1, "fr"),
                fr(ST[-1]["fr"], 1), fr(ST[-1]["ue"], 1), PHRASE_AVANCE))
    rejoint_moyenne(ST)
    MD = moyenne_degradee(ST)
    g.append("U13 ter : « %s » : (a) « perd son avance » tient (U13 bis) ; (b) « rejoint » tient, dernière édition "
             "France %s = moyenne %s (taux publiés) ; (c) « s'est elle-même dégradée » tient, moyenne de l'Union %s puis %s"
             % (PHRASE_REJOINT, fr(ST[-1]["fr"], 1), fr(ST[-1]["ue"], 1), fr(MD["ue_prec"], 1), fr(MD["ue_der"], 1)))
    NT = notification(ue4.FR)
    g.append("U14 : page de la Commission relue (empreinte %s...) : notifications prises en compte jusqu'au %s, pour les "
             "directives à échéance du %s = tr_date" % (TR_PAGE[1][:12], NT["notif"], NT["echeance"]))
    for m in autotest_serie((TR_DIR / TR_SERIE[0]).read_bytes(), ST, ue4.FR, hz[0], t_ue4, b_ce,
                            (TR_DIR / TR_PAGE[0]).read_bytes()):
        log("autotest : la mutation a mordu : " + m)
    tokens_serie(A, E, ST, CS, HE, AP, NT)
    if set(A) != set(E):
        raise Arret("blocs affichage : clés différentes (%s)" % sorted(set(A) ^ set(E)))
    textes = {"fr": resoudre(PAGE_FR.read_text(encoding="utf-8"), A), "en": resoudre(PAGE_EN.read_text(encoding="utf-8"), E)}
    fautes = garde_prose(textes, V["fr_np"])
    if fautes:
        raise Arret("U9 : " + fautes[0])
    g.append("U9 : prose FR et EN relue, jetons résolus (amender sans « sauf », classement verbal, « pour dans tous les autres cas »)")
    for m in autotest_b(tx, sw_rows, A, E, textes, V["fr_np"], t_mai21):
        log("autotest : la mutation a mordu : " + m)
    global LANG
    figs = {}
    for LANG, suf, AA in (("fr", "", A), ("en", "-en", E)):
        figs["europe-votes%s.svg" % suf] = fig_votes(TOUT, AA)
        figs["europe-votes%s-m.svg" % suf] = fig_votes_m(TOUT, AA)
        corps_m = re.sub(r'<text class="pied-[a-z]+"[^>]*>[^<]*</text>', "", figs["europe-votes%s-m.svg" % suf])  # pied : texte, pas des valeurs
        ec = pf.parite(figs["europe-votes%s.svg" % suf], corps_m, pf.POLICE_M, (INK, MUTED))
        if ec:
            raise Arret("figure téléphone europe-votes%s : %s" % (suf, "; ".join(ec)))
        figs["europe-blocage%s.svg" % suf] = fig_blocage(CP, Pfr)
        figs["europe-blocage%s-m.svg" % suf] = fig_blocage_m(CP, Pfr)
        corps_m = re.sub(r'<text class="pied-[a-z]+"[^>]*>[^<]*</text>', "", figs["europe-blocage%s-m.svg" % suf])
        ec = pf.parite(figs["europe-blocage%s.svg" % suf], corps_m, pf.POLICE_M, (INK,))
        if ec:
            raise Arret("figure téléphone europe-blocage%s : %s" % (suf, "; ".join(ec)))
        figs["europe-transposition%s.svg" % suf] = fig_transposition(ST, CS, OBJ)
        figs["europe-transposition%s-m.svg" % suf] = fig_transposition_m(ST, CS, OBJ)
        corps_m = re.sub(r'<text class="pied-[a-z]+"[^>]*>[^<]*</text>', "", figs["europe-transposition%s-m.svg" % suf])
        ec = pf.parite(figs["europe-transposition%s.svg" % suf], corps_m, pf.POLICE_M, (BLEU,))
        if ec:
            raise Arret("figure téléphone europe-transposition%s : %s" % (suf, "; ".join(ec)))
    LANG = "fr"
    g.append("Figures : version téléphone à parité avec la version détaillée (FR et EN)")
    if check:
        log("--check : %d gardes tenues, rien ecrit." % len(g))
        for x in g:
            log("OK " + x)
        return 0
    import cairosvg
    fi = fiches(figs, A, E)
    t, te = tableaux(typ, B, ue4.FR)
    t["france"], te["france"] = table_actes("fr"), table_actes("en")
    csvt = csv_texte(B, Pfr, CP, ST)
    payload = {
        "releve_le": RELEVE["date"],
        # Date de lecture de la décision annuelle sur la population : clé `date_cle` de l'entrée « conseil-population » de
        # data/sources_maj.json (le relevé des votes, releve_le, ne doit pas masquer une population périmée).
        "population_conseil_lue_le": POP["lu_le"],
        "_licence": "CC BY 4.0 — compilation Stéphane Lalut ; sources : TFUE et TUE (EUR-Lex), Conseil de l'UE, SWP / GESIS (doi 10.7802/2560, CC BY 4.0), Commission européenne",
        "meta": {"page": "https://" + PAGE_URL, "protocole": "fiches de preuve, prolongement U (U-E1 à U-E4) ; phase B du 12/10/2026 (U6, U8, U9)",
                 "releve_conseil": RELEVE, "temoin_votes": "Public Voting Data of the Council of the EU, v2.0.0, SWP, doi 10.7802/2560",
                 "temoin_bases": "Secrétariat général du Conseil, Guide to the ordinary legislative procedure, annexe III, doi 10.2860/74684",
                 "ecarts_expliques": {"%s_%s" % (k[0], ("contre", "abstention")[k[1]]): v for k, v in ECARTS_EXPLIQUES.items()},
                 "actes_france": [{"vote": a[0], "position": a[1], "decompte_pour_contre_abstention_np": list(a[4]), "note_conseil": a[5],
                                   "celex": a[6], "acte": a[8], "date_acte": a[9], "procedure": a[10],
                                   "second_jeu": "SWP" if a[0] <= FIN_TEMOIN else "aucun",
                                   **({"composition": {k: list(v) for k, v in COMPOSITION[a[5]].items()},
                                       "verification_composition": {"piece": "ST %s/%s INIT" % (a[5].split("-")[1], a[5].split("-")[2][2:]),
                                                                    "page": 2, "objet": "annexe (image) : vote de chaque État membre",
                                                                    "sha256_pdf": CONSEIL_SHA[a[5]],
                                                                    "controle": "lue à l'œil le 12/10/2026, transcrite ; la garde U8 relit les pictogrammes de l'image État par État et s'arrête au moindre écart ; mutation à total constant vue mordre"}}
                                      if a[5] in COMPOSITION else {})} for a in ACTES]},
        "population_conseil": {
            "source": source_population(Pfr), "celex": POP["celex"], "date_decision": POP["date"],
            "applicable_le": "%d-01-01" % Pfr["annee"], "lu_le": POP["lu_le"],
            "pieces": {lang: {"fichier": "sondes/europe/conseil_population/" + POP[lang][0], "url": POP[lang][2],
                              "sha256": POP[lang][1]} for lang in ("fr", "en")},
            "total_ue27": Pfr["total"],
            "seuil_majorite_qualifiee": {"pct": Pfr["seuil_pct"], "population": Pfr["seuil"]},
            "etats": [{"etat": c, "nom": NOMS[c][0], "name": NOMS[c][1], "population": Pfr["pop"][c],
                       "part_population_ue_pct": round(100 * Pfr["pop"][c] / Pfr["total"], 2),
                       "pourcentage_indicatif_conseil": Pfr["pct"][c]}
                      for c in sorted(Pfr["pop"], key=lambda c: -Pfr["pop"][c])],
            # Les cinq lignes de la figure « europe-blocage », verdicts calculés en habitants (verdict_blocage, U11).
            "hypothese_figure": TB["fr"]["hyp"],
            "groupes": [{"etats": l["etats"], "cumulative": l["cumul"], "population": l["population"], "nombre_etats": l["n"],
                         "part_population_ue_pct": round(l["part"], 2), "verdict": VERDICT_CSV[l["verdict"]]}
                        for l in CP["lignes"]],
            "regles": {"textes": "TUE, art. 16, § 4 (règle générale) ; TFUE, art. 238, § 3 (calcul sur les États participants) ; "
                                 "TFUE, art. 238, § 2 (sans proposition de la Commission)",
                       "membres_min_majorite_qualifiee": CP["membres_qmv"], "minorite_blocage_population_plus_de_pct": CP["seuil_blocage"],
                       "minorite_blocage_population_plus_de_habitants": CP["marge"],
                       "minorite_blocage_etats_min": CP["bloc_min"], "minorite_blocage_par_le_nombre_etats": CP["bloc_nombre"],
                       "sans_proposition_commission_membres_min_pct": CP["sp_pct"],
                       "essais_fictifs": CP["essais"]},
            "controle": "lu par le script dans le XHTML archivé (empreintes vérifiées) ; gardes U10 et U11, mutations vues mordre"},
        "transposition_serie": {
            "indicateur": "déficit de transposition : part des directives du marché unique dont l'échéance est passée et "
                          "qui ne sont pas transposées, en %, France et moyenne de l'Union, par édition du tableau d'affichage",
            "source": "Commission européenne, tableaux d'affichage du marché intérieur puis du marché unique (%d éditions, "
                      "%d-%d) ; compilation de l'auteur" % (CS["n"], ST[0]["an"], ST[-1]["an"]),
            "pieces": {"serie": {"fichier": "sondes/europe/transposition_serie/" + TR_SERIE[0], "sha256": TR_SERIE[1]},
                       "objectif_2007": {lang: {"fichier": "sondes/europe/transposition_serie/" + TR_CE2007[lang][0],
                                                "sha256": TR_CE2007[lang][1]} for lang in TR_CE2007},
                       "page_transposition": {"fichier": "sondes/europe/transposition_serie/" + TR_PAGE[0],
                                              "sha256": TR_PAGE[1], "releve_le": "2026-12-12",
                                              "objet": "date limite des notifications prises en compte par la dernière "
                                                       "édition (garde U14)"}},
            "controle": "valeurs transcrites des éditions archivées (fichier et emplacement sur chaque ligne), chacune "
                        "rapprochée de la valeur « last report » de l'édition suivante quand elle existe ; empreinte "
                        "vérifiée par le générateur ; dernière édition égale aux valeurs publiées, édition précédente "
                        "cohérente avec le texte de la Commission (hausse de %d %%, moyenne de %.1f %%) ; gardes U12, "
                        "U12 bis, U13, U13 bis, U13 ter et U14, mutations vues mordre" % (HZ["hausse_publiee"], ST[-2]["ue"]),
            "objectif_conseil_europeen": {"pct": OBJ["pct"], "echeance": OBJ["echeance"],
                                          "texte": "conclusions de la présidence, Conseil européen de Bruxelles des 8 et 9 "
                                                   "mars %d (7224/1/07 REV 1), point 9" % OBJ["an"]},
            "ruptures": ["rythme : semestriel jusqu'à la référence du %s, annuel depuis celle du %s"
                         % (date_fr(CS["rythme"][0]["date"]), date_fr(CS["rythme"][1]["date"])),
                         "directives suivies : environ %s en %d, environ %s depuis %d"
                         % (fr(CS["dir0"]), CS["dir0_an"], fr(CS["dir1"]), CS["dir1_an"]),
                         "composition de l'Union : UE-27, puis UE-28 avec la Croatie (2013), Royaume-Uni compté jusqu'à "
                         "la référence de décembre 2019",
                         "aucune valeur pour la France en %s (tableau introuvable)"
                         % ", ".join(mois_an(s, "fr") for s in CS["manquantes"])],
            "calcul": {"editions": CS["n"], "editions_comparees": CS["comp"], "france_sous_moyenne": CS["sous"],
                       "france_egale_moyenne": CS["egal"], "france_au_dessus_moyenne": CS["dessus"],
                       "france_min": CS["min"], "france_min_annee": CS["min_an"], "france_max": CS["max"],
                       "france_max_annee": CS["max_an"], "france_au_dessus_objectif": CS["sup1"],
                       "derniere_edition_avant_la_derniere_a_la_moyenne": CS["dern_egal"]["date"],
                       "hausse_derniere_edition": HZ, "hausse_edition_points": HE,
                       "avance_edition_precedente_points": AP["ecart_prec"],
                       "notifications": {"prises_en_compte_jusqu_au": NT["notif"], "echeance_directives": NT["echeance"]}},
            "valeurs": serie_longue(ST)},
        "gardes": g, "calcul": {"votes": V, "bases": {k: v for k, v in B.items() if k != "q"},
                                "parts_france_pour": dict(PF, controle="U15 : même valeur au dixième avec et sans les "
                                                          "doublons ; vote de la France sur les doublons transcrit "
                                                          "(relevés du 06/10 et du 12/12/2026)",
                                                          temoin_swp=TD)},
        "tableaux": t, "tableaux_en": te,
        "affichage": dict(A, releve_le="%s (votes du Conseil, relevé à cette date ; transposition au %s)" % (date_fr(RELEVE["date"]), date_fr(ue4.FR["date_arrete"]))),
        "affichage_en": dict(E, releve_le="%s (Council votes, retrieved on that date; transposition as at %s)" % (date_en(RELEVE["date"]), date_en(ue4.FR["date_arrete"]))),
    }
    txt_json = json.dumps(payload, ensure_ascii=False, indent=1, default=str)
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
                         output_width=600 if n.endswith("-m.svg") else 1440, background_color="white")
    OUT_FIGURES.write_text(json.dumps(fi, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for x in g:
        log("OK " + x)
    log("Ecrit : data/promesses_europe.json, static/promesses_europe.{json,csv}, data/figures_europe.json, %d figures SVG + PNG" % len(figs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
