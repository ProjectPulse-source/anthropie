#!/usr/bin/env python3
"""Volet « Délais » du dossier Promesses : la durée d'une formation de médecin, qui décide du nombre d'étudiants admis,
les admissions à leur année, et ce qui agit avant la fin du cursus.

Protocole : D:/PRO/06_PROMOTION/RECHERCHE_DOSSIER_PROMESSES_2026-10-05/FICHES_PREUVE.md, volet 4 (v2, gelée au commit
dfd0ec9 ; arbitrage PRO-20261005-164029). Refonte (phase B, 12/10/2026) : arbitrage
06_PROMOTION/RECHERCHE_LYCEES_LECTURE_2026-10-09/REFONTE_PILOTE/DELAIS/ARBITRAGE_CE_DELAIS_PHASE_A.md.
  E1 — à règles constantes, durée du cursus standard de médecine générale depuis la première année : SOMME DE DURÉES
       LUES DANS LES TEXTES (aucune durée saisie), comparée à la durée du mandat lue dans l'art. 6 de la Constitution.
  E2 — étudiants admis en deuxième année du premier cycle (en troisième pour certaines passerelles), à leur année
       (DREES 1972-2020, ONDPS 2021-2025) ; aucun décalage, aucune projection ; ruptures de champ marquées.
  E3 — ce qui agit avant la fin du cursus : internat et autonomie supervisée (textes) ; médecins actifs à diplôme
       étranger (stock).
  Témoin daté (phase B) : loi du 23/12/2022 -> première phase de consolidation PRÉVUE le 2/11/2026 (instruction du
       21/05/2026) -> premiers diplômés du régime à quatre ans au plus tôt à l'automne 2027.

Sources (toutes dans scripts/sources_delais/) : réponses Légifrance archivées (nom = empreinte du fichier, garde G0) —
arrêté du 8 avril 2013 art. 1 ; C. éduc. L632-2 ; C. éduc. L631-1 en vigueur et ses versions de 2004, 2010, 2020 et
2023 ; CSP R6153-1-2 et L1434-4 ; Constitution art. 6 ; XML JORF de l'art. 37 de la loi n° 2022-1616 (stock DILA) ;
instruction DGOS/RH2/DGESIP/2026/44 du 21 mai 2026 (PDF du Bulletin officiel) ; DREES, Dossier n° 76, graphique 8 ;
ONDPS, bilan 2021-2025 (PDF) et transcription de sa page 7 ; extrait DREES RPPS 2012-2026 (lieu du diplôme).

Gardes (toutes ARRÊTENT, rien n'est écrit). Valeur :
  G0  chaque réponse Légifrance archivée a l'empreinte de son nom, l'état attendu (VIGUEUR / MODIFIE) et, pour une
      version ancienne, sa date de début attendue ; les lois modificatrices sont lues dans la réponse ;
  D1  durée du cursus = somme des durées LUES : « six semestres » (1er cycle) + « six semestres » (2e cycle) +
      « quatre années » (3e cycle de médecine générale) ; l'année de la rentrée d'application est LUE dans l'art. 37 ;
  D2  mandat : « cinq ans » (art. 6, français et traduction du Conseil constitutionnel) ;
  D3  « N fois la durée d'un mandat » n'est écrit que si durée du cursus / mandat est entier ;
  D4  série DREES contiguë 1972-2020 ; « divisées par plus de deux » exige 1972 / minimum > 2 ;
  D5  TÉMOIN DE PRODUCTEUR : sommes quinquennales de la série DREES contre les totaux imprimés par l'ONDPS (figure 2) ;
      écart nul exigé sur 2001-2005, 2006-2010, 2011-2015 ; l'écart 2016-2020 est calculé et PUBLIÉ, jamais corrigé ;
  D6  transcription ONDPS 2021-2025 : somme des admis == total imprimé ; total, admis 2025, capacités 2025 et ONP
      2021-2025 retrouvés dans le TEXTE du PDF ; empreinte du PDF égale à celle de la transcription ;
  D6 bis total 2016-2020 (lu sur l'image, relu le 12/10) : il doit redonner, aux arrondis imprimés, la hausse de « 27 % »
      et la moyenne annuelle de « 8 700 places » que le TEXTE du PDF imprime (portée : un intervalle, 43 250-43 540) ;
  D7  diplômés à l'étranger : part croissante 2012 -> 2026 ; c'est un stock, jamais présenté comme un flux.
Qualification (prose, toutes surfaces : pages FR et EN avec leur front matter — titre, chapô, description, FAQ et
JSON-LD —, libellés des figures, fiches « Réutiliser », carte de partage) :
  Q1  aucune formule qui fait des admis des entrants en études (« commencent / entrent en études de médecine »,
      « admissions en études de médecine », « start / enter medical studies »…) ;
  Q2  un nombre d'admis ne paraît que dans un paragraphe qui dit le niveau (deuxième année) ; des capacités, que dans
      une phrase qui dit « capacités » ; des places de 1972-2020, que dans une phrase qui dit « pourvues » ; le total
      2016-2020, que dans une phrase qui dit « numerus clausus » ; l'ONP, que dans une phrase qui dit « objectif ».
Temporalité :
  T1  cohorte : la première quatrième année (2 novembre 2026, LUE dans l'instruction) tombe l'année de la rentrée
      d'application + (durée de l'internat − 1) ;
  T2  toute phrase qui porte la durée du cursus dit « depuis la première année » et l'année de la rentrée d'application ;
  T3  le 2 novembre 2026 ne s'écrit que par jeton. Avant la date : dans une phrase qui le dit PRÉVU. La date passée
      (03/11/2026, demande de l'auteur) : dans une phrase qui le dit PRÉVU AU PASSÉ (« devait », « date prévue par »,
      « was scheduled », « planned by »), jamais au futur ; et AUCUNE phrase ne dit le début constaté (« a commencé »,
      « has begun »…) tant qu'une source officielle qui le constate n'est pas archivée dans sources_delais/ et déclarée
      dans PREUVE_DEBUT. Au 03/11/2026, sept communiqués d'ARS lus (du 12/10 au 02/11) l'annonçaient tous au futur ;
      aucun ne le constatait : la page dit « devait ». Le 17/11/2026 (lot promesses-b de la reprise des ressources),
      PREUVE_DEBUT = le communiqué de presse de l'ARS Provence-Alpes-Côte d'Azur du 4 novembre 2026, qui le CONSTATE
      (« Depuis le 2 novembre 2026, 193 docteurs juniors en médecine générale ont rejoint leurs terrains de stage »),
      extrait archivé dans sources_delais/ ; T3 contrôle son empreinte et la présence du constat ;
  T4  « moins de quatre ans » (loi -> première année d'autonomie supervisée) et « près de cinq ans » (loi -> premiers
      diplômés au plus tôt) : inégalités STRICTES, sans quoi la phrase n'est pas écrite.
D1 bis : citations retrouvées mot pour mot ; D1 ter : chaque nombre d'une traduction figure dans l'original.
Ajouts du 13/12/2026 (relecture R1 du lot promesses-d, § 7, points 3 à 5 ; recherche, fiche F3 de la Cour des comptes) :
  CC0 Cour des comptes, Le troisième cycle des études de médecine (PDF archivé) : empreinte ; tableau n° 10, p. 65, lu par
      POSITION (médecine générale et total général, 2017 et 2025 : une case = postes ouverts en haut, pourvus en bas) ;
  CC1 les postes vacants que la Cour CITE (p. 65, lus dans le texte) = ouverts − pourvus de son tableau, 2017 et 2025 ;
  CC2 TÉMOIN : postes ouverts 2025 de la Cour (médecine générale, total) = arrêté du 30/07/2025 relu (annexes I + II) ;
  CC3 prose : « moins de 1 % » de postes non pourvus ne s'écrit pas (médecine générale 2025 : 43 / 3 593 = 1,2 % ;
      toutes spécialités : 2,0 %) — la citation de la Cour, qui le dit, reste un propos rapporté ;
  CC4 (13/12/2026, contrôle des citations du lot) tableau n° 7, p. 62 : la note dit que le total de 2024 consolide les
      postes des anciennes épreuves classantes et ceux des nouvelles épreuves ; anciennes + nouvelles = postes ouverts de
      2024 lus dans le tableau ; CC5 TÉMOIN : postes des nouvelles épreuves = arrêté du 7/07/2024 relu (annexes I + II) ;
      la page donne les postes des anciennes épreuves (jeton cc_ouv_anc_2024) au contact du total de 2024-2025 ;
  R1  DREES RPPS : médecins actifs et généralistes actifs, chaque année 2012-2026, entiers ; la note du « Lisez-moi » sur
      2024 (activité reconstituée) est présente dans l'extrait ; R2 « n'a pas augmenté » exige généralistes 2026 <= 2012 ;
      R3 « augmente de N % » exige ensemble 2026 > 2012 et N (arrondi entier) >= 1 ;
  O1  objectif 2026-2030 par an : seuil minimal / nombre d'années de la période, division exacte, égal à la valeur
      annualisée imprimée en annexe I ; O2 « dépasse » exige objectif par an > admis de 2025 (à l'affichage) ;
  P7  part de la médecine générale dans les postes d'internat strictement décroissante chaque année, à la décimale
      affichée (2023-2024 à 2026-2027) ; P8 annexe II = postes des signataires d'un CESP, lu dans chaque arrêté.
Application des contrôles du lot promesses-d (13/12/2026, RELECTURE/APPLICATION_delais.md) : 2024 reconstitué par la DREES
marqué d'un cercle vide (année AN_REC tirée de la note que R1 exige) ; clé des deux teintes de la figure des admissions ;
pointillés de la légende téléphone dessinés ; vocabulaire anglais unifié (residency post, resident, placement,
supplementary numerus clausus, practising).
Autotest de mutation à chaque exécution, chaque mutation devant s'arrêter sur SA garde (liste dans autotest()) ; depuis
le 13/12/2026, la garde D1 bis (citations) est exercée dans verifier(), donc par l'autotest.

Bilingue (06/10/2026) : un calcul, deux blocs (affichage, affichage_en) aux mêmes clés, des figures -en au même dessin ;
l'art. 6 de la Constitution se cite en anglais dans la traduction du Conseil constitutionnel (vérifiée, garde D2) ; les
autres textes en français, suivis de notre traduction (clés *_tr). Nombres écrits par scripts/langue_generee.py.

Écrit : data/promesses_delais.json (+ static/ ; blocs affichage, affichage_en, tableaux, tableaux_en),
static/promesses_delais.csv, data/figures_delais.json, static/img/delais-{cursus,admissions,generalistes}{,-en}{,-m}.svg/.png.
Rien n'est écrit à données identiques ; --check n'écrit rien.
"""
from __future__ import annotations

import copy
import csv
import datetime as dt
import hashlib
import html
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "sources_promesses_en"))
sys.path.insert(0, str(ROOT / "scripts"))
import constitution_en as cen  # noqa: E402
import langue_generee as lg  # noqa: E402  -- nombres et lettres (organe commun)
import temoin_parite  # noqa: E402  -- témoin positif de la parité téléphone (organe commun)
import lecture_tableur as lt  # noqa: E402  -- forme des cellules (organe commun)
import pied_figure  # noqa: E402  -- pied commun des figures détaillées

SRC = ROOT / "scripts" / "sources_delais"
PAGE_URL = "stephane-lalut.com/une-promesse-peut-elle-produire-ses-effets-en-cinq-ans/"
PAGE_URL_EN = "stephane-lalut.com/en/can-a-campaign-promise-produce-results-within-five-years/"
PAGE_FR = ROOT / "content" / "une-promesse-peut-elle-produire-ses-effets-en-cinq-ans" / "_index.md"
PAGE_EN = ROOT / "content" / "une-promesse-peut-elle-produire-ses-effets-en-cinq-ans" / "_index.en.md"
OG = ROOT / "scripts" / "og_promesses_delais.py"
OUT_DATA = ROOT / "data" / "promesses_delais.json"
OUT_STATIC = ROOT / "static" / "promesses_delais.json"
OUT_CSV = ROOT / "static" / "promesses_delais.csv"
OUT_FIGURES = ROOT / "data" / "figures_delais.json"
OUT_IMG = ROOT / "static" / "img"
# nom -> (empreinte du fichier archivé, état attendu, date de début attendue pour une version ancienne)
LEGI = {"arrete_2013": ("f89e9d3991814a43b91e67bcf31ffbd98b57ac38ce05d32ae5e5f74011ee913d", "VIGUEUR", None),
        "L632-2": ("804e64dca7a58af716c9d862f5a06d70b5603c7ab2690167ba5da4958e21df54", "VIGUEUR", None),
        "R6153-1-2": ("ef0a7e80801badd6e432f9b51c5e64ec546441fa8c14d102343930acf2a29dd1", "VIGUEUR", None),
        "art6": ("496783ff67a6d9cefb20a451d4d559d20101f0a63a39dad41c42448fe8c461ad", "VIGUEUR", None),
        "L1434-4": ("c6d2027182bb60c14c83a422983f721c608d63822e025fcc3f607dddfcc4b765", "VIGUEUR", None),
        "L631-1": ("3aa70ec21e91a1a8ebb315a554fbdfa60a0ac9fe9eb81d0f16e77ff6fda2e837", "VIGUEUR", "2025-06-29"),
        "L631-1_2023": ("38779f47d480726fb49e0b59b64a58fd1d84367cdcb0536e7b9f745c79bf9e7a", "MODIFIE", "2023-12-29"),
        "L631-1_2020": ("b177154e4cdb751b617db56d72a9c8bac67fa2fbee060e7ebf2e9392672ef866", "MODIFIE", "2020-09-01"),
        "L631-1_2010": ("0b531da0411f2111bc790d093cf6c71e0cc03326def043ca895e8e743fc557f3", "MODIFIE", "2010-10-01"),
        "L631-1_2004": ("f7de55f8c8fbd3da77e397a475edeaad6e713305ff8aff95c4ec115b700711e9", "MODIFIE", "2004-07-17")}
# Lois modificatrices attendues dans la réponse de chaque version de L631-1 (lues, jamais saisies dans la prose).
LOIS_631 = {"L631-1": "2025-580", "L631-1_2023": "2023-1268", "L631-1_2020": "2019-774"}
ART37 = "loi_2022-1616_art37_JORFARTI000046791824.xml"
INSTR = "instruction_DGOS_DGESIP_2026-44_SFHH2607068J.pdf"
INSTR_SHA = "8abb0ce9982b814bcf9aba6d3d72d3d3eac13205d01430250b2a292bbef7ad7b"
INSTR_URL = "https://bulletins-officiels.social.gouv.fr/sites/textes-officiels/files/2026-05/SFHH2607068J.pdf"
# Postes d'internat (06/11/2026, demande de l'auteur) : arrêtés annuels fixant le nombre d'étudiants de troisième cycle
# susceptibles d'être affectés, par spécialité et par subdivision. Extraits du JO électronique authentifié téléchargés
# par l'auteur sur Légifrance le 20/10/2026 (Légifrance refuse les scripts) ; colonnes LUES par position (P1).
# année -> (fichier, empreinte, NOR, référence, année universitaire attendue dans le texte)
POSTES = {
    "2024": ("joe_20240709_0162_0051.pdf", "af991a269b2123869ee2662d085ab5014fbb7f4e0d295d249b496d6f100495c8", "TSSH2419050A",
             "arrêté du 7 juillet 2024, JORF n° 0162 du 9 juillet 2024, texte 51 (JORFTEXT000049908586)", "2024-2025"),
    "2025": ("joe_20250731_0176_0036.pdf", "92a8cd27486c25f6edb2fc0cc89c351031c9474bda6e96448d94a06961d865f6", "TSSH2522208A",
             "arrêté du 30 juillet 2025, JORF n° 0176 du 31 juillet 2025, texte 36 (JORFTEXT000052009293)", "2025-2026"),
    "2026": ("joe_20260805_0181_0015.pdf", "d067350756f90ceec9e35b62381e371e0594a700280fa7dd0991e678edf0749b", "SFHH2621473A",
             "arrêté du 4 août 2026, JORF n° 0181 du 5 août 2026, texte 15 (JORFTEXT000054618874)", "2026-2027")}
N_CHU = 28  # lignes de CHU par tableau (« Dont Corse » est un sous-total de Marseille, exclu)
# Annexe II de chaque arrêté lu par position : son intitulé, lu dans le texte (P8) ; les postes qu'il compte sont
# réservés aux signataires d'un contrat d'engagement de service public (CESP).
ANNEXE_CESP = ("ANNEXE II POSTES OUVERTS AUX ÉTUDIANTS AYANT SIGNÉ UN CONTRAT D'ENGAGEMENT DE SERVICE PUBLIC ET AYANT PASSÉ "
               "LES ÉPREUVES NATIONALES DONNANT ACCÈS AU TROISIÈME CYCLE DES ÉTUDES DE MÉDECINE")
# Cour des comptes (13/12/2026, relecture R1 du lot promesses-d ; recherche, fiche F3) : communication à la commission des
# affaires sociales du Sénat, couverture « Juillet 2026 », pied de page « octobre 2026 », 153 p. PDF téléchargé sur
# vie-publique.fr (notice 305088) et archivé ici. Page imprimée = page du PDF (vérifié : en-tête « 65 » de la page 65).
CC_PDF = "cour_comptes_troisieme_cycle_medecine_2026.pdf"
CC_SHA = "aaf55994b01ef0b8eabe5b3eec79bd1d3ab462a59ea8fe3b32ba77bc76f6753a"
CC_URL = "https://vie-publique.fr/files/rapport/pdf/305088.pdf"
CC_PAGE_T10 = 65
# CC1 : la phrase de la Cour, nombres LUS (deux postes vacants et leurs années) ; la clé cit_cc_vacants la cite entière.
CC_VACANTS = re.compile(r"le nombre de postes ouverts non pourvus a fortement diminué \((\d+) postes en (\d{4}), soit moins de "
                        r"1 % des postes, contre (\d+) postes vacants en (\d{4})\)")
# CC4-CC5 (13/12/2026, contrôle des citations du lot promesses-d) : la note du tableau n° 7 (p. 62) dit que le total de 2024
# consolide les postes des anciennes épreuves classantes et ceux des nouvelles épreuves ; ligne « Postes ouverts » lue
# année par année (en-tête 2017-2025).
CC_T7_NOTE = re.compile(r"pour (\d{4}), le chiffre consolide les postes au titre des anciennes épreuves classantes "
                        r"\((\d[\d ]*?) postes ouverts, (\d[\d ]*?) pourvus\) et aux nouvelles épreuves "
                        r"\((\d[\d ]*?) postes ouverts, (\d[\d ]*?) postes pourvus\)")
CC_T7_OUV = re.compile(r"Tableau n° 7: taux d'inadéquation annuel 2017-2025 .{0,400}? ((?:\d{4} ){9})Postes ouverts "
                       r"((?:\d \d{3} ){8}\d \d{3}) Postes pourvus")
# CC3 : « moins de 1 % » de postes non pourvus, en clair dans une phrase (hors jeton).
CC_MOINS_1 = re.compile(r"moins de 1\s*(?:&nbsp;| | )?\s*%|less than 1\s*(?:&nbsp;| )?\s*(?:%|per\s*cent)", re.I)
# R1 : la DREES signale, dans le « Lisez-moi » du classeur, que 2024 est reconstitué ; la figure le dit (note du pied).
RPPS_NOTE_2024 = ("En 2024, l'extraction a été réalisée au 30 septembre. La DREES a reconstruit l’activité des professionnels "
                  "de santé au 1er janvier 2024 en utilisant les dates de début et de fin d'activité.")
RPPS_ANS = list(range(2012, 2027))
AN_REC = int(re.match(r"En (\d{4}),", RPPS_NOTE_2024).group(1))   # 2024 : année reconstituée (cercle vide, tableau, CSV)
MOTS = {"un": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7, "huit": 8, "neuf": 9, "dix": 10}
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November",
          "December"]
