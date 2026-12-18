# CLAUDE.md

## Stack

Static site for **stephane-lalut.com** (Stéphane Lalut, économiste). Hugo Extended **0.147.0**, Sass natif Hugo, vanilla JS, **zéro dépendance npm**. Déployé sur GitHub Pages via `.github/workflows/hugo.yml` à chaque push sur `main`. *(Le domaine anthropie.fr n'a jamais été détenu — aftermarket Premium GoDaddy, dossier clos 2026-06-04 : ne jamais le référencer comme site vivant.)*

## Layouts & partials clés

Section `awp` : quatre sorties par working paper — `single.html` plus **BibTeX / RIS / EndNote**, déclarées en `outputFormats` dans `hugo.toml`. L'URL `/awp/` redirige vers `/serie-awp/` par `aliases` ; les pages individuelles restent en `/awp/awp-01/`.

Fiche livre (`livres/single.html`, maquette B+ v2 validée le 07/11/2026) : le livre reste visible à chaque étape — marge d'achat collante sur ordinateur, barre compacte sur téléphone (`partials/book-barre.html` + `static/js/book-barre.js`, cachée quand la marge ou le second appel `partials/book-appel.html` est à l'écran). Blocs propres à un livre par champs facultatifs (`surtitre`, `accroche`, `extrait_voix`) ; un composant HTML du corps (`book-parcours`, `book-colonnes`…) qui est une liste s'inscrit aux exemptions de `main li` dans `_typography.scss`.

Page `/livres/` (maquette A « La une », retenue par l'auteur le 15/12/2026 ; `D:\PRO\06_PROMOTION\MAQUETTES_PAGE_LIVRES_2026-12-15\`) : un livre à la une (`une:` de l'index de chaque langue ; **la page anglaise met obligatoirement à la une un livre en anglais**, auteur 17/12/2026, *ANTHROPY* à cette date, sinon le build s'arrête ; même mise en page : le livre, puis une feuille blanche par preuve), puis les autres sous leur question (`commencer`, question du lecteur en marine, plus visible : demande de l'auteur) ; preuves par `partials/livre-preuves.html` (revues des fiches de publications qui renvoient au livre, escales en accès libre, page en ligne : `en_ligne` de `commencer` sinon `ressources_livre`) ; « Ce qui relie ces livres » replié ; « Prolonger la lecture » (`partials/prolonger-lecture.html`, commun avec `/publications/`). Plus de groupes « corpus » / « autres ouvrages ». Aucun chiffre de ventes (auteur, 15/12).

Menu : la rubrique en cours se calcule dans `partials/menu-actif.html` (sous-pages comprises), onglet sur le bord du bandeau.

Section `publications` : tuile de revue **160×107** (`.pub-thumb`, `_publication-card.scss`) que réemploie le mur presse de `/a-propos/` (`partials/presse-wall.html`, liens `/publications/#<slug>`).

