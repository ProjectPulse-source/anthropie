# Fiche de conception — La France réduit-elle ses émissions ou les déplace-t-elle ?

<!-- Ouverte par la session SEO/GEO ANTHROPIE sur décision de l'auteur du 02/12/2026 (arbitrage définitif, point 5 ;
pièces : D:\PRO\06_PROMOTION\AUDIT_ANTHROPIE_FR_EN_2026-12-01\ARBITRAGE_Scientifique_Editorial_2026-12-02.md et
ARBITRAGE_Definitif_Anthropie_2026-12-02_soir.md ; instruction préalable : INSTRUCTION_PAGE_POLLUTION_2026-12-02.md du
même dossier). Fiche de conception seulement : aucun texte de page n'est écrit. -->

Page : `/la-france-reduit-elle-ses-emissions-ou-les-deplace-t-elle/` (FR) · `/en/<slug-en à fixer>/` (EN, après relecture du pilote FR) · ouverte le 2026-12-02

## Forme

**Données (`quantitatif`)**, avec une section causale bornée. La page publie des séries (Insee-SDES 1990-2025 ; Eurostat
2010-2024 pour les 27 pays) : elle déclare `donnees:` et prend **tout** le modèle vérifié par machine. Critères recopiés :
- carte de partage et vignette ;
- résultat en une phrase en tête ;
- figure signature SVG et PNG, avec version téléphone ;
- bloc « Réutiliser » ;
- Dataset, JSON et CSV ;
- jetons sans chiffre saisi à la main ;
- gardes vues mordre.

**Trois niveaux, voulus par l'auteur, qui structurent l'exposé :**
1. **comptable** : ce que disent les périmètres (territoire, unités résidentes, empreinte, importées, exportées) ;
2. **économique** : ce qui fait bouger les émissions importées (demande, structure des importations, intensité carbone
   des partenaires) ;
3. **causal** : ce que les études qui testent une délocalisation trouvent, et ce qu'elles ne peuvent pas trouver.

Aucune lecture anthropique dans l'exposé ; le cadre n'apparaît qu'en conclusion, dans un bloc séparé, comme
généralisation de ce que le lecteur vient d'établir.

## Fiche de conception

### Question centrale

La baisse des émissions françaises depuis 1990 est-elle une réduction, ou une part de ces émissions est-elle passée
dans des biens importés, et que permettent réellement de conclure les données et les études ?

### Enjeu

Le débat public oppose deux récits qui citent les mêmes chiffres : « la France a réussi sa baisse » et « la France a
délocalisé ses émissions ». Un enseignant de SES (chapitre de Terminale sur l'action publique pour l'environnement), un
journaliste ou un assistant d'IA ont besoin de savoir ce que les comptes établissent, ce qu'ils ne peuvent pas
établir, et à quel niveau (comptable, économique, causal) chaque affirmation se place.

### Croyance initiale

La baisse intérieure aurait été compensée par une hausse des émissions importées : on aurait déplacé plutôt que réduit.

### Découverte principale

**Hypothèse de travail, à établir par le calcul annoncé (condition 3), pas encore un résultat publiable.** Sur le
fichier du site (*Insee Première* n° 2130, octobre 2026, relevé du 16/10) :

| Période | Unités résidentes | Empreinte | Émissions importées |
|---|---:|---:|---:|
| 1990-2008 | −2,9 % | +16,3 % | **+47,9 %** |
| 2008-2025 | −30,3 % | −30,5 % | **−29,0 %** |
| 1990-2025 | −32,4 % | −19,1 % | +5,0 % |

**Hypothèse infirmée le 02/12** par la famille des pentes (toutes les années de départ de 2000 à 2015,
`06_PROMOTION\AUDIT_ANTHROPIE_FR_EN_2026-12-01\PHASE_A_SCENARIOS_PAGE_EMISSIONS_2026-12-02.md`). Le « même rythme depuis
2008 » est un artefact du pic de 2008. **Quelle que soit l'année de départ, les importées baissent moins vite que les
émissions des résidents** : l'écart va de 1,3 point (départ 2008) à 40 points (2001), et depuis 2000 les importées
augmentent (+6,5 %). La découverte principale devient cette sensibilité, sans cause présumée.