CIT_ART6_EN = "The President of the Republic shall be elected for a term of five years by direct universal suffrage."
# Notre traduction des textes français cités ; chaque nombre doit figurer dans l'original (garde D1 ter).
TR = {
    "cit_cycle1": "The general training diploma in medical sciences concludes the first cycle; it comprises six semesters of training",
    "cit_cycle2": "The advanced training diploma in medical sciences, defined in this order, concludes the second cycle; it "
                  "comprises six semesters of training",
    "cit_mg": "which, for the specialty of general practice, lasts four years",
    "cit_37": "The duration of the third cycle of medical studies for the specialty of general practice mentioned in 2° of I applies "
              "to students who begin this third cycle at the start of the 2023 academic year.",
    "cit_supervision": "The last year of the diploma of specialised studies in general practice is carried out as a placement, "
                       "under a regime of supervised autonomy",
    "cit_ambu": "in approved places of ambulatory practice where one or more general practitioners work, and as a priority in the "
                "areas mentioned in 1° of article L. 1434-4 of the Public Health Code",
    "cit_derog": "Exceptionally and by derogation from the first paragraph of this II, a placement may be carried out in a "
                 "hospital or non-hospital setting during the last year of the diploma of specialised studies in general practice.",
    "cit_zones": "The areas characterised by an insufficient supply of care or by difficulties in access to care",
    "cit_dj1": "The acts performed under this regime are performed by the docteur junior alone.",
    "cit_dj3": "Supervision is provided by a practitioner whom the docteur junior can call on at any time in the course of their "
               "practice, in accordance with the duty rosters.",
    "cit_dj2": "The docteur junior exercises their functions by delegation and under the responsibility of the practitioner they "
               "report to.",
    "cit_dd76_objet": "this lever can only affect the demographic situation with a delay equivalent to the length of the "
                      "studies concerned",
    "cit_dd76": "it therefore takes five to ten years (respectively for midwives and doctors) for a policy based on this "
                "lever to begin to produce its effects",
    "cit_631_cap": "The intake capacities of the courses in the second and third years of the first cycle are determined "
                   "annually by the universities.",
    "cit_631_obj": "These multi-year objectives, which take into account the health needs of the territory as a priority, then "
                   "training capacities, are set by the university on the binding opinion of the territorial health councils "
                   "concerned and of the regional health agency or agencies concerned.",
    "cit_631_onp": "The multi-year objectives for admission to the first year of the second cycle are defined in the light of "
                   "national multi-year objectives on the number of professionals to be trained set by the State",
    "cit_631_hausse": "the latter may be called upon to implement measures to increase its intake capacities",
    "cit_631_2020": "These multi-year objectives, which take into account training capacities and the health needs of the "
                    "territory, are set by the university on the binding opinion of the regional health agency or agencies "
                    "concerned.",
    "cit_631_2023": "which take into account the health needs of the territory as a priority, then training capacities",
    "cit_631_2010": "The ministers responsible for higher education and health determine by regulation",
    "cit_631_2010b": "The number of students admitted to each course at the end of the first year of health studies",
    "cit_631_2004": "The number of students admitted, and the terms of their admission, at the end of the first year of the "
                    "first cycle, to continue medical, dental, midwifery or pharmaceutical studies are set each year",
    "cit_ondps_sat": "Intake capacities were almost saturated over the period.",
    "cit_ondps_2026": "For the 2026 academic year, the medical schools do not anticipate any increase in intake capacities "
                      "(0% increase).",
    "cit_ondps_9_11": "professionals in practice 9 to 11 years later depending on the length of the training",
    "cit_ondps_nc": "This is the sum over 5 years (2016-2020) of the numbers of the total numerus clausus, which includes the "
                    "alternative-entry routes.",
    "cit_ondps_2630": "preparatory work for the national conference that is to propose the national multi-year objectives",
    "cit_instr_interne": "The third-cycle student, working with the status of resident (interne), carries out placements in hospital "
                         "and in ambulatory settings, in order to learn comprehensive patient care and to begin to develop "
                         "progressive autonomy, always under close supervision.",
    "cit_instr_amb": "mainly in ambulatory medicine",
    "cit_instr_diplome": "At the end of this fourth year, the training is validated by obtaining the DES [diploma of specialised "
                         "studies] in general practice.",
    "cit_instr_sup": "always under close supervision",
    "cit_631_moyens": "in particular as regards the financial and human resources made available, notably by the State",
    "cit_631_pass": "may be admitted to the second or third year of the first cycle",
    "cit_ondps_cae1": "from the 2nd or 3rd year of the 1st cycle",
    "cit_ondps_onp_pass": "the ONP [national multi-year target] includes those admitted through alternative-entry routes",
    "cit_cc_vacants": "the number of open posts left unfilled has fallen sharply (43 posts in 2025, i.e. less than 1% of posts, "
                      "compared with 207 vacant posts in 2017)",
    "cit_cc_surnombre": "Opening more posts than there are candidates is intended to leave a margin of choice to all "
                        "candidates, including those at the bottom of the ranking.",
}


class Arret(Exception):
    pass


def log(m: str) -> None:
    print(m.encode("ascii", "replace").decode("ascii"))


def norm(s: str) -> str:
    s = s.replace("\u00a0", " ").replace("\u202f", " ").replace("\u2019", "'")
    s = re.sub(r"\s+", " ", s)
    return re.sub(r" ([,.;:])", r"\1", s).strip()


def fr(n, dec=0) -> str:
    return lg.nombre(n, dec, "fr")


def en(n, dec=0) -> str:
    return lg.nombre(n, dec, "en")


def nombres(s: str) -> set:
    return {x.replace(",", ".") for x in re.findall(r"\d+(?:[.,]\d+)?", s)}


def jour(ms: int) -> dt.date:
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).date()


def date_fr(d: dt.date) -> str:
    return "%s %s %d" % ("1er" if d.day == 1 else str(d.day), MOIS[d.month - 1], d.year)


def date_en(d: dt.date) -> str:
    return "%d %s %d" % (d.day, MONTHS[d.month - 1], d.year)


def saison(d: dt.date, lang: str) -> str:
    md = (d.month, d.day)
    if (9, 23) <= md <= (12, 20):
        return ("l'automne %d" if lang == "fr" else "autumn %d") % d.year
    raise Arret("T4 : saison de la fin au plus tot non prevue (%s)" % d)


# ------------------------------------------------------------------ lecture
def lire() -> dict:
    t = {}
    for k, (h, etat, debut) in LEGI.items():
        f = SRC / ("legifrance_%s.json" % h)
        b = f.read_bytes()
        if hashlib.sha256(b).hexdigest() != h:
            raise Arret("G0 : %s : empreinte du fichier differente de son nom" % k)
        a = json.loads(b.decode("utf-8"))["article"]
        lois = [re.sub(r"\s+", " ", l.get("textTitle") or "") for l in (a.get("lienModifications") or [])]
        t[k] = {"id": a["id"], "texte": norm(a["texte"]), "sha": h, "etat": a.get("etat"),
                "debut": jour(a["dateDebut"]), "fin": jour(a["dateFin"]), "lois": lois}
        t[k]["etat_attendu"], t[k]["debut_attendu"] = etat, debut
    x = (SRC / ART37).read_text(encoding="utf-8")
    titre37 = norm(html.unescape(re.search(r"<TITRE_TXT[^>]*>([^<]*)<", x).group(1)))
    t["art37"] = {"id": "JORFARTI000046791824", "texte": norm(html.unescape(re.sub("<[^>]+>", " ", x))),
                  "sha": hashlib.sha256((SRC / ART37).read_bytes()).hexdigest(), "titre": titre37}
    import fitz
    ip = SRC / INSTR
    t["instr"] = {"id": "instruction n° DGOS/RH2/DGESIP/2026/44 du 21 mai 2026 (NOR SFHH2607068J), " + INSTR_URL,
                  "texte": norm(" ".join(p.get_text() for p in fitz.open(ip))),
                  "sha": hashlib.sha256(ip.read_bytes()).hexdigest()}
    import openpyxl
    wb = openpyxl.load_workbook(SRC / "drees_DD76_donnees_2021.xlsx", data_only=True)
    # Une ligne = une année, de 1972 jusqu'à la note ; l'année n'est écrite qu'une ligne sur cinq et sert de TÉMOIN
    # (contre-expertise anthropie-site-20261016-154235 : une ligne sans valeur était sautée sans faire avancer l'année,
    # et toutes les suivantes glissaient d'un an). Valeur absente, année écrite qui contredit le compte : arrêt.
    lignes = [lt.ligne(r) for r in wb["Graphique 8"].iter_rows(values_only=True)]
    try:
        h = next(i for i, r in enumerate(lignes) if "Médecine" in r)
        col = lignes[h].index("Médecine")
        fin = next(i for i, r in enumerate(lignes) if isinstance(r[0], str) and r[0].startswith("Note"))
    except StopIteration:
        raise Arret("DREES, graphique 8 : en-tete « Medecine » ou note de fin introuvable (la mise en page a change)")
    serie, an = {}, 1972
    for r in lignes[h + 1:fin]:
        if r[0] is not None:
            ecrit = lt.annee(str(r[0]).rstrip("*"))
            if ecrit != an:
                raise Arret("DREES, graphique 8 : annee ecrite %r a la place de %d (ligne manquante ou en trop)" % (r[0], an))
        v = lt.entier(r[col])
        if v is None:
            raise Arret("DREES, graphique 8, %d : numerus clausus absent ou non entier (%r)" % (an, r[col]))
        serie[an] = v
        an += 1
    ondps = json.loads((SRC / "ondps_admis_transcription.json").read_text(encoding="utf-8"))
    pdf = SRC / ondps["fichier"]
    texte_pdf = norm(" ".join(p.get_text() for p in fitz.open(pdf)))
    t["ondps"] = {"id": "ONDPS, note de bilan des ONP 2021-2025, 19/12/2025 (" + ondps["fichier"] + ")", "texte": texte_pdf,
                  "sha": hashlib.sha256(pdf.read_bytes()).hexdigest()}
    # C6 (07/10/2026) : synthèse du Dossier n° 76 de la DREES, citée comme accord (le PDF est archivé dans sondes\delais).
    ext = (SRC / "drees_DD76_2021_page5_extrait.txt").read_text(encoding="utf-8")
    t["dd76_pdf"] = {"id": "drees_DD76_2021.pdf, page 5 (extrait archivé)", "texte": norm(re.sub(r"\s+", " ", ext)),
                     "sha": re.search(r"SHA-256 du PDF d'origine : ([0-9a-f]{64})", ext).group(1)}
    # DJ1 (14/12/2026) : extraits de presse archivés (nombre d'affectations de docteurs juniors), même forme que l'extrait
    # de l'ARS : lignes « # » d'en-tête (adresse, empreinte de la page reçue), puis le passage sans retouche.
    for cle, (fic, ident) in PRESSE_DJ.items():
        ext = (SRC / fic).read_text(encoding="utf-8")
        t[cle] = {"id": ident, "texte": norm(" ".join(l for l in ext.splitlines() if not l.startswith("#"))),
                  "sha": re.search(r"SHA-256 de la page complete telle que recue : ([0-9a-f]{64})", ext).group(1)}
    lignes_rpps = (SRC / "drees_rpps_lieu_diplome_extrait.csv").read_text(encoding="utf-8").splitlines()
    rpps = list(csv.reader(l for l in lignes_rpps if not l.startswith("#")))
    rpps_note = norm(" ".join(l for l in lignes_rpps if l.startswith("#")))
    postes, textes_postes = {}, {}
    for an, (fic, sha, nor, ref, univ) in POSTES.items():
        b = (SRC / fic).read_bytes()
        if hashlib.sha256(b).hexdigest() != sha:
            raise Arret("P0 : %s : empreinte differente de celle qui a ete lue" % fic)
        doc = fitz.open(stream=b, filetype="pdf")
        texte = norm(" ".join(p.get_text() for p in doc))
        if nor not in texte or ("au titre de l'année universitaire %s" % univ) not in texte.replace("’", "'"):
            raise Arret("P0 : %s : NOR %s ou annee universitaire %s absents du texte" % (fic, nor, univ))
        postes[an] = [{"annexe2": "ANNEXE II" in p.get_text(), "mots": [tuple(w[:5]) for w in p.get_text("words")]} for p in doc]
        textes_postes[an] = texte   # P8 : intitulé de l'annexe II (CESP) lu dans le texte
    for an, v in POSTES.items():
        t["postes_%s" % an] = {"id": v[3], "sha": v[1], "texte": textes_postes[an]}
    # Cour des comptes (13/12/2026) : texte entier (citations, CC1) et mots de la page du tableau n° 10 (lecture par
    # position, CC0) ; l'empreinte se contrôle dans calculer() (CC0), où l'autotest peut la muter.
    cb = (SRC / CC_PDF).read_bytes()
    cdoc = fitz.open(stream=cb, filetype="pdf")
    t["cc"] = {"id": "Cour des comptes, Le troisième cycle des études de médecine, communication à la commission des "
                     "affaires sociales du Sénat, juillet 2026 (pied de page : octobre 2026), " + CC_URL,
               "texte": norm(" ".join(p.get_text() for p in cdoc)), "sha": hashlib.sha256(cb).hexdigest()}
    cc_mots = [tuple(w[:5]) for w in cdoc[CC_PAGE_T10 - 1].get_text("words")]
    pages = {"fr": PAGE_FR.read_text(encoding="utf-8"), "en": PAGE_EN.read_text(encoding="utf-8"),
             "og": OG.read_text(encoding="utf-8")}
    preuve = (SRC / PREUVE_DEBUT[0]).read_bytes() if PREUVE_DEBUT else None
    return {"textes": t, "dd76": serie, "ondps": ondps, "pdf_sha": t["ondps"]["sha"], "texte_pdf": texte_pdf,
            "rpps": rpps, "rpps_note": rpps_note, "pages": pages, "aujourdhui": dt.date.today(),
            "libelles": copy.deepcopy(T), "postes": postes, "preuve_debut": preuve, "cc_mots": cc_mots,
            "onp": copy.deepcopy(ARRETES_ONP)}


# ------------------------------------------------------------------ postes d'internat (lecture par position, P1)
def colonne_postes(pages: list, entete) -> dict:
    """Une colonne des annexes, lue par POSITION (tableaux imprimés en paysage : une colonne = une hauteur y, une ligne
    = une abscisse x). `entete(mots)` rend le mot d'en-tête de la colonne sur la page, ou None. Pour chaque annexe :
    nombre de CHU lus, leur somme et le total publié. Un nombre à espace de milliers est fait de plusieurs mots d'une même
    ligne : ils sont regroupés. La ligne « Dont Corse » (sous-total de Marseille) est exclue de la somme."""
    out, cum, n, annexe = {}, 0, 0, "I"
    for p in pages:
        if p["annexe2"] and annexe == "I":
            annexe, cum, n = "II", 0, 0
        W = p["mots"]
        h = entete(W)
        if h is None:
            continue
        gy = (h[1] + h[3]) / 2
        libelles = [w for w in W if w[1] > 500]
        lib = lambda x: " ".join(l[4] for l in libelles if abs(l[0] - x) < 3)  # noqa: E731
        tots = [w for w in libelles if w[4] in ("TOTAL", "Total") and w[0] > h[2]]
        tx = min(t[0] for t in tots) if tots else 1e9
        lignes = {}
        for w in W:
            if re.fullmatch(r"\d+", w[4]) and w[1] < 500 and abs((w[1] + w[3]) / 2 - gy) < 20 and w[0] > h[2]:
                lignes.setdefault(round(w[0] / 3), []).append(w)
        for ws in lignes.values():
            ws.sort(key=lambda w: -w[1])
            v, x = int("".join(w[4] for w in ws)), ws[0][0]
            if abs(x - tx) < 3:
                out[annexe] = {"chu": n, "somme": cum, "total": v}
            elif x < tx - 2 and not lib(x).startswith("Dont"):
                cum += v
                n += 1
        if tots:
            cum, n = 0, 0
    return out


def entete_mg(W):
    """« Médecine générale » : « générale » (ou « rale », en-tête coupé « géné-rale » en 2025) à la hauteur d'un « Médecine »."""
    meds = [w for w in W if re.fullmatch(r"(?i)m.decine", w[4])]
    for g in W:
        if re.fullmatch(r"(?i)g.n.rale|rale", g[4]) and g[1] < 500 and any(
                abs((m[1] + m[3]) / 2 - (g[1] + g[3]) / 2) < 12 and 0 < g[0] - m[0] < 20 for m in meds):
            return g
    return None


def entete_total(W):
    return next((w for w in W if re.fullmatch(r"G.N.RAL", w[4]) and w[1] < 500), None)


# 07/11/2026 (Audit-19) : 2023-2024, dernière année des épreuves classantes nationales, en témoin de série longue. Les tableaux
# de l'arrêté du 31/07/2023 sont des IMAGES dans le JO : valeurs lues à l'oeil (postes_internat_2023_releve.json), contrôlées
# ici par empreinte du PDF, somme des 28 CHU = total imprimé, et effet des deux modificatifs lu dans le texte de l'API.
RELEVE_2023 = "postes_internat_2023_releve.json"