Page `/publications/` (maquette A « La une », retenue par l'auteur le 15/12/2026 ; arbitrage `D:\PRO\06_PROMOTION\MAQUETTES_PUBLICATIONS_2026-12-15\ARBITRAGE.md`) : signature, accroche de l'auteur, revues en toutes lettres (chacune filtre le catalogue), la une, « Explorer par sujet », catalogue, « Prolonger la lecture ». **Une publication nouvelle = une fiche** avec `genre` et `sujets:` (ids de `data/sujets_publications.yaml`, plusieurs possibles ; fiche sans sujet ou sujet inconnu = construction arrêtée). **La fiche d'une publication ne se lit pas** (auteur, 18/12/2026) : sa page est un renvoi vers son entrée du catalogue, `/publications/#<slug>` (`layouts/publications/single.html`, sur le modèle d'une page d'alias), et le flux principal (`layouts/home.rss.xml`) comme celui des publications renvoient à l'article chez la revue, avec la revue dans le titre et le chapô ; avant, le flux principal menait à une fiche vide. La une est la liste `une:` de `content/publications/_index.md` (lue aussi par la page anglaise ; complétée par les plus récentes si elle est courte) : la changer est le seul geste pour renouveler la une. Aucun compte affiché (auteur, 26/11). Entrée du catalogue : `partials/publication-entree.html` (« Pour aller plus loin » et DOI dans le repli).

⚠ `assets/js/hero-flowfield.js` existe dans le dépôt mais n'est plus chargé (canvas supprimé lors du redesign home).

## CSS

Point d'entrée `assets/scss/main.scss`. Les paramètres de design exposés à Hugo (taille H1 hero, gabarit emblème livre) vivent sous `[params.design]` dans `hugo.toml` — modifier là plutôt qu'en dur dans le SCSS quand la valeur est référencée par un template.

## Ajout d'un nouvel AWP

Procédure compacte documentée dans [`docs/CHECKLIST_AJOUT_AWP.md`](docs/CHECKLIST_AJOUT_AWP.md). Points sensibles à retenir :

1. **Convention multilingue par suffixe** : créer `content/awp/awp-NN.md` (FR) + `content/awp/awp-NN.en.md` (EN). Pas de bundle `content/awp/awp-NN/index.md`.
2. **Hero index à mettre à jour manuellement** : `layouts/index.html` lignes 18-22 contient le compteur AWP écrit en lettres (FR et EN). À incrémenter à chaque ajout.
3. **Linter de cohérence** : `python scripts/check-corpus-counters.py` doit sortir 0 avant commit. Détecte les chiffres durs obsolètes (`cinq Anthropie Working Papers` quand on passe à 6, etc.).
3 ter. **Doctrine du dépôt échelonné** (décision auteur, 2026-08-02) — vaut pour SSRN, MPRA, SocArXiv et toute plateforme à modération : **jamais plus de 1 à 2 dépôts à la fois**. On dépose, on surveille avec `python scripts/check_deposits_status.py`, et **on ne pose le suivant qu'une fois le précédent ACCEPTÉ**. Preuve : 5 dépôts MPRA en 18 minutes le 07/04/2026 sont restés bloqués 118 jours, alors qu'un dépôt isolé le 08/05 a été accepté en 7 jours. Ne jamais rattraper un retard en déposant en lot — c'est ce qui crée le blocage qu'on cherche à résorber.
3 bis. **Audit Zenodo** : `python scripts/zenodo_audit_complet.py` doit sortir **0 bloquant** (ajouter la nouvelle paire dans `PAIRS` d'abord). Vérifie verbatim canonique, ORCID, licence, langue, mots-clés, communauté, `isDescribedBy` https et liaison de traduction réciproque. Motif : AWP-08 était sorti sans ORCID ni communauté (détecté et corrigé le 2026-08-02) — les dépôts manuels sont l'endroit où se creusent les trous.
4. **Maillage publications** : si l'AWP prolonge une fiche `content/publications/*.md`, ajouter `awp-NN` au champ `related:` du frontmatter, ordre chronologique croissant.
5. **Pas de traduction `.en.md` pour `content/publications/`** : choix éditorial, fallback multilingue Hugo.

## Méthodologie de patch

Ce dépôt suit la doctrine cross-projets définie dans
`~/.claude/CLAUDE.md` (lue par Claude Code à chaque session).

Avant tout patch substantiel, lecture obligatoire dans cet ordre :

1. `PROJECT_STATUS.md`
2. ce fichier (`CLAUDE.md`) pour les conventions locales

Contextualisations propres à ce repo :

- **Un seul geste avant commit : `python scripts/check-all.py --reseau`** (runner des contrôles
  ci-dessous ; `--ci` = les trois hors réseau, exécutés en porte bloquante par `hugo.yml` avant
  déploiement depuis le 2026-09-02).
- Linter cohérence corpus : `scripts/check-corpus-counters.py`
- Linter couverture GEO (FR + miroir EN) : `scripts/check-geo-coverage.py`
- Parité registre ↔ fiches (livres, AWP) : `scripts/check-fiches-registre.py` ;
  parité Wikidata ↔ registre (deux sens) : `scripts/check-wikidata-registre.py` ;
  sondage inverse des autres nœuds (Crossref, OpenLibrary, site, listes manuelles) :
  `scripts/sondage-noeuds-externes.py`, condition de mort en tête du fichier.
- Linter encodage console : `scripts/check-console-encoding.py` — un `print()`
  contenant « ✓ », « → » ou un emoji fait sortir **1** un script sain sous
  console Windows cp1252, ce qui est indiscernable d'un vrai échec. Le cookie
  `# -*- coding: utf-8 -*-` ne protège pas : il déclare l'encodage de la source,
  pas celui de `stdout`.
- Checklist d'ajout d'AWP : `docs/CHECKLIST_AJOUT_AWP.md`
- Convention multilingue Hugo : suffixe `.en.md` (pas sous-dossier
  `content/en/`)
- Source unique d'identité auteur : `data/author.toml`
- **Navette Wikidata : `Wikidata/`** — versionnée depuis le 2026-08-16 (elle a
  vécu quatre mois en un seul exemplaire sur un seul disque). **Lire son
  `README.md` avant tout geste Wikidata** : les dossiers `Import_..._<date>_<sujet>/`
  sont le **registre primaire** (historique, non régénérable) ; les fichiers
  `00_`…`16_` ne sont qu'un inventaire régénérable ; `CHANGELOG.md` est un récit
  et ne fait pas foi. Règle : **tout geste laisse un dossier daté, même en une
  commande**, et se clôt par un readback API. Chaîne à boucler jusqu'au bout —
  item → `data/works.yaml` → `wikidata_qid` de la fiche → `sameAs` du JSON-LD ;
  le dernier maillon est couvert par `check-fiches-registre.py` (livres **et AWP**),
  le premier par `check-wikidata-registre.py` depuis le 2026-09-02 — requête inverse
  depuis le nœud auteur, deux sens ; 10 écarts trouvés le jour même, 0 faux positif
  (un diff des QID cités dans le dossier avait été mesuré puis écarté : 61 faux
  positifs sur 70). Le bloc ✅ d'un dossier daté cite le QID, le commit d'écriture
  en retour et la sortie du script.
- Instruments Zenodo : `scripts/zenodo_inventory.py` (recherche du corpus),
  `scripts/zenodo_stats.py` et `zenodo_stats_full.py` (vues et téléchargements).
  Audit des balises Google Scholar sur le site en ligne : `audit_scholar.sh`.
  Tous versionnés le 2026-08-16, même motif que `Wikidata/`.

**Règle de fraîcheur d'état (« l'état écrit suit l'acte »)** : toute session
qui exécute un travail met à jour, dans la même session, (1) le log § 0 de
`PROJECT_STATUS.md`, (2) le statut des backlogs et registres touchés
(`data/works.yaml`, `reports/**/12_IMPLEMENTATION_BACKLOG.md`, fiches de
mission), (3) `static/llms.txt` si un fait qu'il énonce a changé. Symétrique :
avant de reprendre un backlog ou une consigne, vérifier ses statuts contre le
git log — un statut périmé provoque soit la re-exécution d'un acquis, soit
l'abandon d'un travail cru fait. Constat fondateur (arbitrages GEO-01→03,
2026-08-02) : la péremption d'état était l'unique défaut récurrent du
système, retrouvé dans le backlog, works.yaml, llms.txt et la mémoire.
Complément (contre-expertise 02/08) : **l'état interne suit l'acte ;
l'état externe expire** — tout relevé d'observation externe (SERP, mode IA,
concurrent, plateforme) porte sa date, son contexte (pays/langue/connexion/
moteur/requête exacte) et une durée de validité ; passé ce délai, il
redevient une hypothèse à re-vérifier, pas un fait. Registre des collisions
de nom/concept : `reports/geo_audit/REGISTRE_COLLISIONS.md` (hors dépôt) —
input obligatoire de toute nouvelle langue ou surface.

## Architecture des ressources — une question, une section (actée 2026-09-30)

Décisions complètes et motifs : registre en fin de
`D:\PRO\06_PROMOTION\ARBITRAGE_CONTRE_EXPERTISE_GEO-PLUS_2026-09-29.md` ; exécution et étapes :
`D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md`. **Lire les deux avant de créer une page ou
une section de ressource.** Trois règles en tiennent lieu de rappel :

1. **Une question se traite en section d'une page mère**, jamais par une URL par formulation. Une
   page propre ne naît que si deux déclencheurs sont réunis, dont un observable (demande mesurée,
   matière documentaire propre, cycle de mise à jour distinct).
2. **Tout titre-question porte une ancre figée** : `## La question ? {#identifiant}`. Contrôle
   **bloquant** : `scripts/check-ancres-questions.py` (dans `check-all --ci`). Un titre déjà publié
   garde l'identifiant qu'il a aujourd'hui.
3. **Avant publication, la fiche de mesure D0** est écrite dans la feuille de route : résultat au plus
   près de la finalité, diagnostics, état initial, dates. ⚠ **Aucun contrôle ne la vérifie** : c'est
   une discipline de session, pas un verrou.
4. **Recevabilité et raccords de toute nouvelle page — règle constante** (auteur, 17/10/2026 ; arbitrage
   `D:\PRO\06_PROMOTION\GEO_MAILLAGE_2026-10-17\ARBITRAGE_MAILLAGE_GEO.md`, PRO-20261017-145653). Elle s'évalue à la
   fiche de conception (champ *raccords*) et se rejuge au gate éditorial (critère *circulation*).
   - **Recevabilité, trois critères** : une demande ou un intérêt public caractérisé (mesuré : Search Console, Bing) ;
     un apport propre vérifiable (fait, comparaison, lecture que les pages existantes n'ont pas sous cette forme) ;
     la cohérence scientifique et éditoriale du corpus. **Le livre est un prolongement possible, jamais une
     condition** : une page qui sert la crédibilité sans mener à un livre est recevable, et l'intérêt d'un working
     paper ne se subordonne pas à la vente.
   - **Raccords, évalués un par un, et chacun écrit retenu (avec la phrase qui le porte) ou écarté (avec son motif)** :
     la définition de l'anthropie, le livre qui prolonge la réponse, le working paper qui la fonde, la ou les pages
     voisines de la même question. Un lien se justifie par la **relation intellectuelle** qu'il donne au lecteur ;
     l'exposition aux moteurs est un effet possible, jamais le motif (l'effet des liens internes sur le choix d'un
     passage cité par un moteur de réponse est non documenté ; leur effet sur l'exploration et la compréhension l'est).
   - **Page de faits (`quantitatif`, `juridique-institutionnel`)** : aucune lecture anthropique dans l'exposé des
     constats. Le concept n'y entre que par un lien documentaire sur le terme, dans un bloc séparé et présenté comme
     l'hypothèse de l'auteur (shortcode `{{< canonical-definition >}}`, dont le gabarit pose le lien vers la
     définition sur le premier « anthropie »). Une hypothèse « non testée ici » ne se présente jamais comme une
     application démontrée.
   - **Dans l'autre sens** : si la nouvelle page **démontre** une application du concept, une phrase la relie depuis
     « Quelques domaines d'application » de `/quest-ce-que-lanthropie/` (FR et EN, sans doublon avec les renvois
     existants).
   - **Écarté** : pages carrefours par grand sujet, blocs « voir aussi » générés, liens ajoutés pour la densité.
     Aucun contrôle automatique ne juge la pertinence d'un lien : c'est une discipline de session ; la mesure de ce
     que produisent les liens se fait au relevé J+60 (`06_PROMOTION\_ARCHIVE\GEO_FRAICHEUR_2026-10-16\RELEVE_J60_CITATIONS_IA.md`).

## Modèle d'une ressource de données — le dossier dette (acté par l'auteur, 2026-09-30)

**Le dossier dette publique est le modèle de structure et de méthode de toute ressource de données du site**
(décision de l'auteur, 30/09). Pages de référence : `/pourquoi-la-dette-publique-augmente/`,
`/cout-de-la-dette-publique/`, `/qui-paie-la-dette-publique/`, `/dette-publique-comparaison-internationale/` ; leurs
générateurs `scripts/update_dette_{dynamique,insee,monde}.py` et `generer_figures_qui_paie.py`. Arbitrages sources :
`D:\PRO\.claude\external-audits\ARBITRATIONS\` (PRO-20260930-061613, -092814, -103341 et les avis entrants du 30/09).
**Avant de créer ou de refondre une ressource, relire une page de référence et son générateur.**

**Vérifié par machine — bloquant** (`scripts/check-ressource-modele.py`, dans `check-all --ci`, donc avant tout
déploiement ; toute page dont le front matter déclare `donnees:`) : carte de partage propre (`og_image`) ; bloc
« Le résultat en une phrase » (`div.resultat-phrase`) ; bloc commun « Réutiliser cette page » ; balisage `Dataset`
(bloc `dataset:` du front matter, gabarit `schema-dataset-page.html`) ; JSON **et** CSV du jeu dans `static/` ;
appel au livre sans note Amazon (`avis="non"`) ; **vignette d'index** `static/images/vig-X.jpg` pour `og_image: images/og-X.jpg`.

**Toute ressource porte une vignette d'index** (auteur, 02/11/2026) : pas forcément un graphe, mais rien que la page ne dise ;
pour les pages de texte, la forme suit ce que la page établit (section « Figures des pages de texte » ci-dessous). Organe unique
`partials/vignette-ressource.html` ; verrou `vignettes_index()` de `check-ressource-modele.py` pour toute page à `ressource.bloc`.
Cette règle prime sur la phrase « cartes crème » ci-dessous. Garanties communes, jamais un plan unique : vignette, titre, chapô,
date, appartenance, sommaire dès 5 sections, sources nommées, retour à l'index. FAQ, livre, révisions restent conditionnels.

**Présentation dans l'index `/ressources/`** (auteur, 01/10/2026 ; vaut pour toutes les ressources, y compris celles à
créer) : dans un bloc, les pages qui déclarent `donnees:` forment « le dossier » — grande grille, chaque carte sur
une feuille blanche, vignette et texte, ombre très douce, ni filet ni bord bleu (auteur, 18/12/2026, « le même fond blanc »
que l'accueil et les pages vitrines ; la partie texte teintée du 01/10 est retirée) ; les autres pages du bloc suivent en cartes crème ; une page qui
déclare `ressource.encart: true` s'affiche en encart avec bouton (`ressource.bouton`) ; une page de données qui traite un
cas particulier du dossier déclare `ressource.prolongement: true` et s'affiche sous la grille, dans « Prolongements du
dossier » (option B, 01/10/2026 : elle garde `donnees:`, donc les critères bloquants). **Barre du dossier A+ v2
(auteur, 03/10/2026)** : cinq questions en onglets, puis « Prolongements » qui déplie toute page déclarant
`dossier_dette: prolongement` (libellé `dossier_dette_titre`, sous-titre `dossier_dette_role`) ; une telle page appelle
`{{< dossier-dette volet="prolongement" >}}`. Source de la page en gris dans l'en-tête ; tout changement de libellé se
remesure (bascule vers les libellés courts sous 968 px de barre). **Toutes les barres de dossier passent par un seul
organe** (auteur, 03/10/2026 : « pour chaque dossier, le même type d'architecture que pour Dette ») :
`partials/dossier-barre.html` dessine. **La barre se pose seule** : le gabarit (`partials/barre-auto.html`, appelé par
`_default/list.html` et `premier-coup/list.html`) la met sur toute page qui déclare `ressource.bloc` — barre du bloc
(`barre-bloc.html` : onglets = pages du bloc, libellés `onglet.long`/`court`/`role`/`long_en`, rien sous deux entrées),
barre de discipline si le bloc déclare `disciplines` (`barre-discipline.html`), aucune si le bloc déclare
`barre: "propre"` (dette : chaque page appelle `dossier-dette volet="…"`). **Une page neuve n'a rien d'autre à faire que
déclarer son bloc** (et ses libellés d'onglet) : elle entre dans l'index, dans sa barre et dans celle des autres pages ;
un nouveau dossier = un bloc déclaré dans `content/ressources/_index*.md`. **La barre est réservée aux blocs qui
déclarent `dossier: true`** (arbitrage `PRO-20261025-225715`, 25/10/2026 : « un dossier regroupe des questions ; un
cadre regroupe des concepts ; un livre regroupe ses prolongements » ; posée sur tout bloc, elle montrait le Registre et
l'appareil de *Premier coup* comme deux volets d'un dossier). Une page d'un autre bloc reçoit à la place une **ligne
d'appartenance** (`partials/ressource-appartenance.html` : intitulé court du bloc, `titre_barre`, et le livre dont elle
est l'appareil, `ressource.appareil_de`). Le bloc `notions` (ancre gardée) est le **cadre d'analyse de l'auteur** :
définition en tête (encart), notions, glossaire, Registre ; les dossiers de faits n'y sont jamais présentés comme ses
démonstrations. **Réciprocité livre → ressources** : une page déclare les livres qu'elle prolonge
(`ressource.livres: ["<slug>"]`, relation éditoriale, jamais déduite d'un lien ou d'un `appel-livre`) ; la fiche du
livre les liste sous « Ressources et données du livre », après sa liste manuelle `ressources_livre` (qui garde ses
notes). Un appareil de livre peut vivre hors de l'index (`/premier-coup/` : `appareil_de` et `livres`, sans `bloc`). Essai rejoué le 03/10 (copie du site, trois
pages témoins) : deuxième page d'un bloc, quatrième thème SES, première page de Littérature. Rien à déclarer dans l'index : le
tri se déduit des pages (`layouts/ressources/list.html`, partials `ressource-entree.html` et `ressource-encart.html`).
**Une nouvelle ressource de données fait produire sa vignette par le générateur de sa carte de partage**, dans le même
passage et avec le même dessin sur fond blanc (modèle : `carte()` de `scripts/og_dossier_dette.py`) ; sa sortie entre
dans le `git add` du workflow qui la régénère. ⚠ Les deux sous-titres d'un bloc mixte (« Le dossier, en N pages » /
« N questions du débat public », `i18n/*.toml`) sont rédigés pour le bloc Dette : un autre bloc mixte appellera des
sous-titres propres, à déclarer alors par bloc dans `content/ressources/_index*.md`.

**Discipline — écrite, non vérifiée par machine** (la session la tient, la contre-expertise la contrôle) :

1. **Architecture.** Une page = une découverte principale. Un dossier = des questions fondamentales en onglets
   (clés stables, numéro par l'ordre, libellés courts sur téléphone, sans défilement à 390 px) ; les cas
   particuliers en « Prolongements », jamais en onglet. Pas de page d'accueil de pure navigation.
2. **Hiérarchie de lecture : surprendre → montrer → expliquer → documenter.** Chapô (`chapo:`) qui donne la réponse ;
   figure signature en premier ; « le résultat en une phrase » dit ce que montre la figure juste au-dessus ; la
   preuve longue en `<details class="repli">` sur la même URL ; rien supprimé, aucune ancre publiée changée.
3. **Aucun chiffre saisi à la main.** Un générateur par jeu, un bloc `affichage`, des jetons (`{jeu.*}`, shortcode
   `*-val`). **Chaque qualificatif de la prose est une garde** dans le générateur (« a doublé », « près du double »,
   « comme l'Allemagne »…) : si la donnée le dément, arrêt. Au moins une garde **vue mordre** (mutation) à la
   création. **Jamais de commentaire figé autour d'un chiffre qui se met à jour** (erreur du 30/09 : « T2 2026, au
   cœur de la crise sanitaire »).
4. **Un contrôle indépendant de la méthode** quand une décomposition ou une identité est publiée (ex. : résidu
   flux-stock = témoin comptable) ; test décisif **avant** d'écrire la page — sans lui, pas de page.
   ⚠ **Un témoin se vérifie par l'algèbre puis par mutation** : celui du volet 1 ((ΔDette + B9) / PIB) était identique
   au résidu qu'il devait contrôler, donc incapable de rien rejeter, et a laissé passer un PIB en écus avant 1999
   (dette de 1995 à 57,5 % au lieu de 57,8 %) du 30/09 au 03/10/2026. Témoin retenu depuis : les ratios qu'Eurostat
   **publie** en % du PIB (`gov_10dd_edpt1`, PC_GDP), que le calcul n'utilise pas. Tout ratio se calcule sur le PIB
   de la notification (`gov_10dd_edpt1`, B1GQ, MIO_NAC), jamais sur `nama_10_gdp` en `CP_MEUR`.
5. **Figures** : SVG et PNG produits **ensemble ou pas du tout** ; titre, source et précaution imprimés dans l'image,
   fiches « Réutiliser » **lues dans le SVG** ; langage graphique du site (bleu = stock, orange = coût, gris = ce
   qui fait baisser).
6. **Données réutilisables** : JSON + CSV (UTF-8 avec BOM, format long si les tableaux diffèrent), `releve_le` à la
   racine, rien réécrit à données identiques ; licence CC BY 4.0 ; bouton CSV automatique dans « Réutiliser ».
7. **Dates** : le millésime des données (« Eurostat 2025 ») n'est jamais présenté comme une date de mise à jour.
8. **Écriture** : associations et non causes ; conditions explicites ; limites visibles (« Ce que ces données ne
   disent pas ») ; **vocabulaire unique d'une page à l'autre** (ex. : « taux implicite ») ; posture de chercheur
   (qui parle et d'où, noyau d'arbitrage de `D:\PRO`) ; le chiffre officiel prime visuellement sur toute simulation.
9. **Fin de page** : conclusion → livre (`appel-livre`, surtitre vrai via `sur=`, `avis="non"`) → sources →
   « Réutiliser » ; une carte de partage tirée des données et contrôlée (`og_dossier_dette.py`).
10. **Mise à jour** : workflow au calendrier de la source, sorties énumérées dans son `git add` ; tant que le module de
    mise à jour n'existe pas, un rendez-vous de rattrapage daté.
11. **Vérification avant commit** : build avec **lecture de `$?`** (jamais `--quiet | tail` seul) ; HTML construit relu
    (jetons résolus, JSON-LD valide) ; rendu 390 px sans débordement ; `check-all --ci` à 0 ; fiche D0 écrite.
12. **Contre-expertise** de la page construite avant ou juste après publication ; arbitrage écrit ; la
    littérature, si elle est citée, **teste** l'interprétation dans un bloc « Confrontation à la recherche » par
    page, jamais ne cautionne une mesure (arbitrage PRO-20260930-103341).
13. **Comparaison par sous-secteur public** (S1311 à S1314, entre pays ou dans le temps) : avant toute phrase,
    vérifier l'équivalence du **périmètre institutionnel** (un S1313 n'est pas le même objet selon qu'il existe ou
    non un S1312) et les **relations financières entre sous-secteurs** (dette détenue par un autre échelon :
    `gov_10dd_ggd`, dimension `sector2`) ; une série de transferts se coupe à chaque reclassement en impôt
    (ex. DGF → fraction de TVA). Plusieurs indicateurs qui ordonnent les pays différemment n'autorisent **aucun
    classement synthétique**. Même famille, entre **sources** : avant de rapprocher deux chiffres de sources
    différentes (Eurostat, Insee, OFGL, loi de finances), établir périmètre institutionnel, opération comptable,
    consolidation, date et dénominateur ; à défaut, **l'écart se documente, il ne se corrige jamais** (ex. : DGF
    votée ≠ contribution demandée ≠ DGF comptabilisée ; encours OFGL ≠ dette Maastricht). Cas fondateur : `/dette-publique-collectivites-locales/`, 01/10/2026 — la v1 comparait
    S1313 seul et concluait à tort que la France était le seul pays où la dette locale avait augmenté (arbitrage
    `D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20261001-145721_arbitrage.md`).

## Doctrine éditoriale des ressources — refonte et lecture (auteur, 2026-10-10)

Pièce : `D:\PRO\00_PILOTAGE\_PIECES_RECUES\DOCTRINE_EDITORIALE_RESSOURCES_ANTHROPIE_CC_2026-10-10.md` (SHA-256
`be2a2301…`) ; arbitrage point par point : `docs/ARBITRAGE_DOCTRINE_EDITORIALE_RESSOURCES_2026-10-10.md`. **Lire les deux
avant de refondre une ressource.** Deux principes de l'auteur gouvernent : **liberté maximale sur la construction
narrative** (réorganiser, condenser, créer des visualisations, redistribuer entre ressources) ; **intransigeance sur la
rigueur** (aucune dramatisation, simplification abusive ni causalité inventée pour l'engagement). On standardise
l'exigence et le contrôle, jamais l'architecture narrative.

1. **Articulation avec le modèle dette.** « Surprendre → montrer → expliquer → documenter » reste l'invariant **à
   l'intérieur d'une section** ; l'ordre des sections et l'architecture de la page se choisissent entre au moins deux
   scénarios (enquête, paradoxe, chaîne causale, chronologie, anatomie d'un chiffre…), jamais par habitude.
2. **Condenser la redite, jamais la preuve** : la preuve longue passe en repli sur la même URL ; tout élément retiré
   d'un endroit a sa destination écrite (tableau de traçabilité). Une ancre publiée ne change pas.
3. **La limite d'une inférence s'écrit au contact de l'inférence**, pas seulement dans « Ce que ces données ne disent pas ».
4. **Revue sans score** : sept dimensions (exactitude et causalité, progression, pédagogie, redondance, forme et mobile,
   circulation, robustesse) jugées *tenu / partiel / manqué* avec justification ; défauts classés P0-P3 ; publication si
   aucun P0 et aucun P1 non traité.
5. **Recette d'une refonte** : 390, 768 et 1280 px, arrivée par chaque ancre sous les éléments collants, clavier.
6. **Critère de succès** : après lecture, on peut dire sans jargon ce qu'on croyait, ce qu'on sait, sur quelles
   preuves, et quelle question s'ouvre.
7. **Livrables** : page pilote (`/les-eleves-maitrisent-ils-moins-bien-la-langue-francaise/`) — diagnostic, scénarios,
   traçabilité, page, recette, revue avant/après, note inter-pages ; pages suivantes — un fichier de chantier unique et
   la recette. On généralise la méthode, jamais le plan du pilote.

Ces sept points restent un jugement (aucun capteur objectif) : la session le tient, la contre-expertise le contrôle. Ce
qui s'en vérifie par machine depuis le 11/10/2026 (figures téléphone, motifs de langue, relecture attestée) est dans la
section « Production des ressources » ci-dessous.

**Leçons du pilote (10/10/2026 ; trois contre-expertises, un panel, une passe MAGNIFIER — `D:\PRO\06_PROMOTION\RECHERCHE_LYCEES_LECTURE_2026-10-09\REFONTE_PILOTE\`)** :

8. **Une limite qui fixe le sens d'un résultat a son unité de texte propre** (phrase, intertitre en gras), jamais une
   subordonnée : en subordonnée, 5 lecteurs simulés sur 5 l'avaient oubliée.
9. **« Non significatif » n'est ni « stable », ni « tient », ni « inchangé »** ; une baisse significative d'un groupe ne
   prouve pas que l'écart avec un autre se creuse (sans test de l'écart, on le dit).
10. **Une dispersion se donne en deux moitiés** : l'écart-type (absolu) et l'écart-type rapporté à la moyenne (relatif) ;
    deux parts aux seuils ne mesurent pas une dispersion.
11. **Un générateur qui conclut « rien écrit » compare toutes ses sorties, fiches « Réutiliser » comprises** (défaut
    silencieux trouvé dans quatre générateurs le 10/10).
12. **MAGNIFIER s'emploie en finition, jamais sans mesure** : consigne `REFONTE_PILOTE\MAGNIFIER\CONSIGNE_PASSE_RESSOURCE.md`
    (jetons et gardes intouchables), puis les mêmes lecteurs simulés avant et après.
13. **Gabarit (10/10/2026)** : sommaire replié automatique sur toute ressource d'au moins cinq sections
    (`partials/sommaire-ressource.html`) ; sur téléphone, le bouton « Réutiliser » devient un lien d'une ligne et la
    ligne des références resserre son interligne. **Aucune pleine largeur en `100vw`** (la barre de défilement d'un
    navigateur de bureau fait déborder ou rogner) : marge négative exacte du conteneur, calculée depuis `--marge-main` et `--marge-colonne` (`_layout.scss`, 11/10/2026 :
    20 px de marge de page sous 600 px au lieu de 52, aucune valeur recopiée). La barre
    collante garde la pastille du dossier (décision de l'auteur du 06/10) : la compacter se décide avec lui.
    **Tout bloc qui se déplie porte « Lire le détail · N paragraphes ▾ »** (règle constante de l'auteur, 23/10/2026),
    sur toute page, qu'il vienne du Markdown, d'un shortcode ou d'un script : un seul organe, `static/js/replis-action.js`,
    chargé sur toute page, vise tout `<details>` (classe `.repli` ou non, blocs posés après chargement compris) ; seule
    exemption, la navigation (`data-repli="nav"`, liste fermée). Contrôle bloquant `scripts/check-replis.py`. Cas
    fondateur : « Évolution 2024-2025 et détail des comptes » de la fiche de commune, sans la ligne.
14. **La divergence entre indicateurs est une information à expliquer, pas encore une explication** (contre-expertise
    de la page « Niveau », 10/10/2026). Grille de contrôle, pas plan : résultat → instrument → population et temps →
    inférence → mécanisme encore inconnu. Une baisse significative d'un côté et une évolution non significative de
    l'autre **ne prouvent pas** que les tendances diffèrent (« seul X recule » est interdit sans test de la différence) ;
    une standardisation est descriptive (« à la répartition de telle année »), jamais « la vraie baisse » ni l'effet
    d'une cause ; un indice déclaré non comparable dans le temps ne fonde aucune tendance.
15. **Une décomposition comptable n'est ni une attribution causale, ni une répartition des responsabilités, ni une mesure
    des sommes décaissées** (contre-expertise du volet 1 du dossier dette, 11/10/2026). Une contribution en points d'un
    ratio n'est pas un montant versé (les intérêts de la comptabilité nationale sont en droits constatés : l'indexation
    des titres indexés y est comptée avant son décaissement) ; un mécanisme (refinancement, indexation) ne s'écrit pas
    sans la mesure qui le sépare des autres. **Une comparaison de fenêtres change ses deux bornes** : avant de dire qu'un
    diagnostic « dépend de l'année de départ », tester la fenêtre commune (cas fondateur : 2017-2024 et 2019-2025 donnent
    deux diagnostics, 2019-2024 retourne le second ; l'année d'arrivée comptait autant que celle de départ).
16. **Relecture de langue sur le texte SERVI, jetons résolus, avant publication** (auteur, 11/10/2026 : « il ne doit pas y avoir
    de phrase maladroite »). Relecture des onze pages refondues : environ 140 défauts, dont une phrase tronquée à l'écran et une
    phrase agrammaticale produite par un jeton (« les baisses […] sont aucune sur 35 »). **Un contrôle par motifs ne voit que ce
    qu'il cherche** (il n'avait rien trouvé là où « a monté » revenait cinq fois) : la relecture se fait phrase à phrase, FR et EN.
    Défauts types à corriger dans le GÉNÉRATEUR, jamais dans la prose : signe qui contredit le verbe (« a retiré −15,7 » : jeton
    `_abs`) ; accord de « point » (`_pt` : singulier sous 2 en français, pluriel sauf 1 en anglais) ; chiffres et lettres mêlés
    dans une énumération (`_mots`). Texte brut lu dans un SVG puis passé par `fr-typo.html` (`safeHTML`) : **échappé avant**,
    sinon un « < » ouvre une balise et tronque la phrase (corrigé dans `reutiliser.html`). Tournures familières à proscrire :
    « a monté » (→ « a augmenté »), « partis de plus de 90 % de dette » (→ « dont la dette dépassait 90 % du PIB »).

17. **Mise en relief d'une page de données** (auteur, 11/11/2026 : « je valide ce type de présentation »). Page de
    référence : `/parcoursup-quelles-chances-d-etre-admis/` ; étude, maquettes et arbitrages :
    `D:\PRO\06_PROMOTION\MAQUETTES_PARCOURSUP_2026-11-11\` et pièces 09 et 10 du chantier
    `RECHERCHE_RESSOURCE_UNIVERSITE_2026-11-03`. Organes : `assets/scss/_ressource-relief.scss` (encadré d'exemple,
    figure et lecture côte à côte, cartes, grille de repères, fiche d'étapes, encadrés d'indicateurs, listes en cartes) ;
    `partials/reperes-page.html` (front matter `reperes:`, posé par `_default/list.html`) ; `faq-visible colonnes="2"`.
    Règles : les phrases arbitrées ne changent pas, on leur donne une forme ; **une barre ne compare que ce qui a le
    même dénominateur (population, date)**, sinon deux encadrés distincts, sans échelle commune ; les repères du haut
    de page ne s'affichent qu'à partir de 600 px, et leurs résultats sont écrits dans le corps ; quand la version
    téléphone d'une figure est servie (jusqu'à 899 px), « Le résultat en une phrase » s'affiche avant elle et non
    400 px sous sa dernière barre (ordre d'affichage seulement : dans le document, la figure reste première) ; marques graphiques à
    3:1 au moins sur leur fond ; aucun nombre saisi dans un bloc (jetons, garde du générateur étendue aux blocs) ;
    **tout bloc et tout organe réglé par script s'essaie aussi sans JavaScript** (la barre du bloc École débordait de
    342 px sans script après l'ajout d'un cinquième onglet, 11/11/2026). Un contrôle technique ne mesure pas ce qu'un
    lecteur comprend.

## Production des ressources — garanties communes, protocoles, deux gates (OPTIMUM-26, 2026-10-11)

Arbitrage : `D:\PRO\06_PROMOTION\RECHERCHE_LYCEES_LECTURE_2026-10-09\REFONTE_PILOTE\INDUSTRIALISATION_ARBITRAGE_2026-10-11.md`
(pièce `00_PILOTAGE\_PIECES_RECUES\OPTIMUM-26_2026-10-11.txt`, SHA-256 `2c4a195c…`). **On standardise les garanties,
jamais les démonstrations.** Cette section est la méthode de production ; le fichier de reprise du chantier y renvoie.

**Niveau d'une page = `ressource.refonte`** (date de la relecture attestée ; absent = pas encore refondue). Les
exigences de la refonte bloquent sur les pages refondues et ne font qu'inventorier le travail des autres. Une page de
données nouvelle naît refondue ; les dix pages de données non refondues du 11/10 formaient une liste figée
(`NON_REFONDUES`), vidée le 12/10 avec la vague 1 et retirée avec son code (condition de mort) : **toute page de données
déclare désormais sa `refonte`**, contrôle bloquant de `check-ressource-modele.py`. Les pages sans données (notions, guides, corpus, enseignants) n'ont pas de liste : elles déclarent leur
`refonte` quand elles passent par la méthode allégée.

**Matrice des contrôles** (état exact ; tout ce qui n'y figure pas est une discipline de session, sans verrou) :

| Niveau | Contrôles |
|---|---|
| Bloque la publication (`hugo.yml`) | `check-all --ci` (dont `check-ressource-modele.py` : modèle des pages de données, `ressource.type` et `refonte` sur toute page à `ressource:`, FR = EN, **fiche de conception complète de toute page neuve ou refondue (règle 12, 22/10/2026)** ; `test_langue_generee.py`) ; build Hugo (jeton inconnu = échec) ; `audit-liens-build.py` ; `check-rendu-ressources.py` (pages refondues : figure sans `-m.svg` servi ou sans pied commun, motifs de langue de sa table `MOTIFS`) ; `check-relecture.py` (page refondue sans instantané relu dans `docs/relectures/`) |
| Bloque la mise à jour des données | gardes de prose et témoins de chaque générateur (workflows de données) |
| Alerte sans bloquer | phrase servie de forme nouvelle, absente de l'instantané relu → issue « Relecture ciblée : <page> » (tâche `relecture` de `hugo.yml`, une issue par page, mise à jour et non doublée ; décision de l'auteur du 11/10) ; depuis le 30/11/2026, une valeur ou une date seule changée dans une tournure relue n'ouvre rien, et une même tournure nouvelle sur plusieurs pages ouvre une seule issue « Relecture ciblée (commune) », attestée par `--instantane-commune` ; `smoke-production` après déploiement |
| Discipline de session (tracée) | protocole du type, panel, contre-expertises, relecture phrase à phrase, recette 320-1280, gate éditorial, attestation de la version servie : chacune écrite « fait » ou « non fait (motif) » dans la section « Étapes » de la fiche de conception, que la règle 12 exige |

**Balisage visible du site construit** (09/12/2026, bloquant en CI, témoin d'abord) : `scripts/controle_balisage_visible.py
public` — balises, entités, Markdown et shortcodes restés en texte dans le texte visible, le titre, les méta-descriptions,
le JSON-LD et les PDF publics. Protocole complet, toutes publications : `D:\PRO\00_PILOTAGE\PROTOCOLE_QUALITE_PUBLICATION.md`.

Les trois contrôles du build se lancent aussi en local, sur un build : `python scripts/check-rendu-ressources.py <build>
[--detail]`, `python scripts/check-relecture.py <build> --strict`, chacun avec `--temoin` (témoin positif).
**Après chaque relecture d'une page refondue**, refaire son instantané : `check-relecture.py <build> --instantane
<url>`, puis commit. Le build doit être celui de la CI : `hugo --minify` **puis `typo_build.py`** (titres d'œuvres,
guillemets selon la langue) ; sans cette étape, l'instantané diffère du texte servi et l'issue reste ouverte (03/11/2026,
six pages). Sans URL, la commande réécrit TOUTES les pages refondues et avance leur date de relecture : ne l'employer
qu'après les avoir toutes relues. Une faute de langue nouvelle d'une classe connue entre
dans `MOTIFS` (avec son exemple dans `EXEMPLES`, que `--temoin` injecte) ; une faute de générateur se corrige avec
`scripts/langue_generee.py` (nombre, signe, valeur sans signe, accord de « point » sur la valeur affichée, lettres
jusqu'à seize, énumération), adopté générateur par générateur à sa phase B, sortie vérifiée identique ou écart
expliqué, jamais en masse.

**Une identité comptable exacte ne garantit pas une interprétation exacte : les deux se contrôlent séparément**
(contre-expertises des pages collectivités et générations, 11/10/2026). Cas fondateurs : « le solde s'est redressé surtout par
la baisse des dépenses » était vrai en points de PIB et faux en euros ; « les ressources ne baissent pas, elles changent de
case » tirait d'un reclassement une conclusion sur les montants. Une phrase d'attribution porte ses deux unités quand elles
divergent, et une garde de prose interdit la formule qui conclut plus que la série (modèle :
`update_dette_collectivites.py`). Les gardes vérifient les nombres ; la contre-expertise vérifie ce qu'on leur fait dire.

**Une phrase de méthode publiée dit ce que le script fait, jamais plus** (audit du 12/10/2026, 22 fichiers sur 29 en
défaut). « Aucun chiffre n'est saisi à la main » et « refuse d'écrire si une donnée cesse de soutenir une phrase » étaient
faux presque partout : des valeurs sont transcrites (images, PDF refusés aux scripts, rapports), et les gardes testent des
conditions sur les données sans relire le texte servi. Chaque valeur se range dans une catégorie — lue par le script ;
transcrite et vérifiée contre la source archivée (dire par quoi) ; transcrite et contrôlée autrement (dire la portée) ;
transcrite sans contrôle ; écrite en clair (étude citée) — et la phrase de méthode les déclare. Formule exacte des gardes :
« s'arrête si une donnée ne remplit plus les conditions dont dépendent les principales phrases ». Grille et cas :
`D:\PRO\06_PROMOTION\RECHERCHE_LYCEES_LECTURE_2026-10-09\REFONTE_PILOTE\AUDIT_AFFIRMATIONS_METHODE_REQUALIFIE_2026-10-12.md`.

**Supports dérivés — règle de gouvernance (auteur, 27/11/2026)** : tout support dérivé d'une ressource (affiche,
fiche, jeu, chronique, carte, page d'usage) doit renforcer directement la valeur, l'usage ou la diffusion d'un travail
intellectuel existant ; il ne devient jamais une activité autonome, et **sa généralisation suit l'observation d'un usage
réel** (installation, séance, publication, demande extérieure) — jamais l'existence du support lui-même, qui ne vaut pas
déclencheur de page (raisonnement circulaire relevé le 27/11). Les supports graphiques (affiches) sont diffusés sous
**CC BY-ND 4.0** (reproduction et diffusion intégrales avec mention de l'auteur, sans modification), distincte de la
CC BY 4.0 des données. Arbitrage : `D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-11-27_Promo-12_arbitrage.md`.

**Point d'entrée unique — toute page de ressource neuve ou refondue (auteur, 22/10/2026 : « cette méthodologie doit être
câblée et systématiquement articulée lorsqu'on rajoute une page »).** Skill `ressource-site` de `D:\PRO\.claude\skills\`
(déclenché par toute demande d'ajouter, créer ou refondre une page de ressource, et par les commandes de série) : il fait
lire cette section, choisir la forme, imprimer le plan d'outils (`python D:\PRO\02_FABRIQUE\capability-watch\scripts\outils_du_produit.py
ressource`), puis écrire la fiche `docs/conception/<slug>.md` (gabarit `docs/conception/_GABARIT.md` : forme, dix champs,
fiche D0, étapes) **avant** le texte. Verrou : `check-ressource-modele.py`, règle 12 — toute page française datée du
22/10/2026 ou après, ou refondue depuis le 23/10/2026, déclare `ressource.conception` et sa fiche est complète ; les
pages antérieures y entrent à leur prochaine refonte. Cas fondateur : `/budget-2027-votre-commune/`, partie le 22/10 sans
fiche ni rattachement, corrigée le soir même (fiche écrite après coup, étapes sautées déclarées « non fait »).

**Admission d'une page neuve : l'étude préalable (auteur, 04/12/2026).** Avant les champs de conception, et dans la
même fiche (section « Étude préalable » du gabarit), une page neuve dit pourquoi elle se fait. **Quatre motifs
d'admission**, un au moins : *diffusion éditoriale* (elle porte un livre, nommé avec la langue dans laquelle il
s'achète) ; *contribution scientifique* (un résultat que la littérature lue ne contient pas) ; *utilité documentaire ou
pédagogique* (un usager nommé et ce qu'il fait de la page) ; *consolidation de l'autorité thématique* (un domaine de la
carte des compétences, dont elle relie ou synthétise les productions). Le motif dit ce que la page sert ; ce qui
l'admet est l'étude : publics, demande attendue et sa date avec ses preuves, questions de découverte dans les deux
langues (sans le nom de l'auteur ni le mot du concept), relais nommés d'avance, singularité (champ existant). **Trois
choses se tiennent séparées** (vérification contradictoire du 04/12) : la *demande* peut être qualitative, un besoin
explicite et documenté (question d'un lecteur ou d'un enseignant, programme, débat daté) valant preuve ; l'*utilité*
ne dépend pas des relais ; les *relais* disent seulement si la page sera portée. Une date et un relais ne prouvent pas
la demande ; l'absence de relais ne prouve pas l'absence d'utilité, mais une page que personne ne porte n'est pas lue
(`/budget-2027-votre-commune/` : 3 clics de recherche en 39 jours). Chaque qualification de la fiche porte sa preuve
(lien, relevé, date) ou la mention « non vérifié ». **Exception préservée par l'auteur** : une contribution
scientifique originale reste possible quand la demande n'est pas encore mesurable ; la fiche documente alors la
littérature lue, la question restée ouverte, le résultat ou l'hypothèse testable et le public pertinent. Aucune note,
aucun seuil. Verrou : règle 12, trois intitulés de plus (`### Motif d'admission`, `### Demande, publics et relais`,
`### Domaine et compétence`) pour toute page neuve datée du 05/12/2026 ou après : la page française, ou la page
anglaise quand elle n'a pas de page française. « Neuve » se lit à la date de publication : une refonte garde sa date
et n'y est pas tenue. Le verrou constate la présence des champs ; leur contenu se juge à la lecture. **Carte des
compétences** (auteur, 04/12 : « toute nouvelle ressource devra automatiquement enrichir cette cartographie ») : ce
qui est automatique est la ligne du `REGISTRE_RESSOURCES.csv` avec ses sujets (`boucle_promotion.py verifier` signale
toute page qui n'y figure pas) ; la ligne du domaine dans la section « Carte des compétences » de
`D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md` se met à jour à l'inscription de la fiche D0, et l'étape
s'écrit « fait (date) » dans les « Étapes » de la fiche. La carte tient deux choses à part : la maturité du corpus
(quatre statuts : établie, émergente, sous-reconnue, à développer) et la reconnaissance constatée (mesurée, lacune de
liaison constatée, non mesurée). **Reconnaissance d'un territoire** (`knowsAbout`) : règle du 04/12 écrite dans
`data/author.toml`. Décisions : `D:\PRO\06_PROMOTION\STRATEGIE_ENSEMBLE_2026-12-03\ARBITRAGE_AUTEUR.md`, 04/12.

**Type d'une page** (`ressource.type`, liste ; une page peut en déclarer deux) et son protocole de preuve :

- `quantitatif` (dette, école, comparaisons) : définitions, périmètres, millésimes, unités, calculs reproductibles,
  changements de série, dénominateurs, décompositions et incertitudes ; chaque chiffre important se relie à sa source,
  son calcul, sa figure et sa formulation.
- `juridique-institutionnel` (promesses, pouvoirs) : distinguer pouvoir formel, initiative, décision, contreseing, mise
  en œuvre et effet réel ; références juridiques datées, conditions, exceptions et séquences de décision contrôlées
  séparément. Aucun jeu de données artificiel pour satisfaire le modèle statistique.
- `explicatif-causal` (inflation, générations futures, mécanismes) : mécanisme, hypothèses concurrentes,
  contrefactuels, temporalités ; séparer constat, interprétation et causalité ; dire ce qui ferait varier la conclusion.
- `notion` (protocole court ajouté à l'arbitrage) : une définition sourcée, son origine (qui l'a forgée, d'où), sa
  frontière avec les notions voisines, un exemple et un contre-exemple.
- `usage` (enseignants, guides ; idem) : la ressource source citée sans être recopiée, ce que l'usager fait de
  la page, et les limites de la ressource reprises telles quelles.
- `corpus` (appareil documentaire d'un livre : `/registre-des-couts-deportes/`, `/premier-coup/` ; ajouté le 22/10/2026,
  ces pages relevaient jusque-là d'`usage` par défaut) : une **grille uniforme** pour chaque entrée (mêmes champs,
  même ordre) ; chaque entrée **datée et sourcée** ; **fidélité au livre publié** (dernière édition, pagination citée)
  ; une **ancre stable par entrée** ; le **périmètre du corpus** et ce qu'il ne dit pas écrits en tête ; aucune entrée
  ajoutée, retirée ou réécrite sans trace (journal). La forme ne démontre rien : elle documente.

**Phase A, section 0 — fiche de conception** (onze champs, avant toute réécriture) : question centrale · enjeu ·
croyance initiale · découverte principale · mécanisme explicatif · preuve décisive · **pouvoir discriminant** (page de
données : les explications rivales réellement soutenues, le témoin qui les départage en ne changeant qu'une variable,
et quatre questions à réponse écrite, sans note — surprise informative, explications départagées, robustesse montrée
par une variante calculée, levier ou risque éclairé ; si le graphe ne tranche rien, la page le dit, sans rivale
inventée ; la confrontation se montre sur la page, en langage courant, **après** le chiffre principal ; page sans
données : « sans objet » ; comité de lecteurs et arbitrage PRO-20261026-033434, 26/10/2026) · limite · valeur finale ·
**singularité** (« cette page existe parce qu'elle révèle X, que le lecteur ne découvre pas dans Y ») ·
**raccords** (recevabilité et raccords de la règle 4 de « Architecture des ressources » : chaque raccord retenu avec
sa phrase ou écarté avec son motif). Les affirmations
calculables ont leurs gardes ; les autres se relient à leur preuve par le champ « preuve décisive » et le bloc
« Confrontation à la recherche » — pas de second registre.

**Gate éditorial** (phase B, avant la contre-expertise de la page ; jugement argumenté, jamais une note, une erreur
grave ne se compense pas) : six critères — exactitude, clarté, accroche, progression, originalité, valeur finale —
jugés *tenu / partiel / manqué* ; cinq fonctions que la page remplit, sans en faire des sections — **accrocher** (une
tension véritable), **révéler** (le fait qui change la perspective), **expliquer** (le mécanisme invisible),
**éprouver** (cas contraire, limite, ordre de grandeur, objection sérieuse), **transformer** (réponse nette, conditions
de validité, outil réutilisable) ; et **chaque bloc significatif apporte du nouveau** (information, relation,
difficulté résolue ou question nécessaire), sinon il est supprimé, fusionné ou réécrit. L'accord de l'auteur reste la
décision finale ; la règle du push est inchangée.

**Aller au bout de la démonstration (12/12/2026)** — pilote Europe, trois vérifications contradictoires arbitrées
(`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-12_doctrine_ressources_europe_arbitrage.md`,
`…_arbitrage_cc_europe_arbitrage.md`, `…_europe_decisions_cc_arbitrage.md` ; délégation de l'auteur, « ton arbitrage final et
action »). Le défaut corrigé : la page **sous-affirmait** — elle finissait sur « trois lectures ouvertes » quand son relevé
établissait une réponse. Les contrôles cherchaient les excès ; personne ne cherchait ce qu'on taisait.

1. **Conclure au plus juste.** Écrire d'abord la conclusion la plus précise que les preuves autorisent ; tenter de la réfuter ;
   si l'objection réussit, réduire le champ ou corriger ; si elle échoue, garder la conclusion **sans l'atténuer**. Une
   conclusion valable dans toutes les interprétations encore possibles doit apparaître ; une interprétation mieux étayée se
   défend, raisons données. **Une question ouverte n'efface jamais une réponse établie.**
2. **Deux questions de relecture**, à chaque format : « Qu'affirmons-nous de trop ? Que savons-nous que nous n'avons pas encore
   dit ? » ; et, pour le sens : « Quel mot ferait dire à la preuve davantage qu'elle n'établit ? » (« voté contre » est
   observable, « résisté » suppose la négociation). Un test vérifie un écart, une date, un seuil ; jamais qu'un indicateur
   mesure une influence.
3. **Quatre destinations d'une réserve** : la condition qui change le verdict va dans la phrase ; la précision qui empêche un
   contresens, près de la preuve ; l'information qui permet de refaire le calcul, en méthode ; la précaution qui ne change ni
   le sens, ni la vérification, ni l'usage est supprimée.
4. **Titres.** Un titre affirmatif est légitime quand la démonstration établit ce qu'il avance et que son champ reste
   intelligible seul ; la question convient quand elle organise l'enquête ; un point d'interrogation ne corrige jamais une
   prémisse fausse. Le titre et le résumé d'un volet replié se lisent fermés : ils n'affirment rien que le volet ne démontre.
5. **Une forme par affirmation examinée**, section par section (droit, données, série, interprétation…), jamais par habitude
   ni par quota de figures, de chiffres, de questions ou de réserves.
6. **Formats écrits et relus isolément** : carte d'index, chapô, légende, texte alternatif, titre de volet, réponse de FAQ,
   texte à réutiliser, traduction. Au premier écran, à 390 px aussi (les repères y sont masqués), le fait dominant précède la
   navigation étendue.
7. **« Le résultat en une phrase » : au plus une étiquette par page**, là où elle aide à se repérer (aucune sur Europe) ; le
   bloc `div.resultat-phrase` reste, seul vérifié par la machine. Les autres pages changent à leur reprise.
8. **Une garde par mot qui porte le verdict** (« rejoint » : égalité ; « perd son avance » : passage de sous la moyenne à
   égalité ou au-dessus ; « s'est dégradée » : hausse), avec ses cas limites essayés sur données fictives ; un qualificatif
   vrai sur les seules valeurs arrondies (« le double ») ne se publie pas. Une garde dont la phrase a disparu est retirée.
9. **Recette** : impression réelle de la page (blocs ouverts, images chargées), clavier, cohérence des versions FR, EN et
   dépôt archivé.

Déploiement : Europe publiée le 12/12/2026 (pilote) ; encadré du coût de la dette publié le 12/12/2026 ; puis les sept autres
pages des Promesses (lots `promesses-c`, `promesses-d`), puis les autres ressources ; une escale pour l'incipit, l'attribution
et la chute, gabarit gelé intact. Fiche de conception : champs « Objection la plus forte » et « Formats relus isolément » ajoutés au gabarit (discipline,
sans verrou nouveau).

**Méthode d'une refonte, dans l'ordre** : phase A (version de référence, fiche de conception, protocole du type,
diagnostic, défauts des règles 8 à 16, panel « avant », deux ou trois scénarios, contre-expertise) → arbitrage (pièce
archivée verbatim avant lecture, chaque affirmation vérifiée sur les données) → phase B (texte, gardes nouvelles vues
mordre, figures téléphone et pied commun, langue générée par le module, recette 320/390/768/1280, panel « après »,
gate éditorial, relecture phrase à phrase FR et EN du texte servi, contre-expertise de la page) → `ressource.refonte`
posé, instantané de relecture → accord de l'auteur → push → attestation de la version
servie. Lecteurs réels (trois à cinq, pages pilotes) : point ouvert à l'auteur ; le panel simulé reste une hypothèse.

## Crédibilité par le résultat, non par l'outil ni par le volume (auteur, 2026-11-27) — RÈGLE GÉNÉRALE DU SITE

Pièce : `D:\PRO\06_PROMOTION\PLAN_SUJETS_LIVRES_2026-11\FORMULES_DETTE\_PIECES_RECUES\2026-11-27_Debat-01.txt` (SHA-256
`23d38307…282e`), arbitrage `D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-11-27_Formules_dette_debat_arbitrage.md`.
L'auteur l'érige en règle générale du site : « il faut tenir compte de la psychologie humaine ». Un lecteur juge vite, et
deux réflexes jouent contre une page : la mention d'une IA fait rejeter un travail sans examen ; un volume (« 368 documents »)
fait douter de la profondeur. À l'inverse, une présentation ambiguë de la méthode, relevée par un journaliste ou un
universitaire, coûte la crédibilité du site entier. D'où cinq règles, pour toute page, neuve ou reprise :

1. **Convaincre par la question et le résultat, puis renforcer par les preuves.** Premier écran : la question, la thèse
   démontrée, les accès. Les volumes du corpus viennent ensuite et toujours avec leur périmètre ; jamais l'argument principal.
2. **Corps des pages et journal : la vérification, pas l'outil.** Écrire « vérification contradictoire » (EN « adversarial
   checking »), « comparaison à l'aveugle des versions » ; **jamais** « contre-expertise externe », « contre-analyse externe »,
   « juge », « external review » non qualifiés, qui se lisent comme une évaluation par des experts humains. Jamais un
   identifiant de navette (`PRO-…`) dans un texte servi.
3. **Section de méthode : la nature exacte.** Les contre-analyses sont **réalisées par des modèles de langage** (non
   « assistées ») et arbitrées par écrit, point par point, avec retour aux sources ; le dire là, une fois, et dire surtout ce
   qu'elles ont fait corriger. Le nombre de cycles n'est pas un argument.
4. **Mentionner l'IA quand elle peut influer sur l'interprétation, la reproductibilité ou la validité d'un résultat** :
   sélection et classement d'énoncés, codage de discours, lecture exhaustive de centaines de documents — oui, dans la
   méthode, avec le statut **exploratoire** du résultat tant qu'aucune validation humaine indépendante n'existe. Correction,
   rédaction, programmation, graphiques, recherche documentaire, calcul reproductible : non. Jamais l'IA comme argument de
   valorisation, jamais comme substitut à une validation indépendante.
5. **Séparer les deux statuts** : démonstration économique ou statistique reproductible (vérifiable sur les sources,
   diffusable sans réserve) ; résultat interprétatif issu d'un classement automatique (exploratoire, qualifié). L'absence de
   relecteur humain ne bloque ni la publication ni la diffusion ; elle fixe le statut.

Figures : comparaisons homogènes ; quand années ou conventions diffèrent, rien ne doit se lire comme une évolution. Une
vérification faite avec des comptes postérieurs se dit **rétrospective**, jamais « reconstitution » de l'information du jour.
« Vérification contradictoire » ne doit jamais se lire comme une expertise indépendante : sa nature (modèles de langage, arbitrage écrit, pas une évaluation par des pairs) est dite dans « À propos » (`#methode`), et dans la méthode de la page dès qu'elle y est nommée (arbitrage final `Debat-02`, 27/11/2026, doctrine déclarée stable). Formule de doctrine, page « À propos » : « Les travaux publiés sur ce site s'appuient sur les sources originales, des calculs
reproductibles et des procédures de vérification documentées… » (texte complet dans la page). Contrôle :
`grep -rniE "contre-(expertise|analyse)s? externes?|external (review|counter|critical)|juge interne|blind review|PRO-2026" content`
sur le texte servi (hors commentaires `#`) doit être vide.

## Attribution, prolongements et autonomie des ressources (transposition, auteur, 03/12/2026) — RÈGLE DU SITE

Arbitrages : `D:\CONTRE_EXPERTISE\promotion\2026-12-03_ACCUEIL_ACCROCHES\ARBITRAGE.md` (partie B, C1-C14) et
`D:\PRO\06_PROMOTION\TRANSPOSITION_RESSOURCES_2026-12-03\ARBITRAGE_QUESTIONS_2026-12-03.md` (arbitrage final).
Finalité : que la découverte d'une enquête conduise à son auteur et à son œuvre, sans entamer l'indépendance des enquêtes.
**Trois opérations, trois rythmes, jamais liées** : généraliser ce qui relève de l'attribution ; sélectionner ce qui
relève de la recommandation ; corriger ce qui relève de l'exactitude.

1. **Signature — systématique.** « Par Stéphane Lalut, économiste et essayiste. » / « By Stéphane Lalut, economist and
   essayist. » (décision de l'auteur du 16/12/2026 : une identité unique sur toutes les pages, la dimension d'essayiste
   comprise ; « chercheur indépendant » reste dans « À propos », dans le `jobTitle` des données structurées et dans
   l'affiliation des working papers), sous le H1, avant le chapô, nom vers « À propos », **sans date** (les dates
   restent sur la ligne de date). Organe : `partials/signature-auteur.html`, posé par **défaut** sur toute page à
   `ressource:` par `_default/list.html` et `premier-coup/list.html` ; un gabarit de ressource neuf l'appelle aussi.
   Retrait page par page : `ressource.signature: false`, motif en commentaire (seule exception :
   `/quest-ce-que-lanthropie/`, qui nomme l'auteur au premier écran). Ni doctorat, ni nombre de livres, ni revues.
2. **« Pour aller plus loin » / « Further reading » — sélectionné page par page**, jamais en gabarit
   (`{{< aller-plus-loin pages="/chemin" >}}`, une ou deux destinations, juste avant l'appel au livre existant, qui
   reste inchangé). Critères d'admission, tous requis : la destination prolonge réellement la question ; elle **apporte
   une lecture que la navigation déjà visible n'offre pas** (barre du dossier, phrase d'annonce du texte, livre — cas
   fondateur : « Qui paie » proposé sous l'onglet « Qui paie », remplacé par « La dette publique peut-elle baisser ? ») ;
   l'anthropie seulement si le rapprochement est fondé, avec son statut d'hypothèse ; aucune phrase nouvelle sur un
   livre sans l'auteur. Jamais les trois boutons de l'accueil, jamais de teasing.
3. **Autonomie des résultats — corriger ce qui est constaté, seulement.** Chapô, « Le résultat en une phrase »,
   synthèse et réponses de FAQ doivent garder leur sens extraits de la page : grille de neuf dimensions (périmètre,
   population, période, indicateur, unité, comparateur, statut, source, limite décisive), seules les nécessaires dans
   chaque phrase. Indices automatiques (`06_PROMOTION\TRANSPOSITION_RESSOURCES_2026-12-03\scripts\inventaire.py`),
   jugement par vérification contradictoire, **aucune réécriture en masse**. Un décompte ou un découpage de l'auteur
   lui est attribué partout où il est repris (phrase, FAQ, figure). Un même fait, une même source de vérité : une
   valeur citée par l'accueil et par la page passe par le même organe (ex. `partials/dette-encours-creux.html`).
4. **Provenance hors du site** : figures (« Compilation Stéphane Lalut, CC BY 4.0 · URL ») et JSON (`_licence`,
   `meta.page`) la portent déjà ; les **CSV servis** reçoivent au build une dernière colonne `provenance`
   (`scripts/provenance_csv.py`, bloquant dans `hugo.yml` ; ceux du dépôt ne changent pas). Un CSV nouveau se déclare
   (`dataset.fichiers` ou table `PAGE` du script), sinon le déploiement s'arrête.
5. **Hors périmètre** : AWP, notions dans leur architecture propre, fiches livres, accueil (clos).
6. **Mesure** : fiche D0 des pilotes (relevés 02/01 et 03/03/2027 ; fiche livre, guichet de l'exemplaire offert et
   Amazon comptés séparément) ; test de compréhension (`pilotes\FICHE_TEST_COMPREHENSION.md`). Critère d'arrêt (C11) :
   auteur identifié, résultats exacts et autonomes, sources accessibles, passerelles pertinentes, contrôles verts, ajouts
   réversibles, plus de gain substantiel identifiable. Aucun tableau de bord nouveau.

## Pages vitrines : publications, livres et toute page d'index (auteur, 15/12/2026) — RÈGLE DU SITE

Tirée de deux refontes jugées réussies par l'auteur : `/publications/` (« La page est très réussie ») puis `/livres/`,
le 15/12/2026 (maquettes, arbitrages et mesures : `D:\PRO\06_PROMOTION\MAQUETTES_PUBLICATIONS_2026-12-15\` et
`MAQUETTES_PAGE_LIVRES_2026-12-15\`). Vaut pour toute page qui présente un ensemble (accueil, « À propos », livres,
publications, index d'une série) ; les pages de ressource gardent leur méthode (skill `ressource-site`).
**Racine du défaut corrigé deux fois** : la page était rangée selon le programme de l'auteur (corpus, working papers,
« autres ouvrages »), non selon ce qui convainc le lecteur ; le plus probant était relégué (les onze revues au 3ᵉ écran,
*L'Odyssée*, livre le plus évalué, sous « Autres ouvrages »).

1. **Ordre** : légitimité extérieure, puis curiosité (une), lecture, approfondissement, circulation.
2. **Premier écran, mesuré à 1 440 × 900 et 390 × 844** : qui (signature, `partials/signature-ligne.html`), qui
   l'a reconnu (revues en toutes lettres, note relevée), sur quoi (questions ou sujets du lecteur), et au moins un titre
   à lire.
3. **Des preuves que le lecteur constate, jamais déclarées** : noms des revues en toutes lettres, ordre alphabétique,
   sans logos ; note avec nombre d'évaluations et date de relevé ; textes en accès libre ; pages du site qui prolongent.
   **Aucun compte agrégé ni chiffre de ventes** (auteur, 26/11 et 15/12). Chaque preuve se calcule depuis les fiches
   (`related_book`, `sujets`, escales, `ressources_livre`), rien n'est saisi deux fois.
4. **Une hiérarchie, pilotable en une ligne** : une dominante (`une:` dans l'index), le reste plus petit ; la une reste
   la plus grande **à toutes les largeurs** (cas de la tablette, 15/12 : 120 px contre 138 pour les autres couvertures).
5. **Entrer par les questions du lecteur**, non par les catégories internes ; libellés éprouvés sur le corpus (aucune
   rubrique vide, chaque élément rattaché, une fiche sans rattachement arrête la construction).
6. **Rien de répété** : un seul renvoi pertinent par groupe ; DOI, working papers et livre de chaque entrée dans le
   repli, toujours dans le HTML. Six bandeaux ou douze boutons identiques n'informent plus.
7. **Rien d'écrit pour la page qui ne vienne des fiches** (titres exacts, chapôs recopiés et coupés), hors libellés
   descriptifs validés en maquette.
8. **Circulation** : « Prolonger la lecture » (`partials/prolonger-lecture.html`), les pages vitrines se renvoient
   l'une à l'autre.
9. **Méthode** : au moins deux maquettes HTML réellement distinctes sur les données réelles, avant toute mise en ligne ;
   l'auteur choisit ; construction, contrôles de la CI, recette de 320 à 1 600 px FR et EN ; « pousse » ; attestation de
   la version servie avec un témoin qui doit échouer.
10. **Surface** : une feuille blanche par objet, section « Surface : la feuille blanche » ci-dessous.

## Surface : la feuille blanche (auteur, 17-18/12/2026) — RÈGLE DU SITE

Demande de l'auteur (17/12) : les trois enquêtes de l'accueil « sous fond blanc comme les textes exemple » (l'escale
Jules César), « pour donner un peu de structuration » ; étendue page par page le 18/12, la maquette choisie par l'auteur
à chaque fois. Maquettes, captures et arbitrages : `D:\PRO\06_PROMOTION\_ARCHIVE\MAQUETTES_ACCUEIL_FOND_BLANC_2026-12-17\`
(`00_LISEZMOI.md`).

- **La surface** : celle des escales, blanc et ombre très douce, ni bordure, ni filet, ni arrondi. **Source unique** :
  `$feuille-fond`, `$feuille-ombre`, `$feuille-ombre-survol` et `@mixin feuille` (`assets/scss/_variables.scss`) ; une
  feuille neuve s'écrit `@include feuille;`, jamais avec des valeurs recopiées.
- **Une feuille par objet** : enquête, publication, livre et chacune de ses preuves, texte choisi, carte, working paper,
  section d'un article, entrée du glossaire, formulaire. Pas de boîte dans une boîte : une liste d'éléments brefs (le
  registre des working papers d'À propos) tient sur une seule feuille, filets entre les lignes.
- **Reste sur le fond** : titre et chapô de la page, en-têtes de groupe (« Fonder », « Appliquer »…), introductions.
- **Garde son fond** ce qui a un autre rôle : la colonne « Recherche : l'hypothèse de l'auteur » de l'accueil, la carte du
  vocabulaire du glossaire (une figure, aux cases déjà blanches). Un encart « à venir » garde son pointillé, sans ombre.
- **Espacement** : 20 px entre les feuilles (16 au téléphone) ; marge intérieure de 18 à 28 px selon l'objet (16 au
  téléphone). Au téléphone, les feuilles gardent marges et ombre (le blanc seul sur `#FAFAF6` ne se voit pas), sauf la
  feuille de lecture des escales, de bord à bord.
- **Survol** : une feuille qui est un lien creuse son ombre (`$feuille-ombre-survol`).
- **Un contenu en pleine largeur** dans une feuille (figure au téléphone) s'arrête aux bords de la feuille.
- **Page courte** : le voile blanc du fond (`body::before`, `_anthropie-bg.scss`) couvre alors tout l'écran et efface la
  feuille ; il se retire sur cette page (Contact : `body:has(.contact-form)::before { display: none; }`).
- **Toute page neuve se construit avec sa surface**, en plus des autres consignes de construction (auteur, 18/12/2026 :
  « on appliquera le template en plus des autres consignes de construction sur les prochaines pages »). Une page d'une
  famille couverte (liste en fin de section) la reçoit de son gabarit, sans rien écrire : sa recette se lance quand même
  (`page=pages-ressources` pour une ressource, qui y entre d'elle-même). Une famille nouvelle, ou un gabarit neuf, la pose
  par `@include feuille;` selon les règles ci-dessus, s'inscrit dans la table `PAGES` de la recette et dans la liste des
  pages couvertes, et suit la méthode qui suit.
- **Méthode**, celle des pages vitrines (règle 9) : deux maquettes sur les données réelles
  (`scripts/maquettes_page.py <sortie> <nom> <chemin fr> <chemin en|-> <variantes.css> <marqueur> "<A>" "<B>"`, dans un
  dossier de chantier `D:\PRO\06_PROMOTION\MAQUETTES_<SUJET>_<date>\`), l'auteur choisit ; recette
  `scripts/recette_feuilles.py <build> page=<nom>` (la page s'ajoute à sa table `PAGES`), 320 à 1 600 px, FR et EN ;
  témoin `--servi` qui doit échouer avant publication ; « pousse » ; attestation `--servi` à 0.
- **Pages de ressources : une feuille par section** (auteur, 18/12/2026 : « une feuille par section pour les dossiers »,
  maquette A de `/pourquoi-la-dette-publique-augmente/`, « à toutes les pages de ressources »). Organe :
  `partials/feuilles-sections.html`, appelé par `_default/list.html` sur toute page à grille (`grille-donnees`) : chaque
  section de premier niveau, d'un `##` au suivant, est enveloppée dans `div.feuille-section`. **Une page neuve d'un bloc
  la reçoit d'elle-même** ; rien à écrire dans la page. La profondeur se compte sur les conteneurs : un titre écrit dans
  la synthèse (`div.retenir`) ou dans « Réutiliser » n'ouvre rien ; synthèse, encart du livre, exemplaire et
  « Réutiliser » ferment la section en cours et ont leur propre feuille ; ce qui précède le premier `##` reste sur le
  fond. HTML déséquilibré dans une page : elle est rendue sans feuilles, avec un avertissement au build. La feuille
  **encadre sans rien rétrécir** : elle déborde vers l'extérieur de la colonne (`--feuille-deb`, 24 px, 12 au téléphone),
  sa marge intérieure latérale vaut ce débord ; texte, paires et figures gardent leurs largeurs (règle « Une grille, deux
  compositions » : figure de 792 px, figures téléphone inchangées). Styles : fin de `_grille-donnees.scss`. Sans section
  (aucun `##` de premier niveau) : le glossaire (une feuille par entrée) et les pages de thème des enseignants, bâties en
  fiches. Recette : `recette_feuilles.py <build> page=pages-ressources [larg=390,1440]`, liste des pages lue dans
  `content/`.
- **Fiches des livres : la même règle** (auteur, 18/12/2026, maquette A des fiches) : `livres/single.html` passe son
  contenu par le même organe ; une feuille par section de la présentation, une pour l'ouverture (voix du livre, son texte
  à la même place), une pour les questions fréquentes, une par carte (ressources du livre, « Du même auteur ») ; dans sa
  section, l'extrait n'est plus une boîte mais une citation à filet. L'appel d'achat bleu nuit et la marge d'achat gardent
  leur forme. Styles en fin de `_book-single.scss` ; `--feuille-deb` vit dans `_variables.scss`. Recette :
  `page=fiches-livres` (liste lue dans `content/livres/`).
- **Working papers : la même règle** (auteur, 18/12/2026, maquette A) : `awp/single.html` passe son texte par le même
  organe ; résumé, abstract, chaque section, informations bibliographiques, citation, papiers liés (une liste de lignes),
  presse et questions fréquentes en feuilles ; marges intérieures recalculées, aucun texte ne bouge ; le bandeau de
  langue et la marge latérale gardent leur forme. Styles en fin de `_awp-single.scss` (`.how-to-cite`, commun aux escales,
  n'y change que sous `.awp-article`). Recette : `page=working-papers`.
- **Ressources offertes** (auteur, 18/12/2026, maquette A) : une feuille par objet ; index : fiche du livre choisi, chaque
  étape, « Pourquoi ce dispositif », l'invitation, chaque mention ; page d'un livre : voix du livre, chemins de lecture,
  invitation, confidentialité. Étagère, couverture et bandeau d'appel bleu clair gardent leur forme ; les cadres existants
  gardent leur place (bordure rendue transparente, que la recette ne compte pas). Styles en fin de
  `_ressources-offertes.scss`. Recette : `page=ressources-offertes`.
- **« Lire en français » et offre culturelle** (auteur, 18/12/2026, maquette A pour chacune) : une feuille par objet ;
  pages pays : chacune des deux étapes et des six cartes ; pages partenaires, en plus : le compteur (filet bleu gardé en
  haut), l'invitation à partager, chaque maillon de la chaîne, « Pour aller plus loin » et « Bon à savoir » (titre
  compris). Bandeau bleu nuit, bandeau du magasin, aide bleu clair, état de l'offre et mention de l'auteur gardent leur
  forme ; bordure rendue transparente, arrondi retiré. Styles en fin de `_offre-culturelle.scss`, sous `.oc` (classes
  communes aux deux familles). Recettes : `page=lire-en-francais`, `page=offre-culturelle`.
- **Pages couvertes au 18/12/2026** : accueil, Publications, Livres (la une), À propos, Ressources (index), Série AWP,
  Anthropie, Contact, Glossaire, toutes les pages de ressources à grille (dossiers de données et pages de texte) ;
  fiches des livres, working papers, ressources offertes, « Lire en français », offre culturelle ; escales et rubrique « D'une citation à l'autre », qui ont servi de modèle. Un élément ajouté à l'une
  de ces pages prend sa feuille de lui-même. Les fiches des publications sont des renvois (section `publications`
  ci-dessus), sans surface. Toutes les familles de pages du site ont désormais leur surface.

## Escales de *L'Odyssée des idées* en accès libre (auteur, 08/12/2026) — modèle de la collection

Décision de l'auteur (08/12) : la page pilote est rangée dans les ressources, et **quelques autres escales suivront sur
ce modèle, pour les réseaux et le référencement (moteurs et assistants d'IA)**. Arbitrages : `D:\CONTRE_EXPERTISE\2026-12-08_ESCALES\`
(ESCALES-01 à 03) ; chantier, inventaire et procédure : `D:\PRO\06_PROMOTION\ESCALES_ACCES_LIBRE_2026-12-08\_INDEX.md` ;
page modèle : `/flaubert-le-pourfendeur-des-idees-recues/`.

1. **Le texte du livre, jamais réécrit** : écrit entre marqueurs par `generer_extrait.py <n> --public <page>`
   (`D:\PRO\06_PROMOTION\PARTENARIATS\EXTRAITS\`) depuis l'EPUB en vente ; témoins mot à mot sur le PDF, la page et la
   page construite puis servie (`--temoin-html`) ; pages de l'édition imprimée vérifiées dans l'intérieur en vente.
2. **La page** : `ressource.type: corpus`, `bloc: "escales"`, `rang` = numéro de l'escale, `livres`, front matter
   `extrait:` (livre, escale, date repère, période, renvois, pages, PDF, contrôle des citations) ; **`titre_balise`**,
   titre pour les moteurs (auteur, 16/12/2026, « pour les escales déjà en ligne et celles à venir ») : sujet nommé en
   tête, « — Stéphane Lalut », jamais « Anthropie » (repli du gabarit pour tout `extrait:` qui n'en a pas), et une
   **description qui commence par la question ou le sujet du chapitre**, jamais par « Texte intégral » ; le H1 garde le
   titre du chapitre ; `creer_escale.py` refuse des paramètres sans l'un ou l'autre ; `surtitre`
   « L'Odyssée des idées · escale N · date » ; signature commune ; chapeau choisi escale par escale, aucune forme
   imposée ; le texte d'un seul tenant, rien d'intercalé ; après la chute : renvois du livre, « Sources et repères »
   (organe `escale-reference` : date repère, texte d'auteur, édition de contrôle, puis source primaire et références
   complémentaires propres à la page), « Citer ou reproduire ce texte », lien discret vers le livre ; balisage
   `Chapter` → `isPartOf` le livre.
3. **Citations vérifiées à la source avant publication** ; l'édition de contrôle est nommée comme telle, jamais comme
   celle de la rédaction ; une citation d'un tiers (épigraphe, maxime) n'est jamais attribuée à l'auteur commenté.
4. **Diffusion** : carte de partage, vignette d'index et vignette téléphone par `scripts/og_escales.py`, **direction
   « Constellation »** (arbitrage de l'auteur du 11/12/2026, pièce archivée dans
   `D:\PRO\06_PROMOTION\MAQUETTES_IMAGES_ESCALES_2026-12-11\_PIECES_RECUES\`). Une grammaire, une chaîne, aucune entrée à
   tenir : toute page à `extrait:` reçoit ses trois images, lues dans son front matter (titre complet, jamais amputé ;
   escale, date repère, âge recoupé avec `data/odyssee_ages.json`, renvois). Fond blanc pur ; nœud de l'escale bleu
   profond cerclé d'or ; renvois en nœuds du fond du site, antérieurs à gauche, postérieurs à droite ; fil en trait plein,
   écho en pointillé, contraste en tirets ; nœuds plats (auteur, 11/12/2026) ; route des 250 escales en huit âges, longueurs proportionnelles au nombre
   d'escales ; Inter et Newsreader, aucune couleur de données. La carte (1 200 × 630, filet gris bleuté) porte titre,
   constellation, route, signature et nom de domaine ; la vignette (servie à partir de 600 px d'écran) ne répète ni titre
   ni adresse, que la fiche donne dessous ; la vignette téléphone (`vig-X-m.jpg`, sous 600 px, `partials/ressource-entree.html`)
   garde la nature et le numéro des renvois à 32 px, soit 12 px à 277 px de large. Le script s'arrête sur toute collision
   (étiquettes, nœuds, arcs, bords ; arc qui frôle un nœud qui n'est pas le sien ; branches confondues ; `--temoin`) ;
   `--essai-livre <inventaire>` passe les 250 escales du livre (0 défaut le 11/12, et le 14/12 avec les règles des arcs).
   Signées sans licence (le texte n'est pas sous CC BY) ; PDF public sans offre, avec l'adresse de la page ;
   clics de copie et de PDF comptés (`data-goatcounter-click`). Français seulement tant que le livre n'a pas d'édition
   anglaise. **Constellation dans la page** (troisième déclinaison, auteur 11/12/2026) : `{{< escale-renvois >}}`, écrit
   par `generer_extrait.py` à la fin du texte (il vérifie d'abord que `extrait.renvois` est mot pour mot celui de
   l'EPUB), rend la ligne « À rapprocher, dans le livre » et, dessous, la figure (deux SVG en ligne de
   `data/escales_constellations.json`, bureau à partir de 600 px, téléphone en dessous ; 17 px et 12,4 px au moins).
   Un renvoi devient lien, dans la ligne et dans la figure, dès que l'escale visée a sa page (aucun au 11/12 : aucun
   des 18 renvois des six escales ne vise une escale publiée) ; le build s'arrête si la figure manque ou si ses renvois
   ne sont plus ceux de la page. La ligne porte les relations (lecture, recherche, clavier) ; la figure est masquée aux
   lecteurs d'écran, ses liens hors tabulation.
5. **Choix des escales** : inventaire et critères en clair (`INVENTAIRE\PROPOSITION_LOT_1.md`), lot décidé par l'auteur ;
   chaque page passe par la méthode des ressources (fiche de conception, fiche D0, carte des compétences).
6. **Construction, toujours la même, dans cet ordre** (auteur, 08/12/2026 : « toujours sur le même modèle de
   construction », enregistré en attendant la direction artistique ; outils de `D:\PRO\06_PROMOTION\PARTENARIATS\EXTRAITS\`) :
   paramètres de l'escale dans `D:\PRO\06_PROMOTION\ESCALES_ACCES_LIBRE_2026-12-08\PARAMS\escale_<n>.json` (chapeau,
   description, carte, relais, sources vérifiées, « Pour aller plus loin » ; modèle : `escale_58.json`) →
   `creer_escale.py <params>` (page, fiche de conception, carte de partage, ligne du registre, fiche D0, après avoir
   retrouvé le texte de l'EPUB mot pour mot dans l'intérieur imprimé, dont il donne les pages) → relecture du chapeau,
   de la description et des sources → `chaine_escale.py <n> <slug> <carte> <dossier de maquette>` (texte et PDF, carte,
   build de la CI, instantané de relecture, `check-all --ci`, liens, dates, témoin, recette 320-1600 px, recette de la
   formule C, maquette HTML autonome ; arrêt à la première étape en échec) → maquette montrée à l'auteur → « pousse » →
   témoin sur la page servie, ligne de `static/llms.txt`. **La forme ne change pas pour une escale seule** (formule C :
   `_escale.scss`, `escale-reperes.html`, `escale-reference.html`) : elle se décide pour toute la collection, à la
   direction artistique (`/direction-artistique`, étape 2).
7. **Liens** (arbitrage du 08/12/2026, `D:\PRO\06_PROMOTION\ESCALES_ACCES_LIBRE_2026-12-08\ARBITRAGE_LIENS_2026-12-08.md` ;
   l'auteur : « ces escales doivent être liées aux pages du site en rapport avec L'Odyssée »). L'escale entière est la
   meilleure preuve du livre, à l'endroit où on le juge. **Entrants, automatiques** : `partials/escales-du-livre.html`
   liste les escales publiées d'un livre (toute page à `extrait.livre`), sous la voix du livre sur sa fiche et sur sa
   page de l'exemplaire offert, et dans « Ce que vous y trouverez » des cartes des pages partenaires (nouvel onglet ;
   vaut aussi sur les pages `sobre` : un texte en accès libre n'est pas un attribut de boutique). **Sortant** : la ligne
   de l'exemplaire de consultation dans `escale-reference` (règle du 02/10, sans couverture ni bouton). **Thématiques,
   choisis escale par escale** : le lien retour depuis la page du site qui prolonge l'escale, s'il y a relation
   intellectuelle (dans la phrase qui nomme le sujet, ou « Pour aller plus loin » avec `nature="cible"`), écrit dans
   les raccords des deux fiches ; aucun lien posé pour la densité.
8. **Portée : tout extrait des livres de l'auteur** (auteur, 09/12/2026 : « Le modèle escale pourra être appliqué à
   n'importe quel extrait de mes livres »). Les points 1 à 7 valent pour un extrait de n'importe lequel de ses livres, pas
   seulement pour une escale de *L'Odyssée* : texte du livre publié, jamais réécrit, retrouvé mot pour mot dans l'EPUB et
   l'intérieur en vente ; page `corpus` qui déclare `extrait:` ; citations vérifiées à la source ; PDF public ; carte de
   partage ; liens ; méthode des ressources ; maquette, puis « pousse ». Chaque extrait reste une décision de l'auteur.
   Ce qui est propre à *L'Odyssée* se généralise au premier extrait d'un autre livre, et pas avant : les constantes des
   outils (EPUB et intérieur en vente, titre et ISBN de `generer_extrait.py`, repérage d'une escale par son bloc `n<N>` de
   l'EPUB), le vocabulaire « escale » (surtitre, bloc `escales` de `/ressources/`, texte de la carte) ; le partiel
   `escales-du-livre` sélectionne déjà par `extrait.livre`, donc par livre.

## Rubrique « D'une citation à l'autre » de *Livresque des mots* (16/12/2026) — modèle de la rubrique

Page modèle : `/que-devient-la-feuille-morte/` ; arbitrages : `D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-16_livresque_citations*_arbitrage.md` ;
étude et relevé des voisinages : `D:\PRO\06_PROMOTION\LIVRESQUE_CITATION_A_L_AUTRE_2026-12-16\`. On généralise la méthode, jamais le plan de la page modèle.

1. **Une suite réellement contiguë** dans l'EPUB en vente, recopiée par script, ancres `k…` du livre reprises comme
   ancres de la page ; le passage se nomme (mot, image, renversement). L'auteur dit quelles suites il a composées ; la
   page ne lui prête aucune autre intention (ce que la relecture découvre se dit comme tel).
2. **La page** : `ressource.type: corpus`, `bloc: "citation-a-l-autre"`, `rang` = ancre de la première citation,
   `colonne_lecture: true` (texte à 33,5 rem, la mesure du texte des escales : médiane 74 caractères par ligne pleine,
   comptée ligne par ligne ; arbitrage du 16/12), `nature` qui dit la lecture. Pas de page d'ouverture
   propre : la section `#d-une-citation-a-l-autre` de `/livresque/methode-et-corpus/` en tient lieu.
3. **Les citations** par `{{< suite-citations >}}` (`static/js/suite-citations.js`, `_suite-citations.scss`) : une
   feuille blanche par citation (principe des escales), débordant de la colonne de son retrait pour que son texte suive
   l'axe de la lecture, liseré intérieur bleu ardoise (`--color-link`), un vers par bloc (`.vers`, retrait de continuation
   au téléphone, `<br>` masqué gardé entre les vers pour l'extraction du texte), couverture du livre inclinée comme sur
   l'accueil, dévoilement pas
   à pas par amélioration progressive (sans script, tout se lit), « Tout afficher », lecture et bloc du livre avec la
   dernière citation, toute ancre de la partie masquée dévoilée puis atteinte.
4. **Sous chaque citation** : l'attribution imprimée dans le livre, à l'identique ; puis, quand elle ne nomme pas le livre
   ou le recueil, une seconde ligne ajoutée par le site qui le fait (`.suite-oeuvre`) ; la section « Sources » le dit en
   une phrase (page Daudet, 16/12 : l'attribution du livre nommait déjà les *Lettres de mon moulin*). Une attribution discutée le dit là.
   Éditions, dates et liens dans « Sources ».
5. **La lecture de l'auteur** est approuvée par lui ; tout texte cité hors du livre est lu à sa source ; ce que le livre
   coupe s'offre en volet, sans toucher à la citation imprimée.
6. **Bloc du livre** : `offert="non"` (auteur, 16/12/2026 : « on privilégie l'achat ; si dans une opération on veut
   l'offrir on proposera le lien offert »).

## Constellations des idées — pages de texte (auteur, 11/12/2026)

Même direction « Constellation » que les escales, pour les pages de texte qui la déclarent ; pilote : les cinq pages
d'« Idées et méthode ». Arbitrage : `D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-11_IDEES_METHODE_PILOTE_arbitrage.md`
(contre-expertise archivée, décisions de l'auteur : B pour l'image, nœuds plats, cartes sans licence, mise en production) ;
maquettes : `D:\PRO\06_PROMOTION\MAQUETTES_IMAGES_ESCALES_2026-12-11\`.

1. **Une seule source par page, le front matter `constellation:`** : `centre`, `accroche` (une phrase de la page, jamais
   le titre redit), `mobile` (`second` pour montrer le second niveau au téléphone), et les repères — soit **déclarés**
   (`reperes:` : `principal`, `second`, `trait` fil / écho / contraste, `ancre` de la section), chaque fragment vérifié
   **dans la section de son ancre**, soit **dérivés du contenu** (`derive: ressorts`, tableau des ressorts et titres
   datés ; `derive: verdicts`, verdicts des entrées de citations). Moins de trois repères : pas de constellation.
2. **Une chaîne** : `scripts/og_escales.py` produit carte (au plus six repères, légende des traits quand ils ne sont pas
   tous des filiations, signature et domaine, **sans licence**), vignette, vignette téléphone (32 px) et la figure de
   tête (`data/idees_constellations.json`) ; contrôle de collision, arcs compris (section « Figures de données »,
   perfection graphique), et témoin de vérification des repères. **Géométrie des branches** (14/12/2026, `departs`) :
   chacune part entre l'horizontale et sa corde, pour que toutes s'infléchissent dans le même sens ; 16° au moins entre
   voisines ; une branche descendante plafonnée à la pente qui contourne le libellé central. Si nécessaire, la recherche
   de mise en page rééquilibre légèrement : centre aux 0,46 de la hauteur au lieu de 0,40, colonne droite, libellé central
   plus bas, puis départs au plus près de la corde.
3. **Dans la page** (`partials/constellation-idees.html`, sous l'en-tête et la ligne d'appartenance) : la figure
   (masquée aux lecteurs d'écran, liens hors tabulation), puis la ligne visible « Dans cette page », chaque repère lié
   à sa section. Build arrêté si la figure manque ou si les repères déclarés ne sont plus les siens. Texte alternatif de
   la carte dérivé des repères (`partials/head.html`).
4. **Les relations du corpus (livre, ressources voisines) ne vont pas dans l'image** : elles restent des liens choisis
   page par page (« Pour aller plus loin », règle « Attribution, prolongements »).
5. **Versions anglaises** (auteur, 11/12/2026) : une page anglaise qui déclare `constellation:` (aujourd'hui « chercheur
   indépendant » et « écriture », les deux qui ont une version anglaise) a sa constellation dans les mots de **la page
   anglaise** : repères vérifiés dans les sections anglaises (deux-points anglais compris), clé `nom|en` dans
   `data/idees_constellations.json`, ligne « On this page », bande et surtitre des blocs anglais, texte alternatif
   « Share card ». Les anciens générateurs `og_ressources_texte.py` et `og_notions.py` sont retirés (plus aucune carte à
   produire). La vérification lit le texte des liens Markdown comme le lecteur (`plat`) : un renvoi posé sur un mot ne
   coupe plus un fragment. Les autres pages de texte ont leur propre logique : section suivante.

## Une grille, deux compositions : dossiers de données (auteur, 17/12/2026) — RÈGLE DU SITE

Pièce de l'auteur : `D:\PRO\.claude\external-audits\INBOX\ENTRANTE_2026-12-17_regle_cc_0a406aef.pdf` (« Règle à
inscrire dans les consignes permanentes du projet ») ; référence visuelle : `ENTRANTE_2026-12-17_dette_pleine_largeur_ded15b53.html`
(page Dette, section « Ce qu'il faut retenir »). Portée : les blocs « dette » (questions et prolongements, FR et EN) et
« école » le 17/12 ; le même jour, sur la consigne de l'auteur de finir proprement le chantier de la mise en page, toutes
les pages de ressources rangées dans un bloc de l'index, sauf les pages littéraires (escales, rubrique « D'une citation à
l'autre »), qui gardent leur colonne. Paires composées dans les dossiers de données (Dette, École, Promesses, Chiffres et
règles) ; les pages de texte (notions, Idées et méthode, Intelligence artificielle, Pour enseigner) ont leurs blocs en
pleine largeur (décision du 02/11 : le texte occupe toute la largeur disponible).

> « Sur grand écran, associer par deux les blocs de texte qui se répondent. Tout bloc qui reste seul occupe la pleine
> largeur de la grille, jusqu'au texte qu'il contient. Les bords extérieurs restent ceux de l'ensemble graphique et
> commentaire. »

- **Organe** : classe `grille-donnees` posée par `layouts/_default/list.html` sur toute page qui déclare
  `ressource.bloc`, sauf `escales`, `citation-a-l-autre`, `extrait:` et `colonne_lecture:` ; styles
  `assets/scss/_grille-donnees.scss` (une page neuve d'un bloc prend la grille d'elle-même ; ses paires se déclarent).
  Motifs du fond masqués dans la zone du bloc (fondu de 50 px au-delà de 610 px du centre), comme dans la référence. Le seuil se lit sur la **place disponible** (requête de conteneur
  sur la colonne, 1 200 px), jamais sur la fenêtre : une barre de défilement classique retire 17 px.
- **À 1 200 px utiles** : un bloc seul s'étend sur les 1 200 px, texte compris (aucun plafond intérieur : un cadre large
  contenant des paragraphes plafonnés est un défaut ; encadrés et notes ouvertes compris) ; paire : deux colonnes de
  564 px séparées par 72 px ; figure accompagnée (`figure-lecture`) : 792 + 40 + 368 px (les plus petits textes des
  figures, dessinés à 11 px sur 720, s'affichent à 12,1 px) ; la suite de l'analyse sous le bloc ; la lecture ne dépasse
  pas sa figure de plus de 150 px. Jamais toute la fenêtre panoramique. **En dessous** : tout s'empile dans l'ordre de
  lecture ; mesure mobile et tablette, figures téléphone et corps de 17 et 18 px inchangés.
- **Les paires sont DÉCLARÉES dans la page**, jamais formées par rang de paragraphe : `<div class="paire">` contenant deux
  `<div>` (lignes vides autour du Markdown), comme `figure-lecture`. Former les groupes dans l'ordre du texte ; un bloc
  peut contenir plusieurs paragraphes ; trois blocs compatibles : une paire, puis le troisième en pleine largeur ;
  introduction et conclusion autonomes en pleine largeur ; recommencer après chaque titre, figure, tableau ou changement
  de sujet. Ne jamais déplacer une phrase, modifier un chiffre ni forcer une association. Une coupe de paragraphe se fait
  devant une phrase, à une articulation du sens, sans changer un caractère. Écart de hauteur au-delà de deux lignes
  environ : revoir la coupe ; sinon les blocs restent en pleine largeur (seuil appliqué le 17/12 : 2,7 lignes, l'écart
  le plus grand de la référence de l'auteur).
- **Outils** (`scripts/`) : `grille_paires.py lister|appliquer <page> [composition.json]` (coupes, duos et paires écrits
  dans la source ; refuse d'écrire si le texte de la page change d'un caractère) ; `grille_transposer_en.py` (composition
  française reportée sur la page anglaise, paire par paire, à relire) ; `grille_recette.py` (recette : débordement,
  plafonds, écarts des paires, dépassement des lectures, plus petit texte des figures, caractères par ligne ; organes à
  disposition propre exclus). Compositions des pages du 17/12, avec le motif de chaque paire et des paires retirées :
  `D:\PRO\06_PROMOTION\DIRECTION_ARTISTIQUE_2026-12-16\COMPOSITIONS\` (puis `_ARCHIVE\` à la clôture du chantier). Une
  paire anglaise se mesure à part : la traduction change les longueurs (dix paires retirées en anglais le 17/12).
- **Recette avant déploiement** : 320, 390, 768, 1 024, 1 263, 1 264, 1 440, 1 920, 2 560 et 3 440 px et une fenêtre
  peu haute ; zoom à 200 %, notes ouvertes, clavier, impression ; français et anglais séparément.
- **Tablette (601 à 899 px)** : la version téléphone des figures, servie jusqu'à 899 px (la version détaillée demande
  786 px pour ses textes de 11 px sur 720, et une figure dans un repli en perd 32), s'affiche à sa taille de téléphone,
  366 px (`--figure-tel-max`, `_components.scss`) : textes à 16,5 px. Plafonnée à 460 px jusqu'au 17/12, elle était
  agrandie 1,53 fois (textes à 20,7 px, cascade de la page Dette haute de 986 px).
- **Préservés** : pages littéraires (escales, rubrique « D'une citation à l'autre »), commentaires latéraux, et tout
  organe à disposition propre (onglets, FAQ en colonnes, cartes, matrices, listes en colonnes, tableaux).

## Figures des pages de texte — une logique par ce que la page établit (auteur, 11/12/2026)

Arbitrage définitif de l'auteur (pièce `D:\PRO\06_PROMOTION\MAQUETTES_IMAGES_ESCALES_2026-12-11\_PIECES_RECUES\ARBITRAGE_FINAL_LOGIQUES_RESSOURCES_2026-12-11.pdf`,
SHA-256 `e1182dd0…a64c`), après deux contre-expertises arbitrées point par point
(`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-11_LOGIQUES_RESSOURCES_arbitrage.md`) ; maquettes :
`D:\PRO\06_PROMOTION\MAQUETTES_IMAGES_ESCALES_2026-12-11\logiques_ressources\`. **« Élégance = sobriété »** (auteur).

1. **La forme découle du contenu, l'unité vient de la grammaire.** Constellation pour des relations datées autour d'un
   sujet (escales, « Idées et méthode ») ; schéma conceptuel (anthropie : ici, ailleurs) ; carte raisonnée (glossaire :
   cinq familles, un point par terme, jamais de taille fondée sur une fréquence) ; questions et textes d'appui (IA) ;
   points (Registre) ; diagramme d'un mécanisme : cycle, chaîne, éventail, convergence ; échelle de seuils (rebond) ;
   regroupement (neuf promesses, obstacles principaux non exclusifs) ; frise (durées) ; grille à remplir, sans corrigé
   (activité de Première). Les 31 pages de données gardent leur graphique (29 images, deux réemplois). Un seul point
   focal ; une vignette n'est pas une figure exhaustive ; aucun cadre, aucune ombre ; l'or seulement pour le sujet de
   la figure ou un seuil nommé.
2. **Une chaîne** : `scripts/og_ressources_figures.py`, manifeste `data/ressources_figures.yaml` (logique, bloc, et par
   langue les libellés affichés ; `joints` pour un libellé qui joint ou abrège des mots de la page, `preuves` pour une
   nuance dessinée : « peut-être », « conditionnels », « surtout »). Les données ne sont jamais dans le manifeste : axes
   et familles dans le front matter, textes d'appui par les liens des sections, jalons dans les données du Registre,
   délais dans `generer_frise_durees.py`. Chaque libellé est relu dans la page de sa langue ; un libellé absent, une
   collision ou un texte de carte sous 29 px arrêtent tout (`--check`, `--temoin`), arcs compris depuis le 14/12/2026
   (aucun nœud étranger frôlé, flèches d'un même nœud distinctes) : `eventail` pour des flèches parties d'un même nœud,
   `departs_etages` quand la place manque (« Dette technologique » au téléphone).
3. **Trois images par page et par langue**, sous le nom de son `og_image` : vignette (392 px au plus étroit), vignette
   téléphone dessinée pour 32 px (jamais une réduction ; bande des blocs sans intitulé), carte 1 200 × 630 (titre et
   accroche à gauche dans 410 px, dessin du téléphone à droite, textes du dessin à 29 px au moins, signature et domaine,
   sans licence). Texte alternatif de la carte écrit dans `data/ressources_figures.json`, lu par `partials/head.html`
   (un `og_image_alt` déclaré garde la priorité ; il n'y en a plus sur ces pages).
4. **Ajouter une page** : une entrée au manifeste (sa logique existante, ou une nouvelle fonction de dessin si la page
   établit autre chose) ; le script la refuse si la page anglaise existe sans être déclarée.
5. **Renvois vers le glossaire** (autorisés par l'auteur le 11/12/2026 ; il y en avait sur 3 pages sur 163) : 29 posés
   le jour même sur 15 fichiers, FR et EN, chacun jugé dans son contexte. Règle pour toute page neuve ou reprise : un
   terme du cadre employé **comme concept** se relie à sa première occurrence significative (`/glossaire/#id`,
   `/en/glossaire/#id`), sans réécrire la phrase, un renvoi par terme et par page. Pas de renvoi : dans un titre ; sur
   la page qui définit le terme ; quand la page lie déjà la page propre de la notion ; pour un emploi au sens courant
   (« configuration » d'un parcours, « saturation » d'un budget) ; sur les pages des working papers, qui introduisent
   ces concepts ; sur les fiches des livres et du guichet, pages d'achat. Aucun contrôle ne juge le sens : discipline
   de session ; `audit-liens-build.py` vérifie les ancres.

## Titres pour les moteurs — « Anthropie » seulement où le concept est le sujet (auteur, 16/12/2026)

Décision de l'auteur : « ne pas mettre Anthropie partout, seulement sur les pages adaptées, et utiliser ce principe pour
mieux cibler » ; contre-expertises PRO-20261216-052543 et -062706 arbitrées. `layouts/partials/head.html` : le `<title>`
porte « — Anthropie — Stéphane Lalut » seulement pour les working papers, le bloc `notions` (cadre d'analyse) et les
pages qui déclarent `titre_anthropie: true` (série AWP, livre *ANTHROPIE*) ; partout ailleurs « — Stéphane Lalut ».
Une page dont le titre ne nomme pas ce qu'on cherche déclare `titre_balise` (titre complet, signature comprise ; le H1,
`og:title` et `citation_title` gardent le titre de la page) : escales (règle de la section « Escales », point 2), effet
rebond FR et EN. Un `titre_balise` s'écrit depuis les requêtes réellement relevées (Search Console), sujet en tête, sans
promettre ce que la page ne contient pas. Les pages du concept restent inchangées jusqu'à la clôture de leur chantier de
mesure (fin février 2027).

## Couche pédagogique — `/enseignants/` (actée par l'auteur, 2026-09-30)

Une page d'**usage** pour les enseignants, qui transforme les ressources en activités sans les recopier ; les pages de
recherche ne portent **aucune** activité, seulement un lien discret (bloc « Réutiliser », FR, quatre volets dette).
Arbitrage : `D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-09-30_Dette_Pedagogie_arbitrage.md` ; fiche D0
dans la feuille de route GEO. **Le STOP des nouveaux ensembles est levé (auteur, 02/10/2026) : aucune exception à
demander, aucune fenêtre d'attente ; une page se met en ligne dès qu'elle est prête et contrôlée.**

1. **Fiches dynamiques.** Fiche élève et corrigé sont des sections imprimables de la page (`section.fiche`, bouton
   « Imprimer la fiche élève », `static/js/fiche-imprimer.js`, `assets/scss/_enseignants.scss`), nourries par les jetons
   des jeux (`dyn-val`, `monde-val`, `qp-val`, `dette-val`) : **aucun chiffre saisi**, aucun PDF figé ; un PDF, s'il
   existe un jour, est produit au build depuis ces sections.
2. **Neutralité.** Chaque question fait constater, calculer, comparer ou expliquer un mécanisme ; **aucune ne demande
   de trancher une politique**. C'est la condition d'une reprise par un site académique.
3. **Fidélité au programme.** Citer l'objectif officiel tel qu'il est écrit (Éduscol) ; ce qui le dépasse (r − g,
   solde primaire en Terminale) s'annonce comme approfondissement, jamais comme « le programme ».
4. **Chaque section contient une activité prête à l'emploi**, jamais une liste de liens. Français seulement : le
   programme de SES est français (exclusion déclarée).
5. **Exemplaire de consultation** : un bloc en **fin** de section, après les activités (le livre n'est jamais la
   contrepartie d'une activité), vers une page « un seul livre » de `/ressources-offertes/` — un fichier de contenu, même
   gabarit, même guichet, **stock commun**, aucune donnée collectée. **Aucun contrôle d'éligibilité** : il ne se construit
   que si une exigence externe ou un abus durable l'impose ; en cas d'abus, la marche suivante est le lien sur invitation
   (arbitrage `PRO-20260930-210901`).

6. **Exception — une activité peut porter sa propre figure** (auteur, 02/10/2026) quand aucune page de recherche n'a de
   figure sur le sujet : activité « Après une première année de licence », page `/enseignants/ecole-et-parcours/`. La page ne
   déclare pas `donnees:` pour autant : elle déclare ses jeux dans `date_suit:`, qui fait entrer leur relevé dans la date
   de la page (sitemap) sans exiger le modèle — **toute page qui affiche un jeu daté le déclare dans l'une des deux
   clés**, contrôle bloquant `scripts/check-dates-jeux.py` (16/10/2026 : une édition INSEE intégrée restait invisible) ; la discipline du modèle de ressource vaut entière pour le jeu (générateur
   `scripts/generer_parcours_licence.py`, jetons `licence-val`, tableau `licence-tableau`, gardes de prose, témoins, JSON et CSV, SVG et PNG
   ensemble). Source sans API : tableurs du SIES archivés dans `scripts/sources_enseignants/` avec `SHA256SUMS`, que le
   générateur vérifie ; mise à jour annuelle à la main, en novembre (geste décrit en tête du générateur). La question de
   l'auteur titre le thème ; la fiche élève, qui s'imprime, garde un titre descriptif.
7. **Une page par thème, reliées par la barre de leur discipline** (auteur, 02/10/2026 ; arbitrage
   `ENTRANTE_2026-10-02_Enseignants_Structure` ; `partials/barre-discipline.html`, posée par le gabarit). `/enseignants/`
   reste la page du thème dette : c'est l'adresse des courriels et des quatre pages du dossier. Un thème nouveau reçoit sa
   page fille (`content/enseignants/<theme>/_index.md`, front matter `ressource.bloc: "enseigner"`, `discipline`, `theme`,
   `rang`, `onglet.court`/`role` — rien d'autre ; une autre discipline : `content/enseignants/<discipline>/…`) si les deux déclencheurs de la règle « page propre » sont réunis ; une seule activité
   complète suffit, aucune page ni catégorie vide — sauf Littérature et Philosophie, annoncées grisées et sans lien dans le
   panneau « Autres disciplines » (auteur, 03/10/2026 ; pastille « Pour enseigner · SES ») ; chaque entrée grisée meurt avec
   la première page de sa discipline. **Dans `/ressources/`, un dossier par discipline** (auteur, 03/10/2026) : le bloc
   `enseigner` déclare `disciplines` ; les pages déclarent `ressource.discipline` et `ressource.theme` ; la carte SES ouvre
   `/enseignants/` (adresse des courriels ; `/enseignants/ses/` y renvoie), une discipline sans page s'affiche grisée
   (`layouts/partials/ressource-discipline.html`). Navigation nommée par ce que cherche l'enseignant (« École et
   parcours »), jamais par la formule de l'auteur, qui reste le titre. La barre réemploie les classes `dossier-dette*` ;
   elle ne porte aucune date. **Une ancre publiée ne se retire pas** : `#droit-a-l-erreur` reste portée par la barre de
   `/enseignants/` et renvoie à la page fille. Chaque thème a sa méthode et son encart d'exemplaire ; les façades
   enseignants du guichet déclarent `facade: "enseignants"` (pas de bloc « Faire circuler »). L'encart d'un livre à
   thèse dit que l'activité ne met pas cette thèse à l'épreuve. Avant publication : quatre impressions de fiche,
   arrivée par chaque ancre (titre visible sous les éléments collants), 390 px.
8. **Trois thèmes au 02/10/2026** : Dette publique (`/enseignants/`), École et parcours, Environnement
   (`/enseignants/environnement/`, `scripts/generer_empreinte_carbone.py`, Insee Première annuelle de mi-octobre).
   **Une série révisée ne se cite que depuis le fichier de sa dernière édition**, jamais depuis un résumé ni depuis
   deux éditions mêlées (l'empreinte 2023 valait 644 Mt dans l'édition 2024, 583 Mt dans celle de 2025). Deux
   conventions de comptabilité ne démontrent ni un déplacement ni l'effet d'une politique : la page l'écrit.

## Exemplaire de consultation sur les ressources (auteur, 2026-10-02)

Décision de l'auteur : toute ressource propose l'exemplaire de consultation du livre qu'elle concerne. Finalités :
volume sur la librairie en ligne par le guichet `/ressources-offertes/`, et crédibilité auprès des publics visés
(presse, enseignement, recherche, responsables publics, associations). **Deux organes, un seul texte de publics**
(`partials/consultation-publics.html`) :

- page qui porte un bloc d'achat : l'exemplaire **dans `appel-livre`**, automatique dès que le livre a une page au
  guichet (`consultation="non"` le retire), sous la forme de l'encadré ci-dessous ;
- **encadré « exemplaire offert en tête »** (auteur, 07/10/2026, modèle : page lycée, puis « à toutes les pages des
  ressources ») : **défaut d'`appel-livre`** sur toute page française dont le livre a une page au guichet —
  l'exemplaire offert en tête, seul bouton plein, l'achat en une ligne discrète ; `offert="non"` rend la mise en
  page d'achat (bandeau de pied) ; « étudiants » n'est pas ajouté aux publics (coût par exemplaire, à expérimenter à part) ;
- page sans bloc d'achat (notions, guides, corpus) : `{{< consultation slug="…" >}}` en fin de page ;
- pages des enseignants : `exemplaire`, avec leur façade (couche pédagogique, points 5 et 7).

Français seulement (exemplaires Amazon.fr). Le lien porte `?src=consultation-<page>` : l'origine des demandes se lit
dans la mesure d'audience. Aucun contrôle d'éligibilité, aucune donnée collectée ; un exemplaire attribué est un coût
du canal, jamais un résultat. Une page de ressource neuve reçoit l'un des deux organes ; `chercheur-independant` n'a
pas de livre lié (exclusion déclarée).

## Module de mise à jour des données (auteur, 2026-10-02)

« À chaque mise à jour d'une donnée que nous utilisons, la mise à jour et la réécriture des pages se déclenchent. »
**Un registre, un script, un workflow** :

- **`data/sources_maj.json`** : une ligne par source (producteur, pages, générateurs, jeu, sorties, fenêtre de parution,
  édition lue). Les générateurs des enseignants y lisent leur édition : **plus aucune année, aucun nom de fichier,
  aucune date de téléchargement en dur** dans un générateur ou une page.
- **`scripts/maj_sources.py`** : `etat` · `detecter` · `integrer` · `essai` · `sorties` · `controle`.
  `integrer` archive la pièce (empreinte dans `SHA256SUMS`), l'inscrit au registre, lance tous les générateurs
  concernés en `--check` puis en écriture ; un seul refus remet registre, empreintes et pièces dans leur état d'avant.
  `essai` est le témoin positif : chaque détecteur doit retrouver à la source l'édition déjà archivée.
- **`.github/workflows/maj-sources.yml`** : chaque jour, `integrer` ; chaque lundi, `essai` ; portes bloquantes
  (`check-all --ci`, build), commit des sorties **listées par le registre**, déploiement, un seul ticket ouvert en cas
  d'échec.

**Pour qu'une page se réécrive seule, sa prose ne contient que des jetons** : nombres, années, libellés d'édition,
dates, et jusqu'au nombre de cohortes en toutes lettres. Une phrase qui porte un chiffre saisi bloque la mise à jour,
ou pire, ment après elle. Quand une garde refuse une édition, c'est une phrase à réécrire, pas une garde à desserrer.

Ajouter une source en fichier : une ligne au registre, un détecteur dans `maj_sources.py`, son cas dans `essai`.
Une donnée citée ne vient jamais d'un résumé : le détecteur valide le **contenu** de la pièce (titre du tableau,
feuille attendue), jamais un code HTTP — la page d'une édition absente peut répondre 200.

Hors du module à ce jour, déclaré : les sources à API du dossier dette gardent leurs workflows `dette-*.yml` (elles
figurent au registre pour le tableau d'état) ; `generer_figures_qui_paie.py` se met à jour à la main.
**Mode « veille »** (page lycée, 07/10/2026) : quand l'extrait d'une page se calcule hors dépôt, ses sources sont au
registre en mode `veille` — détection validée par le contenu, un ticket par édition nouvelle (`maj_sources.py veille`),
témoin dans `essai`, intégration humaine puis « lu » porté au registre.

**Vérifier souvent, publier quand l'information change, contrôler à proportion du changement (auteur, 30/11/2026).**
Une vérification sans fait nouveau ne republie rien et ne change aucune date de page ; une source officielle incomplète
(compte rendu publié par morceaux, édition partielle) n'avance pas l'état affiché ; un fait nouveau confirmé se publie
seul, sans mobiliser l'auteur. Vaut pour les données comme pour toute procédure suivie (législative, réglementaire,
administrative). Pour le contrôle : automatiser ce qui est répétitif, mutualiser ce qui est identique (un composant
commun se relit une fois, son intégration se vérifie page par page), approfondir ce qui est nouveau, vérifier ce qui est
publié ; l'intensité d'un contrôle n'est pas sa qualité. Pièce : `D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\_ARCHIVE\relectures-ciblees-2911\PIECES_RECUES\Controle_recu_2026-11-30.txt`
(SHA-256 `7936e849…92b2`). Mise en œuvre pour la veille du projet de loi de finances : faite le 30/11 (`0b87b59c`) ;
une séance lue sans fait nouveau ne s'inscrit qu'au registre technique (`plf_veille.json`), sans régénération ni
déploiement. Suivi jusqu'à la promulgation : commande `/suivi-plf-2027` de `D:\PRO`.

## Dates des pages — une source, trois canaux (arbitrages PRO-20261016-174136 et PRO-20261016-195302)

Dossier : `D:\PRO\06_PROMOTION\_ARCHIVE\GEO_FRAICHEUR_2026-10-16\` (état des lieux, deux contre-expertises, relevé J0).
**On ne fabrique aucune fraîcheur ; on rend exacte la chaîne qui date l'information.** Une date exacte aide les moteurs
à prendre une mise à jour en compte ; elle ne fait pas citer davantage (aucune source primaire ne le montre).

- **Source unique** : `partials/page-date.html` = la plus récente des modifications DE FOND : `lastmod`, relevé de
  chaque jeu déclaré (`donnees:` ou `date_suit:`, via `jeu-date.html`), date de la page dans `data/dates_affichage.json`.
  Le journal n'est pas une source de date : chaque entrée doit tomber un jour de modification de fond, sinon le build
  s'arrête. La lisent le sitemap, le balisage de page (`schema-page-ressource.html` : `Article` pour
  une page qui démontre, `WebPage` pour une notion ou un usage, auteur par `@id`, `isBasedOn` → `#dataset`) et la
  ligne visible sous le chapô (`page-date-visible.html` : « Page mise à jour le … » ou « Page publiée le … »).
- **Toute page qui affiche un jeu daté le déclare** dans `donnees:` (page de données, modèle complet) ou `date_suit:`
  (date seule) : `check-dates-jeux.py`, bloquant.
- **Texte affiché modifié sans nouvelle donnée** (correction d'un compte, d'un rang, d'un libellé produit par un
  générateur) : avant le commit, `python scripts/dates-affichage.py --ecrire` (FOND : chiffre, rang, période, sens ;
  date au grain de la page les seules pages affichant une clé modifiée) ou `--forme` (orthographe, tournure sans
  changement de sens ; consigné, sans date). La typographie (insécables, apostrophes, guillemets) est ignorée d'office.
  `check-all` refuse un écart non classé. Le Dataset garde la date de son relevé.
- **`releve_le` ne bouge qu'avec une DONNÉE** (17/10/2026) : tout générateur qui date son relevé du jour passe par
  `scripts/releve_jeu.py` (données = jeu hors dates, licence, blocs `affichage*`, `meta.definitions`, nombres à 12
  chiffres significatifs, car le bruit de calcul entre machines n'est pas une donnée). Neuf générateurs l'appellent ; les
  autres lisent leur date dans la source ; collectivités garde son critère (grandeurs publiées). `dates-affichage.py`
  refuse un relevé avancé à données identiques (bloquant, témoin 3).
- **Journal** (`journal: [{date, texte}]`) : écrit à la main, seulement pour une révision qui change la lecture
  (correction d'une valeur publiée, conclusion modifiée) ; jamais tiré des commits. **Registre interne, JAMAIS affiché**
  (auteur, 07/11/2026 : « cela n'intéresse pas le lecteur, c'est une information pour nous ») : ni section « Révisions »,
  ni lien depuis la date, ni phrase qui y renvoie. `page-date.html` continue d'exiger qu'une entrée tombe un jour de fond.
  **Une entrée que seule une date volatile valide** (relevé d'un jeu, `lastmod`, date du registre) est recopiée dans
  « historique » de `data/dates_affichage.json` par `dates-affichage.py`, à chaque passage de `check-all` en local : sans
  cela, l'avancée suivante de cette date arrête le build chez le robot des données (workflow dette en échec les 03 et
  09/12/2026 ; 72 pages exposées, épinglées le 10/12). Le registre modifié se committe avec la page.
- **Période près du chiffre** : tout bloc citable chiffré (chapô, résultat en une phrase, réponse de FAQ) porte une
  période ; le bandeau des données dit « Données mises à jour le » (`releve_le` ne bouge que si une donnée change),
  jamais « Relevé du » ni « Mise à jour ».
- **Page juridique** : `textes_lus: <jeu>` affiche les dates de lecture sur Légifrance si le jeu les enregistre
  (`lu_le`) ; sans elles, rien plutôt qu'une date inventée.
- **Contrôle du site construit** : `check-dates-build.py` (bloquant dans `hugo.yml`) : sitemap = `dateModified` = ligne
  visible, et période des blocs citables. **IndexNow** ne soumet que les URL dont le `lastmod` a changé
  (`scripts/indexnow_urls.py`). **Registre de péremption** : jeux sans automatisme en mode `manuel` de
  `data/sources_maj.json` (`nature`, `revoir_avant`, `verifie_le` si la source a été consultée sans changement : lève
  le retard sans toucher aux dates publiques), retard signalé par `maj_sources.py controle` et, chaque jour, par un
  ticket unique de `maj-sources.yml`.
- Écriture d'un script qui génère du code : ⚠ un `\b` ou un `\n` passé dans une chaîne Python devient un caractère de
  contrôle (incident du 16/10/2026, une expression qui signalait tout, témoin compris) ; éditer le fichier directement.
- **Un contrôle du site construit s'essaie sur le build de la CI** : `hugo --minify` retire les guillemets des
  attributs (`<p class=page-header__date>`). Essayé sur un build non minifié, `check-dates-build.py` a arrêté le
  déploiement du 16/10/2026 (0 page trouvée) ; ses motifs acceptent depuis les deux formes.

## Règle de surface — « la présence vient du dépôt » (actée 2026-08-11)

Défaut récurrent, six occurrences en deux jours, toujours la même forme : **une donnée
existe quelque part et la surface qui la consomme ne la reçoit pas — sans erreur, sans
warning, sans trace.** Un livre publié absent du mur `/a-propos/` ; `pages` manquant sur
une fiche, donc pas de pagination sur deux pages ; `subtitle` manquant, donc pas de hook ;
deux QID Wikidata connus de `works.yaml` mais jamais déclarés en fiche, donc pas de
`sameAs` ; un compteur de corpus périmé ; une page traduite qui ne le disait pas. Aucune
n'a été trouvée par l'appareil : toutes par l'auteur, en regardant le site.

Trois règles en découlent, à appliquer à **toute** surface qui agrège ou reflète du contenu :

1. **La présence vient du dépôt, l'éditorial du front matter.** Un gabarit n'énumère
   jamais à la main ce que `content/` sait déjà. Le front matter ne porte que ce qui ne
   se déduit pas (une ligne éditoriale, une étiquette), en **table de surcharges indexée
   par slug**, avec repli. Toute valeur dérivable (pagination, titre, URL, couverture,
   traduction) se **dérive** — la recopier, c'est programmer sa dérive.
2. **Une exclusion peut être légitime ; le silence, jamais.** Quand une liste manuelle se
   justifie (ex. `$order` de `/ressources-offertes/`, où l'on retire un livre sans stock),
   elle porte un `warnf` sur ce qu'elle omet. Idem pour un champ éditorial absent : la
   tuile s'affiche **et** le build avertit — ne jamais faire disparaître l'objet.
3. **Le registre est la source, la fiche doit le refléter.** `scripts/check-fiches-registre.py`
   compare fiches et `data/works.yaml` (QID, pagination, ISBN) et signale « le registre le
   sait, la fiche ne le dit pas ». À lancer avant commit, comme les autres linters.
   Symétrique depuis le 2026-09-02 : `scripts/check-wikidata-registre.py` signale « Wikidata le
   sait, le registre ne le dit pas » — la classe qui a laissé 8 AWP quatre mois sur Wikidata
   sans `sameAs`. Un contrôle qui part du registre ne peut pas la voir ; il faut partir du nœud.

⚠ Un `warnf` **ne survit pas à `hugo --quiet`** (faux négatif observé le 11/08 en testant
la première garde). La CI utilise `hugo --minify` sans `--quiet` : ne pas changer cela.
Et un garde-fou se **teste par mutation réelle puis restauration**, jamais par relecture
du code.

## Figures de données — constantes, et une règle de méthode

La charte graphique complète (couleurs sémantiques, grille, étiquetage, jalons, bandes, cartouche,
contrôles) est une **constante de l'auteur** arrêtée le 2026-09-28 : mémoire
`feedback_langage_graphique_figures`. Elle s'applique aux deux générateurs de ce dépôt
(`update_dette_insee.py`, `generer_figures_qui_paie.py`) sans être rediscutée figure par figure.
Trois points en tiennent lieu de rappel : **deux couleurs de données au maximum** et la même
grandeur toujours de la même couleur ; **toute étiquette centrée sur le point qu'elle désigne** ;
**le libellé d'une bande d'événement se pose sous elle, en deux lignes** — période, puis intitulé.

**Vérification de toute figure créée ou modifiée — skill `controle-figures`** (auteur, 03/11/2026 : « enregistrée et
câblée pour être systématiquement utilisée, rigueur et pas d'erreur ») : valeurs recalculées sur les coordonnées du SVG et
contre la source ; **les libellés ne se mordent pas** et chacun désigne sans équivoque son point (filet sinon) ; toutes
les versions (téléphone, langues) ; deux contrôleurs indépendants jusqu'à zéro défaut nouveau ; correction dans le
générateur. Verrou : `scripts/check-figures.py`, bloquant dans `check-all --ci` (chevauchements, marque recouverte,
cadre, filets, signe seul en bord de ligne ; chasses réelles des polices, `--temoin`). Coupure des lignes : un seul
organe, `pied_figure.coupe` (cinq copies locales retirées le 03/11/2026).

**Perfection graphique : critère de validation, au même titre que l'exactitude (auteur, 14/12/2026).** « Aucune
illustration, carte conceptuelle ou figure ne doit être publiée sans contrôle de ses intersections, de ses espacements, de
son équilibre visuel et de sa lisibilité aux différentes résolutions. » Ce qui en découle :
- **Chaque famille de figures a son verrou, et l'on sait ce qu'il ne voit pas.** `check-figures.py` ne lit que
  `static/img`. Les constellations (`og_escales.py` : figure de page, carte, vignettes) et les figures des pages de texte
  (`og_ressources_figures.py`) ont le leur dans leur générateur (`Dessin.defauts`), qui refuse d'écrire : texte contre
  texte, nœud ou bord ; arc à moins de 8 unités d'un texte (constellations) ; **arc qui frôle un nœud qui n'est pas le
  sien** (11 unités au moins) ; **branches d'un même nœud confondues** (7 unités au moins à 36 de son centre) ;
  **blocs de libellés d'une colonne serrés** (moins de 0,35 corps entre deux blocs : on ne voit plus où finit un
  libellé) ; **texte à moins de 12 unités d'un bord latéral de l'image** (`MARGE_CADRE` : un mot plus large que sa
  colonne venait toucher le bord ; il se coupe désormais à son propre trait d'union, « Proto- / cuneiform », et un
  libellé centré d'extrémité se rentre de quelques unités, `dans_cadre`). La figure de page au téléphone prend 340 ou
  380 de haut si rien ne tient en 300 (« Pouvoir »). Exceptions déclarées, nominatives, bornées au meilleur écart
  tenable et motivées, annoncées à chaque passage : `TOLERANCES_AIR` (vignettes d'index au téléphone, format fixe, de
  « Pouvoir », 0,10 corps, et de « L'écriture » en anglais, 0,15). Témoins : `--temoin` des deux générateurs, exécutés à
  chaque commit par la porte des outils (crochet pre-commit, `porte_outils.py`).
- **Fond blanc opaque aussi pour les figures en ligne** (règle du 11/11/2026, direction « Constellation » : « fond blanc
  pur ») : la constellation dans la page était transparente, et les traits du motif de fond (`background-anthropie`,
  au-delà de 768 px) croisaient ses nœuds ; `svg_page` pose désormais le rectangle blanc.
- **Une exclusion dans un contrôle se limite à l'objet propre.** Le contrôle d'origine écartait tous les nœuds pour ne pas
  compter celui où l'arc aboutit : il ne pouvait pas voir un arc traverser le nœud d'un autre. Cas fondateur : sur
  « L'écriture », l'arc du Sūtra du Diamant traversait le nœud de Platon ; la mesure du 14/12/2026 en a trouvé la classe
  sur 38 figures de constellation sur 65 (arc qui frôle ou traverse un nœud étranger) et 63 (branches parties confondues).
- **Recette visuelle avant/après aux mêmes dimensions**, ordinateur, tablette et téléphone, contre le dernier commit ; une
  coupure de libellé ou une allure de courbe dégradée est une régression : la comparaison des lignes de libellés avant et
  après en donne la liste exhaustive. Méthode : skill `controle-figures`, § 2, point 9.

**Texte d'une figure : taille et encre (11/11/2026).** Aucun texte ne s'affiche sous 12 px à la plus petite largeur où sa
version est servie : **11 px au moins dans une figure détaillée** (720 de large, affichée à 786 px au plus étroit, dans
le bloc « dette en chiffres » à 900 px d'écran), **13 px dans une figure téléphone** (300 de large, 277 px au plus étroit, à 320 px d'écran) ;
mesure sur les 52 pages servies. **Le texte gris prend l'encre atténuée `pied_figure.ENCRE_ATTENUEE`** (`#6f6c66`,
5,23:1 sur blanc) ; une marque grise (barre, point, filet, graduation) garde son gris, qui n'a besoin que de 3:1. Les
deux valeurs vivent dans `scripts/pied_figure.py` (`ENCRE_ATTENUEE`, `POLICE_MIN`, `POLICE_M_MIN`) : un générateur les
importe, il ne les recopie pas. Verrou : `check-figures.py`, règles R6 (taille affichée) et R7 (contraste du texte avec
son fond), témoin compris.

**Texte d'une série orange : orange foncé (auteur, 11/11/2026 : « Je valide l'orange foncé pour le texte »).** L'orange
de la charte `#eb6834` (3,20:1 sur blanc) reste la couleur des **marques** ; tout **texte** écrit dans la couleur d'une
série orange, vive ou atténuée (`#b8703f`), prend `pied_figure.ORANGE_TEXTE` (`#b8420f`, 5,49:1), quelles que soient sa
taille et sa graisse. Un générateur n'écrit pas la teinte : il appelle `pied_figure.encre_texte(couleur)` là où un
texte reçoit la couleur de sa série (orange → orange foncé, gris des marques → encre atténuée, le reste inchangé).
Teinte passée à `validate_palette.js` avec le bleu de la charte. Un second orange de texte pour les repères anciens ne
se distinguerait pas du premier : leur distinction reste portée par les marques et par la graisse.

**Texte posé sur une marque : encre foncée sur l'orange et le gris (auteur, 11/11/2026 : « Je valide l'encre foncée sur
les marques orange et grises »).** Le blanc ne fait que 3,2:1 sur l'orange et 3,3 à 3,6:1 sur les gris de marque ; il
reste sur le bleu (8,1:1). Un générateur demande la couleur à `pied_figure.encre_sur(couleur_de_la_marque)` : blanc si
le blanc y fait 4,5:1, sinon l'encre `#0A0A0E` (6,2:1 sur l'orange, 5,5:1 sur le gris ; `#26262f` n'y ferait que
4,2:1). R7 n'a plus aucune exception de charte.

**Bande de période sur une série annuelle (arbitrage du 11/11/2026, délégué par l'auteur « au mieux de la
lisibilité »).** La bande couvre exactement les points des années qu'elle nomme : d'une demi-année avant le premier à
une demi-année après le dernier (`X(2013.5)` à `X(2017.5)` pour « 2014-2017 »). Bornée à la fin de la dernière année,
elle s'arrêtait sur le point de l'année suivante, et deux contrôleurs indépendants l'ont lue « 2014-2018 ». Même borne
dans la version téléphone et dans la carte de partage. Les bandes de crise du dossier dette (`CRISES`,
`update_dette_insee.py`), bornées à la main et validées sur maquettes le 28/09/2026, portent leur période dans leur
libellé et ne sont pas concernées.

⚠ **Une teinte nouvelle passe `validate_palette.js` avant d'être appliquée.** Le bleu marine du site
(`#1B2A4E`) y échoue comme couleur de données : chroma trop faible, il lit gris. C'est ainsi que le
bleu profond `#184f95` a été retenu — sur mesure, non par goût.

### Version servie et agrandissement d'une figure (11/11/2026)

- **Point de bascule unique : 899 px, à l'écran.** Une figure de données qui a sa version téléphone s'écrit
  `<source media="screen and (max-width: 899px)" srcset="/img/X-m.svg" …>` (le shortcode `figure-svg` le fait seul) : la
  version téléphone est servie jusqu'à 899 px, plafonnée à 460 px de large de 601 à 899 px (`_components.scss`) ; la
  version détaillée à partir de 900 px, et à l'impression. Les plafonds de largeur sont des règles `screen` : sans ce
  mot, une page imprimée (794 px de large) recevait la version détaillée plafonnée à 460 px, soit 4,8 pt. À 600 px, la version détaillée, dessinée pour 720 px, était
  servie plus petite que son dessin de 601 à 860 px : sur les 139 figures de 52 pages, textes de 6 à 8 px.
- **La couche d'agrandissement donne la largeur de l'écran** (`static/js/figure-zoom.js`, `.figure-zoom`) : jamais moins
  que dans la page, au plus le double de la largeur de dessin ; trop haute, la figure défile dans la couche. Bornée
  par la hauteur, une figure téléphone tombait à 188 px de large. La couche est une boîte modale : la tabulation y
  reste sur « Fermer » (44 px de haut, collé en haut de la couche), l'aide précède l'image, et le focus revient à la
  figure sans faire défiler la page (`focus({preventScroll: true})`).
- **La largeur de dessin d'un SVG se lit dans son `viewBox` ou dans l'attribut `width` de sa balise**, jamais dans
  `naturalWidth` : ces figures n'ont qu'un `viewBox`, et le navigateur leur prête 150 px de haut.
- Essai sur toutes les pages à figures, sept largeurs, impression et agrandissement :
  `D:\PRO\06_PROMOTION\RECHERCHE_RESSOURCE_UNIVERSITE_2026-11-03\outils_exploratoires\essai_figures_site.py`
  (essai ponctuel, relançable ; `recette.py` contrôle la version téléphone jusqu'à 899 px).

### Avant de corriger une mise en page, MESURER

Le 2026-09-28, trois correctifs CSS successifs ont été livrés et déployés contre un défaut supposé
— un retour à la ligne de la barre du dossier — qui **n'existait pas** : trente secondes dans le
navigateur (`window.innerWidth`, `getComputedStyle(...).gridTemplateAreas`) ont montré une grille à
une seule rangée et un simple désalignement optique. **Une propriété calculée vaut mieux que trois
hypothèses.** Quand un symptôme visuel résiste à une correction, la suivante ne s'écrit pas : on
relève d'abord la valeur calculée, ou l'on demande la capture d'inspecteur.

## Conventions de contenu

### Typographie française — règle de site (auteur, 2026-09-20)

**La ponctuation haute et les unités ne se séparent jamais de ce qui précède.** Espace
insécable (`&nbsp;` dans les `.md`) devant `;` `:` `!` `?` `»`, après `«`, et entre un
nombre et son unité (`19&nbsp;€`, `117,5&nbsp;%`). Sans elle, le navigateur rejette le
signe seul en début de ligne : le « € » passe à la ligne suivante sans son montant, sur
le chiffre même que la page met en avant.

**Portée étendue par l'auteur le 2026-09-28 : « les symboles, les chiffres, la ponctuation
doivent être insécables QUEL QUE SOIT LE SUPPORT ».** La règle ne s'arrête donc pas au HTML
produit au build : elle vaut aussi pour ce qu'un script écrit dans la page après coup.

**Application constante, FR et EN (auteur, 2026-11-01 : « ces règles doivent être appliquées de façon constante »).**
`scripts/typo_build.py` passe sur le HTML final, juste après `hugo --minify` dans `hugo.yml`, seul point de déploiement, et
bloque s'il reste un défaut. Il agit sur les seuls nœuds de texte, selon la langue de l'élément (`lang`, héritée) :
insécables, apostrophes, guillemets, et italique des titres. Mesure du 01/11/2026 : 155 pages sur 164 corrigées, parce
que front matter, données, gabarits et générateurs échappaient au linter des sources.
- **Un titre d'œuvre ou de publication** s'ajoute une fois dans `data/titres_oeuvres.json`, jamais page par page ; un
  mot à double sens (Candide, Phèdre) s'écrit en italique à la source ou passe par un motif de contexte. Le titre
  publié fait foi (`variantes` : graphie fautive → graphie publiée). Un titre seul dans un h1 à h4 reste en romain :
  c'est un libellé. Titres d'articles et de working papers : romain, entre guillemets dans une citation.
- **Texte dans l'autre langue** : le baliser `lang="…"` au gabarit, sinon il prend la typographie de la page. Une
  citation française sur une page anglaise prend les guillemets anglais ; ses mots ne changent pas.
- **Local** : `python scripts/typo_build.py <build>` (`--controle`, `--temoin`) ; le témoin est dans `check-all`.
- **Hors champ, déclaré** : `<title>` et meta, flux RSS, images SVG et PNG, mots étrangers en italique, ponctuation
  d'une citation anglaise non balisée sur une page française. `check-relecture.py` ignore la typographie : elle ne
  demande aucune relecture.
- **Les organes ci-dessous restent** : les sources servent aussi les flux, le mode local et le texte injecté après
  chargement, que le traitement du build ne voit pas.

**TROIS** organes, un seul énoncé — et c'est le troisième qui manquait :

- **Le corps des pages** est écrit avec des `&nbsp;` dans la source, et contrôlé par
  `scripts/check-typo-fr.py` — **bloquant** dans `check-all.py --ci`, donc au déploiement.
  `--corriger` applique ; un chemin en argument ne traite que ce fichier.
- **Les gabarits** passent leurs libellés par `partials/fr-typo.html`, qui pose les fines
  insécables, traite les guillemets et les unités, et termine par `safeHTML`.
- **Le texte injecté par un script**, que les deux premiers ne voient pas : `static/js/french-typography.js`
  porte depuis le 28/09 la règle **nombre ↔ unité** et **nombre ↔ milliers**, qui n'existait que
  dans les deux autres. ⚠ Ce script ne passe qu'**une fois, au chargement** : un contenu réécrit
  ensuite (compteur, valeur rafraîchie) doit poser ses insécables **lui-même, à la source**.

**Incident fondateur (auteur, 28/09, sur Android)** : le compteur de dette écrivait
`fmt.format(x) + " €"` — une espace **ordinaire**. Le « € » partait seul à la ligne, sans son
montant, sur le chiffre le plus visible du site. Deux organes portaient la règle, le troisième
l'ignorait, et aucun contrôle ne regardait de ce côté. Le séparateur de milliers rendu par
`Intl.NumberFormat` varie en outre selon la plateforme : il est désormais normalisé en ` `.

⚠ **Rendre un champ de front matter avec `{{ . }}` échappe ses `&nbsp;` en `&amp;nbsp;`** —
l'entité s'affiche alors en toutes lettres au lecteur. Tout sous-titre ou description venant
du front matter passe par `fr-typo.html`. Défaut mesuré le 2026-09-20 sur dix pages, dont
l'accueil ; il restait encore `layouts/livres/single.html` (bloc « autres livres ») au moment
de l'écriture.

La règle précédente tenait en une ligne et n'était outillée nulle part : **426 fautes**
s'étaient accumulées dans 23 fichiers sans que rien ne le signale. Une règle de forme non
contrôlée dérive, parce que la faute est invisible à la relecture et ne se voit qu'à la
coupure de ligne, chez le lecteur.
- `unsafe = true` dans le renderer Goldmark : HTML inline autorisé dans le markdown.
- Tout nouveau working paper doit fournir `doi_zenodo` + `url_zenodo` + `pdf_url` (Zenodo community `anthropie-working-papers`) et un pendant `.en.md` avec `translation` croisé.