**Points ouverts :**
- **2008 a été choisi après lecture de la série**, comme maximum de l'empreinte et des importées. La page donnera aussi
  une coupure fixée d'avance (2010-2025 : −27,3 %, −24,3 %, −17,8 %).
- **Écart −35 % / −32,4 % : résolu le 02/12.**
  - Le −35 % est celui du résumé de la publication du SDES « L'empreinte carbone de la France de 1990 à 2025 », publiée le
    13/10/2026 (et non en novembre) : <https://www.statistiques.developpement-durable.gouv.fr/lempreinte-carbone-de-la-france-de-1990-2025>.
  - Il porte sur les **émissions intérieures pour la demande française** : ménages directs, plus production intérieure,
    **hors exportations**. Recalcul sur le fichier du site : 1990 = 130 + 293 = 423 Mt ; 2025 = 100 + 175 = 275 Mt ;
    soit −35,0 %.
  - Les **unités résidentes** (AEA, exportations comprises) baissent de −32,4 % (588,4 → 397,9 Mt).
  - L'arbitrage du 02/12 attribuait le −35 % aux unités résidentes : c'est la confusion de périmètre que la page doit
    prévenir. Elle nommera chaque série par son périmètre exact.
  - Le SDES donne aussi les émissions territoriales (Secten) : 359 Mt en 2025.
  - Édition retenue : *Insee Première* n° 2130 et SDES, octobre 2026 ; 2025 provisoire.

### Mécanisme explicatif

Les émissions d'un pays dépendent du périmètre compté :
- **territoire** : ce qui est émis sur le sol ;
- **unités résidentes** : ce qu'émettent les résidents, où qu'ils soient ;
- **empreinte** : ce qu'émet la production de ce que consomme la demande finale du pays, y compris à l'étranger.

L'écart entre ces mesures bouge sous trois forces distinctes :
- **la demande** : quantités et composition de la consommation ;
- **la structure des importations** : ce que l'on achète, et à qui ;
- **l'intensité carbone des partenaires**, qui décarbonent eux aussi.

Une délocalisation n'est qu'une des causes possibles d'une hausse des importées. Le niveau causal ne se lit pas dans les
comptes : il exige des études qui isolent une politique, par exemple le marché européen des quotas, ou un secteur.

### Preuve décisive

La décomposition par période, à édition unique, des trois séries, et la même décomposition sur les 27 pays de l'Union
(Eurostat `env_ac_ghgfp`, 2010-2024), après explication de l'écart Insee-Eurostat sur 2010.

Pour le niveau causal : les études lues **au texte**, avec période, règle ou prix du carbone en cause, et puissance du
test quand elle est donnée.
- Naegele et Zaklan (2019) et Dechezleprêtre et al. (2022) : fuites de carbone non détectées sous le marché européen des
  quotas.
- Meyfroidt et al. (2010) : un déplacement établi pour les forêts.

Le verdict « non détecté » se date, et se lit selon la note de méthode du 02/12 (non-détection ≠ absence établie).

### Pouvoir discriminant

**Explications rivales :**
- **(a) Délocalisation des industries émettrices** : thèse des « havres de pollution » ; repris dans le débat public.
- **(b) Décarbonation réelle de la production intérieure** : mix électrique, efficacité, recul de secteurs.
- **(c) Évolution de la demande et de la structure des importations.**
- **(d) Décarbonation des pays partenaires**, qui abaisse l'intensité des biens importés.

**Témoin qui les départage une variable à la fois :**
- la décomposition par période (1990-2008 contre 2008-2025) ;
- la comparaison des 27, où des pays de structures industrielles différentes ont des trajectoires d'empreinte
  différentes.

**Réponses aux quatre questions de la fiche :**
- **Que révèle le graphe qu'une série isolée ne montre pas ?** Le retournement des importées après 2008, invisible dans
  le bilan 1990-2025, qui donne +5 %.
- **Quelles explications départage-t-il ?** Il affaiblit (a) comme explication principale après 2008. Il ne départage pas
  (b), (c) et (d) : il faut les études.
- **Résiste-t-il à un autre périmètre, indicateur ou période ?** À calculer, pas à affirmer : coupure 2010, édition SDES
  antérieure, périmètre Eurostat.