def _contenus(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "content" and isinstance(v, str):
                yield v
            else:
                yield from _contenus(v)
    elif isinstance(o, list):
        for x in o:
            yield from _contenus(x)


def postes_2023(g: list) -> dict:
    """P5 : relevé de 2023-2024 (lu sur les images du JO) : empreinte du PDF, sommes des 28 CHU = totaux imprimés, effet des
    modificatifs du 23/08 et du 14/09/2023 retrouvé dans leur texte (API Légifrance archivée)."""
    import re as _re
    R = json.loads((SRC / RELEVE_2023).read_text(encoding="utf-8"))
    if hashlib.sha256((SRC / R["pdf"]).read_bytes()).hexdigest() != R["pdf_sha256"]:
        raise Arret("P5 : %s : empreinte differente de celle qui a ete lue" % R["pdf"])
    for ax in ("annexe_I", "annexe_II"):
        a = R[ax]
        if len(a["mg_chu"]) != N_CHU or sum(a["mg_chu"]) != a["mg_total_imprime"]:
            raise Arret("P5 : 2023, %s : %d CHU lus, somme %d != total imprime %d"
                        % (ax, len(a["mg_chu"]), sum(a["mg_chu"]), a["mg_total_imprime"]))
    txt = {}
    for m in R["modificatifs"]:
        f = SRC / m["reponse_api"]
        b = f.read_bytes()
        if not f.name.endswith(hashlib.sha256(b).hexdigest() + ".json"):
            raise Arret("P5 : %s : nom != empreinte" % f.name)
        txt[m["texte"]] = _re.sub(r"\s+", " ", " ".join(_contenus(json.loads(b))))
    t23 = next(v for k, v in txt.items() if "23 août 2023" in k)
    t14 = next(v for k, v in txt.items() if "14 septembre 2023" in k)
    mg_moins = len(_re.findall(r"« Médecine générale », la référence : « 4 » est remplacée par la référence : « 3 »", t23))
    if mg_moins != 2:
        raise Arret("P5 : modificatif du 23/08/2023 : %d baisse(s) de la medecine generale lue(s), 2 attendues" % mg_moins)
    if "« 9 232 » pour la ligne : « Total » est remplacée par la référence : « 9 233 »" not in t14:
        raise Arret("P5 : modificatif du 14/09/2023 : total general 9 232 -> 9 233 introuvable")
    eff = {"mg_I": 0, "mg_II": 0, "total_I": 0, "total_II": 0}
    for m in R["modificatifs"]:
        for k, v in m["effet"].items():
            eff[k] += v
    if eff["mg_II"] != -mg_moins or eff["total_I"] != 1:
        raise Arret("P5 : effets declares des modificatifs != effets lus dans leur texte")
    mg = R["annexe_I"]["mg_total_imprime"] + eff["mg_I"] + R["annexe_II"]["mg_total_imprime"] + eff["mg_II"]
    tot = (R["annexe_I"]["total_general_imprime"] + eff["total_I"] + R["annexe_II"]["total_general_imprime"]
           + eff["total_II"])
    g.append("P5 : postes d'internat 2023-2024 (images du JO lues, %d CHU par annexe, sommes = totaux imprimes ; "
             "modificatifs du 23/08 et du 14/09/2023 appliques) : medecine generale %d, total %d" % (N_CHU, mg, tot))
    mg_I = R["annexe_I"]["mg_total_imprime"] + eff["mg_I"]
    mg_II = R["annexe_II"]["mg_total_imprime"] + eff["mg_II"]
    return {"mg": mg, "tot": tot, "part": 100 * mg / tot, "mg_I": mg_I, "mg_II": mg_II,
            "tot_I": R["annexe_I"]["total_general_imprime"] + eff["total_I"],
            "tot_II": R["annexe_II"]["total_general_imprime"] + eff["total_II"],
            "_ref": R["texte"] + ", modifié les 23 août et 14 septembre 2023", "_univ": R["annee_universitaire"]}


def postes_internat(S: dict, g: list) -> dict:
    """P1 : dans chaque annexe de chaque arrêté, 28 CHU lus et leur somme = total publié (médecine générale et total
    général). P2 : la part de la médecine générale ne progresse pas de la première à la dernière année, à la précision
    affichée (la prose dit « ne progresse pas »). P3 : postes de médecine générale et total en hausse chaque année (la
    prose dit « hausse »)."""
    res = {}
    for an, pages in S["postes"].items():
        lu = {}
        for col, ent in (("mg", entete_mg), ("tot", entete_total)):
            c = colonne_postes(pages, ent)
            for ax in ("I", "II"):
                x = c.get(ax)
                if not x or x["chu"] != N_CHU or x["somme"] != x["total"]:
                    raise Arret("P1 : arrete %s, annexe %s, colonne %s : %s (attendu %d CHU, somme = total publie)"
                                % (an, ax, col, x, N_CHU))
                lu["%s_%s" % (col, ax)] = x["total"]
        lu["mg"], lu["tot"] = lu["mg_I"] + lu["mg_II"], lu["tot_I"] + lu["tot_II"]
        lu["part"] = 100 * lu["mg"] / lu["tot"]
        res[an] = lu
    ans = sorted(res)
    if round(res[ans[-1]]["part"], 1) > round(res[ans[0]]["part"], 1):
        raise Arret("P2 : la part de la medecine generale progresse (%.1f -> %.1f %%) : « ne progresse pas » serait faux"
                    % (res[ans[0]]["part"], res[ans[-1]]["part"]))
    for a, b in zip(ans, ans[1:]):
        # P3 porte sur les années de la réforme (arrêtés lus par position) ; 2023 est un témoin d'avant (P6).
        if not (res[b]["mg"] > res[a]["mg"] and res[b]["tot"] > res[a]["tot"]):
            raise Arret("P3 : postes ouverts %s -> %s non en hausse (medecine generale %d -> %d, total %d -> %d)"
                        % (a, b, res[a]["mg"], res[b]["mg"], res[a]["tot"], res[b]["tot"]))
    g.append("P0-P3 : postes d'internat %s, %d CHU par annexe, somme = total publie ; medecine generale %s ; part %.1f -> %.1f %%"
             % ("/".join(ans), N_CHU, " -> ".join(str(res[a]["mg"]) for a in ans), res[ans[0]]["part"], res[ans[-1]]["part"]))
    # P6 (07/11/2026, Audit-19) : la prose dit que 2024 est une année creuse et que la hausse dépend du point de départ ;
    # elle dit aussi que la part de la médecine générale ne progresse pas depuis 2023.
    r23 = postes_2023(g)
    if not (r23["mg"] > res[ans[0]]["mg"] and r23["tot"] > res[ans[0]]["tot"]):
        raise Arret("P6 : 2023 n'est plus au-dessus de %s (medecine generale %d -> %d, total %d -> %d) : « annee creuse » serait faux"
                    % (ans[0], r23["mg"], res[ans[0]]["mg"], r23["tot"], res[ans[0]]["tot"]))
    if round(res[ans[-1]]["part"], 1) > round(r23["part"], 1):
        raise Arret("P6 : la part de la medecine generale progresse depuis 2023 (%.1f -> %.1f %%)" % (r23["part"], res[ans[-1]]["part"]))
    # P7 (13/12/2026, relecture R1, § 7 point 4) : « la part de la médecine générale a baissé chaque année » exige une
    # suite STRICTEMENT décroissante à la décimale affichée, de 2023-2024 à la dernière année (deux parts qui s'affichent
    # égales feraient lire une baisse que le lecteur ne voit pas).
    ordre = ["2023"] + ans
    parts = [round((r23 if a == "2023" else res[a])["part"], 1) for a in ordre]
    if not all(x > y for x, y in zip(parts, parts[1:])):
        raise Arret("P7 : part de la medecine generale non strictement decroissante a la decimale affichee : %s"
                    % ", ".join("%s %.1f" % (a, p) for a, p in zip(ordre, parts)))
    # P8 (13/12/2026, relecture R1, P2-12) : l'annexe II, que la lecture par position compte avec l'annexe I, est celle
    # des postes réservés aux signataires d'un contrat d'engagement de service public ; son intitulé est lu.
    for a in ans:
        if ANNEXE_CESP not in S["textes"]["postes_%s" % a]["texte"]:
            raise Arret("P8 : arrete %s : intitule de l'annexe II (contrat d'engagement de service public) introuvable" % a)
    g.append("P7-P8 : part de la medecine generale %s, strictement decroissante ; annexe II = postes CESP (intitule lu, %s)"
             % (" -> ".join("%.1f" % p for p in parts), "/".join(ans)))
    res["2023"] = r23
    return res


# ------------------------------------------------------------------ Cour des comptes, tableau n° 10 (lecture par position)
def cc_tableau10(W: list) -> dict:
    """Tableau n° 10 de la Cour des comptes (p. 65), lu par POSITION. Colonnes : les sous-en-têtes « ouverts/ » des cases
    « Postes ouverts/ pourvus », appariées à l'année d'en-tête isolée la plus proche (2017, 2025 ; les « 2017 » de « de
    2017 à 2025 » ont un voisin à moins de 25 px et sont écartés). Ligne : le libellé de la spécialité ; dans sa case, le
    nombre du haut = postes ouverts, celui du bas = postes pourvus. Un nombre à espace de milliers (« 3 593 ») est fait de
    mots voisins d'une même ligne : ils sont regroupés. Rend {"mg"|"tot": {2017|2025: (ouverts, pourvus)}}."""
    def ligne_de(w):
        return [v for v in W if abs(v[1] - w[1]) < 2 and v is not w]
    if not any(w[4] == "Tableau" and any(v[4] == "10" for v in ligne_de(w)) for w in W):
        raise Arret("CC0 : « Tableau n° 10 » introuvable page %d de la Cour des comptes" % CC_PAGE_T10)
    sous = [w for w in W if w[4] == "ouverts/"]
    cols = {}
    for w in W:
        if w[4] in ("2017", "2025") and all(v[0] > w[2] + 25 or v[2] < w[0] - 25 for v in ligne_de(w)):
            c = min(sous, key=lambda s: abs((s[0] + s[2]) / 2 - (w[0] + w[2]) / 2)) if sous else None  # brut-ok: position geometrique d'un mot dans la page du PDF, pas une valeur publiee
            if c is None or abs((c[0] + c[2]) / 2 - (w[0] + w[2]) / 2) > 30 or int(w[4]) in cols:
                raise Arret("CC0 : en-tete %s du tableau n° 10 sans colonne « ouverts/ » propre" % w[4])
            cols[int(w[4])] = (c[0] - 3, c[2] + 3)
    if sorted(cols) != [2017, 2025]:
        raise Arret("CC0 : colonnes 2017 et 2025 du tableau n° 10 non retrouvees (%s)" % sorted(cols))
    # nombres : mots de chiffres regroupés par ligne et par contiguïté (écart < 4 px)
    nums = sorted((w for w in W if re.fullmatch(r"\d+", w[4])), key=lambda w: (round(w[1]), w[0]))
    groupes = []
    for w in nums:
        gr = groupes[-1] if groupes else None
        if gr and abs(gr[-1][1] - w[1]) < 1 and 0 <= w[0] - gr[-1][2] < 4:
            gr.append(w)
        else:
            groupes.append([w])
    groupes = [(gr[0][0], gr[0][1], gr[-1][2], gr[0][3], int("".join(x[4] for x in gr))) for gr in groupes]
    out = {}
    for cle, (m1, m2) in (("mg", ("Médecine", "générale")), ("tot", ("Total", "général"))):
        lab = [w for w in W if w[4] == m1 and w[0] < 150 and any(v[4] == m2 for v in ligne_de(w))]
        if len(lab) != 1:
            raise Arret("CC0 : libelle « %s %s » trouve %d fois dans le tableau n° 10" % (m1, m2, len(lab)))
        yc = (lab[0][1] + lab[0][3]) / 2
        out[cle] = {}
        for an, (xa, xb) in cols.items():
            case = sorted((gr for gr in groupes if abs((gr[1] + gr[3]) / 2 - yc) < 16
                           and min(gr[2], xb) - max(gr[0], xa) > 0.5 * (gr[2] - gr[0])), key=lambda gr: gr[1])  # brut-ok: position geometrique d'un mot dans la page du PDF, pas une valeur publiee
            if len(case) != 2:
                raise Arret("CC0 : %s %s, %d : %d nombres dans la case (ouverts en haut, pourvus en bas attendus)"
                            % (m1, m2, an, len(case)))
            out[cle][an] = (case[0][4], case[1][4])
    return out


def controle_cc(S: dict, postes: dict, g: list) -> dict:
    """CC0 (archive et lecture), CC2 (témoin : la Cour et l'arrêté relu), CC1 (vacants cités = ouverts − pourvus)."""
    T = S["textes"]
    if T["cc"]["sha"] != CC_SHA:
        raise Arret("CC0 : %s n'est pas le PDF qui a ete lu (empreinte)" % CC_PDF)
    tab = cc_tableau10(S["cc_mots"])
    # CC2 — témoin de producteur : les postes ouverts de 2025 que la Cour publie (d'après les arrêtés d'ouverture et les
    # données de l'ONDPS) sont ceux de l'arrêté du 30/07/2025 relu par position, annexes I + II (CESP compris).
    for cle, quoi in (("mg", "medecine generale"), ("tot", "total general")):
        if tab[cle][2025][0] != postes["2025"][cle]:
            raise Arret("CC2 : postes ouverts 2025 (%s) : Cour des comptes %d, arrete 2025-2026 relu %d (annexes I + II) : "
                        "champ different ?" % (quoi, tab[cle][2025][0], postes["2025"][cle]))
    m = CC_VACANTS.search(T["cc"]["texte"])
    if not m or (m.group(2), m.group(4)) != ("2025", "2017"):
        raise Arret("CC1 : phrase de la Cour sur les postes vacants de medecine generale introuvable (citation alteree ?)")
    cites = {2025: int(m.group(1)), 2017: int(m.group(3))}
    for an, v in cites.items():
        ouv, pourv = tab["mg"][an]
        if ouv - pourv != v:
            raise Arret("CC1 : %d : la Cour cite %d postes vacants, son tableau n° 10 donne %d ouverts - %d pourvus = %d"
                        % (an, v, ouv, pourv, ouv - pourv))
    # CC4 — la note du tableau n° 7 et son tableau : postes ouverts de 2024 = anciennes épreuves + nouvelles épreuves.
    n7, t7 = CC_T7_NOTE.search(T["cc"]["texte"]), CC_T7_OUV.search(T["cc"]["texte"])
    if not n7 or not t7 or n7.group(1) != "2024":
        raise Arret("CC4 : note ou ligne « Postes ouverts » du tableau n° 7 de la Cour des comptes introuvable")
    anc_o, anc_p, nouv_o, nouv_p = (int(n7.group(k).replace(" ", "")) for k in (2, 3, 4, 5))
    ans7 = t7.group(1).split()
    v = t7.group(2).split()
    ouv7 = {int(a): int(v[2 * k] + v[2 * k + 1]) for k, a in enumerate(ans7)}
    if anc_o + nouv_o != ouv7.get(2024):
        raise Arret("CC4 : tableau n° 7, 2024 : %s postes ouverts, la note donne %d (anciennes epreuves) + %d (nouvelles) = %d"
                    % (ouv7.get(2024), anc_o, nouv_o, anc_o + nouv_o))
    # CC5 — témoin : les postes des nouvelles épreuves de 2024 sont ceux de l'arrêté du 7/07/2024 relu par position
    # (annexes I + II) ; les postes des anciennes épreuves n'y sont pas, et la page le dit au contact de ce total.
    if nouv_o != postes["2024"]["tot"]:
        raise Arret("CC5 : postes des nouvelles epreuves 2024 : Cour des comptes %d, arrete 2024-2025 relu %d (annexes I + II)"
                    % (nouv_o, postes["2024"]["tot"]))
    g.append("CC4-CC5 : tableau n° 7 (note), 2024 : %d postes ouverts (anciennes epreuves) + %d (nouvelles) = %d = tableau ; "
             "nouvelles epreuves = arrete 2024-2025 relu (%d)" % (anc_o, nouv_o, ouv7[2024], postes["2024"]["tot"]))
    np_tot = tab["tot"][2025][0] - tab["tot"][2025][1]
    g.append("CC0-CC2 : Cour des comptes, tableau n° 10 lu par position (medecine generale 2017 %d/%d, 2025 %d/%d ; total "
             "2025 %d/%d) ; vacants cites %d et %d = ouverts - pourvus ; 2025 = arrete relu (medecine generale %d, total %d)"
             % (tab["mg"][2017] + tab["mg"][2025] + tab["tot"][2025] + (cites[2017], cites[2025], postes["2025"]["mg"],
                                                                       postes["2025"]["tot"])))
    return {"tab": tab, "vac": cites, "anc_2024": (anc_o, anc_p), "part_mg_2025": 100 * cites[2025] / tab["mg"][2025][0],
            "part_mg_2017": 100 * cites[2017] / tab["mg"][2017][0], "part_np_tot_2025": 100 * np_tot / tab["tot"][2025][0]}


# ------------------------------------------------------------------ DREES RPPS : médecins et généralistes actifs
def rpps_series(S: dict, g: list) -> dict:
    """R1 (lecture), R2 (« n'a pas augmenté »), R3 (« augmente de N % »)."""
    h = S["rpps"][0]
    rows = {(r[1], r[2]): r for r in S["rpps"][1:]}
    ans = [lt.annee(c.replace("effectif_", "")) for c in h if c.startswith("effectif_")]
    if ans != RPPS_ANS:
        raise Arret("R1 : annees de l'extrait RPPS %s, attendu 2012-2026 contigues" % ans)
    out = {}
    for cle, k in (("ens", ("00-Ensemble", "0-Ensemble")), ("mg", ("00-Ensemble", "1-Médecine générale"))):
        r = rows.get(k)
        if r is None:
            raise Arret("R1 : ligne %s absente de l'extrait RPPS" % (k,))
        out[cle] = {}
        for a in RPPS_ANS:
            v = lt.entier(r[h.index("effectif_%d" % a)])
            if v is None:
                raise Arret("R1 : %s, %d : effectif absent ou non entier (%r)" % (k[1], a, r[h.index("effectif_%d" % a)]))
            out[cle][a] = v
    if norm(RPPS_NOTE_2024) not in S["rpps_note"]:
        raise Arret("R1 : note du « Lisez-moi » sur 2024 (activite reconstituee) absente de l'extrait : la figure la cite")
    mg, ens = out["mg"], out["ens"]
    a0, a1 = RPPS_ANS[0], RPPS_ANS[-1]
    if not mg[a1] <= mg[a0]:
        raise Arret("R2 : generalistes actifs %d -> %d (%d-%d) : « n'a pas augmente » serait faux" % (mg[a0], mg[a1], a0, a1))
    hausse = 100 * (ens[a1] / ens[a0] - 1)
    if not (ens[a1] > ens[a0] and lg.affichee(hausse, 0) >= 1):
        raise Arret("R3 : ensemble des medecins actifs %d -> %d (%+.2f %%) : « augmente de N %% » serait faux"
                    % (ens[a0], ens[a1], hausse))
    g.append("R1-R3 : DREES RPPS %d-%d, 2 x %d effectifs entiers ; generalistes %d -> %d (%+.2f %%), ensemble %d -> %d "
             "(+%.2f %%)" % (a0, a1, len(RPPS_ANS), mg[a0], mg[a1], 100 * (mg[a1] / mg[a0] - 1), ens[a0], ens[a1], hausse))
    return {"ens": ens, "mg": mg, "hausse_ens": hausse, "var_mg": 100 * (mg[a1] / mg[a0] - 1),
            "idx_ens": {a: 100 * ens[a] / ens[a0] for a in RPPS_ANS}, "idx_mg": {a: 100 * mg[a] / mg[a0] for a in RPPS_ANS},
            "an_min_mg": lg.extremum(RPPS_ANS, mg.get, 0, maxi=False)}


# ------------------------------------------------------------------ objectif 2026-2030 contre les admis de 2025
def objectif_annuel(S: dict, o: dict, g: list) -> dict:
    """O1 (division exacte, valeur annualisée imprimée), O2 (« dépasse »)."""
    A = S["onp"]["2026"]
    nans = A["periode"][1] - A["periode"][0] + 1
    if A["min"] % nans:
        raise Arret("O1 : seuil minimal %d / %d ans = %.1f, non entier : la phrase devrait dire l'arrondi"
                    % (A["min"], nans, A["min"] / nans))
    par_an = A["min"] // nans
    if par_an != A["annualise"]:
        raise Arret("O1 : %d / %d = %d, l'annexe I de l'arrete imprime %d par an" % (A["min"], nans, par_an, A["annualise"]))
    adm = o["admis_medecine"]["2025"]
    if not lg.depasse(par_an, adm, 0):
        raise Arret("O2 : objectif %d par an, admis 2025 %d : « depasse » serait faux" % (par_an, adm))
    ecart = 100 * (par_an / adm - 1)
    g.append("O1-O2 : objectif 2026-2030 %d / %d ans = %d par an (= annexe I) ; admis 2025 %d ; ecart +%.2f %%"
             % (A["min"], nans, par_an, adm, ecart))
    return {"par_an": par_an, "ans": nans, "ecart": ecart}


# ------------------------------------------------------------------ calcul et gardes de valeur et de temps
def mot_avant(texte: str, unite: str, apres: str) -> int:
    m = re.search(r"\b(%s) %s" % ("|".join(MOTS), unite), texte[texte.find(apres):] if apres in texte else "")
    if not m:
        raise Arret("D1 : « %s » introuvable après « %s »" % (unite, apres[:40]))
    return MOTS[m.group(1)]


def date_lue(texte: str, motif: str, quoi: str) -> dt.date:
    m = re.search(motif, texte)
    if not m or m.group(2) not in MOIS:
        raise Arret("%s introuvable" % quoi)
    return dt.date(int(m.group(3)), MOIS.index(m.group(2)) + 1, int(m.group(1)))  # brut-ok: numero du mois


def calculer(S: dict) -> tuple[dict, list[str]]:
    g, T = [], S["textes"]
    for k, (h, etat, debut) in LEGI.items():
        if T[k]["etat"] != etat:
            raise Arret("G0 : %s : etat %s, attendu %s" % (k, T[k]["etat"], etat))
        if debut and str(T[k]["debut"]) != debut:
            raise Arret("G0 : %s : version du %s, attendue du %s" % (k, T[k]["debut"], debut))
    lois = {}
    for k, num in LOIS_631.items():
        m = [re.search(r"LOI n° ?(%s) du (\d+) (\w+) (\d{4})" % re.escape(num), l.replace("n°", "n° ")) for l in T[k]["lois"]]
        m = [x for x in m if x]
        if not m:
            raise Arret("G0 : %s : loi modificatrice n° %s absente de la reponse" % (k, num))
        lois[k] = (num, dt.date(int(m[0].group(4)), MOIS.index(m[0].group(3)) + 1, int(m[0].group(2))))  # brut-ok: numero du mois
    g.append("G0 : %d reponses Legifrance (empreinte, etat, version) ; lois modificatrices de L631-1 lues : %s"
             % (len(LEGI), ", ".join(v[0] for v in lois.values())))
    a13 = T["arrete_2013"]["texte"]
    s1 = mot_avant(a13, "semestres", "sanctionne le premier cycle")
    s2 = mot_avant(a13, "semestres", "sanctionne le deuxième cycle")
    mg = mot_avant(T["L632-2"]["texte"], "années", "pour la spécialité de médecine générale")
    m37 = re.search(r"s'applique aux étudiants qui commencent ce troisième cycle à la rentrée de l'année universitaire (\d{4})\.",
                    T["art37"]["texte"])
    if not m37:
        raise Arret("D1 : application aux entrants d'une rentree introuvable dans l'art. 37")
    an_reforme = int(m37.group(1))
    duree = s1 / 2 + s2 / 2 + mg
    duree_adm = (s1 - 2) / 2 + s2 / 2 + mg   # admission en deuxième année : une année (deux semestres) déjà faite
    if "deuxième et troisième années de premier cycle" not in T["L631-1"]["texte"]:
        raise Arret("D1 : niveau des capacites d'accueil (deuxieme annee) introuvable dans L631-1")
    g.append("D1 : cursus MG = %d + %d semestres + %d annees = %g ans depuis la 1re annee, %g depuis l'admission en 2e annee "
             "(entrants en 3e cycle a partir de la rentree %d)" % (s1, s2, mg, duree, duree_adm, an_reforme))
    if "supervisée" not in T["L632-2"]["texte"] or "autonomie supervisée" not in T["R6153-1-2"]["texte"]:
        raise Arret("D1 : autonomie supervisee introuvable")
    a6 = T["art6"]["texte"]
    m6 = re.search(r"élu pour (\w+) ans", a6)
    if not m6:
        raise Arret("D2 : duree du mandat introuvable dans l'art. 6")
    mandat = MOTS[m6.group(1)]
    try:
        cen.citer("6", CIT_ART6_EN)
    except ValueError as e:
        raise Arret("D2 : %s" % e)
    if "five years" not in CIT_ART6_EN or mandat != 5:
        raise Arret("D2 : duree du mandat differente entre le texte francais et la traduction")
    g.append("D2 : mandat %d ans (FR Legifrance, EN Conseil constitutionnel)" % mandat)
    # Comparaison d'ÉCHELLE seulement (contre-expertise PRO-20261006-130420, P1) : « soit N fois la durée d'un mandat ».
    rapport = duree / mandat
    if rapport != int(rapport) or int(rapport) > 16:
        raise Arret("D3 : cursus %g ans / mandat %d ans = %g : la phrase « N fois la durée d'un mandat » serait fausse" % (duree, mandat, rapport))
    nmax = int(rapport)
    if duree_adm != int(duree_adm):
        raise Arret("D3 : duree depuis l'admission non entiere (%g)" % duree_adm)
    g.append("D3 : cursus = %d fois la duree d'un mandat (comparaison d'echelle)" % nmax)
    # ---- témoin daté (T1, T3, T4)
    loi = date_lue(T["art37"]["titre"], r"LOI n° 2022-1616 du (\d+) (\w+) (\d{4}) de financement de la sécurité sociale pour 2023",
                   "T1 : date et nature de la loi n° 2022-1616")
    debut = date_lue(T["instr"]["texte"], r"concernera dès le (\d+) (\w+) (\d{4}) pour la première fois les étudiants inscrits "
                     r"dans le diplôme d'études spécialisées \(DES\) de médecine générale d'une durée de quatre ans",
                     "T1 : date de la premiere phase de consolidation dans l'instruction")
    if T["instr"]["sha"] != INSTR_SHA:
        raise Arret("T1 : l'instruction n'est pas celle qui a ete lue (empreinte)")
    if an_reforme + (mg - 1) != debut.year:
        raise Arret("T1 : la premiere quatrieme annee (%d) ne tombe pas %d + %d ans apres la rentree d'application"
                    % (debut.year, an_reforme, mg - 1))
    # La date passée ne prouve rien : elle change seulement la forme exigée des phrases (T3, dans prose()).
    S["passee"] = S["aujourdhui"] >= debut
    fin = debut.replace(year=debut.year + 1) - dt.timedelta(days=1)
    quatre = loi.replace(year=loi.year + 4)
    limite = loi.replace(year=loi.year + mandat)
    if not debut < quatre:
        raise Arret("T4 : « moins de quatre ans » faux : loi %s, premiere phase de consolidation %s" % (loi, debut))
    if not (loi.replace(year=loi.year + 4) < fin < limite):
        raise Arret("T4 : « près de cinq ans » faux (inegalite stricte) : loi %s, fin au plus tot %s, limite %s" % (loi, fin, limite))
    g.append("T1-T4 : loi %s -> premiere phase de consolidation prevue %s (rentree %d + %d) -> fin au plus tot %s, < %s"
             % (loi, debut, an_reforme, mg - 1, fin, limite))
    d = S["dd76"]
    if sorted(d) != list(range(1972, 2021)):
        raise Arret("D4 : serie DREES non contigue 1972-2020")
    amin = lg.extremum(d, d.get, 0, maxi=False)
    if not d[1972] / d[amin] > 2:
        raise Arret("D4 : « divisees par plus de deux » faux")
    g.append("D4 : minimum %d (%d places), 1972 / minimum = %.2f" % (amin, d[amin], d[1972] / d[amin]))
    q = S["ondps"]["quinquennaux_figure2"]
    ecarts = {}
    for per, v in q.items():
        a0, a1 = map(int, per.split("-"))
        ecarts[per] = sum(d[a] for a in range(a0, a1 + 1)) - v
    for per in ("2001-2005", "2006-2010", "2011-2015"):
        if ecarts[per] != 0:
            raise Arret("D5 : somme DREES %s != total ONDPS (ecart %d)" % (per, ecarts[per]))
    g.append("D5 : DREES = ONDPS sur 2001-2015 ; ecart publie 2016-2020 : %+d" % ecarts["2016-2020"])
    o = S["ondps"]
    # Témoin croisé : l'objectif 2021-2025 que l'ONDPS rapporte est celui de l'arrêté lu au Journal officiel.
    if ARRETES_ONP["2021"]["central"] != o["onp_2021_2025"]:
        raise Arret("D6 ter : ONP 2021-2025 de l'ONDPS (%d) != objectif de l'arrete du 13/09/2021 (%d)"
                    % (o["onp_2021_2025"], ARRETES_ONP["2021"]["central"]))
    if not ARRETES_ONP["2021"]["min"] < ARRETES_ONP["2021"]["central"] < ARRETES_ONP["2021"]["max"]:
        raise Arret("D6 ter : bornes de l'arrete de 2021 incoherentes")
    if S["pdf_sha"] != o["sha256_pdf"]:
        raise Arret("D6 : le PDF n'est pas celui de la transcription")
    if sum(o["admis_medecine"].values()) != o["total_admis_2021_2025"]:
        raise Arret("D6 : somme des admis transcrits != total imprime")
    tp = S["texte_pdf"]
    for v in (o["total_admis_2021_2025"], o["admis_medecine"]["2025"], o["capacites_2025"], o["onp_2021_2025"]):
        if fr(v).replace("\u00a0", " ") not in tp:
            raise Arret("D6 : %d absent du texte du PDF" % v)
    hausse = round(100 * (o["total_admis_2021_2025"] / q["2016-2020"] - 1))
    m27 = re.search(r"soit (\d+) % par rapport à la période quinquennale précédente", tp)
    m87 = re.search(r"(\d+ \d{3}) places sur la période 2016-2020", tp)
    if not m27 or not m87:
        raise Arret("D6 bis : hausse quinquennale ou moyenne 2016-2020 introuvable dans le texte du PDF")
    if hausse != int(m27.group(1)) or round(q["2016-2020"] / 5, -2) != int(m87.group(1).replace(" ", "")):
        raise Arret("D6 bis : total 2016-2020 transcrit (%d) incompatible avec le texte du PDF (%s %%, %s places par an)"
                    % (q["2016-2020"], m27.group(1), m87.group(1)))
    somme_drees = q["2016-2020"] + ecarts["2016-2020"]
    if round(100 * (o["total_admis_2021_2025"] / somme_drees - 1)) == hausse:
        raise Arret("D6 bis : la somme DREES 2016-2020 redonne aussi %d %% : « seul le total ONDPS redonne » serait faux" % hausse)
    g.append("D6 : admis 2021-2025 (%d), capacites 2025, ONP (%d) controles par la somme et par le texte du PDF ; D6 bis : "
             "total 2016-2020 (%d) compatible avec « %s %% » et « %s places »" % (o["total_admis_2021_2025"], o["onp_2021_2025"],
                                                                                q["2016-2020"], m27.group(1), m87.group(1)))
    h = S["rpps"][0]
    rows = {(r[1], r[2]): r for r in S["rpps"][1:]}
    i12, i26 = h.index("effectif_2012"), h.index("effectif_2026")
    tot, etr = rows[("00-Ensemble", "0-Ensemble")], rows[("99-Etranger", "0-Ensemble")]
    p12, p26 = 100 * int(etr[i12]) / int(tot[i12]), 100 * int(etr[i26]) / int(tot[i26])
    if not p26 > p12:
        raise Arret("D7 : part des diplomes a l'etranger non croissante")
    g.append("D7 : diplome a l'etranger %.1f %% (2012) -> %.1f %% (2026), stock" % (p12, p26))
    postes = postes_internat(S, g)
    cc = controle_cc(S, postes, g)
    rp = rpps_series(S, g)
    obj = objectif_annuel(S, o, g)
    # P4 : « agit dans le mandat » et « plus tôt que l'objectif national » (paragraphe des postes d'internat). Elle ne peut
    # pas mordre seule (aucune mutation propre) : duree_adm = 5 + mg par construction (D1), et un internat égal au mandat
    # ferait d'abord échouer D3 (rapport non entier). Elle rend explicite la condition dont dépend la phrase.
    if not (mg < mandat and mg < duree_adm):
        raise Arret("P4 : internat (%d ans) non plus court que le mandat (%d) et que le cursus depuis l'admission (%d)"
                    % (mg, mandat, duree_adm))
    # DJ1 (14/12/2026) : affectations de docteurs juniors de médecine générale à l'issue du troisième tour de l'appariement,
    # données par le CNGE (Egora, 16/10) et reprises par la Conférence des doyens (APMnews, 04/11) : le même nombre dans les
    # deux sources, moins d'affectés que de participants. Une déclaration rapportée, pas un effectif constaté (la page le dit).
    m1 = re.search(r"(\d[\d ]*) DJ de médecine générale ont été affectés sur les (\d[\d ]*) participants", T["egora"]["texte"])
    m2 = re.search(r"(\d[\d ]*) docteurs juniors ont été affectés", T["vidal"]["texte"])
    if not m1 or not m2:
        raise Arret("DJ1 : nombre d'affectations de docteurs juniors illisible dans les extraits de presse")
    dj_aff, dj_part, dj_aff2 = (int(x.replace(" ", "")) for x in (m1.group(1), m1.group(2), m2.group(1)))
    if dj_aff != dj_aff2 or not dj_aff < dj_part:
        raise Arret("DJ1 : affectations %d (CNGE) et %d (doyens), participants %d : sources discordantes ou incoherentes"
                    % (dj_aff, dj_aff2, dj_part))
    g.append("DJ1 : %d docteurs juniors de medecine generale affectes sur %d participants (CNGE, Egora 16/10) ; meme nombre "
             "chez les doyens (APMnews, 04/11)" % (dj_aff, dj_part))
    r = {"postes": postes, "s1": s1, "s2": s2, "mg": mg, "duree": duree, "duree_adm": duree_adm, "mandat": mandat, "nmax": nmax, "dd76": d,
         "amin": amin, "ecarts": ecarts, "ondps": o, "etr12": int(etr[i12]), "tot12": int(tot[i12]), "etr26": int(etr[i26]),
         "tot26": int(tot[i26]), "p12": p12, "p26": p26, "an_reforme": an_reforme, "loi": loi, "debut": debut, "fin": fin,
         "lois631": lois, "versions631": {k: (T[k]["debut"], T[k]["fin"]) for k in LEGI if k.startswith("L631-1")},
         "cc": cc, "rpps": rp, "obj": obj, "dj": {"aff": dj_aff, "part": dj_part}}
    return r, g


# 14/12/2026 (A_ARBITRER § 7) : affectations de docteurs juniors, déclarées et rapportées par la presse (garde DJ1).
PRESSE_DJ = {"egora": ("presse_egora_2026-10-16_docteurs_juniors_extrait.txt",
                       "Egora, 16/10/2026, données du Collège national des généralistes enseignants (CNGE)"),
             "vidal": ("presse_vidal_apm_2026-11-05_docteurs_juniors_extrait.txt",
                       "Vidal, 05/11/2026, d'après APMnews du 04/11/2026 (Conférence des doyens de médecine)")}
CITATIONS = {  # clé -> (texte source, citation exacte). Vérifiées mot pour mot (garde D1 bis) ; la page les affiche par jeton.
    "cit_cycle1": ("arrete_2013", "Le diplôme de formation générale en sciences médicales sanctionne le premier cycle ; il comprend six semestres de formation"),
    "cit_cycle2": ("arrete_2013", "Le diplôme de formation approfondie en sciences médicales, défini au présent arrêté, sanctionne le deuxième cycle ; il comprend six semestres de formation"),
    "cit_mg": ("L632-2", "qui, pour la spécialité de médecine générale, est d'une durée de quatre années"),
    "cit_37": ("art37", "La durée du troisième cycle des études de médecine pour la spécialité de médecine générale mentionnée au 2° du I s'applique aux étudiants qui commencent ce troisième cycle à la rentrée de l'année universitaire 2023."),
    "cit_art6a": ("art6", "Le Président de la République est élu pour cinq ans au suffrage universel direct."),
    "cit_supervision": ("L632-2", "La dernière année du diplôme d'études spécialisées de médecine générale est effectuée en stage, sous un régime d'autonomie supervisée"),
    "cit_ambu": ("L632-2", "dans des lieux agréés en pratique ambulatoire dans lesquels exercent un ou plusieurs médecins généralistes et en priorité dans les zones mentionnées au 1° de l'article L. 1434-4 du code de la santé publique"),
    "cit_derog": ("L632-2", "A titre exceptionnel et par dérogation au premier alinéa du présent II, un stage peut être réalisé en milieu hospitalier ou extrahospitalier au cours de la dernière année du diplôme d'études spécialisées de médecine générale."),
    "cit_zones": ("L1434-4", "Les zones caractérisées par une offre de soins insuffisante ou par des difficultés dans l'accès aux soins"),
    "cit_dj1": ("R6153-1-2", "Les actes réalisés sous ce régime le sont par le docteur junior seul."),
    "cit_dj3": ("R6153-1-2", "La supervision est assurée par un praticien auquel le docteur junior peut avoir recours à tout moment de son exercice, conformément aux tableaux de service."),
    "cit_dj2": ("R6153-1-2", "Le docteur junior exerce ses fonctions par délégation et sous la responsabilité du praticien dont il relève."),
    "cit_dd76_objet": ("dd76_pdf", "ce levier ne peut affecter la situation démographique qu’avec un délai équivalent à la durée des études concernées"),
    "cit_dd76": ("dd76_pdf", "il faut ainsi compter de cinq à dix ans (respectivement pour le cas des sages-femmes et des médecins) pour qu’une politique axée sur ce levier ne commence à produire ses effets"),
    "cit_631_cap": ("L631-1", "Les capacités d'accueil des formations en deuxième et troisième années de premier cycle sont déterminées annuellement par les universités."),
    "cit_631_obj": ("L631-1", "Ces objectifs pluriannuels, qui tiennent compte des besoins de santé du territoire en priorité, puis des capacités de formation, sont arrêtés par l'université sur avis conforme des conseils territoriaux de santé concernés et de l'agence régionale de santé ou des agences régionales de santé concernées."),
    "cit_631_onp": ("L631-1", "Les objectifs pluriannuels d'admission en première année du deuxième cycle sont définis au regard d'objectifs nationaux pluriannuels relatifs au nombre de professionnels à former établis par l'Etat"),
    "cit_631_hausse": ("L631-1", "cette dernière peut être appelée à mettre en œuvre des mesures visant à accroître ses capacités d'accueil"),
    "cit_631_2020": ("L631-1_2020", "Ces objectifs pluriannuels, qui tiennent compte des capacités de formation et des besoins de santé du territoire, sont arrêtés par l'université sur avis conforme de l'agence régionale de santé ou des agences régionales de santé concernées."),
    "cit_631_2023": ("L631-1_2023", "qui tiennent compte des besoins de santé du territoire en priorité, puis des capacités de formation"),
    "cit_631_2010": ("L631-1_2010", "Les ministres chargés de l'enseignement supérieur et de la santé déterminent par voie réglementaire"),
    "cit_631_2010b": ("L631-1_2010", "Le nombre des étudiants admis dans chacune des filières à l'issue de la première année des études de santé"),
    "cit_631_2004": ("L631-1_2004", "Le nombre des étudiants admis ainsi que les modalités de leur admission, à la fin de la première année du premier cycle, à poursuivre des études médicales, odontologiques, de sage-femme ou pharmaceutiques sont fixés, chaque année"),
    "cit_ondps_sat": ("ondps", "Les capacités d'accueil ont été quasiment saturées sur la période."),
    "cit_ondps_2026": ("ondps", "Pour la rentrée 2026, les UFR n'anticipent pas d'augmentation de capacités d'accueil (0 % d'augmentation)."),
    "cit_ondps_9_11": ("ondps", "des professionnels en exercice 9 à 11 ans plus tard selon la durée de la formation"),
    "cit_ondps_nc": ("ondps", "Il s'agit de la somme sur 5 ans (2016-2020) des effectifs du numerus clausus total, qui comprend les passerelles."),
    "cit_ondps_2630": ("ondps", "travaux préparatoires à la conférence nationale qui devra proposer les objectifs nationaux pluriannuels"),
    "cit_instr_interne": ("instr", "L'étudiant de troisième cycle, exerçant sous le statut d'interne, effectue des stages qui se déroulent en milieu hospitalier et en milieu ambulatoire, afin de découvrir la prise en charge globale du patient et de commencer à développer une autonomie progressive, toujours sous supervision étroite."),
    "cit_instr_amb": ("instr", "principalement en médecine ambulatoire"),
    "cit_instr_diplome": ("instr", "À l'issue de cette quatrième année, la formation est validée par l'obtention du DES de médecine générale."),
    # passe B2 (12/10/2026) : réponses aux questions du panel « après » et niveau d'admission des admis de l'ONDPS
    "cit_instr_sup": ("instr", "toujours sous supervision étroite"),
    "cit_631_moyens": ("L631-1", "en particulier en matière de moyens financiers et humains dégagés notamment par l'Etat"),
    "cit_631_pass": ("L631-1", "peuvent être admis en deuxième ou en troisième année du premier cycle"),
    "cit_ondps_cae1": ("ondps", "à partir de la 2ème ou 3ème année du 1er cycle"),
    "cit_ondps_onp_pass": ("ondps", "l'ONP comprend les admis de passerelles"),
    # 13/12/2026 : Cour des comptes, Le troisième cycle des études de médecine, p. 65 (médecine générale) et p. 62
    # 14/12/2026 : affectations de docteurs juniors (DJ1), CNGE puis Conférence des doyens
    "cit_dj_cnge": ("egora", "À l'issue du troisième tour organisé mi-septembre, 2 535 DJ de médecine générale ont été affectés sur les 2 568 participants à la procédure"),
    "cit_dj_doyens": ("vidal", "2 535 docteurs juniors ont été affectés"),
    "cit_cc_vacants": ("cc", "le nombre de postes ouverts non pourvus a fortement diminué (43 postes en 2025, soit moins de 1 % des postes, contre 207 postes vacants en 2017)"),
    "cit_cc_surnombre": ("cc", "L’ouverture d’un nombre de postes supérieur au nombre de candidats a pour objectif de laisser une marge de choix à tous les candidats, y compris ceux en bas de classement."),
}


def citations(T: dict) -> dict:
    out = {}
    for k, (src, c) in CITATIONS.items():
        if norm(c) not in T[src]["texte"]:
            raise Arret("D1 bis : citation %s absente du texte %s : %r" % (k, src, c[:60]))
        out[k] = c
    for k, tr in TR.items():
        if k not in out:
            raise Arret("D1 ter : traduction %s sans original" % k)
        if not nombres(tr) <= nombres(out[k]):
            raise Arret("D1 ter : %s : nombres de la traduction absents de l'original : %s" % (k, nombres(tr) - nombres(out[k])))
    return out


def loi_txt(num_date, lang):
    num, d = num_date
    return ("loi n° %s du %s" % (num, date_fr(d))) if lang == "fr" else ("Law no. %s of %s" % (num, date_en(d)))


def affichage(r: dict, lang: str = "fr") -> dict:
    o = r["ondps"]
    q = o["quinquennaux_figure2"]
    n = fr if lang == "fr" else en
    D = date_fr if lang == "fr" else date_en
    nfois = lg.lettres(r["nmax"], lang) + " fois" if lang == "fr" else \
        {1: "once", 2: "twice", 3: "three times"}.get(r["nmax"], lg.lettres(r["nmax"], "en") + " times")
    v = r["versions631"]
    return {
        "duree": lg.lettres(int(r["duree"]), lang), "duree_chiffre": "%d" % r["duree"],
        "duree_adm": lg.lettres(int(r["duree_adm"]), lang), "mandat": lg.lettres(r["mandat"], lang),
        "nmax": lg.lettres(r["nmax"], lang), "nfois": nfois,
        "ecart_pct": n(100 * abs(r["ecarts"]["2016-2020"]) / q["2016-2020"], 1),
        "cycle1": lg.lettres(r["s1"], lang), "cycle2": lg.lettres(r["s2"], lang), "mg": lg.lettres(r["mg"], lang),
        "an_reforme": str(r["an_reforme"]), "loi_date": D(r["loi"]), "debut_conso": D(r["debut"]),
        "fin_min": saison(r["fin"], lang),
        "moins_quatre": "moins de quatre ans" if lang == "fr" else "less than four years",
        "pres_cinq": "près de cinq ans" if lang == "fr" else "almost five years",
        "d631_2020": D(v["L631-1_2020"][0]), "d631_2023": D(v["L631-1_2023"][0]), "d631_2025": D(v["L631-1"][0]),
        "loi631_2020": loi_txt(r["lois631"]["L631-1_2020"], lang), "loi631_2023": loi_txt(r["lois631"]["L631-1_2023"], lang),
        "loi631_2025": loi_txt(r["lois631"]["L631-1"], lang),
        "an_min": str(r["amin"]), "places_min": n(r["dd76"][r["amin"]]), "places_1972": n(r["dd76"][1972]),
        "places_2020": n(r["dd76"][2020]), "rapport_baisse": n(r["dd76"][1972] / r["dd76"][r["amin"]], 1),
        "admis_2025": n(o["admis_medecine"]["2025"]), "capacites_2025": n(o["capacites_2025"]),
        "admis_2021_2025": n(o["total_admis_2021_2025"]), "onp": n(o["onp_2021_2025"]),
        "onp_min": n(ARRETES_ONP["2021"]["min"]), "onp_max": n(ARRETES_ONP["2021"]["max"]),
        "onp_2630_min": n(ARRETES_ONP["2026"]["min"]),
        "admis_2016_2020": n(q["2016-2020"]),
        "hausse_quinquennale": n(100 * (o["total_admis_2021_2025"] / q["2016-2020"] - 1), 0),
        "hausse_drees": n(100 * (o["total_admis_2021_2025"] / (q["2016-2020"] + r["ecarts"]["2016-2020"]) - 1), 0),
        "ecart_2016_2020": n(abs(r["ecarts"]["2016-2020"])),
        **{"pg_%s_%s" % (k, an[2:]): n(v) if k != "part" else n(v, 1)
           for an, P in r["postes"].items() for k, v in P.items() if k in ("mg", "tot", "part")},
        **{"pg_an_%s" % an[2:]: POSTES[an][4] for an in POSTES}, "pg_an_23": "2023-2024",
        "pg_hausse_mg": n(r["postes"][max(POSTES)]["mg"] - r["postes"][min(POSTES)]["mg"]),
        "pg_hausse_mg_23": n(r["postes"][max(POSTES)]["mg"] - r["postes"]["2023"]["mg"]),
        "pg_hausse_mg_pct": n(100 * (r["postes"][max(POSTES)]["mg"] / r["postes"][min(POSTES)]["mg"] - 1), 1),
        "pg_hausse_mg_23_pct": n(100 * (r["postes"][max(POSTES)]["mg"] / r["postes"]["2023"]["mg"] - 1), 1),
        "pg_internat": lg.lettres(r["mg"], lang),
        "etr_p12": n(r["p12"], 1), "etr_p26": n(r["p26"], 1), "etr_26": n(r["etr26"]), "tot_26": n(r["tot26"]),
        # 13/12/2026 (relecture R1 du lot promesses-d, § 7 points 3 à 5 ; recherche F3) : Cour des comptes (CC0-CC2),
        # généralistes actifs (R1-R3), objectif par an (O1-O2), parts de la médecine générale (P7), postes CESP (P8).
        "cc_ouv_2017": n(r["cc"]["tab"]["mg"][2017][0]), "cc_pourv_2017": n(r["cc"]["tab"]["mg"][2017][1]),
        "cc_ouv_2025": n(r["cc"]["tab"]["mg"][2025][0]), "cc_pourv_2025": n(r["cc"]["tab"]["mg"][2025][1]),
        "cc_vac_2017": n(r["cc"]["vac"][2017]), "cc_vac_2025": n(r["cc"]["vac"][2025]),
        # postes ouverts en 2024 aux étudiants des anciennes épreuves classantes (Cour, tableau n° 7, note ; CC4-CC5)
        "cc_ouv_anc_2024": n(r["cc"]["anc_2024"][0]),
        # la part que la Cour arrondit en « moins de 1 % » dans sa phrase (son tableau imprime « 1 % ») : à donner à côté
        # de la citation (garde CC3)
        "cc_vac_pct_2017": n(r["cc"]["part_mg_2017"], 1), "cc_vac_pct_2025": n(r["cc"]["part_mg_2025"], 1),
        "obj_an": n(r["obj"]["par_an"]), "obj_vs_admis_pct": n(r["obj"]["ecart"], 0),
        "dj_affectes": n(r["dj"]["aff"]), "dj_participants": n(r["dj"]["part"]),
        "postes_tot_2526": n(r["postes"]["2025"]["tot"]),
        **{"mg_part_%s%s" % (an[2:], str(int(an) + 1)[2:]): n(r["postes"][an]["part"], 1) for an in r["postes"]},
        "postes_cesp_mg_2627": n(r["postes"]["2026"]["mg_II"]),
        "mg_2012": n(r["rpps"]["mg"][2012]), "mg_2026": n(r["rpps"]["mg"][2026]),
        "med_2012": n(r["rpps"]["ens"][2012]), "med_2026": n(r["rpps"]["ens"][2026]),
        "med_hausse_pct": n(r["rpps"]["hausse_ens"], 0), "mg_var_pct": lg.signe(r["rpps"]["var_mg"], 1, lang),
        # 17/11/2026 (lot promesses-b, relecture P2-16) : date de la dernière lecture (communiqué de l'ARS PACA), et les
        # arrêtés des objectifs nationaux, absents de la liste ; 13/12/2026 : Cour des comptes et fichier de la DREES relu
        "releve_le": ("13/12/2026 (textes lus sur Légifrance les 05, 06, 11 et 12/10/2026 ; instruction du 21 mai 2026 ; DREES, "
                      "2 juillet 2026, fichier relu le 13/12/2026 ; ONDPS, 19 décembre 2025 ; arrêtés des objectifs nationaux "
                      "du 13 septembre 2021 et du 16 octobre 2026 ; arrêtés de postes d'internat, JO de 2023 à 2026, ceux de "
                      "2023 lus le 07/11/2026 ; ARS Provence-Alpes-Côte d'Azur, communiqué du 4 novembre 2026, lu le "
                      "17/11/2026 ; Cour des comptes, Le troisième cycle des études de médecine, juillet 2026, lu le "
                      "13/12/2026)") if lang == "fr" else
                     ("13 December 2026 (texts read on Légifrance on 5, 6, 11 and 12 October 2026; instruction of 21 May 2026; "
                      "DREES, 2 July 2026, file re-read on 13 December 2026; ONDPS, 19 December 2025; orders setting the "
                      "national targets of 13 September 2021 and 16 October 2026; orders on residency posts, Journal officiel "
                      "2023 to 2026, those of 2023 read on 7 November 2026; regional health agency of Provence-Alpes-Côte "
                      "d'Azur, press release of 4 November 2026, read on 17 November 2026; Cour des comptes, Le troisième "
                      "cycle des études de médecine, July 2026, read on 13 December 2026)"),
    }


# Objectifs nationaux pluriannuels (médecine), valeurs TRANSCRITES des arrêtés, lus sur Légifrance par navigateur le
# 05/11/2026 (Légifrance refuse les scripts) : arrêté du 13/09/2021 (JORFTEXT000044053576, JORF n° 0217 du 17/09/2021),
# art. 2, 1° : « est défini à 51 505 et encadré par un seuil minimal d'évolution fixé à 48 850 et un seuil maximal
# d'évolution fixé à 54 160 » ; arrêté du 16/10/2026 (JORFTEXT000054999264, NOR SFHH2618848A, JORF n° 0245 du
# 20/10/2026), art. 2, 1° : « Pour la médecine, il est défini à un seuil minimal de 61 230 » (total de l'annexe I : 61 230),
# sans seuil maximal. Garde D6 ter : l'objectif 2021-2025 égale celui que transcrit la note de l'ONDPS.
# 13/12/2026 (relecture R1, § 7 point 3) : période « 2026-2030 » (titre et art. 2 de l'arrêté du 16/10/2026) et valeur
# annualisée que l'annexe I imprime à la ligne TOTAL (« valeurs annualisées 12 246 »), lues par le relecteur R1 sur la
# page rendue le 13/12/2026 (SOURCES\archives_relecteurs\delais\legifrance_JO_arrete_2026-10-16_ONP.txt) ; garde O1 :
# seuil / nombre d'années = cette valeur, division exacte.
ARRETES_ONP = {"2021": {"central": 51505, "min": 48850, "max": 54160},
               "2026": {"min": 61230, "periode": (2026, 2030), "annualise": 12246}}


# ------------------------------------------------------------------ gardes de prose (qualification Q, temporalité T)
JETON = re.compile(r"\{\{<\s*del-val\s+\"([a-z0-9_]+)\"\s*>\}\}|\{del\.([a-z0-9_]+)\}")
Q1 = [re.compile(x, re.I) for x in (
    r"\b(?:commenc|entr|début|début)\w*\s+(?:en|des|les|dans les)\s+études\s+de\s+médecine",
    r"\badmissions?\s+en\s+études\s+de\s+médecine", r"\badmis\s+en\s+études", r"\bentrées?\s+en\s+études\s+de\s+médecine",
    r"\bplaces\s+en\s+études\s+de\s+médecine", r"\badmis\s+en\s+première\s+année(?!\s+du\s+deuxième\s+cycle)",
    r"\b(?:start|enter|begin|began|entering|starting)\w*\s+(?:the\s+)?medical\s+(?:studies|school)",
    r"\badmissions?\s+to\s+medical\s+(?:studies|school)", r"\bplaces\s+in\s+(?:French\s+)?medical\s+studies",
    r"\badmitted\s+to\s+(?:the\s+)?first\s+year(?!\s+of\s+the\s+second\s+cycle)")]
Q2 = {  # jeton -> (portée, motif exigé)
    "admis_2025": ("paragraphe", r"deuxième année|second year"), "admis_2021_2025": ("paragraphe", r"deuxième année|second year"),
    "capacites_2025": ("phrase", r"capacit"),
    **{"pg_%s_%s" % (k, a): ("phrase", r"ouvert|open") for k in ("mg", "tot") for a in ("24", "25", "26")},
    "pg_hausse_mg": ("phrase", r"ouvert|open"),
    **{"pg_part_%s" % a: ("phrase", r"\bpart\b|share") for a in ("24", "25", "26")}, "onp": ("phrase", r"objectif|target"),
    "places_1972": ("phrase", r"pourvu|filled"), "places_min": ("phrase", r"pourvu|filled"),
    "rapport_baisse": ("phrase", r"pourvu|filled"), "admis_2016_2020": ("phrase", r"numerus clausus"),
    # 24/11/2026 (lot corrections-radar-2411) : la durée de l'internat de médecine générale ne vaut que pour les
    # étudiants entrés en internat à partir de la rentrée de la réforme (loi n° 2022-1616, art. 37, II) ; une phrase
    # qui la donne sans cette cohorte la laisse lire pour tous les internes en cours.
    "pg_internat": ("phrase", r"à partir de la rentrée|academic year"),
    # 13/12/2026 : postes de la Cour des comptes (ouverts, pourvus, vacants), objectif par an, postes de 2025-2026, parts
    # de la médecine générale, postes des signataires d'un CESP (relecture R1, P2-12 : les dire)
    **{"cc_ouv_%s" % a: ("phrase", r"ouvert|open") for a in ("2017", "2025")}, "cc_ouv_anc_2024": ("phrase", r"ouvert|open"),
    **{"cc_pourv_%s" % a: ("phrase", r"pourvu|filled") for a in ("2017", "2025")},
    **{"cc_vac_%s" % a: ("phrase", r"pourvu|vacant|unfilled|filled") for a in ("2017", "2025")},
    **{"cc_vac_pct_%s" % a: ("phrase", r"pourvu|vacant|unfilled|filled") for a in ("2017", "2025")},
    "obj_an": ("phrase", r"objectif|seuil|target|threshold"), "obj_vs_admis_pct": ("phrase", r"admis|admitted|admission"),
    "postes_tot_2526": ("phrase", r"ouvert|open"),
    **{"mg_part_%s" % a: ("phrase", r"\bpart\b|share") for a in ("2324", "2425", "2526", "2627")},
    "postes_cesp_mg_2627": ("phrase", r"engagement de service public|CESP|public service commitment"),
    # 14/12/2026 : affectations déclarées (DJ1) : la phrase dit « affectés », jamais « en poste » ni « en exercice »
    "dj_affectes": ("phrase", r"affectés|assigned"), "dj_participants": ("phrase", r"participants"),
}
T_PREVU = re.compile(r"\bprévu|\bdoit commencer|\bdevait commencer|\bscheduled|\bplanned|\bis (?:due|set) to", re.I)
# Date passée (T3) : prévu AU PASSÉ, jamais au futur, et aucun début constaté sans preuve archivée (PREUVE_DEBUT).
T_PREVU_PASSE = re.compile(r"\bdevait\b|\bétait prévu|\bprévue? par\b|\bwas (?:scheduled|planned|due)\b|\bplanned by\b", re.I)
T_FUTUR = re.compile(r"\bdoit\b|\bdoivent\b|\bis (?:scheduled|due|set)\b|\bwill\b", re.I)
# « qui l'ont commencé » (l'internat, à la rentrée 2023) n'est pas un constat du début de la quatrième année.
T_CONSTAT = re.compile(r"(?<![lL]['’])\b(?:a|ont) (?:commencé|débuté|pris leurs fonctions)|\bha(?:s|ve) (?:begun|started)|\bbegan\b",
                       re.I)
PREUVE_DEBUT = None   # (fichier archivé dans sources_delais/, empreinte) d'une source officielle qui CONSTATE le début
# 17/11/2026 : l'ARS Provence-Alpes-Côte d'Azur le constate au passé dans son communiqué de presse du 4 novembre 2026
# (page lue le 17/11/2026, extrait sans retouche ; les effectifs du communiqué varient, 193 puis 160 et 161 : la page
# ne les reprend pas).
PREUVE_DEBUT = ("ars_paca_communique_2026-11-04_extrait.txt",
                "103b6b36d2fb092db800f5cab021752fceff32362be8f3589d6b4a4b82cf52d2")
PREUVE_CONSTAT = "Depuis le 2 novembre 2026, 193 docteurs juniors en médecine générale ont rejoint leurs terrains de stage"


def preuve_debut(S: dict) -> bool:
    """Vrai si la preuve archivée du début est présente, à son empreinte, et dit le constat ; une preuve altérée arrête."""
    b = S.get("preuve_debut")
    if PREUVE_DEBUT is None or b is None:
        return False
    if hashlib.sha256(b).hexdigest() != PREUVE_DEBUT[1]:
        raise Arret("T3 : preuve du debut (%s) differente de l'archive lue (empreinte)" % PREUVE_DEBUT[0])
    if PREUVE_CONSTAT not in re.sub(r"\s+", " ", b.decode("utf-8").replace(" ", " ")):
        raise Arret("T3 : preuve du debut sans le constat attendu (%s)" % PREUVE_DEBUT[0])
    return True
DATE_CLAIRE = re.compile(r"\b2\s*(?:&nbsp;|\u00a0)?\s*(?:novembre|November)\s*(?:&nbsp;|\u00a0)?\s*2026")


def phrases(texte: str):
    """(paragraphe, phrase) : un paragraphe = une ligne (Markdown à une ligne par paragraphe, front matter YAML)."""
    for par in texte.splitlines():
        if not par.strip():
            continue
        for ph in re.split(r"(?<=[.!?])\s+(?=[^a-z0-9])", par):
            yield par, ph


def prose(textes: dict, an_reforme: int, passee: bool = False, preuve: bool = False, moins_1_faux: bool = True) -> int:
    """`moins_1_faux` (CC3) : vrai quand ni la part des postes de médecine générale restés vacants en 2025, ni celle de
    l'ensemble des postes non pourvus, ne s'affiche sous 1 % (par défaut vrai : la prudence quand on ne sait pas)."""
    n = 0
    for nom, texte in textes.items():
        for par, ph in phrases(texte):
            n += 1
            for rx in Q1:
                m = rx.search(ph)
                if m:
                    raise Arret("Q1 %s : niveau d'admission faux ou ambigu : « %s »" % (nom, m.group(0)))
            if DATE_CLAIRE.search(ph):
                raise Arret("T3 %s : date de la premiere phase de consolidation ecrite en clair (jeton debut_conso exige)" % nom)
            jetons = {a or b for a, b in JETON.findall(ph)}
            for j in jetons & set(Q2):
                portee, motif = Q2[j]
                # le motif se cherche HORS jetons : « capacites_2025 » contient « capacit » (témoin vu échouer le 12/10)
                if not re.search(motif, JETON.sub(" ", par if portee == "paragraphe" else ph), re.I):
                    raise Arret("Q2 %s : jeton %s sans « %s » dans la %s : %s" % (nom, j, motif, portee, ph[:90]))
            if "duree" in jetons and not ((str(an_reforme) in JETON.sub(" ", ph) or "an_reforme" in jetons)
                                          and re.search(r"première année|first year", JETON.sub(" ", ph), re.I)):
                raise Arret("T2 %s : duree du cursus sans « premiere annee » ou sans la rentree %d : %s" % (nom, an_reforme, ph[:90]))
            # 25/11/2026 (lot corrections-radar-2411, N08) : la duree ne vaut que pour les etudiants entres en internat a partir
            # de la rentree de la reforme ; « regles applicables depuis la rentree » ne dit pas a qui (contre-expertise P0).
            if "duree" in jetons and not re.search(r"internat|residency", JETON.sub(" ", ph), re.I):
                raise Arret("T2 %s : duree du cursus sans sa population (etudiants entres en internat) : %s" % (nom, ph[:90]))
            if "debut_conso" in jetons and not passee and not T_PREVU.search(ph):
                raise Arret("T3 %s : la date du jeton debut_conso n'est pas dite prevue : %s" % (nom, ph[:90]))
            if "debut_conso" in jetons and passee and (not T_PREVU_PASSE.search(ph) or T_FUTUR.search(ph)):
                raise Arret("T3 %s : date passee, la phrase doit la dire prevue AU PASSE (« devait », « date prevue par »), "
                            "jamais au futur : %s" % (nom, ph[:90]))
            if passee and not preuve and T_CONSTAT.search(ph) and re.search(
                    r"docteur|quatrième année|fourth year|consolidation|debut_conso", ph, re.I):
                raise Arret("T3 %s : debut de la quatrieme annee dit constate sans source officielle archivee "
                            "(PREUVE_DEBUT) : %s" % (nom, ph[:90]))
            if "fin_min" in jetons and not re.search(r"au plus tôt|pas avant|at the earliest|not before", ph, re.I):
                raise Arret("T4 %s : fin du premier internat a quatre ans sans « au plus tot » : %s" % (nom, ph[:90]))
            # CC3 (13/12/2026) : la Cour écrit « moins de 1 % des postes » pour 43 postes vacants sur 3 593 (1,2 %) ;
            # repris en clair, hors de sa citation, le mot serait faux.
            hors = JETON.sub(" ", ph)
            if moins_1_faux and CC_MOINS_1.search(hors) and re.search(r"pourvu|vacant|unfilled|filled", hors, re.I):
                raise Arret("CC3 %s : « moins de 1 %% » de postes non pourvus, faux pour la medecine generale en 2025 "
                            "(cc_vac_pct_2025) comme pour l'ensemble des postes : %s" % (nom, ph[:90]))
    return n


def textes_prose(S: dict) -> dict:
    """Surfaces que les gardes de prose relisent : pages FR et EN (front matter compris), carte, libellés des figures."""
    t = {"page fr": S["pages"]["fr"], "page en": S["pages"]["en"], "carte": S["pages"]["og"]}
    for lang, L in S["libelles"].items():
        t["libelles figures %s" % lang] = "\n".join(v if isinstance(v, str) else " / ".join(v) for v in L.values())
    return t


def moins_1_faux(r: dict) -> bool:
    return min(lg.affichee(r["cc"]["part_mg_2025"], 1), lg.affichee(r["cc"]["part_np_tot_2025"], 1)) >= 1


def verifier(S: dict):
    r, g = calculer(S)
    n = prose(textes_prose(S), r["an_reforme"], S.get("passee", False), preuve_debut(S), moins_1_faux(r))
    # le nombre de phrases relues n'entre pas dans le jeu publié : une retouche de prose ne doit pas réécrire les données
    log("prose : %d phrases relues (pages FR et EN avec front matter, carte, libelles des figures)" % n)
    g.append("Q1-Q2, T2-T4, CC3 : pages FR et EN avec front matter, carte, libelles des figures")
    # D1 bis / D1 ter dans verifier() depuis le 13/12/2026 : l'autotest les exerce (une citation altérée doit arrêter)
    citations(S["textes"])
    return r, g


# ------------------------------------------------------------------ figures
W = 720
BLEU, BLEU_CLAIR, GRIS, GRIS_CLAIR = "#184f95", "#7fa3cf", "#8a8f98", "#c9cdd3"
INK, INK2, MUTED, GRID = "#0A0A0E", "#52514e", pied_figure.ENCRE_ATTENUEE, "#e1e0d9"   # MUTED : texte seulement
FS_D = pied_figure.POLICE_MIN      # plus petite police des figures détaillées (720 de large)
FONT = "system-ui, -apple-system, Segoe UI, sans-serif"
# 14/12/2026 : la soudure locale de « CC BY 4.0 · adresse » (contrôle des figures C1, P3-3, 13/12) est remontée dans
# l'organe commun (pied_figure.coupe, A_ARBITRER § 6) ; elle ne se fait plus ici. Motif d'origine, 13/12 : pour que la ligne ne
# commence jamais par « · » (pied téléphone, et pied anglais du bureau, à l'adresse longue) ; pied_figure.lire() rend
# l'espace après « · », la licence relue reste égale à celle-ci.
LICENCES = {"fr": "Compilation Stéphane Lalut, CC BY 4.0 · " + PAGE_URL,
            "en": "Compiled by Stéphane Lalut, CC BY 4.0 · " + PAGE_URL_EN}
LICENCES_M = {"fr": "Compilation Stéphane Lalut, CC BY 4.0 · stephane-lalut.com",
              "en": "Compiled by Stéphane Lalut, CC BY 4.0 · stephane-lalut.com"}
LANG = "fr"
WM, FS_MIN = 300, 13.5


def nb(n) -> str:
    return en(n) if LANG == "en" else fr(n)


def esc(s) -> str:
    return html.escape(str(s), quote=True)


def txt(x, y, s, size=11, fill=INK2, anchor="start", weight=None, cls=None) -> str:
    w = ' font-weight="%s"' % weight if weight else ""
    c = ' class="%s"' % cls if cls else ""
    return '<text%s x="%.1f" y="%.1f" font-size="%s" fill="%s" text-anchor="%s"%s>%s</text>' % (c, x, y, size, fill, anchor, w, esc(s))


def cadre(H, ident, titre, sous, desc) -> list[str]:
    return ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" font-variant-numeric="tabular-nums" '
            'aria-labelledby="%s-t %s-d" font-family="%s">' % (W, H + 48, ident, ident, FONT),
            '<title id="%s-t">%s</title><desc id="%s-d">%s</desc>' % (ident, esc(titre), ident, esc(desc)),
            '<rect width="%d" height="%d" fill="#ffffff"/>' % (W, H + 48),
            txt(0, 18, titre, 13, INK, weight="600"), txt(0, 36, sous, 12, INK2)]