- **Quel levier, contrainte ou risque aide-t-il à voir ?** Qu'une politique climatique jugée sur le seul territoire peut
  manquer un report, et qu'un report constaté comptablement ne prouve pas une délocalisation.

Si le calcul ne tranche rien, la page le dira : « ce graphe décrit, il ne tranche pas ».

### Limite

- **Séries** : les années 1990-2009 sont rétropolées, la dernière est provisoire, et chaque édition révise les
  précédentes.
- **Comptes** : ils ne disent rien des causes.
- **Études causales** : elles ne testent qu'un axe (spatial), une politique et une période.
- **Polluants** : la page porte sur les gaz à effet de serre. Les polluants locaux et les déchets en sont exclus, d'où le
  titre « émissions », retenu par l'auteur, plutôt que « pollution ».
- **Exportations** : la page traite l'empreinte et les émissions importées. Les émissions exportées sont dites en une
  phrase, sauf si le calcul montre qu'elles changent la lecture.

### Valeur finale

Un enseignant, un journaliste ou un assistant d'IA peut dire en une phrase juste ce que les chiffres établissent :
- sur quelle période ;
- dans quel périmètre ;
- à quel niveau (comptable, économique ou causal) ;
- avec le fichier et la figure réutilisables.

### Singularité

**À établir par la condition 5, non supposée.** Cette page existerait parce qu'elle réunit, sur une même figure, la
lecture par période des trois séries, la comparaison des 27 et le verdict daté des études causales. Y, à lire avant
d'écrire, est ce que proposent déjà :
- l'*Insee Première* n° 2130 et le SDES ;
- le *Trésor-Éco* n° 280 ;
- le Focus 101 du CAE ;
- deux manuels de SES.

Lecture du 02/12 (concurrence, ci-dessus dans « Étapes ») : aucun ne propose cette réunion. La singularité tient donc,
sous réserve des sources non lues ; la page cite l'Insee Analyses n° 126 et Cotterlaz et Gouel (2026), et s'en démarque.

### Raccords

- **Activité d'enseignant** (`/enseignants/environnement/`) : retenue ; sa question sur les deux totaux renvoie à la page,
  qui porte le détail (« un objet, un domicile »).
- **Découplage énergie-croissance** (`/decouplage-energie-croissance/`) : retenu ; il traite la relation au PIB, la page
  traite le périmètre.
- **Boucle anthropique** (`/boucle-anthropique/`) : retenue en conclusion seulement. Elle porte déjà les cas des
  transitions forestières et des fuites de carbone ; elle garde une phrase et un lien, et le détail vit ici.
- **AWP-04** : retenu ; il tient déjà la réserve « écart compatible, non mesuré ».
- **Effet rebond** : écarté du corps (autre question), lien en « pour aller plus loin ».
- **Définition de l'anthropie** : en conclusion, comme généralisation. On teste si un mécanisme de déplacement est
  observable ; on ne le présuppose pas.
- **Livre *ANTHROPIE*** : écarté du corps, et pas d'appel au livre dans la démonstration. Le bloc livre du gabarit
  s'applique selon la règle du site.

**Rattachement** : bloc « Chiffres et règles, vérifiés à la source » (`ressource.bloc: "guides"`), comme le découplage et
les déchets radioactifs. Ce n'est ni un onglet de dossier, ni un prolongement.

**Critère d'arrêt** (instruction du 02/12, conservé par l'arbitrage) :
- si la comparaison des 27 n'est pas calculable proprement, ou si Y propose déjà la même réunion, ne pas créer la page ;
- porter alors la lecture par période en une section de l'activité d'enseignant, avec un encadré « ce que trouvent les
  études ».

## Fiche D0

- **Résultat visé** : la page réemployée ou citée comme référence par des enseignants, des journalistes ou des
  assistants d'IA. Indicateurs : citation ou lien entrant nommé, téléchargement du CSV et de la figure, réponse du bloc
  GEO qui cite la page. Aucun objectif d'impressions.
- **Diagnostics** :
  - requêtes nouvelles du champ dans la Search Console (émissions importées, empreinte carbone, délocalisation, fuites de
    carbone) ;
  - question C04 du bloc GEO du test mensuel (`06_PROMOTION\VEILLE_GEO\test_ia\corpus.json`), posée le 02/12 avant la
    page : réponse sans le site ;
  - visites GoatCounter de la page et de l'activité d'enseignant.