def pied(e, y0, source, note) -> str:
    return pied_figure.pied(e, y0, W, [(source, INK2, "pied-source"), (note, INK2, "pied-note"),
                                       (LICENCES[LANG], MUTED, "pied-licence")], GRID)


# 25/11/2026 (lot corrections-radar-2411, décision B de l'auteur) : note1 ne dit plus qu'un étudiant admis en plus n'agit
# qu'à son entrée en internat (« mais un étudiant admis en plus n'entre en internat qu'après le deuxième cycle ») ; elle
# reprend les formules du chapô : des effets sur les soins restent possibles avant le diplôme (participation dès le
# deuxième cycle, CSP, R. 6153-46, sous la responsabilité de médecins, R. 6153-51), mais cette participation ne prouve
# pas, à elle seule, une amélioration de l'accès aux soins. Elle passe aussi dans la précaution du bloc « Réutiliser »
# (data/figures_delais.json).
T = {
    "fr": {"src1": "Arrêté du 8 avril 2013, art. 1 ; code de l'éducation, art. L632-2 ; loi n° 2022-1616, art. 37 ; Constitution, art. 6 (Légifrance)",
           "note1": "Durées minimales, sans redoublement, interruption ni passerelle, pour les étudiants entrés en internat à partir de la rentrée 2023. Comparaison d'échelle seulement : ni l'effet d'une politique, ni la date de ses premiers effets. Des effets sur les soins restent possibles avant le diplôme : dès le deuxième cycle, les étudiants participent à l'activité hospitalière et ambulatoire, sous la responsabilité de médecins, mais cette participation ne prouve pas, à elle seule, une amélioration de l'accès aux\u00a0soins.",
           "src2": "DREES, Dossier n° 76 (2021), graphique 8, source ONDPS (1972-2020) ; ONDPS, bilan 2021-2025 (admis)",
           "note2": "Admissions en deuxième année du premier cycle, ou directement en troisième pour certaines passerelles. Jusqu'en 2020, places pourvues du numerus clausus, élargi au numerus clausus complémentaire, aux passerelles et aux droits au remords à partir de 2011 (en partie dès 2010) ; depuis 2021, admis. Chaque barre à l'année publiée par la source, sans\u00a0décalage.",
           "t1": "Former un médecin généraliste,\u00a0et la durée d'un\u00a0mandat\u00a0présidentiel",
           "s1": "en années, durées minimales écrites dans les textes en vigueur",
           "d1": "Deux barres de même échelle. En haut, le cursus de médecine générale : {a} ans de premier cycle, {b} ans de "
                 "deuxième cycle, puis {c} ans d'internat de médecine générale dont la dernière année en autonomie supervisée, soit {d} "
                 "ans depuis la première année et {f} depuis l'admission en deuxième année. En bas, un mandat présidentiel de {e} "
                 "ans. Comparaison d'échelle seulement.",
           "mg": "Médecine générale", "cycles": ["1er cycle", "2e cycle", "Internat de médecine générale"],
           "court": ["1er", "2e", "Internat"],
           "auto": "dernière année : autonomie supervisée", "mandat": "Mandat présidentiel", "ans": "{} ans",
           "depuis_adm": "{} ans depuis l'admission en 2e année", "internat": "Internat de médecine générale : {} ans",
           "cycle1_m": "1er cycle : {} ans", "cycle2_m": "2e cycle : {} ans", "internat_m": "Internat de médecine générale",
           "dont": "{} ans, dont la dernière année en autonomie supervisée", "total": "Total : {} ans depuis la 1re année",
           "t2": "Étudiants admis dans le cursus de médecine, 1972-2025",
           "s2": "admissions en deuxième année du premier cycle, ou directement en troisième année par passerelle",
           "s2m": "admissions en deuxième année du premier cycle, ou directement en troisième année par passerelle",
           "d2": "Barres annuelles des étudiants admis en deuxième année du premier cycle : {places_1972} places pourvues en "
                 "1972, minimum de {places_min} en {an_min}, {places_2020} en 2020 ; puis de {min_admis} à {max_admis} admis par "
                 "an de 2021 à 2025 ({admis_2025} en 2025).",
           # 13/12/2026 (contrôle C2) : « 2010-2011 » se lisait comme une année universitaire ; la source date deux temps
           "r1": "2010 et 2011 : champ élargi", "r2": "2021 : fin du numerus clausus", "annot": "%s : %s",
           # clé des deux teintes de barres (contrôle C2, P2) : deux mesures, non une valeur provisoire
           "cle_dd76": "places pourvues (DREES)", "cle_ondps": "admis (ONDPS)",
           # 13/12/2026 (relecture R1, § 7 point 5) : généralistes actifs, DREES RPPS. Le verbe du titre est au passé
           # composé et gardé par R2 (2026 <= 2012) ; le présent « n'augmente pas » se lirait comme une tendance en
           # cours, quand l'effectif remonte de 2024 à 2026.
           "t3": "Les généralistes actifs, 2012-2026 : un effectif qui n'a pas augmenté",
           "s3": "indice 100 au 1er janvier 2012 ; médecins actifs inscrits au RPPS",
           "src3": "DREES, démographie des professionnels de santé, RPPS (publication du 2 juillet 2026)",
           # 13/12/2026 (contrôles C1 P3-7 et C2 P2) : 2024 est marqué d'un cercle vide sur les deux courbes, et la note le
           # dit ; la description ne donne plus le creux de 2024 pour un fait (« bas_rec » quand le minimum tombe sur
           # l'année reconstituée, « bas » sinon).
           # 13/12/2026 (contrôle C4, P3) : « 30 septembre » prend son année, celle du « Lisez-moi » de la DREES (« En 2024,
           # l'extraction a été réalisée au 30 septembre ») ; l'année est le jeton AN_REC, tiré de cette note (garde R1).
           "note3": "Un effectif présent, non un flux : il dépend des entrées, des départs et des choix de spécialité ; il ne permet pas, à lui seul, d’identifier les causes de son évolution. Cercle vide : effectifs de {an}, reconstitués par la DREES (extraction du répertoire au 30 septembre {an}).",
           "d3": "Deux courbes en indice, base 100 au 1er janvier 2012, jusqu'au 1er janvier 2026. L'ensemble des médecins "
                 "actifs passe de {med_2012} à {med_2026} (indice {idx_ens}) ; les généralistes actifs, de {mg_2012} à "
                 "{mg_2026} (indice {idx_mg}){bas}.",
           "bas": ", après un point bas de {mg_min} en {an_min}",
           "bas_rec": " ; leur valeur la plus basse, {mg_min} en {an_min}, est celle d'une année que la DREES a reconstituée, "
                      "marquée d'un cercle vide",
           "rec_lab": "{} : reconstitué",
           "ens": "Tous les médecins actifs", "gen": "Généralistes actifs", "fin3": "{} ; indice {}",
           "leg_m": "{nom} : {v0} en {a0}, {v1} en {a1} (indice\u00a0{i1})", "indice": "indice"},
    "en": {"src1": "Order of 8 April 2013, art. 1; Education Code, art. L632-2; Law no. 2022-1616, art. 37; Constitution, art. 6",
           "note1": "Minimum durations, with no repeated year, interruption or alternative-entry route, for students who entered residency from the 2023 academic year onwards. Comparison of scale only: neither the effect of a policy nor the date of its first effects. Effects on care remain possible before graduation: from the second cycle onwards, students take part in hospital and outpatient activity, under the responsibility of doctors, but this participation does not by itself establish better access to\u00a0care.",
           "src2": "DREES, Dossier no. 76 (2021), chart 8, source ONDPS (1972-2020); ONDPS, 2021-2025 report (admissions)",
           "note2": "Admissions to the second year of the first cycle, or directly to the third for some alternative-entry routes. Until\u00a02020, places filled under the numerus clausus, widened to the supplementary numerus clausus, alternative-entry routes and reorientation entries from 2011 (partly from 2010); since 2021, students admitted. Each bar at the year published by the source, no shift.",
           "t1": "Training a general practitioner in France, and the length of a\u00a0presidential\u00a0term",
           "s1": "in years, minimum durations set by the rules in force",
           "d1": "Two bars on the same scale. Above, the general practice curriculum: {a} years of first cycle, {b} years of second "
                 "cycle, then {c} years of general practice residency, the last under supervised autonomy: {d} years from the "
                 "first year and {f} from admission to the second year. Below, a presidential term of {e} years. Comparison of "
                 "scale only.",
           "mg": "General practice", "cycles": ["1st cycle", "2nd cycle", "General practice residency"],
           "court": ["1st", "2nd", "Residency"],
           "auto": "last year: supervised autonomy", "mandat": "Presidential term", "ans": "{} years",
           "depuis_adm": "{} years from admission to the 2nd year", "internat": "General practice residency: {} years",
           "cycle1_m": "1st cycle: {} years", "cycle2_m": "2nd cycle: {} years", "internat_m": "General practice residency",
           "dont": "{} years, the last under supervised autonomy", "total": "Total: {} years from the 1st year",
           "t2": "Students admitted into the medical curriculum in France, 1972-2025",
           "s2": "admissions to the second year of the first cycle, or directly to the third year through an alternative-entry route",
           "s2m": "admissions to the second year of the first cycle, or directly to the third year through an alternative-entry route",
           "d2": "Annual bars of students admitted to the second year of the first cycle: {places_1972} places filled in 1972, a "
                 "minimum of {places_min} in {an_min}, {places_2020} in 2020; then from {min_admis} to {max_admis} admissions a "
                 "year from 2021 to 2025 ({admis_2025} in 2025).",
           "r1": "2010 and 2011: scope widened", "r2": "2021: end of the numerus clausus", "annot": "%s: %s",
           "cle_dd76": "places filled (DREES)", "cle_ondps": "admitted (ONDPS)",
           # 13/12/2026 (relecture EN) : « practising » partout, comme dans le corps de la page anglaise
           "t3": "Practising general practitioners in France, 2012-2026: a headcount that has not increased",
           "s3": "index 100 on 1 January 2012; practising doctors registered in the RPPS",
           "src3": "DREES, demography of health professionals, RPPS (published 2 July 2026)",
           "note3": "A headcount at a given date, not a flow: it depends on entries, departures and choices of specialty; it does not by itself identify the causes of its change. Open circle: {an} headcounts, reconstructed by DREES (register extracted on 30 September {an}).",
           "d3": "Two index lines, base 100 on 1 January 2012, up to 1 January 2026. All practising doctors go from {med_2012} "
                 "to {med_2026} (index {idx_ens}); practising general practitioners, from {mg_2012} to {mg_2026} (index "
                 "{idx_mg}){bas}.",
           "bas": ", after a low of {mg_min} in {an_min}",
           "bas_rec": "; their lowest value, {mg_min} in {an_min}, is that of a year reconstructed by DREES, marked with an "
                      "open circle",
           "rec_lab": "{}: reconstructed",
           "ens": "All practising doctors", "gen": "Practising GPs", "fin3": "{}; index {}",
           "leg_m": "{nom}: {v0} in {a0}, {v1} in {a1} (index\u00a0{i1})", "indice": "index"},
}


def d1(r, A, L):
    return L["d1"].format(a="%g" % (r["s1"] / 2), b="%g" % (r["s2"] / 2), c=r["mg"], d=A["duree_chiffre"], e=r["mandat"],
                          f="%d" % r["duree_adm"])


def fig_cursus(r: dict, A: dict) -> str:
    H = 236
    x0, x1 = 120, W - 10
    an = x1 - x0
    X = lambda a: x0 + a / r["duree"] * an  # noqa: E731
    L = T[LANG]
    e = cadre(H, "dc", L["t1"], L["s1"], d1(r, A, L))
    y = 70
    deb_int = r["s1"] / 2 + r["s2"] / 2
    segs = [(0, r["s1"] / 2, L["cycles"][0], GRIS_CLAIR), (r["s1"] / 2, r["s2"] / 2, L["cycles"][1], GRIS_CLAIR),
            (deb_int, r["mg"] - 1, None, BLEU_CLAIR), (r["duree"] - 1, 1, None, BLEU)]
    e.append(txt(0, y + 21, L["mg"], 11, INK, weight="600"))
    for a0, l, lab, col in segs:
        e.append('<rect x="%.1f" y="%d" width="%.1f" height="32" fill="%s" stroke="#ffffff" stroke-width="2"/>' % (X(a0), y, X(a0 + l) - X(a0), col))
        if lab:
            e.append(txt((X(a0) + X(a0 + l)) / 2, y + 20, lab, FS_D, INK, "middle"))
    # un seul bloc « Internat de médecine générale », de quatre ans, la dernière année plus soutenue (arbitrage, graphique 2)
    e.append('<rect x="%.1f" y="%d" width="%.1f" height="32" fill="none" stroke="%s" stroke-width="1.5"/>'
             % (X(deb_int) + 1, y, X(r["duree"]) - X(deb_int) - 2, BLEU))
    e.append(txt((X(deb_int) + X(r["duree"] - 1)) / 2, y + 20, L["cycles"][2], FS_D, INK, "middle"))
    e.append(txt((X(deb_int) + X(r["duree"])) / 2, y - 6, L["internat"].format(r["mg"]), FS_D, BLEU, "middle", "600"))
    e.append(txt(X(r["duree"]), y + 46, L["auto"], FS_D, BLEU, "end"))
    ya = y + 62
    e.append('<path d="M%.1f %d V%d H%.1f V%d" fill="none" stroke="%s"/>' % (X(1), ya - 5, ya, X(r["duree"]), ya - 5, INK2))
    e.append(txt(X(1) + 4, ya + 13, L["depuis_adm"].format("%d" % r["duree_adm"]), FS_D, INK2))
    y2 = 168
    e.append(txt(0, y2 + 21, L["mandat"], 11, INK, weight="600"))
    e.append('<rect x="%.1f" y="%d" width="%.1f" height="32" fill="%s"/>' % (X(0), y2, X(r["mandat"]) - X(0), GRIS))
    # « 5 ans » dans la barre grise : l'encre que cette couleur demande (pied_figure.encre_sur, 11/11/2026 : le blanc n'y
    # faisait que 3,25:1).
    e.append(txt(X(r["mandat"] / 2), y2 + 20, L["ans"].format(r["mandat"]), FS_D, pied_figure.encre_sur(GRIS), "middle"))
    e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>' % (X(0), y2 + 33, X(r["duree"]), y2 + 33, GRID))
    for a in range(0, int(r["duree"]) + 1):
        e.append(txt(X(a), y2 + 50, str(a), FS_D, MUTED, "middle"))
    return pied(e, H + 2, L["src1"], L["note1"])