- **État initial** :
  - Search Console du 02/04 au 30/11/2026 : zéro requête identifiable du champ sur le site ;
  - effet rebond : 1 156 impressions, 2 clics (instruction du 02/12) ;
  - C04 du 02/12 : site absent (`VEILLE_GEO\test_ia\2026-12\C04_reponse.md`).
- **Dates de relevé** : J+30 et J+90 après publication, à inscrire dans `06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md`
  à la publication.

## Étapes de la méthode

- Fiche de conception : fait (2026-12-02, ce fichier ; aucun texte de page écrit).
- Plan d'outils (`outils_du_produit.py ressource`) : fait (2026-12-02). Outils à activer :
  - méthode des ressources, MAGNIFIER pour le texte ;
  - séries publiques (`sources` : `insee_series`, `eurostat`) ;
  - vérificateur de références ;
  - relecture de langue (`check_langue.py`) ;
  - recette navigateur ;
  - panel de lecteurs, si page pilote.
- Vérification des chiffres à la source :
  - écart −35 % / −32,4 % : fait (2026-12-02 ; publication SDES du 13/10/2026 lue ; recalcul sur `static/empreinte_carbone.csv`) ;
  - écart Insee-Eurostat de 2010 : expliqué, en partie seulement vérifié (2026-12-02).
    - Note méthodologique SDES d'octobre 2026, § 3.2, p. 40-41 (copie et empreinte :
      `D:\PRO\06_PROMOTION\AUDIT_ANTHROPIE_FR_EN_2026-12-01\sources_lues\`) : la méthode française (SNAC simplifiée) donne
      +6 % par rapport à FIGARO brut en 2023 (583 contre 549 Mt) et +8 % en 2010. L'écart porte surtout sur les
      importations destinées aux consommations intermédiaires. Les évolutions concordent : −22 % contre −21 % de 2010 à 2023.
    - **Confirmé par les métadonnées d'Eurostat** (27/01/2026) : l'agrégat `TOTAL` du jeu `env_ac_ghgfp` exclut les émissions
      directes des ménages ; `TOTAL_HH` les inclut. Le calcul retrouve le niveau publié : en 2010, 754 / 1,08 ≈ 698 Mt, moins
      141 Mt de ménages ≈ 557 Mt, contre 559,7 Mt. Le choix change la part importée (UE 2018 : 40 % sans les ménages, 33 %
      avec) ; il s'écrit et s'applique de la même façon aux 27 pays.
    - Conséquence pour la page : la comparaison des 27 se fera sur Eurostat seul, en évolutions, sans mêler ses niveaux
      à ceux de l'Insee.
- Lecture de la concurrence (condition 5) : fait (2026-12-02, `06_PROMOTION\AUDIT_ANTHROPIE_FR_EN_2026-12-01\CONCURRENCE_PAGE_EMISSIONS_2026-12-02.md`).
  **Critère d'arrêt non atteint.** Aucune publication lue ne propose la lecture par périodes chiffrée, la comparaison des
  27, le verdict daté des études ni la distinction explicite entre comptable, économique et causal. Points restants :
  - à citer, et dont se démarquer : Insee Analyses n° 126 ; Cotterlaz et Gouel (CEPII 2025, *Ecological Economics* 2026) ;
  - confusion à corriger dans les sources : Rexecode, Repères n° 21 (juillet 2026), lit l'écart comme une fuite ; Insee
    Première n° 2130 et SDES citent la délocalisation sans la tester ;
  - non lus : Lelivrescolaire et Nathan 2024 (accès refusés), rapport du HCC 2020, presse et think tanks.
- Études lues au texte (condition 4) : fait (2026-12-02, `06_PROMOTION\AUDIT_ANTHROPIE_FR_EN_2026-12-01\ETUDES_FUITES_LUES_2026-12-02.md` ;
  pièces et SHA-256 dans `sources_luesuites\`). Verdicts codés selon la note de méthode :
  - Naegele et Zaklan (2019) : non détecté ;
  - Dechezleprêtre et al. (2022) : absence établie au-dessus de 14,4 %, non-détection en dessous ;
  - Colmer et al. (2023, France) : non détecté ;
  - OCDE (2024, 2015-2021) : environ 13 %, moyenne simple du ciment et de l'acier, sans intervalle ;
  - Meyfroidt et al. (2010) : déplacement de niveau 1 ; chiffres d'AWP-07 v2 exacts ; la France figure dans l'étude.
  **Phrase d'ensemble** : ni délocalisation massive établie, ni absence établie ; le verdict change avec la période et
  le prix ; aucune étude lue ne mesure des émissions déplacées de la France vers l'étranger.
  **À contrôler avant tout usage public** (calculs de Fable, pas des auteurs) : la lecture « 3 % » plutôt que « 0,031 % »
  chez Naegele et Zaklan (variable en logarithme), et la portée de leur borne sur flux nets.
- Calcul européen annoncé avant d'être fait : fait (2026-12-02).
  - Protocole : `06_PROMOTION\AUDIT_ANTHROPIE_FR_EN_2026-12-01\PROTOCOLE_CALCUL_EMISSIONS_2026-12-02.md`.
  - Résultats : `calcul_27\RESULTATS_CALCUL_27_2026-12-02.md` ; témoins exacts.
  - **Entre les 27 pays : indéterminé** (rho de −0,11 à +0,13 selon la variante).
  - **France, 2010-2024 : compatible avec un déplacement** au sens du protocole (C2 ; intérieur −30,2 %, étranger −8,4 %).
  - **France, 2010-2019 : indéterminé** (écart de 5,3 points). Le verdict dépend de la période : la page le présente en
    deux périodes.
- Protocole du type `quantitatif` : non fait (après la lecture des études).
- Scénarios d'architecture : fait (2026-12-02). Trois scénarios, arbitrés par l'auteur le 02/12
  (`06_PROMOTION\AUDIT_ANTHROPIE_FR_EN_2026-12-01\ARBITRAGE_PhaseA_Emissions_2026-12-02.md`).
  - **Figure signature (C)**, titre révisé le 02/12 (`ARBITRAGE_Figure_Signature_Emissions_2026-12-02.md`) : « Pour
    satisfaire la demande française, les émissions ont évolué plus favorablement en France qu'à l'étranger » ; aide à la
    lecture : « Chaque point indique la variation des émissions entre l'année choisie et 2025. » Variations cumulées jusqu'en
    2025 des deux composantes de l'empreinte (produite en France, produite à l'étranger, pour la demande française),
    pour les 26 départs de 1990 à 2015 : trait discontinu jusqu'en 2009 (rétropolé), plein ensuite. Ligne zéro, aplat
    entre les courbes, libellés directs.
  - **Architecture (A)** : sept questions du lecteur. Réponse immédiate ; évolutions comparées ; conventions
    comptables ; mécanismes économiques ; Europe (nuage des 27, quatre configurations, diagonale) ; études causales ;
    généralisation anthropique.
  - **Phrase-résultat** : « La France a réduit son empreinte carbone, mais les émissions produites à l'étranger pour
    satisfaire sa demande ont moins reculé que celles produites en France. Cela ne signifie pas nécessairement qu'elle
    a déplacé sa pollution. »
  - **Contrôles** : sens de l'écart 26/26 (1990-2015) avant arrondi, arrivée en 2025 comme en 2024 ; écart de 3,1 points
    (2008) à 64,5 points (1993) ; seconde voie de calcul concordante à 0,5 point près. Maquette v2 :
    `06_PROMOTION\AUDIT_ANTHROPIE_FR_EN_2026-12-01\maquettes_emissions\`.
- Panel avant : non fait. La page est neuve ; panel prévu si elle est déclarée pilote.
- Contre-expertise de phase A : non fait (si une décision en dépend : critère d'arrêt, choix de la figure).
- Gardes vues mordre, figures téléphone (`controle-figures`), relecture de langue, recette 320-1 280 (`recette.py`) :
  non fait (phase B).
- Panel après, gate éditorial, relecture phrase à phrase FR et EN, instantané de relecture, contre-expertise de la page :
  non fait (phase B).
- Accord de l'auteur : décision de principe donnée le 2026-12-02 (créer, sous conditions, sous ce titre) ; accord de
  publication non donné.