def fig_admissions(r: dict, A: dict) -> str:
    H = 330
    d = dict(r["dd76"])
    o = {int(k): v for k, v in r["ondps"]["admis_medecine"].items()}
    ans = list(range(1972, 2026))
    # tracé descendu de 6 px, hauteur de la figure inchangée (11/11/2026) : à 11 px, l'étiquette de 2021 se lisait
    # comme une seconde ligne du sous-titre, à 4 px sous ses jambages ; la place est prise sous les années de l'axe
    x0, x1, y0, y1 = 50, W - 8, 66, 286
    vmax = 12000
    bw = (x1 - x0) / len(ans)
    X = lambda a: x0 + (a - 1972) * bw  # noqa: E731
    Y = lambda v: y1 - v / vmax * (y1 - y0)  # noqa: E731
    L = T[LANG]
    e = cadre(H, "da", L["t2"], L["s2"], L["d2"].format(min_admis=nb(min(o.values())), max_admis=nb(max(o.values())), **A))
    for v in range(0, vmax + 1, 3000):
        e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (x0, Y(v), x1, Y(v), GRID))
        e.append(txt(x0 - 6, Y(v) + 4, nb(v), FS_D, MUTED, "end"))
    for a in ans:
        v = d.get(a, o.get(a))
        col = BLEU if a <= 2020 else BLEU_CLAIR
        e.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (X(a) + 0.6, Y(v), bw - 1.2, y1 - Y(v), col))
        if a % 10 == 0 or a == 1972:
            e.append(txt(X(a) + bw / 2, y1 + 14, str(a), FS_D, MUTED, "middle"))
    # deux rangs : en anglais, les deux étiquettes se touchaient sur un seul (contre-expertise du rendu, 12/10/2026) ;
    # celle de 2010-2011 descend dans la zone vide au-dessus des barres d'avant 2010 (toutes < 9 000)
    for a, lab, ylab in ((2010, L["r1"], y0 + 12), (2021, L["r2"], y0 - 8)):   # y0 + 12 : 4 px sous le filet de 12 000 à 11 px
        # Chaque pointillé part de la hauteur de SA propre étiquette (11/11/2026, contrôle du rendu) : partant tous deux
        # de y0 - 4, celui de 2010-2011 venait se loger sous l'étiquette de 2021, agrandie, qui semblait le coiffer.
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-dasharray="3 3"/>' % (X(a), ylab - 10, X(a), y1, INK2))
        e.append(txt(X(a) - 4, ylab, lab, FS_D, INK2, "end"))
    voisins = max(d[a] for a in range(r["amin"] - 2, r["amin"] + 3))
    ya = Y(voisins) - 22
    e.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s"/>' % (X(r["amin"]) + bw / 2, ya + 4, X(r["amin"]) + bw / 2, Y(d[r["amin"]]) - 2, INK2))
    e.append(txt(X(r["amin"]) + bw / 2, ya, (L["annot"] % (r["amin"], A["places_min"])), FS_D, INK, "middle", "600"))
    # clé des deux teintes (13/12/2026, contrôle C2, P2 : une barre plus claire se lisait comme une valeur provisoire),
    # dans la zone vide entre les filets de 12 000 et de 9 000, au-dessus des barres d'avant 2010 (toutes < 9 000)
    for k, (col, lab) in enumerate(((BLEU, L["cle_dd76"]), (BLEU_CLAIR, L["cle_ondps"]))):
        yk = y0 + 26 + 16 * k
        e.append('<rect x="%d" y="%.1f" width="10" height="10" fill="%s"/>' % (x0 + 10, yk - 9, col))
        e.append(txt(x0 + 26, yk, lab, FS_D, INK2))
    return pied(e, H + 2, L["src2"], L["note2"])


# ------------------------------------------------------------------ figures téléphone (phase B, 12/10/2026)
# Composées pour 300 px de large, jamais rétrécies : police >= FS_MIN ; chaque valeur dessinée (classe « val ») doit
# figurer dans la description de la version détaillée (parite_mobile). Patron : scripts/update_lycee_professeurs.py.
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
        e.append(txt(0, 20 + 22 * k, ligne, 17, INK, weight="600"))
    return e, 20 + 22 * len(lignes)


def finir_m(e, y0, source, note):
    e.append('<line x1="0" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (y0, WM, y0, GRID))
    y = y0 + 4
    for tx, col, cls in ((source, INK2, "pied-source"), (note, INK2, "pied-note"), (LICENCES_M[LANG], MUTED, "pied-licence")):
        for ligne in coupe(tx, 38):
            y += 17
            e.append(txt(0, y, ligne, FS_MIN, col, cls=cls))
        y += 4
    e.append("</svg>")
    h = y + 6
    s = "\n".join(e)
    return s.replace('viewBox="0 0 %d 0"' % WM, 'viewBox="0 0 %d %d"' % (WM, h), 1).replace(
        '<rect width="%d" height="0"' % WM, '<rect width="%d" height="%d"' % (WM, h), 1)


def desc_de(svg):
    return html.unescape(re.search(r"<desc[^>]*>(.*?)</desc>", svg).group(1))


def fig_cursus_m(r, A, svg_d):
    L = T[LANG]
    e, y = tete_m("dcm", L["t1"], desc_de(svg_d))
    X = lambda a: a / r["duree"] * WM  # noqa: E731
    y += 14
    e.append(txt(0, y + 4, L["mg"], 15, INK, weight="600"))
    y += 14
    deb_int = r["s1"] / 2 + r["s2"] / 2
    for a0, l, lab, col, fc in ((0, r["s1"] / 2, L["court"][0], GRIS_CLAIR, INK), (r["s1"] / 2, r["s2"] / 2, L["court"][1], GRIS_CLAIR, INK),
                                (deb_int, r["mg"] - 1, L["court"][2], BLEU_CLAIR, INK), (r["duree"] - 1, 1, None, BLEU, None)):
        e.append('<rect x="%.1f" y="%d" width="%.1f" height="30" fill="%s" stroke="#ffffff" stroke-width="2"/>' % (X(a0), y, X(a0 + l) - X(a0), col))
        if lab:
            e.append(txt((X(a0) + X(a0 + l)) / 2, y + 20, lab, FS_MIN, fc, "middle"))
    e.append('<rect x="%.1f" y="%d" width="%.1f" height="30" fill="none" stroke="%s" stroke-width="1.5"/>' % (X(deb_int) + 1, y, X(r["duree"]) - X(deb_int) - 2, BLEU))
    y += 30
    for ligne, col, w in ((L["cycle1_m"].format("%g" % (r["s1"] / 2)), INK2, None), (L["cycle2_m"].format("%g" % (r["s2"] / 2)), INK2, None),
                          (L["internat_m"], BLEU, "600"), (L["dont"].format(r["mg"]), BLEU, None),
                          (L["depuis_adm"].format("%d" % r["duree_adm"]), INK2, None),
                          (L["total"].format(A["duree_chiffre"]), INK, "600")):
        for morceau in coupe(ligne, 36):
            y += 19
            e.append(txt(0, y, morceau, FS_MIN, col, weight=w, cls="val"))
    y += 30
    e.append(txt(0, y, L["mandat"], 15, INK, weight="600"))
    y += 10
    e.append('<rect x="0" y="%d" width="%.1f" height="30" fill="%s"/>' % (y, X(r["mandat"]), GRIS))
    e.append(txt(X(r["mandat"]) / 2, y + 20, L["ans"].format(r["mandat"]), FS_MIN, pied_figure.encre_sur(GRIS), "middle", cls="val"))
    y += 30
    e.append('<line x1="0" y1="%d" x2="%d" y2="%d" stroke="%s"/>' % (y + 1, WM, y + 1, GRID))
    for a, anc in ((0, "start"), (r["mandat"], "middle"), (int(r["duree"]), "end")):
        e.append(txt(X(a), y + 18, str(a), FS_MIN, MUTED, anc))
    return finir_m(e, y + 32, L["src1"], L["note1"])


def fig_admissions_m(r, A, svg_d):
    L = T[LANG]
    d = dict(r["dd76"])
    o = {int(k): v for k, v in r["ondps"]["admis_medecine"].items()}
    e, y = tete_m("dam", L["t2"], desc_de(svg_d))
    for ligne in coupe(L["s2m"], 38):
        y += 6
        e.append(txt(0, y + 12, ligne, FS_MIN, INK2))
        y += 12
    ans = list(range(1972, 2026))
    X0, X1, TOP = 50, WM - 2, y + 44   # 50 : « 12 000 » rogne a gauche avec une police plus large (03/11/2026, R3)
    BAS = TOP + 180
    bw = (X1 - X0) / len(ans)
    X = lambda a: X0 + (a - 1972) * bw  # noqa: E731
    Y = lambda v: BAS - v / 12000 * (BAS - TOP)  # noqa: E731
    for gv in (0, 6000, 12000):
        e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="0.6"/>' % (X0, Y(gv), X1, Y(gv), GRID))
        e.append(txt(X0 - 4, Y(gv) + 5, nb(gv), FS_MIN, MUTED, "end"))
    for a in ans:
        v = d.get(a, o.get(a))
        e.append('<rect x="%.1f" y="%.1f" width="%.2f" height="%.1f" fill="%s"/>' % (X(a) + 0.4, Y(v), bw - 0.8, BAS - Y(v), BLEU if a <= 2020 else BLEU_CLAIR))
    for a in (2010, 2021):   # pointillés sous la zone des étiquettes (sinon « 11 133 » les chevauche)
        e.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-dasharray="3 3"/>' % (X(a), TOP + 34, X(a), BAS, INK2))
    for a, anc in ((1972, "start"), (2000, "middle"), (2025, "end")):
        e.append(txt(X(a) + (0 if anc == "start" else bw if anc == "end" else bw / 2), BAS + 18, str(a), FS_MIN, MUTED, anc))
    # « 1972 : 8 588 », sur le modèle de « 2025 : 11 133 » (13/12/2026, contrôle C4, P2) : sans son année, la valeur
    # flottait au-dessus du plateau 1972-1980, dont la barre de 1977 est plus haute ; calée sur le bord gauche de la
    # première barre et reliée à elle par un trait au milieu de la barre.
    xa = X(1972) + bw / 2
    e.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s"/>' % (xa, Y(d[1972]) - 16, xa, Y(d[1972]) - 1, INK2))
    lab72 = (L["annot"] % (1972, nb(d[1972]))).replace(" :", " :")
    e.append(txt(X(1972), Y(d[1972]) - 19, lab72, 15, INK, "start", "600", "val"))
    haut = max(d[a] for a in range(r["amin"] - 4, r["amin"] + 5))   # au-dessus des barres voisines
    e.append(txt(X(r["amin"]) + bw / 2, Y(haut) - 8, nb(d[r["amin"]]), 15, INK, "middle", "600", "val"))
    # « 2025 : 11 133 », relié à la dernière barre par un trait (sinon lu comme la valeur de la première barre claire)
    xb = X(2025) + bw / 2
    # libellé remonté de 4 px (13/12/2026, contrôle C2) : sa ligne de base était à 2 px du filet de 12 000
    e.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s"/>' % (xb, Y(o[2025]) - 16, xb, Y(o[2025]) - 1, INK2))
    lab25 = (L["annot"] % (2025, nb(o[2025]))).replace(" :", " :")
    e.append(txt(X(2025) + bw, Y(o[2025]) - 19, lab25, 15, INK, "end", "600", "val"))
    y = BAS + 26
    for ligne in coupe(L["annot"] % (r["amin"], A["places_min"]) + (" (minimum)" if LANG == "fr" else " (lowest)"), 38):
        y += 19
        e.append(txt(0, y, ligne, FS_MIN, INK2, cls="val"))
    # pointillés et teintes DESSINÉS devant leur libellé (13/12/2026) : « - - » écrit se lisait comme du texte (relecture
    # FR, P3) ; la clé des teintes répond au contrôle C2 (P2)
    for lab in (L["r1"], L["r2"]):
        y += 19
        e.append('<line x1="0" y1="%.1f" x2="16" y2="%.1f" stroke="%s" stroke-dasharray="3 3"/>' % (y - 5, y - 5, INK2))
        e.append(txt(22, y, lab, FS_MIN, INK2, cls="val"))
    for col, lab in ((BLEU, L["cle_dd76"]), (BLEU_CLAIR, L["cle_ondps"])):
        y += 19
        e.append('<rect x="0" y="%.1f" width="14" height="11" fill="%s"/>' % (y - 10, col))
        e.append(txt(22, y, lab, FS_MIN, INK2))
    return finir_m(e, y + 14, L["src2"], L["note2"])


# ------------------------------------------------------------------ généralistes actifs (13/12/2026, relecture R1, § 7 point 5)
# Deux courbes en indice (base 100 au 1er janvier 2012) : le bleu de la charte pour les généralistes, sujet de la figure ;
# le gris des marques pour l'ensemble des médecins actifs, terme de comparaison (deux couleurs de données au plus). Le
# texte d'une série grise prend l'encre atténuée (pied_figure.encre_texte). Valeurs de départ (bloc sous le point commun,
# zone vide de tracé) et d'arrivée (à droite des derniers points), toutes lues dans r["rpps"].
def nb1(v) -> str:
    return en(v, 1) if LANG == "en" else fr(v, 1)


def d3(r: dict, L: dict) -> str:
    R = r["rpps"]
    a0, a1, am = RPPS_ANS[0], RPPS_ANS[-1], R["an_min_mg"]
    return L["d3"].format(med_2012=nb(R["ens"][a0]), med_2026=nb(R["ens"][a1]), idx_ens=nb1(R["idx_ens"][a1]),
                          mg_2012=nb(R["mg"][a0]), mg_2026=nb(R["mg"][a1]), idx_mg=nb1(R["idx_mg"][a1]),
                          bas=L["bas_rec" if am == AN_REC else "bas"].format(mg_min=nb(R["mg"][am]), an_min=am))


def _courbe(pts, couleur, large=2.5) -> str:
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>' % (
        " ".join("%.1f,%.1f" % p for p in pts), couleur, large)


def fig_generalistes(r: dict, A: dict) -> str:
    R, L = r["rpps"], T[LANG]
    a0, a1 = RPPS_ANS[0], RPPS_ANS[-1]
    H = 292
    x0, x1, yt, yb, lo, hi = 48, 540, 66, 266, 95, 115
    X = lambda a: x0 + (a - a0) / (a1 - a0) * (x1 - x0)  # noqa: E731
    Y = lambda v: yb - (v - lo) / (hi - lo) * (yb - yt)  # noqa: E731
    GT = pied_figure.encre_texte(GRIS)
    e = cadre(H, "dg", L["t3"], L["s3"], d3(r, L))
    for v in range(lo, hi + 1, 5):
        e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s"/>' % (x0, Y(v), x1, Y(v), GRID))
        e.append(txt(x0 - 8, Y(v) + 4, nb(v), FS_D, MUTED, "end"))
    for a in range(a0, a1 + 1, 2):
        e.append(txt(X(a), yb + 19, str(a), FS_D, MUTED, "middle"))
    for cle, coul in (("idx_ens", GRIS), ("idx_mg", BLEU)):
        e.append(_courbe([(X(a), Y(R[cle][a])) for a in RPPS_ANS], coul))
        for a in (a0, a1):
            e.append('<circle cx="%.1f" cy="%.1f" r="3.5" fill="%s"/>' % (X(a), Y(R[cle][a]), coul))
        # année reconstituée par la DREES (13/12/2026, contrôles C1 P3-7 et C2 P2) : cercle vide, renvoyé à la note
        e.append('<circle cx="%.1f" cy="%.1f" r="3.5" fill="#ffffff" stroke="%s" stroke-width="1.8"/>'
                 % (X(AN_REC), Y(R[cle][AN_REC]), coul))
    # son nom sous le point des généralistes (zone vide entre la courbe et le filet de l'indice 95)
    e.append(txt(X(AN_REC), Y(R["idx_mg"][AN_REC]) + 17, L["rec_lab"].format(AN_REC), FS_D, INK2, "middle"))
    # départ : un bloc sous le point commun (indice 100), dans la zone que les deux tracés laissent vide
    e.append(txt(x0 + 8, Y(100) + 18, (L["annot"] % (a0, nb(R["ens"][a0]))) + (" médecins actifs," if LANG == "fr" else
                                                                                 " practising doctors,"), FS_D, GT, weight="600"))
    e.append(txt(x0 + 8, Y(100) + 32, ("dont %s généralistes actifs" if LANG == "fr" else "including %s practising GPs")
                 % nb(R["mg"][a0]), FS_D, BLEU, weight="600"))
    # arrivée : nom de la série et valeur, centrés sur le dernier point
    for cle, nom, coul in (("ens", L["ens"], GT), ("mg", L["gen"], BLEU)):
        yv = Y(R["idx_" + cle][a1])
        e.append(txt(x1 + 8, yv - 3, nom, FS_D, coul, weight="600"))
        e.append(txt(x1 + 8, yv + 11, L["fin3"].format(nb(R[cle][a1]), nb1(R["idx_" + cle][a1])), FS_D, coul))
    return pied(e, H + 2, L["src3"], L["note3"].format(an=AN_REC))


def fig_generalistes_m(r: dict, A: dict, svg_d: str) -> str:
    R, L = r["rpps"], T[LANG]
    a0, a1 = RPPS_ANS[0], RPPS_ANS[-1]
    GT = pied_figure.encre_texte(GRIS)
    e, y = tete_m("dgm", L["t3"], desc_de(svg_d))
    for ligne in coupe(L["s3"], 38):
        y += 6
        e.append(txt(0, y + 12, ligne, FS_MIN, INK2))
        y += 12
    X0, X1, lo, hi = 34, WM - 6, 95, 115
    TOP = y + 36
    BAS = TOP + 160
    X = lambda a: X0 + (a - a0) / (a1 - a0) * (X1 - X0)  # noqa: E731
    Y = lambda v: BAS - (v - lo) / (hi - lo) * (BAS - TOP)  # noqa: E731
    for v in range(lo, hi + 1, 5):
        e.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="%s" stroke-width="0.6"/>' % (X0, Y(v), X1, Y(v), GRID))
        e.append(txt(X0 - 4, Y(v) + 5, nb(v), FS_MIN, MUTED, "end"))
    for cle, coul in (("idx_ens", GRIS), ("idx_mg", BLEU)):
        e.append(_courbe([(X(a), Y(R[cle][a])) for a in RPPS_ANS], coul, 2.2))
        e.append('<circle cx="%.1f" cy="%.1f" r="3" fill="%s"/>' % (X(a1), Y(R[cle][a1]), coul))
        e.append('<circle cx="%.1f" cy="%.1f" r="3" fill="#ffffff" stroke="%s" stroke-width="1.6"/>'
                 % (X(AN_REC), Y(R[cle][AN_REC]), coul))   # année reconstituée (note du pied)
    # indices d'arrivée au-dessus du dernier point (sous le point, la descente de 2024 passerait dessous)
    for cle, coul in (("idx_ens", GT), ("idx_mg", BLEU)):
        e.append(txt(X1, Y(R[cle][a1]) - 9, nb1(R[cle][a1]), 15, coul, "end", "600", "val"))
    for a, anc in ((a0, "start"), ((a0 + a1) // 2 + 1, "middle"), (a1, "end")):
        e.append(txt(X(a), BAS + 18, str(a), FS_MIN, MUTED, anc))
    y = BAS + 30
    for cle, nom, coul in (("ens", L["ens"], GT), ("mg", L["gen"], BLEU)):
        ligne = L["leg_m"].format(nom=nom, v0=nb(R[cle][a0]), a0=a0, v1=nb(R[cle][a1]), a1=a1, i1=nb1(R["idx_" + cle][a1]))
        e.append('<line x1="0" y1="%.1f" x2="14" y2="%.1f" stroke="%s" stroke-width="3"/>' % (y + 14, y + 14, coul))
        for morceau in coupe(ligne, 33):
            y += 19
            e.append(txt(20, y, morceau, FS_MIN, coul, cls="val"))
        y += 8
    return finir_m(e, y + 10, L["src3"], L["note3"].format(an=AN_REC))


NUM = re.compile(r"(?<!\d)\d+(?:[ \u00a0\u202f,]\d{3})*(?:[.,]\d+)?(?!\d|er\b|re\b|e\b|st\b|nd\b|rd\b|th\b|[\u1d49\u02b3])")  # ordinaux exclus, en lettres ou en exposant (14/12/2026)


def _nums(s):
    return {re.sub(r"[ \u00a0\u202f,]", "", x).replace(".", ",") for x in NUM.findall(s)}


def parite_mobile(figs):
    """Chaque valeur dessinée (classe « val ») de la version téléphone figure dans la description de la version détaillée ;
    police >= FS_MIN. Rend le nombre de valeurs contrôlées."""
    n = 0
    for nom in [k for k in figs if k.endswith("-m.svg")]:
        d, m = figs[nom.replace("-m.svg", ".svg")], figs[nom]
        vals = re.findall(r'<text class="val"[^>]*>([^<]*)</text>', m)
        dessines = {x for tx in vals for x in _nums(html.unescape(tx)) if not re.fullmatch(r"(19|20)\d\d", x)}
        if not dessines:
            raise Arret("parite mobile : %s -- aucune valeur dessinee lue (controle aveugle)" % nom)
        manquants = dessines - _nums(desc_de(d))
        if manquants:
            raise Arret("parite mobile : %s -- valeurs dessinees absentes de la version detaillee : %s" % (nom, sorted(manquants)))
        tailles = [float(x) for x in re.findall(r'font-size="([0-9.]+)"', m)]
        if min(tailles) < FS_MIN:
            raise Arret("parite mobile : %s -- police %.1f sous le minimum %.1f" % (nom, min(tailles), FS_MIN))
        n += len(dessines)
    return n


MONTRE = {
    "fr": {"cursus": "Selon les règles en vigueur pour les étudiants entrés en internat à partir de la rentrée {an_reforme}, le cursus "
                     "standard de médecine générale dure au moins {duree} ans depuis la première année ({duree_adm} depuis "
                     "l'admission en deuxième année), soit {nfois} la durée d'un mandat présidentiel. Comparaison d'échelle seulement.",
           "admissions": "Les places pourvues en deuxième année du cursus de médecine ont été divisées par {rapport_baisse} entre "
                         "1972 et {an_min} ({places_min} places pourvues), puis sont remontées ; {admis_2021_2025} étudiants ont "
                         "été admis en deuxième année (ou en troisième par une passerelle) de 2021 à 2025.",
           "generalistes": "Au 1er janvier 2026, {mg_2026} médecins généralistes étaient actifs, contre {mg_2012} au 1er "
                           "janvier 2012 ({mg_var_pct} %), alors que l'ensemble des médecins actifs passait de "
                           "{med_2012} à {med_2026} (+{med_hausse_pct} %)."},
    "en": {"cursus": "Under the rules in force for students who entered residency from the {an_reforme} academic year, the "
                     "standard general practice curriculum in France takes at least {duree} years from the first year ({duree_adm} "
                     "from admission to the second year), {nfois} the length of a presidential term. Comparison of scale only.",
           "admissions": "Places filled in the second year of French medical studies were divided by {rapport_baisse} between "
                         "1972 and {an_min} ({places_min} places filled), then rose again; {admis_2021_2025} students were "
                         "admitted to the second year (or the third, through an alternative-entry route) from 2021 to 2025.",
           "generalistes": "On 1 January 2026, {mg_2026} general practitioners were practising in France, against {mg_2012} "
                           "on 1 January 2012 ({mg_var_pct}%), while all practising doctors went from {med_2012} to {med_2026} "
                           "(+{med_hausse_pct}%)."},
}


def fiches(figs: dict, A: dict, A_en: dict) -> dict:
    res = {}
    for lang, suf, AA in (("fr", "", A), ("en", "-en", A_en)):
        out = []
        for ident in ("cursus", "admissions", "generalistes"):
            fichier = "delais-" + ident + suf
            svg = figs[fichier + ".svg"]
            titre = html.unescape(re.search(r"<title[^>]*>(.*?)</title>", svg).group(1))
            src, note, lic = (pied_figure.lire(svg, c) for c in ("pied-source", "pied-note", "pied-licence"))
            if not src or not note or lic != LICENCES[lang]:
                raise Arret("fiche %s : pied illisible" % fichier)
            out.append(dict(id=ident, fichier=fichier, titre=titre, montre=MONTRE[lang][ident].format(**AA), source=src,
                            precaution=note))
        res[lang] = out
    return res


def csv_texte(r: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["serie", "annee", "valeur", "unite", "source"])
    for a, v in sorted(r["dd76"].items()):
        w.writerow(["places_pourvues_medecine", a, v, "places", "DREES Dossier 76, graphique 8 (ONDPS)"])
    for a, v in sorted(r["ondps"]["admis_medecine"].items()):
        w.writerow(["admis_medecine", a, v, "étudiants", "ONDPS, bilan 2021-2025, figure 1"])
    w.writerow(["medecins_actifs_diplome_etranger", 2012, r["etr12"], "médecins", "DREES RPPS, 1er janvier"])
    w.writerow(["medecins_actifs_diplome_etranger", 2026, r["etr26"], "médecins", "DREES RPPS, 1er janvier"])
    # 13/12/2026 : toutes les années 2012-2026, ensemble et médecine générale (2024 reconstitué par la DREES)
    for k, lib in (("ens", "medecins_actifs_ensemble"), ("mg", "medecins_actifs_medecine_generale")):
        for a in RPPS_ANS:
            w.writerow([lib, a, r["rpps"][k][a], "médecins", "DREES RPPS, 1er janvier" + (" (reconstitué)" if a == AN_REC else "")])
    src_cc = "Cour des comptes, Le troisième cycle des études de médecine (juillet 2026), tableau n° 10"
    for a in (2017, 2025):
        ouv, pourv = r["cc"]["tab"]["mg"][a]
        w.writerow(["postes_internat_medecine_generale_ouverts_cour_des_comptes", a, ouv, "postes", src_cc])
        w.writerow(["postes_internat_medecine_generale_pourvus_cour_des_comptes", a, pourv, "postes", src_cc])
    w.writerow(["objectif_national_medecine_seuil_minimal", "2026-2030", ARRETES_ONP["2026"]["min"], "professionnels à former",
                "arrêté du 16 octobre 2026, art. 2"])
    w.writerow(["objectif_national_medecine_par_an", "2026-2030", r["obj"]["par_an"], "professionnels à former par an",
                "arrêté du 16 octobre 2026, annexe I (seuil minimal / 5)"])
    for an, P in sorted(r["postes"].items()):
        src = POSTES[an][3] if an in POSTES else P["_ref"]
        univ = POSTES[an][4] if an in POSTES else P["_univ"]
        for k, lib in (("mg_I", "postes_ouverts_medecine_generale_hors_cesp"), ("mg_II", "postes_ouverts_medecine_generale_cesp"),
                       ("mg", "postes_ouverts_medecine_generale"), ("tot", "postes_ouverts_toutes_specialites")):
            w.writerow([lib, univ, P[k], "postes", src])
    for k, v in (("cursus_mg_premier_cycle_semestres", r["s1"]), ("cursus_mg_deuxieme_cycle_semestres", r["s2"]),
                 ("cursus_mg_troisieme_cycle_annees", r["mg"]), ("mandat_presidentiel_annees", r["mandat"]),
                 ("rapport_cursus_mandat", r["nmax"])):
        w.writerow([k, "", v, "", "texte en vigueur (Légifrance)"])
    return buf.getvalue()


def tableaux(r: dict, lang: str) -> dict:
    """Valeurs de la figure des généralistes, en tableau (13/12/2026) : chaînes déjà formatées, aucune valeur saisie.
    Servi par un shortcode de page qui lit le bloc `tableaux` (ou `tableaux_en`) de data/promesses_delais.json."""
    R = r["rpps"]
    n = fr if lang == "fr" else en
    if lang == "fr":
        ent = ["Au 1er janvier", "Médecins actifs", "Indice (2012 = 100)", "Généralistes actifs", "Indice (2012 = 100)"]
        rec = "%d (reconstitué par la DREES)"
    else:
        ent = ["On 1 January", "Practising doctors", "Index (2012 = 100)", "Practising GPs", "Index (2012 = 100)"]
        rec = "%d (reconstructed by DREES)"
    lignes = [[(rec % a) if a == AN_REC else str(a), n(R["ens"][a]), n(R["idx_ens"][a], 1), n(R["mg"][a]),
               n(R["idx_mg"][a], 1)] for a in RPPS_ANS]
    return {"generalistes": {"entetes": ent, "lignes": lignes}}


# ------------------------------------------------------------------ autotest
def _page(lang, quoi):
    def f(m):
        m["pages"][lang] = m["pages"][lang] + "\n" + quoi + "\n"
    return f


def _ondps(cle, v, sous=None):
    def f(m):
        (m["ondps"][sous] if sous else m["ondps"])[cle] = v
    return f


def _poste(an, col, delta, total_aussi=False):
    """Ajoute `delta` à la première valeur de CHU de la colonne (et, si demandé, au total publié de son annexe I)."""
    def f(m):
        for p in m["postes"][an]:
            h = (entete_mg if col == "mg" else entete_total)(p["mots"])
            if h is None or p["annexe2"]:
                continue
            gy = (h[1] + h[3]) / 2
            col_mots = [i for i, w in enumerate(p["mots"]) if re.fullmatch(r"\d+", w[4]) and w[1] < 500
                        and abs((w[1] + w[3]) / 2 - gy) < 20 and w[0] > h[2]]
            tot = [w for w in p["mots"] if w[1] > 500 and w[4] in ("TOTAL", "Total")]
            if total_aussi and not tot:
                continue
            if total_aussi:
                # ligne de total : le mot des unités (le plus bas, un total à espace de milliers en a deux) ; et le CHU de
                # plus grande valeur de la même page, pour que P1 tienne et que seule la garde visée morde
                tx = min(w[0] for w in tot)
                i = min((j for j in col_mots if abs(p["mots"][j][0] - tx) < 3), key=lambda j: p["mots"][j][1])  # brut-ok: autotest, choix du mot a muter (position), rien de publie
                j = max((j for j in col_mots if p["mots"][j][0] < tx - 2), key=lambda j: int(p["mots"][j][4]))  # brut-ok: autotest, CHU a muter, rien de publie
                for k in (i, j):
                    v = p["mots"][k]
                    p["mots"][k] = v[:4] + (str(int(v[4]) + delta),)
            else:
                w = p["mots"][col_mots[0]]
                p["mots"][col_mots[0]] = w[:4] + (str(int(w[4]) + delta),)
            return
        raise Arret("autotest : colonne %s introuvable dans l'arrete %s" % (col, an))
    return f


def _texte(src, avant, apres):
    def f(m):
        if avant not in m["textes"][src]["texte"]:
            raise Arret("autotest : ancre de mutation introuvable dans %s : %s" % (src, avant))
        m["textes"][src]["texte"] = m["textes"][src]["texte"].replace(avant, apres)
    return f


def _cc_mot(avant, apres):
    """Remplace un mot (unique) de la page du tableau n° 10 de la Cour des comptes."""
    def f(m):
        i = [k for k, w in enumerate(m["cc_mots"]) if w[4] == avant]
        if len(i) != 1:
            raise Arret("autotest : mot %r trouve %d fois page %d de la Cour des comptes" % (avant, len(i), CC_PAGE_T10))
        m["cc_mots"][i[0]] = m["cc_mots"][i[0]][:4] + (apres,)
    return f


def _rpps(specialite, an, v):
    """Remplace un effectif national de l'extrait RPPS (lieu du diplôme : ensemble)."""
    def f(m):
        h = m["rpps"][0]
        for row in m["rpps"][1:]:
            if row[1] == "00-Ensemble" and row[2] == specialite:
                row[h.index("effectif_%d" % an)] = v
                return
        raise Arret("autotest : ligne RPPS %s introuvable" % specialite)
    return f


def _onp(**k):
    def f(m):
        m["onp"]["2026"].update(k)
    return f


MUTATIONS = [  # (nom, mutation, garde qui DOIT arrêter)
    ("« quatre années » altere (rapport non entier)", _texte("L632-2", "d'une durée de quatre années", "d'une durée de trois années"), "D3"),
    ("admis 2023 altere", _ondps("2023", 10982, "admis_medecine"), "D6"),
    ("DREES 2003 altere", lambda m: m["dd76"].__setitem__(2003, 5200), "D5"),
    ("ONP altere", _ondps("onp_2021_2025", 51550), "D6"),
    ("total ONDPS 2016-2020 remplace par la somme DREES", _ondps("2016-2020", 43619, "quinquennaux_figure2"), "D6 bis"),
    ("reforme de 2023 appliquee a une cohorte anterieure", _texte("art37", "année universitaire 2023.", "année universitaire 2022."), "T1"),
    ("horloge demarree en deuxieme annee", _page("fr", "Former un généraliste prend au moins {del.duree} ans depuis l'admission, aux règles de 2023."), "T2"),
    ("inegalite stricte remplacee par une egalite (premiere phase de consolidation = loi + quatre ans jour pour jour)",
     _texte("instr", "dès le 2 novembre 2026", "dès le 23 décembre 2026"), "T4"),
    # Date passée (depuis le 03/11/2026, l'autotest tourne dans ce mode) : futur interdit, début constaté interdit sans preuve.
    ("date passee, phrase restee au futur", _page("en", "The reform is scheduled to apply on {del.debut_conso}."), "T3"),
    # 17/11/2026 : la preuve est archivée ; le témoin la retire, puis l'altère, et chaque fois T3 doit arrêter
    ("debut constate sans source archivee",
     lambda m: (m.__setitem__("preuve_debut", None),
                _page("fr", "La quatrième année a commencé le {del.debut_conso}, date prévue par l'instruction.")(m)), "T3"),
    ("preuve du debut alteree (constat retire)",
     lambda m: m.__setitem__("preuve_debut", m["preuve_debut"].replace("ont rejoint".encode("utf-8"),
                                                                       "rejoindront".encode("utf-8"))), "T3"),
    ("date en clair dans la page", _page("fr", "La quatrième année commence le 2&nbsp;novembre 2026."), "T3"),
    ("date non dite prevue", _page("en", "The fourth year begins on {del.debut_conso}."), "T3"),
    ("admis presentes comme entrants (FR)", _page("fr", "En 2025, {del.admis_2025} étudiants commencent des études de médecine."), "Q1"),
    ("admis presentes comme entrants (EN)", _page("en", "In 2025, {del.admis_2025} students started medical studies."), "Q1"),
    ("titre de figure ambigu", lambda m: m["libelles"]["fr"].__setitem__("t2", "Admissions en études de médecine, 1972-2025"), "Q1"),
    ("admis sans niveau", _page("fr", "En 2025, {del.admis_2025} étudiants ont été admis."), "Q2"),
    ("capacites appelees places", _page("fr", "Il y avait {del.capacites_2025} places en 2025."), "Q2"),
    ("valeur d'un CHU alteree dans l'arrete de 2025", _poste("2025", "mg", 1), "P1"),
    ("part de la medecine generale en hausse (CHU et total releves ensemble)", _poste("2026", "mg", 1000, total_aussi=True), "P2"),
    ("postes de medecine generale 2025 au-dessus de 2026 (CHU et total releves ensemble)", _poste("2025", "mg", 500, total_aussi=True), "P3"),
    ("postes ouverts appeles pourvus", _page("fr", "En 2026, {del.pg_mg_26} postes de médecine générale ont été pourvus."), "Q2"),
    ("duree du cursus sans la population (FR)",
     _page("fr", "Un généraliste se forme en au moins {del.duree} ans depuis la première année (règles applicables depuis la rentrée {del.an_reforme})."), "T2"),
    ("duree du cursus sans la population (EN)",
     _page("en", "A GP is trained in at least {del.duree} years from the first year (rules applying since the {del.an_reforme} academic year)."), "T2"),
    ("duree de l'internat sans la cohorte de la reforme (FR)",
     _page("fr", "Un interne de médecine générale obtient son diplôme au plus tôt {del.pg_internat} ans après son entrée en internat."), "Q2"),
    ("duree de l'internat sans la cohorte de la reforme (EN)",
     _page("en", "A general-practice resident obtains the diploma at the earliest {del.pg_internat} years after entering residency."), "Q2"),
    # 13/12/2026 (relecture R1 du lot promesses-d, § 7) : une mutation par garde nouvelle, chacune sur SA garde
    ("PDF de la Cour des comptes altere (empreinte)", lambda m: m["textes"]["cc"].__setitem__("sha", "0" * 64), "CC0"),
    ("Cour : postes ouverts 2025 de medecine generale != arrete relu (3 593 -> 3 594)", _cc_mot("593", "594"), "CC2"),
    ("citation des postes vacants alteree (43 -> 44)", _texte("cc", "(43 postes en 2025", "(44 postes en 2025"), "CC1"),
    ("Cour, tableau n° 7 : postes des anciennes epreuves 2024 alteres dans la note (692 -> 693)",
     _texte("cc", "(692 postes ouverts", "(693 postes ouverts"), "CC4"),
    ("Cour, tableau n° 7 : nouvelles epreuves 2024 != arrete relu (note et tableau releves ensemble, 7 974 -> 7 975)",
     lambda m: (_texte("cc", "(7 974 postes ouverts", "(7 975 postes ouverts")(m),
                _texte("cc", "9 485 8 666 8 919", "9 485 8 667 8 919")(m)), "CC5"),
    ("postes des anciennes epreuves appeles pourvus",
     _page("fr", "En 2024, {del.cc_ouv_anc_2024} postes des anciennes épreuves ont été pourvus."), "Q2"),
    ("affectations de docteurs juniors alterees dans l'extrait d'Egora", _texte("egora", "2 535 DJ", "2 536 DJ"), "DJ1"),
    ("citation de la Cour alteree (surnombre : bas -> haut de classement)",
     _texte("cc", "y compris ceux en bas de classement", "y compris ceux en haut de classement"), "D1 bis"),
    ("« moins de 1 % » de postes vacants ecrit en clair",
     _page("fr", "En 2025, moins de 1&nbsp;% des postes de médecine générale sont restés non pourvus."), "CC3"),
    ("postes ouverts de la Cour appeles pourvus", _page("fr", "En 2025, {del.cc_ouv_2025} postes de médecine générale ont été pourvus."), "Q2"),
    ("effectif RPPS absent (generalistes 2019)", _rpps("1-Médecine générale", 2019, ""), "R1"),
    ("note du Lisez-moi sur 2024 retiree de l'extrait", lambda m: m.__setitem__("rpps_note", ""), "R1"),
    ("generalistes actifs 2026 au-dessus de 2012", _rpps("1-Médecine générale", 2026, "101500"), "R2"),
    ("ensemble des medecins actifs sans hausse (2026 = 2012)", _rpps("0-Ensemble", 2026, "215930"), "R3"),
    ("seuil 2026-2030 non divisible par cinq", _onp(min=61231), "O1"),
    ("objectif par an sous les admis de 2025", _onp(min=50000, annualise=10000), "O2"),
    ("part de la medecine generale 2025-2026 au-dessus de 2024-2025 (CHU et total releves ensemble)",
     _poste("2025", "mg", 20, total_aussi=True), "P7"),
    ("intitule de l'annexe II (CESP) altere dans l'arrete de 2026",
     _texte("postes_2026", "AYANT SIGNÉ UN CONTRAT D'ENGAGEMENT DE SERVICE PUBLIC", "AYANT SIGNÉ UN CONTRAT"), "P8"),
]


def autotest(S: dict) -> list[str]:
    out = []
    for nom, mut, pref in MUTATIONS:
        m = copy.deepcopy(S)
        mut(m)
        try:
            verifier(m)
            raise Arret("mutation %s : aucune garde n'a mordu, controle ABSENT" % nom)
        except Arret as e:
            if not re.match(r"%s\b" % re.escape(pref) + (r"(?! bis)" if pref == "D6" else ""), str(e)):
                raise Arret("mutation %s : arretee par une autre garde que %s : %s" % (nom, pref, e))
            out.append("%s -> %s" % (nom, str(e)[:90]))
    return out


def main() -> int:
    try:
        return _main()
    except Arret as e:
        log("ARRET : " + str(e))
        log("Aucun fichier ecrit.")
        return 1


def _main() -> int:
    global LANG
    S = lire()
    r, g = verifier(S)
    for m in autotest(S):
        log("autotest : la mutation a mordu : " + m)
    cit = citations(S["textes"])
    A = dict(affichage(r, "fr"), **cit)
    A.update({k + "_tr": v for k, v in TR.items()})
    A["cit_art6a_en"] = CIT_ART6_EN
    A_en = dict(affichage(r, "en"), **cit)
    A_en.update({k + "_tr": v for k, v in TR.items()})
    A_en["cit_art6a_en"] = CIT_ART6_EN
    if set(A) != set(A_en):
        raise Arret("blocs affichage et affichage_en : cles differentes (%s)" % sorted(set(A) ^ set(A_en)))
    g.append("D1 bis : %d citations des textes retrouvees mot pour mot ; D1 ter : %d traductions, nombres controles"
             % (len(CITATIONS), len(TR)))
    figs = {}
    for LANG, suf, AA in (("fr", "", A), ("en", "-en", A_en)):
        figs["delais-cursus%s.svg" % suf] = fig_cursus(r, AA)
        figs["delais-admissions%s.svg" % suf] = fig_admissions(r, AA)
        figs["delais-cursus%s-m.svg" % suf] = fig_cursus_m(r, AA, figs["delais-cursus%s.svg" % suf])
        figs["delais-admissions%s-m.svg" % suf] = fig_admissions_m(r, AA, figs["delais-admissions%s.svg" % suf])
        figs["delais-generalistes%s.svg" % suf] = fig_generalistes(r, AA)
        figs["delais-generalistes%s-m.svg" % suf] = fig_generalistes_m(r, AA, figs["delais-generalistes%s.svg" % suf])
    LANG = "fr"
    # Ordinaux français en exposant dans les figures françaises (organe commun, 14/12/2026, A_ARBITRER § 6).
    figs = {n: (pied_figure.ordinaux(s) if "-en" not in n else s) for n, s in figs.items()}
    nv = parite_mobile(figs)
    try:  # témoin positif de la parité (organe commun, 06/11/2026)
        temoin_parite.exercer(parite_mobile, figs, log)
    except RuntimeError as e:
        raise Arret(str(e))
    fi = fiches(figs, A, A_en)
    n = prose({"fiches " + l: "\n".join(f["titre"] + "\n" + f["montre"] for f in v) for l, v in fi.items()}, r["an_reforme"], S.get("passee", False),
              preuve_debut(S), moins_1_faux(r))
    g.append("parite des %d figures telephone (%d valeurs dessinees) ; Q1-Q2 sur les fiches Reutiliser"
             % (len([k for k in figs if k.endswith("-m.svg")]), nv))
    if "--check" in sys.argv[1:]:
        for x in g:
            log("OK " + x)
        log("--check : %d gardes tenues, rien ecrit." % len(g))
        return 0
    import cairosvg
    csvt = csv_texte(r)
    T_ = S["textes"]
    payload = {
        # 13/12/2026 : données nouvelles (Cour des comptes, généralistes actifs 2012-2026, objectif par an) : le relevé
        # avance avec elles (règle « releve_le ne bouge qu'avec une donnée », CLAUDE.md du site)
        "releve_le": "2026-12-13",
        "_licence": "CC BY 4.0 — compilation Stéphane Lalut ; sources Légifrance (DILA), DREES, ONDPS, Bulletin officiel santé, "
                    "Cour des comptes",
        "meta": {"page": "https://" + PAGE_URL, "protocole": "fiches de preuve v2, volet Délais, E1 à E3 ; refonte du 12/10/2026",
                 "textes": {k: {"id": v["id"], "sha256": v["sha"]} for k, v in T_.items()},
                 "definitions": {
                     "duree_cursus": "somme des durées minimales écrites (sans redoublement, interruption ni passerelle), "
                                     "pour les étudiants qui commencent le troisième cycle (internat) à partir de la rentrée "
                                     "%d ; comptée depuis la première année d'études, ou depuis l'admission en deuxième "
                                     "année du premier cycle (une année de moins)" % r["an_reforme"],
                     "niveau_d_admission": "places pourvues et admis comptent des admissions en deuxième année du premier "
                                           "cycle, ou directement en troisième année pour certaines passerelles ; la "
                                           "première année n'est pas comptée",
                     "places_pourvues": "jusqu'en 2009, numerus clausus principal ; à partir de 2011 (2010 partiellement), "
                                        "numerus clausus principal et complémentaire, passerelles et droits au remords "
                                        "(DREES, note du graphique 8) ; places pourvues et non places ouvertes",
                     "admis_2021_2025": "étudiants admis en deuxième année du premier cycle (ou en troisième par une "
                                        "passerelle), relevés par l'ONDPS auprès des universités",
                     "capacites_accueil": "places en deuxième et troisième années du premier cycle votées chaque année par "
                                          "chaque université (code de l'éducation, art. L631-1) ; ce ne sont pas des admis",
                     "onp": "objectif national pluriannuel de professionnels à former, fixé par l'État pour 2021-2025 "
                            "(arrêté du 13 septembre 2021, selon l'ONDPS) ; un nombre à former, ni des admis ni des diplômés",
                     "total_2016_2020": "somme sur 5 ans du numerus clausus total, passerelles comprises (ONDPS, note 6) ; "
                                        "lu sur l'image de la figure 2, relu le 12/10/2026, contrôlé par la hausse de 27 % "
                                        "et la moyenne annuelle de 8 700 places imprimées dans le texte",
                     "diplome_etranger": "médecins actifs au 1er janvier dont le diplôme a été obtenu à l'étranger : un "
                                         "stock, pas un flux d'arrivées ; le lieu du diplôme ne dit pas la nationalité",
                     "postes_internat_ouverts": "postes OUVERTS par les arrêtés annuels aux étudiants qui entrent en "
                                                "troisième cycle (internat), par spécialité : annexe I hors contrat "
                                                "d'engagement de service public (CESP), annexe II CESP ; ce ne sont pas des "
                                                "postes pourvus ; lus par position dans les extraits du JO authentifiés, "
                                                "somme des 28 CHU égale au total publié",
                     "debut_consolidation": "date PRÉVUE par l'instruction du 21 mai 2026 (document non opposable), non "
                                            "constatée au relevé",
                     # 13/12/2026
                     "postes_pourvus_cour_des_comptes": "postes d'internat de médecine générale ouverts, et pourvus à "
                                                        "l'issue de la procédure d'affectation, en 2017 et en 2025 : Cour des "
                                                        "comptes, tableau n° 10, p. 65, « d'après les arrêtés d'ouverture et "
                                                        "données ONDPS », lu par position ; postes ouverts de 2025 égaux à "
                                                        "ceux de l'arrêté du 30 juillet 2025, annexes I et II (CESP "
                                                        "compris) ; un poste vacant est un poste ouvert non choisi, et la "
                                                        "procédure ouvre à dessein plus de postes que de candidats (p. 62)",
                     "generalistes_actifs": "médecins enregistrés à l'Ordre, actifs au 1er janvier, de spécialité agrégée "
                                            "« 1-Médecine générale » (DREES, RPPS, onglet « Effectifs par lieu diplome », "
                                            "ligne nationale) : un effectif présent, non un flux ; 2024 reconstitué par la "
                                            "DREES (extraction au 30 septembre " + str(AN_REC) + ") ; indice = effectif / effectif de 2012 × 100",
                     "objectif_par_an": "seuil minimal de l'objectif national pluriannuel 2026-2030 pour la médecine "
                                        "(arrêté du 16 octobre 2026) divisé par les cinq années de la période ; l'annexe I "
                                        "de l'arrêté imprime la même valeur annualisée ; un nombre de professionnels à "
                                        "former, comparé aux étudiants admis en 2025 (ONDPS)",
                     "part_medecine_generale": "postes de médecine générale / postes de toutes spécialités, annexes I et II "
                                               "des arrêtés (2023-2024 : arrêté du 31 juillet 2023 modifié)"},
                 "ecart_documente": {"2016-2020": "la somme des valeurs DREES dépasse de %d le total imprimé par l'ONDPS ; "
                                                  "non expliqué (la valeur 2020 de la DREES porte un astérisque sans légende "
                                                  "trouvée) ; publié, non corrigé" % r["ecarts"]["2016-2020"]}},
        "gardes": g,
        "calcul": dict({k: v for k, v in r.items() if k not in ("dd76", "ondps", "lois631", "versions631", "postes", "cc",
                                                                   "rpps", "obj")},
                       cc_vacants=r["cc"]["vac"], cc_part_vacants_mg=(r["cc"]["part_mg_2017"], r["cc"]["part_mg_2025"]),
                       cc_part_non_pourvus_toutes_2025=r["cc"]["part_np_tot_2025"], objectif_par_an=r["obj"],
                       cc_postes_anciennes_epreuves_2024={"ouverts": r["cc"]["anc_2024"][0], "pourvus": r["cc"]["anc_2024"][1]},
                       generalistes_variation_pct=r["rpps"]["var_mg"], medecins_hausse_pct=r["rpps"]["hausse_ens"]),
        "series": {"places_pourvues": r["dd76"], "admis_2021_2025": r["ondps"]["admis_medecine"],
                   "postes_internat_ouverts": {(POSTES[a][4] if a in POSTES else P["_univ"]): {k: v for k, v in P.items()
                                                                                     if k != "part" and not k.startswith("_")}
                                               for a, P in sorted(r["postes"].items())},
                   "medecins_actifs_rpps": {"ensemble": r["rpps"]["ens"], "medecine_generale": r["rpps"]["mg"]},
                   "postes_medecine_generale_cour_des_comptes": {
                       str(a): {"ouverts": v[0], "pourvus": v[1]} for a, v in sorted(r["cc"]["tab"]["mg"].items())},
                   "postes_toutes_specialites_cour_des_comptes": {
                       str(a): {"ouverts": v[0], "pourvus": v[1]} for a, v in sorted(r["cc"]["tab"]["tot"].items())}},
        "affichage": A,
        "affichage_en": A_en,
        "tableaux": tableaux(r, "fr"),
        "tableaux_en": tableaux(r, "en"),
    }
    txt_json = json.dumps(payload, ensure_ascii=False, indent=1, default=str)
    if (OUT_DATA.exists() and OUT_DATA.read_text(encoding="utf-8") == txt_json and OUT_CSV.exists()
            and OUT_CSV.read_text(encoding="utf-8-sig") == csvt
            and all((OUT_IMG / n).exists() and (OUT_IMG / n).read_text(encoding="utf-8") == s for n, s in figs.items())
            and OUT_FIGURES.exists() and json.loads(OUT_FIGURES.read_text(encoding="utf-8")) == fi):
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
    log("Ecrit : data/promesses_delais.json, static/promesses_delais.{json,csv}, data/figures_delais.json, %d figures SVG + PNG"
        % len(figs))
    return 0


if __name__ == "__main__":
    sys.exit(main())
