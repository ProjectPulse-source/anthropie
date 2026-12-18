# Project Status — stephane-lalut.com

## 2026-12-18 (suite) — Chantier « fond blanc » clos et archivé ; la surface entre dans la construction des pages

- Demande de l'auteur : « Archive le dossier des maquettes du fond blanc, on range proprement et on appliquera le template
  en plus des autres consignes de construction sur les prochaines pages ». Dossier déplacé dans
  `D:\PRO\06_PROMOTION\_ARCHIVE\MAQUETTES_ACCUEIL_FOND_BLANC_2026-12-17\` (422 fichiers, hors git ; « Où est quoi » en
  tête de son `00_LISEZMOI.md`) ; les 12 renvois du dépôt suivent (commentaires SCSS et de gabarit, CLAUDE.md, ce journal,
  `recette_feuilles.py`).
- Outil de maquettes promu dans le dépôt : `scripts/maquettes_page.py` (réunit `construire.py` et `construire_page.py`
  du chantier ; sortie en argument) ; essai sur la série AWP : six maquettes identiques à l'octet à celles de l'ancien
  outil, garde du marqueur vue refuser une mauvaise page.
- Règle : « Toute page neuve se construit avec sa surface » (CLAUDE.md, section « Surface ») ; étape « feuilles blanches »
  dans le gabarit de fiche de conception ; recette dans les contrôles du skill `ressource-site` ; renvoi dans le CLAUDE.md
  de `D:\PRO`. Rien de servi ne change (commentaires seuls : feuille de style et pages construites identiques).

## 2026-12-18 (suite) — Offre culturelle : une feuille blanche par objet (maquette A)

- Demande de l'auteur : « le même fond blanc aux pages de l'offre culturelle ». Deux maquettes (A, une feuille par objet ;
  B, une feuille sous tout ce qui suit le bandeau), sur l'Académie de Caen (compteur) et le magasin de démonstration
  (bandeau du magasin, invitation à partager). A appliquée : la règle des pages pays passe de `.oc--pays` à `.oc` et
  s'étend au compteur (filet bleu gardé en haut), à l'invitation, aux maillons de la chaîne, à « Pour aller plus loin »
  et « Bon à savoir » (titre compris). Bandeau bleu nuit, bandeau du magasin, aide bleu clair, état de l'offre et mention
  de l'auteur gardent leur forme.
- Mesures : 36 pages (dont /liseuse/ et /offre-lecteurs/, à adresse propre, que la recette lit dans `url:`) ; recette
  `page=offre-culturelle` 320-1 600 px : 0 défaut (288 mesures) ; témoin servi : 1 940 défauts, 36 pages sur 36. Pages
  pays, ressources offertes et Livres restent à 0 ; `check-all --ci` et contrôles du build à 0. Toutes les familles de
  pages du site ont désormais leur surface.

## 2026-12-18 (suite) — « Lire en français » : une feuille blanche par objet (maquette A)

- Demande de l'auteur : « le même fond blanc aux pages Lire en français ». Deux maquettes (A, une feuille par objet ; B,
  une feuille sous tout ce qui suit le bandeau), A appliquée en fin de `_offre-culturelle.scss`, sous `.oc--pays` :
  chacune des deux étapes et chacune des six cartes est une feuille (bordure rendue transparente, arrondi retiré, écart
  de 20 px, 16 au téléphone) ; bandeau bleu nuit et mention de l'auteur sur le fond.
- Mesures : 15 pages pays ; aucune des 35 pages de l'offre culturelle ne porte `.oc--pays` (elles partagent les classes
  `oc-*` et ne changent pas) ; recette `page=lire-en-francais` 320-1 600 px : 0 défaut ; témoin servi : 480 défauts,
  15 pages sur 15. Ressources offertes et Livres restent à 0 ; `check-all --ci` et contrôles du build à 0.

## 2026-12-18 (suite) — Ressources offertes : une feuille blanche par objet (maquette A)

- Demande de l'auteur : « le même fond blanc aux ressources offertes ». Deux maquettes (A, une feuille par objet ; B, une
  feuille sous l'étagère ou la couverture), A appliquée en fin de `_ressources-offertes.scss` (index et 10 pages).
- Mesures : 11 pages ; seules les pages des ressources offertes changent ; recette `page=ressources-offertes` 320-1 600 px :
  0 défaut ; témoin servi : 116 défauts, 11 pages sur 11. La recette ne compte plus une bordure transparente comme un
  bord (cadre gardé à sa place) ; témoin par mutation : un bord gauche visible reste signalé. Les autres pages de la
  série restent à 0 ; `check-all --ci` et contrôles du build à 0.

## 2026-12-18 (suite) — Working papers : une feuille blanche par section et par objet (maquette A)

- Demande de l'auteur : « le même fond blanc aux working papers ». Deux maquettes (A, une feuille par section et par
  objet ; B, une feuille pour toute la colonne), A appliquée : `awp/single.html` passe son texte par
  `feuilles-sections.html` ; résumé, abstract, informations, citation, papiers liés (lignes), presse, FAQ en feuilles.
- Mesures : 18 pages (9 FR, 9 EN), 3 à 10 sections ; structure validée, texte identique, 0 autre fichier construit modifié
  (BibTeX, RIS, EndNote compris) ; position, largeur, taille et interligne de chaque texte, lien, bouton et image
  identiques avant/après (390, 1 024, 1 440 px) ; recette `page=working-papers` 320-1 600 px : 0 défaut ; témoin servi :
  392 défauts, 18 pages sur 18 ; `check-all --ci` et contrôles du build à 0. La maquette avait perdu la marge haute de
  deux blocs (spécificité d'un `:is()`) : sélecteurs séparés, 22 px mesurés.

## 2026-12-18 (suite) — Fiches des publications : renvois vers le catalogue ; flux principal vers l'article

- Demande de l'auteur : « le même fond blanc aux fiches des publications ». Constat : les 21 fiches sont vides (titre et
  bouton « Transmettre »), noindex, hors sitemap, sans lien interne ; seul le flux principal (`/index.xml`, gabarit
  embarqué de Hugo) y menait, sans description. Décision de l'auteur : « fais les deux, le flux et les renvois ».
- `layouts/home.rss.xml` : dérivé du gabarit embarqué ; une publication renvoie à l'article chez la revue (titre + revue,
  chapô) ; guid inchangé (pas de faux éléments nouveaux chez les abonnés). Mesure : en-tête identique, 36 éléments,
  exactement les 21 publications changées ; flux anglais et flux des publications inchangés.
- `layouts/publications/single.html` : chaque fiche est un renvoi vers `/publications/#<slug>` (canonique, noindex,
  rafraîchissement, lien). Mesure : 42 arrivées sur 42 (21 fiches, 390 et 1 440 px) sur l'entrée visible ; aucun autre
  fichier construit modifié ; `audit-liens-build` 0 ancre cassée ; `check-all --ci` et contrôles du build à 0.

## 2026-12-18 (suite) — Fiches des livres : une feuille blanche par section (maquette A)

- Demande de l'auteur : « le même fond blanc aux fiches des livres ». Deux maquettes (A, une feuille par section ; B, une
  feuille pour toute la présentation), A appliquée : `livres/single.html` passe son contenu par `feuilles-sections.html` ;
  ouverture (voix), questions fréquentes et cartes en feuilles ; l'extrait devient une citation à filet dans sa section ;
  appel d'achat et marge d'achat inchangés. `--feuille-deb` déplacé dans `_variables.scss`, règles `.feuille-section`
  rendues communes (ressources et fiches).
- Mesures : 7 fiches (6 FR, 1 EN), 4 à 6 sections ; structure validée, texte identique, 0 autre page modifiée ; mise en
  page comparée avant/après (390, 1 024, 1 440 px) : seul le cadre de la voix change (feuille élargie, texte en place) ;
  recette `page=fiches-livres` 320-1 600 px : 0 défaut (elle avait trouvé le filet bleu des cartes, corrigé par
  spécificité) ; témoin sur le site servi : 520 défauts, 7 fiches sur 7.

## 2026-12-18 (suite) — Pages de ressources : une feuille blanche par section (maquette A du dossier dette)

- Décision de l'auteur : « une feuille par section pour les dossiers », maquette `dette_fr_a.html`, « à toutes les pages
  de ressources ». Organe `layouts/partials/feuilles-sections.html`, appelé par `_default/list.html` sur toute page à
  grille : chaque section de premier niveau (d'un `##` au suivant) dans `div.feuille-section` ; profondeur comptée sur
  les conteneurs (le titre de la synthèse, écrit dans `div.retenir`, n'ouvre rien) ; synthèse, encart du livre,
  exemplaire et « Réutiliser » ferment la section et ont leur feuille. Styles en fin de `_grille-donnees.scss` : la
  feuille déborde vers l'extérieur (24 px, 12 au téléphone), rien ne rétrécit ; la figure de la boucle s'arrête aux
  bords de sa feuille au téléphone. `_layout.scss` (plafond de texte aussi dans une section) et `_enseignants.scss`
  (impression d'une fiche dans une section) suivent.
- Mesures : 80 pages à grille (FR et EN), 74 avec sections ; structure validée (aucune section imbriquée ni hors de la
  grille, aucun titre de premier niveau hors section, texte de la grille identique à l'octet près des espaces) ; 0 page
  hors grille modifiée ; mise en page comparée élément par élément avant et après à 390, 1 024 et 1 440 px : aucun texte
  ni figure changé en largeur, taille ou interligne (seule la hauteur des titres qui ouvrent une feuille change) ;
  impression des trois fiches élève de `/enseignants/` identique. Recette `recette_feuilles.py page=pages-ressources`
  (liste lue dans `content/`, cadres défilants exclus du débord, règle « aucun titre de section hors feuille ») : 80 pages
  × 7 largeurs de 320 à 1 600 px, 0 défaut ; témoin sur le site servi avant publication, 390 px : 634 défauts, 78 pages
  sur 80 (les deux autres sont sans section) ; témoin par mutation (figure poussée de 8 px hors de sa feuille : signalée).
  `check-all --ci` à 0, contrôles du build (rendu, relecture, balisage, dates) à 0.
- Sans section : glossaire (une feuille par entrée) et pages de thème des enseignants (en fiches, aucun `##` de premier niveau).

## 2026-12-18 (suite) — `/glossaire/` : une feuille blanche par entrée (maquette A)

- Demande de l'auteur : « le même fond blanc » pour la page Glossaire. Deux maquettes (A, une feuille par entrée ; B, une
  feuille pour toutes les entrées, filets entre elles), A appliquée : même grammaire que À propos, Ressources, Série AWP et
  Anthropie, et la carte du vocabulaire mène par ancre à une entrée bornée. `_components.scss`, `.glossaire-entry`. FR et EN.
- La carte du vocabulaire garde son fond : c'est une figure, ses cartes sont déjà blanches (même choix que la colonne
  « Recherche » de l'accueil).
- Recette (`06_PROMOTION\_ARCHIVE\MAQUETTES_ACCUEIL_FOND_BLANC_2026-12-17\outils\recette.py page=glossaire`) : 22 feuilles, 320 à
  1 600 px, FR et EN, 0 défaut ; témoin sur le site servi avant publication : 352 défauts ; les huit autres pages de la série
  à 0 ; `check-all --ci` à 0.

## 2026-12-18 (suite) — `/contact/` : le formulaire sur une feuille blanche ; espacements du formulaire réguliers

- Demande de l'auteur : « le même fond blanc » pour la page Contact. Une seule transposition (un seul objet) : le formulaire
  sur la surface des escales, la phrase d'introduction sur le fond (`_components.scss`, `.contact-form`). FR et EN.
- Défaut antérieur trouvé et corrigé : les lignes vides à l'intérieur du `<form>` (contenu FR et EN) faisaient envelopper par
  Markdown une partie des champs dans des `<p>` ; « E-mail » collait au champ du dessus, « Message » flottait. Lignes vides
  retirées, aucun mot changé ; le formulaire ne contient plus de `<p>`.
- Puis, sur la remarque de l'auteur (« la partie blanche sur le formulaire contact et pas sur la page entière ») : le voile
  blanc du fond (`body::before`, `_anthropie-bg.scss`, dégradé radial à 78 %) couvrait tout l'écran de cette page courte ; le
  fond y valait 254 contre 255 pour la feuille. Voile retiré sur la seule page Contact (`body:has(.contact-form)::before`) :
  fond crème (250, 250, 246) avec ses motifs, formulaire seul en blanc. Les autres pages gardent leur voile.
- Recette 320 à 1 600 px, FR et EN : 0 défaut (contrôle « pas de voile » ajouté) ; sept autres pages sans régression ; témoin
  sur le site servi : 26 défauts avant publication. `check-all --ci` à 0.

## 2026-12-18 (suite) — `/quest-ce-que-lanthropie/` : une feuille blanche par section (maquette A)

- Demande de l'auteur : « le même fond blanc » pour la page Anthropie. Deux maquettes (A, une feuille par section ; B, une
  feuille de lecture pour tout l'article) ; A appliquée : chaque rang (`dz-rang`), chaque objection et la figure de la boucle
  sur la surface des escales ; titre et définition sur le fond ; 24 px entre les feuilles. Au téléphone et sur tablette, la
  figure en pleine largeur s'arrête aux bords de sa feuille (elle en débordait). `_anthropie-editoriale.scss` (page seule ;
  la règle commune de la figure, employée aussi par /boucle-anthropique/, n'est pas touchée). Aucun texte modifié. FR et EN.
- Recette 320 à 1 600 px, FR et EN : 0 défaut ; six autres pages sans régression ; témoin sur le site servi avant
  publication. `check-all --ci` à 0.

## 2026-12-18 (suite) — `/serie-awp/` : une feuille blanche par working paper (maquette A, choix de l'auteur)

- Demande de l'auteur : « le même fond blanc » pour la page Série AWP. Deux maquettes (A, une feuille par working paper ; B, une
  feuille par étape de l'arc, recommandée) ; l'auteur retient A. Chaque papier sur sa feuille, l'en-tête de chaque étape reste
  sur le fond. `_serie-awp.scss`. FR et EN.
- Recette 320 à 1 600 px, FR et EN : 0 défaut (9 feuilles) ; ressources, À propos, livres, accueil, publications sans
  régression ; témoin sur le site servi avant publication. `check-all --ci` à 0.

## 2026-12-18 (suite) — `/ressources/` : feuilles blanches (maquette A, tout blanc)

- Demande de l'auteur : « le même fond blanc » pour la page Ressources. Deux maquettes (A, tout blanc ; B, feuilles avec la
  partie texte bleutée du 01/10 gardée) ; A appliquée, comme À propos : les cartes à vignette (bord bleu, filet et partie
  texte teintée retirés), les trois entrées « Découvrir / Chercher / Réutiliser », les encarts de « Pour enseigner » (les
  disciplines « à venir » gardent leur pointillé). `_ressources-index.scss`, employé par l'index seul ; règle « Présentation
  dans l'index » du `CLAUDE.md` mise à jour. FR et EN.
- Recette 320 à 1 600 px, FR et EN : 0 défaut (fond, ombre, aucun bord gauche, texte non teinté, débordement, chevauchement) ;
  À propos, livres, accueil, publications sans régression ; témoin sur le site servi : 1 552 défauts avant publication.
  `check-all --ci` à 0.

## 2026-12-18 (suite) — À propos : une feuille blanche par objet (maquette A)

- Demande de l'auteur : « le même fond blanc » pour À propos. Deux maquettes (A, une feuille par objet ; B, une feuille par
  section) ; A appliquée, même grammaire que l'accueil, /publications/ et /livres/ : les six textes choisis (fond bleuté et
  filet retirés), les six livres (filet et arrondi retirés), le registre des working papers sur une feuille (filets entre les
  lignes gardés). Au survol, l'ombre se creuse. `_murs-a-propos.scss`, `_home.scss` (blocs employés par À propos seule). FR et EN.
- Recette 320 à 1 600 px, FR et EN : 0 défaut sur les 13 feuilles ; livres, accueil, publications sans régression ; témoin sur
  le site servi : 208 défauts avant publication. `check-all --ci` à 0.

## 2026-12-18 (suite) — `/livres/` : la suite d'un titre à sous-titre, plus petite

- Demande de l'auteur : « le sous-titre A Big History… doit avoir une police plus petite que le titre ANTHROPY ». Partiel
  `inline/livre-porte-titre.html` (une et cartes, FR et EN) : le titre se coupe au « – », la suite passe à la ligne
  (0,55 em à la une, 0,62 em sous 860 px, 0,72 em dans les cartes ; toujours au-dessus du sous-titre de la fiche) ; le tiret
  reste pour les lecteurs d'écran (`.sr-only`). Seuls ANTHROPIE et ANTHROPY sont concernés à cette date.
- Recettes livres, accueil, publications : 0 défaut ; `check-all --ci` à 0.
- Puis la fiche du livre (auteur : « applique la même coupe sur la fiche du livre ») : partiel commun `titre-livre.html`
  (remplace l'inline de `livre-porte.html`), `h1` et rappel du titre de la colonne d'achat, FR et EN ; suite à 0,72 em, au-dessus
  du sous-titre éditorial à toutes les largeurs (à 0,55 em elle passait sous lui de 320 à 1 024 px). Recette des fiches :
  0 défaut de 320 à 1 440 px.

## 2026-12-18 — `/en/books/` : ANTHROPY à la une, obligatoirement un livre en anglais

- Décision de l'auteur : la une de la page anglaise est « obligatoirement un livre en anglais » (ANTHROPY, seul à cette date ;
  ses escales se feront dans une autre session) ; « la mise en page est commune même si le livre à la une est différent ».
  `une:` propre à chaque index (`_index.en.md` : `anthropie-ordre-ici-dette-ailleurs`) ; `livres/list.html` arrête le build si
  la page anglaise n'en déclare pas ou si ce livre n'a pas d'édition anglaise (témoin : `lodyssee-des-idees` → arrêt).
  Règle écrite dans le `CLAUDE.md` du site.
- Preuves de la une à la hauteur de leur contenu : allongée, la dernière faisait une feuille presque vide avec ANTHROPY
  (un seul lien « Online »).
- Recette 320 à 1 600 px, FR et EN : 0 défaut (trois feuilles dans chaque langue, couverture de la une la plus grande) ;
  accueil et publications sans régression. `check-all --ci` à 0. Le constat du 17/12 (« Free to read » vide en anglais) est
  sans objet tant que la une anglaise n'a pas d'escales en anglais.

## 2026-12-17 (nuit, fin, suite) — `/livres/` : la une en trois feuilles blanches

- Demande de l'auteur : « le même fond blanc », « uniquement À la une », puis « fais 3 blocs » : le livre (couverture et
  corps, enveloppe `livre-porte__livre` ajoutée dans `livre-porte.html`), « En revue », « En accès libre » (chaque
  `.livre-preuve` de la une a sa feuille ; la dernière s'allonge pour que les deux colonnes finissent ensemble). Les autres
  livres inchangés. FR et EN.
- Recette 320 à 1 600 px : 0 défaut ; couverture de la une toujours la plus grande (263 px contre 138 sur ordinateur, 150
  contre 111 au téléphone) ; accueil et publications sans régression. `check-all --ci` à 0.
- Constat antérieur, non corrigé (décision de l'auteur attendue) : sur `/en/books/`, la une n'a que « In journals » ; le bloc
  « Free to read » du gabarit reste vide, car `escales-du-livre.html` cherche les escales dans `site.Pages`, donc parmi les
  pages anglaises, où il n'y en a pas.

## 2026-12-17 (nuit, fin) — `/publications/` : une feuille blanche par titre de la une

- Demande de l'auteur : « le même fond blanc » que les enquêtes de l'accueil pour « À la une ». Deux maquettes (A, une feuille
  par publication ; B, une feuille pour toute la une) ; A appliquée, par cohérence avec le choix de l'accueil.
  `_publication-card.scss` : `.pubs-princ`, `.pubs-sec`, `.pubs-rang` sur la surface des escales, intervalles de 20 px (16 au
  téléphone) à la place des filets entre les titres. FR et EN.
- Recette 320 à 1 600 px, FR et EN : 0 défaut (sept feuilles) ; accueil sans régression. `check-all --ci` à 0.

## 2026-12-17 (nuit, suite) — Accueil : une feuille blanche par enquête (maquette A de l'auteur)

- Demande de l'auteur : les trois enquêtes de l'accueil « sous fond blanc comme les textes » des escales, « pour donner un peu
  de structuration ». Deux maquettes sur la vraie page (A, trois feuilles ; B, une feuille), l'auteur a choisi A.
  `_accueil-e.scss` : `.acc-porte` sur la surface des escales (#fff, ombre très douce), marges et ombre gardées au téléphone ;
  la colonne « Recherche » garde son fond bleuté. FR et EN (Public finances, President, Radioactive waste).
- Recette 320 à 1 600 px, FR et EN : 0 défaut (débordement, fond, chevauchement, hauteurs d'une rangée) ; témoin sur le site
  servi : 48 défauts attendus. `check-all --ci` à 0. Dossier : `D:\PRO\06_PROMOTION\_ARCHIVE\MAQUETTES_ACCUEIL_FOND_BLANC_2026-12-17\`.

## 2026-12-17 (nuit) — Data centers : relevé d'octobre 2026 de RTE (21 GW), arrêt silencieux corrigé

- Page FR et EN, figure (quatre relevés, échelle à 25 GW), jeu et CSV ; relevé de mai lu dans la copie archivée.
- `update_data_centers.py` : mois lu dans la phrase ; SDES en maintenance non bloquant ; `dette-monde.yml` ouvre un ticket quand
  une publication change. Flux dette-monde relancé, réussi (run 50156184279, `1b452e50`), ticket 227 fermé.

## 2026-12-17 (suite) — Budget 2027 : les quatre pages décrivent le dernier texte (Assemblée, 16/12)

- Sénat 9/12 (188 contre 123), commission mixte en désaccord, texte considéré comme adopté le 16/12 (49.3), rejeté par le Sénat,
  lecture définitive engagée ; motions le 18/12. Registre, générateur (phase finale), pages FR et EN, fiche par commune, frise,
  figure, cartes de partage. Veille : une frontière de lecture par chambre.
- **Le 18/12 au soir** : étape `an_definitive_adoptee` au registre, frise, régénération (phrases déjà écrites), instantanés.

## 2026-12-17 — Veille du projet de loi de finances : échecs répétés corrigés (`plf-veille.yml`, `veille_plf.py`)

- **Cause** : senat.fr injoignable depuis une partie des machines de GitHub (du 13 au 17/12 : 7 passages sur 8 chez AWS,
  1 sur 8 chez Azure ; jamais depuis le poste). Le témoin en ligne arrêtait alors toute la veille.
- **Correction** : étape « Joindre le Senat » ; Sénat injoignable = Assemblée lue seule, passage réussi, aucun ticket ouvert
  ni fermé ; échec seulement si le Sénat n'est pas lu depuis 36 h ; six passages par jour au lieu de trois.
- **Second défaut, silencieux** : frontière de lecture figée au 27/11 depuis le 30/11 (l'index du Sénat porte deux n° 31) ;
  elle passe au 08/12. Essais ajoutés, chacun vu échouer sans sa correction ; `check-all --ci` à 0.

## 2026-12-15 (suite) — `/livres/` refondue en maquette A « La une » (FR et EN), décisions de l'auteur du 15/12

- *L'Odyssée des idées* à la une (question, thèse, extrait vérifié à déplier, note relevée, six escales en accès libre) ;
  les cinq autres livres sous leur question, question plus visible (demande de l'auteur) ; aucun chiffre de ventes.
- Preuves calculées (`partials/livre-preuves.html`) : revues des fiches de publications qui renvoient au livre, escales
  (`partials/escales-du-livre.html`, forme liste), page en ligne (`en_ligne` dans `commencer` pour *Un président…* et
  *Livresque*, sinon `ressources_livre` ; adresse publiée acceptée). « Prolonger la lecture » mis en commun avec
  `/publications/` (`partials/prolonger-lecture.html`). Groupes corpus / autres ouvrages retirés.
- Contrôles (build de la CI en local) : typo 0, balisage 0, `check-all --ci` 0 (taille de texte vue mordre à 11,5 px,
  corrigée), liens 0 critique sur 228 pages, dates concordantes, `check-replis` OK, recette 320-1 600 px FR et EN OK ;
  `/livresque/methode-et-corpus/` (même gabarit) inchangée.

## 2026-12-15 — `/publications/` refondue en maquette A « La une » (FR et EN), sur « Go pour A » de l'auteur

- **Origine** : pièce `ARBITRAGE_PUBLICATIONS.pdf` (14/12), arbitrée point par point ; trois maquettes HTML sur les données
  réelles, A retenue. Dossier : `D:\PRO\06_PROMOTION\MAQUETTES_PUBLICATIONS_2026-12-15\` (`ARBITRAGE.md`, maquettes, captures).
- **Page** : signature (organe commun `partials/signature-ligne.html`, appelé aussi par `signature-auteur.html`) ; revues en
  toutes lettres au premier écran, chacune filtre le catalogue ; la une (`une:` de `_index.md`, principal + 3 + 3) ;
  « Explorer par sujet » (`data/sujets_publications.yaml`, une passerelle par sujet) ; catalogue filtrable par sujet, genre
  et revue, « Pour aller plus loin » et DOI dans le repli ; « Prolonger la lecture ». Aucun compte affiché.
- **Retirés** : montage F4.2 (`partials/publications-montage.html`), `data/themes_publications.yaml` (thèmes déduits des
  AWP, qui étiquetaient mal Neel & Chavez, Vuillemey, Ridde et laissaient *Alternatives Économiques* sans thème), champ
  `exergue`. Le débordement de « 2,4 Md$ » (768-1 024 px et impression) disparaît avec le bloc.
- **Données** : champ `sujets:` sur les 21 fiches (affectation de la maquette A) ; garde : fiche sans sujet ou sujet inconnu
  = construction arrêtée.
- **Contrôles** (build de la CI en local) : `typo_build` 0, balisage visible 0 (témoin vu), `check-all --ci` 0, liens 0
  critique sur 228 pages, dates concordantes, recette 320-1 600 px FR et EN OK (25 ancres), 0 débordement aux 7 largeurs.
  Hauteur à 1 440 px : 5 285 (6 463 avant) ; onze revues visibles au premier écran (0 avant).

## 2026-12-14 (suite) — Promesses : suites du lot `promesses-d` (titre, citations françaises, couleurs, figures, « Délais », erratum)

- **Origine** : la liste « à arbitrer » du lot, contre-expertisée (`LOTS\promesses-d\EXTERNE\ARBITRAGE_A_ARBITRER.md`) et faite
  le jour même. La règle de l'auteur : « on ne laisse pas traîner le travail derrière nous qui peut être fait maintenant ».
- **Citations françaises dans les pages anglaises** : organe `layouts/partials/jeton-langue.html`, appelé par les 20 shortcodes
  `*-val`. Une valeur citée identique en FR et en EN est balisée `lang="fr"`, et `typo_build.py` lui applique la typographie
  française. Résultat : 110 citations sur quatre pages anglaises. Témoin de `typo_build.py` étendu (langue imbriquée), vu
  mordre.
- **Figures** (organe `scripts/pied_figure.py`) :
  - pied : « · » soudé au mot qui le précède, licence insécable ;
  - ordinaux français en exposant dans le texte des figures (`ordinaux()`), jamais dans `<title>` ni `<desc>` ; `lire()`
    les défait pour le bloc « Réutiliser » ;
  - commentaire de la règle R5 de `check-figures.py` rectifié.
- **« Appliquer »** :
  - couleurs fondées sur le sens : le bleu ne dit plus que « publié », les lois non directes sont en blanc cerné de gris ;
  - gris foncé `#403e3a` ;
  - trait de la moitié sur un liseré blanc ;
  - PNG téléphone à 900 px.
  Deux contrôles de figures : 0 P1, sort écrit (`SUITES_1412\SORT_FIGURES.md`).
- **« Délais »** :
  - titre anglais « Can a campaign promise have an effect within five years? » ;
  - numerus clausus complémentaire défini (arrêté du 26/07/2010) ;
  - 2 535 docteurs juniors de médecine générale affectés sur 2 568 participants, chiffres déclarés par le CNGE (Egora, 16/10)
    et par la Conférence des doyens (APMnews, 04/11), lus par le générateur, garde DJ1 vue mordre.
- **Les quatre pages** : une phrase de résultat visible avant le bloc de confrontation à la recherche, FR et EN. Lien
  « sécurité juridique » de « Neuf promesses » vers la section primauté de la page Europe.
- **Page du livre** : correction datée du 14/12 (chapitre 5 : l'absence d'effet net n'apparaît qu'avec le reste des zones
  d'emploi), ancre `#corrections`.
- **Contrôles** :
  - gardes 27, 14 et 20 ; `check-figures` : 314 SVG, 0 défaut ;
  - deux relecteurs séparés des phrases changées, FR et EN, tout corrigé ;
  - chaîne à 0 sur dix pages avec instantanés de relecture.

## 2026-12-14 — Promesses, seconde passe (lot `promesses-d`) : « Neuf promesses », « Mesurer », « Appliquer », « Délais » refondus et publiés (FR et EN)

- **Méthode** : `/reprise-ressource` (méthode § R2, niveau du pilote Europe). Relecture des sources et des citations à la pièce
  (136 attributions), lettre de la page contrôlée, deux relectures phrase à phrase FR et EN, figures contrôlées jusqu'à zéro
  défaut nouveau, juge interne à l'aveugle, premier écran testé, **jugement externe à l'aveugle** (dossier avant/après de 191
  pages) : version proposée retenue sur les quatre pages, 0 P0, P1 D-01 à D-10 corrigés et arbitrés par écrit. Dossier :
  `D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\promesses-d\` (`LOT.md`, `RAPPORT.md`, `EXTERNE\ARBITRAGE.md`).
- **Neuf promesses** : faits relus au 13/12 (Sénat, Depp, Insee, Eurostat 2025, règlement (UE) 2026/2280) ; confrontation à la
  recherche (Thomson et al., Brouard et al.) ; immigration dite aux catégories d'Eurostat ; 49.3 attribué au Premier ministre ;
  annexe III de la directive 2006/112/CE. Le correctif du 13/12 (`0729dadb`) reste au journal.
- **Mesurer** : séries de la catégorie A corrigées du décret « sanctions » (champ réduit dit, écart non attribué au décret) ;
  délibéré de l'ASP du 02/07/2026 et rétropolation après 2027 ; indicateur du BIT recommandé par le Cnis (2008) ; Allemagne et
  Royaume-Uni ; évaluation Dares-IPP (effet net non significatif).
- **Appliquer** : délai des mesures mesuré sur le baromètre de l'Assemblée nationale (1 619 des 4 952 mesures, 33 %, dans les six
  mois, délai jusqu'au référencement de l'acte ; médiane de 238 jours sur 4 400 ; règles qui retrouvent les 30 % et 8 mois et
  18 jours du producteur) ; délai moyen du Sénat confronté ; segment de même définition 2015-2016 à 2023-2024 (garde A12,
  citations de calendrier gardées par A7) ; garde E4j ; figure `appliquer-delai` ; carte de partage datée par le jeu.
- **Délais** : postes d'internat ouverts et pourvus (Cour des comptes, 3 550 / 3 593 en 2025) ; généralistes actifs (RPPS) ;
  objectif 2026-2030 donné comme moyenne d'un seuil quinquennal ; Silhol (association moyenne) ; étude espagnole.
- **Contrôles** : générateurs `--check` (27, 14 et 19 gardes) et autotests de mutation ; `outils\chaine_ressource.py` sur les
  huit adresses à 0 (check-all, build CI, typo, liens, rendu, dates, balisage, relecture attestée, recette 320-1 440 px),
  instantanés refaits ; premier écran au téléphone testé. `static/llms.txt` : sans objet (aucun fait des quatre pages).

## 2026-12-13 (nuit) — « Neuf promesses » : correctif minimal de deux faits périmés (FR et EN)

- **Page** `/que-peut-faire-un-president-promesse-par-promesse/` : (1) « Salaires » disait que le dernier coup de pouce au
  Smic datait du 1ᵉʳ juillet 2012 ; le décret n° 2026-1082 du 25/11/2026 en accorde un au 1ᵉʳ décembre 2026 (relèvement de
  1,6 %, revalorisation anticipée et coup de pouce, selon le ministère du Travail) ; 2012 devient « le précédent ».
  (2) « Emploi » donnait le décret n° 2025-887 pour celui qui fixe les paramètres 2026 de la réduction de cotisations
  patronales ; cette version de l'article D241-7 est restée « morte-née » : L241-13 refondu au 1ᵉʳ janvier 2026, trois
  versions des paramètres (1ᵉʳ janvier, 15 juin, 11 novembre). Sources de la page complétées ; journal et `lastmod` au 13/12.
- **Vérification** : Légifrance (historique des versions de D241-7 et L241-13, identifiants LEGIARTI) ; décret n° 2026-1082
  et communiqué du ministère lus en page rendue (le script était refusé) ; relevés du lot
  `D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\promesses-d\RELECTURE\CITATIONS_neuf_mesurer.md`, l. 47, 115, 182.
- **Contrôles** : `outils\chaine_ressource.py` sur les deux adresses, reportée sur `origin/main` 7df793fa : `check-all --ci`,
  build CI et `typo_build`, liens, rendu, dates, balisage visible, relecture attestée, recette 320-1 440 px : tout à 0.
- **Hors de ce correctif** : la seconde passe du lot `promesses-d` sur les quatre pages (Neuf promesses, Mesurer, Appliquer,
  Délais) est prête et attend le jugement externe à l'aveugle avant publication (`LOTS\promesses-d\LOT.md`).

## 2026-12-13 (soir) — Europe : la primauté du droit de l'Union, ses conditions et ses limites devant la Constitution (FR et EN)

- **Page** `/ce-que-la-france-peut-decider-dans-l-union-europeenne/` : sous-section « Et si une décision française se heurte au
  droit de l'Union ? » (`#primaute`) en fin de « Que peut décider la France seule ? » : effet direct et inapplication
  (Popławski) ; deux réserves françaises (Conseil constitutionnel, identité constitutionnelle ; Conseil d'État, French Data
  Network) ; art. 4, § 2, TUE et C-448/23 (18/12/2025, points 229-230) ; art. 54 et révision avant ratification ; trois
  affaires françaises de 2021 contre les refus allemand (2020, procédure close le 2/12/2021) et polonais (2021, manquement
  en 2025) ; ce qu'une loi contraire expose et les voies licites (acte, art. 263, art. 48, art. 50). Repli des textes et
  affaires. Liste « Avant d'évaluer une promesse » portée à six questions ; une phrase dans la synthèse ; FAQ « Le droit
  européen prime-t-il sur la Constitution française ? » ; limite et sources ; journal et `lastmod` au 13/12.
- **Générateur** `update_promesses_europe.py` : U6 étendue (TUE 4, § 2 ; 48, § 4 ; 50, § 1 ; FR et EN archivés dans la sonde
  avec empreintes) ; jurisprudence citée en paraphrase seulement ; 22 citations. Témoin d'abord : données reproduites à
  l'identique avant modification.
- **Contrôles** : `check-all --ci` à 0 ; build CI (`hugo --minify` + `typo_build`) : balisage visible, liens et ancres,
  dates, rendu, provenance, relecture stricte ; relecture phrase à phrase FR et EN du texte servi, instantanés refaits ;
  recette 320-1 600 px : écarts « colonnes écrasées » du tableau des votes identiques sur la version en ligne, antérieurs ;
  corrigés ensuite : classe `ue-table--france` dans `ue-tableau.html`, en-têtes, dates et liens sans retour à la ligne
  (`_dette-monde.scss`), mesurés avant et après ; recette OK aux douze combinaisons.
- **Dossier** : `D:\PRO\06_PROMOTION\RECHERCHE_DOSSIER_PROMESSES_2026-10-05\brouillon_primaute\` ; deux contre-expertises
  arbitrées (`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-13_primaute*`). Accord de l'auteur : « oui
  intègre et publie ».

## 2026-12-13 — Promesses, seconde passe (lot `promesses-c`) : « Pouvoirs », « Adopter », « Référendum » refondus et publiés (FR et EN)

- **Méthode** : `/reprise-ressource` (méthode `METHODE_REPRISE_RESSOURCE.md`, § R2), au niveau du pilote Europe. Relecture des
  sources par quatre relecteurs, recherche (30 fiches), relevés du 12/12 vérifiés inchangés le 13/12 (dossiers et scrutins de
  l'Assemblée, Dosleg, CONSTIT), juges internes à l'aveugle, premier écran testé, trois lectures externes à l'aveugle
  arbitrées, relecture phrase à phrase du texte servi (six relecteurs, FR et EN). Dossier : `D:\PRO\06_PROMOTION\
  INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\promesses-c\` (`LOT.md`, `A_ARBITRER.md`, `EXTERNE\`, `RELECTURE\`).
- **Pouvoirs** : la réponse au premier écran (trois actes sur douze sans autre acteur dans leur disposition) ; encadré « Comment
  lire cette réponse ? » ; section et tableau des motions de censure et des déclarations de politique générale de 2012 à 2026
  (registre des scrutins, gardes C1 à C4 et C1 bis de couverture : le fichier ouvert de la XIVe s'arrête au 24/11/2016,
  complété par les analyses officielles nos 1355-1380) ; confrontation à la recherche ; P0 de la version en ligne corrigé
  (promulgation : « seulement » niait la saisine du Conseil constitutionnel).
- **Adopter** : ouverture réécrite (« Le Parlement vote la loi » ; aucun droit de veto général du Gouvernement ; les deux
  constats sur la XVIe, hors traités) ; encadré qui les concilie par leurs populations ; décomposition de la XIVe à la XVe
  (garde B11) ; budget 2027 en séquence datée (B10, chronologie) ; « test de sensibilité au retrait de l'écart net » ;
  article 89 lu ; la légende anglaise de la figure de l'article 49.3 lit la date du relevé (elle portait le 6 octobre en dur).
- **Référendum** : « Oui, par trois voies, mais aucune ne dépend de lui seul » ; pratique de l'article 89, objet des scrutins,
  bornes de la réserve sur la dissolution ; registre arrêté au 11 décembre 2026 ; confrontation à la recherche.
- **Communs** : `ressource.refonte` au 13/12 ; `static/llms.txt` : dossier « Promesses présidentielles » (FR, EN) ; ligne
  « Déploiement » du `CLAUDE.md`.
- **Envois** : les messages programmés qui citent « Adopter » et « Référendum » (LYCEES-EMC-2026-12, 523 messages,
  14-17/12 ; ENSEIGNANTS-INDIVIDUELS-2026-12, 11-12/01/2027) : décision de l'auteur (13/12 : « on ne reporte aucun envoi
  programmé ; on met à jour les messages »). Mise à jour faite après la publication par `LOTS\promesses-c\outils\
  maj_messages_programmes.py` (83 % au 12 décembre 2026, registre au 11 décembre 2026), tracée dans le `PROGRAMME.json` et le
  `REGISTRE_CAMPAGNES.csv` de chaque campagne.

## 2026-12-12 (soir) — Coût de la dette : même encadré d'ouverture que la page Europe (FR et EN)

- **Demande de l'auteur** : « applique le même encadré à la page coût de la dette ». Le paragraphe d'ouverture (« À la
  question « combien coûte la dette publique ? »… », texte inchangé) passe dans l'encadré `carte-point--lecture`, titre
  « Comment lire ce chiffre ? » (le titre de la page est déjà la question), accès directs vers la hausse depuis le creux,
  « Est-ce beaucoup ? » et le stock rémunéré ; bouton « Réutiliser » sous l'encadré, comme sur Europe. EN : le
  paragraphe propre à l'anglais (« France is a useful case… ») passe après le bouton et mène au ciseau.
- **Style** : la ligne d'accès directs se désigne par sa classe (`carte-point__acces`), plus comme « dernier
  paragraphe », qui aurait donné le style de navigation au constat dans un encadré sans accès ; Europe adapté, rendu
  identique.
- **Contrôles** : `check-all --ci` 0 ; build de la CI et `typo_build` 0 ; liens, rendu, dates, balisage visible ;
  recette 320 à 1 440 px des trois pages touchées, débordement 0 ; encadré capturé à 320, 390 et 768 px ; deux
  phrases nouvelles par page relues, instantanés du coût de la dette refaits.

## 2026-12-12 (soir) — Europe : « Comment lire ce résultat ? » mis en avant, quatre retouches de style (FR et EN)

- **Demande de l'auteur** : « fais aussi les quatre retouches de style et pousse + il faut mettre un peu en avant sur la
  forme “Comment lire ce résultat ?” ».
- **Encadré d'ouverture** : variante `carte-point--lecture` (`_ressource-relief.scss`, propre à cette page ; la
  `carte-point` des six autres pages ne change pas) : fond teinté du dossier, filet d'accent à gauche, titre sur sa ligne,
  proportion principale en gras (« 1 784 indiquent un vote favorable de la France »), accès directs sous un filet en
  police de navigation. Contrastes sur la teinte : texte 17:1, atténué 9,8:1, liens 5,9:1 ; titre 19 px au téléphone.
- **Retouches** (restes P3 de la relecture du jour) : une seule voix, « l'auteur » (« nous », « notre relevé », « notre
  traduction » retirés, FR et EN) ; « huit » doublons en lettres (jeton `doublons_l`) ; notation française du tableau des
  bases (« art. 114, § 1 ») ; « Dans les votes publics » au lieu de « Sur… sur » dans la fiche de la figure des votes.
- **Contrôles** : générateur `--check` 22 gardes ; `check-all --ci` 0 ; build de la CI et `typo_build` 0 ; liens,
  rendu, dates, balisage visible 0 ; recette 320 à 1 440 px FR et EN, débordement 0, encadré capturé à 320, 390 et
  768 px ; phrases changées relues ; instantanés refaits.

## 2026-12-12 — « Que peut décider la France dans l'Union européenne ? » : refonte sur le modèle de la page Niveau (FR et EN)

- **Demande de l'auteur** : la structure de `/le-niveau-des-eleves-baisse-t-il/`, avec passage par vérification
  contradictoire ; trois pièces reçues et arbitrées par délégation (« ton arbitrage final et action »), arbitrages dans
  `D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-12_*europe*` ; lot
  `D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\europe-1212\` (`LOT.md` fait l'état).
- **Défaut corrigé** : la page sous-affirmait. Elle finissait sur « trois lectures ouvertes » quand son relevé établissait
  une réponse : sur 1 789 entrées des votes législatifs publics du Conseil, la France a voté pour dans 1 784, contre deux
  fois (textes adoptés), abstention trois fois. Chapô et carte « Comment lire ce résultat ? » le disent d'entrée ; aucune
  étiquette « Le résultat en une phrase » (le bloc reste).
- **Données** : relevé prolongé au 11/12/2026 (34 entrées nouvelles, 8 doublons du Conseil traités) ; minorité de blocage
  calculée sur la population 2026 du Conseil (décision 2025/2427, annexe III, archivée), figure `europe-blocage` à cinq
  lignes, verdicts calculés en habitants entiers ; série de transposition reconstituée sur 24 éditions (2009-2025),
  figure `europe-transposition`, attribution à la Commission et à la reconstitution de l'auteur séparées ; bloc
  « Confrontation à la recherche » (sept études lues). Générateur : gardes U10 à U15, 22 gardes tenues ; « le double »,
  vrai sur les seules valeurs arrondies, retiré avec sa garde.
- **Courriel privé** retiré de la page (C7, publié à part le même jour, `53026271`).
- **Méthode, pour toutes les pages** : CLAUDE.md, « Aller au bout de la démonstration (12/12/2026) », neuf règles ;
  gabarit de conception, champs « Objection la plus forte » et « Formats relus isolément ».
- **Relecture phrase à phrase du texte servi**, FR (916 lignes, 84 remarques, 2 P1) et EN (914 lignes, 87 remarques,
  4 P1), par deux relecteurs séparés ; corrections appliquées dans la prose et, pour les textes produits, dans le
  générateur (« al. » en anglais, virgule de série, fiche de la figure de blocage, « ne bloque pas : trois États
  seulement », note de la figure de blocage complétée : haut représentant et 65 % de la population pour la
  majorité renforcée) ; rapports et application dans `LOTS\europe-1212\RELECTURE\`.
- **Contrôles** (12/12, sur l'état commité) : générateur `--check`, 22 gardes tenues, mutations de l'autotest vues
  mordre ; `check-all --ci` à 0 ; build de la CI (`hugo --minify` puis `typo_build`, 0 défaut) ; liens 0 ; rendu des
  ressources conforme ; dates concordantes ; balisage visible sain ; linter de langue lu (un vrai défaut, une virgule
  dans « Réutiliser », corrigé FR et EN ; le reste, orthographe britannique et titres dans l'autre langue) ; recette
  320 à 1 440 px FR et EN, débordement 0, lectures contre figure sous le seuil ; instantanés refaits (918 phrases FR,
  913 EN), aucune phrase non relue sur les deux pages.
- **Fiche D0** : refonte inscrite dans la feuille de route GEO (relevés J+30 le 11/01/2027, J+60 le 10/02/2027) ; ligne
  Europe de la carte des compétences mise à jour.

## 2026-12-12 — Effet rebond : propositions 3 à 5 appliquées, sur le document de travail de Gillingham et al. (2014)

- **Décision de l'auteur** (« Appliquer 3 à 5 maintenant ») : la version publiée de Gillingham, Rapson et Wagner (2016)
  reste réservée aux abonnés, et le PDF du site de G. Wagner, comparé mot à mot le 11/12, est le texte de 2014. La page
  cite donc le document de travail comme tel (« document de travail de 2014 », EN « 2014 working paper ») et l'ajoute
  aux sources (Resources for the Future, novembre 2014 ; page de RFF lue).
- **Ajouts, FR et EN** : ligne du tableau, rebond microéconomique total le plus souvent de l'ordre de 20 à 40 %, effets
  de substitution et de revenu compris (p. 23) ; « En somme » : l'hypothèse qui explique en partie l'écart avec Brockway
  et al., la facilité de substitution entre l'énergie et les autres facteurs (Brockway et al., p. 8 ; Gillingham et al.,
  p. 20) ; FAQ « Peut-on « corriger » l'effet rebond ? » : leur argument de bien-être (p. 2, 6 et 24).
- **Linter des compteurs** (`scripts/check-corpus-counters.py`) : le motif numérique lisait une année comme un nombre de
  working papers (« 2014 working paper » signalé « claimed=2014 ») ; borné à trois chiffres. Témoin : « 8 Working
  Papers », « 8 AWP » et « 12 Anthropie Working Papers » restent signalés, une année ne l'est plus.
- **Contrôles** : `check-all --ci` à 0 ; build et `typo_build` ; balisage visible sain ; liens 0 ; dates concordantes ;
  rendu ; relecture phrase à phrase des phrases nouvelles du texte servi (trois maladresses corrigées) ; LanguageTool :
  0 signalement en français, 2 faux en anglais (orthographe britannique) ; instantanés refaits (253 phrases FR et EN) ;
  recette 320 à 1 600 px FR et EN : OK.
- **Publication** (l'auteur : « pousse ») : `ead83fbc..d997b292`, avec `404b8c36` (constellations des idées en anglais,
  autre session, montré avant) ; `d997b292` fusionne le commit du robot de veille du projet de loi de finances
  (`ead83fbc`, `plf_veille.json` seul), arrivé sur l'origine entre-temps ; `check-all --ci` à 0 sur l'état fusionné.
  Déploiement 48985458543 réussi (contrôle de fumée compris) ; version servie attestée, FR et EN : texte servi = build =
  instantané relu (253 phrases chacune, 0 écart ; témoin : une valeur altérée dans le build, 2 écarts vus) ; IndexNow
  48985458487 : `/effet-rebond/` et `/en/rebound-effect/` soumises.

## 2026-12-10 — Empreinte matières (AWP-04) : nouvelle série d'Eurostat adoptée (décision de l'auteur)

- **Défaut** : `update_empreinte_matieres.py` s'arrêtait depuis le 03/12 (« fenêtre incomplète ») et le workflow
  « Données dette (comparaison internationale) » sortait en échec. Eurostat a republié `env_ac_rme` le 02/12/2026 :
  série France révisée (empreinte 2010-2023 jusqu'à 5,6 %, importations 10,8 %, exportations 14,8 % ; extraction
  inchangée) et marquée « i » (imputée) sur toutes les valeurs en équivalent matières premières ; la règle « années
  imputées exclues » ne laissait aucune année.
- **Décision de l'auteur (10/12)** : adopter la nouvelle série. Règle : composantes RME imputées retenues, la fiche le dit ;
  extraction et consommation apparente imputées (première estimation) toujours exclues. Fenêtre 2010-2024.
- **Constats changés** : la part du solde net dans l'empreinte passe de 34 % (2010) à 28 % (2024), au plus 35 %
  entre-temps (« a diminué », au lieu de « est restée entre… avant de tomber » sur la seule année 2023) ; la baisse du
  solde net (−85 Mt) tient pour 62 % aux combustibles fossiles sur la fenêtre (la garde sur la dernière année tombait :
  36 %) ; le rapport empreinte / consommation apparente des fossiles, écrit « 1,5 » sans garde, vaut 1,7 : jeton
  `fossiles_ratio`. Gardes réécrites, sept mutations vues mordre ; build de la CI et `check-all --ci` à 0 ; phrases
  servies relues FR et EN ; entrées de journal du 10/12.

## 2026-12-10 — Offre culturelle : script du guichet corrigé (trois défauts, lien rouvert au retour du lecteur), banc de la page

- **Vérification de robustesse** (demande de l'auteur), sur la page servie, son gabarit, le script, le Worker, le
  cerveau local et son journal. En ordre : tests du guichet (82) ; 17 partenaires actifs, lus en ligne un à un ;
  autopilote toutes les 30 min (3 trous de plus de 65 min depuis le 25/10, 3 h 12 au plus) ; garde de restauration du
  Worker constatée en ligne par une sonde incapable d'attribuer.
- **Défauts du script de la page** (`layouts/partials/ressources-guichet-script.html`), vus sur banc puis corrigés :
  stockage du navigateur refusé → onglet vide, bouton éteint, aucun message ; erreur passagère du guichet → bouton
  laissé éteint ; lien déjà attribué rendu pour un autre titre → la page affichait le titre touché, pas le titre servi.
- **Ajout** : au retour d'un lecteur, la page redemande son lien au guichet et propose « Rouvrir le lien Amazon.fr »
  tant que le guichet le tient. La demande ne peut pas attribuer, par deux gardes indépendantes : `restore: true`, et un
  livre qui n'existe pas (« aucun-livre »). Motif : 33 attributions réelles sur 55 n'étaient pas acceptées sur Amazon.fr
  deux heures après le clic, et le lecteur qui avait fermé l'onglet ne retrouvait plus son lien.
- **Banc** : `Plateforme_Promotionnelle/app/tests/banc_page/banc_page.py <build>` (24 situations, les 27 pages de
  l'offre, 320 à 768 px, pages génériques et page générale ; témoin par six mutations, toutes vues). Procédure :
  `Plateforme_Promotionnelle/CONTROLE_PARCOURS.md`, étape A6. Contrôles du site : `check-all --ci` à 0, build, passe
  typographique (0 défaut restant), balisage visible, liens.
- **À la décision de l'auteur**, rien n'étant modifié dans le cerveau local : délai de reprise d'un lien non accepté,
  remise en rayon immédiate du lien repris, alerte quand la synchronisation échoue, stock (243 liens pour 990
  exemplaires promis). Détail chiffré : `D:\PRO\00_PILOTAGE\HANDOFF.md`, entrée du 10/12.
- **Publié le 10/12** (`9c381f77`, déploiement 48469472051) et attesté : le script servi sur trois pages a
  l'empreinte du script validé par le banc ; sur cinq pages réelles, arrivée et retour d'un lecteur vérifiés en ligne
  sans aucun clic (demande de restauration : `gone`, aucune attribution).
- **Décisions de l'auteur du 10/12, après la mesure** : (1) un lien repris est servi en dernier, après 14 jours de
  repos, et seulement en dernier recours avant ; (2) **deux heures dans tous les cas** (« le client déclenche un lien
  mais ne va pas au bout : le lien est remis en circulation rapidement pour les autres ») ; (3) **le lecteur est
  incité à accepter au plus vite**. Guichet, en service le 10/12 (`Plateforme_Promotionnelle/app`, `5c54725`,
  `2d45b9e`) : ordre de service, reprise à 2 h aussi pour le second lecteur d'un lien repris (il attendait jusqu'à
  24 h), retour au rayon dans la passe même. Page : dès le clic, « Votre exemplaire vous est réservé jusqu'à
  HH h MM … acceptez le livre maintenant … Passé ce délai, il est proposé à un autre lecteur » ; même heure limite
  au retour du lecteur ; « sans attendre » et la réserve de deux heures dans les étapes et dans « Bon à savoir »
  (`offre-culturelle/single.html`, `ressources-offertes/list.html`). Le délai se règle en un seul endroit côté
  guichet (`RESERVATION_TTL_HOURS`) ; le banc compare la page au guichet (26 situations, huit mutations vues).
- **Incitation publiée le 10/12** (`ede6580e`, déploiement 48475712468), attestée sur trois pages. **Essai réel**
  autorisé par l'auteur, sur la page de démonstration : attribution réelle, « réservé jusqu'à 7 h 58 » au clic et au
  retour, même lien rendu, compteur 96 → 95 ; Amazon non chargé, livre non accepté. **Reprise constatée** à la passe
  de 08 h 09, 2 h 11 après le clic : lien de retour en stock, au dernier rang de l'ordre de service ; compteur revenu
  à 96 ; une reprise consignée pour ce visiteur ; page rouverte à son retour (six boutons, « Le délai de deux heures
  est passé… »). Deux autres attributions réelles du 10/12 sur la page de démonstration, non acceptées, ont été
  reprises de même, deux heures après leur relevé.
- **Veille extérieure : partie d'elle-même une seule fois en 28 heures** (constat du 11/12, 10 h 50). Planifiée chaque
  heure, GitHub l'a lancée le 10/12 à 23 h 35 (verdict : guichet ouvert, synchronisation de 23 h 09, six titres sur
  six), puis plus rien jusqu'au 11/12 à 10 h 50. Le retard des tâches planifiées de ce dépôt (1 h 30 à 21 h 30 sur
  deux tâches quotidiennes, 18 départs du 30/11 au 09/12) vaut donc aussi pour elle, et l'hypothèse « à peu près
  chaque heure ensuite » est démentie. **Correction du 11/12** : la veille part aussi à la fin de la mise en ligne du
  site, de la veille du projet de loi de finances (trois fois par jour) et de la mise à jour quotidienne des sources
  (`workflow_run`) ; le ticket s'ouvre sur ces départs comme sur le départ planifié. Publié (`6cf88e89`) et constaté
  le 11/12 à 11 h 32 : départ par `workflow_run` à la fin de la mise en ligne, verdict conforme, étape du ticket
  exécutée (`gh run list --workflow guichet-veille.yml --limit 20`). Un jour sans publication, le
  délai de détection d'un poste éteint reste de plusieurs heures (quatre départs attendus au moins) ; une veille
  réellement horaire demanderait la minuterie du Worker et un jeton GitHub posé par l'auteur. Une synchronisation en
  échec, poste allumé, reste signalée par le courriel du cerveau local.
- **Contrôle des partenaires, le 11/12** (demande de l'auteur) : les 18 comités inscrits ont chacun reçu la réponse
  de l'auteur portant leur adresse propre (éléments envoyés relus, corps compris ; aucun non-remis, sauf le premier
  envoi à l'ADAS-INRAE Cestas le 01/12, refusé pour une pièce jointe de 34 Mo et renvoyé allégé vingt minutes plus
  tard) ; les 18 pages et les 10 pages de démonstration répondent, demandent le bon comité au guichet et allument
  leurs six boutons. Trois réponses du 07/12 (Afas, Mémoires & Partages, Sillons de Culture) portent l'adresse écrite
  en toutes lettres, sans lien cliquable dans le message. Usage au 11/12 : deux livres pris en tout (Soierie Vivante,
  UP de Bonneville) ; seize comités sans aucun clic de lecteur, et le compteur de visites ne montre que Soierie
  Vivante (8 visites) et l'Académie de Caen (1) parmi les pages partenaires.
- **Deux demandes de l'auteur, le 10/12** : (a) *le lecteur dont le lien a été repris peut rechoisir* — le guichet
  tient désormais la mémoire des lecteurs (table `visitors` de l'étagère : livre accepté, nombre de reprises) ; Worker
  redéployé le 10/12 à 06 h 15 et vérifié en ligne ; la page, au retour, redevient celle d'une première visite quand le
  guichet répond `again` (« Le délai de deux heures est passé… Vous pouvez choisir de nouveau »), dit « Votre
  exemplaire a été accepté » quand il répond `done`, et affiche les refus « déjà reçu » et « limite » (deux reprises
  au plus). (b) *alerte quand la synchronisation échoue* — courriel du cerveau local après deux passes en échec, et
  veille extérieure : `scripts/veille_guichet.py`, lancé chaque heure par `.github/workflows/guichet-veille.yml`, lit
  dans `/stock` l'heure de la dernière synchronisation et ouvre un ticket par anomalie et par jour (témoin : seuil à 0).
  Banc de la page : 32 situations, onze mutations vues. Guichet : `8a72f7b`, 105 tests.
- **Page « rechoisir », guichet injoignable et veille extérieure : poussés le 10/12** sur décision de l'auteur (« si tu
  penses que rechoisir est bon, fais-le »). Ajout du même jour : quand le guichet ne répond pas (réseau coupé, réponse
  illisible, domaine filtré par un réseau professionnel), la page réessaie une fois, puis dit quoi faire (« réessayez
  depuis un autre réseau… ou écrivez-moi ») et la mesure d'audience compte l'événement `guichet-injoignable` : la
  situation n'était visible ni du lecteur ni de l'auteur. Banc : 33 situations, treize mutations. Attestation de la
  version servie : `D:\PRO\00_PILOTAGE\HANDOFF.md`, entrée du 10/12.
- **Incident du 10/12, 06 h 34, de la main de l'assistant** : `scripts/typo_build.py`, lancé avec un argument vide (lu
  « . ») au bout d'une commande dont une étape avait échoué, a réécrit 30 fichiers HTML sous le dépôt, dont deux
  gabarits (`partial "x"` devenu `partial « x »`) et des pièces archivées à empreinte. Les 20 fichiers suivis (18 ici,
  2 dans le dépôt du guichet) sont rétablis depuis git, à l'identique. Restent normalisés typographiquement, texte
  inchangé et sans copie pour les rétablir à l'octet : 6 pages de `public/` (build local périmé, régénérable) et 4
  fichiers de `reports/` (`awp07/pdf/AWP-07_intermediate.html`, `awp08/pdf/AWP-08_intermediate.html`,
  `awp08/pdf/V1.1/AWP-08_intermediate.html`, régénérables par leurs scripts de fabrication, et
  `maquettes-dette-2026-09-20/index.html`). **Garde posée** : `typo_build.py` refuse d'écrire ailleurs que dans un
  site construit (`refus_hors_build` : ni argument vide, ni dépôt de sources, ni dossier de gabarits ; balise du
  générateur exigée) ; son témoin est dans `check-all`.

## 2026-12-10 — Dates des pages : le journal ne casse plus le robot des données (workflow dette en échec depuis le 03/12)

- **Défaut** : le workflow « Données dette (comparaison internationale) » échouait les 03 et 09/12 (dernier succès le
  25/11) : `page-date` refusait l'entrée de journal du 05/11 de `/dette-publique-generations-futures/` (FR, EN), que
  validait seul le relevé du 05/11 de `dette_generations`, remplacé par celui du jour. Rien n'était publié. Même
  défaut que celui corrigé le 18/10 pour les dates du texte (`947b8750`), non propagé aux relevés des jeux.
- **Correctif** (`scripts/dates-affichage.py`, section JOURNAL ÉPINGLÉ) : à chaque passage local, toute entrée de journal
  que seule une date volatile valide (relevé d'un jeu déclaré, `lastmod`, date du registre « pages ») est recopiée dans
  « historique » de `data/dates_affichage.json`, que `page-date.html` admet déjà pour le journal sans dater la page ; en
  CI, avertissement sans écriture. Amorce : 77 dates sur 72 pages (36 paires FR/EN), toutes exposées au même arrêt.
  Hors champ déclaré : pages qui agrègent. Témoin 4 (`--temoin`) vu mordre.
- **Preuve** : relevé de `dette_generations` porté au 09/12 en local → build en sortie 1, les deux erreurs de la CI ;
  après correctif, même mutation → sortie 0 ; état réel → sortie 0 ; `check-all --ci` à 0 (19 contrôles). Le workflow
  se relance après publication (`gh workflow run dette-monde.yml`).

## 2026-12-10 — Effet rebond : page refondue après audit et vérification contradictoire (titre B de l'auteur)

- **`/effet-rebond/` et `/en/rebound-effect/`** refondues sur décision de l'auteur (« B + applique et pousse ») après
  l'audit du 10/12 (`D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\effet-rebond-1012\AUDIT.md`) et
  l'arbitrage de sa vérification contradictoire (`D:\PRO\.claude\external-audits\ARBITRATIONS\
  ENTRANTE_2026-12-10_ARBITRAGE_85220296_arbitrage.md`). Titre : « Qu'est-ce que l'effet rebond, et quand devient-il un
  paradoxe de Jevons ? » ; adresses, ancres publiées et `hreflang` inchangés.
- **Ajouts** : « Comment mesure-t-on le rebond ? » (formule, exemple fictif en tableau) ; « Quelle est l'ampleur du
  rebond ? » (estimations par périmètre : Sorrell et al. 2009, Schütt et al. 2025, Brockway et al. 2021, Stern 2020,
  Gillingham et al. 2016, résumés lus, Schütt par la page publique rendue après refus des scripts) ; « Effet rebond,
  paradoxe de Jevons, découplage : quelles différences ? » (Fressoz y passe) ; « Sources » avec DOI vérifiés (Crossref).
  **Corrections** : causalité de la machine à vapeur attribuée à Jevons ; « scénarios sérieux » remplacé par la
  distinction du GIEC (ch. 5) ; « omettent encore souvent » remplacé par Brockway et al. ; exemple du temps de transport
  retiré (notice de Marchetti 1994 sans l'énoncé) ; *backfire* nommé ; rebond de la sobriété (Schütt et al.).
- **Contrôles** : `check-all --ci` à 0 ; build et `typo_build` ; balisage visible sain (228 fichiers) ; liens 0 ; dates
  concordantes ; rendu des ressources ; relecture phrase à phrase FR et EN du texte servi, `ressource.refonte` posé et
  instantanés (`docs/relectures/`) ; LanguageTool sans défaut bloquant ; recette 320 à 1 600 px FR et EN, tableaux
  rendus en cartes au téléphone. Jugement externe à l'aveugle de la page : après publication, sur décision de l'auteur.
- **Jugement externe à l'aveugle** : paquet préparé le 10/12 sur les deux versions servies (avant `5330cbe8`, depuis
  `d6546217`), FR et EN, sous deux lettres tirées au sort (`D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\
  LOTS\effet-rebond-1012\paquet_externe\`), hors navette ; réponse arbitrée le 10/12 : version en ligne confirmée,
  corrections FR et EN à appliquer sur décision de l'auteur (`…\LOTS\effet-rebond-1012\CORRECTIONS_APRES_JUGEMENT.md`) ;
  Schütt et al. (2025) lus en entier : le 41-52 % est un rebond en énergie, pour un cas de référence que la page dira.
- **Corrections appliquées** (l'auteur : « oui pour D1 + applique et pousse ») : mécanisme au conditionnel ; paradoxe de
  Jevons défini par rapport à la consommation qu'il y aurait eu sans le gain ; schéma sans « reprises qui
  s'additionnent » ; estimations avec les réserves de leurs auteurs (biais de Sorrell et al., « environ », « à confirmer
  ou à réfuter », revue de 2016 datée, cas de référence de Schütt et al.) ; ce qu'ont obtenu les programmes d'efficacité
  (Saunders et al., 2021) ; lecture anthropique attribuée à l'auteur ; glossaire (« Effet Jevons ») aligné. Contrôles à
  0, relecture et instantanés, recette 320-1 600 px, premier écran retesté.
- **Lectures intégrales, propositions 1 et 2 appliquées** (l'auteur : « applique 1 et 2 ») : Brockway et al. (2021) lu
  dans sa version publiée (`D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\effet-rebond-1012\
  LECTURES_INTEGRALES.md`). Ligne du tableau : revue de 33 études, moyennes de 58 % (21 études d'équilibre général) et
  71 % (12 autres) données comme un « indicateur grossier », résultats concordants dans l'ensemble, confiance restreinte
  par la dispersion des estimations et les limites des études ; après la phrase sur le gain exogène et sans coût, plus
  de 70 % des études recensées simulent ce cas. FR et EN. Contrôles à 0, relecture et instantanés, recette 320-1 600 px.
  Propositions 3 à 5 : après lecture de la version publiée de Gillingham et al. (2016).
- **Wikidata** (dossier `Wikidata/Import_Wikidata_Laura_2026-12-09_Odyssee_P856/`) : lot exécuté par Laura le 10/12 ;
  *L'Odyssée des idées* reliée à sa fiche (P856), langue de la P856 de *Dette publique* ramenée au français ; relu par
  l'API (sortie 0), parité registre OK (`8b023ef7`).

## 2026-12-09 — Escales : collection close à six, toutes en ligne ; page anglaise des livres ; Wikidata ; indexation

- **Six escales de *L'Odyssée des idées* en accès libre** (58 Gutenberg, 136 Hugo, 141 Flaubert, 170 Bloch et Febvre,
  233 biodiversité, 250 numérique et IA), toutes construites sur le modèle de la section « Escales » de `CLAUDE.md`,
  publiées sur « pousse » et attestées sur la version servie ; collection close à six (décision de l'auteur, 09/12).
  Dernière : escale 250 (`2123ad96`), carte `og-texte-esprit-corps.jpg` ; `og_ressources_texte.py` refuse désormais que
  deux pages écrivent la même carte. PDF des escales régénérés après correction de `generer_extrait.py` (espace fine
  insécable, exposants, police de secours).
- **Portée du modèle** : tout extrait des livres de l'auteur (`CLAUDE.md`, section « Escales », point 8 ; `4f5bfd42`).
- **`/en/books/`** : « in French » au titre des cinq livres sans édition anglaise, lien en `hreflang="fr"`
  (`partials/livre-porte.html`, `.livre-porte__langue` ; `f1bfb4af`) ; la citation de *Promesses* repoussait la mention
  du prix hors de vue du titre. Audit des liens 0, rendus 320, 390 et 1 280 px sans débordement ; publié (`93a833cb`) et
  attesté sur la version servie, `/livres/` inchangée. `llms.txt` : ligne de l'escale 250.
- **Wikidata** : *L'Odyssée* était le seul livre sans lien vers sa fiche du site (P856 sur les cinq autres et sur
  l'édition anglaise d'ANTHROPIE) ; navette `Wikidata/Import_Wikidata_Laura_2026-12-09_Odyssee_P856/`, en attente
  d'exécution ; option sur accord de l'auteur : la P856 de *Dette publique* est qualifiée aussi « anglais britannique ».
- **Indexation Google** (relevé du 09/12, `D:\PRO\06_PROMOTION\ESCALES_ACCES_LIBRE_2026-12-08\INDEXATION\`) : les six
  escales et leurs PDF inconnus de Google, plan du site français lu le 05/12. Demandes d'indexation mandatées par
  l'auteur, en attente de la reconnexion du compte propriétaire dans Chrome ; relevé suivant au J+7 (15-16/12).

## 2026-12-08 — Escale 141 en accès libre : « Flaubert : le pourfendeur des idées reçues » (page pilote, PDF public)

- **Forme publiée (formule C)** : feuille blanche avec ombre très douce, colonne de lecture (67 caractères par ligne au
  lieu de 133), colonne de repères à gauche à partir de 1 200 px (`partials/escale-reperes.html`, `_escale.scss`),
  référence en police du texte (bloc commun, AWP compris ; ancre de copie des AWP corrigée) ; servie et attestée.
  Suite : `/direction-artistique` (mesure de tout le site, échelle typographique et colonne communes).
- **Rangée dans `/ressources/`** (décision de l'auteur : quelques autres escales suivront sur ce modèle, pour les réseaux
  et le référencement) : rubrique « Escales de L'Odyssée des idées » (`bloc: escales`, rang = numéro d'escale), carte de
  partage et vignette (`og_ressources_texte.py og-texte-flaubert.jpg`, une carte à la fois, signée sans licence) ;
  modèle de la collection écrit dans `CLAUDE.md`. Recette 320-1600 OK sur la page et l'index.
- **Version D** (arbitrages ESCALES-02 et -03) : texte au premier écran (390 px : première phrase à 557 px au lieu de 795),
  surtitre et lettrine (organes communs : `_default/list.html`, `_escale.scss`), sources et citation après le texte,
  « citations du *Dictionnaire* » au lieu de « de Flaubert », variante d'« Absinthe » documentée (Bismut, 1971).

- Commande `/escales-acces-libre` de `D:\PRO`, arbitrage `ESCALES-01` du 08/12. Page `/flaubert-le-pourfendeur-des-idees-recues/`
  (FR seul, hors index `/ressources/`, `ressource.type: corpus`) : texte intégral de l'escale tel que publié, écrit
  entre marqueurs par `D:\PRO\06_PROMOTION\PARTENARIATS\EXTRAITS\generer_extrait.py` (v3) depuis l'EPUB en vente ;
  témoins mot à mot sur le PDF, la page source et la page construite (vu mordre : un mot changé arrête) ; texte trouvé
  identique dans l'intérieur imprimé, p. 368-370. PDF public de deux pages dans `static/`, sans offre, avec l'adresse
  de la page ; clic compté par `data-goatcounter-click="pdf-escale-141"`.
- Citations de Flaubert relues dans l'édition Conard de 1910 (p. 415-416, Wikisource) : mention d'édition de contrôle
  en front matter (`extrait.controle`). Organe neuf : `shortcodes/escale-reference.html` (références, « Comment citer
  ce texte », reproduction libre). Balisage : `WebPage` → `mainEntity` `Chapter` → `isPartOf` le livre (ISBN, Wikidata).
  Titres ajoutés à `titres_oeuvres.json` : *Dictionnaire des idées reçues*, *Bouvard et Pécuchet*.
- Défauts corrigés au passage : la fiche d'un livre écartait en silence une page qui le prolonge hors de l'index (ni
  `bloc` ni `appareil_de`) — elle la liste désormais en dernier (seule page concernée, vérifié) ; le titre de l'encadré
  « Comment citer » perdait son style dans une page de ressource (spécificité de la règle commune des h2), second
  sélecteur dans `_how-to-cite.scss`.
- Contrôles : `check-all --ci` 0, liens 0, rendu 0, dates 0, recette 320-1600 OK, LanguageTool 0 signalement, instantané
  de relecture (97 phrases). Publié sur « pousse » de l'auteur (08/12, `cbef1741`) ; version servie attestée (texte = EPUB, PDF = dépôt, balisage, lien depuis la fiche du livre).

## 2026-12-07 — « IA et société » : retours depuis trois pages liées ; fiches enrichies écartées ; règle de l'étude préalable commitée

- Sur la demande de l'auteur (« si c'est pertinent, fais-le ») : lien vers le dossier depuis `/data-centers-puissance-reservee/`
  (bloc « Pour aller plus loin », nature lue sur la cible : nouveau paramètre `nature="cible"` du shortcode, build
  arrêté si la cible ne déclare pas `ressource.nature`, témoin vu mordre), `/dette-technologique/` et
  `/comment-lecriture-a-transforme-la-pensee/` (une ligne dans leur « Pour aller plus loin »), FR et EN. Instantanés
  de relecture refaits pour les quatre pages refondues ; contrôles à 0.
- Pilote des fiches enrichies : écarté à ce jour (duplication du dossier, fiches sans lien entrant) ; réouverture sur
  un relevé montrant un texte cité sans attribution. Motif complet : fiche de conception du dossier, « Étapes ».
- Commit séparé, sur le mot de l'auteur : les quatre fichiers de la session « stratégie d'ensemble » (règle de l'étude
  préalable dans `CLAUDE.md`, gabarit de fiche, règle 12 de `check-ressource-modele.py`, commentaires de
  `data/author.toml`).
- Dossier temporaire `D:\CONTRE_EXPERTISE6-12-04_DOSSIER_IA_SOCIETE\` supprimé sur ordre de l'auteur ; zip du
  paquet jugé conservé dans `D:\PRO\.claude\external-audits\ARCHIVE6-12-04_DOSSIER_IA_SOCIETE\`.

## 2026-12-07 — « Intelligence artificielle et société » : liens de retour et quatrième territoire (`knowsAbout`) ; chantier clos

- Demande de l'auteur : liens vers le dossier depuis « À propos », les pages des livres et les fiches des publications,
  puis `knowsAbout`, puis la clôture (son critère de reconnaissance du quatrième domaine, 04/12).
- Relevé préalable du site servi : les pages des livres y renvoyaient déjà (`ressource.livres`). Ajoutés (`fb7fc7b0`) :
  « À propos » FR et EN, les six entrées de `/publications/` FR et EN, la fiche de l'AWP-06 FR et EN, par un seul
  organe, la clé `domaines` des fiches (`partials/dossier-domaine.html`, shortcode `lien-dossier` ; build arrêté si la
  clé n'a pas exactement un dossier, témoin vu mordre).
- `data/author.toml` (`dd7d7b6d`) : quatrième entrée de `knowsAbout`/`knowsAboutEn`, libellés de l'auteur ; commit
  limité à ces lignes (les commentaires de la session « stratégie d'ensemble » restent hors commit, avec ses trois autres
  fichiers).
- Contrôles refaits sur une copie isolée de l'état exact : tous à 0. Déploiement 47827777619 réussi. Vérifié sur les
  pages servies : JSON-LD de `/a-propos/` FR et EN à quatre territoires ; lien du dossier sur exactement six entrées de
  chaque page des publications, sur les deux « À propos », les deux fiches de l'AWP-06 et les trois pages de livres.
- Carte des compétences et fiche de conception à jour ; commande `/dossier-ia-societe` marquée CLOS. Suites, hors de
  cette commande : relevé J+30 le 03/01/2027 ; pilote des fiches enrichies (mot de l'auteur fiche par fiche) ; retours
  depuis les pages data centers, dette technologique et écriture et pensée, à juger page par page.

## 2026-12-05 — « Intelligence artificielle et société » : refonte de forme D+ (FR et EN), le lecteur d'abord

- Ordre de l'auteur : « applique D+ en français et en anglais », après deux vérifications contradictoires arbitrées
  (`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-05_ia_enrichissement_arbitrage.md` et
  `…_dplus_arbitrage.md`) et un test du premier écran (maquettes : `D:\PRO\06_PROMOTION\MAQUETTES_IA_SOCIETE_2026-12-05\`).
- Page : chapô qui part des questions du lecteur ; phrase du fil en exergue sous l'en-tête (ancre `#resultat` gardée),
  avec ceux qui supportent le report ; quatre axes ; « Comprendre » en tête de chaque question ; tableau du report,
  deux chronologies, boucle, chaîne ; vignettes de trois pages du site ; citations en exergue ; « Ce que sont ces
  textes » ; tableau du fil au second niveau ; confrontation à la recherche sur la nécessité, statuts de lecture écrits.
  Sommaire : 11 sections. Corpus inchangé (les cartes viendront du chantier du corpus).
- Organes nouveaux, réutilisables par tout dossier : `partials/fil-axes.html` (front matter `fil:` et `axes:`, appelé
  par `_default/list.html` ; libellés des axes lus dans les titres de la page), shortcodes `comprendre`,
  `tableau-report` (front matter `report:`), `chaine-etapes` (front matter `chaines:`), `vignettes-pages` (titre,
  vignette, nature et description lus sur la page visée, jetons résolus), feuille `_dossier-lecteur.scss`. Rien n'est
  rendu sans ces champs : la comparaison au build de référence ne change que les deux pages, les deux index des
  ressources (date) et les plans du site.
- Trouvé et corrigé en route : l'ancre `#resultat` passait sous l'en-tête collant au téléphone (recette) ; titre et
  détail d'une étape, libellé et valeur du tableau, accolés dans le texte du HTML (linter de langue : « décidede »,
  « reports it it ») : séparateurs ajoutés, invisibles à l'écran.
- Contrôles : build 0, `typo_build` 0, `check-all --ci` 0, liens 0, rendu et dates conformes, recette 320 à 1 600 px FR
  et EN, relecture phrase à phrase, instantanés FR 352 et EN 356 phrases, `check-relecture --strict` 0. Fiche de
  conception : section « Refonte de forme D+ ».
- Publié : `ca24a905` (rejoué sur `d963a9dd`, veille automatique), poussé sur « pousse » de l'auteur ; contrôles refaits
  sur l'état exact du commit ; déploiement 47541124810 réussi ; version servie attestée (texte identique au build
  contrôlé, FR 170 et EN 171 blocs, témoin vu ; dates au 5 décembre partout).

## 2026-12-04 — Dossier « Intelligence artificielle et société » publié (FR et EN), quatrième territoire de l'auteur

- Pages `/intelligence-artificielle-et-societe/` et `/en/artificial-intelligence-and-society/` (type `corpus`, nouveau
  bloc `ia` de l'index, page seule donc sans barre) : le fil en une phrase, une synthèse, quatre questions (nécessité,
  coûts, pouvoir, savoir) en six sections, les limites, la grille du corpus (genre, date, lien et apport de chaque
  production) et une FAQ. Relie les six textes parus en 2026 (*En attendant Nadeau*, quatre ; *Terrestres* ;
  *Sociologie du travail*), l'AWP-06, des passages d'*ANTHROPIE* et de *L'Odyssée des idées* et les pages liées du
  site. Commande `/dossier-ia-societe` de `D:\PRO` (décision de l'auteur du 04/12).
- Fiche de conception `docs/conception/intelligence-artificielle-et-societe.md` (étude préalable, fiche D0, étapes) ;
  cartes de partage et vignettes (`og_ressources_texte.py`, quatre images) ; `llms.txt` (FR et EN) ;
  `ressource.refonte: 2026-12-04` et instantanés de relecture FR et EN.
- Citations : les 44 de la page FR retrouvées mot pour mot dans les textes sources (témoin : une citation altérée est
  signalée) ; 20 phrases vérifiées sur les versions parues ; DOI résolus. Vérification contradictoire de la page
  arbitrée le 04/12 (`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-04_dossier_ia_societe_arbitrage.md`) :
  fil élargi aux six textes, titre, attributions précisées, anglais idiomatique.
- Contrôles : build 0, `typo_build` 0, `check-all --ci` 0, `audit-liens-build` 0 critique, `check-rendu-ressources` 0,
  `check-dates-build` 0, `check-relecture --strict` 0 ; recette 320-1 600 px FR et EN ; langue relue sur le texte servi.
- Publié : `9d8b4a1d`, déploiement 47404919622 (contrôle de fumée compris) ; version servie attestée le 04/12 (texte servi
  identique au build contrôlé, FR et EN ; images, index, `llms.txt` et plans du site servis).
- Reste : liens de retour vers le dossier (« À propos », fiches des publications et de l'AWP-06, pages liées, pages des
  livres) et `knowsAbout` du quatrième territoire (`data/author.toml`), avec le chantier des relations ; pilote des
  fiches de publications enrichies ; état initial de la mesure non relevé (aucune comparaison avant et après ne sera
  revendiquée).

## 2026-12-03 — AWP-04 version 2 publiée sur Zenodo (FR 10.5281/zenodo.24768004, EN 24768021) ; site aligné ; Wikidata à jour

- Nouveau titre : « Transition énergétique : les gains environnementaux résistent-ils au changement de périmètre ? » (EN
  « Energy Transition: Do Environmental Gains Hold Across System Boundaries? ») ; concepts 19269243 / 19439920 inchangés.
  Dépôt : `WORKING PAPERS/AWP-04/REVISION_V2/10_DEPOT_V2/`.
- Fiches `/awp/awp-04/` FR/EN réécrites sur la v2 (titre, description, FAQ, mots-clés et JEL du papier, DOI, PDF,
  traduction) : effet de périmètre distingué du transfert, deux périodes carbone, deux millésimes matières, objectif
  légal de productivité des matières (article 74, exemple fictif), quatre dimensions de Cigéo, tableau « ce que le papier
  établit ». Ancres publiées gardées ; trois ancres nouvelles (`#deux-comptabilites-matieres`, `#objectif-legal-matieres`,
  `#ce-que-le-papier-etablit`).
- Bibliographie `data/bibliographies/awp-04.yaml` : 35 références, 11 DOI, lues dans les sources gelées FR et EN (l'extracteur
  PDF fondait Wiedmann dans Smil et perdait 7 entrées sur ce PDF).
- Pages qui portaient la lecture de mars 2026, alignées : effet rebond (FR, EN : le rebond est une charge engendrée, non un
  effet boomerang ; ancre `#la-lecture-anthropique-un-effet-boomerang` gardée), découplage (FR, EN ; instantanés de
  relecture refaits), page de la boucle (FAQ, paragraphe de la spirale) et exemple « Environnement » : E1 recodé
  « hypothèse » dans `exemples.py` (AWP-07/REVISION_V2/21_MAQUETTE_SITE), quatre figures régénérées, textes et alt ; contrôle indépendant : sur téléphone, la marque « ? » de E1 couvrait le départ du brin spatial, déplacée en haut à gauche (`spirale.py`), seules les quatre figures énergie changent.
- `works.yaml` (v1_29), `llms.txt`, `zenodo_audit_complet.py`, `awp_short_titles.yaml` ; historique des dates de fond
  complété (effet rebond, découplage : 30/11 ; boucle : 29/11).
- Contrôles : build, `typo_build` 0, `check-all --ci` 0, `check-dates-build` 0, `audit-liens-build` 0 critique,
  `check-rendu-ressources` 0, `check-relecture` 0, audit Zenodo 0 bloquant sur 19, parité Wikidata OK.
- Wikidata : lot `Wikidata/Import_Wikidata_Laura_2026-12-03_AWP-04_v2/` (libellés v2, titres v1 en alias, descriptions,
  deux P953), lu sans écriture par QuickStatements (OK, 11 commandes), exécuté par Laura le 03/12 et relu : `lire_item.py`
  sortie 0 (révision 2577209190 ; sortie 1 avant le lot), parité Wikidata OK.
- Bibliographie du site d'AWP-07 (`data/bibliographies/awp-07.yaml`) : décrivait encore la v1 (non refaite au dépôt du
  29/11) ; reconstruite depuis les sources v2 (57 références, 33 DOI ; quatre DOI décidés le 20/11, mêmes œuvres relues).
- ORCID : mis à jour seul par DataCite ; dans le groupe français, la version affichée est celle de la v1 (« préférée » à
  changer, geste de l'auteur).
## 2026-12-02 — Relectures ciblées : lot clos ; suivi du projet de loi de finances confié à `/suivi-plf-2027`

- **Clos le 02/12** (décision de l'auteur) : 27 pages relues, publiées et attestées depuis le 29/11 ; séances du Sénat
  des 28 et 29/11 intégrées par la veille et vérifiées au compte rendu intégral. Lot rangé dans
  `D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\_ARCHIVE\relectures-ciblees-2911\`.
- **Derniers commits** (`38bba1d3`, `8abac7be`, poussés le 02/12, `b214e809..8abac7be`) : ligne des sources « des
  séances des 28 et 29 novembre 2026 » ; la veille retente deux fois une panne de réseau passagère, une panne durable
  restant signalée ; Budget 2027 et collectivités réattestées, FR et EN. Servi identique au build (191 pages,
  8 statiques) ; tickets n° 197 à 199 fermés. Veille relancée après l'échec réseau de 11 h 04 UTC : réussie, ticket
  n° 201 fermé, aucun fait nouveau.
- **`CLAUDE.md`** (principe « vérifier souvent, publier quand l'information change ») : pièce renvoyée vers l'archive du
  lot ; mise en œuvre pour la veille du PLF dite faite (`0b87b59c`, 30/11).
- **Suite** : commande `/suivi-plf-2027` de `D:\PRO`. Votes du Sénat du 2/12 (mission « Relations avec les collectivités
  territoriales », articles 83 à 87 ; II-61 change les critères de l'article 85, décrits à la main) ; vote sur l'ensemble
  du 9/12 (la garde de phase arrête alors la régénération) ; puis commission mixte paritaire, lectures et promulgation.
  Constats ouverts de la vérification contradictoire technique du 30/11 : dans la commande (veille, générateur) et dans
  `POINTS_OUVERTS_APRES_FINIR_RESSOURCES.md` (contrôle de relecture, fiche par commune).

## 2026-12-02 — « What is anthropy? » : la page anglaise passe à son tour en mise en page D

- Décision de l'auteur du 02/12/2026, après la clôture du test B (entrée suivante). Texte inchangé, repris d'`origin/main`
  après les corrections du même jour (Sachs crédité, « Anthropy Working Papers ») ; `lastmod` gardé au 02/12. Même
  composition que la page française, sans encart d'exemplaire (exemplaires Amazon.fr). Le double gabarit a atteint sa
  condition de mort : branche ancienne retirée de `layouts/quest-ce-que-lanthropie/list.html` (erreur de build si
  `editoriale` manque), styles `.anthropie-phrase` et `.anthropie-sommaire` retirés de `_components.scss` (plus aucun usage).

## 2026-12-02 — Test B clos : aucun effet détectable de la description anglaise ; référence bibliographique du livre corrigée

- **Test B** (description de `/en/quest-ce-que-lanthropie/`, posée le 13/09/2026, protocole plus bas, entrée « Test B
  posé ») : **clos par décision de l'auteur** (arbitrage du 02/12, `D:\PRO\06_PROMOTION\AUDIT_ANTHROPIE_FR_EN_2026-12-01\`).
  Sur les cinq requêtes du protocole, le CTR vaut 0,17 % en août, **0,97 % du 01 au 13/09, avant le changement**, puis
  0,96 % (14-30/09) et 0,95 % (octobre). La hausse suit le gain de position du 1er septembre (5,1 → 3,5). La référence
  du protocole (0,32 % sur trois mois) mêlait l'avant-saut et l'après-saut : la règle aurait conclu à tort à un « levier
  réel » le 13/12. **Aucun effet détectable**, ce qui n'est pas une preuve d'absence d'effet : effectifs faibles, corps
  changé sept fois et description retouchée le 06/11. **Rien à généraliser.** La description actuelle est gardée :
  elle n'a rien dégradé et nomme l'auteur. La page anglaise n'attend plus ce test (D6 : la mise en page éditoriale D peut
  lui être appliquée).
- **Référence du livre dans les bibliographies d'AWP-01, AWP-04 et AWP-07 (versions `en`)** : « ANTHROPY — Order here.
  Debt elsewhere. 606 pp. » présentait une traduction comme un titre. Google Scholar en a tiré une œuvre fantôme
  (« ANTHROPY—Order here », 4 citations). Désormais : titre original puis traduction entre crochets, « In French »,
  pagination de l'édition consultée **conservée** (606 ; 622 pour AWP-07). Les PDF déposés ne sont pas touchés.
  `data/works.yaml` (`canonical_title.en`, décision du 05/07, forme de citation des PDF anglais) n'est pas modifié :
  il ne sert qu'à l'audit ORCID. Rendu vérifié dans `citation_reference` des trois pages EN.

## 2026-12-01 — « Qu'est-ce que l'anthropie ? » : mise en page éditoriale D (FR ; EN après le test B)

- Décision de l'auteur après trois maquettes, une vérification contradictoire, B+ et trois directions artistiques
  (pièces : `D:\PRO\06_PROMOTION\_ARCHIVE\MAQUETTES_ANTHROPIE_2026-12-01\`). Texte inchangé ; sections réordonnées par des
  repères `<!--dz:…-->` que compose `layouts/quest-ce-que-lanthropie/list.html` ; schéma des trois axes en HTML
  (`layouts/shortcodes/trois-axes.html`, données `trois_axes` du front matter, organe `.figure-lecture`) ; styles
  `assets/scss/_anthropie-editoriale.scss` ; boucle anthropique non modifiée ; FAQ sur deux colonnes (organe du site),
  questions en gras sur cette page ; encart d'exemplaire ajouté (FR).
- **Page anglaise inchangée** : test B en cours (description, 13/09/2026 ; relecture trois mois après) ; le gabarit garde
  l'ancienne mise en page pour toute page sans `editoriale`, condition de mort écrite en tête du gabarit. NB : le corps
  anglais a déjà changé sept fois depuis le 13/09 (30/10 au 18/11), le test n'est plus parfaitement isolé.
- Contrôles : `check-all --ci`, typographie, liens, dates, rendu, relecture à 0 ; comparaison du build à la page servie
  (tous les blocs de texte présents, ancres présentes, témoin vu mordre) ; débordement nul à 390 et 1 280 px.
- Hors champ, existant : figure de la boucle sans pied commun (`check-rendu-ressources`, non bloquant ; figure
  intouchable) ; tiret suivi d'une virgule dans la Définition anglaise (texte non réécrit).

## 2026-12-01 — Projet de loi de finances : relevé des tournures (étape 3) et vérification contradictoire technique

- **Relevé** des 60 jetons du projet de loi de finances et de leurs gardes : 21 lacunes, dont 7 graves. Gravité 1
  corrigée : phrases sans temps (« inscrit à l'ordre du jour du Sénat du… », « le Sénat est saisi du montant
  initial ») ; calendrier, « Où en est le texte », fiche par commune et note du tableau ancrés à la dernière évolution
  parlementaire intégrée ; promesse de révision exacte ; arrêt de la régénération sur une étape non prévue (vote du Sénat
  sur l'ensemble, procédure terminée) ou sur un vote de l'Assemblée postérieur au rejet ; calendrier du Sénat confronté,
  champ par champ, à l'objet de sa séance dans l'ordre du jour archivé.
- **Vérification contradictoire en lecture seule** (31 constats, arbitrés hors dépôt). Corrigés, chacun avec un essai vu
  échouer avant correction :
  - ordre des séances (une séance bloquée arrête la lecture ; la décision la plus récente l'emporte) ;
  - citation d'orateur prise pour une décision ;
  - plage d'articles votée en bloc ;
  - article modifié ou réécrit, sur les pages et dans la fiche (montants rattachés au projet déposé) ;
  - sort d'amendement lu avant le vote de l'article ; amendement modifié au scrutin public ;
  - nouvelle lecture après rejet ;
  - crédits de la mission (ticket).
- **Workflow de la veille** : `pipefail` (sous `bash -e`, un plantage dans `| tee` passait pour un succès) ; rebase en
  conflit -> échec, et commit vérifié sur `main` ; tickets émis même après l'échec d'une étape ; les sept témoins du
  générateur rejoués à chaque passage (critère : ARRET, ni « controle ABSENT » ni « mutation inconnue »).
- **Production** : du 30/11 au soir jusqu'à la poussée de ces correctifs, la veille a planté en silence sur la séance de
  l'Assemblée du 30/11 (`TypeError`, introduit par « C renforcé »). Les pages sont restées datées du 26/11, sans phrase
  fausse.
- **Restent ouverts** : frontière de lecture par chambre ; trous de numérotation des séances ; redéploiement d'un fait
  déjà commité ; tolérance de relecture (`%s` absorbe l'objet d'un statut) ; empreinte d'instantané abîmée ; titres de
  ticket communs.

## 2026-12-01 — Extraits « voix » des fiches livres : Promesses remplacé, quatre raccords (`81849ebc`, `bbe187e9`)

- Promesses (demande de l'auteur) : la scène du médecin (ch. 1) cède la place à la scène d'ouverture (« Un soir de
  campagne… ») et à la thèse en chute (« La campagne parle le langage du mandat impératif dans un système
  constitutionnel fondé sur le mandat représentatif. ») ; ligne de carte « C'est ainsi que parle une campagne… ».
- Revue des six autres extraits avec le même critère (la scène mène à la chute, la thèse est visible, aucun départ sans
  contexte) : Dette et Livresque gardés ; raccord ajouté à Premier coup (ouverture du prologue avant « Mais suivez
  l'erreur »), ANTHROPIE FR et EN (phrase de la « facture ailleurs » avant « Qui paie ? »), Odyssée (« La presse ne
  sait pas ce qu'elle imprime » avant la chute). Option non retenue à ce jour : ouverture d'ANTHROPIE (centre de
  données) à la place d'Uruk, décision de l'auteur.
- Verbatim contrôlé contre les éditions en vente ; hugo 0, typo_build 0, check-all --ci 0 ; pages servies relues après
  déploiement. Reste nommé : l'extrait de Dette se revérifie contre la prochaine édition (`/reprise-dette`, point « Propagation (R3) »).
- ANTHROPIE tranché après vérification contradictoire (neuf extraits candidats, réponse archivée et arbitrée,
  `ENTRANTE_2026-12-01_Anthropie_accroche_arbitrage.md`) : escale « −650 Monnaie » en FR et « Coinage » en EN
  (`f3545954`), chute « La paix de l'échange se paie en chaleur et en corvées », qui sert aussi de ligne de carte.
  L'ouverture du livre (centre de données) reste l'extrait du corps de la fiche. Pages servies relues après déploiement.

## 2026-11-30 — Contrôle de relecture : valeurs tolérées, causes regroupées, instantanés à empreinte (étape 2)

- **Tolérance** : une phrase servie dont seuls une valeur ou une date changent, dans une tournure déjà relue (même
  squelette : typographie neutralisée, chiffres et mois masqués, règle du relevé du 29/11), n'ouvre plus d'issue ; elle
  est comptée. Une phrase de forme nouvelle reste signalée. Les statuts (adopté, supprimé…) viendront avec le relevé des
  tournures (étape 3).
- **Regroupement par cause** : une même tournure nouvelle sur plusieurs pages (gabarit, composant commun) ouvre une seule
  issue « Relecture ciblée (commune) » ; `--instantane-commune "PHRASE"` l'atteste dans chaque page, une fois lue.
- **Empreinte** : l'en-tête des instantanés porte l'empreinte (SHA-256) du contenu relu au lieu du commit du build, que
  les réécritures d'historique rendaient faux ; un instantané retouché sans relecture ne rend plus son empreinte et
  bloque. Les 61 instantanés à l'ancien en-tête restent acceptés jusqu'à leur prochaine relecture.
- **Témoin positif** (sept mutations, toutes vues) :
  - une valeur changée passe ;
  - un mot, un alt, un title, un texte de figure sortent ;
  - un instantané retouché perd son empreinte ;
  - une tournure commune à deux pages forme un groupe.

  Essai sur une page réelle (Budget 2027, FR et EN) : la date du prochain fait change 9 phrases, toutes tolérées ; un mot
  retiré du libellé en fait sortir 8.
- `hugo.yml` (tâche `relecture`) lit le nouveau format (pages, communes, valeurs) et ferme toute issue « Relecture ciblée »
  sans objet.

## 2026-11-30 — Veille du PLF : publier seulement ce qui change (décision de l'auteur, « C renforcé »)

- **Constat** : du 10 au 29/11, 16 publications automatiques sur 19 ne changeaient que la date, et 112 des 184
  phrases en attente de relecture venaient de cette seule veille.
- **Deux registres** :
  - `plf_votes.json` (faits, scellé) ne change plus que pour un fait nouveau confirmé. Son `etat_au` est désormais la
    date de la dernière évolution parlementaire intégrée (`veille_plf.date_evolution`), recalculée par
    `update_dette_collectivites.py` (garde, témoin `--mutation=etat_lecture`).
  - `plf_veille.json` (technique, nouveau) : frontière de lecture, séances lues, heure de la dernière lecture.
- **Workflow** : une lecture sans fait consigne le seul registre technique (`[skip ci]`), sans régénération ni
  déploiement.
- **Libellé public** : « dernière évolution parlementaire intégrée » remplace « état au » (pages FR et EN, fiche par
  commune, encart du dossier, notes des figures, cartes de partage). La date affichée passe du 27/11 (frontière de
  lecture) au 26/11 (amendement II-64 de la commission du Sénat, dernier fait).
- **Tournure intemporelle** : la phrase du délai de dépôt des amendements, qui se lisait au présent comme une
  invitation, est désormais vraie avant comme après l'échéance. Les autres bascules de temps se rapportent à la date
  affichée.
- **Péremption** (`data/sources_maj.json`, `plf-2027-etat`) : datée par la frontière de lecture (`plf_veille.json`),
  comme avant.
- **Essais** : trois tests de non-régression dans `test_veille_plf.py`, sur le vrai `passer_tout` et des pages du Sénat
  simulées :
  - vérification sans fait : registre des faits identique ;
  - page incomplète : rien ne bouge ;
  - fait confirmé : fait intégré, date au jour de la séance.

  Témoin positif : remis dans l'ancien comportement, la date suivant la lecture, deux essais échouent.
- **Figures** : seules les quatre PNG de la figure du projet de loi sont rendues sur le poste (note changée) ; le rendu
  Windows serre légèrement Inter. Les autres PNG restent celles de l'intégration continue, qui rendra tout au prochain
  fait.

## 2026-11-30 — AWP-04 : empreinte matières de la France (Eurostat) ajoutée à la fiche, FR et EN

- Générateur `scripts/update_empreinte_matieres.py` (Eurostat env_ac_mfa, env_ac_rme ; total et MF1 à MF4 ; 2010 à la
  dernière année sans imputation, 2023) ; jeu `data/` et `static/empreinte_matieres.json`, CSV ; jeton `matieres-val`
  (FR/EN) ; registre `eurostat-empreinte-matieres` ; lancé par `dette-monde.yml`. Témoin : identité RMC = extraction
  intérieure + importations - exportations (RME), chaque année ; six gardes de prose vues mordre (mutations).
- Lecture : empreinte 902 -> 836 Mt, consommation apparente 773 -> 736 Mt ; solde net des échanges (RME) entre 29 et
  34 % de l'empreinte jusqu'en 2022, 25 % en 2023 (une année ; baisse tenant surtout aux fossiles) ; minerais
  métalliques : 70 Mt d'empreinte, presque rien extrait en France, rapport de 4,9 qui ne mesure pas un déplacement.
  Test de la fenêtre : « l'écart s'est réduit » ne tenait qu'à 2023, retiré avant vérification.
- Vérification contradictoire archivée et arbitrée : `D:/CONTRE_EXPERTISE/2026-11-30_AWP04_MATIERES/` (01_ SHA-256
  `44440135…`, 02_ARBITRAGE). Refonte de la fiche en grille à quatre mécanismes : rejetée pour la fiche, inscrite
  comme chantier de recherche « AWP-04 v2 » à ouvrir sur décision de l'auteur.

## 2026-11-30 — AWP-04 : works.yaml, llms.txt et page de l'effet rebond alignés sur la fiche refondue (`bdeb490a`)

- Trois textes décrivaient encore AWP-04 par sa seule lecture de mars 2026 (rebond = « le désordre qui revient »,
  comptabilité carbone qui « masque ») : `data/works.yaml` (`abstract_short`, FR et EN ; registre, servi nulle part),
  `static/llms.txt` (l. 36), `/effet-rebond/` et `/en/rebound-effect/` (lecture anthropique et « Pour aller plus
  loin »). Lecture datée de sa version de mars 2026 et précisée par AWP-07 v2 : le rebond peut ajouter une charge
  nouvelle sans être, à lui seul, le retour d'un désordre déplacé. Journal de la page au 30/11 ; 2026-11-18 ajouté à
  l'historique de `dates_affichage.json` (entrée de journal du 18/11, fond réel, refusée au build sinon).
- Contrôles sur le commit lui-même (copie de travail séparée) : hugo 0, typo_build 0, dates 83/83, check-all --ci 0.
  Servi relu après déploiement : FR et EN, date « 30 novembre 2026 », llms.txt.
- Reste, non traité : la section « La lecture anthropique : un effet boomerang » de la même page et l'entrée « effet
  Jevons » du glossaire lisent le rebond comme un effet boomerang, au conditionnel ; compatibles avec AWP-07 v2
  (« sans nécessairement »), laissées en l'état.

## 2026-11-30 — Relectures ciblées : 27 pages relues et attestées ; veille du PLF corrigée ; plafond du DILICO retiré

- **Objet** : les phrases servies changées depuis leur instantané, signalées par les tickets « Relecture ciblée » et
  restées sans responsable (lot `06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\relectures-ciblees-2911`,
  commande `/relectures-ciblees`). Relevé du 29/11 : 137 textes nouveaux, 36 valeurs seules, 11 dates de page.
- **Veille du PLF (`25fdbdf0`, `fbd2ede3`, poussés le 30/11)** : au passage du 29/11 à 20 h 30, la veille a compté « lue,
  sans le projet de loi de finances » un morceau du compte rendu du Sénat du 28/11 (articles 31 à 37, « (À suivre) »,
  sans intitulé de point), et daté l'état au 28/11 sans les votes des articles 34 (adopté modifié), 35 (supprimé) et 36
  (réécrit). Corrigé : une page publiée par morceaux n'est plus lue et les séances suivantes attendent ; un article suivi
  hors de tout point bloque la séance. Le commit de la veille est annulé (état au 27/11, exact à sa date). Les séances des
  28 et 29/11 entreront à la publication complète de leurs comptes rendus (première partie adoptée le 29/11, scrutin
  n° 209 : 194 voix contre 119).
- **PLF (Budget 2027, collectivités ; `2976abc2`)** : état vérifié aux sources officielles. La fin de la première
  partie était donnée « le 28 novembre », alors que l'ordre du jour disait « 28 et, éventuellement, 29 » : corrigé au
  registre, avec la citation mot pour mot, et au générateur. Le relatif « dont » rattachait la suppression proposée au
  texte initial ; une phrase d'état écrite à la main a été rendue neutre (« écrêtement envisagé »), et la date d'examen
  mise en forme neutre. Points réservés depuis le 19/11 : le participe, « sa », l'épargne brute et « article 84 ».
- **DILICO (`76095530`)** : la fiche par commune citait comme droit actuel la version d'origine de l'article 186 de la
  loi de finances pour 2025, qui limitait chaque reversement au produit de la contribution de l'année ; ces mots ne
  figurent plus dans la version en vigueur depuis le 21/02/2026 (Légifrance, lue le 30/11). Citation, lien et page
  corrigés, montants inchangés ; la condition ajoutée le 29/11 sur la foi de l'ancienne version est retirée avant toute
  publication. Relevé par la vérification contradictoire du dossier du lot (réponse du 30/11, arbitrée dans le lot).
- **Seconde série du 30/11 (`6cf9dffd`, `0692de9d`, `49b908ab` ; instantanés `9049817c`)** : la réponse de la
  vérification contradictoire du dossier du lot, arbitrée point par point (vingt questions ; arbitrage dans
  `.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-11-30_Relectures_ciblees_arbitrage.md` de `D:\PRO`). Corrigés :
  référent de la suppression proposée et date d'examen « prévue » (générateur du PLF) ; Cigéo daté partout ; solaire
  (rapport calculé, non convention) et PIB à prix constants ; année des revenus de la dépense imprévue ; champ des
  repères des professeurs (lycées polyvalents compris, hors Mayotte, candidats présents, part des classes d'au moins 35
  élèves), avec un témoin de frontière à 30,0 ; calques anglais. Rejetés avec motif : formule du gabarit dette (règle
  verrouillée), « budget bill », « arbitrated in writing », « 1,36 point de pourcentage ». 23 pages réattestées ;
  contrôles 0.
- **Repères (`9f249e72`)** : aucun écart de fond. Corrigés : un accord (« was »), Cigéo daté au 29/11 après
  vérification du Journal officiel, la ponctuation et l'unité du solaire.
- **Méthode (`16f532c8`)** :
  - gabarit des pages dette : la nature des vérifications contradictoires est dite, et le « they » anglais n'est plus
    ambigu ;
  - inflation : phrases précisées ;
  - Machiavel : provenance de la grille ;
  - pouvoirs : « l'équipe de rédaction » était inexact ; la lecture est faite par un modèle de langage, sous la
    responsabilité de l'auteur, et le classement reste exploratoire ;
  - professeurs : quatre contre-analyses et non trois, exception du bouclage 2023-2024, phrase sans verbe, formule des
    gardes ; garde rendue stricte (`> 30`).
- **Attestation (`c7ce07fc`)** : 29 instantanés (« Formules du débat » compris, touchée par le gabarit), build CI ;
  Budget 2027 (FR, EN) réattestés le 30/11 ; contrôles 0 ; `check-relecture` : 0 page signalée.

## 2026-11-29 — Fiche AWP-04 étoffée (FR, EN) après deux vérifications contradictoires ; AWP-06 et AWP-07 retouchés

- AWP-04 : architecture réduire / déplacer / engendrer ; empreinte lue dans le jeu Insee (`empreinte-val`, `date_suit`),
  formulations indépendantes du sens des jetons ; Insee Analyses n° 126 ; parts minières datées (AIE, ETP 2023 : 70 / 60 / 90 %,
  le 70 % d'extraction chinoise du papier était faux) ; Cigéo selon l'arrêté du 30/03/2026 ; écart entre comptabilités non
  présenté comme preuve ; rebond distingué du retour (AWP-07 v2) ; trois critères ; journal. Dossier et arbitrages :
  `D:\CONTRE_EXPERTISE\2026-11-29_AWP04_FICHE\`.
- AWP-06 (FR, EN) : « dette future inéluctable » remplacée (charge future difficile à défaire) ; `lastmod` 29/11.
- AWP-07 : bloc bibliographique, ligne « Version 2 — 29 novembre 2026 » (`version`, `version_date`, `layouts/awp/single.html`).
- Contrôles : `check-all --ci` 0, build, `typo_build` 0, `check-dates-build` 0 ; texte construit relu FR et EN.

## 2026-11-29 — Langue : lexique au début du CM2 (point A16), ajouté sur décision de l'auteur

- **Ajout** : la DEPP suit depuis 2024 la recherche de synonymes et de mots de la même famille au début du CM2
  (Repères CM2) : 73,8 %, 73,9 % et 72,8 % des élèves en maîtrise satisfaisante de 2024 à 2026. La page donne ses deux
  lectures : stable de 2024 à 2026 (sept compétences de français sur neuf), en baisse d'environ un point de 2025 à 2026 ;
  sans l'académie de Toulouse (3,4 % des réponses saisies), 0,9 point, sous son seuil de commentaire, avec sa propre
  lecture (« confirment les tendances »). Corps, question fréquente, synthèse du vocabulaire, méthode, sources, en-tête des
  sources et « Réutiliser ».
- **Chaîne** : DT 2026-E23 et RERS 2025 lus par ancre (`extrait_complement.py` du dossier de recherche) ;
  `scripts/sources_langue_eleves/extrait_complement.json` et son empreinte ; `update_langue_eleves.py` : 73 gardes (deux
  nouvelles), jetons, lignes du CSV, quatre mutations vues mordre.
- **Relecture** : agent séparé contre les pièces, deux passages ; deux P1 (bases de calcul mêlées, lecture de la DEPP
  omise) et les P2 corrigés. Au passage : en CM1, « ont une maîtrise satisfaisante » (ce que mesure la DEPP) ; saisie très
  partielle des réponses de Toulouse au CP, au CM1 et au CM2 ; Note 16.38 dans l'en-tête des sources.
- **Contrôles** : `check-all --ci`, build, `typo_build`, liens, rendu, dates : 0 ; langue des phrases nouvelles : 0 ;
  phrases citées par le lot LANGUE-F2 du 01/12 : intactes ; instantané de relecture refait ; module de mise à jour :
  échéance du 30/11/2027 réécrite. Fiche : `docs/conception/les-eleves-maitrisent-ils-moins-bien-la-langue-francaise.md`.

## 2026-11-29 — Audit des liens du build : 53 % des liens n'étaient pas examinés ; corrigé, témoin ajouté

- **Défaut** : `scripts/audit-liens-build.py`, bloquant dans `hugo.yml`, consommait les 160 caractères qui suivent
  chaque `</a>`. Comme `finditer` reprend après eux, aucun lien ouvert dans cet intervalle (menus, listes, cartes)
  n'était examiné : 6 122 liens sur 11 504, sur 182 pages. Trouvé en clôturant la relecture hors prose (session
  pro-cc).
- **Correction** : la fenêtre devient un regard avant, et tous les liens sont examinés. Sur le build de `9d9899b3` :
  0 casse et 0 ancre manquante, y compris sur les liens jusqu'ici sautés. Aucun défaut n'était caché, et les
  « liens 0 » des publications récentes restent vrais.
- **Signal UX** (lien d'une page anglaise vers une page française sans mention) : la fenêtre « juste après » se mesure
  désormais en texte visible (160 caractères), et non plus en HTML, balises comprises. Les cinq livres de
  `/en/books/` portent « in French » dans leur carte : 0 signal, contre 5 avec l'examen complet et l'ancienne fenêtre.
- **Témoin `--temoin`** (deux mutations en mémoire, build intact) : une casse posée sur un lien de l'accueil que
  l'ancienne expression sautait est détectée ; retirer les mentions « in French » de `/en/` fait apparaître cinq
  signalements.
- **Hors champ** : `smoke-production.py` n'est pas concerné, car son expression s'arrête au `href`.

## 2026-11-29 — AWP-07 version 2 publiée sur Zenodo (FR 10.5281/zenodo.24650321, EN 24650322) ; site aligné

- Décision de l'auteur (29/11) : dépôt sans attendre le retour de Bob Jessop ; rien de sa correspondance privée dans le
  papier (remerciement, citation de son courriel sur Polanyi, « signalé par » retirés) ; ses textes publiés restent cités.
  P6 devenue proposition conditionnelle (révision du 30/10). Dépôt : `WORKING PAPERS/AWP-07/REVISION_V2/39_DEPOT_V2/`.
- Fiches `/awp/awp-07/` FR/EN réécrites sur la v2 (elles résumaient la v1 : retour présumé, transmutation donnée pour
  explication de la non-imputation, « deux corollaires », amiante codé selon la v1) ; DOI, enregistrement, PDF,
  traduction. Page de la boucle : DOI de version, plus de renvoi à une révision en cours (journal, `lastmod`).
  `llms.txt`, `works.yaml` (v1_28), `zenodo_audit_complet.py` ; historique des dates de fond de la page de la boucle
  complété du 13/11 (ancien `lastmod`, date de son entrée de journal).
- Contrôles : build, `typo_build` 0, `check-all --ci` 0, `check-fiches-registre` 0, audit Zenodo 0 bloquant sur
  19 records (verbatim canonique ajouté aux deux descriptions, métadonnées seules).
- Wikidata : deux P953 (v2 FR et EN, avec P407) ajoutés à Q140446195, relus par l'API (révision 2576065660),
  `check-wikidata-registre` OK ; dossier `Wikidata/Import_Wikidata_Laura_2026-11-29_AWP-07_v2/`.
- Ménage du chantier : l'entrée « Boucle anthropique » du glossaire (FR, EN) disait encore suivre « la version révisée,
  non encore déposée » d'AWP-07 ; elle renvoie à la version 2 (journal, `lastmod` 29/11, 18/11 ajouté à l'historique des
  dates de fond). Build, `typo_build` 0, `check-all --ci` 0, `check-dates-build` 0.

## 2026-11-29 — Figure de la boucle anthropique : V3-C en production (FR, EN, ordinateur et téléphone) — poussée (`dc018136`), servie et attestée (20 figures identiques aux fichiers locaux ; liste du téléphone présente sur les trois pages)

- Conception arbitrée en cinq tours (`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-11-2*_Boucle*_arbitrage.md`) :
  frontière V ici / ailleurs, E4 sur V, trois brins (axes) sur E1 → E2, axe hors du périmètre en gris clair continu sans
  pointe, régime fossile hors de la boucle, point animé supprimé, « fédérés » retiré de E1′, Rome E2 recodé (auteur, 29/11).
- Générateur `WORKING PAPERS/AWP-07/REVISION_V2/21_MAQUETTE_SITE/spirale.py` (+ `exemples.py`) : `--site` copie les 20 SVG
  et écrit `data/boucle_libelles.json`. Téléphone (décision de l'auteur, 29/11) : texte secondaire dans une liste HTML sous
  l'image (`.boucle-tel`), pour 12 px affichés à 320 px. Ordre des boutons : numérique, dette, environnement, Rome.
- Verrou `check-figures.py` : `static/img/figures/` entre dans son champ (la spirale y échappait, 3 à 10 défauts par
  figure en ligne) ; largeurs servies mesurées (680 → 705, 508 → 320). Limite déclarée : R2 ne mesure pas un trait qui
  traverse un texte (les contrôleurs l'ont fait au rendu).
- Contrôles : `check-all --ci` 0 ; build ; `typo_build` 0 ; recette 390 et 1280 px FR/EN, chaque bouton, débordement 0 ;
  deux contrôleurs indépendants, cinq passages, dernier sans défaut bloquant ni gênant sur les figures.
- Retouche du même jour (demande de l'auteur) : légende, clé et liste du téléphone définissent le retour précoce (AWP-07
  v2, D8 : retour avant toute saturation, sans changement d'état) et l'arrêt du transfert (C1 : de E2 à E5, sans
  saturation) ; légende, clé et textes des lectures alignés sur la largeur de la figure (plafond de 720 px retiré :
  1216 px sur grand écran). Recette 390, 1280 et 1920 px, FR et EN, débordement 0 ; `check-all --ci` 0 ; SVG inchangés.

## 2026-11-28 — `/comment-lecriture-a-transforme-la-pensee/` : reprise de fond et de forme (FR, EN)

- Pièce « Ecriture.txt » arbitrée (`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-11-28_Ecriture_arbitrage.md`).
- Traçabilité en tension apparente avec *Phèdre* 275b-c (non plus « à rebours ») ; objection de 275e (le discours qui ne
  sait pas à qui parler) que les six critères ne reprennent pas ; pluralité bornée aux passages examinés ; FAQ des Vaï ;
  Risko et Gilbert (2016) par Du et Yuan ; liens DOI et Perseus ; chapô réécrit ; trois cartes (variante
  `.cartes-paire--trois`, `_ressource-relief.scss`) ; grille de sept questions ; séance précisée.
- Contrôles : `check-all --ci`, build, liens, rendu, dates, recette 320-1 600, relecture du texte servi, instantanés.
- Forme : maquette B consolidée (face-à-face écrit / IA, deux exergues, grille sourcée, citation du livre en exergue ;
  `_ressource-relief.scss`, exemption de liste dans `_typography.scss`), arbitrée sur trois maquettes
  (`D:\PRO\06_PROMOTION\MAQUETTES_ECRITURE_PENSEE_2026-11-28\`) ; premier écran testé par deux lecteurs simulés.

## 2026-11-26 (soir) — Passe de forme : France Travail (A5) et Langue (A15)

- `/comment-savoir-si-une-promesse-est-tenue/` (FR, EN), figure « règle » et jeu : la série porte le nom que lui donne la
  Dares (« hors bénéficiaires du RSA et hors jeunes en parcours ») ; jeunes en parcours définis (CEJ, Pacea, AIJ), sigles
  développés, « Autorité de la statistique publique » en toutes lettres ; anglais « seasonally and working-day adjusted ».
  Aucun nombre ne change (`update_promesses_mesurer.py`, 11 gardes ; deux contrôleurs indépendants, trois passages).
- `/les-eleves-maitrisent-ils-moins-bien-la-langue-francaise/` : la lecture à côté de la figure « plaisir » repasse sous
  le seuil de la mise en page figure-lecture (+67 px pour 150), sans changer une phrase.
- Points A5 et A15 de `D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\POINTS_OUVERTS_APRES_FINIR_RESSOURCES.md`.

## 2026-11-26 — Lot `corrections-radar-2411` : les dix points restés ouverts, publiés (FICP, `/premier-coup/`, Langue, médecine générale)

- Origine : contre-expertise externe `PRO-20261126-121229` (arbitrage dans `D:\PRO\.claude\external-audits\ARBITRATIONS\`)
  et décisions de l'auteur du 26/11 ; détail et motifs : `D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\corrections-radar-2411\A_ARBITRER.md`.
- `/combien-de-temps-une-erreur-reste-inscrite/` : FICP (« en principe », répartition des responsabilités après cession,
  droits de rectification et d'effacement, ordre des recours, autres usages du fichier, tableau). `/premier-coup/` :
  encadré FICP (déclaration distinguée de la radiation, durées rapportées au code et à l'art. 8 de l'arrêté).
- `/les-eleves-maitrisent-ils-moins-bien-la-langue-francaise/` : frise jusqu'au millésime 2026, douze mesures
  (`update_langue_eleves.py`, garde nouvelle) ; correction centralisée de la dictée au chapô et dans la figure ; PISA
  sur ordinateur « en France ». `/une-promesse-peut-elle-produire-ses-effets-en-cinq-ans/` (FR, EN) : postes d'internat
  au chapô et dans la synthèse ; leçon du cas en fin de synthèse.
- Contrôles : `check-all --ci`, build, liens, rendu, dates, langue ; premier écran (L, M) ; figures : deux contrôleurs
  indépendants ; phrases citées par les envois armés présentes.

## 2026-11-21 — Bibliographies des AWP déclarées (chantier graphe, `/reprise-graphe`)

- `data/bibliographies/awp-0{1..9}.yaml` : 259 références (FR et EN, tirées des PDF servis), 92 DOI cités ou vérifiés
  chez Crossref et relus ; `head.html` émet `citation_reference` et le JSON-LD `citation` (18 fiches attestées en ligne).
- Zenodo : 18 dépôts AWP portent les liens « cites » vers ces DOI (149 ajoutés, métadonnées seules, accord de l'auteur) ;
  `zenodo_audit_complet.py` : 0 bloquant.
- Procédure : `docs/CHECKLIST_AJOUT_AWP.md` § 4 bis ; état et mesure (OpenAlex au 20/12) :
  `D:\PRO\06_PROMOTION\WIKIDATA_GRAPHE_DIFFUSION_2026-11-20\ETAT.md`.

## Bilan 2026-05-13 — Chantier diffusion clos

Synthèse des 4 axes de diffusion exécutés en mai 2026 ; le chantier est désormais clos pour la durée de la fenêtre GEO/diffusion 90 jours.

1. **Wikidata** : Phase A + B + C exécutées (lots `Lalut-Anthropie-PhaseA/B/C-2026-05-12/13`). 6 items AWP créés (`Q139771989` à `Q139771994`). Correction DOI Option B effectuée (12 suppressions manuelles). Script Python d'automatisation v1.0 dans `Wikidata/scripts/` (fetchers Zenodo/Crossref/OpenLibrary + generators awp/article/book + validators garde-fous P9934/P407).

2. **SocArXiv** : 6 AWPs déposés sur `osf.io/ymkpj`. DOIs SocArXiv liés en P953 sur les 6 items AWP Wikidata. Profil OSF `ymkpj` rattaché à `Q138909233` (Stéphane Lalut) via P973.

3. **OpenLibrary** : 6 fiches livre + page auteur enrichie. Author ID `OL16378291A` (doublon `OL16378292A` fusionné par OL le 26/08/2026). Work IDs canoniques **au 26/08/2026** : Livresque `OL45424544W`, L'Odyssée `OL45424562W`, ANTHROPIE **`OL45424564W`**, Dette Publique **`OL45424599W`**, Premier coup `OL45876839W` — OL a fusionné les 3 paires d'œuvres en gardant, pour ANTHROPIE et Dette Publique, l'inverse de ce que Wikidata pointait (`OL45424565W` et `OL45424600W` sont devenus des redirections). **P648 corrigé des deux côtés**, vérifié à la source le 28/08/2026 (`Q138827344` → `OL45424564W`, `Q138910896` → `OL45424599W`). ASIN broché posé en identifiant `amazon` sur les 6 éditions canoniques, liens URL Amazon retirés des works (remarque OL). **Soldé par OL le 01/09/2026** (ticket Zendesk 1605786) : les 3 paires d'éditions au même ISBN (`OL61896251M/252M`, `OL61896276M/277M`, `OL61896316M/317M`) ont été **supprimées et non fusionnées** — OL ne sait pas fusionner des éditions, un doublon d'édition se demande donc en *suppression* ; les liens d'autorité sont passés en `remote_ids` sur la fiche auteur (`wikidata` / `viaf` / `goodreads`, révision 4, vérifiée à la source le 03/09), et le 403 d'août était un **faux positif** du durcissement de sécurité OL, non intentionnel. **Reste ouvert au 09/09/2026, revérifié à la source ce jour** : `OL45424565W` est un `/type/redirect` vers `OL45424564W` dans la donnée depuis le 26/08 (14:21 UTC), mais **subsiste dans l'index Solr** — `search.json?q=author_key:OL16378291A` rend `numFound = 6` dont ce work à **0 édition**, et la page auteur publique affiche « 6 works ». Les deux redirections sœurs de la même fusion (`OL45424600W`, `OL45424545W`) sont, elles, correctement désindexées (`numFound = 0`) : **un seul réindex manqué, pas un comportement normal de redirection**. Réindexation demandée le 03/09, **non traitée dans la réponse OL du 07/09**. Statut *Librarian-In-Training* (candidature du 22/08) : toujours pas accordé — OL répond le 07/09 que les candidatures sont revues « as time allows ».

4. **Externe** : BnF dépôt légal régularisé, Bing Webmaster Tools configuré (import Google Search Console + sitemap), GitHub Actions IndexNow + Wayback Machine opérationnels (commit `ab86532`).

**Phrase de pilotage maintenue** : *« la prochaine preuve viendra des tiers ».*

**Statut final** : chantier diffusion clos. Aucune action structurelle prévue pendant les 90 jours GEO/diffusion. Actions résiduelles passives :
- Laura exécute le batch 16 OpenLibrary (~24h)
- Stéphane fusionne les 2 doublons OpenLibrary après obtention du statut LIT (~1-2 semaines)
- Surveillance Bing Webmaster Tools « AI Performance » + log mensuel Wayback Machine (`Wayback/archive-log.md`)

## Mise à jour 2026-05-13 — Workflows IndexNow + Wayback Machine

- **`.github/workflows/indexnow.yml`** : notification temps réel à Bing/Yandex
  après chaque push touchant `content/**`, `data/**`, `layouts/**`, ou la config.
  Sécurité supplémentaire : run hebdomadaire le lundi.
  La clé IndexNow est détectée dynamiquement depuis `static/<key>.txt`.

- **`.github/workflows/wayback-archive.yml`** : archivage mensuel (1er du mois,
  6h UTC) de toutes les URLs du sitemap sur Wayback Machine. Log cumulatif
  committé dans `Wayback/archive-log.md`.

Les deux workflows sont indépendants. IndexNow se déclenche à chaque push
significatif (notification immédiate). Wayback s'exécute mensuellement
(archivage long terme).

**Status** : workflows créés, non encore poussés en production. Stéphane
valide visuellement les YAML avant push manuel.

**Premier test recommandé** : déclencher manuellement chaque workflow via
l'onglet Actions du repo GitHub après push, pour vérifier que la chaîne
complète fonctionne sans attendre le prochain push naturel ou le 1er du mois.

> **À lire avant** : toute intervention sur le site, technique 
> ou éditoriale. Décrit l'état architectural, les doctrines 
> en place, les chantiers en cours et les chantiers reportés.
> Dernière mise à jour : 2026-11-04.
> **Règle de fraîcheur** : l'état écrit suit l'acte — toute session qui
> exécute met à jour ce log ET les statuts des registres/backlogs touchés
> dans la même session. Un statut périmé vaut défaut : il provoque la
> re-exécution de l'acquis ou l'abandon de travaux crus « déjà faits ».

## 0. Log chronologique

### 2026-12-17 (suite) — Mise en page des ressources terminée : grille sur toutes les ressources, figures sur tablette

- Consigne de l'auteur : « corrige le défaut tablette des figures et fais ce qu'il faut faire pour finir proprement ce
  chantier ». Grille `grille-donnees` étendue à toute page de ressource rangée dans un bloc (Promesses, Chiffres et règles,
  notions, Idées et méthode, Intelligence artificielle, Pour enseigner), sauf les pages littéraires (escales, rubrique) ;
  paires composées dans les dossiers Promesses et Chiffres et règles (FR et EN) ; pages de texte en pleine largeur.
- Tablette (601 à 899 px) : version téléphone des figures à 366 px (`--figure-tel-max`) au lieu de 460 : textes à
  16,5 px au lieu de 20,7, cascade de la page Dette à 784 px de haut au lieu de 986. Bascule vers la version détaillée
  inchangée à 900 px (786 px requis, 32 de moins dans un repli).
- Motifs du fond masqués dans la zone du bloc de 1 200 px, comme dans la maquette de référence de l'auteur.
- Paires : 79 en français, 50 en anglais sur l'ensemble des pages (compositions Promesses et Chiffres et règles par deux
  agents Fable 5.2, relues ; 2 retirées sur le sens, les autres retirées au-delà de 2,7 lignes d'écart mesurées).
  Outils rangés dans `scripts/` : `grille_paires.py`, `grille_transposer_en.py`, `grille_recette.py`.
- Défauts antérieurs trouvés par la recette et corrigés à la racine : trois DOI de la page Intelligence artificielle
  sortaient de l'écran à 320 px (`overflow-wrap: break-word` sur le texte des pages) ; la source anglaise de l'en-tête du
  budget communal débordait à 601 px (troncature avec points de suspension à toutes largeurs, et non plus sous 600 px).
- Recette finale : 80 pages × 13 formats (1 040 mesures) ; aucun débordement après correction, aucun plafond, textes des
  figures de 12,1 à 16,5 px, paires à 2,7 lignes d'écart au plus, 76 caractères par ligne en médiane dans les paires ;
  check-all --ci, liens, dates, balisage visible : 0.

### 2026-12-17 — « Une grille, deux compositions » : dossiers Dette (questions et prolongements, FR et EN) et École

- Règle de l'auteur (pièce `ENTRANTE_2026-12-17_regle_cc_0a406aef.pdf`, maquette `…dette_pleine_largeur_ded15b53.html`),
  écrite dans le `CLAUDE.md` (section du même nom). Classe `grille-donnees` (gabarit `_default/list.html`, blocs `dette`
  et `ecole`), `_grille-donnees.scss` : bloc de 1 200 px par requête de conteneur ; paires 564 + 72 + 564 ; duo
  792 + 40 + 368 ; empilé en dessous.
- Paires déclarées dans les 27 pages (`<div class="paire">`), composées une à une, texte contrôlé identique au caractère
  près (`paires_md.py`) ; page Dette FR et EN : composition de la maquette de l'auteur (3 coupes, 3 duos, 8 paires ; en
  anglais, le duo Conjoncture garde un seul paragraphe, 181 px de dépassement sinon). Compositions et paires retirées
  (écart de 3 lignes ou plus), avec leurs motifs : `06_PROMOTION/DIRECTION_ARTISTIQUE_2026-12-16/COMPOSITIONS/`.
- Contrôles : `check-all --ci` 0 ; liens, rendu, dates, balisage visible 0 ; relecture attestée identique à la version en
  ligne ; recette `mesurer_grille.py`, 27 pages × 11 formats (297 mesures : aucun débordement, aucun plafond, textes des
  figures à 12,1 px au moins, écart des paires 2,7 lignes au plus ; trois paires anglaises retirées à 3 et 4 lignes) ;
  zoom 200 %, clavier, impression A4 (empilé).
- Défaut trouvé par la recette, ANTÉRIEUR et corrigé : la précision du troisième repère de la page Professeurs
  (62 caractères, `white-space: nowrap`) sortait de sa colonne, et de l'écran entre 1 100 et 1 330 px (débordement
  horizontal constaté sur la page en ligne) ; `.reperes-page__precision` en bloc en ligne (`_ressource-relief.scss`),
  vérifié sur les huit pages à repères, 48 mesures.

### 2026-12-16 (soir) — Rubrique : mesure de lecture à 33,5 rem, vers, couverture ; arbitrage sur la largeur du texte

- Compte exact des caractères par ligne (ligne par ligne) : escale 536 px médiane 74 ; rubrique 680 px 92,5 ; dette
  1 216 px 169. Rubrique passée à 33,5 rem (médianes 74,5 et 73,5), feuilles alignées sur l'axe du texte ; vers en blocs
  avec retrait de continuation (`<br>` masqué conservé) ; couverture du bloc du livre inclinée (-3°, comme l'accueil).
- Arbitrage `ENTRANTE_2026-12-16_largeur_lecture_arbitrage.md` : grille texte / large, repères à gauche, duo figure-lecture
  selon la place, plafond 1 440 px, motifs aux marges ; à éprouver sur quatre maquettes (César, Dette, Citations, feuille
  morte) avant toute généralisation (direction artistique, étape 2).

### 2026-12-16 (soir) — Rubrique « D'une citation à l'autre » : deuxième page, « Que lit-on après Alphonse Daudet ? »

- Page `/que-lit-on-apres-alphonse-daudet/` sur le modèle de la rubrique : Daudet (k1399) → Tailhade (k1400), recopiés
  depuis l'EPUB en vente (p. 206-207) ; seconde ligne *Vitraux* sous Tailhade seulement (l'attribution de Daudet nomme
  déjà le recueil ; règle 4 de la rubrique affinée dans le `CLAUDE.md`) ; volets : la lettre de Daudet autour de la
  citation, les tercets du sonnet ; sources Wikisource (Charpentier 1895, Vanier 1891, p. 52-53). Vérification
  contradictoire arbitrée (Citations-08) ; lecture d'auteur en version 2, soumise à l'auteur.
- Logique d'image `suite` à deux ou trois citations ; bande des rubriques régénérée (54 images, seule zone modifiée) ;
  liens réciproques avec la première page (« Lire aussi ») et depuis la page de méthode.
- Contrôles : `check-all --ci` 0, build et contrôles du build 0, recette des deux pages OK, essai du script OK,
  LanguageTool 3 fausses alertes (textes cités), relecture et instantanés.

### 2026-12-16 (soir) — « Que devient la feuille morte ? » : liseré, œuvre sous chaque citation, modèle de la rubrique

- Feuille blanche par citation (`bb212355`), puis liseré intérieur bleu ardoise (`--color-link`) et seconde ligne
  `.suite-oeuvre` (l'œuvre, ajoutée par le site, sous l'attribution imprimée dans le livre) ; phrase d'explication dans
  « Sources ». Arbitrage `ENTRANTE_2026-12-16_livresque_citations-07_arbitrage.md`.
- `CLAUDE.md` du site : section « Rubrique « D'une citation à l'autre » — modèle de la rubrique » (six règles).
- Contrôles : recette, essai du script, `check-all --ci`, contrôles du build : OK.

### 2026-12-16 (fin d'après-midi) — « Que devient la feuille morte ? » : ancres, lien vers l'index, ligne Kindle

- `suite-citations.js` : une ancre de la partie masquée (`#lecture`, `#sources`, volets) dévoile puis conduit sous
  l'en-tête, à l'ouverture et sur `hashchange` ; « Toutes les ressources » (`ressource-retour`) masqué jusqu'à la
  dernière citation. Arbitrage `ENTRANTE_2026-12-16_livresque_citations-06_arbitrage.md`.
- `appel-livre`, mise en page d'achat : « Kindle : disponible » / « Kindle: available » quand la fiche n'a pas de prix
  Kindle (le mot restait seul) ; tournure attestée (8 pages anglaises).
- Contrôles : `check-all --ci` 0, build et contrôles du build 0, recette OK, essai du script OK.

### 2026-12-16 (après-midi) — « Que devient la feuille morte ? » : corrections après vérification de la page servie

- Bloc du livre dans la partie dévoilée avec la dernière citation (il apparaissait avant Verlaine) ; « Tout afficher » ;
  option de gabarit `colonne_lecture: true` (`list.html`, classe `page-lecture`, 42,5 rem centrés à partir de 1 100 px,
  mesure des escales) ; surtitre, `nature`, paragraphe. Arbitrage `ENTRANTE_2026-12-16_livresque_citations-05_arbitrage.md`.
- `appel-livre` : « Sommaire, extraits et recensions » seulement si la fiche déclare `reviews` (une fiche sur six), sinon
  « Sommaire et extraits » / « Contents and excerpts » ; tournures attestées (22 et 8 pages).
- `/citations-celebres-verifiees/` : marge d'ancre de l'encadré « atelier » (ancres sous l'en-tête à 320 et 390 px).
- Contrôles : `check-all --ci` 0, build et contrôles du build 0, recette OK, essai du script OK.

### 2026-12-16 (midi) — Livresque des mots : rubrique « D'une citation à l'autre », première page

- Page `/que-devient-la-feuille-morte/` (FR seul, `corpus`, bloc `citation-a-l-autre`, `rang` = ancre EPUB k2796) :
  Stendhal → Verlaine → Vigny, recopiés par script depuis l'EPUB en vente (p. 393-394), lecture de l'auteur approuvée
  (version 3), deux volets (strophe coupée de Verlaine, suite du *Cor*), sources Wikisource. Fiche :
  `docs/conception/que-devient-la-feuille-morte.md` ; arbitrages `ENTRANTE_2026-12-16_livresque_citations*`.
- Organes nouveaux : shortcode `suite-citations`, `static/js/suite-citations.js` (amélioration progressive ; essai
  pas à pas, ancre `#k2798` à 96 px, sans script : OK), `_suite-citations.scss`, logique d'image `suite` dans
  `og_ressources_figures.py` (`Libelles.page_bloc`). Bloc `citation-a-l-autre` dans `content/ressources/_index.md` :
  la bande des rubriques change sur 51 images (seule zone touchée, mesurée).
- Page de méthode du livre : section `#d-une-citation-a-l-autre` (page d'ouverture de la rubrique, sans page propre).
- Contrôles : `check-all --ci` 0, Hugo 0, liens, dates, rendu, balisage visible, relecture (instantané), recette
  320-1600 OK, LanguageTool 1 fausse alerte.
- Publié (`a209a7ab`, déploiement 49817775375) ; version servie attestée : citations = EPUB mot pour mot, témoin en échec.

### 2026-12-16 (fin de matinée) — Titres : « Anthropie » retiré hors des pages du concept ; effet rebond

- `head.html` : « — Anthropie — Stéphane Lalut » seulement pour les working papers, le bloc `notions` et
  `titre_anthropie: true` (série AWP, livre *ANTHROPIE*, FR et EN) ; ailleurs « — Stéphane Lalut ». Relevé avant/après
  sur le build : 225 pages, **171 titres changés**, aucun ne garde « Anthropie », aucune double signature ; les 38 pages
  du concept inchangées.
- Effet rebond : `titre_balise` FR « Effet rebond : définition, et quand il devient un paradoxe de Jevons », EN
  « Rebound effect vs Jevons paradox: when efficiency gains backfire » (requêtes relevées dans Search Console, 28 jours).
- Coût de la dette : diagnostic de la perte de citations Bing clos sans anomalie (relevé J+60, § 7) ; titre selon la
  règle commune. Règle écrite dans `CLAUDE.md` (section « Titres pour les moteurs »).
- Build de la CI, `typo_build`, balisage visible, `check-all --ci` : 0 défaut.

### 2026-12-16 (suite) — Escales : titres pour les moteurs sur toute la collection, et pour les suivantes

- Décision de l'auteur (16/12) : les titres pour les moteurs aussi pour les escales déjà en ligne et à venir ; la
  seconde série prévue à J+28 est faite tout de suite (la comparaison échelonnée est abandonnée). Escales 141, 233,
  250 : `titre_balise` et description (titres arbitrés dans PRO-20261216-062706).
- Repli du gabarit (`head.html`) : un extrait (`extrait:`) sans `titre_balise` ne porte jamais « Anthropie » ; essayé
  en retirant le champ de l'escale 141 (titre servi sans « Anthropie »), puis restauré.
- `creer_escale.py` (06_PROMOTION) refuse des paramètres sans `titre_balise` conforme ou dont la description commence
  par « Texte intégral » ; trois témoins arrêtés, un cas conforme passe (copie de l'outil qui n'écrit rien).
- Build de la CI, `typo_build`, balisage visible, `check-all --ci` : 0 défaut.

### 2026-12-16 — Escales : titres pour les moteurs (première série)

- Champ `titre_balise` (`layouts/partials/head.html`) : titre complet pour les moteurs, signature comprise ; le H1,
  `og:title` et `citation_title` gardent le titre du chapitre. Décision de l'auteur (16/12) : « Anthropie » seulement
  sur les pages du concept ; le sujet nommé en tête. Deux contre-expertises arbitrées (PRO-20261216-052543, -062706).
- Escales 136 (Victor Hugo en exil…), 170 (Marc Bloch, Lucien Febvre et les Annales…), 58 (Gutenberg, l'imprimerie…) :
  titre et description. Seconde série (141, 233, 250) 28 jours après la mise en ligne, titres arbitrés dans
  PRO-20261216-062706. Build de la CI, `typo_build`, balisage visible, `check-all --ci` : 0 défaut ; autres pages
  inchangées (témoins Flaubert, coût de la dette).

### 2026-12-14 (soir) — Cartes conceptuelles : restes tranchés (fond, bord de l'image, exceptions bornées)

- Vérifié que la règle vaut pour les figures à venir : toute constellation et tout schéma passent par l'un des deux
  générateurs, dont le contrôle refuse d'écrire une figure en défaut ; leurs témoins s'exécutent à chaque commit (porte
  des outils, crochet pre-commit : elle a refusé un commit de `og_ressources_figures.py` le 11/12) ; aucun autre schéma
  à nœuds sur le site (les SVG de `static/img` sont des graphiques de données, sous `check-figures`). 250 escales du
  livre : 0 image en défaut.
- Tranchés, sans décision nouvelle de l'auteur : fond blanc opaque des figures en ligne (règle du 11/11/2026 et
  direction « Constellation ») ; texte à 12 unités au moins des bords latéraux (`MARGE_CADRE`), d'où la coupe à son
  trait d'union d'un mot trop large (« Proto- / cuneiform ») et trois figures de pages de texte rentrées (grille de
  littérature recentrée, dernier âge du Registre, graduation « 40 ans ») ; exceptions bornées au meilleur écart tenable
  (« Pouvoir », 0,10 corps ; « L'écriture » en anglais, 0,15) ; écart de 2 px à la sortie de l'anneau au téléphone le
  plus étroit, gardé (seul remède : faire partir les branches du bord de l'anneau, ce qui change l'identité).
- Contrôles : constellations 0 défaut sur 65 (mesure indépendante), `check-all --ci`, build, rendu, dates, liens,
  balisage à 0.

### 2026-12-14 — Correction graphique des cartes conceptuelles : arcs, nœuds, branches, libellés

- Défaut signalé par l'auteur sur `/comment-lecriture-a-transforme-la-pensee/` : l'arc vers « Sūtra du Diamant »
  traversait le cercle de « Platon, le Phèdre ». Racine dans le générateur commun `scripts/og_escales.py` : tangente de
  départ commune à toutes les branches d'un côté, repère du milieu dans le couloir de la branche basse, contrôle qui
  écartait tous les nœuds. Mesure indépendante (navigateur, SVG produit, encre des textes), 65 figures : avant, 38 avec un
  arc qui frôle ou traverse un nœud étranger (jusqu'à −15 unités), 63 avec des branches confondues ; après, 0.
- Correction : angles de départ côté par côté (`departs`, résolution exacte, 16° entre voisines, plafond qui contourne le
  libellé central), un seul tracé (`arc`) pour escales et idées, recherche de mise en page en produit complet (écarts,
  descentes du libellé, centre à 0,40 ou 0,46, colonne droite, palier de secours), contrôle complet (`Dessin.defauts` :
  nœuds étrangers, branches, texte à 8 unités, blocs de libellés), figure de page au téléphone à hauteur adaptée,
  exception déclarée `TOLERANCES_AIR` (vignette téléphone de « Pouvoir »), témoins étendus.
- Même classe dans `scripts/og_ressources_figures.py` (flèches parties confondues : schéma de l'anthropie, « Dette
  technologique ») : `departs_etages`, `eventail`, contrôle `defauts_arcs_rognes`, témoin étendu ; 54 autres images
  inchangées à l'octet. Une régression introduite en cours (format des arcs partagés) trouvée et corrigée avant commit.
- Deux contrôleurs indépendants (géométrie, lecture du rendu) : aucun défaut bloquant ; leurs constats gênants traités
  (arc trop près de « Escale 250 », libellés serrés de « Pouvoir » au téléphone, flèches de l'anthropie redevenues
  courbes). Restes déclarés : à la sortie de l'anneau, au téléphone le plus étroit (277 px), deux branches voisines à
  environ 2 px, qui s'écartent ensuite ; trois libellés à une ligne de plus (« 1979, traduction / française », « Plato,
  the / Phaedrus », « Thomas / d'Aquin »), « Pouvoir » au bureau à quatre de moins.
- Sorties : `data/idees_constellations.json`, `data/escales_constellations.json`, 51 images. `check-all --ci`, build,
  `typo_build`, rendu, dates, liens, balisage : 0. Standard : `CLAUDE.md`, « Figures de données », « Perfection
  graphique » (auteur, 14/12/2026) ; skill `controle-figures`, § 2, point 9. Captures, planches et mesures :
  `D:\PRO\06_PROMOTION\CORRECTION_CONSTELLATIONS_2026-12-14\`.

### 2026-12-12 (nuit) — Étude préenregistrée « dette de vérification » : dépôt Zenodo et dossier IA

- Protocole préenregistré déposé sur Zenodo (communauté Anthropie), sur mandat de l'auteur : DOI 10.5281/zenodo.25137597 (concept 25137596) ; fichiers servis identiques aux fichiers visés.
- Dossier « Intelligence artificielle et société », FR et EN : un paragraphe dans « Qui vérifie, quand la réponse est
  fluide ? » présente l'étude et renvoie au protocole, sans résultat annoncé ; journal interne et `lastmod` au 12/12 ;
  instantanés de relecture refaits.
- `data/works.yaml` : entrée `prereg-dette-verification` (type `preregistration`) ; `total_works` laissé à 44 (le
  registre comptait déjà 45 entrées avant l'ajout, cause non établie). `static/llms.txt` : une ligne FR, une ligne EN.

### 2026-12-11 (nuit, fin) — Constellations des idées en anglais (chercheur indépendant, écriture)

- Les deux pages d'« Idées et méthode » qui ont une version anglaise reçoivent leur constellation dans les mots de la page
  anglaise : repères vérifiés dans les sections anglaises, figure de tête et ligne « On this page », carte, vignette et
  vignette téléphone (`og_escales.py` bilingue : clé `nom|en`, blocs et surtitre anglais, deux-points anglais), texte
  alternatif « Share card ». `og_ressources_texte.py` et `og_notions.py` retirés (plus rien à produire).
- Défaut trouvé en chemin et corrigé à la source : la normalisation `plat` ne lisait pas le texte des liens Markdown, et
  le renvoi posé sur « coupled cost registers » coupait un fragment vérifié ; elle le lit désormais comme le lecteur.
- Titres ajoutés au registre des titres d'œuvres : *La Raison graphique*, *The Domestication of the Savage Mind* (romains
  jusqu'ici dans la ligne des repères). Instantanés de relecture des deux pages anglaises refaits.

### 2026-12-11 (nuit, suite) — Figures publiées et attestées ; renvois vers le glossaire

- `7a3f3395` poussé, déploiement 48809426559 conforme (contrôle de fumée compris) ; version servie : 66 images sur 66
  identiques au commit, 22 textes alternatifs conformes, vignettes téléphone servies (12 FR, 10 EN).
- Renvois vers le glossaire autorisés par l'auteur : 29 renvois sur 15 fichiers (FR 16, EN 13), au premier emploi
  conceptuel, contexte relu un par un ; exclusions écrites dans CLAUDE.md (« Figures des pages de texte », point 5).
  Contrôles : check-all --ci, balisage visible, liens et ancres (0 cassé), dates, relecture.

### 2026-12-11 (nuit) — Figures des pages de texte : une logique par ce que la page établit (arbitrage définitif)

- Douze pages de texte de /ressources/ (FR) et leurs dix versions anglaises : vignette, vignette téléphone (nouvelle,
  `vig-X-m.jpg`) et carte de partage refaites par `scripts/og_ressources_figures.py`, manifeste `data/ressources_figures.yaml`
  (logiques : schéma ici/ailleurs, carte des cinq familles du glossaire, questions et textes d'appui, points du Registre,
  cycle, chaîne, chaîne et registres, échelle de seuils, convergence, regroupement, frise, grille sans corrigé). Maquettes
  v1 et v2, deux contre-expertises arbitrées, arbitrage définitif de l'auteur (« élégance = sobriété », pas de cadre doré) :
  `D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-11_LOGIQUES_RESSOURCES_arbitrage.md`.
- Contrôles : libellés relus dans la page de leur langue (`joints`, `preuves`), témoin vu mordre ; 0 collision sur 66
  images ; textes des dessins de carte à 31,9 px au moins sur 1 200 (cible 29). Texte alternatif des cartes dérivé
  (`data/ressources_figures.json`, branche de `partials/head.html`) : 22 `og_image_alt` retirés.
- Encarts de l'index (définition de l'anthropie, cartes de discipline) : image à 277 px, version téléphone servie quand
  elle existe (`partials/ressource-encart-image.html`, un seul organe pour les deux) ; la vignette y tombait à 220 px.
- `og_notions.py` ne produit plus rien (outils de dessin gardés pour l'autre script) ; `og_ressources_texte.py` ne garde
  que les cartes anglaises de « chercheur » et « écriture ». CLAUDE.md : section « Figures des pages de texte ».
- Reste : renvois contextuels vers le glossaire (3 pages sur 163), décision de l'auteur demandée.

### 2026-12-11 (soir) — Constellations des idées : « Idées et méthode » en production ; nœuds plats

- Cinq pages (Pouvoir, Citations, Écriture, Tabula rasa, Chercheur) : bloc `constellation:` (repères déclarés avec ancre
  et vérifiés dans leur section, ou dérivés : ressorts, verdicts) ; `scripts/og_escales.py` (seconde famille) écrit carte,
  vignettes et `data/idees_constellations.json` ; `partials/constellation-idees.html` pose la figure de tête et la ligne
  « Dans cette page » liée aux sections ; texte alternatif dérivé ; cinq entrées FR retirées de `og_ressources_texte.py`.
- Nœuds plats pour toute la famille (escales régénérées) ; cartes sans licence (décisions de l'auteur).
- Recette 320 à 1 920 px et impression : 12,4 px au moins au téléphone, 14,8 px au bureau ; ancres toutes valides ;
  témoins (collision, repère inventé) vus mordre ; instantanés de relecture des cinq pages refaits.

### 2026-12-11 (suite) — Constellation dans la page des escales (troisième déclinaison)

- `layouts/shortcodes/escale-renvois.html` remplace la ligne « À rapprocher » écrite en dur (six pages : ligne servie
  identique, témoin mot à mot de l'EPUB vert sur les six) ; figure sous la ligne, depuis `data/escales_constellations.json`
  (`scripts/og_escales.py`, écrit à chaque passage). Liens posés au build vers toute escale publiée ; garde de fraîcheur
  vue mordre (mutation : renvoi ajouté sans régénérer, build arrêté ; régénéré, lien dans la ligne et les deux figures ;
  état restauré à l'octet).
- Mise en page des images : la moins coupée des mises en page sans collision ; pas de ligne finie sur un article
  (pénalité) ; repère de route dans le contrôle ; carte : constellation à la largeur que laisse le titre. Essai sur le
  livre : 0 défaut. Images des six escales régénérées en conséquence.
- Recette 320 à 1 920 px et impression ; instantanés de relecture des six pages refaits.

### 2026-12-11 — Images des escales : direction « Constellation » (arbitrage de l'auteur)

- **Générateur unique** `scripts/og_escales.py` : toute page à `extrait:` reçoit carte de partage (1 200 × 630), vignette
  d'index et vignette téléphone (`vig-X-m.jpg`), lues dans le front matter (titre complet, escale, date, âge recoupé avec
  `data/odyssee_ages.json`, renvois fil, écho et contraste) ; rendu par navigateur sans tête, polices du site vérifiées
  chargées. Contrôle de collision, témoin vu mordre ; essai sur les 250 escales du livre : 0 défaut. Les six escales
  sortent de `og_ressources_texte.py`.
- **Index** (`partials/ressource-entree.html`) : la vignette téléphone est servie sous 600 px si elle existe (recette
  320 à 1 920 px : 277 à 556 px de large sous 600, 392 à 661 au-delà ; aucune autre ressource touchée).
- **Texte alternatif** des cartes d'escale dérivé du front matter (`partials/head.html`) ; les six `og_image_alt` retirés
  (celui de l'escale 170 amputait le sous-titre).
- Pièce, maquettes et point de reprise : `D:\PRO\06_PROMOTION\MAQUETTES_IMAGES_ESCALES_2026-12-11\`. Reste : la constellation
  dans la page de l'escale (troisième déclinaison).

### 2026-11-27 (nuit) — Relecture étendue aux alt, title et textes des figures (décision de l'auteur)

- **Organe** (`scripts/ressources_build.py`) : `texte(html, racine)` lit, après la prose, les `alt`, les `title` (hors
  navigation) et les textes des figures SVG servies (`src` et `srcset`, versions téléphone comprises, lues dans le build),
  par `hors_prose()` ; les lignes coupées d'une même note ou d'un même titre sont recousues ; les éléments de figure sans
  lettre (valeurs, années, graduations) sont écartés et comptés (3 212 au build du soir). `racine` est obligatoire : un
  appel à l'ancienne forme échoue au lieu d'oublier les figures. `check-relecture.py` et `check-rendu-ressources.py`
  suivent ; le témoin de `check-relecture --temoin` mute la prose, un alt, un title et une figure (quatre détectés).
- **Relecture faite** : 4 716 lignes distinctes sur 57 pages refondues, six relecteurs (modèles de langage), chaque fichier
  lu en entier ; 109 défauts signalés, arbitrés un à un. Corrigés à la source : gabarits (couverture en anglais dans six
  gabarits, infobulles anglaises de date tronquées, « Status »), textes alternatifs, et 27 générateurs régénérés
  (données inchangées : seuls des textes) ; défauts de même famille corrigés dans la prose des mêmes pages. Défauts
  trouvés au passage : « Italie : +1,7 points » ; Lettonie, et en anglais Irlande, sans nom ni mention dans les nuages
  de la comparaison internationale (mention « Sans nom faute de place » étendue au nuage ordinateur et au téléphone) ;
  libellé PASS inexact (« PASS (accès spécifique santé) ») ; garde nouvelle des accords au singulier des data centers,
  vue mordre (`--mutation=accord`).
- **Instantanés** : lignes hors prose relues ajoutées en fin d'instantané, sous une ligne datée ; les relectures ciblées
  déjà en attente restent signalées (27 pages, inchangées).
- **28/11, après le rebase sur la page Niveau republiée** : ses 192 lignes hors prose attestées (158 lues par la passe,
  22 lignes distinctes nouvelles relues, sans défaut). `generer_figures_qui_paie.py` relancé : l'empreinte du registre
  du livre avait changé avec la consolidation du 27/11 ; les clés que lit le script, comparées à la version du 04/10,
  sont identiques (seule la référence citée de l'encours change, que le script ne lit pas) ; empreinte reprise, date de
  relevé inchangée, comme le 04/10. Les figures servent les corrections arbitrées (« Insee », « effet de comportement »,
  titre identique au téléphone et au bureau, « rolls over maturing debt »…) ; lignes DOI des deux langues vérifiées à
  la source (DataCite, version 1.1 du working paper) et attestées.
- **Points de la relecture fermés sans correction** : AIJ (« accompagnement individualisé des jeunes », nom donné par
  France Travail le 01/03/2022, page officielle archivée) ; « dette de marché de l'État » = *marketable debt* (même
  périmètre) ; numéros des Notes d'Information, au point ou au trait d'union : la DEPP emploie les deux formes, et
  chaque page n'en emploie qu'une.

### 2026-11-27 (nuit) — Niveau des élèves : points laissés à l'auteur, tranchés et appliqués (lot `niveau-depp-2026`)

- Décisions déléguées par l'auteur, puis contre-analyse externe « Arbitrage-05 » arbitrée par écrit (dépôt de pilotage,
  lot `niveau-depp-2026`, `A_ARBITRER.md` et `ARBITRAGE_05_2026-11-27.md`).
- `/le-niveau-des-eleves-baisse-t-il/` : PIRLS +2 dans la figure des quatre évaluations (variation publiée par la DEPP ; +3
  était l'écart des scores arrondis), titre, sous-titre et note de la figure, texte alternatif ; TIMSS Advanced avec les
  facteurs de la DEPP et son contrôle de l'échantillon ; effort déclaré, sensibilité à la non-réponse chiffrée (protocole
  11, `extrait_niveau_11.json`) ; quarts sociaux dans les deux domaines, sans test de la différence ; contraste seconde /
  PISA ; légende de la figure de composition ; « PISA en lecture et en mathématiques ».
- Générateur : bloc `TRANSCRITES` (NI 23-21, NI 16-35), 148 gardes, 48 mutations vues mordre ; CSV : significativité de
  TIMSS ligne par ligne, variation publiée de PIRLS.
- Contrôles : `check-all --ci` 0, build 0, `typo_build` 0, liens, rendu, dates 0 ; juges neufs (tours 7 et 8) et trois
  contrôleurs de figure ; instantané de relecture refait.

### 2026-11-27 (soir) — Niveau des élèves : CEDRE et évaluations nationales 2026, avis externe arbitré (lot `niveau-depp-2026`)

- **`/le-niveau-des-eleves-baisse-t-il/`** : la version en ligne disait que les évaluations passées en classe ne mettent
  pas en évidence la même baisse récente que PISA — vrai de PIRLS et de TIMSS, faux de CEDRE (baisses significatives en
  mathématiques, 2014-2019, et en sciences en fin de collège, 2018 et 2024) et des évaluations nationales (recul en
  français depuis le début des années 2020, sans test publié). Chapô, repères, synthèse en trois résultats, questions
  fréquentes, grilles CEDRE et évaluations nationales (organe `grille-reperes`), millésime 2026 des évaluations nationales.
- Protocoles 9 et 10 (`D:\PRO\06_PROMOTION\RECHERCHE_LYCEES_NIVEAU_2026-10-07\`), extraits et empreintes dans
  `scripts/sources_niveau_eleves/` ; `update_niveau_eleves.py` : 138 gardes, 42 mutations vues mordre ; jeu JSON et CSV
  augmentés.
- Avis externe à l'aveugle archivé et arbitré (`D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\niveau-depp-2026\`) :
  repondération sans la classe écrite dans le corps avec sa limite (`VERDICT_6`) ; « significatif » défini par le test ;
  variation sans test publié décrite sans seuil, « stable » attribué à la DEPP ; juges neufs sur les passages changés
  (un P1 de la méthode raccourcie corrigé : les doubles lectures détectent, elles n'arrêtent pas toutes le calcul).
- **Passage du papier à l'écran de CEDRE** (mathématiques 2019, et sciences de fin de collège dès 2018, constat d'un juge
  vérifié à la source) : réserve complète, symétrique et attribuée partout où ses baisses sont citées — la DEPP a mesuré
  l'écart de difficulté entre supports et l'a reporté sur les scores (NI 19.33, 20.33, 20.34, paragraphes archivés dans
  `RECHERCHE_LYCEES_NIVEAU_2026-10-07\pieces\cedre\`). Au chapô, la réserve porte sur CEDRE avant l'énumération : placée
  après les sciences, les lecteurs du test du premier écran la rattachaient à elles seules.
- Contrôles : `check-all --ci`, build, liens, rendu, dates, langue, lettre, captures de 320 à 1 440 px, premier écran
  (deux lecteurs, témoin) ; instantané de relecture refait. Fiche de conception : étapes du 27/11 ; deux chemins coupés
  par une barre inverse interprétée recousus dans `docs/conception/communs-negatifs.md` et `dette-technologique.md`.
- Organe des repères (`e9127210`, poussé à 16 h 24 avec les commits des citations) : les repères entrent dans le texte relu.

### 2026-11-27 (fin d'après-midi) — Citations vérifiées : quatre mouvements ; règle des supports dérivés

- **`/citations-celebres-verifiees/`** : la synthèse annonçait « trois manières » quand « Comment lire cette page » en
  liste quatre ; titre « quatre manières » (ancre inchangée), paragraphe propre « La phrase perd sa suite » (La Fontaine,
  Tartuffe, Lord Henry). Relecture du texte servi : « le mot sur la tentation » désignait deux phrases de Wilde, la phrase
  est désormais citée. `lastmod` 27/11, instantané refait, `check-all --ci` 0. Arbitrage :
  `D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-11-27_Promo-12_arbitrage.md`.
- **Règle validée par l'auteur** (supports dérivés) inscrite au CLAUDE.md, section « Production des ressources » ;
  licence des supports graphiques : CC BY-ND 4.0. Suspendus : jeu interactif, chroniques, page d'exposition ; une affiche
  pilote après le relevé des 554 envois `LEF-*` de novembre.

### 2026-11-27 — Livre dette : extrait « voix » aligné sur l'édition du 27/11

- **AWP-09, FAQ « D'où vient la hausse… »** (FR et EN, demande de l'auteur) : chiffres saisis (115,6 %, 50,5 sur 57,7, relevés du 3 octobre) remplacés par les jetons `{dyn.*}` du jeu `dette_dynamique` (aujourd'hui 115,7 %, 50,5 sur 57,9, notification du 21/10/2026) ; la réponse suit désormais chaque mise à jour, et dit que le papier déposé porte sur les séries du 3 octobre. `date_suit: [dette_dynamique]` (exigé par `check-dates-jeux.py`). **Défaut de gabarit corrigé** : `layouts/awp/single.html` affichait la réponse de FAQ brute, sans résoudre les jetons (le JSON-LD et les fiches livres les résolvaient) ; elle passe désormais par `desc-figures.html`.

- **Fiche du livre** (`content/livres/dette-publique-qui-paie-vraiment.md`), extrait affiché aussi sur `/ressources-offertes/dette-publique-qui-paie-vraiment/` : « Le crime est parfait : personne n'appuie sur la gâchette » remplacé par la phrase de l'édition en vente (Merton, déplacement des buts), revérifiée mot pour mot contre l'EPUB du 27/11 ; `lastmod` 2026-11-27. Balayage des autres reprises du livre (encarts `appel-livre` du dossier dette, pages d'offre, `llms.txt`, page des formules) : conformes, rien d'autre à changer. Non touché, déclaré : FAQ d'AWP-09 (115,6 %, série Eurostat datée du 3 octobre, publication versionnée distincte du livre).

### 2026-11-26 (soir) — Retouches Publications, accueil, Livres, questions fréquentes ; chantier Publications clos

- **Publications** : suite du chapô de la une en exergue (`41d290ef`) ; bloc « Le prix d'une créance » en dégradé marine, suite du chapô de Lemoine, lien encadré vers la recension, étiré à la hauteur de la colonne voisine (`101c4f1e`).
- **Accueil** : *Sociologie du travail*, *Revue Française de Socio-Économie* et *Lectures* dans les deux listes de supports (`12f47563`).
- **Livres** : attribution anglaise de la citation de *Livresque des mots* (`ligne_auteur_en`) ; « Le projet » présente *La Société du premier coup*, FR et EN (`ef9fc640`).
- **Questions fréquentes à deux colonnes** : une question sans vis-à-vis passe en pleine largeur (règle unique de `_ressource-relief.scss`, 11 grilles impaires sur 34) — commit `54d953ee`, **à pousser**.
- Accueil : un nom de revue ne se coupe plus en fin de ligne dans « Articles et recensions » (`01b8ed40`).
- Vue téléphone vérifiée (Publications, accueil, Livres, FR et EN). Dossier des maquettes archivé : `D:\PRO\06_PROMOTION\_ARCHIVE\MAQUETTES_PUBLICATIONS_2026-11-26\`.

### 2026-11-26 (après-midi) — Page « Publications » : montage éditorial F4.2 (cinq contre-expertises arbitrées, « on lance la mise en ligne »)

- Montage calculé (`partials/publications-montage.html`) : 01 = fil de la dernière publication (une : titre d'œuvre / auteur recensé, « en écho », données, working paper) ; 02-03 = autres thèmes à page de données (`data/themes_publications.yaml` : `ressource`, `livre`), ouverts par les `chiffres` d'une fiche (aplat marine) ou la phrase de la fiche `exergue` (aplat bleu pâle). Intitulés = titres des working papers ; livres avec leur ligne publiée sur « À propos » (entre guillemets). Catalogue : filtres thème + genre. Une publication nouvelle = une fiche.
- Fiche Lemoine : première phrase corrigée (accord de 2016 après contentieux, non décision du tribunal), FR et EN ; `chiffres` (177 M$ investissement estimé, Guzmán-Stiglitz 2016 ; 2,4 Md$ versés au titre de l'accord, Informe n° 93 p. 10 lu sur Internet Archive) avec garde vue mordre.
- Arbitrages : `D:\PRO\06_PROMOTION\_ARCHIVE\MAQUETTES_PUBLICATIONS_2026-11-26\03_ARBITRAGE_PUBLICATIONS.md`. Contrôles : check-all 0, liens 0 critique, rendu FR/EN 1 280 et 390 px, filtres, ancres, textes alternatifs.

### 2026-11-26 — Page « Publications » refondue (maquette D2, « go » de l'auteur) ; bande des identifiants de l'accueil sans ronds au téléphone (`33bced7f`)

- **Publications** : trois maquettes, deux contre-expertises arbitrées (`D:\PRO\06_PROMOTION\_ARCHIVE\MAQUETTES_PUBLICATIONS_2026-11-26\03_ARBITRAGE_PUBLICATIONS.md`), D2 retenue avec trois corrections de l'auteur. Accroche = texte de l'auteur (front matter `accroche`) ; supports par ordre alphabétique, blogs à part ; **aucun compte affiché** (décision de l'auteur) ; « À découvrir » (`a_decouvrir`, trois slugs) ; liste par année, deux colonnes sur ordinateur, première phrase du chapô puis repli (`partials/chapo-phrases.html`, découpage vérifié identique sur les 21 fiches FR) ; champ `genre` (recension | article | billet) ajouté aux 21 fiches ; « Prolonge » → « Pour aller plus loin » (livre d'abord, titres des AWP au survol) ; filtre par genre retiré ; sortie « Les livres → ». Ancres `#<slug>` du mur presse de /a-propos/ conservées. Hauteur au téléphone : 11 262 → 8 245 px (FR).
- Contrôles : `check-all --ci` à 0 ; audit des liens 0 critique ; dates concordantes.

### 2026-11-24/25 — Relié Livresque à l'achat et suivi ; page « À propos » refondue (D2)
- Relié : bouton et menu de la fiche, `workExample` Hardcover, phrase de `/offrir-un-livre-de-culture-generale/` (shortcode
  `amazon-lien`, lien balisé) ; balise Amazon Attribution `FR-livresque-relie` (`data/attribution_fr.yaml`) ; `works.yaml`
  bloc `hardcover` (Wikidata `Q142274168`).
- « À propos » D2 (FR, EN) : nom en titre, statut en une ligne, question en exergue, six textes choisis (`textes_choisis`,
  partial `textes-choisis.html`, phrase recopiée du chapô), livres sans pagination (`wall_sans_pages`), trois derniers AWP
  (`liste-awp n="3"`) ; repères chiffrés et mur presse retirés de la page ; ancres conservées. Arbitrages :
  `D:\PRO\06_PROMOTION\MAQUETTES_APROPOS_2026-11-25\`. Dossiers antérieurs cités plus bas (`A_PROPOS_2026-11-07`,
  `MAQUETTES_ACCUEIL_2026-11-07`, `…_AXES_2026-11-04`) déplacés dans `06_PROMOTION\_ARCHIVE\` le 25/11.

### 2026-11-24 — Livresque des mots CORR14 (téléversée sur KDP par l'auteur) : 1 390 auteurs, broché 678 p.
- Livre : 51 corrections de citations (dépôt livresque `3b87569`), couverture « 1 390 auteurs ».
- Site : `data/works.yaml` (pages 680 → 678, auteurs 1 387 → 1 390), fiche (`pages`), `/livresque/methode-et-corpus/`,
  `data/offre_culturelle.toml`, `static/llms.txt`. EN : aucune page n'affiche ces chiffres (jetons de `works.yaml`).
- Wikidata : lot `Wikidata/Import_Wikidata_Laura_2026-11-24_Livresque_CORR14/` (P1104 680 → 678), **à lancer quand
  amazon.fr affiche 678 p.** ; relié (ISBN 978-2-9586347-9-7, 540 p.) sans item : lot 2 à la mise en vente.
- Reste hors site : Open Library (édition OL61896252M : 680 → 678 p., épaisseur 3,89 → 3,88 cm ; œuvre OL45424544W :
  « 1 387 » → « 1 390 » dans la description) ; relié absent du site (ASIN à venir) ; dépôt légal BnF de la version revue.

### 2026-11-23 (nuit, fin) — Ménage des styles de l'ancien accueil (`2e6cd94f`) + fiche livre retouche B (`11efff6c`), en ligne (servi attesté : fiche Livresque 912 px, achat avant Transmettre, promesse, carte ; identifiants de l'accueil stylés, axes-anim absent ; registre AWP de /a-propos/ intact)
- **Ménage** : `_home.scss` 483 → 49 lignes, `_hero.scss` 144 → 27 (gardés : `.credibility-strip`, `.awp-registre`) ;
  `axes-anim.js` et son chargement retirés ; exemption `main .home-reception__liste li` retirée. Preuve : diff de la feuille
  compilée (tinycss2) — 182 règles et 5 `@keyframes` retirés, aucun sélecteur retiré ne vise un élément des 193 pages
  construites (soupsieve) ; la règle groupée des exemptions n'a perdu que ce sélecteur. Feuille 238 → 221 Ko.
- **Fiche livre, retouche B** (maquettes https://claude.ai/artifact/Vgjm67HqNiRHkkdtUq23s3, « Go pour B » de l'auteur) :
  texte et en-tête en pleine largeur ; achat avant « Transmettre » (bouton à filet) ; promesse de lecture sous le
  sous-titre, omise si la fiche a une `accroche` (Premier coup) ; extrait en carte (source en chasse fixe, lettrine,
  guillemets selon la langue). Deux octets nuls et deux caractères C1 écrits par des échappements de shell, trouvés et
  corrigés avant build ; balayage de tous les SCSS, gabarits et scripts : aucun reste.
- **Contrôles** : check-all --ci 0, typo_build 0, audit-liens 0 critique, check-dates-build 0 ; recette 390, 768, 1920 px.

### 2026-11-23 (nuit, suite) — Accueil anglais en maquette E (demande de l'auteur), commit `c2191dac` en ligne (versions servies FR et EN attestées : question, chiffres au format de la langue, enquêtes, 6 livres dont 5 « In French », 10/10 images ; état initial `/en` relevé dans la fiche D0)
- **Fait** : `partials/accueil-e.html` bilingue (blocs `affichage_en` des jeux ; enquêtes anglaises : président, data
  centres, déchets radioactifs — l'école n'a pas de version anglaise ; livres : question `pour` de l'index anglais) ;
  `layouts/index.html` réduit à l'appel du partial (ancien accueil : `git show 9d80fbfb:layouts/index.html`) ;
  `content/_index.en.md` : `date_suit` des quatre jeux affichés ; étiquette « In French » stylée.
- **Contrôles** : check-all --ci 0, typo_build 0, audit-liens 0 critique, check-dates-build 0, check-corpus-counters 0,
  check-geo-coverage 0 ; recette `/en/` 390, 768, 1920 px.

### 2026-11-23 (nuit) — Accueil français : maquette E (« GO E » de l'auteur), commit `19db98b4` en ligne (version servie attestée : question, deux chiffres, source, 3 enquêtes, 6 livres, 10/10 images, axes actifs, aucun débordement ; `/en/` inchangé). Restent à l'auteur : état initial GoatCounter (jeton), inscription de l'audit au registre (navette)
- **Décision** : quatre maquettes (https://claude.ai/artifact/LLNtLFVNJE9aevD8EHtNaL), deux contre-expertises archivées et
  arbitrées (`D:\CONTRE_EXPERTISE\promotion\2026-11-23_ACCUEIL_MAQUETTES\ARBITRAGE.md`, `9882e411…`, `1788aff1…`) ; audit
  non inscrit au registre global (navette refusée par le mode automatique, commande donnée à l'auteur).
- **Fait** : `partials/accueil-e.html` (question « La dette publique augmentait. Pourquoi ses intérêts pesaient-ils moins
  dans le PIB ? », deux chiffres, figure, accès ; trois enquêtes ; livres et promesses ; hypothèse distincte des enquêtes ;
  garanties) ; tous les chiffres lus dans les blocs `affichage` (dette_officielle, niveau_eleves, pouvoirs_president_donnees,
  data_centers), déclarés en `date_suit` ; deux gardes de prose vues mordre (seuil de 100 % après l'année de fin ; charge de
  fin ≥ charge de 1995). `layouts/index.html` : FR → partial, EN inchangé (exclusion déclarée) ; ordre des livres et
  identifiants extraits en partials communs (`livres-portes.html`, `identifiants-auteur.html`). `static/js/accueil-axes.js`.
- **Contrôles** : check-all --ci 0, typo_build 0, audit-liens 0 critique, check-dates-build 0, check-corpus-counters 0 ;
  recette 390, 768, 1920 px. Fiche D0 : `D:\PRO\06_PROMOTION\MAQUETTES_ACCUEIL_2026-11-23\FICHE_D0.md` (état initial à
  relever par l'auteur, jeton GoatCounter).

### 2026-11-23 (nuit, suite) — Page mère `/ressources-offertes/` : maquette C+ « l'étagère des promesses » (auteur : « GO C+ »), commit `91057b9d` en ligne (version servie attestée : six couvertures chargées, six promesses, script actif, fiche du livre déjà reçu ouverte au chargement, aucun débordement)
- **Pourquoi** : l'auteur préfère le visuel de C ; ses trois défauts (avis externe) corrigés : promesses écrites sous les
  couvertures (comparaison sans clic), couvertures 150 px, plus de défilement horizontal (6 / 3 / 2 par rangée).
- **Fait** : étagère (liens d'ancre vers chaque fiche) + six fiches au balisage du guichet, toutes présentes ;
  `static/js/ressources-etagere.js` n'en montre qu'une (adresse `#offre-<livre>`, sinon livre déjà reçu, sinon la
  première) et ne touche à rien du guichet ; sans script, les six fiches l'une sous l'autre. Défilement calculé
  (`scrollIntoView` resté sans effet dans un cadre de 390 px). Cartes de D retirées (styles `ro-carte*`).
- **Contrôles** : check-all --ci 0, typo_build 0, audit-liens 0 critique, check-dates-build 0 ; recette 390, 768, 1920 px.

### 2026-11-23 (nuit) — Page mère `/ressources-offertes/` : maquette D (promesse de lecture d'abord), commit `c13931f7` en ligne (version servie attestée : titre, six cartes et promesses, nombres de Livresque résolus, aucun `&nbsp;` visible, trois étapes, ligne des replis)
- **Décision** : maquettes https://claude.ai/artifact/Y6FyxuvQ8TuUw4nY5KjktV ; avis externe archivé et arbitré
  (`D:\CONTRE_EXPERTISE\promotion\2026-11-23_HABILLAGE_LISTE_LIVRES_OFFERTS\ARBITRAGE.md`, SHA-256 `ffc7421a…`) ; quatre des
  six « promesses » proposées disaient plus que les livres, réécrites depuis les fiches ; D et promesses validées par
  l'auteur (« Ok GO »).
- **Fait** : champ `promesse_lecture` (titre, appui) sur les six fiches, un seul exemplaire, jetons `{citations}` et
  `{auteurs}` résolus par `desc-figures.html` (`htmlUnescape` avant `fr-typo` : la sortie du partial échappait `&nbsp;`) ;
  carte sans promesse = `errorf`. Titre « Six livres pour comprendre autrement » (nombre dérivé de `$order`), chapeau de
  choix ; cartes en trois colonnes (couverture inclinée, promesse, appui, note, bouton, réassurance, phrase du livre en
  dépliant soumis à la règle des replis) ; fonctionnement en trois étapes ; aucun texte retiré (antithèse, chaîne,
  paragraphes déplacés sous les étapes) ; « Pourquoi ce dispositif ? » en pleine largeur.
- **Contrôles** : check-all --ci 0, typo_build 0, audit-liens 0 critique, check-dates-build 0 ; recette 390, 768, 1920 px.

### 2026-11-23 (soir) — Pages « livres offerts » : écarts avec la maquette A+ relevés par l'auteur, corrigés, commit `b0c2fa48` en ligne (version servie attestée : inclinaison, réassurance, note, lettrine, extrait à 1 110 px, 7 chemins)
- **Constat de l'auteur** sur la version servie : couverture droite (rotation 3D), réassurance disparue (elle vivait dans
  la note que le guichet masque quand un exemplaire a déjà été reçu), lettrine absente, textes bornés (608 px sur 1 216),
  chemins en liste. Consigne : « texte pleine largeur, pour le reste l'identique de la maquette A+ ».
- **Corrigé** : couverture inclinée à plat (−3°) ; réassurance hors de la note masquable ; note Amazon sous le bouton ;
  chiffres en colonnes, nombre au-dessus du libellé (espace insécable posée en CSS) ; extrait en carte avec source en
  chasse fixe, lettrine et dernière phrase entre guillemets ; chemins en rangée (front matter `chemins` de la page,
  7 colonnes, 4 sous 1 000 px, 2 au téléphone) ; titre du bloc `voix_titre` ; rappel « Lisez. Et si vous aimez, faites
  circuler. » puis liens ; aucune borne de largeur ; bloc « Le livre » affiché seulement si la page a un texte (retiré
  de la page Odyssée, absent de la maquette ; texte précédent dans 10d4863b). Listes exemptées de la règle `main ol/li`
  (marges forcées). Octet nul écrit par un échappement de shell, trouvé et remplacé avant tout build.
- **Contrôles** : check-all --ci 0, typo_build 0, audit-liens 0 critique, check-dates-build 0 ; recette 390, 768, 1920 px.

### 2026-11-23 — Pages « livres offerts » : présentation A+ (dix pages par livre et page mère), commit `10d4863b`, en ligne
- **Décision** : trois maquettes (https://claude.ai/artifact/4jtex25JvXgQqDncmUytmn), avis externe archivé et arbitré
  (`D:\CONTRE_EXPERTISE\promotion\2026-11-23_HABILLAGE_ODYSSEE_OFFERTE\ARBITRAGE.md`, pièce SHA-256 `4f55062c…`), A+ retenue,
  report demandé par l'auteur à toutes les pages du guichet.
- **Fait** : premier écran (couverture, titre, chiffres, bouton « Recevoir mon exemplaire Kindle offert » / « Recevoir
  l'exemplaire de consultation » sur les façades enseignants, réassurance, note) ; voix du livre (`partials/book-voix.html`,
  sorti de `livres/single.html` : fiches livres identiques au build d'avant, empreinte CSS exceptée) ; rappel du bouton et
  barre téléphone par `static/js/ressources-relais.js`, sans logique d'attribution (clic du bouton du guichet, cachés sans
  script ou sans stock) ; page mère : catalogue sous l'accroche, réassurance, chiffres dans les cartes, aucun texte retiré ;
  champ facultatif `chiffres_cles` ({nombre, libelle}) sur deux fiches, garde `errorf` vue mordre (clé `n` lue « faux » en YAML).
- **Contrôles** : `check-all --ci` 0, `typo_build` 0, `audit-liens-build` 0 critique, `check-dates-build` 0 ; recette 390,
  768, 1920 px sur un build local (bouton activé à la main, jamais cliqué : le guichet refuse l'origine locale).
- **En ligne** : commit `10d4863b` poussé sur demande de l'auteur, déploiement réussi ; version servie attestée le jour même
  (premier écran, extrait, chiffres 250 / 7 / 682, script relais chargé, réassurance et six cartes sur la page mère).
  État « exemplaire disponible » non observé en ligne : le navigateur de contrôle avait déjà reçu un exemplaire (rappel
  et barre restés cachés, comportement voulu) ; à voir depuis un navigateur neuf, sans cliquer.

### 2026-11-19 — Stabilisation des pages en ligne : points ouverts vérifiés à la source et publiés (FR, EN)
- **Commits** `87ba0378` (Union européenne : « modérée » rattaché à la bonne hausse, 120 % et +3,2 mois sous jeton et
  garde ; Référendum : procédure de l'initiative partagée, 62-20 DC, 88-5 ; Adopter : toutes les lois promulguées depuis
  2012, garde B9), `e998a114` (Collectivités et Budget 2027 : amendements de la commission des finances du Sénat du 12/11,
  valables seulement en séance ; contributeurs du DILICO 2025 ; « contestent » ; Quels futurs : anglais de la matrice),
  `5630c5cf` (dette : « un an au plus » d'après Eurostat Y_LE1, usure du capital et garde, OFCE n° 13, cartes et fiches,
  « percentage points » et motif de contrôle avec témoin), `35e59735` (Étudiants : quatrième situation du BEH, comparateurs,
  premier écran retesté ; Langue : indice de plaisir 2000-2009, légende de la frise), `fa036a29` (IPP n° 68 ; Céreq Bref
  n° 452, mai 2024).
- **Méthode** : chaque fait relu à la source, pièce archivée (`06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11  STABILISATION_2026-11-19\`) ; deux relectures indépendantes du texte servi (0 P1 à la première, 1 P1 corrigé à la
  seconde : horizon du +0,9 point) ; test du premier écran d'Étudiants (2 lecteurs conformes, témoin mordu 3 sur 3).
- **Contrôles** : Hugo 0, `typo_build` 0, `check-all --ci` 0, `check-rendu-ressources` 0 (témoin : 10 motifs), `check-figures`
  0, `check-dates-build` 0 ; générateurs `--check` 0 ; envois armés : relevés identiques avant/après (498 passages), 35
  phrases en gras du lot J01 du radar mot pour mot (contrôle vu mordre).
- **Servi** : déploiement `hugo.yml` 44478137378 réussi ; servi = build sur 27 versions, 0 écart ; 10 scripts identiques.

### 2026-11-19 — Passes de forme des lots « Promesses A » et « Parcoursup-Étudiants » publiées après jugement externe à l'aveugle
- **Commits** Promesses A (FR, EN) : `fe4e2ac9` (Pouvoirs : droit et pratique distingués, lettre de l'article 8),
  `b8898888` (Adopter : lettre de l'article 11, extraits lus seuls), `7bb3cdc8` (Référendum : interprétation du Conseil,
  traductions signalées), `f2affe4a` (Union européenne : réserves au contact ; journal du 18/11, « sauf exceptions » : la
  garde de prose U9 de `update_promesses_europe.py` arrêtait sur la version en ligne). Parcoursup-Étudiants (FR) :
  `7c6ee687` (Étudiants : sources et réserves dans les extraits lus seuls), `705bedcf` (Parcoursup : la part des admis
  « peut être » bien plus faible ; la page ne calcule aucun agrégat).
- **Jugement externe** : paquet n° 06 (34 passages, réponse `4893D401…`) : version proposée retenue à 28 passages sur 34 ;
  version en ligne gardée pour le chapô de « Pouvoirs » et « private member's bill » ; phrase de l'article 8 réécrite sur
  la lettre du texte. Paquet n° 08 (9 passages, réponse `01D0EF27…`) : version proposée retenue partout ; réserve causale
  reformulée par le contradicteur.
- **Relecture** : texte servi relu contre le corps par un relecteur indépendant par lot (0 P1 ; P2 appliqués).
- **Contrôles** : Hugo 0, `typo_build` 0, `check-all --ci` 0, `check-rendu-ressources` 0, `check-typo-fr` 0 ; six
  générateurs `--check` 0 (Pouvoirs, Adopter, Référendum, Europe, Étudiants, Parcoursup) ; lettre : aucun nombre retiré ;
  envois du 30/11, du 02/12 et ETUDIANTS-2026-11 : phrases citées identiques.
- **Servi** : déploiement `hugo.yml` 44466178533 réussi ; version servie attestée le 19/11 : 10 versions, 0 écart ;
  9 scripts identiques au build.

### 2026-11-19 — Passe de forme du lot « Dette C » publiée après jugement externe à l'aveugle (FR, EN)
- **Commits** `2b340de2` (Collectivités), `e6711ef4` (Budget 2027), `f118e4cf` (Quels futurs) : niveau de connaissance
  qualifié une fois là où il change le sens (conditionnel, simulation, identité, attribution d'AWP-09), extraits lus seuls
  avec leur réserve, intertitres en questions ; générateur « Quels futurs » : fiche « Réutiliser » de l'éventail. EN
  « Collectivités » : l'étalement du DILICO concerne aussi les fonds de péréquation (alignement sur le français).
- **Jugement externe** : paquet n° 05 (44 passages), réponse archivée avant lecture (`BD118535…B9996AAE`) et arbitrée :
  version proposée retenue à 42 passages sur 44 ; version en ligne gardée pour la légende de l'éventail (« sans mesure
  nouvelle » non établi pour la distribution simulée) ; dédoublonnage OFGL de Paris et Lyon vérifié au générateur.
- **Relecture** : texte servi relu contre le corps par un relecteur indépendant (0 P1, 5 P2 appliqués).
- **Contrôles** : Hugo 0, `typo_build` 0, `check-rendu-ressources` 0, `check-typo-fr` 0, `check-figures` 0,
  `check-all --ci` 0 ; générateurs « Quels futurs » et « Collectivités » (`--check`, 70 gardes, 991 phrases) ; lettre :
  aucun nombre retiré ; envois DILICO : phrases citées de « Budget 2027 » identiques, fiche par commune inchangée.
- **Servi** : déploiement `hugo.yml` 44461582409 réussi ; version servie attestée le 19/11 : 6 versions, 0 écart ;
  10 scripts identiques au build.

### 2026-11-18 — Passe de forme de la page d'enseignants « École et parcours » publiée après jugement externe à l'aveugle (FR)
- **Commit** `ceab7246` : durée et support en tête du bloc du professeur (deux activités) ; corrigé 4, dénominateur de
  l'écart en points dit dans les mots de la question 1 ; corrigé 5, « candidatures », le mot de la note de la figure.
- **Jugement externe** : paquet n° 04 (6 passages), réponse archivée avant lecture (`8FE70FDE…868261E9`) et arbitrée :
  version proposée retenue sur les six passages ; précision du dénominateur recommandée, acceptée avec modification.
- **Contrôles** : Hugo 0, `typo_build` 0, `check-all --ci` 0, `check-figures` 0, `check-typo-fr` 0 ; texte servi comparé
  à la version en ligne : seuls les passages voulus changent.
- **Servi** : déploiement `hugo.yml` 44411721812 réussi ; version servie attestée le 18/11 : 312 phrases, 0 écart ;
  10 scripts identiques au build. Fiches élèves imprimées de nouveau sur la version servie (deux fiches de 2 pages,
  figure et pied « source et licence » présents, corrigés et bloc du professeur absents).

### 2026-11-18 — Passe de forme du lot « Dette B » publiée après jugement externe à l'aveugle (FR, EN)
- **Commits** `1c54385f` (Combien coûte), `e7605d10` (Qui paie : l'annulation avant la synthèse), `a473a4e7` (Générations
  futures), `babcd734` (Comparaison internationale) : niveau de connaissance qualifié à l'affirmation (identité, décomposition
  comptable, scénario, modèle, interprétation nommée), extraits autonomes avec leur réserve, intertitres en questions ;
  provenance de « Combien coûte » complétée (cinq familles de valeurs, chiffrage du Sénat compté).
- **Jugement externe** : paquet n° 03 (90 passages), réponse archivée avant lecture (`272D3C1F…9A452273`) et arbitrée :
  version proposée retenue à 84 passages sur 90 ; version en ligne gardée pour le titre du ciseau, le chapô de « Qui paie »
  et la réserve sur les millésimes.
- **Relecture** : texte servi relu contre le corps par un relecteur indépendant, deux passages (6 points de langue, puis 1).
- **Contrôles** : Hugo 0, `typo_build` 0, `check-rendu-ressources` 0, `check-typo-fr` 0, `check-all --ci` 0 ; générateur
  Générations (79 gardes de données, 804 de texte) ; lettre : aucun nombre retiré ; envois : passages cités mot pour mot.
- **Servi** : déploiement `hugo.yml` 44388271130 réussi ; version servie attestée le 18/11 : 8 versions, 0 écart ;
  9 scripts identiques au build.

### 2026-11-18 — Passe de forme du lot « Promesses B » publiée après jugement externe à l'aveugle (FR, EN)
- **Commit** `10c9e40c` (« Une loi votée s'applique-t-elle tout de suite ? » : la lecture du Sénat éprouvée par sa
  série, sur le segment de même définition ; « pas ininterrompue », et non plus « non sa constance » ; jetons du
  générateur, garde A12 ; `pct` arrête sur une valeur non entière au lieu de la tronquer).
- **Jugement externe** : paquet n° 07, réponse archivée avant lecture (`EF09A9CD…35269363`) et arbitrée (P1 accepté :
  la page ne prétend plus réfuter le « constante » du Sénat, terme ambigu).
- **Relecture** : texte servi relu contre le corps par un relecteur indépendant avant publication (nombres et sessions
  vérifiés de cinq façons ; trois défauts de rédaction corrigés ; second passage sans défaut nouveau).
- **Contrôles** : générateur (15 gardes ; A12 et `pct` vues mordre), Hugo 0, `typo_build` 0, `check-rendu-ressources` 0,
  `check-typo-fr` 0, `check-all --ci` 0, `check-figures` 0 ; dates d'affichage classées ; lettre : aucun nombre retiré ;
  aucun envoi armé ne cite la page.
- **Servi** : déploiement `hugo.yml` 44367581329 réussi ; version servie attestée le 18/11 : FR 600 phrases, EN
  619 phrases, 0 écart ; 9 scripts identiques au build.

### 2026-11-18 — Passe de forme du lot « Langue » publiée après jugement externe à l'aveugle (FR)
- **Commits** `e79950ed` (synthèse en quatre temps, deux corrections du contradicteur) et `88c37003` (synthèse ramenée
  au corps de la page après une relecture indépendante du texte servi, en trois passages ; même famille dans la
  description, « En trois phrases » et la section des textes ; frise : rôle des ronds, panneaux du téléphone partagés au
  repère de 2013, axe calculé, légendes au trait des tracés ; garde de transition PIRLS).
- **Jugement externe** : paquet n° 02, réponse archivée avant lecture (`9A95A0CC…78C1BBA5`) et arbitrée ; outil des
  paquets corrigé (l'annexe C n'est plus demandée qu'à un paquet qui en a une).
- **Relecture et figure** : synthèse relue en trois passages (12 points, puis 7, puis 1), chaque constat vérifié sur le
  corps ; frise contrôlée par deux contrôleurs indépendants jusqu'à un passage sans défaut nouveau.
- **Contrôles** : Hugo 0, `typo_build` 0, `check-rendu-ressources` 0, `check-typo-fr` 0, `check-all --ci` 0,
  `check-figures` 0 (278 SVG), 57 gardes du générateur ; lettre : aucun nombre retiré ; envoi LANGUE-ELEVES-2026-10 :
  passage cité présent avant et après.
- **Servi** : déploiements `hugo.yml` 44351521836 et 44361185789 réussis ; version servie attestée le 18/11 :
  326 phrases, 0 écart ; 4 figures et 9 scripts identiques au build ; description servie vérifiée.

### 2026-11-18 — Passe de forme du lot « Dette A » publiée après jugement externe à l'aveugle (FR, EN)

- **Commits** `0eef937a` (Pourquoi la dette augmente, et texte de méthode commun du dossier `dette-methode`),
  `95170229` (Peut-elle baisser), `a226c438` (Inflation), `15d66d8d` (Formules du débat) : titres posés en questions au
  vocabulaire comptable, deux soldes primaires et un effort distingués, résultat des fenêtres européennes sorti du repli
  et borné aux fenêtres retenues, contresens d'un titre anglais corrigé, texte commun des indicateurs et des vérifications.
- **Jugement externe** : paquet n° 01, réponse archivée avant lecture (`249D83BB…1A14030D`) et arbitrée ; P0 du texte
  commun corrigé avant publication (le seuil de 3 % porte sur le déficit, non sur la dette) ; trois titres en ligne gardés.
- **Contrôles** : Hugo 0, `typo_build` 0, `check-rendu-ressources` 0, `check-all --ci` 0, lettre (aucun nombre retiré),
  relecture de langue, instantanés refaits.
- **Servi** : déploiement `hugo.yml` 44330153867 réussi ; version servie attestée le 18/11 : 8 pages, 3 817 phrases,
  0 écart ; 9 scripts identiques.

### 2026-11-18 — Lot « Parcoursup, Étudiants » publié : chances d'admission, santé mentale des étudiants (FR)

- **Commits** `e8d92dd4` (Étudiants : niveau 2024 du Baromètre de Santé publique France donné non comparable, millésime
  2025 de la dépense par étudiant cité, champs territoriaux, demande à Santé publique France datée, valeur 2018 des
  lycéens classée « calculee », recherche bibliographique refaite le 18/11 : l'absence tient pour la dépression ; extrait
  du 18/11 tiré des documents archivés), `786b2711` (Parcoursup : champ du calcul dans la définition imprimée des
  figures, formations reclassées des deux périodes, « tous types de bac confondus »).
- **Contrôles** : générateurs `--check` (57 gardes ; 113 conditions, témoin à 0,1 point), deux contrôleurs de figures,
  `check-figures` 0, Hugo 0, `typo_build` 0, `check-rendu-ressources` 0, `check-all --ci` 0, lettre, relecture de langue,
  premier écran de Parcoursup retesté (témoin trompeur mordu), envois ETUDIANTS-2026-11 : passages cités présents avant
  et après (10 sur 10).
- **Servi** : déploiement `hugo.yml` 44274338313 réussi ; version servie attestée le 18/11 : 2 pages, 570 phrases,
  0 écart ; 14 figures, 9 scripts et les jeux `malaise_etudiant` et `parcoursup` identiques.
- **Restent, déclarés** : rebasage en euros de 2025 de la dépense (tableur de la note de la Depp à télécharger par
  l'auteur) ; texte intégral de Husky et coauteurs 2025 à lire (accès libre, CAPTCHA de l'éditeur non contourné) ;
  relecture contre les fiches Parcoursup 2027 le 17/12 ; classe DejaVu Sans (décision de l'auteur).

### 2026-11-18 — Lot « Promesses B » publié : mesurer, appliquer, délais, neuf promesses (FR, EN)

- **Commits** `afb9886a` (Mesurer : chiffrage de l'Insee du 10/11/2026), `e8dd6899` (Appliquer : lois comptées bornées,
  réponse de tête complétée, crédits « échéanciers du Gouvernement publiés par la DILA »), `232abdfd` (Délais : phase
  socle, début de la quatrième année constaté par l'ARS Provence-Alpes-Côte d'Azur, description des admissions juste),
  `9d825fef` (Neuf promesses).
- **Contrôles** : générateurs `--check` (15, 14, 11 gardes), deux contrôleurs de figures en deux passages, titres mesurés
  sous DejaVu, `check-figures` 0, Hugo 0, `typo_build` 0, `check-rendu-ressources` 0, `check-all --ci` 0, lettre,
  relecture de langue, premier écran de « Neuf promesses » retesté ; envoi PROMESSES-SUITE-2026-12-07 : phrase citée et
  CSV présents avant et après.
- **Servi** : déploiement `hugo.yml` 44272200323 réussi ; version servie attestée le 18/11 : 8 pages, 3 004 phrases,
  0 écart ; 48 figures et 9 scripts identiques.
- **Restent, déclarés** : phrase « constante » (lecture du Sénat éprouvée par sa série) en jugement externe (paquet de
  forme n° 07) ; Zenodo version 4 (geste de l'auteur) ; errata du livre (session « livre ») ; séries corrigées de la Dares
  (CAPTCHA, téléchargement par l'auteur) ; défauts anciens de figures non touchées (bandes, pointillé, « seasonally
  adjusted »).

### 2026-11-18 — Lot « Dette C » publié : votre commune, collectivités locales, quels futurs (FR, EN)

- **Commits** `8efa2aec` (Budget 2027 : votre commune, avec les trois corrections de `fiche-commune.js` et la clause de
  plafond du DILICO citée), `e1a6a81b` (Collectivités locales : contre-épreuve 2013-2017 à périmètre constant, garde et
  mutation au générateur ; phrase de continuité budgétaire, art. 47 de la Constitution et art. 45 de la LOLF), `48a7ada1`
  (Quels futurs : sensibilités « au point près » par une fonction gardée, « croissance réelle, à inflation inchangée »,
  fiche des clauses d'action collective), `50bd6a89` (accord de « points » dans la phrase anglaise des leviers).
- **Contrôles** : générateurs `--check`, `check-figures` 0, deux contrôleurs de figures, Hugo 0, `typo_build` 0,
  `check-all --ci` 0, lettre (version arbitrée → publiée), instantanés de relecture refaits (FR, EN), sources de la
  contre-épreuve et de la continuité lues (OFGL, Sénat, Légifrance). Le premier déploiement (44261450424) a échoué sur
  `check-rendu-ressources.py` (« market rates 0.2 point lower ») : ce contrôle n'était pas lancé avant la poussée ; il
  l'est désormais pour chaque lot.
- **Servi** : déploiement `hugo.yml` 44264676186 réussi ; version servie attestée le 18/11 : 6 pages identiques au build
  (2 532 phrases, 0 écart), 48 figures identiques (SVG aux fins de ligne près, PNG à l'octet), 10 scripts identiques dont
  `fiche-commune.js` (fins de ligne normalisées).
- **Restent, déclarés** : portée de la règle « au point près » pour la figure et la hausse de cent points de base
  (décision de l'auteur) ; titres de figures rendus en DejaVu à l'écran quand Inter manque ; « 0.2 percentage point »
  (singulier) dans la page anglaise des futurs, son texte alternatif et trois figures, que `check-rendu-ressources` ne voit
  pas (le mot « percentage » s'intercale).

### 2026-11-18 — Lot « Promesses A » publié : adopter une loi, pouvoirs du président, référendum, Union européenne (FR, EN)

- **Commits** `bb5b16ba` (Adopter), `4236b3af` (Pouvoirs), `81c06b29` (Référendum), `cec77101` (Union européenne) : version
  arbitrée après la contre-analyse externe, contre-expertise juridique comprise, et décisions du § D du lot `promesses-a`.
- **Contrôles** : générateurs `--check`, `check-figures` 0, Hugo 0, `typo_build` 0, `check-all --ci` 0, lettre (version
  arbitrée → publiée), premier écran de la page Union européenne retesté (conforme) ; envois du 30/11 (Union européenne) et
  du 02/12 (Pouvoirs) : passages cités retrouvés, « douze actes » gardé tant que l'envoi court.
- **Servi** : déploiement `hugo.yml` 44260534268 réussi ; version servie attestée le 18/11 : 8 pages identiques au build
  (4 927 phrases, 0 écart) et figures identiques.
- **Restent, déclarés** : reformulation des « douze actes » après le 04/12 (convention de la page, non propriété de
  l'article 19) ; version 4 du jeu Zenodo (geste de l'auteur, après les lots Promesses A et B).

### 2026-11-18 — Lot « Dette B » publié : coût, qui paie, générations futures, comparaison internationale (FR, EN)

- **Commits** `2322443e` (Coût, avec registre des dates et schéma JSON-LD des jeux du dossier), `1fcff9fe` (Qui paie),
  `9cab1d6f` (Générations), `1be34be9` (Comparaison) : version arbitrée après la contre-analyse externe et décisions du § D
  du lot `dette-b` ; figures corrigées après deux passages de deux contrôleurs (règle `ambigu()` mesurée bord à bord,
  filets, ordre adaptatif au téléphone, schéma de l'emprunt, notes de la charge et des actifs, PNG re-rendus).
- **Contrôles** : générateurs `--check`, `check-figures` 0 (92 SVG), `check-png-dette` 28/28, Hugo 0, `typo_build` 0,
  `check-all --ci` 0, instantanés de relecture refaits ; lettre (version arbitrée → publiée) : phrases changées toutes
  voulues ; envois `ANNULATION-DETTE-2026-11` et `PROMESSES-SUITE-2026-11-18` : passages cités retrouvés mot pour mot.
- **Servi** : déploiement `hugo.yml` 44259366991 réussi ; version servie attestée le 18/11 : 8 pages identiques au build
  (3 976 phrases, 0 écart), 126 figures identiques (SVG aux fins de ligne près, PNG à l'octet).
- **Restent, déclarés** : « Roumanie » de la transmission (place figée le 03/11), « Croatie » (bureau) et « Roumanie »
  barrée par un pointillé (téléphone) ; troisième phrase du point 0-6 (Générations), dont la garde demande une série que le
  mode hors ligne ne lit pas.

### 2026-11-18 — `/enseignants/ecole-et-parcours/` publiée (lot « enseignants-ecole-et-parcours »)

- **Commit** `478ee79c` : version arbitrée et § D (questions 5, corrigés) ; figures corrigées après deux passages de deux
  contrôleurs ; garde de population du générateur d'accès réécrite (elle ne pouvait pas échouer ; trois mutations
  arrêtées désormais).
- **Contrôles** : générateurs à 0, `check-figures` 0, Hugo 0, `typo_build` 0, `check-all --ci` 0, impressions des deux
  fiches refaites ; aucun envoi armé ne cite la page.
- **Servi** : déploiement `hugo.yml` 44258529505 réussi ; version servie attestée le 18/11 : 312 phrases, 0 écart ; 8
  figures identiques.

### 2026-11-18 — Lot « Langue » publié : `/les-eleves-maitrisent-ils-moins-bien-la-langue-francaise/` ; gabarit « Réutiliser » ; chapô du bloc « École »

- **Commits** `32eaea2` (gabarit « Réutiliser » : « sa période », FR et EN), `ece1cb5` (chapô du bloc « École »,
  décision déléguée du lot `enseignants-ecole-et-parcours`, § D 2), `45c3010` (page Langue) : version arbitrée après la
  contre-analyse externe et décisions du § D du lot ; série des livres lus reprise de la dernière publication du ministère
  de la Culture (DEPS 2020, hors bandes dessinées), tableur archivé avec son SHA-256, garde et mutation ; quatre figures
  contrôlées par deux contrôleurs puis un contrôle final (0 bloquant, 0 gênant, trois cosmétiques corrigés) ;
  `pied_figure.coupe` : sigle d'enquête et année, nom de l'auteur, insécables (latent pour les autres générateurs, adopté
  à leur prochaine régénération).
- **Contrôles** : générateur `--check` (56 gardes), `check-figures` 0 (8 SVG), Hugo 0, `typo_build` 0, `check-all --ci` 0,
  instantané de relecture refait ; lettre justifiée (version arbitrée → publiée : six réserves reformulées, motivées dans
  `LOTS\les-eleves-maitrisent-ils-moins-bien-la-langue-francaise\LOT.md`) ; envoi armé `LANGUE-ELEVES-2026-10` : passage
  cité retrouvé en substance avant et après.
- **Servi** : déploiement `hugo.yml` 44250325498 réussi ; version servie attestée le 18/11 : texte de la page identique au
  build contrôlé (316 phrases, 0 écart), 8 SVG identiques aux fins de ligne près, PNG identiques ; gabarit servi en FR
  et en EN, chapô servi sur `/ressources/`.

### 2026-11-17 — Lot « Dette A » publié : pourquoi elle augmente, peut-elle baisser, inflation, formules du débat (FR, EN)

- **Commits** `25d1d2b` (Pourquoi), `c34c693` (Peut-elle baisser), `1c7b5ff` (Inflation), `c07760b` (Formules et gabarit
  commun `confrontation-recherche`) : version proposée du lot `dette-a` (relecture des sources : 2 P0 et 26 P1 de la
  version en ligne corrigées ; deux juges internes à l'aveugle) et corrections de la contre-analyse externe, archivée
  avant lecture et arbitrée point par point
  (`06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\dette-a\ARBITRAGE_EXTERNE.md`) ; deux corrections de langue
  à la relecture avant publication ; fiches de conception de trois pages ; registre des dates édité au plus juste.
- **Contrôles** : générateurs `--check` (224 clés, 93, 43 et 77 gardes), Hugo 0, `typo_build` 0, `check-all --ci` 0 ;
  textes servis identiques à la version arbitrée, date exceptée.
- **Servi** : déploiement `hugo.yml` 44098237292 réussi ; version servie attestée le 17/11 : huit pages identiques au
  build contrôlé (3 481 phrases, 0 écart) ; les sept pages hors lot qui emploient le gabarit commun aussi (0 écart).
### 2026-11-17 — `/les-etudiants-vont-ils-plus-mal/` : correction anticipée des passages P0 de la version en ligne

- **Commit** `1c92658` (2 fichiers) : sept passages de la page et une ligne de `llms.txt`, dans leur version
  définitive (lot `parcoursup-etudiants`, `06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\parcoursup-etudiants\ARBITRAGE_EXTERNE.md`) :
  absence d'analyse publiée restreinte à la dépression, Husky et coauteurs (2024) pour les idées et tentatives de suicide ;
  Observatoire national du suicide « dès 2016 » ; « plus touchées » précisé ; « écarts non testés » rendu à une réponse
  fréquente. Exception à la règle des pages citées, décidée par l'auteur le 17/11 ; le reste du lot attend le 20/12.
- **Contrôles** : `check-all --ci` 0, Hugo 0, `typo_build` 0, générateur `--check` (54 gardes) ; aucun nombre calculé ni
  jeton changé ; phrases citées par les envois armés présentes à l'identique ; relecture de langue des 13 phrases
  nouvelles.
- **Servi** : déploiement `hugo.yml` 44092288177 réussi, contrôle de fumée compris ; version servie attestée le 17/11 :
  texte identique au build contrôlé (299 phrases, 0 écart) ; `llms.txt` identique aux fins de ligne près.

### 2026-11-17 — `/enseignants/environnement/` publiée : sources relues, contre-analyse externe arbitrée

- **Commit** `aad0325` (15 fichiers) : version proposée du lot `enseignants-environnement` (relecture des sources,
  juge interne à l'aveugle) et les six corrections de la contre-analyse externe, archivée avant lecture et arbitrée
  point par point (`06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\enseignants-environnement\ARBITRAGE_EXTERNE.md`) :
  question 4 ouverte aux deux totaux ; corrigés 4 et 5 conditionnés ; libellés de la figure au principe de résidence ;
  unités résidentes et demande finale définies dans le pied imprimé ; licence des données de l'Insee et du SDES.
- **Contrôles** : `check-all --ci` 0, Hugo 0, `typo_build` 0 ; générateur `--check` 0, 7 mutations sur 7 ;
  `check-figures` 0, deux contrôleurs indépendants puis repasse, aucun bloquant ; fiche élève sur une page ; débordement
  0 de 320 à 1 440 px ; JSON-LD valide.
- **Servi** : déploiement `hugo.yml` 44016037692 réussi, contrôle de fumée compris ; version servie attestée le 17/11
  vers 5 h 25 : texte identique au build contrôlé (147 phrases, 0 écart), figures bureau et téléphone identiques à l'octet.

### 2026-11-16 — Lot « Repères A » publié : tabula rasa, écriture et pensée, chercheur indépendant (FR, EN), fiche AWP-05

Commande `/reprise-ressource tabula-rasa-locke comment-lecriture-a-transforme-la-pensee chercheur-independant`, préparée
puis publiée sur demande de l'auteur (« retiens Platon et la fiche AWP-05, puis publie ») ; rapport :
`D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\reperes-a\RAPPORTS\00_LOT_REPERES_A.md`.
- **Circuit** : relecture des sources par des agents neufs ; juge interne à l'aveugle, deux tours ; jugement externe à
  l'aveugle PRO-20261116-112929, qui retient la version proposée sur les trois pages, arbitré point par point
  (`LOTS\reperes-a\JUGE\ARBITRAGE_EXTERNE.md`).
- **`/tabula-rasa-locke/`** (`cef912e`) : P0 corrigé, Locke emploie la formule dès les années 1660 (écrits restés
  manuscrits) et pas seulement dans le résumé de 1688 ; les mots anglais sont ceux du manuscrit (1858) ; la cire de
  Platon (*Théétète*) avant la tablette vierge d'Aristote.
- **`/comment-lecriture-a-transforme-la-pensee/`** FR, EN (`3180b01`) : datation de Habermas discutée (Lake et Pincus,
  2006) ; débat Eisenstein-Johns ouvert ; le *Phèdre* n'admet l'écrit que « par jeu » ; mécanisme proposé, non démontré ;
  comptes de Mésopotamie.
- **`/chercheur-independant/`** FR, EN (`08b811a`) : AWP-05 pose une hypothèse, sans marginalité « fonctionnelle » ni
  circularité ; DOI et relecture à simple anonymat ; la forge ; « profils normés » sourcés ; page désormais refondue
  (`ressource.refonte`, instantanés de relecture).
- **`/awp/awp-05/`** FR, EN (`ceb9a98`) : fiche alignée sur les PDF déposés (titre complet, hypothèse, HAL, ORCID et
  revues overlay, et la conclusion sur la circularité, que la fiche inversait).
- **Contrôles** : `check-all --ci` à 0 ; liens 0 critique ; dates 83/83 ; relecture attestée (instantanés refaits,
  témoin vu mordre) ; rendu : 61 pages refondues conformes ; lettre : aucun nombre retiré (2014, 2020 et 2012 ajoutés,
  lus aux sources) ; premiers écrans du chercheur et de la tabula retestés (témoins vus mordre) ; débordement 0 de 320 à
  1 440 px.
- **Servi** : déploiement `hugo.yml` 43873759646 réussi, contrôle de fumée compris ; version servie attestée le 16/11
  vers 14 h 15 : 7 pages en HTTP 200, texte identique au build contrôlé (0 écart), une phrase nouvelle trouvée sur chacune.
- **Arbitrages restants, tranchés le même jour sur délégation de l'auteur** (`336a025`, `688226a`) : sous-titre de
  *L'Odyssée des idées* pris à sa page de titre (« De l'aube de l'humanité à l'ère numérique », celui des éditions de 682
  et 696 p. ; le sous-titre du 03/07 n'était sur aucune surface du livre), affiché sur 13 pages ; résumé d'AWP-05 et
  titres anglais d'AWP-04/05 alignés sur les dépôts ; gloses du « marbre veiné » et de « en acte » sur la tabula (premier
  écran retesté). 22 pages HTML changées, toutes lues ; `check-all --ci` à 0. Déploiement 43882700044 réussi ; version
  servie attestée vers 15 h 25 (7 pages : nouveau texte présent, ancien sous-titre absent ; tabula et Machiavel
  identiques au build contrôlé).

### 2026-11-16 — Guichet `/ressources-offertes/` : surtitres rendus comme dessinés ; Livresque sans chapô visible

Commande `/reprise-forme publications publier`, relance sur le forfait (R3 du lot ; Livresque sur décision de l'auteur du
16/11) ; rapport : `D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\forme-publications\RAPPORT.md`, section
« Relance du 16/11 ».
- **Guichet, 11 pages** : les surtitres `h2.ressources-kicker` (« Comment cela fonctionne », « Amazon », « Confidentialité »,
  « Faire circuler ce livre »…) recevaient depuis la création de la page (05/07/2026) la règle commune `.home-section h2`
  (`_page-common.scss`, spécificité 0,3,1) : titres à empattements de 22 à 28 px, filet, 48 px de marge et 32 px de
  retrait, double filet sous le filet accentué des blocs Garanties et Transmission. Règle en 0,4,1 dans
  `_ressources-offertes.scss`, comme `.livres-sous` : linéale de 12 px, un seul filet, surtitre à 18 px du bord du bloc
  (mesuré de 320 à 1 440 px, avec et sans JavaScript). Texte servi identique.
- **`/livresque/methode-et-corpus/`** : chapô visible retiré (il redisait le premier paragraphe dans le même ordre ; la
  description reste en métadonnée). `livres/list.html`, qui sert aussi cette page, n'honorait pas `sans_chapo` : il le
  fait désormais, comme `_default/list.html`. Une phrase servie en moins, aucune autre ; au téléphone, les chiffres
  canoniques entrent dans le premier écran.
- **Contrôles** : lettre sur les 12 pages (témoin vu mordre) ; périmètre du site construit (seule la page Livresque
  change, et la feuille) ; `check-all --ci` à 0 ; build et `typo_build.py` ; liens identiques avant et après ;
  débordement 0.
- **Servi** : déploiement `hugo.yml` 43831672026 réussi ; version servie attestée le 16/11 vers 9 h 35 (12 pages en
  HTTP 200, texte identique au build contrôlé, feuille `style.8aa9cc85…` identique, surtitres relevés en ligne en
  linéale de 12 px sans filet ; chapô de Livresque absent).

### 2026-11-16 — Forme du lot « publications » (AWP, série AWP) : lecture au téléphone, titres d'encadré, frise

Commande `/reprise-forme publications publier` ; rapport : `D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\forme-publications\RAPPORT.md`.
- **Pages AWP (9 FR, 9 EN), un gabarit** : le bloc « Lire ou télécharger » (`partials/awp-lire.html`, posé deux fois)
  s'affiche à la fin de l'en-tête jusqu'à 768 px, où la colonne latérale passe sous l'article : à 390 px de large,
  « Lire en ligne » arrivait entre 5 783 et 9 325 px de haut selon l'AWP, il est désormais entre 369 et 536 px, dans le
  premier écran ; un seul des deux blocs est visible à chaque largeur (mesuré de 320 à 1 440 px, avec et sans
  JavaScript). Deux lecteurs simulés sur deux trouvent « Lire en ligne » pour premier geste ; témoin trompeur vu mordre.
  Titres d'encadré (Résumé, Abstract, Informations bibliographiques, Comment citer, Working papers liés) : deux classes,
  pour que la règle commune `.content-reading h2` (`_page-common.scss`) ne leur pose plus filet, retrait de 32 px ni
  corps de titre de section. Listes du gabarit (fil d'Ariane, mots-clés, papiers liés, série) sorties du décalage de
  `main ul` (`_typography.scss`). Interligne propre des titres de la colonne : les accents des capitales n'y sont plus
  rognés (« TÉLÉCHARGER »).
- **Frise de l'arc** (`_serie-awp.scss`, sert `/serie-awp/` et la définition de l'anthropie, FR et EN) : autant de
  colonnes que d'étapes (la septième, « Éprouver », passait seule sous la première sur une grille de six) ; jusqu'à
  960 px, une étape par ligne le long d'un filet vertical.
- **Texte servi** : identique sur les 44 pages du lot, sauf la seconde copie du bloc de lecture (4 lignes déjà présentes
  sur chaque page AWP) ; contrôles à 0 (`check-all --ci`, build, `typo_build.py`, liens identiques avant et après, dates,
  rendu, relecture) ; débordement 0 sur 46 pages × 5 largeurs.
- **Non publié, décision de l'auteur** : `/livresque/methode-et-corpus/` sans chapô visible (il redit le premier
  paragraphe) ; correctif d'une ligne dans le lot.
- **Publié** : `0e69313` (gabarit AWP), `7a7e240` (frise), `63d63ab` (ce journal), poussés (`70ce02c..63d63ab`) ;
  déploiement `hugo.yml` 43825287649 réussi ; version servie attestée le 16/11/2026 à 8 h 41 : texte des 44 pages
  identique au build contrôlé, feuille de style servie identique à celle du build (`style.f83d23e3…`). Retour arrière :
  `git revert` du commit, puis poussée.

### 2026-11-15 — `/quest-ce-que-lanthropie/` : boutons de la spirale rétablis, chiffres des trois questions marqués

- Boutons d'exemples (Le schéma, Rome, Dette publique, Environnement, Numérique) rétablis sur la forme courte de la
  spirale, à la demande de l'auteur (`0d6500a`) : ils en avaient été retirés le 30/10 (`b9441fa`, contre-expertise
  jessop-12). Légende courte, clé des cinq états et lien vers `/boucle-anthropique/` inchangés.
- Chiffres 1, 2, 3 des « trois questions fondamentales » : serif, 1,75 rem, graisse 500, couleur d'accent (`02995aa`).
- Contrôles : build 0, `check-all --ci` 0 ; rendu servi vérifié FR et EN à 1920 et 386 px (5 boutons, sans débordement).

### 2026-11-13 (suite 2) — Décisions déléguées par l'auteur : clarté pour le lecteur

L'auteur : « Je te laisse arbitrer ce qui est le plus pertinent du point de vue de la clarté pour le lecteur. »
- Cartes de partage : le texte secondaire (adresse, années, légendes des mini-figures) passe de (150, 146, 143),
  2,6 à 2,8:1 sur le fond, à #686560, 4,81:1 au plus sombre (`og_dossier_dette.URL_GREY`, `og_ressources_livre_base.URL`) ;
  le mois et l'année se soudent (« 8 septembre / 2025 », « October / 2017 ») ; 158 images régénérées par leurs
  seize générateurs ; comparaison pixel à pixel : 151 ne changent que par ce gris, les 7 autres par la coupure de la
  date (accroche anglaise des « Onze formules » : « 8 September 2025, ten-year yields », sans « On », pour tenir sur
  deux lignes).
- Index des ressources : le bloc des guides s'appelle « Chiffres et règles, vérifiés à la source » (« Figures checked at
  source » en anglais, où la page juridique n'existe pas), et ses pages le portent dans leur ligne d'appartenance ;
  « Données et droit » était ambigu pour quatre lecteurs sur sept.
- `/combien-de-temps-une-erreur-reste-inscrite/` : trois exemples de la peine du 2°, prononcés à la place de
  l'emprisonnement (art. 131-3), et le cas inverse : un emprisonnement sous bracelet électronique (art. 132-25) ou avec
  sursis et travail d'intérêt général reste un emprisonnement, dont la durée fixe le délai.
- `/en/radioactive-waste-volume-or-radioactivity/` : « construction licence » (art. L. 593-7 et L. 593-11).
- Non retenus, faute de gain pour le lecteur : « Courriel » dans la barre de partage (il périmerait les instantanés de
  tout le site) ; une graphie nouvelle de « 1er ».
- Poussé sur demande de l'auteur (`e0812dd..56ec209`) ; déploiement `hugo.yml` 43393816179 réussi ; version servie
  attestée le 13/11/2026 à 9 h 33 : HTML des quatorze adresses identique au build contrôlé, aux empreintes de cache
  près ; 170 fichiers statiques (157 cartes, figures, `llms.txt`) identiques au commit.

### 2026-11-13 (suite) — Lot « guides » : arbitrage externe, relectures, contrôleurs des figures ; Parcoursup à 320 px

Pièce externe remise par l'auteur, archivée avant lecture, arbitrée par écrit (`06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\guides\ARBITRAGE_EXTERNE_2026-11-13.md`) ;
fiches de conception des cinq pages, section du 13/11/2026.
- `/combien-de-temps-une-erreur-reste-inscrite/` : réhabilitation légale à cinq ans (art. 133-13, 2°) et six mois du permis
  (art. L. 223-6, al. 3) rendus au texte ; condition des six mois portée par l'infraction commise dans l'intervalle ;
  condition commune aux trois délais en tête ; question fréquente « au-delà de ces trois cas ». Frise régénérée : libellé
  du permis, un cas par ligne, soudures (fins de ligne sur un mot-outil 7 et 14, contre 10 et 17).
- Data centers : 800 MW sans date de mesure (figure régénérée, FR et EN) ; chapô sur une seule base de date (14 GW de
  novembre 2025) ; « En France ». Déchets : explication causale retirée ; Cigéo « n'a pas encore reçu son autorisation de
  création » (déclaré d'utilité publique en 2022) ; titre anglais. Découplage : chapô ouvert par la grandeur rapportée ;
  bandeau sans le repère « 1,8 fois » (lu comme une cause), intensité nommée d'abord, consommation mondiale en tête.
  Dépense imprévue : « Pour l'ensemble de l'Union, France comprise, l'écart est lui aussi plus grand avec des enfants
  que sans ». Ligne d'appartenance des cinq guides : « Analyses de séries et de textes officiels ».
- `/parcoursup-quelles-chances-d-etre-admis/` : `.cartes-paire` en `minmax(0, 1fr)` dès le téléphone ; la version en ligne
  dépassait de 3 px à 320 px (témoin), la version corrigée ne dépasse plus.
- Contrôles : relecteur de langue indépendant (deux passages, aucun P0 ni P1) ; deux contrôleurs indépendants par figure,
  trois passages pour la frise ; tests du premier écran, troisième et quatrième tours ; `check-all --ci` 0, liens, rendu,
  dates 83/83 ; 0 débordement sur dix versions, onze largeurs, avec et sans JavaScript. La mesure des débordements vérifie
  désormais le statut HTTP : sans `MSYS_NO_PATHCONV=1`, Git Bash réécrivait les adresses et l'outil mesurait une page 404.

### 2026-11-13 — Lot « guides » : reprise du style (mise en relief de la règle 17, adaptée à chaque sujet)

Consigne de l'auteur : une mise en page « ultra lisible », au niveau de `/parcoursup-quelles-chances-d-etre-admis/`, sans
dupliquer son plan. Étude, choix et mesures : `06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\guides\ETUDE_STYLE.md`.
Organes existants seulement ; les phrases arbitrées ne changent pas, elles prennent une forme ; aucune modification de fond
(`lastmod`, journal, dates affichées inchangés).
- `/combien-de-temps-une-erreur-reste-inscrite/` (FR) : quatre situations et « Ce que montrent ces durées » en cartes, les
  trois bulletins du casier en cartes numérotées, la réhabilitation légale en fiche, dix paragraphes coupés.
- Data centers, déchets, découplage, dépense imprévue (FR, EN) : trois repères sous le chapô (jetons ; périodes des data
  centers en clair, comme le chapô), cartes numérotées (mécanismes, contrôles de robustesse), paire de cartes (Union
  européenne), fiche d'étapes (Cigéo), grille de part et d'autre du seuil de pauvreté (dépense), paragraphes coupés.
- Repères éprouvés : conclusions interdites de chaque page, relecteur indépendant (aucun P0, P1 traités), deux tours de
  lecteurs du premier écran et un témoin trompeur vu mordre (`LOTS\guides\P\premier_ecran_style.md`) ; constats sur des
  chapôs arbitrés laissés à l'auteur (`LOTS\guides\A_ARBITRER.md`).
- Organes : `imp-val` reçoit la variante « css » de `psup-val` ; une espace sépare libellé et texte des fiches et des grilles
  (« Étape 216 juillet » à l'extraction ; invisible à l'écran).
- `/parcoursup-quelles-chances-d-etre-admis/` (demande de l'auteur) : la même espace dans sa fiche, sa grille et sa barre de
  composition (« Étape 1Tous les candidats », « un an aprèsdeux sur trois66,9 % », « bac technologique42 ») ; texte servi
  changé à ces seuls endroits, rendu inchangé, 113 gardes du générateur passées, instantané refait. Préexistant, non traité :
  à 320 px, deux cartes dépassent leur colonne de 3 px (libellés insécables de la barre de composition, cause probable).
- Contrôles : `check-all --ci` 0, build CI et typographie 0, liens 0 critique, rendu 0, dates 83/83 ; 198 rendus (neuf
  versions, onze largeurs, avec et sans JavaScript) sans débordement ; instantanés de relecture refaits.

### 2026-11-12 (suite 2) — Niveau : figure non collante, lecture recomposée (contre-expertise PRO-20261112-045621)

- `position: sticky` retiré de `.figure-lecture` (la figure sortait sous la barre d'onglets en fin de bloc). Trois
  colonnes de lecture coupées à une articulation du raisonnement, la suite sous le bloc : lecture au plus +127 px de sa
  figure (avant : +689 en « seconde »). Une phrase : « revient près de la baisse observée » → « n'en est pas réduite ».

### 2026-11-12 (suite) — `/le-niveau-des-eleves-baisse-t-il/` : trois corrections décidées par le contradicteur externe

- Retrait du décompte « dans 12 pays sur 28, PISA évolue plus favorablement que TIMSS » (points bruts de deux échelles),
  dans la page et le jeu (`affichage.t3_autre`) ; « peu liées » reste (corrélation). Recul du milieu et du sommet dit
  « en lecture et en mathématiques » dans les synthèses. « Revient à peu près au niveau observé » → « la baisse n'en est
  pas réduite » (VERDICT_7, B : robustesse non tenue), cinq occurrences. 116 gardes, 32 mutations vues mordre.

### 2026-11-12 — `/le-niveau-des-eleves-baisse-t-il/` : version définitive du pilote « intelligibilité » publiée

- **Page** : version définitive du pilote (jugée à l'aveugle par le contradicteur externe ; arbitrages
  `PRO-20261112-000538` et `REPONSE-04` du chantier `06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\` de D:\PRO) :
  significativité définie, corrections d'exactitude (périodicité de PISA, effort déclaré, catégorie « première »,
  longue période membre par membre), synthèse, repères et figure-lecture sur le modèle Parcoursup. Fenêtre 2021-2024 du
  test de seconde nommée partout où la page dit « monte » ; part des 15 ans encore au collège affichée au dixième
  (24,1 % puis 9,5 %, sous « moins d'un dixième »). Fiche de conception versée (`docs/conception/`), instantané de
  relecture refait, date de fond du 11/11 ajoutée à l'historique de `data/dates_affichage.json`.
- **Extrait** : effort déclaré recalculé sur les niveaux (la colonne de différence de la DEPP, figure 31 web de la
  NI 26-40, est désalignée à partir du Luxembourg) : 37 pays, rang inchangé ; protocole 8 (`p8_premiere`) entré.
- **Générateur** : 117 gardes (99) ; nouvelles : trois affirmations sur « première et après », 37 pays, aucune valeur
  saisie dans les repères et les résultats en une phrase ; 32 mutations, toutes vues mordre. Figure des évaluations :
  « la variation comparée ».
- **Ouvert** : les écarts relevés par la relecture des sources du second calibrage et encore présents (environ vingt,
  surtout déjà en ligne avant ce jour), dans `LOTS\niveau\A_ARBITRER.md` du chantier : à faire juger avant correction.

### 2026-11-11 — Texte orange des figures : orange foncé (décision de l'auteur) ; constats des deux contrôleurs indépendants

- **Décision de l'auteur** (« Je valide l'orange foncé pour le texte ») : l'orange de la charte `#eb6834` (3,20:1) reste
  la couleur des marques ; tout texte d'une série orange, vive ou atténuée (`#b8703f`), s'écrit en
  `pied_figure.ORANGE_TEXTE` (`#b8420f`, 5,49:1 sur blanc, 5,0:1 sur fond teinté). Teinte passée à
  `validate_palette.js` avec le bleu : toutes vérifications tenues ; un second orange de texte pour les repères anciens
  ne s'en distinguerait pas (écart 6,9 pour un seuil de 15), d'où une seule encre orange. Organe :
  `pied_figure.encre_texte(couleur)` rend l'encre du texte d'une couleur de série ; `parite()` lit les deux couleurs.
- **Application** : 303 textes recolorés dans 15 générateurs et 91 figures ; l'opacité de 85 % des libellés de crise
  (2,58:1) est retirée du texte. Contrôle d'ensemble, indépendant des lots : plus aucun texte en `#eb6834` ni
  `#b8703f` ; hors couleur, seules les figures corrigées ci-dessous diffèrent du commit `5c1409d`. `check-figures.py`
  refuse désormais le texte orange vif (témoin).
- **Seconde décision de l'auteur** (« Je valide l'encre foncée sur les marques orange et grises ») : le texte posé SUR
  une marque demande sa couleur à `pied_figure.encre_sur(couleur)`, blanc sur le bleu (8,1:1), encre `#0A0A0E` sur
  l'orange (6,2:1) et les gris (5,5 à 6,1:1). 78 textes dans 19 figures et 9 générateurs (pastilles du schéma
  d'emprunt, segments des barres) ; rien d'autre que leur couleur ne diffère. R7 n'a plus aucune exception : relevé
  indépendant sur les 278 figures, 0 texte sous 4,5:1 (2 900 au départ de la journée).
- **Bande de période, arbitrage délégué par l'auteur « au mieux de la lisibilité »** : sur une série annuelle, la bande
  couvre exactement les points des années qu'elle nomme (demi-année avant le premier, demi-année après le dernier).
  Appliqué à la bande « 2014-2017 » des collectivités : figure détaillée, version téléphone (qui porte maintenant sa
  période sous la bande) et carte de partage (seules les quatre cartes « collectivités » changent). Les bandes de
  crise du dossier dette, bornées à la main et validées sur maquettes le 28/09, ne sont pas concernées. Règle au
  `CLAUDE.md`, « Figures de données ».
- **Contrôleur indépendant « géométrie et données »** (état `5c1409d` contre `c2b25c2`, 278 figures) : aucune donnée
  ni aucun nombre changé ; 71 figures recalculées sur leurs coordonnées, écart maximal 0,049 % de l'étendue ; les huit
  traits « moitié des lois » sont à la moitié exacte. Corrigé à sa suite :
  - `niveau-baisse` (détaillée et téléphone) : la figure annonçait 38 pays et en montrait 37 ; la Turquie, hors de
    l'échelle (+44, +41, +69 points), était tracée au-delà du cadre. Flèche au bord de l'échelle, nom et valeur ; garde
    qui arrête le générateur si un autre pays sort de l'échelle. Page datée du 11/11, journal de la page complété.
  - `collectivites-investissement` : les pointillés des municipales s'interrompent derrière les textes (trois lignes
    traversaient celui de 2020 de 10 à 22 px depuis le passage à 11 px).
  - `appliquer-lois` (téléphone) : accord en nombre (« 1 divergente », « 0 divergente »).
- **Contrôleur indépendant « rendu servi »** (site en ligne, 53 pages, six largeurs, 140 figures, 270 captures
  regardées) : aucun texte sous 12 px, aucun débordement, impression et couche d'agrandissement conformes, 274 SVG
  servis identiques au dépôt. Corrigé à sa suite :
  - **figure « dette longue »** du bloc « dette en chiffres » (`partials/dette-chiffres.html`) : restée au point de
    bascule de 600 px, elle servait la version détaillée à 447 px de large à 601 px d'écran (texte de 6,8 px). Même
    bascule à 899 px et même plafond que les autres ; `essai_figures_site.py` la mesure désormais (142 figures).
    Seuil de R6 réaligné sur la largeur la plus étroite réellement servie (786 px, dans ce bloc ; 804 dans un repli).
  - `delais-admissions` : chaque pointillé part de la hauteur de sa propre étiquette (celui de 2010-2011 se logeait
    sous l'étiquette de 2021).
  - `schema-emprunt-etat` (anglais) : le pied imprimait une adresse en 404 (`/en/who-pays-public-debt/`).
  - `dette-monde-stock` (téléphone) : le Danemark manquait (26 pays contre 27 en version détaillée).
  - `dette-generations-actifs` (téléphone) : « 14 % », segment trop étroit, s'écrit sous son segment.
  - `charge-encours-taux` (téléphone) : le point noir de la variation, annoncé par la légende de la page, est dessiné.
  - 22 figures détaillées sans fond blanc opaque (coût de la dette, « qui paie ») : les arcs du fond de page
    traversaient leur tracé. Fond posé une fois, dans `pied_figure.pied()` ; `check-figures.py` l'exige sur le site.
  - coupure des lignes : mois anglais soudé à son année (« 8 September / 2025 ») ; espace retirée devant « % » dans la
    figure anglaise des formules.
- **Contrôles** : `check-figures.py` 278 figures à 0 (témoins compris) ; `check-all --ci`, build, typographie, liens,
  dates, rendu à 0 ; relecture : une seule phrase nouvelle depuis l'état poussé (note de la figure PISA), instantané
  refait ; hauteurs déclarées dans les pages conformes (92 lues), onze hauteurs changées ; essai sur build local :
  53 pages, 994 rendus, 0 défaut.
- **Ouverts, techniques** (relevés par les contrôleurs, non traités) : `qui-paie-exposition` téléphone, étiquette
  « ≥ ×5,5 » loin de sa barre ; `taux-marche-apparent`, creux de 2020 imprimé « −0,1 » pour une série publiée à −0,15
  (arrondi du flottant, convention de `langue_generee`) ; spirale anthropique et mini-schémas de l'accueil sous 12 px
  au téléphone (schémas de concept, hors figures de données) ; PDF A4 : plus petit texte 7,15 pt ; libellés au contact
  d'une courbe ou d'un filet de grille (liste dans les rapports, dossiers `ctrl_d` et `ctrl_e` de la session).

### 2026-11-11 — Texte des figures : 11 px au moins et encre atténuée, dans les 31 générateurs ; impression et couche d'agrandissement

- **Demande de l'auteur** : corriger dans les générateurs les deux points laissés ouverts le matin (texte gris à
  3,1:1 ; plus petit texte à 10,2 px à 900 px d'écran). État de départ, mesuré : 267 figures sur 277 en défaut,
  environ 1 700 textes sous 11 px dans 22 générateurs (8 à 10,5 px), texte gris `#96928f` (3,09:1) ou `#898781`
  (3,59:1) dans presque tous.
- **Organe commun** (`scripts/pied_figure.py`) : `ENCRE_ATTENUEE = "#6f6c66"` (5,23:1 sur blanc, 4,65:1 sur le plus
  foncé des fonds teintés), `POLICE_MIN = 11` (figure détaillée, 720 de large), `POLICE_M_MIN = 13` (figure téléphone,
  300 de large). Seuils tirés d'une mesure sur les 52 pages servies : la version détaillée s'affiche à 804 px au plus
  étroit (dans un repli, à 900 px d'écran), la version téléphone à 277 px (320 px d'écran). Les générateurs importent
  ces valeurs ; seul le TEXTE gris change, les marques grises gardent leur gris (constantes dédoublées là où une même
  couleur servait aux deux).
- **Verrou** (`scripts/check-figures.py`, dans `check-all --ci`) : R6, aucun texte sous 12 px affichés à la plus
  petite largeur servie, et toute figure détaillée a sa version téléphone ; R7, contraste du texte avec son fond
  (blanc, ou dernière forme pleine dessinée sous lui) d'au moins 4,5:1. Témoin : chaque règle mord, le cas propre passe.
  Indépendant des générateurs : ils déclarent une police, le contrôle mesure la taille affichée.
- **Résultat** : 278 figures, 0 défaut. Sur un build local, 53 pages et 980 rendus : plus petit texte affiché 12,3 px
  à 900 px d'écran (10,2 avant), 15,6 px à 390 px ; aucune hauteur déclarée dans une page ne diverge de son SVG
  (47 lues). Huit hauteurs changent ; trois pages suivent (`formules`, français et anglais ; `étudiants`).
- **Mises en page reprises** là où le texte plus grand mordait (dans le générateur, rendu regardé) : grille des onze
  formules (colonnes), cascade de la dynamique (« Ajustements / flux-stock »), achats de la Banque de France (tracé
  resserré de 2,7 %), `niveau-baisse` (tracé resserré de 20 px), `appliquer-serie`, `delais-admissions` (tracé descendu
  de 6 px), `referendum-registre` (« 75 % » à gauche de son point), `adopter-493`, collectivités (libellés sur deux
  lignes, étiquettes de la figure Europe sous la courbe), `acces-superieur` (barres élargies), `empreinte-carbone`
  (noms au-dessus des barres), `lycee-heures` (valeurs à l'encre foncée sur le bleu clair).
- **Coupure des lignes** (`pied_figure.coupe`) : un nombre ne se sépare plus de son unité (Md€, pts, fois…), de son
  mois, de la suite de ses milliers ni de la parenthèse qui l'ouvre. Relevé d'avant : « environ 90 / Md€ »,
  « le 8 / septembre 2025 », « (98 / lois sur 214) », « 1 / 200 » pour 1 200.
- **Défauts antérieurs corrigés au passage** : la figure « empreinte carbone » n'avait pas de version téléphone (seule
  du site : texte de 5,6 px sur téléphone, hors du champ de tous les essais) ; la version téléphone de
  `appliquer-lois` annonçait un « trait noir : la moitié des lois » qu'elle ne dessinait pas ; « -0.1% en 2020 » dans
  la figure anglaise des taux (« in ») ; pointillés traversant « 45 % » (`referendum-registre`, téléphone) ; courbe
  traversant « 28,9 » (`lycee-classes`, téléphone) ; `data/sources_maj.json` ne déclarait pas les versions téléphone de
  trois figures, que le robot aurait régénérées sans les commiter.
- **Second contrôle du rendu (rapport reçu après le push du matin), constats vérifiés sur le site en ligne puis
  corrigés** : à l'impression, les 139 figures sortaient à 460 px de large, soit 4,8 pt (plafond de largeur sans
  `screen` ; 698 à 730 px après) ; couche d'agrandissement : la page sautait de plusieurs centaines de pixels à la
  fermeture, la tabulation partait derrière la couche, le bouton « Fermer » faisait 31 px et sortait de l'écran, l'aide
  était sous l'image ; de 445 à 600 px la figure se décalait de 8 px à gauche du texte ; repères de la page Parcoursup
  coupés avant l'année. Essai : `essai_couche.py` du dossier de travail (18 échecs sur le site d'avant, 0 après hors
  une coupure naturelle à 768 px) ; `essai_figures_site.py` lit désormais la largeur imprimée sur toutes les pages.
- **Données : aucune valeur changée.** Dix-sept `data/figures_*.json` reçoivent des espaces insécables (texte du pied
  relu dans le SVG). `data_centers.json` : relevé du 11/11, RTE a republié ses deux documents le 10/11 (nouvelles
  empreintes, mêmes valeurs ; instantanés de relecture refaits). Dates de référence dans `dette_collectivites.json`
  et `dette_generations_controles.csv`.
- **Ouverts, décision de l'auteur** : texte dans l'orange de la charte (301 textes, 3,20:1 ; 2,58:1 pour les libellés
  de crise à 85 % d'opacité) et texte blanc sur une marque orange ou grise (44 textes), déclarés par R7 ; proposition
  essayée hors dépôt : orange foncé `#b8420f` (5,5:1) pour le texte seul.
- **Ouverts, techniques** : les PNG rendus par le robot le sont en DejaVu Sans, 15 % plus large qu'Arial (titres des
  figures « collectivités » au bord du cadre) ; quatre figures ont moins de 7 % de marge en police système large ;
  valeurs posées sur un filet de grille (`qui-paie`, `lycee-classes`, `dette-longue`) ; agrandissement sans gain au
  téléphone ; figure de 460 px calée à gauche de 601 à 899 px ; onglets du dossier de 28 px de haut au téléphone ;
  `update_dette_generations.py --hors-ligne` réécrit une valeur du CSV par arrondi (lancé en ligne ici) ;
  `update_dette_collectivites.py` ne valide pas le certificat d'OFGL sur ce poste (lancé avec le magasin `certifi`).
- **Contrôles** : `check-all --ci`, build, `typo_build`, liens, dates, rendu, relecture à 0. Les deux contrôleurs
  indépendants du skill `controle-figures` sont lancés sur le site déployé.

### 2026-11-11 — Figures de données : version téléphone servie jusqu'à 899 px ; agrandissement à la largeur de l'écran

- **Défaut de l'organe commun, mesuré sur le site en ligne** (52 pages, 139 figures, sept largeurs) : de 601 à 860 px
  environ, la version détaillée d'une figure, dessinée pour 720 px, était servie plus petite que son dessin ; plus
  petit texte affiché : 6,0 px à 601 px, 8,1 px à 768 px. Trouvé par le contrôle indépendant du rendu de la page
  Parcoursup.
- **Correctif** : point de bascule du `<picture>` porté de 600 à 899 px, à l'écran seulement
  (`media="screen and (max-width: 899px)"`) : 46 `<source>` dans 22 fichiers de contenu (seul l'attribut change) et le
  shortcode `figure-svg` ; plafond de 460 px de large pour la version téléphone de 601 à 899 px (`_components.scss`).
  Après : version téléphone sur les 139 figures jusqu'à 899 px (plus petit texte 16,9 px), version détaillée à partir
  de 900 px (10,2 px à 900, 11,8 à 1 024, 12,0 à 1 280) et à l'impression. Hors champ, déclaré : la figure de
  l'accueil et de `dette-chiffres`, et la boucle anthropique (768 px), qui ont leur propre mise en page.
- **Agrandissement d'une figure** (`static/js/figure-zoom.js`, `.figure-zoom`) : la couche bornait l'image par la
  hauteur de l'écran ; une figure téléphone tombait à 188 px de large (366 dans la page), une figure d'ordinateur
  s'ouvrait à 748 px (864 dans la page). Elle donne maintenant la largeur de l'écran, au plus le double de la largeur
  de dessin, et défile si elle dépasse l'écran : 378, 600 et 1 248 px aux trois écrans d'essai. Aide « Toucher pour
  fermer » sur écran tactile. La largeur de dessin se lit dans l'attribut `width` de la source affichée :
  `naturalWidth` est faux pour ces SVG, qui n'ont qu'un `viewBox`.
- **Page Parcoursup** : quand la version téléphone de la première figure est servie, « Le résultat en une phrase »
  s'affiche avant elle (21 px au-dessus, au lieu de 1 574 px sous son sommet à 390 px) ; ordre d'affichage seulement,
  le document garde la figure en premier (conseil de la session, accepté par l'auteur au commit). Barre de composition
  par bac en deux tons neutres (le bleu des séries y prenait un autre sens).
- **Contrôles** : `essai_figures_site.py` du chantier Parcoursup (52 pages, 973 rendus de figure, impression,
  agrandissement à trois écrans) à 0 ; `check-all --ci`, build, typographie, liens, rendu (témoin compris), dates,
  replis à 0 ; recette sur quatre pages, français et anglais, avec `recette.py` qui contrôle désormais la version
  téléphone jusqu'à 899 px. Règle écrite : CLAUDE.md, « Version servie et agrandissement d'une figure ».
- **Restent ouverts, générateurs de figures (toutes les pages)** : texte atténué des figures (graduations, crédit) à
  3,1:1 de contraste ; plus petit texte d'une figure à 10,2 px à 900 px de large.

### 2026-11-11 — Parcoursup : mise en relief de la page (maquette B+) et correction de la population de la répartition par bac

- **Correction de fond, sur la page publiée le matin** : dans les données ouvertes, `part_acces_gen`, `part_acces_tec`
  et `part_acces_pro` répartissent les seuls **élèves de terminale** en position de recevoir une proposition ; la page
  écrivait « candidats », mot de la définition de la notice (p. 3) que son dictionnaire des variables (p. 11) et le
  portail démentent. Preuve sur le jeu 2025 du portail : 60 formations sans élève de terminale classé ont leurs trois
  parts à 0. Quatre passages corrigés (texte, légende, FAQ, détail des sources), définition du jeu précisée
  (`data/` et `static/parcoursup.json` : une ligne), trois formules retirées par la garde 8, une mutation. Trouvé par
  le contrôleur indépendant « géométrie et données » de la mise en forme. Entrée au journal interne de la page.
- **Mise en relief (maquette B+, validée par l'auteur : « je valide ce type de présentation »)** : trois repères sous le
  chapô à partir de 600 px (`partials/reperes-page.html`, front matter `reperes:`), exemple en encadré avec cent cases
  (`psup-cent`), figure et lecture côte à côte à partir de 1 280 px, grille des formations à 90-99 %, fiche Parcoursup
  à partir de l'étape 1, taux d'accès et admissions en **deux encadrés distincts** (pas deux barres : populations et
  dates différentes), cartes numérotées, limites et FAQ sur deux colonnes à l'ordinateur
  (`assets/scss/_ressource-relief.scss`, `faq-visible colonnes="2"`, `psup-val "…" "css"`). Les phrases du
  raisonnement ne changent pas. Règles du type de présentation : CLAUDE.md, doctrine éditoriale, point 17.
- **Contrôles** : générateur à 113 conditions de garde, 40 mutations sur 40 (garde 6 étendue aux repères et aux
  encadrés) ; `check-all --ci`, build, typographie, liens, rendu, dates, replis à 0 ; recette de 320 à 1 600 px ;
  deux contrôleurs indépendants (aucun défaut bloquant de rendu ; nombres et largeurs exacts) ; instantané de
  relecture refait (261 phrases). Détail, écarts à la maquette et défauts non traités : fiche de conception, étapes.
- **Restent ouverts, organes communs** : entre 601 et 860 px la version ordinateur d'une figure est servie plus
  petite que son dessin (texte sous 12 px) ; au téléphone, l'agrandissement au toucher réduit la figure. Non traités :
  ils valent pour toutes les figures du site et se décident avec l'auteur.

### 2026-11-11 — Barre de dossier : libellés courts dès le HTML (sans JavaScript, le bloc École débordait de 342 px)

- **Défaut** : sans JavaScript, à 1 280 px, les cinq pages du bloc « École, lycée et université » débordaient de 342 px
  depuis l'ajout du cinquième onglet (page Parcoursup, publiée le matin) : les libellés longs de la barre demandaient
  1 590 px pour 1 216, et seul le script les remplaçait par les libellés courts. Trouvé par le contrôle « sans
  JavaScript » de la maquette de mise en forme de la page Parcoursup ; la recette du matin tournait avec script.
- **Correctif** : `layouts/partials/dossier-barre.html` pose `is-court` dès le HTML ; le script retire la classe puis
  la remet si les libellés longs débordent. Avec JavaScript, rien ne change.
- **Essais sur le build local** : sans JavaScript, 48 pages × 6 largeurs (320 à 1 680 px), aucun débordement, témoin
  positif sur la page en ligne (342 px) ; avec JavaScript, 192 états finals identiques à ceux du site en ligne ; relevé
  image par image au chargement, processeur et réseau ralentis, 12 pages à 390 et 1 280 px : mêmes états peints avant et
  après, même décalage de mise en page, témoin positif (basculement injecté). `check-all --ci` à 0. Scripts des essais :
  `D:\PRO\06_PROMOTION\RECHERCHE_RESSOURCE_UNIVERSITE_2026-11-03\outils_exploratoires\essai_barre.py` et
  `essai_saut_barre.py` (essais ponctuels, pas un contrôle permanent).
- **À retenir** : un organe qui se règle par script s'essaie aussi sans script, et à chaque onglet ajouté à une barre.

### 2026-11-11 — Parcoursup, page A : générateur, figures et page écrits ; publiée le 11/11 sur décision de l'auteur

- **Publication (11/11/2026, « pousse la page en ligne »)** : `/parcoursup-quelles-chances-d-etre-admis/`, avec son jeu
  (`/parcoursup.json`, `/parcoursup.csv`), ses figures, sa carte de partage ; ligne ajoutée à `static/llms.txt`.
  Publiée avant la relecture contre les fiches Parcoursup 2027 (17/12/2026), qui reste à faire ce jour-là, et sans test
  sur des lecteurs réels (aucun disponible dans l'immédiat). Écart entre le fichier du ministère et sa notice sur la
  formation prise en exemple : documenté dans la page, signalement au producteur en cours (formulaire du portail).

- **Page écrite (phase B)** : `content/parcoursup-quelles-chances-d-etre-admis/_index.md` (bloc `ecole`, FR seul, type
  `quantitatif`, rang 40), tous les nombres en jetons (`psup-val` ; `{psup.*}` câblé dans
  `layouts/partials/desc-figures.html`). Carte de partage et vignette : `scripts/og_dossier_dette.py --parcoursup`
  (`static/images/og-parcoursup.jpg`, `vig-parcoursup.jpg`). Registre : ligne `parcoursup` de `data/sources_maj.json`
  (mode manuel, à revoir avant le 31/03/2027). Générateur étendu après la pièce 07 : bloc `cohorte` (formations
  comparées sur les trois sessions, au jeu, au CSV et au témoin), seuils nommés et affichés par jetons `seuil_*`.
  Contrôles : 95 conditions de garde sur la page réelle, 758 jetons, 37 mutations sur 37 ; `check-all --ci` à 0 ;
  `hugo --minify` à 0 ; `typo_build.py`, `audit-liens-build.py`, `check-rendu-ressources.py`, `check-dates-build.py`,
  `check-replis.py` à 0 ; recette de 320 à 1 600 px conforme ; instantané `docs/relectures/` (236 phrases).
  Panel après et gate éditorial : `PANEL_APRES_2026-11-11/DIAGNOSTIC.md` du chantier (cinq corrections appliquées).
  **Contre-expertise de la page arbitrée** (pièce 08, `ARBITRAGE_PIECE_08_2026-11-11.md` du chantier) : trois P0 levés
  — la définition dit « dont le rang permettait de recevoir une proposition » ; « le conseil tient » retiré (les
  résultats décrivent des formations, pas le réalisme d'un vœu) ; répartition par bac de l'exemple d'Illkirch : le
  fichier du ministère (42, 58, 0 %) et sa notice méthodologique (49, 50, 1 %) divergent, la page garde le fichier et
  documente l'écart. Deux formules ajoutées à la garde de prose (« le conseil tient », « et elle seule »). 97 conditions
  de garde ; contrôles, recette et instantané refaits.
  Tranché par l'auteur le 11/11 : l'appel au livre reste le bloc commun du site (avis contraire du contradicteur
  écarté) ; pas de lecteur réel dans l'immédiat. **Non fait** : test sur des lecteurs réels, relecture contre les
  fiches Parcoursup 2027 (17/12/2026), `static/llms.txt` (à la publication), accord de l'auteur.
  **⚠ La page n'est pas en brouillon** : ses fichiers, une fois commités et poussés, la publient. Les ajouts faits à
  `scripts/og_dossier_dette.py` (carte dans la liste par défaut) et à `data/sources_maj.json` supposent
  `data/parcoursup.json` et `scripts/update_parcoursup.py` : ne pas les commiter sans eux.
  Constat hors chantier : `check-relecture.py --strict` rend 2 (45 autres pages, ligne de date changée depuis leur
  relecture) ; alerte non bloquante, non traitée ici.
- **Contre-expertise externe des figures arbitrée (pièce 06, `ARBITRAGE_PIECE_06_2026-11-11.md` du chantier)** : deux
  figures gardées. Corrections dans `scripts/update_parcoursup.py` : clé de la figure 1 (« au moins huit formations sur
  dix », condition gardée ; bande « tranche de départ, placée sur le même axe ») ; gris des séries secondaires ramené
  au gris des autres figures (`#8a8781`, 3,58 pour 1 sur blanc contre 2,94) et liseré blanc sous la barre grise ; une
  phrase dans les notes de la figure 2 ; indicateurs d'ensemble `part_baisse`, `part_hausse`, `part_inchangee`,
  `variation_moyenne` (jeu, CSV, jetons, témoin) ; formules « le plus souvent » et « personne ne peut calculer »
  ajoutées à la garde de prose. **Garde 4 durcie** : une clé de transition absente du témoin arrête la génération
  (elle n'était comparée à rien). 81 conditions de garde, 741 jetons, 35 mutations sur 35, `check-figures.py` à 0 sur
  les quatre SVG, `check-all --ci` à 0, `hugo --minify` à 0. Figures recontrôlées par des contrôleurs indépendants
  après correction : géométrie et données sans écart (152 marques, 338 nombres, vingt mutations détectées) ; deux
  lectures du rendu sans défaut bloquant, dont sont sorties les dernières formulations (clés, notes, bande de la
  tranche de départ prolongée au-dessus et au-dessous des barres, « formations comparées », 172 formations reclassées
  dites non dessinées, « Licences (hors accès santé) »).
  Autre point commun aux figures du site, non traité ici : l'attribut `font-variant-numeric` posé sur `<svg>` est sans
  effet dans Chrome (269 SVG, `scripts/pied_figure.py`).
  Point commun aux figures du site, non traité ici : le texte atténué `#96928f` (graduations, ligne de licence) n'a
  que 3,09 pour 1 de contraste sur blanc.
- **Figures (soir)** : `static/img/parcoursup-tranches` et `parcoursup-filieres` (SVG et PNG, versions téléphone `-m`),
  fiches `data/figures_parcoursup.json`, produites par le générateur. Deux contrôleurs indépendants : tracés et nombres
  sans écart ; un défaut de fond corrigé (162 formations paramédicales classées `IFSI` en 2024 seulement : filière =
  même `fili` les deux sessions, reclassées comptées à part) ; un défaut bloquant de lecture corrigé (note de la
  figure 1) et les libellés de tranche passés à bornes entières (« 60 à 74 % »). 76 conditions de garde, 32 mutations
  sur 32, `check-all --ci` à 0. Paquet de contre-expertise externe des figures : `D:\CONTRE_EXPERTISE\2026-11-11_PARCOURSUP_FIGURES\`.
- `scripts/update_parcoursup.py` (jeu `parcoursup` : `data/` et `static/parcoursup.json`, `static/parcoursup.csv` ;
  shortcode `psup-val`, 733 jetons portés par un rôle — transition précédente, dernière transition — jamais par une
  année). Entrées : `scripts/sources_parcoursup/` (un export par session, `manifeste.json`, `SHA256SUMS`, `temoin.json`).
- Le calcul se fait dans le dépôt, sur les exports archivés (pas d'extrait hors dépôt comme pour les pages lycée et
  étudiants) ; le taux d'accès est repris, jamais recalculé. Témoin indépendant en JSON (autre code d'appariement,
  autre fichier 2023) : arrêt à 0,1 point d'écart.
- `--mutations` : chaque mutation doit faire mordre SA garde (reconnue à son message), et une mutation sans effet rend
  « aucune garde ». `check-all --ci` à 0 ; `hugo --minify` à 0, figures comprises.
- Trois constats corrigés en écrivant les gardes (fiche de conception mise à jour) : le repère « 80 % attendus » de la
  validation hors échantillon (90 % pour les tranches 90-99 % et 100 %) ; « les écartées sont plus accessibles » (vrai des
  disparues et renommées, pas des nouvelles de 2025) ; corrélation des licences 0,94 et non 0,95 (double arrondi).
- **⚠ `static/parcoursup.json`, `.csv` et les figures seraient servis dès un push** : ne pas pousser avant la page (ou
  travailler sur une branche). Reste : page (phase B), ligne au registre `data/sources_maj.json`
  (rendez-vous : jeu de la session 2026, au plus tard le 31/03/2027), carte de partage et vignette.
- Suivi : `D:\PRO\06_PROMOTION\RECHERCHE_RESSOURCE_UNIVERSITE_2026-11-03\REPRISE.md`.

### 2026-11-10 — Data centers : dernière erreur du paquet corrigée, chantier G4 clos

- E1 du paquet du 27/10 : « RTE donne trois raisons » attribuait à RTE une énumération tirée de deux documents → « Trois
  mécanismes, relevés dans le Bilan prévisionnel et sur la page web de RTE, séparent la réservation de la consommation »
  (FR, EN). `check-all --ci` 0, build 0, `typo_build` 0, liens 0 critique, rendu et dates conformes ; instantanés refaits.
- Fiche de conception : contre-expertise du 04/11 inscrite, paquet du 27/10 déclaré caduc (non déposé) ; E2 (`c9fc429`) et
  E3 déjà corrigées. Restent pour la prochaine révision : troisième lecture d'une réservation, cohortes, allocation des
  capacités (reportés le 04/11), dates de mise en service déclarées et coût du raccordement (P5, P9).

### 2026-11-09 — « Qui paie » : section « Annuler la dette détenue par la Banque de France : qui paierait ? » (publiée le 09/11)

- Origine : vidéo BLAST du 08/11/2026 (analyse : `D:\PRO\06_PROMOTION\RECHERCHE_VIDEO_BLAST_DETTE_ILLEGITIME_2026-11-09\`) ;
  fiche `docs/conception/annuler-dette-banque-de-france.md`. Deux contre-expertises arbitrées : PRO-20261109-025514
  (raisonnement : comparer deux trajectoires, non deux bilans) et PRO-20261109-041205 (section construite : publier après
  corrections, toutes acceptées ; calculs refaits, exacts).
- `scripts/update_annulation_bdf.py` → `data/annulation_bdf.json`, shortcode `annul-val` ; lit l'extrait figé du portage,
  la dette officielle, la série quotidienne du taux de dépôt (BCE) ; encours APP + PEPP transcrits et vérifiés contre le
  communiqué archivé (`scripts/sources_annulation_bdf/`, SHA256SUMS). Six gardes et témoins (dont : taux de dépôt moyen
  2025 = taux de référence de l'extrait), six mutations arrêtées. Correction en cours de route : pour 2023-2024, le taux
  de référence de l'extrait était celui des opérations principales de refinancement ; le calcul prend le taux de dépôt.
- Schéma « Comment l'État emprunte, et qui reçoit les intérêts » (`scripts/generer_schema_emprunt_etat.py`, FR, EN,
  bureau, téléphone) ; deux contrôleurs indépendants, corrections appliquées ; check-figures 0.
- Contrôles : check-all --ci 0, build, typo_build, rendu, dates, liens ; LanguageTool FR 0 ; recette 320-1600 OK ;
  relecture phrase à phrase et instantanés. Panel de cinq lecteurs (réserves définies en langage courant, raison de leur
  rémunération, résultat de la simulation dit avant les taux) ; gate éditorial tenu ; raccords depuis Formules et
  Inflation ; publié (677c6b5), version servie attestée.

### 2026-11-09 — Nuage « Prix de la dette et inflation » : chaque pays nommé (agrandissement de la zone dense)

- Demande de l'auteur : « tous les points du graphe n'ont pas leur pays ». Seize pays de la zone euro dans environ
  2 points sur 1,6 : marques jointives (Grèce à 7 px du Portugal et de la Belgique), aucun nom possible sans équivoque.
- `update_dette_monde.py` : `nuage()` et `nuage_m()` gagnent `xmin`, `cadre` (rectangle en tirets) ; cadre calculé
  sur la grappe des points sans nom ; nouvelle figure `dette-monde-prix-zoom` (FR, EN, bureau, téléphone) ; gardes
  « point sans nom hors de la zone agrandie » et « pays non nommé dans l'agrandissement ». Sur le bureau, l'union
  graphe + agrandissement nomme les 26 pays. Téléphone : Slovaquie et Lettonie sans nom (points jointifs de la
  Lituanie à 300 px), dit dans le pied (`dire_muets`). Listes téléphone titrées (« Taux implicite, 2025 » ;
  « Intérêts en % des recettes », figure de la charge : même défaut).
- Skill `controle-figures` : deux passages de deux contrôleurs indépendants ; marques appariées (écart ≤ 0,02 % de
  l'étendue), cadre = axes de l'agrandissement, témoin Eurostat (France, Grèce, Slovénie) identique. `check-all --ci`
  0, `check-figures` 0 sur 261 SVG, instantanés de relecture refaits (FR, EN). Les autres figures du jeu ne changent
  que d'une insécable dans la licence (`pied_figure`, 05/11).

### 2026-11-08 (journée) — Page étudiants corrigée : deux études omises intégrées (Husky 2023, Melchior 2022)

- Alerte du radar de diffusion ETUDIANTS-2026-11 : la page déclarait qu'aucune comparaison nationale publiée ne
  répondait à sa question ; Husky et al. 2023 (Baromètres 2005-2021, 18-25 ans, par situation d'activité ; texte
  intégral HAL, archivé dans `scripts/sources_malaise_etudiant/`) et Melchior et al. 2022 (EPICOV, niveau ajusté)
  existaient. Pièces `Etudiant-02` et `Etudiant-03` arbitrées (dossier de recherche, `ARBITRAGE_PAGE_03/04`).
- Extrait : bloc `husky2023` (valeurs, rapports de cotes ajustés, part des femmes, définition des étudiants ; phrases
  exigées dans l'article archivé, témoin vu mordre), `melchior2022` cité. Générateur : 53 gardes, mutations `husky`,
  `melchior`, `compositionhk` vues mordre. Section `#specifiquement-etudiant` réécrite (niveau / évolution / ce qui
  reste à établir), chapô, description (notice de « Ressources »), résultat en une phrase, FAQ, six causes, limites,
  sources, « En trois phrases », `static/llms.txt`. Ancres inchangées.
- Deux contrôleurs indépendants : 3 bloquants au premier (dont « écart non testé » présenté comme moindre hausse,
  et l'absence de mesure ajustée du niveau, contredite par le tableau 3 de Husky), 0 bloquant au second ; leurs points
  « à corriger » appliqués. `check-all --ci` 0, build et contrôles du build 0, recette 320-1 600 px ok, instantané de
  relecture refait (297 phrases).
- Contre-expertise externe de la version corrigée (`Etudiant-04`) : publiable après corrections ; 2 P0 (agrégation de
  deux groupes en « non-étudiants » dans le tableau des causes), 3 P1, 2 P2 appliqués ; Macalli et al. 2021 ajouté ;
  54 gardes ; contrôles 0, recette ok, instantané 298 phrases. **Non poussé** : attend l'ordre de l'auteur.

### 2026-11-08 (matin) — Aucun texte servi sous 12 px : variables et tailles en dur portées à 12 px

- **Inventaire mesuré** (185 pages construites, CSS chargée, 1 280 et 390 px) : 1 233 textes visibles sous 12 px au
  bureau, 903 au téléphone, une quarantaine de composants (mentions légales du pied, « Réutiliser », onglets de dossier,
  encadré du livre, tableaux, DOI, fiche livre…). Cause : `--fs-tiny` (11 px), `--fs-micro` (10 px) et 29 tailles en dur.
- **Correction** : les deux variables et les tailles en dur à 12 px (0,75 rem), 31 lignes dans 9 fichiers. Exclus, motif :
  puce décorative des citations (glyphe), étiquettes d'axe d'un SVG de l'accueil (règles des figures), feuille
  d'impression (points). **Après : 2 occurrences**, un « e » d'ordinal en exposant (typographie normale).
- **Mise en page, avant contre après** (185 pages, 320, 390 et 1 280 px) : aucun débordement nouveau ; barres de dossier
  et barres collantes +1 px, sans passage à la ligne ; en-têtes inchangés ; une source de barre collante de plus tronquée
  par des points de suspension à 320 px (`/budget-2027-votre-commune/`), comme le veut la règle du 11/10 (source entière
  dans l'infobulle et la section des sources). Recette 320-1 600 sur deux pages témoins (dossier dette FR et EN,
  étudiants) : OK. ⚠ Une mesure faite sur un port autre que celui du build lit la page sans CSS (faux « 178
  débordements » le jour même, mesure refaite).

### 2026-11-08 (nuit) — Page étudiants : panel, recette, gate ; tableaux de quatre colonnes réparés sur dix pages en ligne

- **Défaut en ligne, toutes pages** (`2092d45`) : sous `table-layout: fixed`, les largeurs 18/32/50 % de `main table`
  (`_typography.scss`) prenaient toute la largeur ; dans un tableau de quatre colonnes ou plus, les suivantes tombaient à
  0 px dès 1 024 px (11 tableaux, dix pages FR et EN : qui paie, formules, pourquoi la dette augmente, promesse,
  découplage…). Trouvé par la recette de la page étudiants, mesuré CSS chargée sur build propre puis sur le site en
  ligne ; largeurs réservées aux tableaux de trois colonnes au plus. Servi et remesuré après déploiement (run
  42436407312) : colonnes égales, aucun défilement. ⚠ Une mesure ad hoc sur un build servi à un autre port que celui
  de sa construction mesure la page SANS CSS : c'est ce qui a fait déclarer le défaut « fausse alerte » par une autre
  session.
- **Page `/les-etudiants-vont-ils-plus-mal/`** (brouillon, 404 en ligne) : relecture phrase à phrase commitée
  (`b862cad`), recette 320-1 600 ok, panel « après » (cinq lecteurs, 14/15 en compréhension, trois corrections dont
  l'objection du lecteur hostile sur le calendrier des moyens, `84d3154`), gate éditorial sans P0, 41 gardes et 20
  mutations. Décisions de l'auteur : publier sans attendre Santé publique France (relance vers le 27/11) ; découverte
  acceptée. Contre-expertise reçue et arbitrée (multi-angles, 15 points sur 18 retenus ; deux bloquants nés des corrections, trouvés par un relecteur indépendant et corrigés) ; **page publiée le 08/11** (draft retiré, refonte et instantané de relecture, ligne dans llms.txt).

### 2026-11-07 (après-midi) — Promesse en cinq ans : postes d'internat de 2023-2024 en témoin de série longue (Audit-19, point 5d)

- **Source** : arrêté du 31/07/2023 (JORF n° 0179 du 4 août 2023, texte 32, JORFTEXT000047931748), modifié le 23/08 et le
  14/09/2023. Texte des trois arrêtés par l'API Légifrance (PISTE, `consult/jorf`, réponses archivées sous leur empreinte) ;
  tableaux des annexes publiés en IMAGES : PDF authentifié enregistré au navigateur (script refusé, 403), valeurs lues à
  l'œil (`scripts/sources_delais/postes_internat_2023_releve.json`) — médecine générale 3 645 + 213, totaux 9 232 + 252 ;
  modificatifs : −2 en médecine générale (annexe II), +1 au total (annexe I) → **3 856 sur 9 485**.
- **Générateur** (`update_promesses_delais.py`) : P5 (empreinte du PDF, 28 CHU = total imprimé dans chaque annexe, effet des
  modificatifs retrouvé dans leur texte ; témoin : une valeur altérée arrête le générateur) ; P6 (2023 au-dessus de 2024,
  la part ne progresse pas depuis 2023) ; P3 inchangée sur 2024-2026 ; jetons `pg_*_23`, hausse depuis les deux points de
  départ (849, +26,4 % depuis 2024 ; 214, +5,5 % depuis 2023).
- **Page FR/EN** : 2023 dernière année des épreuves classantes nationales, 2024 année creuse, « les deux régimes d'accès ne
  se comparent pas terme à terme » ; journal du 07/11 ; date de fond classée (`dates-affichage.py --ecrire`).
- Contrôles : hugo 0, typo 0, liens 0, relecture 0 (instantanés FR/EN refaits), check-all 0.

### 2026-11-07 (midi) — Audit des ressources (reprise) et Audit-19 : corrections 1 à 5c (commits f1570d4, be7c58f, 1836e0d)

Audit : `D:\PRO\06_PROMOTION\AUDIT_RESSOURCES_2026-11-07\` (`SCAN.md`, `REPRISES_1_A_5_AUTOPORTANT.md`,
`ARBITRAGE_AUDIT-19_2026-11-07.md`).
- **Budget 2027 et collectivités (FR/EN)** : le projet n'est pas transmis au Sénat (ordre du jour du 07/11 : « Sous
  réserve de sa transmission ») ; « texte transmis » → « texte initial attendu au Sénat », présent → futur ; organe unique
  `senat_attendu()` dans `update_dette_collectivites.py` (bascule seule quand le registre des votes ne porte plus la
  réserve) ; cartes de partage ; tableur DILICO (2 cellules ; générateur dans `06_PROMOTION\CAMPAGNES\…\_TRAVAIL`, copie
  de l'avant `tableau_national.py.avant-0711`) ; journal : suppression en commission sans effet sur le texte discuté
  (Constitution, art. 42, al. 2). Générateur lancé via `truststore` (certificat intermédiaire absent chez data.ofgl.fr ;
  `SSL_CERT_FILE` ne suffit pas). Dates de fond 22/10 et 06/11 consignées à l'historique de `dates_affichage.json`.
- **Coût** : réserve de licence AFT (page, `_licence`). **Générations** : note de méthode (T1-T2 2026 lus sur l'AFT,
  témoin Webstat T4 2025, série lue le 07/11). **Formules** : « emprunte » → « représente ».
- **Définition** : FAQ Kapp FR, exclusion EN de la section « anthropique » écrite, « held since 2022 », redite, pronoms.
  **Registre** : coquilles, `refonte: 2026-11-07`, instantanés.
- **Non fait, décision de l'auteur** : postes d'internat 2023 (arrêté du 31/07/2023 à télécharger ; garde P3 et prose à
  réécrire). Contrôles : hugo 0, typo 0, liens 0, check-all 0, relecture CI 0 ; instantanés refaits sur les seules pages
  touchées (les phrases changées par la session dette restent à sa relecture).

### 2026-11-07 (fin de matinée) — Registre des coûts déportés : maquette C+ en production (Audit-18)

- **Page FR et EN** : exemple du Feu juste après l'introduction (`registre-exemple tri="-1500000"`, ordre créé et dette
  déportée côte à côte, texte lu dans les données, livre tiré de sa fiche) ; légende inchangée ; frise « Sept âges,
  168 jalons » (`registre-frise`, barres HTML comptées au build, chaque barre lien vers son âge) ; recherche, catégorie
  et escales de *L'Odyssée* (`registre-ages` + `static/js/registre.js`, filtres cachés sans script) ; jalon ouvert sur
  deux colonnes au-dessus de 760 px ; « La trajectoire » après le registre.
- **Figure (skill controle-figures)** : nombres et longueurs recalculés depuis les JSON (8, 7, 34, 20, 24, 29, 46 ;
  largeurs à 0,1 % près), FR et EN. Deux contrôleurs indépendants : données (aucune erreur ; recherche aveugle à ’ − et
  aux insécables, pluriel anglais, légende fausse sans script → corrigés) ; rendu (filtre actif invisible dans la barre
  collante, nombre à 725 px de sa barre, frise écrasée de 600 à 720 px, encart du livre à 320 px, focus, placeholder →
  corrigés ; bouton menu 28 × 22 au téléphone, **commun au site** → 44 × 44). Non retenus, motivés : signe moins des dates
  (posé par `typo_build.py` au déploiement), compteurs globaux du menu des catégories.
- Second passage du contrôleur de rendu : aucun défaut bloquant ni gênant ; deux cosmétiques corrigés (en-tête du
  téléphone regrossi à 77 px par le bouton de 44 px → marges négatives, 58 px rétablis, coin du bouton toujours actif ;
  « 3300000 » trouve « 3 300 000 »). Limite déclarée : barre de filtres collante de 121 px sur ordinateur quand un filtre
  est actif (le filtre doit rester visible).
- Mesures : aucun texte sous 12 px, aucune cible sous 44 px au téléphone, aucun débordement à 320, 390, 650, 1 024,
  1 280 px ; filtres vérifiés contre les données (Écologique 17, escales 68, âge 3 : 34, « monnaie » 2).
- Contrôles : hugo 0, typo 0, liens 0, check-all 0, rendu des ressources 0.

### 2026-11-07 (matinée) — Registre des coûts déportés : corrections immédiates, chapôs en double sur dix pages

- **Chapô en double** (description répétée par le premier paragraphe) : drapeau `sans_chapo: true` lu par
  `layouts/_default/list.html` ; posé sur le Registre et quatre notions (communs négatifs, réversibilité sociale, effet
  rebond, dette technologique), FR et EN, après vérification que chaque chapô n'apportait rien d'absent du corps.
  Détecteur sur le build (huit premiers mots du chapô = ceux du premier paragraphe) : 8 doublons avant (Registre FR
  repéré à l'œil, témoin), 0 après ; chapôs 87 → 77, la description reste en meta.
- **Textes à 12 px** : catégories et pagination des jalons (10), ligne « Lire le détail » de tous les replis du site
  (11,84), surtitre de l'encadré du livre (11). **Cibles 44 px** au téléphone : sommaire replié (28), bouton
  « Transmettre » (34). Mesuré à 320 et 390 px, jalons ouverts : aucun texte sous 12 px, aucune cible sous 44.
- Contrôles : hugo 0, typo 0, liens 0, check-all 0.

### 2026-11-07 (matin) — À propos : doublon d'ouverture retiré, revues dans la présentation, textes à 12 px

- **Doublon** : le chapô (description) répétait la première phrase du texte ; il n'est plus affiché
  (`layouts/a-propos/list.html`), la description reste en meta.
- **Présentation (FR et EN)** : second paragraphe, demandé par l'auteur — revues de recherche (*Sociologie du travail*,
  *RFSE*) et presse intellectuelle (*En attendant Nadeau*, *La Vie des idées*), et le mécanisme : les recensions
  confrontent les travaux du moment à la question « qui en absorbe le coût ? ». Revues et thèmes relus sur
  `content/publications/`.
- **Mur presse** : nom de la revue 9,5 → 12 px, interlettrage 0,14 → 0,06 em, navy plus contrasté ; même tuile sur
  `/publications/` (propagé). Deux colonnes jusqu'à 320 px : mur 1 142 px au lieu de ~2 400, page 7 539 px au lieu
  de 8 655. Aucun texte hors de sa tuile à 320, 390, 1280 (témoin : libellé forcé à 30 px → 26 débordements vus).
- **Libellés à 11 px** du mur des livres (`auteur-wall__label`, `wall-tile__meta`, `wall-tile__lang`) → 12 px.
- **Pastilles** (`.pastilles a`, toutes pages) : 44 px de haut sous 600 px (36 avant).
- Contrôles : hugo 0, typo 0, liens 0, check-all 0 (3 insécables corrigées par `check-typo-fr.py --corriger`).
- **Audit-16 arbitré** (`D:\PRO\06_PROMOTION\A_PROPOS_2026-11-07\ARBITRAGE_AUDIT-16_2026-11-07.md`) : recensions
  distinguées des articles de recherche, définition canonique (espace, temps, groupes), question finale sur le coût
  déplacé ; prémisse « Président hors corpus » rejetée (page relue : quatre livres au corpus).
- **Audit-17** (contre-arbitrage) : question finale au conditionnel de l'hypothèse — « quels coûts peut-il déplacer,
  et sur qui ? » (EN « what costs may it displace ») : le cadre se présente comme hypothèse, pas comme résultat.

### 2026-11-07 (nuit, fin bis) — Accueil : derniers textes sous 12 px portés à 12 px

Point 4 de la revue de l'accueil (auteur). Surtitre « Les trois axes croisés » 10 → 12 px (variable --fs-micro non modifiée) ;
identifiants (ORCID, Scholar…) 11 → 12 px, et cibles de 44 px au téléphone (liens de ~15 px de haut) ; pastille de nature des
ressources 11 → 12 px (vaut aussi pour /ressources/) ; pastille EN/FR du bandeau de langue 11 → 12 px (toutes pages traduites).
Laissé, déclaré : « aujourd'hui » à 11 px dans la figure des axes (texte du dessin, arbitré le 04/11). Mesures 320/390/1280 sur
/, /en/, /ressources/, une page traduite : tout à 12 px, aucun débordement de page (les éléments hors écran de /ressources/
et du dossier dette sont dans leurs bandes défilantes voulues, témoin pris). Contrôles : build 0, typo 0, liens 0, check-all 0.

### 2026-11-07 (nuit, fin) — Accueil : maquette retenue de l'Audit-10 en production ; note Amazon à 12 px ; garde du gabarit Livres — poussé sur demande de l'auteur

Maquette retenue validée par l'auteur (`D:\PRO\06_PROMOTION\MAQUETTES_ACCUEIL_2026-11-07\`, `ARBITRAGE_AUDIT-10_2026-11-07.md`,
pièce archivée avec SHA-256). **Hero au téléphone** : la définition, puis les boutons, puis la présentation du site (copie de la
seconde phrase affichée sur téléphone seulement ; ordinateur inchangé) ; titre et surtitre resserrés ; bouton principal à
645 px à 320 et 585 px à 390 (908 et 763 avant). **Ressources au téléphone** : liste compacte (vignette 88 px, nature et
provenance, titre) au lieu du carrousel du 04/11 ; l'appareil d'ANTHROPIE (Registre) distingué par une étiquette. **Livres** :
bande des portes, même liste `commencer` que /livres/ (jamais une copie), sans bouton d'achat (décision D2) ; glissement
signalé au téléphone. **Porte d'ANTHROPIE** : « Comment nos sociétés produisent-elles de l'ordre, et à quel prix ? » (FR/EN, vaut
aussi pour /livres/). **Bandeau de langue** : une ligne « EN · English version » au téléphone, toutes pages. **Défaut corrigé**
au passage : /livresque/methode-et-corpus/ empruntait le gabarit Livres et, depuis L2+, s'ouvrait sur six portes avec son
contenu relégué sous « Le projet » — garde `.Section == "livres"`, contenu d'abord, sans ItemList. Le commit de la note
Amazon (`be47878`) part avec. Contrôles : build 0, typo_build 0, audit-liens 0, check-all --ci 0, compteurs 0 ; recette 320,
390, 768, 1280 px sur /, /en/, /livres/, /livresque/methode-et-corpus/ (aucun débordement ni texte hors conteneur, cibles ≥ 44 px).

### 2026-11-07 (nuit, suite) — Audit téléphone des pages livres (320 à 414 px) et corrections ; « Le projet » pleine largeur

Question de l'auteur (« pour toute modification, as-tu vérifié la compatibilité totale au format téléphone ? »). Réponse :
pas complètement — 390 px seulement, sans 320 px, ni cibles tactiles, ni recouvrement par la barre fixe. Audit des neuf pages
(six fiches FR, ANTHROPY, /livres/ FR et EN) à 320, 360, 375, 390 et 414 px : quatre défauts trouvés et corrigés —
(1) /livres/ à 320 px : « Acheter » débordait (boutons empilés sous 375 px) ; (2) cibles tactiles sous 44 px (boutons des
cartes 36, « Autres pays & formats » 27, « Transmettre » 34 : hauteur minimale 44 sur téléphone, affichage des composants
partagés inchangé) ; (3) la barre d'achat fixe recouvrait le pied de page (réserve de 76 px posée par book-barre.js) ;
(4) étiquettes à 11 px passées à 12 px ; et, vu sur capture, (5) sous 375 px le titre empiétait sous la couverture
(« ANTHROPIE », « promesses ? », « recommencer ») : couverture 72 px, titre resserré, césure. Témoin : le contrôle de
recouvrement avait mordu avant correction (recouvre=true). Non traité, déclaré : note et badge « Nouveauté » à 11 px
(partial preuve-sociale, partagé avec /ressources-offertes/). « Le projet » de /livres/ : pleine largeur, deux colonnes dès
900 px (demande de l'auteur). Contrôles : build 0, typo_build 0, audit-liens 0, check-all --ci 0.

### 2026-11-07 (nuit) — Page /livres/ refaite selon la maquette L2+ (FR et EN) — commité sur `livres-l2plus`, en attente du push

Maquette L2+ retenue par l'auteur après arbitrage de l'Audit-08 (`D:\PRO\06_PROMOTION\MAQUETTES_PAGE_LIVRES_2026-11-07\`,
pièce archivée avec SHA-256 ; Audit-09 = doublon octet pour octet d'Audit-08). Six portes, une par livre, formulées par la
question du lecteur (`commencer` de l'index, FR et EN, étendu aux six livres, ordre éditorial conservé) ; voix du livre
tirée de `extrait_voix` de la fiche (`ligne` facultative ajoutée à ANTHROPIE FR/EN, Président, Livresque ; sinon la chute) ;
prix, note (preuve-sociale, règle unique), « Découvrir le livre » puis « Acheter » (amazon-href, balise Attribution). Le
texte du corpus passe en bas (« Le projet »), un `chapo` éditorial remplace la description en tête (la description reste
pour les métadonnées). Retirés dans le même geste : `partials/livre-carte.html`, ses styles et ceux de l'ancien « Par où
commencer », son exemption de liste. Porte d'ANTHROPIE corrigée contre l'audit (contresens sur la thèse). Contrôles : build
0, typo_build 0, audit-liens-build 0, check-all --ci 0 ; JSON-LD ItemList dans l'ordre visible ; voix servies verbatim ;
recette 390/768/1280 FR et EN (aucun débordement, aucun bouton coupé, aucun id en double).

### 2026-11-07 (soir) — Extrait « voix » sur chaque fiche livre — commité sur `fiches-extrait-voix`, en attente du push

Demande de l'auteur (« fais l'extrait voix livre par livre »). Un passage par livre, choisi dans le fichier de la DERNIÈRE
édition en vente (cinq agents de lecture, puis choix et contrôle par la session) : ANTHROPIE et ANTHROPY, comptable d'Uruk
(Cunéiforme), chute « Qui paie ? » / « Who pays? » (n+47 630 p. ; révision 644 p.) ; Dette publique, Marie et le tableur
(chap. 2, édition du 17/10, coupe sur les chiffres, « Marie est une figure composite » dans l'étiquette) ; Président, la
recherche d'un médecin (chap. 1, EPUB du 28/09, aucune promesse ni candidat nommés ; chapitre Climat écarté pour la
neutralité) ; Odyssée, l'atelier de Gutenberg ; Livresque, quatre citations CONTIGUËS confirmées par l'audit 2026
(Ackermann, Barney, Choiseul, La Bruyère), chute = avertissement du livre, nommé dans l'étiquette. Ordre du livre jamais
inversé (une chute est prise après le passage ou dans une coupe signalée). Témoins : chaque segment retrouvé verbatim dans
la source (témoin altéré détecté) ; texte SERVI après typo_build recontrôlé contre les sources ; contiguïté de la suite
Livresque. Contrôles : build 0, typo_build 0, audit-liens-build 0, check-all --ci 0 ; recette 390/1280 des sept fiches.

### 2026-11-07 (suite) — B+ porté sur toutes les fiches livres ; commit Zemmour poussé

Demande de l'auteur (« toutes les modifs ne sont pas passées sur les fiches, notamment la partie extrait »). Sur les cinq
autres fiches françaises et *ANTHROPY* (EN), balisage seul, aucun mot changé hors trois retouches annoncées (intitulé
« Pour qui, pour quel besoin ? » à ancre inchangée ; « Le livre sert à » en étiquette ; ligne « offrir la version Kindle »
retirée, portée par la marge) — témoin : suites de mots comparées avant/après hors balisage, seuls ces écarts (plus « Partie — »
dans les titres du parcours de *Dette publique*, porté par la pastille). Extrait en carte (citation en romain, source en
étiquette), « Pour qui » en deux encadrés, sommaires à filets et numéros (`.book-sommaire`), parcours en deux parties pour
*Dette publique* (interlude en sous-ligne), citations de *Livresque* en cartes (`.book-citations`), première phrase en
accroche, surtitre pour *ANTHROPIE* FR/EN et *Dette publique* (axes du cadre). Non porté, déclaré : extrait « voix » et figure
des colonnes (propres à *Premier coup*, choix de texte dans chaque manuscrit). Contrôles : build 0, `typo_build` 0,
`audit-liens-build` 0, `check-all --ci` 0 ; recette 390 et 1280 px des sept fiches. Commit Zemmour (`732219e` local)
poussé le même jour en `098a0af` sur demande de l'auteur ; la branche locale reste à réconcilier (fichiers dette modifiés
localement par une autre session et par un commit en ligne : `git reset --keep` s'est arrêté sans rien toucher).

### 2026-11-07 — Fiches livres : maquette B+ v2 en production (gabarit des six fiches) — commit `b04ff95` poussé le 07/11 sur demande de l'auteur, déploiement 42321338006 vert, page servie vérifiée (navigateur à l'ancienne version en cache compris)

Maquette validée par l'auteur le 07/11 après deux arbitrages (`D:\PRO\06_PROMOTION\MAQUETTES_PREMIER_COUP_2026-11-07\`,
`ARBITRAGE_AUDIT-05_2026-11-07.md` : Audit-05 et Audit-07, pièces archivées avec SHA-256). **Gabarit commun**
(`layouts/livres/single.html`) : titre avant la couverture sur téléphone (la marge se dissout dans la grille), marge d'achat
collante dès 768 px et jusqu'au bas de la page, second appel à l'achat (`partials/book-appel.html`), barre d'achat compacte
téléphone (`partials/book-barre.html`, `static/js/book-barre.js`), prolongements en cartes après l'achat (le bloc « Dans les
Working Papers » y est fondu : `partials/book-related-awp.html` retiré), « Du même auteur » en grille. Champs facultatifs
nouveaux : `surtitre`, `accroche`, `extrait_voix` (rendus seulement s'ils existent), `type` dans `ressources_livre`.
**Premier coup** : extrait du prologue verbatim (coupé avant la statistique), extrait du conducteur aligné sur le manuscrit
révisé (« surprime : »), colonnes de hauteur égale, « presque jamais » du livre à la place de « Aucune ne dit », parcours en
trois parties ; sections « Formats » et « Pour prolonger » retirées (achat et Kindle offert dans la marge ; prolongements en
cartes ; aucun lien entrant vers leurs ancres). **Écart déclaré** : FAQ ouverte et non repliée (règle des `<details>` du
23/10, `check-replis.py`). Contrôles : build 0, `typo_build` 0, `audit-liens-build` 0, `check-all --ci` 0 ; recette 390 et
1280 px des sept fiches (six FR + ANTHROPY EN) : aucun débordement, aucun identifiant en double, achat dans le premier écran.

### 2026-11-06 (soir) — Définition : section « anthropique » (M1) et auteur nommé dans la phrase reprise (M2) — poussé le 06/11 sur demande de l'auteur

Arbitrages PRO-20261106-082226 (texte) et PRO-20261106-182729 (calendrier du quatrième trimestre). Commit `3d48b29` sur
`origin/main` (report local `5ecb2d8`), déploiement 42263577602 vert, texte servi vérifié (section, description FR et EN,
édition anglaise *ANTHROPY* citée en anglais). **Mesure du maillage du 17/10 close au 05/11** ; le 16/12 devient un bilan
descriptif. Suites datées : M3 (*ANTHROPY* sur les pages anglaises de la dette, page par page, après vérification du
contenu) du 16 au 20/11 ; M4 (lien de l'AWP-01) au 05/01/2027. Fiche D0 : `06_PROMOTION/FEUILLE_DE_ROUTE_GEO_RESSOURCES.md`.

### 2026-11-06 — Amazon Attribution amazon.com branchée sur le site — poussée le 06/11 sur demande de l'auteur

Campagne « Site stephane-lalut.com - COM » créée le 15/08 (12 groupes), jamais branchée : les liens amazon.com partaient
sans balise (0 clic mesuré en trois mois). `data/attribution_com.yaml` (14 ASIN, dont les 2 groupes COM-promesses créés
dans la console le 06/11) ; `layouts/partials/amazon-href.html` choisit la table du marché (fr ou com) ; les gabarits qui
écrivaient l'URL amazon.com en dur passent par le partial (`amazon-button`, `amazon-buttons`, `amazon-dropdown`,
`lire-en-francais/single`). Mesuré sur le build : 68 liens amazon.com balisés sur 14 ASIN, 0 non balisé, JSON-LD sans
balise, autres marchés inchangés, `check-all --ci` 0. Registre : `reports/attribution/BALISES_COM_2026-08-15.md` (§ 06/11).
Lecture au 16/12 avec le relevé GEO (clics, vues, achats attribués à 14 jours).

### 2026-11-06 — Dossier dette : contre-expertise PRO-20261105-193614 appliquée (C1-C8, R, N1, D1-D3) — commité (`ef32658`), poussé le 06/11 sur demande de l'auteur

Arbitrage : `D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20261105-193614_arbitrage.md`. Reprend le commit `8b2e374`.
- C1 « Peut-elle baisser », FAQ : « Un excédent primaire suffit-il à faire baisser le ratio dette/PIB ? Non. » chiffrée sur
  1998 (jetons `exc_hausse_un/_pb/_stab/_var/_var_pt`, deux gardes : solde ≥ stabilisant, excédent > stabilisant ; vue mordre).
- C2 figure des décennies : « 57,8 % fin 1995 → 68,2 % fin 2005 » (`sous_dec`), sur deux lignes quand la colonne est trop
  étroite (`multiples`, rangée de 54) : la première version mordait la barre −15,0, vue sur le PNG, que `check-figures` ne voyait pas.
- C4 « Coût » : « la charge d'intérêts … s'élève à … soit … de leurs recettes. Elle a augmenté de … % en euros courants … ».
- C5 « Pourquoi », « Cohérent avec » : comparaison chiffrée sur la période commune avec l'audit citoyen (fin 1995 → fin 2012) :
  effet taux-croissance 14,7 sur 33,9, premier terme (jetons `cit_*`, `AUDIT_CITOYEN_FIN = 2012`, garde vue mordre à 2025).
- R + N1 « Pourquoi » : chapô = thèse et chiffre déterminant ; résultat = ce que la cascade montre (intérêts ≈ croissance,
  deux périodes, flux-stock) ; retenir sans redire le doublement ; « En trois phrases » nomme les quatre termes (jetons
  `flux_stock_nb`, `effet_net_nb`, garde « tous positifs ») ; FAQ « Pourquoi la dette augmente-t-elle ? » retirée (elle
  reproduisait le chapô ; la question « intérêts » couvrait déjà celle que proposait le contradicteur). FR et EN.
- C6 « Qui paie » : chapô sans pourcentages, « effort budgétaire simulé » ; « Dans cette simulation, » au paragraphe de la figure.
- C7 « Formules » : 3 % sur le PIB de 2024 (dernier connu le jour du débat ; 88,1 → « environ 90 ») ; « besoin de financement
  … qui s'ajoute à la dette aux ajustements flux-stock près » (texte, FAQ, tableau) ; hauteurs de grille 2723 / 2614.
- C8 : « l'écart de rendement de leurs obligations souveraines à dix ans … presque identique ».
- D1, D2 : écarts déclarés en commentaire d'en-tête des pages anglaises (pas de registre central des choix de traduction).
- D3 mesuré : 1,8 à 2,0 écrans à 360-390 px ; non modifié (variation dans chaque intitulé, pays triés, échelle commune).
- N2 : questions et chapôs des cinq pages relus ; les réponses distinguent déjà dette en euros et ratio. Rien d'autre.
- Contrôles : gardes baisse, dynamique, formules passées ; `check-figures` 0 ; `check-all --ci` 0 ; build + `typo_build` 0 ;
  rendu, dates, liens 0 ; relecture phrase à phrase du texte servi (10 pages) puis 10 instantanés ; `dates-affichage --ecrire`
  (4 pages, fond). Non fait : recette visuelle 390 px dans un navigateur (seules les figures ont été vues).

### 2026-11-06 (matin) — Budget 2027 : le texte rejeté par l'Assemblée (4/11), le Sénat examine le texte initial

- Le site affichait depuis le 5/11 « art. 84 supprimé en commission, séance à venir » et les votes du 19/10 comme l'état du
  texte, alors que l'Assemblée avait rejeté le projet le 4/11 (ticket de veille n° 59, ouvert le 6/11 à 0 h 28 :
  « première partie non adoptée, conséquences à écrire à la main »). Registre des votes, générateur, frise, figure,
  cartes de partage, pages `/budget-2027-votre-commune/` et `/dette-publique-collectivites-locales/` (FR, EN) et
  échéances du registre des sources (Sénat : 20/11, 28-29/11, 2/12, 9/12) mis à jour. Détail : fiche de conception.
- Branche `plf-rejet-0611` tirée d'`origin/main` (le `main` local porte `8b2e374`, dette, non poussé exprès).


### 2026-11-06 (suite) — Promesses : points ouverts page par page traités (§ 2 de la fiche de reprise) — poussé seul (cherry-pick sur origin/main ; `8b2e374`, dette, reste local)

- **Adopter** : correction d'une affirmation publiée (art. 40) : « l'Assemblée n'admet aucune compensation d'une charge » ;
  la fiche n° 52 dit que le Bureau l'admet au dépôt d'une proposition de loi (citation `cit_fiche52c`, vérifiée mot pour mot),
  FR, EN, FAQ, journal. Six conditions jamais vues mordre le sont désormais (cinq mutations et le témoin de parité) ; la
  garde B3 plantait sur son propre message (« % » non échappé) : réparée, la classe a été recherchée dans tous les
  générateurs (sans autre cas, sur les messages d'une ligne).
- **Appliquer** : lois en attente par commission de l'Assemblée saisie au fond (gardes C0-C3, trois mutations vues
  mordre, C1 déclarée conservation et non témoin) ; recoupé par un calcul indépendant (34/33/22/16 ; 198 des 567 mesures) ;
  injonction avec astreinte (CE, 27/09/2023, n° 471646, archivée, deux citations vérifiées).
- **Mesurer** : cadre légal du renouvellement mensuel (C. trav., art. L5411-2, lu par l'API Légifrance).
- **Organe commun** `scripts/temoin_parite.py` : témoin positif des gardes de parité téléphone (Adopter, Délais,
  Référendum). **Point ouvert nommé** : `update_langue_eleves.py`, `update_lycee_professeurs.py`, `update_niveau_eleves.py`
  (dossier École) ont une garde de parité sans témoin, de forme différente : à outiller dans leur session.
- Figures d'Adopter, d'Appliquer et de Mesurer régénérées : seule l'espace insécable du pied commun (« · », « 5 October »)
  change, organe modifié par une autre session sans régénération.
- Contrôles : `check-all --ci` 0, build 0, liens 0, rendu conforme, dates 0, langue 0, relecture et instantanés (8 pages),
  recette 320-1 600 OK.

### 2026-11-06 — Délais : postes d'internat par spécialité (second levier de l'État) — poussé seul

- Demande de l'auteur. Section « Qui décide du nombre d'étudiants admis ? » de `/une-promesse-peut-elle-produire-ses-effets-en-cinq-ans/`
  (FR et EN) : postes de médecine générale ouverts 3 221 → 3 593 → 4 070 (2024-2027), total 7 974 → 10 260, part stable
  (40,4 → 39,7 %) ; postes ouverts, non pourvus (aucune source officielle lue ne dit combien restent vacants).
- `update_promesses_delais.py` : trois extraits authentifiés du JO archivés dans `scripts/sources_delais/` (téléchargés par
  l'auteur, Légifrance refuse les scripts) ; colonnes LUES par position ; gardes P0 (empreinte, NOR, année), P1 (28 CHU,
  somme = total publié), P2 (« ne progresse pas »), P3 (« hausse »), P4 (« plus tôt », impliquée par D1 et D3), Q2 (postes
  dits « ouverts ») ; quatre mutations nouvelles vues mordre. `releve_le` 2026-11-06 ; CSV et JSON étendus ; figures inchangées.
- Contrôles : `check-all --ci` 0, build 0, audit des liens 0, rendu et dates conformes, linter de langue 0 (FR, EN), relecture
  phrase à phrase, instantanés refaits, recette 320-1 600 px OK. Chantier : `D:\PRO\06_PROMOTION\RECHERCHE_LYCEES_LECTURE_2026-10-09\REFONTE_PILOTE\CAS_INTEGRE\`.
- Poussé seul, par cherry-pick sur `origin/main` dans un arbre séparé, à la demande de l'auteur : `8b2e374` (dette), retenu
  par sa session jusqu'à contre-expertise, reste local et non poussé.

### 2026-11-05 (nuit) — Reprise de forme du dossier dette (P2 de l'audit) — commitée ; poussée le 06/11 avec ef32658, après contre-expertise (PRO-20261105-193614)

- « Peut-elle baisser » : FAQ « excédent primaire » sur 1998 (jeton `exc_hausse`, arrêt si vide ; 2007 était en déficit primaire) ;
  bornes « fin 1995 » (jeton `d1_avant`) ; repli « Mis en danger par » (1 100 mots) en six paragraphes ; Fipeco daté (avril 2026) ; journal.
- « Coût » : chapô « …de leurs recettes, et X % de plus, en euros, qu'au creux… » (les deux-points reliaient deux chiffres sans lien).
- « Pourquoi » : bornes contradictoires du bloc « Cohérent avec » levées, FR et EN.
- « Qui paie » : chapô chiffré (2,75 % / 0,21 % / 1,14 %, jetons existants) ; repli renommé « Le creux… mis à l'épreuve ».
- « Formules » : « environ 90 milliards » (ordre de grandeur arrondi, le PIB de l'année ne fait pas le verdict) ; « en moyenne des
  écarts mensuels » (0,76/0,77 contre 0,78 de la série annuelle) ; hauteurs de la grille téléphone réalignées.
- Non fait, posé à la contre-expertise : redites structurelles du gabarit (chapô, résultat, retenir, FAQ, en trois phrases),
  simulateur absent en anglais, FAQ inflation FR 4 / EN 3 (question sur le livre français, exclusion à déclarer).
- Contrôles : `check-all --ci` 0, build, dates, rendu, liens, relecture stricte 0 (10 instantanés) ; gardes des générateurs
  baisse (92), dynamique, insee, formules passées.

### 2026-11-05 (nuit) — Page « À propos » : passage du parcours retiré ; billets du Club de Mediapart requalifiés

- `/a-propos/` FR et EN : paragraphe « Direction marketing européenne… » retiré (décision de l'auteur).
- Les deux textes « Mediapart » sont des billets du blog de l'auteur (`blogs.mediapart.fr`) : fiches `revue: "Club de Mediapart"`,
  `source_type: "Blog"` ; registre `works.yaml` aligné ; le mur « revues et presse » et le compteur « revues et journaux »
  (12 → 11) les excluent (`presse-wall.html`, `reperes-auteur.html`) ; JSON-LD `BlogPosting` ; `llms.txt` et appel de la
  page collectivités FR et EN corrigés. Règle de l'auteur du 16/08 : un billet de blog ne se présente pas comme de la presse.
- Contrôles : `check-all --ci` 0, build, `check-fiches-registre` 0 divergence, liens 0.

### 2026-11-05 (soir) — Décisions de l'auteur sur les erreurs restantes : notices AWP, glossaire, Premier coup, non-résidents, ciseau

- Notices AWP (site seulement, pas de v2 Zenodo, décision de l'auteur) : AWP-02 « ère géologique » → époque proposée, refusée comme unité formelle par l'IUGS en 2024 ; AWP-04 effet rebond (reprise d'une partie du gain, hausse seulement quand elle le dépasse) ; AWP-06 « peut déplacer… c'est ce que la grille demande d'établir ». FR et EN, `lastmod` 2026-11-05.
- Glossaire : « Boucle anthropique » = définition d'AWP-07 (cinq états), le retour vers la cognition en devient un cas ; journal FR et EN.
- `/premier-coup/` : errata du livre publiés (version 1.2) ; bulletin n° 2 précisé d'après l'art. 776 du CPP (administrations et organismes désignés ; employeur pour une activité auprès de mineurs : seulement s'il est vierge) — la formule du matin (« s'il ne porte aucune mention, à certains employeurs ») était trop étroite. Livre corrigé côté PRO (sources, broché, EPUB), téléversement par l'auteur.
- `generations-futures` : part des non-résidents au T2 2026 (59,7 %, graphique AFT par groupe de porteurs, capture archivée) ; relevé `aft_non_residents_releve_2026T2.json` (remplace celui du T1, observations reprises, garde Webstat sur 2025-Q4 conservée) ; phrase de méthode réécrite (la valeur la plus récente ne repose que sur sa capture). Générateur : BCE en 503, gardes de texte passées hors ligne (`--hors-ligne --check`, 776).
- `pied_figure.coupe` : espaces multiples après « · » soudés (« (Q2 2026)  ·  Eurostat ») ; ciseau et taux régénérés, PNG du coût remis à jour (`check-png-dette` 28/28) ; plus aucune exception dans `check-figures.py`.
- Contrôles : `check-all --ci` 0, build, dates, rendu, liens, relecture stricte 0 (4 instantanés refaits).

### 2026-11-05 (matin) — Points de forme restants de la passe transversale (FR et EN)

- `/qui-peut-faire-adopter-une-loi/` : le chapô donne le périmètre du « neuf sur dix » (propositions de loi ordinaires déposées en premier lieu à l'Assemblée, trois législatures closes, 2012-2024), FR et EN ; instantanés de relecture refaits.
- `/reversibilite-sociale/` : la version française reçoit le témoin américain (fresh start, Fair Credit Reporting Act) que l'anglaise donnait ; journal. Exclusion déclarée : la section ESSOC reste française (ambiguïté propre au mot « droit à l'erreur » en français).
- `/en/anthropic-loop/` : question de FAQ sur la néguanthropie de Stiegler ajoutée. Exclusion déclarée : la question « Anthropic, l'entreprise » reste anglaise.
- `/communs-negatifs/` : guillemets imbriqués du titre de Monnin, « Les “communs négatifs” » (FR) et “Les ‘communs négatifs’” (EN).
- Pieds des figures : `decouplage-decomposition`, `delais-admissions`, `delais-cursus`, `dette-formules-grece`, `dette-formules-grille` régénérés (aucune donnée changée, seules insécables et coupures du pied) ; 24 exceptions mortes retirées de `check-figures.py`. Reste `ciseau-dette-interets-en-m.svg` (page coût, sous mesure jusqu'au 16/12).
- Contrôles : `check-all --ci` à 0, build, `check-figures` 251 SVG 0 défaut, dates, rendu, liens, relecture stricte.

### 2026-11-05 (fin de nuit) — Points non vérifiés de la passe transversale : vérifiés à la source et corrigés (FR et EN)

Chaque défaut a été relu par moi dans la source primaire (Légifrance par navigateur ou API, JO, Dares, RTE, Energy Institute,
Crossref, Internet Archive), et croisé avec une seconde source quand il y en avait une. Pièces dans le dossier de travail de la session.
- **Données** :
  - Dares T3 2026 (`--relever`, catégorie A 3 353 400, concordant avec la Dreets PACA) ; `revoir_avant` ramené au 29/01/2027,
    après la prochaine parution (l'ancienne date du 12/01 laissait le retard muet trois mois) ;
  - bilan du SGG au 30/06/2026 : nouveau relevé de la page rendue, empreinte du navigateur = empreinte du fichier, 91 % et 67 % ;
    la page signale que le texte du SGG reprend pour la XVIe la date du bilan précédent ; `releve_le` au 05/11.
- **ONDPS** : l'arrêté du 16/10/2026 (JORF du 20/10) fixe pour la médecine un seuil minimal de 61 230 ; bornes 2021 (48 850-54 160)
  transcrites ; garde D6 ter (ONDPS = arrêté) vue mordre.
- **Comparaison internationale** : rang des recettes compté sur les 26 pays publiés (jeton `union_recettes` ; Danemark non publié
  en 2024-2025, 51,0 % en 2023). **Générations** : « collectivités » → « administrations locales » (S1313).
- **Découplage** : valeur de contrôle de l'édition 2026 (592,18 EJ), liée à son édition (garde vue mordre) ; « le site refuse les
  lectures automatiques » retiré.
- **RTE** : la page oppose aussi les 5 à 10 TWh, centres de données internes compris, aux 10 TWh de la page web.
- **Juridique** :
  - casier : point de départ de la composition pénale (CPP 769, 6°), ancien droit à l'oubli (10 ans, 5 avant 18 ans) et sources complétées ;
  - Premier coup : Tinland 2020 (EPS), CNAF 2020 pour les 24 sur 28 (la référence « DREES, juin 2023 » du livre est introuvable),
    répertoire publié à part et non en annexe, version 1.1.
- **Histoire des idées** :
  - Hugo, p. 430 (et non la vue 446) ;
  - « Car tel est notre plaisir » : aucune ordonnance du 31/10/1472 établie (clause lue dès le début du règne, Isambert t. X ; Mas-Latrie
    n'a pas trouvé « bon plaisir » sous Louis XVI) ;
  - Leibniz relu (Raspe 1765, Gerhardt) ;
  - article d'*Études* : Monnin seul (Crossref).
- **Forme** : journaux du 04/11 (collectivités, budget des communes) ; FAQ en double retirée (réversibilité) ; « impossible il y a
  vingt ans » → ORCID 2012, Zenodo 2013.
- Correctif commun du pied (insécable après « · ») non propagé aux figures dont les données n'ont pas changé : figures restaurées
  (dette monde, découplage, appliquer, délais, deux de mesurer). Exception encore déclarée, à traiter en une fois.

### 2026-11-05 (nuit) — Lot G1 de la passe transversale vérifié à la source et corrigé (3 pages, FR seul)

- **Citations célèbres** : bilan par auteur recompté sur `AUDIT_CITATIONS_COMPLET.csv`, graphies d'un même auteur réunies
  (les anciens comptes ne retenaient que le libellé exact, témoin : 16/36/78/29 retrouvés à l'identique par ce filtre) :
  Molière 41/44 (et non 16/16, « toutes »), Voltaire 32/51 (et non 17/29) ; La Fontaine 33/36 et Hugo 55/78 inchangés.
- **Tabula rasa** : Locke emploie la formule dans le résumé de l'*Essai* publié en 1688 (« the mind is at first rasa tabula »,
  lu dans Lord King, *Life and Letters*, 1858, p. 365, Internet Archive) ; la page disait « qui ne l'emploie pas ». Chapô,
  description, FAQ, résultat en une phrase, conclusion repris (« pas dans son livre »). Coste et Locke à Oates chez les Masham
  (DNB, notice Coste, lue), et non « chez Locke ». Non relus par moi, laissés hors page : *Essays on the Law of Nature* (1664,
  « rasae tabulae »), *Drafts A et B* (1671).
- **Pouvoir** : *Il Principe* XVIII, « di vincere e mantenere lo stato » (Lisio 1899, texte et apparat lus ; Firpo 1972,
  Liber Liber, lu) au lieu de la vulgate « conto di vivere » ; Saint-Just, « on ne peut point régner innocemment », discours
  du 13/11/1792 (AP t. 53, lu), et non pendant le procès de décembre.
- Journaux et `lastmod` 05/11 ; historique du 04/11 pour la page pouvoir ; 3 instantanés relus.

### 2026-11-05 (soir) — Passe transversale des 32 ressources : erreurs d'exactitude confirmées corrigées

Fiches : `D:\PRO\06_PROMOTION\AUDIT_RESSOURCES_2026-11-05\PASSE_TRANSVERSALE\FICHES\` (A à F, G2 ; chaque défaut vérifié à la source).
- **Droit** : FIBEN 040 supprimé en 2013 (décret 2013-799), loi Lemoine (délai ramené à cinq ans), ESSOC hors du seul fiscal
  (réversibilité) ; code civil art. 1er, alinéas renumérotés (application des lois) ; TFUE 293/294 et retard de transposition
  +120 % / +3,2 mois (Union européenne) ; sorties automatiques du bulletin n° 2 (CPP 775, lu au 05/11) et surprime novice
  (A. 121-1-1) sur la page casier, FAQ « de trois façons » comprise ; textes, RSA 2008, IPS RR 1,63 (*Premier coup*) ; cursus 2037.
- **Notions** : effet rebond (définition ≠ Jevons, 6 occurrences/langue), glossaire (Jevons, boomerang + Beck, registres
  « peut déplacer »), communs négatifs (Monnin, sous conditions, FAQ en lecture, analyse économique) ; DOI anglais AWP-05/06/07,
  « Anthropie Working Papers » ; chercheur indépendant (six livres, billets du Club de *Mediapart*).
- **Générateurs** : empreinte (pic importé, `lg.extremum`, gardes « au même niveau » et « après un pic » vues mordre) ;
  imprévu (fourchettes arrondies vers l'extérieur, `floor`/`ceil`) ; déchets (part de la haute activité sur les cinq catégories,
  97,1 → 97,2 % ; `releve_le` remis au 26/10, aucune donnée nouvelle) ; générations (contributions S2, garde de somme vue
  mordre) ; comparaison (« surtout parce que » → « tient arithmétiquement »).
- **`check-corpus-counters.py`** : le motif anglais « N published books » exige « anthrop » plus tôt dans la phrase (accusait
  à tort « six published books », catalogue complet) ; témoin : « five » sur `/a-propos/` signalé.
- Journaux et `lastmod` 05/11 ; historique des dates (04/11 : promesses, dette technologique EN) ; 15 instantanés relus.
- **Hors lot, déclaré** : glossaire « boucle anthropique » (décision de l'auteur) ; ONDPS (JO non relu) ; Dares T3, RTE (NV) ;
  lot G1 non vérifié ; non-résidents 57,5/56,0 (données) ; plages des déchets au dixième ; quatre cartes `budget-2027-commune`
  modifiées hors de ce lot, laissées hors commit.

### 2026-11-05 (fin) — P1 restants : session 2027 du bac (enseignants), « qui paie » sur ses propres sources

- `/enseignants/` et `/enseignants/ecole-et-parcours/` : statut au bac 2027 sous chaque bloc « Programme » — chapitres École et
  justice sociale hors des questions évaluables, cadre européen évaluable. Source primaire lue : annexe I de la note de
  service du 11/09/2026 (BO spécial n° 4 du 17/09/2026), archivée `scripts/sources_enseignants/` (SHA-256 `732ff988…`).
- `/qui-paie-la-dette-publique/` : **option 2 de l'auteur** — la page quitte le registre du livre pour ses deux panneaux de
  détention (`data/qui_paie_detention_site.json`) : A LU dans l'extrait SDMX INSEE archivé (`scripts/sources/insee_bdm_…xml`,
  fin juin 2026 : État 2 942 sur 3 595,5 ; témoin : somme des sous-secteurs = total) ; B transcrit du graphique AFT (T2 2026 :
  59,7 % de non-résidents), capture archivée. Tolérance de somme 0,25 (cinq arrondis publiés au dixième). Le registre du livre
  reste lu (foyers fiscaux) et la page dit ce qu'imprime le livre (2 823 sur 3 460,5, fin 2025). Sources en dur du pied des
  figures corrigées (« Informations rapides n° 79 ») — trouvé au rendu. Journal, instantanés FR/EN.
- **AFT, fin septembre 2026** (même jour, Bulletin n° 437 téléchargé par l'auteur, archivé `scripts/sources_dette/` avec son
  empreinte) : 2 896 Md€ dont 317 indexés, 8 ans et 158 jours, court terme 218 / 129 jours. Témoin : les colonnes fin 2025 et
  fin août du même tableau retrouvent les valeurs déjà au jeu. ⚠ La page web « Encours au 30 septembre » de l'AFT (2 921,1 Md€,
  8 ans et 139 jours) suit une AUTRE convention : non mélangée ; la contre-expertise et l'agent la citaient comme confirmation.

### 2026-11-05 (suite) — P1 de l'audit : échantillon PISA, figures téléphone d'« École et parcours »

- `/le-niveau-des-eleves-baisse-t-il/` : 79 / 56 / 17 % venaient des effectifs BRUTS de l'échantillon (`echantillon_classes`),
  la phrase portait sur la population ; parts PONDÉRÉES de la DEPP (NI 26-39, fig. 10, déjà dans l'extrait) : 91 / 65 / 23 %.
  Garde « au moins 85 % » vue mordre (`--mutation=lycee`) ; journal ; instantané de relecture.
- `/enseignants/ecole-et-parcours/` : versions téléphone des deux figures (`-m.svg` + `.png`), un organe pour les deux
  générateurs (`generer_parcours_licence.barres_mobile`, cartouche commun `cartouche()`), pied commun, police ≥ 13,5.
  48 valeurs relues contre le jeu (28 + 20), ensemble licence = Note Flash n° 29 ; `check-figures` a mordu sur l'adresse
  sortie du cadre (corrigé : domaine seul en téléphone) ; marge droite mesurée au rendu (17 et 25 unités) ; recette 320-1600 OK.
  Reste : pied commun des figures détaillées (inventaire de `check-rendu`, page non refondue).
- **Non fait, motif** : AFT fin septembre (encours 2 921,1 Md€ et 8 ans 139 jours LUS au navigateur le 05/11 ; titres
  indexés au 30/09 dans le Bulletin n° 437, PDF, téléchargement à autoriser) ; détenteurs T2 2026 (59,7 % de non-résidents,
  lus) et dette par administration : la page lit le registre du LIVRE (`REGISTRE_DONNEES.yaml`) — mise à jour = arbitrage
  de l'auteur ; enseignants, session 2027 : note de service vue (BO spécial n° 4, 17/09/2026), annexe I en PDF à lire.

### 2026-11-05 — Corrections P0 de l'audit des ressources (exactitude, 7 pages, FR et EN)

Audit et arbitrage : `D:\PRO\06_PROMOTION\AUDIT_RESSOURCES_2026-11-05\` (`SCAN.md`, `FICHES\`, `ARBITRAGE_CORRECTION_2026-11-05.md`,
commit du dépôt PRO `faca73da`). Corrections de fond seulement ; la forme du dossier dette attend la fin de la mesure (16/12).
- `/quest-ce-que-lanthropie/` : FAQ dette (hypothèse, non fait ; renvoi AWP-03, AWP-09, page générations) ; Anthropocène
  « époque géologique proposée », rejet IUGS 2024 ; `date: 2026-04-03` (première mise en ligne possible, Wayback 16/04) — la
  page affichait « publiée le 30 octobre ». Gabarit propre : section Révisions posée (et sur `premier-coup`, même manque).
- Coût : l'avis du HCFP **publie** la base 2025 (tableau 10, 66 Md€) — jeu `trajectoire_plf.json`, jeton `prev_base_2025_mdeur`,
  garde « compatible » vue mordre (68) ; chapô : charge en part du PIB, record en euros courants (garde `lg.extremum`) ;
  « refute » → « answer » ; pic santé 2021 sans « contraction du PIB ».
- Pourquoi : 0,23 « selon la Commission » retiré (calcul maison, deux éditions et deux dénominateurs ; jeton supprimé) ;
  EN : lien vers la page inflation anglaise (menait à la française).
- Peut-elle baisser : motif réel des 5 années écartées (ratio publié absent), 18 fenêtres écartées dites ; garde vue mordre ;
  journal du « 16 années ».
- Inflation : plage 144-172 (bornes arrondies vers l'extérieur ; 145-170 ne contenait pas 144,1-171,5) ; plus de « surtout parce que ».
- Langue : 0,34 écart-type de 1997 à 2007 (0,37 = écart à 1987) ; écrans : jours de classe, week-end distingué (garde vue mordre).
- Professeurs : constat NI 26-14 sur le même champ (9,1 → 9,8 %, fermetures 1,7 → 2,3), lu dans la pièce par `extrait.py`
  (dossier de recherche, `RELEVE_PIECES` : le relevé ne bouge plus sans pièce nouvelle) ; garde vue mordre ; deux échéances au passé.
- Contrôles : `check-all --ci` 0, build + `typo_build` 0, rendu, dates, liens 0, relecture 10 instantanés, figures 249/0 ;
  exception `ciseau-dette-interets-m` retirée (sans objet). Non commité : 4 cartes `budget-2027-commune` régénérées par
  `og_dossier_dette.py`, hors périmètre.

### 2026-11-05 — Budget 2027 : état de la procédure au 4 novembre ; générateur collectivités débloqué

**Procédure** (`scripts/sources_collectivites/plf_votes.json`, `data/plf_procedure.json`, `data/sources_maj.json`) : le
vote solennel sur la première partie prévu le 3 novembre n'a pas eu lieu (comptes rendus des 3 et 4 novembre archivés
dans `06_PROMOTION/RECHERCHE_VOTRE_COMMUNE_2026-10-22/_SOURCES`, empreintes au `SHA256SUMS.txt`) ; étape suivante
citée verbatim du compte rendu du 3 novembre (`etape_source`). **Article 84** : suppression adoptée en commission des
finances le 28 octobre (amendement II-CF2778, page archivée), entrée `commission` du registre ; statut affiché
« suppression adoptée en commission le 28 octobre 2026, séance à venir » (la séance discute le texte du Gouvernement,
Constitution, art. 42), source citée dans la figure PLF. `verifier_plf_votes.py` relit aussi ces citations (témoin :
date et citation altérées, arrêt). Échéances suivies : 05/11 (vote sur la première partie), 13/11 (mission RCT, art. 84).
FAQ de `/budget-2027-votre-commune/` : « non examinées **en séance** » (FR, EN). Quatre pages relues sur le texte servi,
instantanés refaits.

**Défaut trouvé** : depuis `8ef0d00` (04/11), `pied_figure.coupe` soude « ·  » ; `pied_figure.lire` rendait cette
soudure, la licence relue ne valait plus celle du générateur, et `update_dette_collectivites.py` s'arrêtait sur
« pied illisible » sans rien écrire. `lire` défait la soudure ; huit générateurs à la même garde passent en `--check`.
Les 16 figures collectivités régénérées : leurs huit exceptions « · en fin de ligne » de `check-figures.py` retirées
(condition de mort atteinte). `check-all --reseau` à 0 (22 contrôles), build de production, `typo_build`,
`check-rendu-ressources`, `check-relecture --strict`, `check-dates-build`, `audit-liens-build` à 0.

### 2026-11-04 — Accueil : trois axes animés (variante C') ; figures data centers et durées relues

**Accueil** (`layouts/index.html`, `assets/scss/_home.scss`, `static/js/axes-anim.js`, appel dans `partials/head.html`) :
tout part d'« un ordre local » ; les trois sphères se déploient depuis lui, une charge part de lui vers chacune (trois
départs, jamais de relais entre axes, aucune boucle : la boucle anthropique suit) et pâlit en s'éloignant ; dans chaque
sphère, le déplacement propre à l'axe. Une séquence d'environ 5 s quand la section entre à l'écran, puis image fixe
(WCAG 2.2.2) ; sans script ou en mouvement réduit, l'image finale. Au-delà de 1 000 px, scène SVG décorative (libellés
HTML gardés pour les lecteurs d'écran) ; jusqu'à 1 000 px, une colonne de cartes. Arbitrage :
`06_PROMOTION/REVISION_AMELIORATION-06_2026-11-04/` (variantes A et B écartées). Rendu vérifié FR et EN à 390, 820,
1 024, 1 280 et 1 440 px, mouvement réduit compris, sans débordement.

**Figures** : data centers (quatre passes de contrôleurs) et frise des durées de `/combien-de-temps-une-erreur-reste-inscrite/`
(troncature supprimée ; portée de chaque délai alignée sur les textes cités, art. L. 223-6 C. route et 133-16 C. pén.
relus). Organe `pied_figure.coupe` : « · » soudé au mot suivant (R5). Points ouverts : art. 775 CPP (FAQ, effet de la
réhabilitation sur les bulletins n° 2 et 3), cellule « retrait par le tribunal » du bulletin n° 1.

### 2026-11-04 — Publication : « Gouverner sans être contredit » (En attendant Nadeau n° 254)

Recension de Rainer Mühlhoff, *Intelligence artificielle & nouveau fascisme* (trad. Pierre Deshusses,
Agone, coll. « Contre-feux », 208 p.), parue le 03/11. Fiche `content/publications/en-attendant-nadeau-muhlhoff.md`
selon `docs/CHECKLIST_AJOUT_PUBLICATION.md` (logo, noindex, hors sitemap).

**Fil remontant** : `related: [awp-06, awp-08]` — base matérielle et politique de l'IA (AWP-06) ;
réversibilité des décisions et inégale capacité de recours (AWP-08), cœur de l'objection de la
recension. `related_book: anthropie-ordre-ici-dette-ailleurs`, comme la fiche Welgryn.

**Registres** : `data/works.yaml` v1.25 (`art-ean-muhlhoff-2026-11`, total 43 → 44) ;
`data/intent_matrix.yaml` v1.6 ; `presse_objets` FR/EN (« IA et démocratie » / « AI and democracy »).
`static/llms.txt` inchangé (EaN déjà énuméré).

**Preuves** : `hugo --minify` vert ; carte sur `/publications/`, `/en/publications/`, `/awp/awp-06/`,
`/awp/awp-08/` ; tuile du mur presse FR et EN ; `&lt;em&gt;` absent ; fiche absente des sitemaps ;
`check-all.py --reseau` : tout vert sauf `maj_sources.py` (retard `plf-2027-etat`, revue due le
03/11, sans lien avec cet ajout) ; `audit_works` 0 échec.

### 2026-11-03/04 — Mise en forme des ressources (session « DESIGN PAR RESSOURCE »)

Maquettes HTML, contre-expertise externe par page (réponses archivées et arbitrées), application, recette par script
sur la page servie (320-1 280 px).
- `/citations-celebres-verifiees/` : module `citation-entree` (repli par citation, statut, mouvement, confrontation,
  « Copier la référence ») — 1270d17.
- `/comment-lecriture-a-transforme-la-pensee/` (FR, EN) : architecture E4 (histoire avant les critères de 2026),
  phrase-résultat, replis secondaires — b41b460, fcfeb6e (exemple du Web).
- `/le-pouvoir-de-machiavel-a-foucault/` : carte de neuf accès, fiches d'étape (shortcode `etape`), « façonner les
  conduites » (journal) — d135f39, 50964e9.
- `/chercheur-independant/` (FR, EN) : phrase-résultat, outils en cartes, FAQ unifiée — 137f630.
- FAQ : une seule source affichée et balisée sur 11 pages (FR, EN) — 10fe096, 75e3809 (dette-technologique).
- `/que-peut-faire-un-president-promesse-par-promesse/` (FR, EN) : Q4, vocabulaire des zones unifié, séance du Sénat
  du 11/06/2026 (journal) — a6becc2.
Arbitrages : `D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20261103-*` et `PRO-20261104-022048` ;
`D:\PRO\06_PROMOTION\MAQUETTES_*_2026-11-0*\` ; révision de fond de la notion « dette technologique » :
`D:\PRO\06_PROMOTION\REVISION_DETTE_TECHNOLOGIQUE_2026-11-04\`.
Ouvert : page `data-centers-puissance-reservee` et son lien depuis `dette-technologique`, non commités, sans session
propriétaire (trois sessions interrogées le 04/11) ; « notre bon plaisir » (Mas-Latrie 1881, Demante 1893) à lire.

### 2026-11-03 (garde T3) — « Délais » : la date du 2 novembre 2026 passée, page dite au passé, générateur débloqué

Demande de l'auteur : régler le point en attente (`update_promesses_delais.py` arrêté par sa garde T3 depuis le
02/11/2026). Preuve cherchée d'abord : sept communiqués d'ARS lus (Nouvelle-Aquitaine 02/11, Normandie 30/09,
Auvergne-Rhône-Alpes 20/05, Île-de-France 12/10, Hauts-de-France 28/10, Occitanie 29/10 ; article de presse 28/10)
annoncent tous l'arrivée des premiers docteurs juniors AU FUTUR ; aucune source officielle ne constate encore le début.
Donc rien n'est écrit au passé composé.
- Page FR et EN : « devait connaître une première application … le {debut_conso}, date prévue par l'instruction » ;
  la phrase datée « Au 12 octobre 2026, … n'a pas commencé » remplacée par une phrase sans date (le calendrier est celui
  d'un texte d'application ; la page ne tient pas le début pour un fait constaté tant qu'aucune source officielle ne le
  constate). `lastmod` 2026-11-03 ; instantanés de relecture refaits après relecture du texte servi.
- Garde T3 réécrite : date passée → phrase prévue AU PASSÉ, futur interdit, et début dit constaté interdit tant que
  `PREUVE_DEBUT` (source officielle archivée) est vide ; deux mutations nouvelles vues mordre (futur restant, début
  constaté sans source), seize autres inchangées.
- Figures régénérées : « 12 000 » n'est plus rogné ; l'exception de `check-figures.py` est morte d'elle-même
  (EXCEPTIONS vide).
- Reste ouvert, nommé : quand une source officielle constatera le début (bilan ministériel, ARS), l'archiver dans
  `scripts/sources_delais/`, la déclarer dans `PREUVE_DEBUT`, et dire le début au passé.

### 2026-11-03 (fin) — Méthode des figures câblée ; renvoi visible aux dossiers depuis les pages d'enseignants

Deux demandes de l'auteur. (1) « Méthodologie de vérification et d'optimisation des graphes enregistrée et câblée pour
être systématiquement utilisée, rigueur et pas d'erreur. » (2) « Pour l'enseignant, il faut qu'il voie toutes les autres
ressources sur la dette dans le dossier ; même principe, si pertinent, sur les autres ressources scolaires. »

- `scripts/check-figures.py` (bloquant dans `check-all --ci`, avec son témoin) : textes qui se chevauchent, marque
  recouverte, sortie du cadre, filets (départ, arrivée, autre marque frôlée, croisement), signe seul ou ponctuation haute
  en bord de ligne ; chasses réelles des polices (`scripts/metriques_polices.json`, maximum Arial, Segoe UI, Roboto),
  indépendantes de l'approximation des générateurs. Mesure des 247 SVG : 3 défauts réels corrigés dans leurs
  générateurs (« ; CREDOC » en début de ligne, `update_langue_eleves.py` ; graduation « 12 000 » rognée,
  `update_promesses_delais.py` ; note et titre anglais hors cadre, `update_promesses_mesurer.py`), 1 contact corrigé
  (« point écarté », `generer_figures_qui_paie.py`), 2 faux positifs levés (pastilles numérotées, jambage).
  **Exception déclarée** : `delais-admissions-m.svg` et `-en-m.svg` ne sont pas régénérés : `update_promesses_delais.py`
  s'arrête sur sa garde T3 (la date du 02/11/2026 est passée ; la page doit être réécrite au passé sur preuve officielle
  du démarrage de la consolidation). L'exception meurt d'elle-même quand la figure passe.
- Cinq copies locales de `coupe()` ramenées à `pied_figure.coupe` (soudures des générateurs promesses reprises).
- Skill `controle-figures` (`D:\PRO\.claude\skills\`), entrée `controle-figures` du registre d'activation
  (ressource, site, livre, article, essai, tribune, fiche-synthese), CLAUDE.md du site (« Figures de données »), skill
  `ressource-site`, mémoire et leçon transverse `task-types/figures-exactes-libelles-rattaches`.
- Shortcode `dossier-lie` (encart « Le dossier complet », pages tirées du dépôt par `ressource.bloc`, questions puis
  prolongements, lien vers l'index) : `/enseignants/` (dossier dette, 10 pages), `/enseignants/emc/` (promesses, 8),
  `/enseignants/ecole-et-parcours/` (école, 3). Environnement : aucun dossier correspondant (exclusion déclarée). Les
  pastilles de « Méthode et sources » ne se disent plus « les quatre pages du dossier ».

### 2026-11-03 (suite) — Nuages : tous les pays nommables, « les libellés ne se mordent pas »

Demande de l'auteur : nommer tous les pays qui peuvent l'être, bureau et téléphone, sans que les libellés se mordent ;
corriger les restes. Deux contrôleurs indépendants (géométrie mesurée à la police réelle, relecture des rendus),
recontrôle de l'état final : aucune erreur grave, chaque nom rattaché à son propre pays.

- `update_dette_monde.py` : couronnes de places éloignées, le nom TOUJOURS relié à son point par un filet ; un filet ne
  passe pas à moins de 5 px du bord d'un autre point, ne croise aucun filet, ne longe ni ne finit sur un trait ; un nom
  éloigné ne touche pas un autre point (10 px) ni ne se pose bout à bout avec lui ; un nom facultatif ou éloigné n'est
  jamais barré par un pointillé de faux jumeaux. Charge : 25 pays nommés sur 26 en FR (Lettonie sans place), 24 en EN
  (Ireland, Netherlands) ; téléphone : 16 sur 26 (6 auparavant), graduations protégées, 2 px d'air entre noms.
  Prix : Suède et Allemagne reliées par deux filets divergents ; transmission : Hongrie reliée, Roumanie sous son carré.
- `pied_figure.py` (`coupe`, commun) : un signe « + » ou « − » seul ne finit plus une ligne (cascade téléphone).

### 2026-11-03 — Figures de `/enseignants/` : noms, rattachement, géométrie

Demande de l'auteur : nommer d'autres pays du nuage « Même dette, coût différent », sans chevauchement, et vérifier
l'exactitude et la lisibilité de toutes les figures de la page ; trois contrôleurs indépendants (Eurostat et INSEE
recalculés, rendus relus), recontrôle des versions finales.

- `update_dette_monde.py` : noms facultatifs (« ? », posés seulement à une place nette) — Tchéquie, Malte, Lituanie,
  Slovaquie, Finlande, Pays-Bas (23 pays nommés sur 26 en FR, 22 en EN, Netherlands sans place) ; règle d'ambiguïté
  commune bureau/téléphone (`ambigu()`, un nom ne doit pas se lire comme celui d'un autre point) et filet de rattachement
  (`filet()`, Croatie, Slovénie sur téléphone) ; places figées « ! » (Roumanie, Germany : nuages prix et transmission
  identiques à HEAD) ; France à droite de son point ; téléphone : noms seuls, valeurs listées dessous, note et
  description au singulier (une paire tracée).
- `generer_figures_qui_paie.py` : l'interstice blanc de 2 px s'ajoutait à la valeur (piles et barres positives trop
  hautes d'environ 1 000 € par UC, redistribution, solde net, âge) ; pris désormais sur le segment ; mention « total des
  transferts reçus ».
- Page : « l'effet des intérêts » (non « les intérêts versés », règle 15), 87 saisi remplacé par `part_deficits`,
  légende en milliers d'euros.
- Reste, déclaré : cascade téléphone, « − » orphelin en fin de sous-titre (`update_dette_dynamique.py`, en cours dans
  une autre session) ; nuage des prix, « Suède » sous un point de la zone euro (antérieur, aucune place libre) ;
  transmission, « Hongrie » au contact du carré roumain (antérieur).

### 2026-11-02 — Pages `offre-culturelle` : version téléphone

Demande de l'auteur après audit de 40 vues en émulation tactile (320, 360, 390, 430 px, 844 px en paysage), pages entières.

- Cartes sous 600 px : couverture, thème, titre et note en tête ; question, accroche, aperçu et bouton sur toute la largeur.
- Bandeau resserré (623 → 569 px à 390 px) ; dès 720 px, éventail à droite du texte (579 → 410 px à 844 px).
- Bandeau d'essai collant : 72 → 59 px à 320 px ; arrêt des ancres porté à 72 px, il recouvrait le titre à 320 px.
- Premier bouton de 1 465 à 1 359 px à 390 px ; l'ordre compteur, étapes, livres reste celui de l'audit du 25/10.
- Arbitrage de l'auteur délégué : réduction locale du repli retirée (règle commune, 0,74 rem, inchangée pour tout le site) ;
  « La fiche complète du livre », seul sur sa ligne, à 44 px de zone tactile ; liens dans le texte laissés tels quels
  (exemption WCAG 2.5.8, les agrandir écarterait les lignes). 56 vues de 320 à 1 280 px : libellé dans sa carte partout.

### 2026-11-02 — Pages `offre-culturelle` : livres en éventail, grille du site

Décision de l'auteur : maquette A (`06_PROMOTION\PARTENARIATS\CSE\MAQUETTES_BANDEAU_2026-11-02\`) et prise en compte de
la grille du jour, dont ces pages étaient restées à l'écart.

- Bandeau : six couvertures de même taille chevauchées en éventail sur le fond nuit, sans socle ; le premier livre de
  `ordre` au centre, au premier plan. Remplace la rangée sur socle clair du 25/10.
- Grille : contenu sur 1 216 px, marges communes, texte à `--fs-body` (17 px, 18 px dès 1 024 px), textes secondaires
  dérivés de cette variable ; couvertures des cartes à 150 px dès 1 024 px.
- Défaut corrigé : `main ol, main ul` décalait les étapes et la chaîne de lecteurs par rapport au reste de la page.
- Contrôle : build à 0 ; 8 pages à 320, 390, 768, 1024, 1280 et 1920 px (48 vues), compteur forcé car le guichet ne
  répond pas au build local : 6 couvertures, 0 débordement, 0 erreur JS, blocs alignés à gauche ; `check-all --ci` à 0.
- Coût déclaré : bandeau plus haut sur téléphone (651 px à 390 px), donc premier bouton plus bas.

### 2026-11-02 — Étiquette de format dans l'index des ressources

Demande de l'auteur. Chaque carte de `/ressources/` porte une étiquette dérivée du premier `ressource.type`, sans champ neuf
(Données, Explication, Droit et institutions, Notion, Corpus, Guide pratique ; FR et EN) ; `nature` garde la provenance, le
doublon « Notion — » est retiré à l'affichage (`partials/ressource-format.html`, `ressource-format-seul.html`). Les cartes
de discipline de « Pour enseigner » n'en portent pas : elles regroupent plusieurs pages.

### 2026-11-02 — Onglet de rubrique, entrées de l'index, tuiles et couvertures

Décisions de l'auteur. Menu : version 4 de la maquette (`D:\CONTRE_EXPERTISE\2026-11-02_MENU_ACTIF\MAQUETTE\`), filet sur le
bord du bandeau, mot en gras sans décalage du menu, sous-pages comprises (`partials/menu-actif.html`), menu mobile aussi.
Index `/ressources/` : trois entrées Découvrir, Chercher, Réutiliser (`parcours` en front matter, FR et EN). Tuiles de
`/publications/` alignées sur le mur presse (164×107) ; couvertures d'`/a-propos/` +25 %. Sur téléphone, les tuiles de
Publications restent à 86×58, pour laisser sa place au texte.

### 2026-11-02 — Vignette pour toute ressource, bloc Ressources réorganisé

Demande de l'auteur. Toute ressource porte une vignette (`scripts/og_ressources_texte.py` : nuage de mots du glossaire,
jalons du Registre, frises, tuiles) ; verrou `vignettes_index()` vu mordre ; organe unique `partials/vignette-ressource.html`.
« Guides et éclairages » devient « Données et droit » et « Idées et méthode » ; une seule grille ; sous-titres de dossier
réservés aux dossiers ; descriptions à trois lignes. Tuiles de `/publications/` +20 %, couvertures de l'accueil −20 %.

Contre-expertise de deux agents internes, convergente : garanties communes, jamais un plan unique. Liste fermée dans
`CLAUDE.md`. Mesure sur 36 pages : chapô, date, appartenance, sommaire, retour 36/36 ; sources 34/36 par détection (le
Registre a la sienne ; le Glossaire renvoie aux AWP). Validation sans lecteur réel. Non fait, proposé : entrées Découvrir,
Chercher, Réutiliser en tête d'index ; étiquette de format séparée de la provenance.

### 2026-11-02 — Cartes et vignettes des six notions à schéma

Demande de l'auteur : `scripts/og_notions.py` redessine le schéma de six pages (anthropie, boucle, effet rebond, communs
négatifs, dette technologique, réversibilité sociale), FR et EN, avec la fabrique du dossier Dette. Chaque libellé est relu
dans la page : s'il n'y figure plus, la carte n'est pas dessinée. Sur `/ressources/`, une entrée dont la vignette existe
passe dans la grille illustrée. Glossaire et pages sans figure restent en texte : une figure du site porte une preuve ou un
mécanisme, elle ne décore pas.

### 2026-11-02 — Texte pleine largeur et livres égaux sur l'accueil

Décision de l'auteur : le texte occupe toute la largeur disponible (`--largeur-texte: none`), soit 1 216 px à 1 920 px ; la
borne de 880 px de la version D est retirée, en connaissance des quelque 169 signes par ligne. Sur l'accueil, les six livres
ont la même taille et la même grille.

### 2026-11-02 — Grille élargie et texte à 18 px (version D de la maquette)

Décision de l'auteur après essai sur son écran (1 920 × 1 080) : structure actuelle, texte de 18 px, contenu plus large,
ronds retirés sous le contenu. La colonne étroite proposée (versions A et B, 600 px) a été écartée par lui. Arbitrage et
maquette : `docs/ARBITRAGE_ERGONOMIE_2026-11-02.md`, `D:\CONTRE_EXPERTISE\2026-11-02_ERGONOMIE_SITE\MAQUETTE\`.

- Contenu sur 1 216 px, largeur du bandeau (`--container-max` à 1 280 px, marge simple) ; texte borné à 880 px
  (`--largeur-texte`), environ 121 signes par ligne contre 147 ; figures jusqu'à 960 px ; chapô à 810 px.
- Texte à 18 px dès 1 024 px, 17 px en dessous, interligne 1,65 ; l'impression garde 16 px et 1,7.
- Fond : un script du gabarit masque les ronds situés sous la grille. Sans JavaScript, ils restent.
- Hors grille, déclaré : les 4 pages `offre-culturelle`, à gabarit propre (alignées le même jour, voir plus haut).

### 2026-11-02 — Typographie appliquée au site construit, FR et EN

Demande de l'auteur (01/11) : règles éditoriales respectées et appliquées de façon constante, sur les deux langues.
Mesure du texte servi avant correction : 752 espaces ordinaires devant ponctuation haute, 372 chiffres-mots séparables,
3 940 apostrophes droites en français, 290 guillemets français sur pages anglaises. Front matter, données, gabarits et
générateurs échappaient au linter des sources.

- `scripts/typo_build.py` traite le HTML final, nœuds de texte seuls, selon la langue de l'élément ; étape bloquante de
  `hugo.yml`, témoin de 8 essais dans `check-all`. 155 pages corrigées sur 164, 0 défaut, seconde passe à 0.
- `data/titres_oeuvres.json` : italique des titres, en un seul endroit ; 505 italiques ajoutées, échantillonnées.
- `lang` posé sur le texte en autre langue (`awp/single`, bandeau de langue) ; 3 points-virgules collés corrigés.
- Affichage, 152 pages de contenu à 320 et 390 px, CSS du build : 0 débordement, 0 erreur JS. Cinq débordements antérieurs
  corrigés (grille des cartes de l'offre culturelle, mention de repli, badge de date).
- Témoin d'intégrité, 160 pages comparées avec et sans traitement : texte identique, hormis les 3 graphies de `variantes`
  (titres publiés) et un signe moins (`-3 300 000` → `−3 300 000`).
- `check-relecture.py` : 11 pages signalées, non bloquantes ; 8 subsistent sans le traitement (changements de contenu
  antérieurs à la dernière relecture), à reprendre lors d'une relecture de ces pages.

Hors champ : `<title>` et meta, flux RSS, SVG et PNG, mots étrangers en italique, ponctuation d'une citation anglaise non
balisée sur page française. Test d'affichage : servir le build avec les URL de production redirigées vers lui, sinon le
CSS appelé est celui du site en ligne.

### 2026-11-01 — Libellé du bouton vers les exemplaires offerts

Demande de l'auteur : « Demander l'exemplaire offert » et « Demander un exemplaire » laissaient croire à une procédure.
Libellé retenu : « Votre exemplaire, disponible immédiatement » (« Téléchargez » écarté : le clic mène au guichet puis à
Amazon.fr, aucun fichier n'est téléchargé depuis ce bouton). Le texte vit dans un seul organe,
`partials/exemplaire-libelle.html`, lu par `appel-livre` (deux formes), `consultation` et le défaut d'`exemplaire`.
Mesuré sur le build : 41 pages (28 `appel-livre`, 9 `consultation`, 4 enseignants), 0 occurrence de l'ancien libellé, aucun
débordement à 320, 390 et 1280 px (une ligne sur ordinateur, deux sur téléphone). Instantanés de relecture : ligne du
bouton reportée. `check-all --ci` à 0. ⚠ Le libellé est statique : en rupture de stock, seule la mention voisine
« dans la limite du stock » et le guichet le disent.
Cohérence autour du bouton : l'encadré `consultation` ne dit plus deux fois « disponible » et porte « compte Amazon.fr
requis », comme `appel-livre` et les quatre encadrés enseignants désormais ; sur `/ressources-offertes/`, « limitée,
contrôlée et soumise à disponibilité » (rédaction de juillet, aucune décision ultérieure, contraire à la promesse du
bouton) devient « Chaque exemplaire s'obtient en un clic, dans la limite du stock, à raison d'un par lecteur ».

### 2026-11-01 — Page « Combien de temps une erreur reste-t-elle inscrite ? » (complément de *Premier coup*)

Matrice sujet → livre, vague 1 (`06_PROMOTION/PLAN_SUJETS_LIVRES_2026-11/MATRICE_SUJET_LIVRE.md`). FR
`/combien-de-temps-une-erreur-reste-inscrite/`, bloc `guides`, forme `juridique-institutionnel`, livre *La Société du
premier coup* (ch. 5 et 8). Tableau de huit registres (FICP, surendettement, chèques, casier B2 et B1, permis, malus,
droit à l'oubli) : durée maximale, ce qui efface plus tôt, qui doit agir ; une section par registre, textes en vigueur lus
sur Légifrance le 01/11/2026 (C. consom. L. 752-1 et L. 752-3, CMF L. 131-73 et L. 131-78, C. pén. 133-13 et 133-16, CPP
769 et 775-1, C. route L. 223-6, C. assur. A. 121-1-1 et annexe A. 121-1, CSP L. 1141-5, décret 2013-799). Signale la
version de L. 752-1 au 20/11/2026 (déclaration du paiement en cas de cession de créance) et les versions du casier au
01/01/2029. Lecture du livre en fin de page : manière d'effacer, « 040 », erreurs qui ne s'inscrivent pas.
- **Au passage** : `/premier-coup/`, tableau des versions remplacé par une liste (cartes sans libellé de 320 à 768 px,
  défaut révélé par la recette).
- **Contrôles** : `check-all --ci` 0 ; build 0 ; liens 0 critique ; recette 320-1600 OK ; instantané de relecture.
- **Contre-expertise** `PRO-20261101-091535` : option B ; tableau à six colonnes ; transitoire FICP (ord. 2025-880, art. 99) ;
  AERAS et assurance sans questionnaire (L. 113-2-1) ; permis invalidé et probatoire ; chèques (R. 131-31) ; B1 ; « quatre
  manières d'oublier ».
- **Ouvert** : relecture des textes après le 20/11/2026 ; accord de l'auteur et push.

### 2026-11-01 — Fiches livres : « Pour quel besoin ? » sur les six livres (et l'édition anglaise d'ANTHROPIE)

Programme « sujets → livres » (arbitrage `PRO-20261101-060949`, point 5, recommandation 6a : distinguer les requêtes de
connaissance des requêtes de prescription). Dans la section « Pour qui ? » de chaque fiche, un bloc « Pour quel besoin ? »
(trois besoins, tirés de l'argument et du sommaire de la fiche) et une ligne « Ce qu'il n'est pas » (essai à thèse pour
*Dette publique*, pas de conseil de vote pour *Un président…*, pas de loi ni de programme pour *Premier coup*, pas un
dictionnaire pour *Livresque* et *L'Odyssée*). Chaque bloc renvoie à la ressource du site qui prolonge le livre (Registre,
dossier dette, neuf promesses, parcours du pouvoir, citations vérifiées). `lastmod` au 01/11 sur les sept fiches.
- **Contrôles** : `check-all --ci` 0 ; build 0 ; liens 0 critique ; recette 320-1600 sur deux fiches OK.

### 2026-11-01 — Page « À quoi tient l'obéissance ? Le pouvoir, de Machiavel à Foucault » (parcours pilote)

Programme « sujets → livres » (arbitrage `PRO-20261101-060949`, point 4). FR `/le-pouvoir-de-machiavel-a-foucault/` (pas
d'EN : livre en français seul), bloc `guides`, forme `corpus`, livre *L'Odyssée des idées*. Sélection = la carte « Pouvoir »
du broché en vente (onze sentiers, trois échos ; le .docx « FINAL_Poli », avec Damiens, n'est pas la version publiée).
Neuf sections à grille uniforme (l'idée, le texte, la limite, dans le livre), trois échos, tableau « chaque ressort porte
sa limite ». Textes primaires relus : Suétone, *Il Principe* XV/XVII/XVIII (dont « si guarda al fine », origine du
contresens), Plaute, dédicace du *De Cive* (1651), *Leviathan* XIII, Dangeau t. XVI p. 128, Constitution de 1791, Marx
1850 et 1852, loi 2013-672. « There is no alternative » d'après le livre.
- **Contrôles** : `check-all --ci` 0 ; build 0 ; liens 0 critique ; dates 75/75 ; recette 320-1600 OK ; instantané de
  relecture, `refonte` posé. `static/llms.txt` : sans changement.
- **Contre-expertise** `PRO-20261101-081309` : option B ; Tibère (*Tib.* 59) rétabli, erreur d'encodage du premier contrôle ;
  Foucault et les résistances ; conseil de Machiavel ; Hobbes, trois causes ; Hollande nommé ; synthèse « trois manières de
  faire agir ». « Bon plaisir » : point ouvert pour le livre (escale 1461).
- **Ouvert** : accord de l'auteur et push.

### 2026-11-01 — Page « Citations célèbres : qu'ont vraiment écrit Hugo, Voltaire, Molière, La Fontaine et Wilde ? »

Programme « sujets → livres » (arbitrage `PRO-20261101-060949`, point 3). FR `/citations-celebres-verifiees/` (pas d'EN :
livre en français seul, exclusion déclarée), bloc `guides`, forme `corpus`, livre *Livresque des mots*. Vingt citations
relues au texte le 01/11/2026 (Wikisource, Internet Archive, Project Gutenberg), grille uniforme (statut, texte, source,
écart), trois statuts : 15 établies, 2 variantes documentées, 3 non établies dans les sources consultées (Voltaire / Hall
1906, Wilde / « Be yourself », Hugo / « ouvrez une école »). Synthèse : l'auteur citait déjà, la phrase va au nom
vraisemblable, la forme se simplifie ; décomptes de l'audit du recueil pour les cinq auteurs.
- **Vérifications** : Hall 1906 (Gutenberg 56618) ; *Le Sottisier* 1880 p. 99 et Garnier 1883 p. 218, tous deux
  « ressemblent aux girouettes » (Wikiquote cite 1883 sous la forme « sont comme ») ; Cyrano, *Le Pédant joué*, 1654.
  Trois circulations supposées (Guitry, Condorcet, Voltaire pour « Dieu n'a pas de main ») sans source indépendante :
  requalifiées en attributions d'une version antérieure du recueil.
- **Contrôles** : `check-all --ci` 0 ; build 0 ; liens 0 critique ; dates 74/74 ; recette 320-1600 OK ; instantané de
  relecture (248 phrases), `refonte` posé. `static/llms.txt` : sans changement.
- **Contre-expertise** `PRO-20261101-074048` : option B ; corrections P0-P1 appliquées (vers de Hugo établi ; lettre de Hall
  du 9 mai 1939 lue dans *Modern Language Notes*, 1943 ; second témoin des girouettes ; antériorités de « manger pour vivre »
  et « Aide-toi » ; portée des décomptes) ; Régnier non vérifié, écarté.
- **Ouvert** : accord de l'auteur et push.

### 2026-11-01 — Registre des coûts déportés : double lecture vers *L'Odyssée des idées* (68 jalons)

Programme « sujets → livres » (arbitrage `PRO-20261101-060949`, point 2). Champ `odyssee` dans
`data/registre_couts_deportes.json` et `_en.json` (68 jalons, paires vérifiées sur le manuscrit) ; ligne « L'idée dans
son histoire » / « The idea in its history » sous « Dette déportée » (`layouts/shortcodes/registre-ages.html`), puce de
lecture et entrée de journal FR et EN ; `lastmod` 01/11, date de fond du 26/10 gardée à l'historique de
`data/dates_affichage.json`. Contrôles : `check-all --ci` 0 ; build 0 ; liens 0 critique ; dates 73/73 ; recette
320-1600 OK. Fiche de conception du Registre complétée. `static/llms.txt` : sans changement.

### 2026-11-01 — Page « Neuf promesses de campagne : que peut vraiment faire un président ? » (dossier promesses)

Programme « sujets → livres » (arbitrage `PRO-20261101-060949`, point 1). Page mère du dossier « Promesses
présidentielles », premier onglet (« 9 promesses »), FR `/que-peut-faire-un-president-promesse-par-promesse/` et EN
`/en/what-can-a-president-do-promise-by-promise/` : la grille en quatre zones du livre *Un président peut-il tenir ses
promesses ?* appliquée aux neuf thèmes — cinq sections complètes (salaires, prix, emploi, sécurité, immigration), quatre
courtes qui renvoient aux pages existantes (santé, école, dette, climat), tableau des neuf promesses, limites, appel au
livre, FAQ, sources. Forme `juridique-institutionnel`, sans données. Écart déclaré à l'arbitrage (page nouvelle plutôt
qu'enrichie : aucune page du dossier ne traite les promesses par thème).
- **Méthode** : fiche de conception `docs/conception/que-peut-faire-un-president-promesse-par-promesse.md` avant le texte ;
  sections rédigées depuis les chapitres et l'appareil de sources du livre ; aucun candidat ni parti nommé.
- **Vérifications** : 17 références CONFORMES (`python -m sources verifier`), 7 articles relus un à un sur Légifrance ;
  chiffres des sections recomptés dans le livre ; `check_langue.py` : 6 signalements écartés.
- **Rendu** : tableau en HTML (`table-scroll` + `pouvoirs-table`, `data-label`) — la règle globale `main table` écrasait les
  colonnes 4 et 5 dès 1024 px ; recette 320-1600 FR et EN OK ; barre du dossier à huit onglets contrôlée.
- **Contre-expertise de la page** `PRO-20261101-063929` : option B (publier après corrections) acceptée ; P0 (président ≠
  chaîne exécutive ; directive retour sous réserve des exceptions ; procédure législative ≠ vote positif), P1 (juge
  indépendant ; nuances IPP et RSA reprises **dans les termes du livre** ; climat ; titre « Dette ») appliqués FR et EN ;
  P1.6 rejeté (formule de l'école = thèse du livre).
- **Contrôles** : `check-all --ci` 0 ; build 0 ; liens 0 critique ; dates 73/73 ; rendu sans écart ; instantanés de
  relecture FR et EN. `static/llms.txt` : sans changement (il ne liste pas les pages du dossier une à une).
- **Ouvert** : accord de l'auteur et push ; liens directs vers les textes cités (P3, reporté).

### 2026-11-01 — Générations futures : cause des pays absents du cumul UE ; « 1er » dans les douze shortcodes `*-val`

- **Robot `dette-monde.yml` relancé à la main** (run 41260835486) : `dette_generations` passe, première fois depuis le
  20/10 (option C du 31/10) ; `dette_monde`, `dette_dynamique`, `dette_baisse` échouent toujours (motifs propres).
- **Danemark** : présent au tableau le 18/10, absent depuis la mise à jour Eurostat du 21/10 (`gov_10a_main` ne donne
  plus B9 ni B8N pour 2024-2025, sans indicateur ; son investissement et sa notification y sont). Le générateur relève
  les postes absents par pays et année (`POSTES_REQUIS`) et écrit la cause de chaque absence (jeton `cp_absents_note`,
  FR et EN : postes manquants, sinon année écartée par un recoupement, sinon données manquantes ; `conservation.cp_absents`
  dans le jeu). Branches essayées sur cas fabriqués. Garde « retenus + absents = pays » écrite puis retirée : tautologique.
- **`*-val` : « 1 novembre » → « 1er »** (bandeau « Données mises à jour le ») : les douze shortcodes formataient la date
  eux-mêmes, hors de `date-affichee.html` ; onze passent par l'organe (format `2 January 2006`, localisé par Hugo).
  Témoin : build avant/après, un seul fichier différent, une seule ligne (« 1 novembre » → « 1er novembre ») ; anglais
  identique. `dtc-val.html`, non versionné (autre chantier), garde l'ancien code : à aligner quand il entre au dépôt.
- **Contrôles** : `check-all --ci` 0 ; build 0 ; `--hors-ligne --check` 772 gardes de texte ; relecture phrase à phrase
  FR et EN des phrases nouvelles de l'instantané (dont l'ajout du 18/10, jamais attesté) ; une retouche (« n'y figure
  pas » → « ne figure pas dans ce tableau ») ; instantanés refaits.

### 2026-11-01 — « Comment l'écriture… » : contre-expertise de la page construite, corrections ; date « 1er » sur tout le site

Contre-expertise PRO-20261101-010247 (arbitrage `D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20261101-010247_arbitrage.md`,
option B). La page promettait quatre correspondances « presque terme à terme » : le tableau compte désormais six lignes et
trois colonnes (deux rapprochements directs, un partiel, un problème voisin, la traçabilité **à rebours** de 275b-c, la
pluralité sans équivalent direct ; « ce qui change avec l'IA »). Travaux antérieurs vérifiés et cités (Loos et Radicke
2024, *AI and Ethics* ; Calderón et Herrera 2025, *HSSC*). Plan réordonné (*Phèdre* → IA → vérification historique →
grille et séance de classe) ; chapô sur le paradoxe de la réponse juste ; causalités scolaire et individuelle corrigées ;
Parry, listes lexicales, Vaï. Ancres publiées conservées et **figées en dur** (14). `ressource.refonte: "2026-11-01"`.
- **Défaut de gabarit, tout le site** : `:date_long` rendait « 1 novembre 2026 » (visible les seuls premiers du mois :
  ligne « Page mise à jour le », révisions, listes d'AWP et de publications, accueil). Organe unique
  `partials/date-affichee.html`, adopté par 17 appels dans 12 gabarits (dont la logique en ligne de `pouvoirs-president.html`, retirée).
  Témoin : build avant/après, dates françaises — seuls changent « 1 février », « 1 mars » → « 1er » et la date de la page ;
  dates anglaises inchangées. Aucun contrôle permanent ajouté (R2 : correction, pas dispositif).
- **Contrôles** : `check-all --ci` 0 ; build 0 ; `audit-liens-build` 0 ; `check-rendu-ressources` 0 ; `check-dates-build`
  0 ; recette 320-1600 FR et EN OK ; `check_langue.py` FR 4 et EN 20 signalements, faux positifs ; relecture phrase à
  phrase FR et EN du texte servi (huit retouches FR, dix EN) ; instantanés refaits (167 et 163 phrases) ; `check-relecture` 0 (forme de la CI) ; `--strict` sort 2 pour dix autres pages, déjà signalées le 31/10, aucune n'est celle-ci.
- **Non fait** : panel après (à la demande de l'auteur). `static/llms.txt` : sans changement (lien seul).

### 2026-10-31 — Refonte de « Comment l'écriture a-t-elle transformé la pensée ? »

Test d'apport du 30/10 échoué pour les professeurs de philosophie, puis contre-expertise PRO-20261031-170244 (arbitrage :
`D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20261031-170244_arbitrage.md`, « réécrire, pas corriger »). Fiche de
conception `docs/conception/comment-lecriture-a-transforme-la-pensee.md` écrite avant le texte ; `ressource.refonte:
"2026-10-31"`, FR et EN.
- **Retiré** : les trois « régularités » (contredites par les premiers imprimés et l'origine du Web, ou non démontrées) ;
  « logique formelle » et « l'esprit critique est un enfant de l'écrit » ; « les erreurs de copie cessent de
  s'accumuler », « par milliers », « la science moderne devient possible », l'imprimé qui « crée » l'opinion publique ;
  la pensée orale « sans possibilité de revenir en arrière ».
- **Corrigé** : les deux objections du *Phèdre* (Thamous 275a, Socrate 275d-e ; la page publiée prêtait à Thamous le
  silence de l'écrit) ; Parry avec Lord ; date de l'écriture alignée sur le livre ; antériorités d'Asie (*Sūtra du
  Diamant* 868, *Jikji* 1377).
- **Apport nouveau** : les quatre premiers des six critères de Du et Yuan (Cambridge, *AI & Society*, 2026, CC BY, lu ;
  pièce `D:\PRO\06_PROMOTION\RECHERCHE_ECRITURE_PENSEE_2026-10-31\_PIECES_RECUES\`) lus avec le *Phèdre* — rapprochement
  donné comme lecture de l'auteur, les auteurs ne citant pas Platon (texte relu) ; grille de cinq questions ; bloc
  « Confrontation à la recherche » (Goody et Watt / Scribner et Cole / Street ; Eisenstein / Johns ; Derrida, Stiegler).
- **Ancres** : les sept ancres publiées de chaque langue conservées (vérifiées dans le build).
- **Contrôles** : `check-all --ci` 0 ; build 0 ; `audit-liens-build` 0 ; `check-rendu-ressources` 0 ;
  `check-dates-build` 0 ; recette 320-1600 FR et EN OK ; `check_langue.py` FR 11 et EN 25 signalements, tous faux
  positifs (grec *pharmakon*, cellules de tableau collées à l'extraction, orthographe britannique) ; relecture phrase à
  phrase FR et EN (neuf défauts corrigés, dont une attribution fausse à Du et Yuan) ; instantanés `docs/relectures/`.
- **Non fait** : panel après, contre-expertise de la page construite. `static/llms.txt` : sans changement (lien seul).

### 2026-10-31 — Générations futures : patrimoine lu chez Eurostat (dernier millésime), témoins à trois statuts, registre des contrôles

Contre-expertise PRO-20261031-054411 (option C renforcée). La Banque de France révise chaque octobre les trois dernières
années de ses comptes financiers ; Eurostat a repris la révision d'octobre 2026, le tableau 8.204 de l'Insee (juillet)
pas encore. Réconciliation par instrument : la révision porte sur les actions détenues par les APU (F5 : −34,8, −16,2,
+58,5 Md€ en 2023-2025), pas sur la dette. Patrimoine désormais lu chez Eurostat (`nama_10_nfa_bs`, `nasa_10_f_bs`
consolidé) ; témoin bloquant annuel = 4e trimestre ; Insee 8.204 en témoin de millésime à trois statuts (conforme,
décalage documenté si fenêtre de révision + années antérieures concordantes + publication plus ancienne, sinon anomalie
et arrêt ; deux témoins positifs vus mordre). Même régime pour la détention BCE / Eurostat `gov_10dd_ggd` (BCE révisée
après le 18/10 sur 2023-2024). Le 17/10, `nasa_10_f_bs` avait été écartée à tort (elle portait déjà ce millésime).
Passage en ligne : patrimoine net 2025 25,0 → 27,1 % du PIB, +10,2 points de 2016 à 2025 (8,1), 54 comparaisons en
hausse sur 231 (55) ; 18 % inchangé. `static/dette_generations_controles.csv` (4 400 comparaisons, 5 décalages
documentés) publié, lié depuis la méthode, ajouté au `git add` de `dette-monde.yml`. `journal:` FR et EN. `gen-val` :
clé présente et vide acceptée (`isset`), clé absente toujours en échec (témoin) ; point ouvert : 24 autres `*-val` ont
le même test `if not $v` (échec bruyant, non silencieux). Contrôles : `check-all --ci` 0, build 0, rendu 0, dates 0,
liens 0 critique, 770 gardes de texte.

### 2026-10-31 — Générations futures : description du jeu corrigée avant dépôt Zenodo (contre-expertise PRO-20261031-044255)

Bloc `dataset:` FR et EN de `/dette-publique-generations-futures/` réécrit (nom, description, sources) avant la
publication du jeu sur Zenodo (brouillon 23827842) : couverture du tableau européen des non-résidents dite par un
jeton calculé, `nr_ue_couverture` (25 pays, 2025 pour 23, Irlande et Malte en 2018 ; la page, qui ne cite que IT, SE,
AT et BE à l'année de la France, n'était pas touchée) ; statut des quatre jeux du S2 (`base_precedente` = valeur
centrale de l'édition 2024 reprise dans l'annexe du DSM 2025) ; calculs de l'auteur distingués des statistiques des
producteurs ; « Ratios contrôlés contre ceux que publie Eurostat » retiré (les écarts ne sont pas dans le jeu) ; sources
+ `gov_10dd_edpt1` (PIB), `gov_10dd_ggd` (recoupement), AFT (dernier trimestre). Générateur : mode `--hors-ligne`
réparé (il comparait à l'égalité exacte un jeu écrit normalisé depuis le 19/10 ; témoin : S2 altéré de 0,001 refusé).
Jeu réécrit hors ligne : CSV identique, deux clés d'affichage ajoutées. `dates-affichage.py --ecrire` (fond).
Contrôles : `check-all --ci` 0, build 0, rendu 0, dates 0, liens 0 critique. Point ouvert : la valeur AFT (usage non
commercial selon ses mentions légales) reste, Webstat ne publiant pas encore le 1er trimestre 2026.

### 2026-10-31 — Pages de *Premier coup* (140) et de l'*Odyssée* (682, deux index) : site et Wikidata

Écart trouvé en vérifiant l'effet des fiches KDP du 31/10 sur le site : deux nombres de pages périmés depuis les
révisions de septembre. *Premier coup* : 138 → **140** (édition révisée du 26/09, PDF de 140 pages). *Odyssée* : 696 →
**682** (édition corrigée du 28/09, même ISBN, PDF de 682 pages) et « un index » → « deux index (des noms et des
notions) ». Corrigé dans `data/works.yaml` (pages, commentaire de date), les deux fiches livres (`pages`, FAQ, corps ;
`lastmod` 31/10), la page Livres FR et EN, « Comment l'écriture a transformé la pensée » FR et EN (`lastmod` 31/10),
« Offrir un livre de culture générale », les commentaires d'exemple de `/a-propos/` et `auteur-wall.html`, et
`static/llms.txt`. Les entrées de changelog de `works.yaml` (v1_6, v1_12) gardent la valeur de leur date.
Contrôles : `check-fiches-registre` 0, `check-all --ci` 0, build 0, `audit-liens-build` 0 critique, `check-dates-build`
0 ; HTML construit relu : `numberOfPages` 140 et 682, plus aucun « 138 p. » ni « 696 p. » dans le site construit.
Wikidata porte encore 138 (Q141072263) et 696 (Q138911733), relus par l'API le 31/10 : lot pour Laura dans
`Wikidata/Import_Wikidata_Laura_2026-10-31_Pages_PremierCoup_Odyssee/` (à exécuter, puis readback).

### 2026-10-30 — Spirale de la boucle : quatre lectures, deux échelles, accueil et définition ; AWP-02 v1.1

Trois contre-expertises arbitrées (pièces archivées avec SHA-256 et arbitrages 30, 32 et 35 dans
`D:\PRO\WORKING PAPERS\AWP-07\REVISION_V2\`) ; chaque lot EN LIGNE, déploiement vert, version servie attestée FR et EN.
- **Quatre lectures** (`f15f1c9`) : boutons Rome, Dette publique, Environnement, Numérique sur `/boucle-anthropique/`
  (`data/boucle_exemples.yaml`, `static/js/boucle-exemples.js`, 16 SVG du générateur `spirale.py`). Les tirets gardent
  le sens du schéma (transition conditionnelle) ; le niveau de preuve est codé à part (documenté / « ? » / non évalué) ;
  aucun tour passé dessiné sans preuve ; énergie en second brin actif. Page AWP-03 (FR, EN, corps et FAQ) : l'asymétrie
  sociale présentée comme hypothèse, conformément à AWP-09.
- **Option E** (`9016046`) : la vue d'ensemble est un modèle conditionnel, E5 dessine ses trois sorties ; bouton Dette,
  encart « Sur la durée, et de près » calculé depuis `data/dette_dynamique.json` (`partials/figures/boucle-dette-echelles.html`,
  gardes de prose vues mordre par mutation du jeu) ; `date_suit: [dette_dynamique]` déclaré.
- **Présence de la spirale** (`b9441fa`) : accueil, double lemniscate retirée (partial, styles, deux SVG) et prolongement
  des trois axes vers la boucle (vignette statique) ; `/quest-ce-que-lanthropie/`, spirale juste après les trois axes,
  clé des cinq états au conditionnel, accès aux cas, sans boutons ; tours pâles = itérations possibles figurées
  schématiquement.
- **AWP-02 v1.1** (`9603027`, `8fbe666`, `d289459`) : publiée sur Zenodo, FR 10.5281/zenodo.23807981, EN 23807982
  (numérotation des configurations alignée sur le tableau 1 et le plan) ; fiches, `data/works.yaml`, paire de
  `zenodo_audit_complet.py` (0 bloquant sur 19 records) ; Wikidata Q139771990, deux liens Zenodo v1.1 (lot de Laura,
  readback API, `check-wikidata-registre.py` 23 ↔ 23).
- Vérifié à chaque lot : build `$?` = 0 ; `check-all --ci` 0 ; `audit-liens-build.py` 0 critique ; boutons 2 pages ×
  4 largeurs × 5 boutons, 0 défaut ; balayage 8 pages × 4 largeurs (320 à 1280 px), 0 défaut.
- **Décision de l'auteur** : pas de mesure des clics sur les boutons ; la circulation se lit dans GoatCounter, bilan au
  30/12/2026.
- **Ouvert** : AWP-07 v2, reprise de P6 prête et non appliquée, en attente du retour de Jessop
  (`REVISION_V2/33_REVISION_P6_EN_ATTENTE_RETOUR_JESSOP.md`) ; la page `/awp/awp-07/` (« deux corollaires ») ne change
  qu'au dépôt de la v2 ; test de compréhension auprès de lecteurs réels (décision de l'auteur).

### 2026-10-29 — Figure de la boucle en spirale (AWP-07 v2), FR et EN, téléphone

- `8e96454`, `76381ef`, `9f718f4` : la spirale (générateur `WORKING PAPERS/AWP-07/REVISION_V2/21_MAQUETTE_SITE/spirale.py`)
  remplace la lemniscate sur `/boucle-anthropique/` (forme complète) et `/quest-ce-que-lanthropie/` (forme courte) ;
  anciens SVG retirés ; légende sans redite.

### 2026-10-28 — Audit GEO des ressources : maillage de la notion anglaise, index datés et balisés

Audit des 68 pages reliées depuis `/ressources/` et `/en/resources/` (HTML servi, sitemaps, inspection Search Console
URL par URL, 90 jours de performances, export Bing AI Performance). Technique servie sans défaut (canonical, hreflang
réciproques, sitemap et dateModified concordants, robots et serveur ouverts aux robots d'IA, essai réel) ; 59 URL sur 69
indexées par Google, dont aucune des notions FR `communs-negatifs`, `chercheur-independant`, `effet-rebond`, ni l'index
FR (« détectée, non indexée »). 77 % des impressions des ressources (42 418 sur 55 436) vont à `/en/quest-ce-que-lanthropie/`.
- **Maillage** : la notion anglaise, page la plus vue du site, ne renvoyait pas à `/en/negative-commons/`,
  `/en/technological-debt/` ni `/en/rebound-effect/` (cette dernière non indexée) ; phrase périmée « Three pages extend
  the framework in English » remplacée par l'énumération du français. FR : virgule manquante ; « ?. » retirés (le point
  d'interrogation d'un titre final tient lieu de point), défaut vu par `check-rendu-ressources.py`.
- **Index** : `date: 2026-09-28` (commit c664bc2) ; date de mise à jour = la plus récente des ressources listées
  (`page-date.html`) ; ligne visible, `lastmod` et balisage `CollectionPage` + `ItemList`
  (`partials/schema-ressources-index.html`, même sélection que l'index). Témoin : URL du balisage = liens affichés, FR et EN.
- Vérifié : build `$?` = 0 ; `check-dates-build.py` 71/71 (2 défauts avant la ligne visible : vu mordre) ;
  `audit-liens-build.py` 0 critique ; `check-all --reseau` sans échec (Wikidata 503, non conclu).
- **Ouvert, geste de l'auteur** : demander l'indexation dans Search Console des 9 URL ignorées.

### 2026-11-03 — canal d'alerte des mises à jour automatiques rendu lisible

- **Constat.** Trente tickets ouverts : quatre « échec dette-monde » datés, jamais fermés, et vingt-cinq « Relecture
  ciblée » qui ne se fermaient jamais. La panne du dossier dette, signalée, n'a pas été lue pendant douze jours.
- **Organe commun** `.github/workflows/ticket-flux.yml`, appelé par dette-insee, dette-monde, dette-collectivites et
  maj-sources : un ticket au titre fixe par flux, commenté à chaque échec, **fermé au premier passage réussi** (anciens
  tickets datés compris). `hugo.yml` ferme l'issue de relecture d'une page dont l'instantané est à jour.
- **Preuve en conditions réelles** : dette-monde relancé le 03/11 (run 41541891108), succès de bout en bout.
- **File de relecture vidée** : 27 phrases sur 21 pages relues, instantanés refaits (pas les 30 autres pages : leur date
  de relecture n'est pas avancée sans relecture).
- **Décroissance** : ligne cron « WEO d'octobre » de dette-monde retirée, condition de mort remplie.
- Fermer à la main les tickets #27-#33 a été refusé par le mode automatique (écriture externe) : le premier passage réussi
  de chaque flux après le push les fermera.

### 2026-11-02 — volets 4 et 5 du dossier dette sur l'édition Eurostat du 21/10/2026

- **Volet 4** (`/dette-publique-comparaison-internationale/`). Eurostat ne publie plus les recettes 2024-2025 du
  Danemark : le générateur l'écartait en bloc et attendait. Il reste désormais là où ses données existent (tableau avec
  « — », barres de dette, taux implicite, refinancement, rang des intérêts rapportés au PIB) et sort du seul nuage
  intérêts/recettes, ce que la page dit. Titres et textes alternatifs sans « 27 » faux ; replis d'étiquette ajoutés.
- **Volet 5** (`/dette-publique-peut-elle-baisser/`). Branche `attente/volet5-eurostat-oct2026` intégrée ; aucun pays
  écarté par le contrôle, Finlande revenue (France deuxième croissance la plus faible), exception irlandaise sur cinq ans.
- **Contrôle** : `check-rendu-ressources.py` gagne le motif « entité affichée » (« &nbsp; » en toutes lettres, vu deux
  fois le 2/11 dans des jetons de générateur), témoin 9/9.
- Commit `3f00d21` ; les cinq volets et les formules du débat sont sur la même édition (21/10/2026).

### 2026-11-02 — volet 1 du dossier dette débloqué (édition Eurostat du 21/10/2026)

- **Cause.** `update_dette_dynamique.py` refusait l'édition du 21/10/2026 depuis sa parution : en 2025, le taux implicite
  (1,99 %) repasse légèrement au-dessus de la croissance nominale (1,90 %). La phrase « la croissance l'emporte chaque
  année depuis 2017, sauf en 2020 » était devenue fausse ; la garde a bloqué à bon droit, sans signal sur le site.
- **Correctif** (commit `85686d8`). Phrase réécrite (« jusqu'en 2024 », 2025 dit) ; bascule hors années voisines de zéro ;
  garde resserrée et vue mordre ; notification et dates d'édition en jetons ; phrase INSEE selon l'écart ; journal du
  2/11 sur la page. Page des formules : valeur du printemps figée pour le verdict Mélenchon.
- **En attente.** Volet 5 (`/dette-publique-peut-elle-baisser/`) : prose rendue robuste sur la branche locale
  `attente/volet5-eurostat-oct2026` (pays écartés, rang de la croissance, Finlande, Irlande) ; ne peut écrire tant que le
  volet 4 (`update_dette_monde.py`) attend les données 2025 du Danemark (contrôle croisé de la variation 2025).

### 2026-11-02 — page « Que valent les formules du débat sur la dette ? » (prolongement du dossier dette)

- **Page** `/formules-du-debat-sur-la-dette/` · `/en/public-debt-debate-claims/`, prolongement du dossier dette
  (`dossier_dette: prolongement`). Onze formules chiffrées de la séance de l'Assemblée du 8 septembre 2025, confrontées
  aux données disponibles ce jour-là, en trois niveaux (mesurer, expliquer, conclure), ouverture sur « intérêts contre
  éducation » ; inventaire de 387 énoncés codé deux fois et arbitré ; le livre passé aux mêmes tests (13 affirmations).
- **Section « Hors de l'hémicycle »** (`#hors-hemicycle`) : textes d'engagement 2026 des 37 candidats déclarés à la
  présidentielle de 2027 (33 avec texte, 368 documents, 352 énoncés, 71 testables), registres de la contrainte et 19
  énoncés testés à la date de leur texte ; vivier des 71 testables dans les données.
- **Générateur** `scripts/update_dette_formules.py` (77 gardes, mutations vues mordre ; figures grille et Grèce, FR/EN,
  versions téléphone), `scripts/og_dette_formules.py`, shortcode `form-val`, jetons `{form.*}` ; extraits figés et
  empreintes dans `scripts/sources_dette_formules/` (dont plafonds de juillet 2025 et 2026, recettes Eurostat du
  21/10/2026, corpus des candidats écrit par le dossier de recherche). Mise à jour à la main (séance close ; corpus
  daté du 2/11/2026).
- **Contre-expertises** : phase A (PRO-20261101-192956), trois entrantes du 02/11, page (PRO-20261102-044049), section
  hors hémicycle (PRO-20261102-080036) — toutes arbitrées.
- **Contrôles** : `check-all --ci` 0, build 0, liens, dates, rendu, typographie conformes ; recette OK 320-1600 FR/EN ;
  relecture phrase à phrase et instantanés.
- **Ouvert** : `update_dette_dynamique.py --check` refuse l'édition Eurostat du 21/10/2026 (garde de « Ce qu'il faut
  retenir » de `/pourquoi-la-dette-publique-augmente/`) ; jeu `dette_dynamique` au relevé du 18/10. Phrase à réécrire.

### 2026-10-27 — G4 : page « Data centers : les gigawatts réservés annoncent-ils la consommation ? »

Graphe G4 de l'arbitrage PRO-20261026-033434 (accepté avec modification, en file), lancé sur demande de l'auteur. Sa
condition est remplie : les chiffres viennent de trois publications de RTE, lues et datées (Bilan prévisionnel 2025-2035,
décembre 2025 ; Bilan électrique 2025, février 2026 ; page « Les data centers en chiffres clés », 1er juin 2026).
- **Page** `/data-centers-puissance-reservee/` · `/en/data-centres-reserved-capacity/`, bloc « guides ». Deux panneaux,
  les GW réservés et les TWh consommés ou projetés, sans aucun rapport calculé entre les deux.
- **Constats.** Les réservations des data centers ont plus que triplé : environ 5 GW fin 2024, 14 GW en novembre 2025,
  près de 18 GW en mai 2026. Sur les 14 GW de novembre 2025, 7,6 visent une mise en service à partir de 2030 et environ
  0,9 GW a été abandonné depuis 2023. La consommation mesurée sur le réseau de transport est de 0,8 TWh en 2024 et de
  près de 1 TWh en 2025. Les trajectoires de RTE vont de 10 à 15 TWh en 2030.
- **Générateur** `scripts/update_data_centers.py`.
  - Chaque valeur est lue par script dans la phrase qui la porte, une seule occurrence étant exigée.
  - La répartition par statut est mesurée sur la géométrie de la figure 2.3. Le témoin, ce sont les trois totaux écrits
    par RTE, retrouvés : 13,9 / 9,5 / 6,5 GW.
  - Les trajectoires sont mesurées sur la figure 2.10. Le témoin, ce sont les étiquettes et les valeurs de 2035 écrites.
  - 14 gardes et 13 mutations, chacune vue mordre. Rien n'est réécrit à sortie identique.
- **Défaut trouvé et rendu impossible.** La première expression lisait le taux d'utilisation d'un autre secteur (60 %
  au lieu de 20 %), sans erreur.
- **Écart dit sur la page.** La page web de RTE attribue au Bilan prévisionnel 15 à 20 TWh en 2030 et 23 à 28 TWh en
  2035 ; le PDF donne 15 et 32 TWh. La garde tombera si RTE aligne ses deux publications.
- **Organes.**
  - shortcode `dtc-val` et jetons `{dtc.*}` (`desc-figures.html`) ;
  - carte et vignette (`og_data_centers.py`) ;
  - workflow `dette-monde.yml` (`pymupdf` épinglé ; un arrêt avertit sans bloquer les autres jeux) ;
  - `llms.txt` ;
  - renvoi sans chiffre depuis `/dette-technologique/` (FR, EN).
- **Contrôles.**
  - `check-all --ci` à 0, build 0, `audit-liens-build` 0, rendu et dates conformes ;
  - recette 12/12 ;
  - LanguageTool FR et EN : faux positifs ;
  - relecture phrase à phrase faite, avec quatre corrections (fiche, « Étapes ») ;
  - instantanés de relecture FR et EN.
- **Ouvert.** Contre-expertise de la page et test de compréhension : à décider par l'auteur. Le commit et la mise en
  ligne attendent sa demande.

### 2026-10-26 (suite 7) — G2 : contre-expertise arbitrée et appliquée

Réponse reçue hors navette (`Ressources++-02.txt`, SHA-256 `c1b8e19b…3362`, archivée avant lecture), arbitrage
`D:\PRO\.claude\external-audits\ARBITRATIONS\G2-DECOUPLAGE-20261026_arbitrage.md`, chaque affirmation vérifiée à la
source.
- **Témoin corrigé.** Il n'était pas l'Energy Institute : c'était la série en substitution d'Our World in Data, qui mêle
  l'EI et l'EIA. L'EI est passé au contenu physique en 2025 (Statistical Review 2025, p. 69 ; total mondial 2024 :
  592,22 EJ). Le témoin est désormais le nouveau jeu `owid_energy` (`total_energy_twh`, EI édition 2026), sous garde de
  provenance contre la valeur publiée, transcrite et déclarée.
- **Convention de l'EIA mesurée pour l'éolien** (3 412 chaque année). Le solaire ne l'est pas : 3 443 en 2024, beaucoup
  plus avant ; la page le dit.
- **Variantes ajoutées.** PIB aux taux de change de marché (l'ordre PIB par habitant > population tient dans les cinq
  fenêtres ; l'« idée-force » intensité > population ne tient pas, elle est donc rejetée) ; UE 2005-2024 chez trois
  producteurs (−22,7, −21,7, −20,3 %).
- **Vocabulaire et formulations.** « Revenu par habitant » devient « PIB par habitant » ; formulations comptables ;
  Brockway et al. resserré ; journal de révision.
- **Contrôles.** 16 gardes, 16 mutations vues mordre ; `check-all --ci` à 0 ; build 0 ; audit des liens 0 ; dates
  concordantes ; recette 12/12. La recette a mordu sur `#revisions` sous l'en-tête collant à 390 px : `scroll-margin-top`
  a été ajouté à `.revisions` (`_page-common.scss`), ce qui vaut pour toute page à journal.
- **Point ouvert.** Antécédents de méthode (Kaya au GIEC, AIE) à lire avant d'être cités.

### 2026-10-26 (suite 6) — Page de données « L'économie mondiale se découple-t-elle de l'énergie ? » (G2)

`scripts/update_decouplage.py` : EIA (fichier groupé INTL.zip, sans clé ; l'Energy Institute refuse les scripts, canal
changé), décomposition LMDI de la consommation d'énergie en population, revenu par habitant et intensité, monde et UE ;
témoin Energy Institute (édition 2025, dépôt owid/energy-data) et Banque mondiale ; convention de l'EIA mesurée chaque
année (hydro 3 412 Btu/kWh, nucléaire à la chaleur), prix constants vérifiés ; 12 gardes, 10 mutations vues mordre.
`og_decouplage.py`, shortcode `dc-val`, jetons `{dc.*}`, pages FR et EN (non publiées), renvoi depuis `/effet-rebond/`,
workflow `dette-monde.yml`, `llms.txt`. Test de compréhension simulé (trois lecteurs) : aucun contresens, sept
corrections (arrondis, deux pourcentages voisins, encadré chiffré, fenêtres, convention sur toute la série, année
d'arrivée de l'UE, édition du témoin). En chemin : FAQ de la page des déchets passée à la formule de méthode exacte ;
fiches D0 et registre des ressources de G1 et G3, oubliés à leur publication, écrits. Build 0, check-all 0, liens 0,
recette 12/12.

### 2026-10-26 (suite 5) — Page de données « Déchets radioactifs : le volume dit-il le problème ? » (G3) ; test de compréhension simulé ; contre-expertise PRO-20261026-045248 envoyable

`scripts/update_dechets_radioactifs.py` (Inventaire national de l'Andra, fichiers data.gouv fin 2013 à fin 2024 ; 11
gardes vues mordre, dont une qui a mordu sur la donnée réelle : 2014 = 84,7 %, « neuf dixièmes » devenu « quatre
cinquièmes » ; témoin des Essentiels 2026 retrouvé à l'arrondi ; filières transcrites et déclarées ; rien téléchargé si
le catalogue n'a pas changé), `og_dechets_radioactifs.py`, shortcode `dr-val`, pages FR et EN (non publiées), renvoi
depuis `/communs-negatifs/`, workflow `dette-monde.yml`, `llms.txt`. Corrigés en chemin : composant `appel-livre` pour un
livre à édition anglaise (devise, Amazon.com, sans « French edition ») ; PNG rendus en mémoire avant toute écriture dans
les deux nouveaux générateurs (point ouvert : les autres générateurs écrivent encore les données avant les figures) ;
affirmation fausse « l'absence de stockage suit la radioactivité » (FA-VL la dément) remplacée par la durée de vie. Test
de compréhension simulé (six lecteurs, deux pages) consigné dans les fiches : aucun contresens sur la page « dépense
imprévue » ; deux sur la page des déchets, corrigés, contre-épreuve partielle. Paquet de contre-expertise des deux pages
enregistré (PRO-20261026-045248). Build 0, check-all 0, liens 0, dates 65/65, recette 12/12.

Contre-expertise PRO-20261026-045248 reçue et arbitrée (`D:\PRO\.claude\external-audits\ARBITRATIONS\`, copie dans
`06_PROMOTION\GRAPHES_NOTIONS_2026-10-26\`). Corrigés : statut de Cigéo, périmé (enquête close le 16/07/2026, avis
favorable en août, autorisation non délivrée) ; figure et comparaison des déchets au même millésime (fin 2021) ;
« hiérarchies très différentes » ; durée de vie, une contrainte parmi d'autres ; hors bilan non interprété ; page
« dépense imprévue » : écart en points, association qualifiée, unité « personnes », garde `peu_fiables`. Recette 12/12
sur les deux pages FR et EN, LanguageTool, instantanés refaits. Ouverts : définition Eurostat du montant (non
vérifiée), test par de vrais lecteurs.

Seconde réponse de PRO-20261026-045248 arbitrée (même fichier d'arbitrage). Vérifiés à la source : règle d'Eurostat
(HS060, guide 2025, p. 154 : 1/12 du seuil, n−2, arrondi à 5 %) et montant français (1 000 €, Insee). Apport : 1 000 € est
17 % sous le douzième du seuil de 2023 (1 209 €, `ilc_li01`) ; la page le dit, montant au premier paragraphe, seuil lu par
le générateur, gardes `montant` et `enquete` vues mordre. FAQ : phrase de méthode corrigée. Déchets : préfecture en
source de Cigéo, phrase du hors bilan précisée, piste Malvési (écart du fichier ouvert depuis fin 2023) dans la fiche.

### 2026-10-26 (suite 4) — Page de données « Qui peut faire face à une dépense imprévue ? » ; champ « pouvoir discriminant » ; EN LIGNE (`b7ff575`, déploiement vert, version servie attestée FR et EN : titre, chiffres, figure, CSV, carte de partage, renvoi depuis la notion)

Contre-expertise PRO-20261026-033434 (graphes pour les notions) arbitrée : S2 (pages de données distinctes), ordre G1,
G3, G2, G4 en file, G2b suspendu. Décisions D1 et D2 tranchées par délégation de l'auteur avec un comité de lecteurs
simulés : champ obligatoire « Pouvoir discriminant » (gabarit, règle 12 de `check-ressource-modele.py`, CLAUDE.md) ; un
test de compréhension par trois lecteurs réels sur la première page de données (recrutement : auteur). G1 construite :
`scripts/update_menages_imprevu.py` (Eurostat ilc_mdes04, 12 gardes et 1 bande vues mordre), `og_imprevu_menages.py`,
shortcode `imp-val`, jetons `{imp.*}`, pages FR et EN, renvoi depuis `/reversibilite-sociale/`, workflow
`dette-monde.yml` (hebdomadaire), `llms.txt`. Résultat : au-dessus du seuil de pauvreté, parents seuls 46,9 % contre
couples avec un enfant 18,6 % (France 2025) ; limite écrite : position dans la tranche de revenu non contrôlée.
Composant « Réutiliser » corrigé pour toutes les pages (ancres intérieures sous l'en-tête collant). Build 0, check-all 0,
liens 0, dates 63/63, périodes 0 manquante, recette 12/12, instantanés de relecture écrits.

### 2026-10-26 (suite 3) — Pages du cadre : encadrés et schémas structurants (glossaire, quatre notions) ; EN LIGNE (`6440782`, déploiement vert, version servie attestée sur les 10 pages FR et EN : encadré, schéma et comparaison sur chaque notion, carte en tête du glossaire)

Demande de l'auteur : « améliorer le style de présentation en rajoutant encadrés et éventuellement graphes
structurants ». Un organe commun (`assets/scss/_notions-figures.scss`, shortcodes `notion-fiche`, `notion-schema`,
`notion-comparaison`, `glossaire-carte`), contenu dans le front matter de chaque page (FR, EN), repris de la page
sans fait nouveau : encadré « La notion en bref » (protocole `notion` visible), schéma du mécanisme, frontière avec
les notions voisines ; carte du vocabulaire en tête du glossaire (ancres vérifiées au build, témoin vu mordre).
Fiches de conception écrites (`docs/conception/`), pages non déclarées refondues (panel, gate, relecture entière
et contre-expertise non faites). Build 0, check-all 0, liens 0, dates 61/61, recette 10 pages × 4 largeurs sans
débordement, LanguageTool FR et EN (faux positifs seulement).

### 2026-10-26 (suite 2) — Registre relu contre l'édition anglaise (644 p.) ; règles du corpus appliquées ; EN LIGNE (`fe3530b`, déploiement vert, version servie attestée FR et EN : 168 paginations, périodes du livre, titre « Brain flux », ancre figée `firestealing-lightning-lighting-the-world`, Érasme « l’un des outils », femmes mariées, aucun guillemet français en anglais ; fiche du livre : âges 1905 → 2024 et « Pour aller plus loin »)

Mandat de l'auteur : relire l'anglais contre le livre de 644 p. et vérifier les règles de design. 51 titres anglais
alignés sur le livre (ancres figées, `ancre`), 20 corrections EN et 14 reportées sur le FR, guillemets des deux langues ;
20 jalons remis dans l'âge de leur chapitre (le site affectait par des bornes de dates qui ne sont pas celles du livre),
périodes recalculées, FAQ et fiche du livre corrigées ; pagination de chaque entrée (protocole `corpus`) ; marge de
défilement des entrées ; fiche de conception (après coup, page non refondue) et règle 12 étendue à toute fiche déclarée
(témoin vu mordre). Build 0, check-all 0, liens 0, dates 61/61, recette 8/8. Trace :
`D:\PRO\06_PROMOTION\ARCHITECTURE_RESSOURCES_2026-10-25\FIDELITE_REGISTRE\EDITION_ANGLAISE\`. Ouvert : guillemets
français dans 25 autres pages anglaises (surtout les promesses : citations de textes français, à trancher page par page).

### 2026-10-26 (suite) — Registre complet (168/168) et réaligné sur l'édition corrigée ; recette 320-1280 px ; EN LIGNE (`c4e3740`, déploiement vert, version servie attestée FR et EN : « Les 168 jalons du livre » / « All 168 milestones of the book », Gutenberg, Rubicon qui ouvre la guerre civile, Templiers « et pas seulement le métal », nom court du livre dans la ligne d’appartenance)

Mandat de l'auteur (« compléter ce qu'il faut compléter, tu as le livre comme référence »). Trois jalons rédigés sur
leur chapitre (Olmèques, *Odyssée*, Gutenberg), FR et EN ; compteur « Les 168 jalons du livre » (comparaison en `int` :
Hugo lit un nombre JSON comme un flottant, `eq 168 168.0` est faux). Les 165 autres entrées confrontées chapitre par
chapitre : 43 signalements, citations et nombres revérifiés dans le livre, 43 corrections sur 41 entrées appliquées, 2
lectures de l'auteur conservées. Dossier et règle : `D:\PRO\06_PROMOTION\ARCHITECTURE_RESSOURCES_2026-10-25\FIDELITE_REGISTRE\`.
Journal de la page (26/10) ; `data/dates_affichage.json` porte le 25/10 dans l'historique du Registre et du glossaire
(une entrée de journal doit tomber un jour de fond : le build l'a exigé). Recette 320/390/768/1280 sur 7 pages : aucun
débordement ; ligne d'appartenance raccourcie au nom court du livre (3-4 lignes à 320 px avant). LanguageTool : 13
signalements, tous faux. Build 0, `check-all --ci` 0, liens 0, dates 61/61.

### 2026-10-26 — architecture de l'index des ressources (arbitrage `PRO-20261025-225715`, go de l'auteur) ; EN LIGNE (`7cb1a74`, déploiement vert, version servie attestée : bloc du cadre, `#corpus` absent, ligne d’appartenance et fin de la barre sur le Registre FR et EN, 165 des 168, Templiers version B)

Trois gestes, tous par métadonnées et organes communs. (1) Barre d'onglets réservée aux blocs `dossier: true` ; les
autres pages reçoivent une ligne d'appartenance (`partials/ressource-appartenance.html`) : plus de barre « Registre /
Premier coup ». (2) Bloc `notions` devenu « L'anthropie : le cadre d'analyse de l'auteur » (ancre gardée) : définition
en encart de tête (elle garde son entrée de menu ; ligne de date visible ajoutée à son gabarit), notions, glossaire,
Registre (`appareil_de`) ; bloc « Corpus et documentation » retiré (aucun lien vers `#corpus`) ; `/premier-coup/` sort de
l'index et reste sous la fiche de son livre ; chapô de l'index réécrit FR et EN (faits d'un côté, cadre « dans un
espace distinct »). (3) `ressource.livres` déclaré sur 45 fichiers FR/EN ; la fiche de livre en tire « Ressources et
données du livre » : promesses 0 → 7, dette 1 → 8, *Odyssée* 0 → 2, *Premier coup* 0 → 2, *ANTHROPIE* 1 → 7,
*Livresque* rien (aucun prolongement réel). Champ « cadre » de l'arbitrage non créé : l'appartenance au cadre est le bloc.
Contrôles : build 0, `check-all --ci` 0, audit des liens 0, dates 61/61, rendu 0 ; `check-relecture --strict` à 10 pages
du dossier dette, **identique sur HEAD** (build séparé) : préexistant, non causé ici. Non fait : recette visuelle
320-1280 px de la ligne d'appartenance et de l'encart ; test de compréhension par lecteurs réels (décision de l'auteur).

### 2026-10-25 — `/registre-des-couts-deportes/` (FR et EN) confronté aux éditions 630 p. et 644 p.

Constats sur les PDF en ligne (signets : 168 chapitres-jalons ; FR `17f9f1b4…`, EN révision du 23/10) : le livre n'a
**pas d'épilogue « Registre »** — il résume chaque âge par un schéma et renvoie au Registre en ligne par un QR code
(p. 619 FR, p. 631 EN) ; la page le disait « épilogue » et annonçait 168 jalons en ligne pour 165 servis. Appariement
titre à titre : 165/165 retrouvés (similarité ≥ 0,87) ; absents : Olmèques (−900, p. 83), *Odyssée* (−800, p. 86),
Gutenberg (1454, p. 244). Croisement des 3 437 corrections de l'audit d'exactitude avec le texte du Registre (noms et
nombres retirés par une correction et encore présents dans l'entrée du même chapitre) : 17 signalements, un seul réel,
**Templiers** (« l'État […] s'approprie sa technologie de contrôle », démenti par la version B décidée par l'auteur le
10/10) ; entrée réécrite FR et EN. Limite : ce croisement ne voit que la classe « nom ou nombre retiré » ; la fidélité
des 165 entrées au livre corrigé n'est pas établie entrée par entrée. Périmètre dit en tête, FAQ et description
corrigées, journal posé (section « Révisions »), onglet EN « Register of Offloaded Costs » (nom canonique), `llms.txt`
et note de la fiche du livre alignés (165 des 168). Build 0, `check-all --ci` 0, `audit-liens-build` 0, dates 59/59.
Ouvert : rédiger les trois jalons absents (texte de l'auteur) ; architecture du cadre anthropique dans `/ressources/`
→ contre-expertise `PRO-20261025-225715`, **arbitrée le même soir** (`D:\PRO\.claude\external-audits\ARBITRATIONS\`) :
S3 modifié (« un dossier regroupe des questions ; un cadre, des concepts ; un livre, ses prolongements ») ; exécution
en attente du go de l'auteur. Fait dans le même geste : glossaire FR et EN, « 165 jalons sur 168 en ligne ».

### 2026-10-23 (soir) — bloc « École et lycée » élargi en « École, lycée et université » ; EN LIGNE (`c6e4b01`)

Décision de l'auteur, pour accueillir une page sur le supérieur (chantier `D:\PRO\06_PROMOTION\RECHERCHE_MALAISE_ETUDIANT_2026-10-23\` :
note reçue, neuf avis contradictoires, contre-expertise `PRO-20261023-180856` en attente d'envoi). Chapô inchangé tant
qu'aucune page du supérieur n'est en ligne. Pastille : 197 px, une ligne, à 320, 390 et 768 px. Instantanés de relecture
des trois pages du bloc refaits (seule phrase changée : l'intitulé). Version servie attestée sur `/ressources/` et les
trois pages (nouvel intitulé présent, ancien absent).

### 2026-10-23 (soir) — fiche ANTHROPIE : extrait de la préface aligné sur l'édition 630 p.

L'auteur signale que les pages des livres n'ont pas suivi les changements de texte. Contrôle systématique : toute
phrase du site (11 393 phrases, FR et EN) présente dans l'ancienne édition (PDF 622 p. / 632 p. archivés) et absente de
la nouvelle (630 p. / 644 p.). Seul écart : l'extrait « À l'aube, le bâtiment respire… » de la fiche FR (trois passages
réécrits dans n+47) ; remplacé, présent mot pour mot dans le PDF 630 p. Nombres de pages déjà justes en ligne (630 / 644).

### 2026-10-23 (après-midi, suite) — ANTHROPIE 630 p. et ANTHROPY 644 p. : nouvelles éditions en ligne (auteur)

Le commit `6b1cc4d` (FR 622 → 630, onze fichiers) attendait la mise en ligne KDP de n+47 ; l'auteur l'annonce, avec
l'édition anglaise révisée. Pages anglaises 632 → 644 : fiche du livre (description, `pages:`, FAQ, corps), six pages
« (2026, 632 p.) », `data/works.yaml` (`pages:` et résumé `en` ; commentaires historiques datés laissés tels quels),
`static/llms.txt` (FR et EN). `numberOfPages` du balisage : 630 et 644 dans le build. `check-all --ci`, liens et dates à 0.
Reste : Wikidata (Q138827344 P1104 622 → 630 ; Q140645013 P1104 632 → 644), lot QuickStatements écrit dans
`03_LIVRES/anthropie/AUDIT_EXACTITUDE/REPRISE.md`.

### 2026-10-23 (après-midi) — « Lire le détail » sur tout bloc dépliable (règle constante) ; frise de la fiche en orange

Règle constante de l'auteur : toute partie qui se déplie porte la ligne d'action. `replis-action.js` vise désormais tout
`<details>` (et non plus `.repli`), voit les blocs posés après chargement (MutationObserver), compte les éléments du
repli où qu'ils soient enveloppés (tableau à `role="table"` compris) et ignore un bloc sans contenu ; `head.html` le
charge sur toute page ; style de la ligne sorti de `.repli` ; seule exemption, la navigation (`data-repli="nav"` :
sommaire de page, menu du dossier). Contrôle bloquant `scripts/check-replis.py` (check-all), vu mordre sur deux
mutations (chargement conditionnel, exemption hors liste). Recette navigateur 1280 et 390 px : fiche de commune 34243
(deux replis construits par script), notions de `/quest-ce-que-lanthropie/` (ligne sous la phrase, notion vide sans
ligne), `/publications/` ; les 60 pages à `<details>` du build chargent le script. Frise « Où en est le texte » et son
titre en orange de la charte (`#eb6834`). `check-all --ci` à 0 ; build minifié : rendu, liens, dates à 0 ; relecture :
10 pages à phrases changées, signal identique sur HEAD (antérieur, non causé ici).

### 2026-10-23 — fiche par commune : architecture v3 (pièces 0124_Communes-11 et 0133_Communes-12)

La fiche commence par une réponse propre à la commune (écart DILICO 2027 ; sinon part de la DGF nettement au-dessus de sa
strate ; sinon exonération établie ; sinon limites), puis les principales mesures examinées, la conséquence DILICO
(calendrier en tableau sur téléphone), la situation financière (quatre indicateurs, évolution 2024-2025 repliée) et les
preuves repliées, liées aux documents officiels. Générateur : médiane de la part de la DGF, compte du témoin et documents
dans la méta, relevé daté par les données. Limite de la page corrigée (« aucun montant certain pour 2027 »). Recette
neuf communes FR et EN, témoin vu mordre ; détail : `docs/conception/budget-2027-votre-commune.md`, « Refonte de la fiche ».

### 2026-10-22 (nuit, fin) — fiche par commune de `/budget-2027-votre-commune/#fiche` (option A, pièce 2024_Communes-04)
Recherche par nom, département ou code Insee, lien direct `?insee=`. Générateur `scripts/update_budget_communes.py` (OFGL :
comptes des communes et dotations des communes, données DGCL) : `static/budget2027-communes/` (index + un fichier par
département), `static/budget_communes.{csv,json}`, `data/budget_communes.json` ; mode manuel au registre des sources
(`budget-communes`, revoir avant le 31/12/2026). La fiche donne : comptes 2024-2025 et médiane de la strate ; exonération
de la contribution progressive selon le texte déposé (outre-mer, rangs DSU et DSR cible de 2026, seuil de 5 000 €) ;
DGF notifiée 2026 et composantes ; DILICO 2025 et échéanciers (droit actuel / projet). Aucun montant 2027. Défaut trouvé
en recette et corrigé à l'échelle du site : sur téléphone, la règle « tableau en cartes » cachait l'en-tête de **tous**
les tableaux Markdown (valeurs sans colonne) → `layouts/_markup/render-table.html` pose `data-label`, `_typography.scss`
l'affiche ; `recette.py` (D:\PRO) mesure désormais les cellules illisibles et les cartes sans libellé, avec `--temoin`.
Contre-expertise PRO-20261022-215525 arbitrée (article 37 relu au texte déposé) : exonération graduée, aucun plafond
individualisé, cas de la Ville de Paris et de l'outre-mer traités ; CSV `exoneration_art37_texte_depose`.
Arbitrage final (pièce 2231_Communes-06) : DGF et dotation des communes nouvelles séparées ; annexes des arrêtés
(Légifrance, DA 0011/2025, 0008/2026, 0006/2026) versionnées dans `scripts/sources_budget_communes/` et relues par le
générateur : 91 459 montants, 0 écart à l'euro (annexe DGF : 40001-40003 omises).

### 2026-10-22 (nuit) — `/budget-2027-votre-commune/` : tableau du service financier refait (arbitrage 2005_Communes-03)

Constat de l'auteur sur capture : la 4e colonne (« Pour préparer le budget 2027 ») écrasée, mots à la verticale. Mesuré :
0 px de large à 1024, 1280 et 1600 px, et débordement à 1024. Remplacé par le shortcode `mesure-budget` (trois cases,
puis l'action sur toute la largeur, fond teinté ; cartes verticales sous 720 px), FR et EN, texte inchangé. `recette.py`
détecte désormais les colonnes écrasées (cellule < 90 px ou hauteur > 10 × largeur) et mesure aussi 1024 et 1600 px ;
témoin : l'ancien tableau mord à 1024, 1280 et 1600. Rendu relu sur captures à 390, 1024 et 1600.

### 2026-10-22 (nuit, fin) — `/budget-2027-votre-commune/` arrêtée par l'auteur (pièce 1942_Communes-02) et publiée

Deux vérifications demandées, faites : premier écran à 390 px (chapô resserré, il répond aux quatre questions) ;
cohérence des 363 courriels programmés avec les deux pages (phrase corrigée partout, empreintes approuvées, aucun STOP).
Rubrique « Pour préparer le budget 2027 » (ce que la commune fait de l'information aujourd'hui) ajoutée. L'exception du
placement du livre vaut pour cette page seulement (auteur).

### 2026-10-22 (nuit, suite) — `/budget-2027-votre-commune/` : corrections de fond et nouvelle hiérarchie (arbitrage 1924_Communes-01)

P0 relus à la source et corrigés : assiette de la contribution progressive = comptes de **2024** (antépénultième exercice,
N-3), non 2025 — erreur aussi dans la page collectivités EN (« year before last ») ; DILICO 2025 = deux tiers restants par
cinquièmes (exemple chiffré) ; délai de L. 1612-2 limité aux informations de D. 1612-1. Hiérarchie : l'essentiel en
quatre questions (FAQ structurée en tête), tableau du service financier (jetons `plf_statut_*` du registre des votes),
graphique ensuite, cinq rubriques par mesure, article 87, livre après Réutiliser (exception au point 9 du modèle,
décidée par l'auteur pour cette page). Journal des pages, `dates-affichage.py --ecrire` (fond), recette 320-1280 OK,
instantanés refaits. Non poussé : l'auteur arrête la page avant le push.

### 2026-10-22 (nuit) — Méthode des ressources CÂBLÉE : point d'entrée unique, verrou, forme « corpus »

Consigne de l'auteur : « cette méthodologie doit être câblée et systématiquement articulée lorsqu'on rajoute une page ».
Constat (exploration) : la méthode « Production des ressources » n'avait ni point d'entrée ni verrou ; le contrôle de
la fiche de conception promis par OPTIMUM-26 (l. 33) n'avait jamais été câblé. Fait : skill `ressource-site` (D:\PRO) ;
gabarit `docs/conception/_GABARIT.md` ; règle 12 de `check-ressource-modele.py` (page neuve depuis le 22/10 ou refondue
depuis le 23/10 : `ressource.conception` + fiche complète ; trois témoins vus mordre) ; type `corpus` (Registre,
Premier coup, jusque-là rangés en `usage`) ; produit `ressource` du registre `capability-watch` ; commande et brief
« votre commune » et `D:\PRO\CLAUDE.md` renvoient au skill. Fiche de `/budget-2027-votre-commune/` écrite après coup,
étapes sautées déclarées « non fait ». `recette.py` : refuse un build servi hors de son port (faux débordements vus le
jour même), ignore les ancres d'éléments masqués (alerte toujours vraie sur le panneau « Transmettre »).

### 2026-10-22 (soir) — `/budget-2027-votre-commune/` remise au modèle des ressources (remarque de l'auteur)

Constat de l'auteur : page « rattachée à rien », sans la mise en forme des ressources. Corrigé : prolongement du dossier
dette (`dossier_dette: prolongement`, panneau « Prolongements » de toutes les pages du dossier, rangée « Prolongements »
de l'index ; le bloc `communes` d'une seule page, sans barre, est retiré des deux index) ; page de données
(`donnees: [dette_collectivites]`, Dataset, carte de partage et vignette `og/vig-budget-2027-commune*` produites par
`og_dossier_dette.py --collectivites`) ; figure signature `collectivites-plf` (FR/EN, détaillée et téléphone, parité
tenue) et fiches « Réutiliser » propres (`data/figures_plf_communes.json`), toutes deux écrites par
`update_dette_collectivites.py` ; résultat en une phrase, preuve de l'article 37 en repli, bloc « Réutiliser ». Source de
la barre : `dossier_source: "plf"` (état du texte, non le millésime Eurostat). Sorties ajoutées au `git add` de
`dette-collectivites.yml`. Rendu vérifié à 1280 et 520 px (le navigateur sans tête ne descend pas sous ~500 px : la page
collectivités, de référence, montre la même coupe à 390).

### 2026-10-22 — PLF 2027 : état du texte après la séance du 19/10 ; nouvelle ressource `/budget-2027-votre-commune/` (FR + EN)

Arbitrage de l'auteur (pièce `1807_Communes.txt`, `D:\PRO\06_PROMOTION\RECHERCHE_VOTRE_COMMUNE_2026-10-22\ARBITRAGE_1807_COMMUNES.md`).
**Registre des votes** `scripts/sources_collectivites/plf_votes.json` : citations verbatim des comptes rendus officiels du
19/10, retrouvées par `verifier_plf_votes.py` dans les comptes rendus archivés (deux mutations vues mordre). Le générateur
collectivités le lit (empreinte), pose l'état de chaque mesure (colonne « Au Parlement » du tableau), les jetons `plf_etat_*`,
`plf_vote_*`, `plf_dgf_an*`, et trois gardes nouvelles : « avant examen par le Parlement » interdit (prose ; mutation
`--mutation=perime` vue mordre), « trois des cinq mesures » et « les deux plus importantes en montant » (données ; témoin :
article 35 rétabli → les deux tombent). Page collectivités : encadré d'état en tête, montants du projet présentés comme
cadrage initial, renvoi vers la nouvelle page. **À chaque étape parlementaire** : une entrée au registre, `verifier_plf_votes.py`,
`PLF_VOTES_SHA`, une ligne de `journal` sur les deux pages et leur version anglaise. Non fait : recette visuelle 390 px.

### 2026-10-21 — Notification Eurostat d'octobre : deux workflows dette en échec, un corrigé (`dc067bd`), un en attente de la source

**INSEE/Eurostat (corrigé, publié)** : charge d'intérêts 2025 révisée de 66,6 à 65,7 Md€ ; la page `/cout-de-la-dette-publique/`
déduisait du « plus de 25 Md€ » du HCFP (91 − 25 = 66) une base 2025 du Gouvernement « non réconciliée » avec Eurostat, et la
garde l'a refusée. La prose dit désormais la borne seule (jeton `prev_base_2025_max_mdeur`), vraie dans les deux sens de
révision ; garde réécrite, vue mordre ; entrée de journal FR et EN ; page servie contrôlée.

**Comparaison internationale (OUVERT, attendre Eurostat)** : `gov_10a_main` du 21/10 ne donne plus les recettes (TR) ni le
solde (B9) du Danemark pour 2024-2025. La prose cite le Danemark : rien n'est écrit, la page reste sur les données du 19/10.
Le script nomme désormais le pays absent au lieu d'une `KeyError`. Essai sans le Danemark : toutes les gardes et le placement
des étiquettes passent (la collision Croatie/Chypre du 20/10 a disparu). **À surveiller au retour du Danemark** : le même
workflow fait tourner `update_dette_dynamique`, `_baisse` et `_generations`, pas encore exercés sur les données révisées ; et
le point danois peut rouvrir une collision d'étiquettes. Condition de clôture : un passage vert de `dette-monde.yml`.

**Fiche `trajectoire_plf.json` (`9600d4e`)** : la sensibilité aux taux est au § 116, **p. 39** (graphique 20), non p. 38 ;
relu dans le PDF archivé (page imprimée = page du PDF), les autres renvois exacts. Écart trouvé en relisant l'échange avec
Michel Santi (fil « Choc de taux », clos par une réponse de courtoisie le 21/10).

### 2026-10-21 — `/transparence-contacts/` : deux phrases rendues exactes (FR et EN)

« Ces messages sont adressés en faible nombre » (invérifiable) devient « chaque message est rédigé pour un destinataire
précis, en raison de son travail publié ou de sa fonction ; aucun fichier d'adresses n'est acheté ». « Aucune adresse […]
déduite d'une convention supposée » était faux depuis la règle des adresses inférées (02/10) : la page dit désormais
qu'une adresse professionnelle peut être établie d'après la convention de l'organisation, attestée par d'autres adresses
publiées, que le message le signale, et qu'aucune adresse n'est ainsi établie pour qui protège ses coordonnées (fiches
CNIL du 16/10/2026). Révision : `02_FABRIQUE\control-plane\modules\radar-contacts\country-packs\REVISION_FR_CNIL_2026-10-20.md`.
`check-all --ci` : tout à 0.

### 2026-10-20 — TRANSMIS par la session « RADAR PROMESSES » : prolongement Promesses → Dette (à faire, non commencé)

**Décision de l'auteur (20/10, arbitrage d'une contre-expertise)** : développer dans le dossier Promesses le prolongement
« Une promesse juridiquement réalisable est-elle économiquement finançable ? », renvoi méthodologique vers le dossier
Dette (pas forcément un sixième onglet), **sur des données sourcées et des limites clairement exposées**. Pièce et
arbitrage : `06_PROMOTION\CAMPAGNES\2026-10-07_RADAR_PROMESSES\_PIECES_RECUES\ARBITRAGE_1106_Emailing-PROMESSES.md` (point 7).
Signalé au même endroit : la banque des faits du générateur de lots ne retrouve plus mot pour mot 7 faits dans les pages
Promesses refondues (adopter, décider, mesurer, référendum/RIP, page anglaise adopter) : les pages font foi, la banque
sera reprise côté promotion.

### 2026-10-18 — Patrimoine net des APU : source Insee ; rang structurel OCDE et FMI ; licence nommant les sources

**Défaut (trouvé par l'audit du livre *Dette publique*, 17/10)** : `/dette-publique-generations-futures/` montrait le
patrimoine net des APU en HAUSSE en 2025 (25,5 → 27,1 % du PIB). L'Insee (tableau 8.204, corrigé le 30/07/2026) donne une
baisse (26,1 → 25,1 %) ; la série TRIMESTRIELLE d'Eurostat (`nasq_10_f_bs`, T4) concorde avec l'Insee ; seule la série
ANNUELLE `nasa_10_f_bs` (mise à jour le 17/10, BF90 2025 = −2 134 Md€ contre −2 195) s'en écartait. Correction :
`update_dette_generations.py` lit l'Insee (pièce `scripts/sources_generations/insee_T_8204_patrimoine_apu_2026-07-30.xlsx`,
SOURCES["pat"], registre `insee-patrimoine-apu`) ; bouclage de la valeur nette contrôlé ; deux témoins bloquants (actifs non
financiers `nama_10_nfa_bs` ; BF90 trimestriel T4), vus mordre par mutation (T4 décalé de 5 Md€ ; actifs +1 %). Page : 2025 =
25,0 % (PIB Eurostat), « +8,1 points depuis 2016 » ; texte de méthode, sources, ligne des données et « Mesuré ici » nomment
l'Insee ; mot « transmis » refusé par la garde de vocabulaire, remplacé.

**Rang structurel (accord de l'auteur, 18/10)** : test `D:\PRO\07_RECHERCHE\dette_ressources_pistes\piste2\RANG_STRUCTUREL_OCDE_FMI_2026-10-17.md`.
`update_dette_baisse.py` : extraits OCDE (EO 119, NLGXQU) et FMI (Fiscal Monitor oct. 2026, GGCBP) archivés dans
`scripts/sources_dette/` (SHA256SUMS), `temoins_structurels()`, `rang_temoin()`, jetons `ze_fmi_egaux`, `ze_ocde_ed`,
`ze_fmi_ed`, 2 gardes (OCDE : France la plus basse sans ex aequo ; FMI : France en tête d'un groupe d'ex aequo), vue mordre
(`--mutation-struct`). Phrase de #zone-euro (FR, EN) : l'OCDE donne aussi le plus bas ; le FMI la place à égalité avec la
Finlande et la Slovaquie ; le rang structurel dépend de l'estimation, celui du solde observé non. `releve_le` inchangé (16/10).

**Défaut de structure corrigé à l'échelle des générateurs** : sept générateurs retiraient `_licence` de la comparaison
« rien écrit » ; un changement de SOURCES ne s'écrivait jamais (constaté sur la licence de dette_generations, qui n'aurait
jamais nommé l'Insee). Organe commun `releve_jeu.sans_licence()` adopté par les sept (acces_superieur, empreinte_carbone,
parcours_licence, dette_baisse, dette_dynamique, dette_monde, dette_generations) ; licence de dette_baisse corrigée (« source
Eurostat » → Eurostat, Commission européenne (AMECO), OCDE, FMI). Vu mordre : la licence de dette_generations s'est écrite.
Bruit de calcul (15e chiffre) et PNG re-rendus de dynamique et monde restaurés (aucune donnée, aucun SVG changé).

Contrôles : `check-all --ci` 0, build `$?` 0, `audit-liens-build` 0, rendu et dates conformes, relecture du texte servi des
deux pages (FR, EN) puis instantanés ; `check-relecture --strict` 0.

### 2026-10-17 — Dette, volet 5 : confrontation à la recherche étendue à la section #zone-euro

Antériorités citées par le contradicteur, lues à la source
(`D:\PRO\07_RECHERCHE\dette_ressources_pistes\piste2\LECTURE_ANTERIORITES_2026-10-17.md`, PDF archivés avec empreinte).

- **Mesuré ici** : la comparaison de la zone euro est ajoutée, avec la phrase « le constat sur le solde primaire n'est pas
  nouveau ».
- **Cohérent avec** : Cour des comptes (RSPFP, juin 2025, p. 112-116). Même constat sur les quatre grands pays de 1995 à
  2024, citation vérifiée dans le PDF ; sa lecture en termes de stratégie n'est pas reprise.
- **Mis en danger par** : une troisième lecture, « la France dépense trop / ne prélève pas assez ». Les chiffres de Fipeco
  (28/04/2026) sont vérifiés sur la page brute ; ils portent sur l'ensemble de la zone, non sur une moyenne des pays.
- « neuf textes » devient « onze » ; bloc vérifié le 17/10. FR et EN ; instantanés de relecture refaits.

### 2026-10-17 — Date de relevé : elle ne bouge qu'avec une donnée (organe commun `scripts/releve_jeu.py`)

Point ouvert de l'arbitrage anthropie-site-20261017-030435 (§ 6).
- **Inventaire.** 22 fichiers disent « rien écrit », dont 2 outils.
  - 7 générateurs posaient la date du jour dès qu'un texte changeait : accès au supérieur, empreinte carbone, parcours
    licence, dette baisse, dynamique, monde, Insee.
  - 3 l'évitaient déjà, chacun à sa manière : inflation, générations, collectivités.
  - 10 lisent leur date dans la source.
- **Organe commun.** Les 7, plus inflation et générations, appellent `releve_jeu.py` : 9 générateurs. Collectivités garde
  son critère (grandeurs publiées), exclusion déclarée.
- **Second défaut, même famille.** Le bruit de calcul au 15e chiffre (constant sur une machine, différent d'une machine à
  l'autre) avançait la date de dynamique, monde et générations. L'organe compare les nombres à 12 chiffres significatifs.
  Ces trois générateurs, rejoués, réécrivent leurs fichiers sans bouger leur date : c'est le témoin positif.
- **Contrôle bloquant.** `dates-affichage.py` (dans `check-all`) refuse un relevé avancé à données identiques ; témoin 3 vu
  mordre.
- **Rejeu sur l'historique.** 264 modifications de jeux depuis le 15/09 : un seul cas publié (`dette_officielle`,
  `d8c40a4`, 04/10), remplacé depuis par le relevé du 11/10. Les commits automatiques du jeu monde (09, 13 et 15/10)
  portaient de vraies données.

### 2026-10-17 — Dette, volet 5, #zone-euro : contre-expertise de la section construite (anthropie-site-20261017-030435), arbitrée

Verdict « publier après corrections » ; arbitrage `.claude/external-audits/ARBITRATIONS/anthropie-site-20261017-030435_arbitrage.md`.
Tests rejoués sur les données (`D:\PRO\07_RECHERCHE\dette_ressources_pistes\piste2\tests_contre_expertise_ze.py`) :
- **Finlande et Irlande réintégrées.** La Finlande a une croissance nominale et un taux implicite plus bas que la France : « la plus
  faible de la zone euro » et « seuls quatre pays de la zone euro » étaient faux pour la zone entière. On écrit désormais « des pays
  comparés », la Finlande étant nommée hors du calcul. Le classement du solde primaire, lui, tient à 21 pays.
- **Sans 2020**, les classements sont inchangés.
- **Rang exact 2025** : la France est 3e.

Corrections FR et EN :
- administrations publiques au lieu de « l'État » ;
- « médiane » au lieu de « pays médian » ;
- taux implicite = coût du stock ;
- compensation taux-croissance supprimée ;
- témoin AMECO « sans en être tout à fait indépendant » ;
- « Le repère s'est abaissé, pas le solde » (croissance nominale, et non « inflation »).

Rangs à égalité affichés en plage (« 1 à 3 »), `rang_txt`. 7 gardes nouvelles (89). `releve_le` rétabli au 16/10 (le générateur
l'avait avancé sur un changement de texte seul) et page datée par `dates-affichage.py --ecrire`. Défaut transversal ouvert :
les 22 générateurs datent le relevé sur un changement de texte (§ 6 de l'arbitrage).

### 2026-10-17 — Dette, volet 5 : « Dans la zone euro, ce qui distingue la France » (#zone-euro), piste 2 de l'arbitrage anthropie-site-20261017-005433

Sous-section de `/dette-publique-peut-elle-baisser/` (FR et EN). Test décisif préalable dans
`D:\PRO\07_RECHERCHE\dette_ressources_pistes\piste2\` (fiche de conception, scénarios, résultats). Sur 2016-2025, le taux
implicite français est parmi les plus bas de la zone euro, le repère dans la moyenne, la croissance nominale la plus
faible (à égalité avec l'Italie à l'arrondi) et le solde primaire le plus bas. Le témoin indépendant, le solde primaire
structurel AMECO (`scripts/sources_dette/ameco_ublgbps_2026-06-02.csv`, empreinte contrôlée, registre `ameco-structurel`
en mode manuel, à revoir avant le 30/11/2026), est le plus bas aussi. Constat à ne pas surinterpréter : l'écart à 2025
seul dépend de la fenêtre (2021-2025 : +0,1 point, rang 5), ce que la page dit, et l'écart moyen sur une période n'est que
la variation du ratio hors autres ajustements (repli). `update_dette_baisse.py` : 15 gardes nouvelles (82 au total), dont
une vue mordre (`--mutation-ze`), et une ayant mordu pendant l'écriture (« croissance la plus faible » sans ex aequo, fausse
à l'affichage, phrase réécrite) ; figure `dette-baisse-zone-euro` (SVG, PNG, `-m`, FR et EN) ; vue `zone-euro` de
`baisse-tableau`. Contrôles : build `$?` 0, `check-all --ci` 0, `audit-liens-build` 0, rendu et dates conformes, instantanés
de relecture refaits après relecture du texte servi, recette 390 px (FR et EN). **Reste** : contre-expertise de la page
construite (règle 12), accord de l'auteur, push.

### 2026-10-17 — Page tabula rasa révisée (avis entrant) et mise au standard des ressources

Avis `ENTRANTE-2026-10-17-TABULA-RASA` accepté (arbitrage `D:\PRO\06_PROMOTION\PISTE_ODYSSEE_NOTIONS_2026-10-17\ARBITRAGE_AVIS_PAGE_TABULA_RASA.md`) :
Coste 1700 préparée auprès de Locke (le mot de 1700 non établi, seule l'édition de 1735 relue), généalogie Aristote →
latin médiéval, nuance Leibniz, transition politique retirée. Standard des ressources : chapô, titres-questions à
réponse (ancres inchangées), résultat en une phrase, replis, limites, `appel-livre`, FAQ visible, sources ;
`ressource.refonte` et instantané de relecture. Contrôles à 0 sur le build de la CI.

### 2026-10-17 — Page pilote « La tabula rasa : Locke a-t-il vraiment parlé d'une page blanche ? » (commitée, non publiée)

Arbitrage `PRO-20261017-003900` (option B, une seule page, aucune série ; `D:\PRO\06_PROMOTION\PISTE_ODYSSEE_NOTIONS_2026-10-17\`).
`content/tabula-rasa-locke/` : notion du bloc « Guides et éclairages » (rang 15), FR seulement (`lang_repli`), mène à
*L'Odyssée des idées* (notice « 1690 · Locke », exemplaire de consultation). Citations vérifiées au texte le 17/10 :
Locke 1690, Coste 1735 (« une Table rase », note « Tabula rasa » : la formule entre dans le texte français par la
traduction), Leibniz (préface des *Nouveaux Essais*), Thomas d'Aquin (I, q. 79, a. 2). Demande française observable :
Bing, 177 impressions en 3 mois. Expérience et règle de décision à J+60 déclarées dans `RELEVE_J0_CITATIONS_IA.md`
avant publication. ⚠ `date` avec heure et fuseau : une date nue se lit minuit UTC et la page sortait du build avant
2 h, heure de Paris (vu par `check-rendu-ressources.py`). Contrôles : build, `check-all` complet, dates (57/57), liens,
rendu, relecture à 0. Publication : sur accord de l'auteur.

### 2026-10-16 (soir) — Dates et fraîcheur, phases P1 et P2 : une date de page, trois canaux, contre-expertise de la réalisation

Arbitrage `PRO-20261016-195302` (PUBLIER APRÈS CORRECTIFS, accepté ; `D:\PRO\06_PROMOTION\GEO_FRAICHEUR_2026-10-16\`).
Source unique `partials/page-date.html` (fond seulement : `lastmod`, relevés des jeux, `data/dates_affichage.json`),
lue par le sitemap, un nœud `Article`/`WebPage` neuf (auteur, dates, `isBasedOn` → `#dataset`) et la ligne « Page mise
à jour le / publiée le » sous le chapô. Journal `journal:` en pied de page (`page-revisions.html`, `data-nosnippet`),
chaque entrée vérifiée contre une modification de fond (build arrêté sinon). Neuf pages corrigées ce jour redatées
(registre au grain de la page, typographie ignorée, fond/forme classés par `dates-affichage.py`). Sept blocs citables
datés (période près du chiffre) ; bandeau « Données mises à jour le ». Glossaire daté depuis son historique. Registre
de péremption : 10 jeux en mode `manuel` (`nature`, `revoir_avant`, `verifie_le`), ticket quotidien unique par
`maj-sources.yml`. Contrôles : `check-dates-build.py` bloquant dans `hugo.yml` (56/56 concordantes, 115 blocs datés),
`dates-affichage.py` dans `check-all`. Témoins vus mordre (7). Relecture : 33 instantanés refaits. Ouverts : période
phrase par phrase (avant le 15/12), audit des 12 pages juridiques, relevé Bing (auteur).

### 2026-10-16 — Dates et fraîcheur, phase P0 : IndexNow ne soumet plus que le changé ; aucun jeu affiché hors de la date

Arbitrage `PRO-20261016-174136` (`D:\PRO\06_PROMOTION\GEO_FRAICHEUR_2026-10-16\`). (1) `indexnow.yml` soumettait les
102 URL du sitemap à chaque push et chaque lundi, l'erreur que la FAQ d'IndexNow répertorie : il ne soumet plus que
les URL dont le `lastmod` a changé depuis la dernière exécution réussie, moins un jour (`scripts/indexnow_urls.py`) ;
passage quotidien, parce que les données poussées par le `GITHUB_TOKEN` ne déclenchent pas le push ; `tout` à la main
pour une refonte. Essai sur le sitemap de production : 4 URL retenues depuis le 15/10, 0 depuis le 17/10, garde à
sitemap vide vue mordre. (2) `scripts/check-dates-jeux.py`, bloquant dans `check-all --ci` : il lit les shortcodes et
les jetons de chaque page et exige que tout jeu daté affiché entre dans sa date. 10 pages en défaut au premier passage
(l'inventaire par déclaration en voyait 2) ; corrigées par `donnees:` (pages de données) ou `date_suit:` (pages
enseignants, qui ne déclarent pas `donnees:`). Sitemap : `/enseignants/environnement/` 02/10 → 16/10,
`/enseignants/` → 15/10, `/enseignants/emc/` → 12/10, inflation FR/EN → 13/10 ; Dataset inchangé sur 48 pages.
Témoins : contrôle sans `date_suit` → signalé ; relevés mutés (dont une date française) → sitemap suit. Date d'un jeu
lue par un seul partial, `jeu-date.html` (sitemap et Dataset). `check-all --ci` 0, build 0, liens 0. Reste P1 et P2
(arbitrage, § 5).

### 2026-10-16 — Les trois limites de l'arbitrage, mesurées puis traitées

Chacune cachait un défaut publié. (1) Précision relevée à la main : instrumentation des appels à `rang`/`depasse`/
`positions` ; l'écart E1 de « Inflation et dette » était comparé à 2 décimales et publié à 1 — date du maximum « mai
2022 » devenue « d’avril à juillet 2022 » (quatre mois ex aequo). (2) Formes multi-lignes : deux extremums bruts dans
`update_dette_baisse.py`, convertis ; `check-lecture-donnees.py` gagne une passe syntaxique (`examiner_ast`). (3)
Comparaisons entre deux grandeurs : 45 converties en `lg.depasse` à la précision de leur jeton ; deux comptes publiés
corrigés — niveau des élèves « 13 » → « 12 pays », « peut-elle baisser » « 16 » → « 15 années ». Phrases relues FR/EN,
instantanés refaits ; `check-all --ci` 0, build 0, liens 0, relecture 0. Addendum dans l'arbitrage de l'audit.

### 2026-10-16 — Contre-expertise du correctif généralisé : quatre blocages levés, 70 extremums traités

Audit `anthropie-site-20261016-154235` (GO AVEC CORRECTIFS), arbitrage `.claude/external-audits/ARBITRATIONS/`
(gitignoré), audit clos. Blocages réels et préexistants, levés : lignes compactées avant lecture par position
(promesses-mesurer figures 8 et 1, générations DSM), année non avancée sur ligne vide (promesses-délais), années
filtrées sous un témoin partiel (empreinte). Organe commun complété : `lt.colonnes`, `lt.cellules`, `lt.serie`,
`lt.annees_continues`, `lt.entier`, grammaire stricte des nombres (ambiguïté refusée), non-finis refusés ;
`lg.extremum`, `lg.sommets`. Les 70 `max/min(…, key=…)` des générateurs : publiés ⇒ précision affichée (arrêt sur
ex aequo) ou plateau dit ; sinon `brut-ok` motivé (21, listés par `check-lecture-donnees.py --exceptions`). Trois
égalités réelles trouvées : pic de la dépense locale à 11,8 % **en 2009 et 2013** (la page disait « 2009 » ; phrase
FR/EN relue, instantanés refaits), voisins ex aequo des Pays-Bas dans la règle des faux jumeaux (jumeaux publiés
inchangés), vote de pixels d'Europe. Contrôle : balayage des octets sur le texte entier (`splitlines` en avalait six),
deux motifs de plus. Chaque contre-exemple de l'audit est un test permanent ; mutations sur les fichiers réels.
Points ouverts déclarés : précision associée à chaque comparaison relevée à la main (H1) ; formes multi-lignes hors
du contrôle statique. Ménage : registre d'audit (gitignoré) sauvegardé dans `G:\_BACKUP_CONTROLEUR_SITE_2026-10-16\`,
107 fichiers relus par empreinte ; brouillon du paquet (doublon d'OUTBOX et d'ARCHIVE) et scratchpad supprimés.

### 2026-10-16 — Défauts de structure corrigés à l'échelle des générateurs (règle de l'auteur)

Règle de l'auteur (16/10) : un défaut de structure se consigne, se corrige, et la correction s'applique à l'échelle du
programme générateur pour qu'il ne se reproduise pas. Appliquée aux deux défauts du jour, et à un troisième trouvé en
chemin. (1) Forme des tableurs : `scripts/lecture_tableur.py` (ligne, entetes, annee, nombre, valeur ; manquant ≠ zéro),
adopté par six générateurs (empreinte, parcours licence, qui-paie — dont deux `else 0.0` —, générations, promesses
délais et mesurer). (2) Rangs et comparaisons publiés à la précision affichée : `langue_generee.py` gagne `affichee`,
`depasse`, `rang`, `positions`, `position_unique` ; adoptés par huit générateurs (tous les rangs de dette-monde — une
égalité non prévue par la prose arrête —, positions d'extremum de dette-baisse et qui-paie, comparaisons strictes des
gardes de dette-baisse, générations, lycée, parcours, carte générations). (3) Octet de contrôle : `r"\bmissing\b"` de
`update_dette_baisse.py` était devenu 0x08 le 11/10, garde de mots interdits morte ; réparée, vue mordre. Contrôle
bloquant `scripts/check-lecture-donnees.py` (dans `check-all --ci`) : quatre motifs interdits dans les générateurs,
exception `# brut-ok: <motif>` seulement motivée, octets C0/C1 dans tous les `scripts/*.py` ; témoin : 9 cas + mutation
d'un vrai générateur ; appliqué au code d'avant : 26 défauts, au code corrigé : 0. Texte publié identique clé à clé
pour chaque générateur. Contre-expertise technique : audit `anthropie-site-20261016-154235` (paquet autoportant, en
attente d'envoi). Exclusions déclarées : extraits de PDF (`sources_mesurer/insee_*.txt`, `sources_appliquer/senat_pages.json`)
portent des octets de contrôle venus des PDF, matière source laissée telle quelle ; les comparaisons de gardes entre
deux clés différentes n'ont pas été examinées (angle mort dit au paquet).

### 2026-10-16 — Relectures ciblées du dossier dette ; rang de la France à la précision affichée

Issues « Relecture ciblée » (n° 10, 11, 14, 15) : phrases changées par la mise à jour Eurostat du 15/10, relues sur le
texte servi, FR et EN. « Pourquoi la dette augmente » : dates de relevé seules. Comparaison internationale : un défaut
trouvé — la France passait du septième au huitième rang des intérêts rapportés au PIB parce que la Belgique la dépassait
de 0,0007 point (2,2285 % contre 2,2278 %), les deux affichées 2,23 %. `update_dette_monde.py` classe désormais à la
précision affichée et dit l'égalité au contact du rang (jeton `fr_egal_ipib` : « , à égalité avec la Belgique »,
vide sinon) : « septième rang de l'Union, à égalité avec la Belgique, et seuls quatre pays moins endettés la dépassent ».
Données versionnées modifiées sur les cinq seules clés d'affichage concernées (la régénération locale n'apportait sinon
que du bruit d'arrondi et des PNG réécrits). Autres rangs du générateur (charge, recettes, taux implicite, dette) : aucune
égalité à la précision affichée au 16/10. Instantanés refaits pour les quatre pages ; `check-relecture --strict` 0,
`check-all --ci` 0, build 0, `audit-liens-build` 0. Issues n° 12 et 13 (« Peut-elle baisser ») : déjà résolues par
l'instantané de `e9f46f0`.

### 2026-10-16 — Empreinte carbone : édition 2025 adoptée (Insee Première n° 2130), après refus du workflow

Le workflow `maj-sources.yml` (run 38896536806) a refusé l'édition nouvelle : la pièce avait changé de **forme**, non de
fond. Figure 3 : « Année » au singulier et colonnes vides en queue (garde d'en-têtes à liste exacte) ; tableau
complémentaire 2 : années écrites en texte (« 1990 »), toutes les lignes écartées, d'où l'échec du témoin 3 sur 1990.
`generer_empreinte_carbone.py` tolère ces deux formes ; ordre et intitulés des colonnes restent contrôlés, témoins
inchangés. `maj_sources.py integrer` en local : adopté, gardes de prose passées (2025 : émissions 398 Mt, empreinte
571 Mt dont 296 importées ; depuis 1990 : −32 % et −19 %). Registre ramené à sa mise en forme d'origine (valeurs
identiques à celles écrites par le module). Vignettes `parcours-licence` réécrites par `og_enseignants.py` : contenu
identique, légende décalée de quelques pixels (l'image versionnée précédait le dessin actuel). Écart de la source
noté, non corrigé : le tableau complémentaire 2 porte « Champ : France métropolitaine », la figure 3 « France », pour des
valeurs qui concordent année par année à 0,5 Mt près (l'édition 2025 portait « France » aux deux). Contrôles :
`check-all --ci` 0, build 0, `audit-liens-build` 0, texte servi de `/enseignants/environnement/` relu et recalculé.

### 2026-10-16 — « Peut-elle baisser » : écart taux-croissance et niveau de dette (FMI) dans la confrontation à la recherche

Suite à la réponse du secrétariat du European Fiscal Board (VAGUE1-DETTE, 06/10 : r − g « n'est pas exogène », renvoi à
IMF WP/20/137). Lu en entier : la chronique des auteurs (Wiriadinata et Presbitero, *VoxEU*, 5 août 2020) ; le document de
travail lui-même est refusé aux scripts et illisible au navigateur, non lu, déclaré tel dans la référence (point ouvert :
PDF à télécharger par l'auteur). FR et EN : « Mis en danger par » complété après Clavères (durée des épisodes d'écart
négatif, probabilité de retournement, neuvième décile, réserves : associations, panels sans la France isolée, dette en
devises, taux non précisé) ; « que le budget ne commande pas » → « pas directement » ; « six » → « sept textes » ;
`verifie` au 16/10. Fiche `wiriadinata-presbitero-2020-voxeu.md`, journal de recherche § 9, texte archivé
(`07_RECHERCHE\confrontation_dette\`). Contrôles : extraits 102/102 (témoin 102 rejetés), `check-all --ci` 0, build 0,
audit des liens 0 critique, relecture du texte servi FR et EN (3 tournures reprises), instantanés refaits. Contre-expertise
du bloc : à décider.
**Même jour, second temps** : le PDF du document de travail a été téléchargé par le navigateur sur mandat de l'auteur et
lu en entier (42 p., fiche `lian-presbitero-wiriadinata-2020.md`, 14 extraits). Il corrige la version publiée : r est le
rendement à 10 ans (non « non précisé ») ; « plus de 75 % » → « près de 75 % » (le document écrit « almost » dans ses
résultats, « more than » dans son introduction) ; la France est dans les échantillons ; l'association passe surtout par la
dette en devises (dette en monnaie nationale non significative à l'intérieur des pays, tableau A4), d'où une portée bornée
pour une dette en euros, écrite au contact de l'inférence. Le document remplace la chronique dans les références lues.
**Même jour, troisième temps — contre-expertise** (`anthropie-site-20261016-055208`, réponse archivée SHA-256
`48853AC1…7C54`, arbitrage dans `.claude/external-audits/ARBITRATIONS/`) : chaque point relu sur le PDF. Corrigé FR et EN :
taux de marché à long terme « le plus souvent » à 10 ans ; « une association de même sens » ; épisodes d'au moins trois
ans ; premier décile +1,2 point ; la monnaie d'émission devient le résultat d'une analyse complémentaire, « non
significative » et non « sans effet » ; « très endettés » → « plus endettés que la médiane » (la réponse disait à tort
« quartile supérieur ») ; « portée bornée » remplacée par « ne se transposent pas mécaniquement aux États de la zone
euro ». Journal de recherche § 10. Contrôles : `check-all --ci` 0, build 0, liens 0 critique, rendu 0, texte servi relu
FR et EN, instantanés refaits.
**Quatrième temps — confrontation** : Heimberger (*JIMF* 2023, page de l'éditeur ouverte par l'auteur, texte archivé et
comparé, annexe) et ECB WP 2486 lus en entier, fiches `heimberger-2023.md` et `checherita-westphal-domingues-semeano-2020.md`
(19 extraits retrouvés, témoin rejeté). « Mis en danger par » expose la divergence (BCE, taux implicite : +0,4 à 0,6 point
par dix points de dette ; Heimberger, 22 pays de l'OCDE : dette non prédictive) et ce qui sépare les mesures — croissance en
dollars chez Heimberger, vérifiée sur ses données de réplication (France 2016 : 5,2 % contre 1,4 % en euros, Eurostat) ;
« Non établi » : pas de coefficient unique, seule la relation comptable tient ; « neuf textes ». Journal § 10.

### 2026-10-13 — « Langue » : chronique de Franck Ramus citée dans la confrontation à la recherche (#ecrans)

Suite à la réponse de Ramus au message RADAR-LANGUE. Paragraphe ajouté après « Aucun de ces travaux n'établit… » : accord sur la chronologie (la baisse précède le smartphone), écart documenté sans être tranché (Ramus voit l'usage du numérique baisser de 2022 à 2025 ; pour le loisir déclaré, la page le tient pour indéterminé à cause des non-réponses ; indicateurs non identifiés comme identiques). Référence dans « D'où viennent ces chiffres », ligne Recherche, comme analyse externe. Pas de page anglaise. Chronique lue sur PDF archivé ; deux avis externes arbitrés : `D:\PRO\06_PROMOTION\RECHERCHE_LYCEES_LECTURE_2026-10-09\ARBITRAGE_RAMUS_2026-10-13.md`. Build 0, `check-all --ci` 0, `audit-liens-build` 0, relecture du texte servi et instantané refait. Rendu 390 px non vérifié (paragraphe simple).

### 2026-10-12 — Figure « dette-longue » : fin de courbe et libellé de bande (auteur)

- Trajectoire PLF : seul le cercle d'arrivée (121,7 %) reste, relié au point orange du dernier trimestre par un
  pointillé (`build_svg_longue`) ; descriptions FR/EN ajustées, la version téléphone (sans trajectoire) ne l'annonce plus
  (`dette_cout_figures.fig_longue_m`). Libellé d'une bande de bord aligné sur le bord de sa bande (« 1979-1982 »).
- `4599e37`, `7796bdb` ; check-all --ci 0, build Hugo 0, audit-liens 0 ; poussé et déployé (Pages : success).

### 2026-10-10 — « Ce qu'il faut retenir » en exergue sur toutes les ressources (modèle B de l'auteur)

- Cinq maquettes soumises (`docs/ARBITRAGE_RETENIR_EN_EXERGUE_2026-10-10.html`, décision portée en tête), modèle B retenu par l'auteur : carte blanche,
  liseré bleu marine en tête, corps à 19 px (18 px sous 520 px). Classe `.retenir` dans `_dette-monde.scss` ;
  surtitre de la maquette retiré (redondant avec le titre).
- 17 pages (10 FR, 7 EN) : section enveloppée d'un `<div class="retenir">`, texte inchangé. Ancres publiées gardées
  telles quelles, y compris les ancres automatiques de *Coût* et *Qui paie* (`#ce-quil-faut-retenir`, `#what-to-take-away`).
- Mesuré au navigateur : `.home-section h2:not(…):not(…)` (0-3-1) imposait 77 px de vide et un second filet en tête de
  carte ; sélecteur relevé, écart ramené à 29 px. 390 px : 0 élément débordant sur 4 pages (dont 1 EN).
- Build `$?`=0 ; HTML construit : 17 cartes, h2 et ancre en tête, paragraphes comptés = source, 0 jeton non résolu ;
  `check-all --ci` à 0 ; `audit-liens-build.py` à 0.
- Même jour, demande de l'auteur : surtitre « Synthèse » sur les 17 cartes, écrit dans la source
  (`p.retenir__surtitre`) ; « Summary » sur les 7 pages anglaises (un mot français y serait une coquille). HTML construit :
  10 « Synthèse », 7 « Summary » ; rendu calculé : 11 px, mono, capitales, `--color-pivot`, titre à 0 de marge.
- Même jour, décision de l'auteur : « Synthèse » aussi sur les 7 pages anglaises (« Summary » retiré).

### 2026-10-09 — Échecs CI du 05 et du 07/10 corrigés : pièces archivées en octets exacts, EESR injoignable ≠ fiche absente ; EN LIGNE

- **07/10, « Donnees dette (comparaison internationale) »** arrêté sur l'empreinte du CSV Webstat (`8b4ddbf3…` au lieu de
  `5773dd1f…`) : pièce versionnée en LF, empreinte calculée sur le CRLF du poste. Huit pièces dans ce cas (générations,
  inflation, lycée, niveau des élèves), seul `sources_enseignants` était protégé. `-text` étendu à `scripts/sources_*/**`,
  25 fichiers renormalisés (`236c979`). Mesure sur un checkout sans conversion : 0 écart d'empreinte (HEAD, témoin :
  8) ; les 8 générateurs `--check` à 0.
- **05/10, test du lundi** : un délai dépassé de l'EESR compté comme « fiche non retrouvée » ; le correctif `eda7ef1`
  n'avait couvert que le SIES (`5db0585`, testé par mutation).
- Relance manuelle du workflow dette : succès, données du 09/10 publiées (`f381a61`). Sans objet ailleurs, déclaré : le
  dépôt `D:\PRO` porte le même réglage, mais aucune CI n'y rejoue les empreintes.

### 2026-10-08 — Lexique anglais Wolf-07 porté sur « qui paie » et « générations futures » (EN)

- *central-government marketable debt/securities* (émetteur) et *the government* (acteur) au lieu de *State negotiable* /
  *the State* : `qui-paie` (15), `generations-futures` (5) ; figure `qui-paie-detention-en` régénérée (panneau B, fiche),
  données inchangées. Contrôles : hugo 0, `check-all --ci` 0, `audit-liens-build` 0. Hors champ, déclaré : « the State »
  acteur ou budget sur coût, collectivités, peut-elle baisser, UE (non visé par la relecture).

### 2026-10-08 — Page inflation et dette : passe linguistique anglaise (Wolf-07), équilibre FR / EN ; NON POUSSÉE

- **`/en/inflation-and-french-public-debt/`** : relecture externe de l'anglais (Wolf-07), arbitrage
  `07_RECHERCHE/inflation_dette_wolf/contre_expertise/Wolf-07_2026-10-08_arbitrage.md`. Lexique verrouillé (en tête du
  `.en.md`) : *marketable government debt* (périmètre : *central-government*), *legacy debt*, *real value*, « €Xbn in 2020
  euros », demi-cadratin dans les plages d'années ; titre « …ease France's debt burden? », chapô, description, FAQ,
  « Challenged by » (convention des autres pages EN). Jetons identiques avant/après.
- **FR, même sens** : valeur réelle (et non pouvoir d'achat) pour l'objet ; contrefactuel des indexés ; porteurs de réserves
  (« rendements réels négatifs ») ; « loin d'être payée » ; « Les points morts d'inflation » ; résumé de la confrontation.
- **JSON-LD** (`schema-dataset-page.html`) : `about` « public debt » sur les pages anglaises (7 pages corrigées).
- **Figure et carte EN** régénérées (lexique ; titre raccourci après débordement vu sur l'image) ; FR inchangées à l'octet ;
  `update_dette_inflation.py` garde `releve_le` quand seules les figures changent (07/10 conservé).
- Contrôles : hugo exit 0 ; `check-all --ci` 0 ; `audit-liens-build` 0 ; libellé de barre (37 car.) plus court qu'un
  libellé déjà mesuré (45). **Reste** : push sur décision de l'auteur ; même lexique à porter sur `qui-paie` et
  `generations-futures` EN (point ouvert de l'arbitrage).

### 2026-10-10 — « Langue » : contre-expertise PRO-20261009-202511 arbitrée et appliquée ; seconde réponse arbitrée (GO) ; **EN LIGNE** (push du 10/10, `e1b1a94`, déploiement vert, page, carte et CSV relus en ligne)

- Verdict externe « publiable après corrections » ; arbitrage `D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20261009-202511_arbitrage.md`
  (audit CLOS). Prose : généralisation du smartphone (et non son arrivée) ; « surtout l'orthographe grammaticale », avec le
  détail par type de la NI 08.38 (extrait enrichi, contrôle de seconde lecture 107/0) ; plus de « plus jeunes » (CEDRE fin
  de collège = troisième) ; vocabulaire « aucune série publique » ; écrans : « indéterminé » d'abord ; écart EP 17 → 22
  (DEPP, témoin du calcul des tableaux), sans test publié ; conclusion réécrite. Générateur : 42 gardes, 19 mutations vues
  mordre ; carte de partage et figure de la dictée régénérées. hugo 0, `check-all --ci` 0, `audit-liens-build` 0, 390 px.
  Seconde réponse (`eba2379`) : vocabulaire borné aux séries recensées, premiers usages du smartphone non exclus, Delgado
  borné à sa méta-analyse ; CSV complété (`e1b1a94`). **Reste** : Li et Yan 2024 à télécharger par l'auteur ; diffusion.

### 2026-10-09 — Ressource « Les élèves maîtrisent-ils moins bien la langue française ? » (FR seulement), troisième onglet du bloc « École et lycée » ; NON POUSSÉE

- **`/les-eleves-maitrisent-ils-moins-bien-la-langue-francaise/`** : frise de onze mesures face à l'arrivée du smartphone,
  dictée de CM2 (mots contre accords), vocabulaire non mesuré, lecture pour le plaisir, numérique de loisir dans PISA
  2022-2025, écarts. Recherche : `D:\PRO\06_PROMOTION\RECHERCHE_LYCEES_LECTURE_2026-10-09\` (plan contre-analysé,
  protocole `ddab2bc`, verdict `a256b3d`). Générateur `scripts/update_langue_eleves.py` (39 gardes, 17 mutations vues
  mordre), extrait figé `scripts/sources_langue_eleves/` ; shortcode `lan-val` ; jetons `{lan.*}` dans
  `partials/desc-figures.html` ; carte `og_dossier_dette.py --langue`. Appel au livre : *Livresque des mots*. Hors module de
  mise à jour (rattrapage : évaluations de sixième et de seconde, CEDRE suivant, PISA 2029). Contre-expertise de la page
  avant publication.

### 2026-10-08 — Ressource « Le niveau des élèves baisse-t-il ? » (FR seulement), deuxième onglet du bloc « École et lycée » ; NON POUSSÉE

- **`/le-niveau-des-eleves-baisse-t-il/`** : PISA 2025 placé parmi les 38 pays de l'OCDE, perte au sommet, écart social
  réduit par le haut, désaccord PISA / test de seconde sur une même génération, TIMSS Advanced, recrutement des professeurs
  (question distincte). Recherche : `D:\PRO\06_PROMOTION\RECHERCHE_LYCEES_NIVEAU_2026-10-07\` (protocole `2986dfc`,
  verdict `266e151`). Générateur `scripts/update_niveau_eleves.py` (56 gardes, 8 mutations vues mordre), extrait figé
  `scripts/sources_niveau_eleves/` (SHA256SUMS), shortcode `niv-val`, jetons `{niv.*}`, carte `og_dossier_dette.py --niveau`.
- Contrôles : hugo exit 0 ; `check-all --reseau` 0 ; `audit-liens-build` 0 ; 390 px sans débordement. Fiche D0 écrite.
- **Reste** : contre-expertise de la page construite, arbitrage, puis push sur décision de l'auteur. Mise à jour :
  rendez-vous au printemps 2027 (test de seconde 2026), puis PISA 2029 ; hors module de mise à jour pour l'instant.

### 2026-10-08 — Page inflation et dette après contre-expertise ; livre français en une ligne sur les pages anglaises

- **`/inflation-et-dette-publique/`** (FR et EN, `05218e6`) : contre-expertise de la page en ligne (Wolf-05), arbitrage
  dans le dépôt de recherche (`07_RECHERCHE/inflation_dette_wolf/contre_expertise/Wolf-05_2026-10-08_arbitrage.md`) ;
  cinq corrections et deux de plus ; garde « encadrent » ajoutée, vue mordre (`--mutation=encadre`) ; carte FR « a érodé ».
- **`appel-livre`** (`c6bc7b5`, ordre de l'auteur) : sur une page anglaise, un livre qui n'existe qu'en français
  s'annonce en une ligne vers sa fiche, sans couverture, prix ni bouton d'achat. 15 pages EN (dossier dette, Promesses) ;
  16 blocs FR inchangés. Le bloc complet revient de lui-même dès qu'une fiche anglaise existe.

### 2026-10-07 (soir) — Dépôt Zenodo « Promesses » : version 2 publiée ; les pages citent le DOI de concept

- **Version 2** (ordre de l'auteur, « nouvelle version Zenodo ») : doi:10.5281/zenodo.23222297, version `2026-10-07.2`.
  Note de méthode et description corrigées sur le témoin (« lorsqu'un témoin comparable existe ; sinon, la page le
  dit »), arbitrage de la contre-expertise du dossier complet ; 15 fichiers, MD5 relus égaux aux fichiers du site ;
  aucune valeur des jeux modifiée (quatre JSON portent en plus citations, parts `Zpct` et gardes).
- **Pages** (7 FR + 7 EN) : `dataset.doi` et phrase de téléchargement passent au **DOI de concept**
  10.5281/zenodo.23212664, qui mène toujours à la dernière version (le DOI de la version 1 menait à la note non corrigée).
- Contrôles sur arbre propre (worktree d'`origin/main`) : hugo 0, `check-all --ci` 0, `audit-liens-build` 0 critique ;
  `Dataset.identifier` relu dans le HTML construit.

### 2026-10-07 — Page lycée : encadré « Les dépenses des régions suivent-elles le nombre de lycéens ? » (`#regions-lycees`) ; EN LIGNE le 07/10 au soir, après contre-expertise de l'assemblage

- **Contenu** : phrase centrale du test 1 et quatre phrases arbitrées des tests 2 à 4 du bâti (dépôt de recherche `D:\PRO\06_PROMOTION\RECHERCHE_LYCEES_MOYENS_2026-10-07\bati\`, protocoles 1 à 4, trois contre-expertises arbitrées : PRO-20261007-190635, -203155, -210111). Aucun chiffre saisi : extrait figé `scripts/sources_lycee_professeurs/extrait_bati.json` (écrit par `bati/extrait_bati.py`, témoins dans les sorties des tests), empreinte dans `SHA256SUMS` ; 15 gardes de prose dans `update_lycee_professeurs.py` (`gardes_bati`), mutation `--mutation=bati` vue mordre ; jeu JSON/CSV complété (`bati_regions_rubrique_222`).
- **Défaut trouvé et corrigé** (antérieur, toutes les ancres de la page lycée) : arrivée par une ancre de titre sous l'en-tête collant (titre à 0 px sous un en-tête de 59-63 px, 390 et 1280 px). Règle générale `main :is(h2, h3, h4)[id] { scroll-margin-top: 5rem; }` (`_page-common.scss`) ; les règles des barres de dossier restent prioritaires (page dette inchangée à 184 px). ⚠ Mesure locale : la page appelle sa feuille par une URL absolue de production — construire avec `--baseURL http://localhost:PORT/` pour mesurer un CSS non déployé.
- **Mise à jour** : sources hors module (balances DGFiP annuelles, publiées en juillet). Rendez-vous de rattrapage : **juillet 2027**, exercice 2026 — relancer les protocoles du bâti, `extrait_bati.py`, recopier l'extrait et son empreinte, relancer le générateur.
- Vérifié : générateur `--check` (57 gardes), build `$?` 0, HTML relu (jetons résolus, ancre), rendu 390 px sans débordement, `check-all --reseau` 0, `audit-liens-build` 0.
- **Contre-expertise de l'assemblage arbitrée** (PRO-20261007-220159 ; `bati/ARBITRAGE_CONTRE_EXPERTISE_ENCADRE_BATI_2026-10-07.md`) : titre « Les dépenses des régions suivent-elles le nombre de lycéens ? » (ancre inchangée) ; ouverture État/régions et champ (métropole, Corse comprise) ; amorces Investissement (cumul) / Part du privé / Fonctionnement (moyenne annuelle) ; « au hasard » retiré ; « médiane des régions » ; gestion dans l'encadré ; note : lycées agricoles et maritimes déclarés (engagement du protocole). Chiffres inchangés ; `--check` 57 gardes, mutation `bati` vue mordre, `check-all --ci` 0.

### 2026-10-07 — Dépôt Zenodo des sept jeux « Promesses » publié (doi:10.5281/zenodo.23212665) ; DOI sur les pages

- **Dépôt** publié sur ordre de l'auteur : `zenodo_deposit.py --create-dataset promesses-2026-10` (brouillon, `1a3a665`),
  publication par l'API ; 15 fichiers (14 jeux tirés du blob git, identiques au site, + note de méthode PDF). Le DOI
  résout. Note et état : `D:\PRO\06_PROMOTION\RECHERCHE_DOSSIER_PROMESSES_2026-10-05\DEPOT_DONNEES\`.
- **Pages** (7 FR + 7 EN) : phrase visible après les liens de téléchargement ; `dataset.doi` → `Dataset.identifier`.
- **Défaut corrigé** : `schema-dataset-page.html` déclarait « dette publique » comme sujet de **tout** jeu ; champ
  `apropos` facultatif (défaut inchangé pour la dette), posé sur les sept pages Promesses et sur la page lycée.
- Contrôles sur arbre propre du HEAD : hugo 0, `check-all --ci` 0, `audit-liens-build` 0 critique ; JSON-LD relu dans le
  HTML construit (14 pages portent le DOI ; page dette : sujet inchangé).

### 2026-10-07 — Ressource « Manque-t-il des professeurs au lycée ? » et bloc « École et lycée » (FR seulement) ; EN LIGNE le 07/10 (parti avec le push Zenodo `8f70a2a`)

Pendant le mouvement lycéen et la consultation nationale des lycéens (5-23/10/2026). Recherche, protocole écrit avant calcul,
deux contre-expertises arbitrées, énoncés des acteurs relus à la source et verdict :
`D:\PRO\06_PROMOTION\RECHERCHE_LYCEES_MOYENS_2026-10-07\`.

- **Page** `content/manque-t-il-des-professeurs/_index.md` : heures non assurées par motif (signature), concours par
  discipline, classes et taille vécue, moyens (heures par élève, dépense, OCDE, crédits), académies, tableau des énoncés,
  limites, FAQ, appel au livre *La Société du premier coup* (volet 2 annoncé), sources, « Réutiliser ». `lang_repli`.
- **Générateur** `scripts/update_lycee_professeurs.py` : extrait figé `scripts/sources_lycee_professeurs/` (SHA256SUMS),
  37 gardes, mutations `organisation`, `classes`, `concours`, `ocde` vues mordre. Jeu `lycee_professeurs` (JSON, CSV),
  trois figures SVG + PNG, `data/figures_lycee.json`, shortcode `lyc-val`, jetons `{lyc.*}` (`desc-figures.html`).
- **Carte et vignette** : `carte_lycee()` dans `og_dossier_dette.py` (`--lycee`).
- **Bloc** `ecole` dans `content/ressources/_index.md` (pas dans l'index anglais : aucune page EN).
- **Mise à jour** : détectée par le module (sources `lycee-*` en mode veille, ticket par édition nouvelle), intégrée à
  la main (extrait calculé hors dépôt).
- Contrôles : hugo 0, `check-all --ci` 0, `audit-liens-build` 0 critique, rendu 390 px sans débordement de contenu.
- **Relecture de la page en ligne** (même jour) : nombres négatifs écrits « −1,3 % de classes », « −7 % moins nombreux »
  (clés `*_baisse` en valeur absolue, signe moins typographique dans `nb()`) ; « 1,9 points » (`pts()`, pluriel à partir
  de 2) ; « education musicale », capitale non accentuée de la DEPP (`disc()`) ; « En trois phrases » qui en comptait
  deux ; « deux contre-expertises indépendantes » du protocole, inexact (une sur le protocole, l'autre sur le cahier
  des charges). Garde nouvelle « élèves moins nombreux en 2027 », mutation `eleves` vue mordre ; 38 gardes.
- **Contre-expertise de la page construite** (`PRO-20261007-160259`, arbitrage dans `D:\PRO\.claude\external-audits\ARBITRATIONS\`) :
  deux publications parues avant la construction et manquées — CAPES 2026 détaillés (ministère : maths 93,1 %, PC 97,8 %,
  CAPLP maths-PC 64,2 %) et NI 26-42 (dépense 2025 provisoire, 13 200 € ; écart OCDE selon la DEPP + 27,7 %) ; ajoutées
  par l'extrait de recherche (témoins : totaux de section des concours, texte des notes). E/S relu « côté enseignant » ;
  « 94,8 % » et « l'écart OCDE se resserre » retirés avec leurs gardes ; « organisation » sorti du texte et de la carte ;
  encadré des déciles d'établissements (3 % / 19 %, NI 26-14) ; tableau des énoncés neutralisé (USL, ministère).
  41 gardes ; mutations `concours26` et `ocde` (nouvelle forme) vues mordre. hugo 0, `check-all --ci` 0, liens 0.
  Rendu 390 px non remesuré (texte seul, mise en page inchangée).
- **Rattachement au module de mise à jour** (point 11 de l'arbitrage) : mode `veille` dans `maj_sources.py`, sept
  sources au registre (RERS par son catalogue XML ; notes DEPP Tenae, élèves par structure, compte de l'éducation,
  projections par HAL ; concours par le plan du site devenirenseignant ; OCDE par SDMX), validées par le contenu ; un
  ticket par édition nouvelle dans `maj-sources.yml`, détecteur en panne compris. Intégration automatique écartée :
  l'extrait se calcule hors dépôt sur des pièces en partie ignorées et lues par position. Témoin : `essai` 0 échec (les
  sept retrouvent l'édition lue ; concours et OCDE comparés à l'extrait figé) ; falsification (édition lue reculée)
  signale les six éditions, dont la session 2026 des concours manquée le 07/10.
- **Encadré du livre** (pièce entrante arbitrée le 07/10) : `appel-livre offert="avant"` sur cette page — exemplaire
  offert en tête, achat en une ligne ; libellé « Exemplaire numérique de consultation offert » partout. hugo 0, check-all 0,
  390 px sans débordement de contenu. **Généralisé le même jour à toutes les ressources** (auteur) : défaut d'`appel-livre`
  sur toute page française dont le livre a une page au guichet (16 pages ; `offert="non"` rend l'ancienne mise en page) ;
  pages anglaises inchangées. hugo 0, check-all --ci 0, audit-liens 0.
- **Reste** : registre des ressources, diffusion par lot ; rendez-vous du 16/10 (bilan des recteurs).

### 2026-10-07 — FR↔EN sans décrochage : sélecteur de langue à repli, huit pages traduites, contre-expertise retenue ; POUSSÉ (`72f26e5`, `63cc811`), production vérifiée

Constat de l'auteur : l'onglet EN de la page Europe « ne basculait pas ». Le HTML en ligne était juste (version anglaise
publiée 33 min après la française, page en cache) ; le balayage des sitemaps a trouvé le vrai défaut : 20 pages FR sans
équivalent, dont l'onglet menait à l'accueil anglais.

- **Sélecteur** : `partials/lang-cible.html` (traduction → `lang_repli` du front matter → ancêtre traduit → accueil),
  appelé par `partials/header.html` (en-tête et menu mobile). Une page neuve sans traduction et sans ancêtre traduit
  tombe sur l'accueil : lui donner `lang_repli`. Seule `/presse/` (non indexée, sans lien entrant) y reste.
- **Exclusions déclarées** (`lang_repli`) : fiches des livres parus en français seul, `/premier-coup/`,
  `/livresque/methode-et-corpus/`, `/offrir-un-livre-*`, `/ressources-offertes/` (cascade) → `/en/books/` ;
  `/enseignants/*` → `/en/resources/`.
- **Huit versions anglaises** : negative-commons, rebound-effect, technological-debt, independent-researcher,
  how-writing-transformed-thought, transparency-personal-data, et deux pages de données sans chiffre saisi —
  public-debt-future-generations, local-government-debt (blocs `affichage_en` des générateurs, `gen-*`/`coll-*`
  bilingues sans repli français, figures et cartes `-en`, sorties ajoutées aux `git add` de `dette-monde.yml` et
  `dette-collectivites.yml`).
- **Contre-expertise** `anthropie-site-20261007-101620` : publiable après corrections, aucun bloquant ; arbitrage dans
  `.claude/external-audits/ARBITRATIONS/` ; intitulé commun « Tested against the research literature » (six pages EN).
- **Contrôles** : hugo rc=0, `check-all --ci` à 0, `audit-liens-build` 0 critique 0 UX ; arbre HEAD reconstruit seul
  (`git archive`) avant push ; en ligne : 8 pages en 200, sélecteur relu sur 7 pages.
- **Points ouverts, nommés** : `desc` du SVG `collectivites-europe` porte des ordres de grandeur saisis à la main
  (« entre 7 et 10 % »), FR et EN — écart antérieur à la règle « aucun chiffre saisi » ; l'encadré `appel-livre`
  affiche le sous-titre français du livre sur les pages anglaises (choix existant, aussi sur can-public-debt-come-down).

### 2026-10-06 — Pastille du dossier collante ; en-tête de dossier dans `/ressources/` (variante A) ; POUSSÉ (`16fc5e8`, `99de828`), production vérifiée

Demande de l'auteur : la barre collante doit englober la pastille bleu marine ; l'index doit mieux signaler l'idée de
dossier. Maquettes : `D:\PRO\06_PROMOTION\MAQUETTES_INDEX_DOSSIERS_2026-10-06\` ; variante A retenue pour Dette, Pour
enseigner et Promesses (Notions, Corpus, Guides gardent l'en-tête simple).

- `16fc5e8` : enveloppe `.dossier-collant` (pastille + source + onglets) dans `partials/dossier-barre.html`, collée sous
  l'en-tête du site à sa hauteur mesurée. Deux défauts EN LIGNE corrigés au passage : barre Promesses qui faisait
  déborder la page de 177 px à 1 680 px (libellés courts désormais posés par mesure, classe `is-court`) ; 4 px de
  pastille sous l'en-tête à 390 px (54 px en dur pour 58,5). Marges d'ancre reportées sur l'enveloppe.
- `99de828` : `dossier: true` dans `content/ressources/_index*.md` → pastille des pages, décompte, grand titre, bande des
  questions ; sommaire en pastilles pleines « Dossier ». Libellés des cinq questions Dette sortis du shortcode vers
  `data/dossier_dette.yaml` (source unique barre + index) ; build comparé à l'octet avant/après : identique.
- Contrôles : build 0, `check-all --ci` 0, `audit-liens-build.py` 0 critique (2 signalements UX préexistants sur
  `/en/publications/`), 390/1 280 px FR et EN sans débordement de page, ancres visibles sous le bloc (5 cas). Non
  testé : impression. En ligne : `/pouvoirs-du-president-de-la-republique/` collant à 67 px, sans débordement.

### 2026-10-04/05 — AWP-09 publié (FR + EN), Wikidata, renvois du dossier dette ; POUSSÉ, déploiements verts

- Fiches `/awp/awp-09/` (`397f347`) et `/en/awp/awp-09/` (`37a4e53`) : Zenodo 10.5281/zenodo.23143030 (FR) et
  10.5281/zenodo.23145963 (EN, isDerivedFrom FR) ; compteurs à neuf, vedette d'accueil, `llms.txt`.
- Wikidata Q141641858 (`bf83158`, navette close `9c94824`) : `wikidata_qid` en fiche, `sameAs` du ScholarlyArticle.
- Renvois (`e321016`) : une phrase sur Pourquoi, Qui paie, Générations futures, Coût, Comparaison, Collectivités (miroirs
  EN existants compris) ; `related: awp-09` sur quatre publications. IndexNow du déploiement : HTTP 200, 74 URL.
- Session de maillage du 05/10 (brief `D:\PRO\00_PILOTAGE\BRIEF_SESSION_GEO_MAILLAGE_AWP09.md`) : fiche D0 écrite après
  publication dans `D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md` ; corrections validées par l'auteur et
  commitées en `5b3adc4` (fiche AWP-09 liée aux cinq pages du dossier, « in French » corrigé en EN, FAQ datée,
  `llms.txt` du dossier dette, `Dataset.citation`, faux positif de `check-geo-coverage`) ; push sur demande.

### 2026-10-04 (soir, suite) — Figures : nuages de pays nommés, placement calculé, titres harmonisés ; COMMITÉ ET POUSSÉ

Demande de l'auteur sur `/enseignants/` (premier graphe : pays les moins endettés anonymes), étendue à « tous les graphes
parfaits ». Commits `d2e9831`, `90f7daa`, `e30a7c1`, `2bcf1db`, `ec2ab91`, déployés et relus en production.

- **Nuages de pays** (`update_dette_monde.py`, charge, prix, transmission, FR et EN) : extrêmes nommés (Bulgarie,
  Danemark, Estonie, Luxembourg, Irlande, Roumanie). **Placement des étiquettes calculé** : position préférée puis neuf
  autres ; recouvrir un point, une étiquette ou sortir du cadre ARRÊTE le générateur ; croiser un trait est évité, sinon
  un liseré blanc l'interrompt. Témoin : le contrôle a refusé l'état publié sur trois défauts vus à l'œil (« Allemagne »
  sur les Pays-Bas, « Croatie » sur la Tchéquie, « Lituanie » sur la Lettonie).
- **Titres en gras foncé** partout : six figures « Qui paie », cinq figures Insee de la page coût. *Masses comparées* :
  le titre d'un seul tenant sortait coupé à droite (FR et EN, défaut antérieur muet) — scindé en titre et champ.
- **Garde de `generer_figures_qui_paie.py`** : bloquée depuis la passe du livre du 04/10 (empreinte du registre), sans
  que rien ne la relance ; les trois blocs lus comparés à la version du 21/09 : identiques ; empreinte reprise, date de
  relevé inchangée (le 21/09 reste vrai).
- CO₂ (empreinte carbone) ; *Après le bac* : forme des valeurs mesurée, une même forme pour les petites (mutation 0,9 %
  vue mordre) ; anglais « +26% since 2020 ».
- **Copie commune** : publication faite depuis un worktree à l'état publié, hors du chantier « Budget 2027 » non commité
  (entrée du 02/10), puis fusion (`c80b6e0`, sans réécrire les quatre commits Wikidata locaux d'une autre session) et
  conflit de `update_dette_insee.py` résolu dans sa copie de travail (ses lignes de prévision + titre en gras) ;
  `--png` relancé. **Budget 2027 : publication laissée à sa session, décision de l'auteur.**

### 2026-10-04 (soir) — Livresque des mots : couverture MARINE retenue par l'auteur, posée sur le site

L'auteur retient finalement le recto marine (`Cover-Nouvelle-Livresque-01`, pièce archivée dans le dépôt du livre,
SHA-256 `7717843a…`) : le recto « papier » ressortait mal sur KDP. Master ×4 (Real-ESRGAN), sous-titre aligné sur la
fiche KDP, puis version 2:3 (fond marine prolongé) posée sur la fiche et les trois images de partage par
`scripts/og_couverture_livre.py` (témoin 0,34 / 0,41 / 0,45 niveau, seuil 3). Registre v1.22 : mention de la
couverture corrigée. Rien d'autre ne change (chiffres, pagination).

### 2026-10-04 — Livresque des mots, édition 2026 révisée : site mis à jour, COMMITÉ ET POUSSÉ avec la publication KDP

Registre v1.22 (`data/works.yaml`, source unique) : `corpus_stats` 4 656 citations / 1 387 voix (étaient 4 658 / 1 388 :
audit des citations, doublons réunis, graphies d'un même auteur rapprochées), pages 680 (étaient 694), `derniere_verif`
04/10. Fiche (`pages`, pied « chaque citation réexaminée », Kindle « index cliquable »), page Méthode et corpus (section
« L'édition 2026 : chaque citation réexaminée », 680 pages, date de vérification), `llms.txt`, navette Wikidata
(`03_books.yaml`, texte seulement : aucun geste sur Wikidata). Couverture : recto « papier » adopté par l'auteur, posé
sur la fiche et les trois images de partage par `scripts/og_couverture_livre.py` (témoin 0,59 / 0,66 / 0,80 niveau,
seuil 3). Build `$?` = 0, `check-all --ci` à 0 ; HTML construit : `numberOfPages` 680, « 4 656 citations », plus aucun
« 694 ». Poussé le 04/10 à la demande de l'auteur : relevé amazon.fr du jour, description révisée déjà en ligne, bloc
« pages » encore à 694 (traitement KDP en cours). Restent : navette Wikidata (680 p.), Open Library.

### 2026-10-03 (nuit) — « Générations futures » : contre-expertise PRO-20261003-195656 arbitrée et exécutée ; POUSSÉ (`fe064bf`, `9a36f66`, `577aacb`), déploiement et production vérifiés

Arbitrage `D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20261003-195656_arbitrage.md` : publier après corrections ;
4 bloquantes acceptées (2 avec modification), affirmations du contradicteur vérifiées à la source avant d'être retenues.
- B1 : plus jamais « financé » ; « À quoi les déficits ont correspondu dans les comptes » ; actifs « comptabilisés » ;
  Auerbach, Gokhale et Kotlikoff (1991) lus (fiche, 8 extraits vérifiés) et cités : composition comptable ≠ charge.
- B2 : patrimoine complet (N1N + N2N + BF90) : 37,1 → 25,0 % du PIB ; garde de sensibilité à l'année de départ.
- B3 : dernière observation État 57,5 % au T1 2026 (relevé AFT archivé, empreinte de l'image) ; gardes de
  transcription et de fraîcheur, vues mordre.
- B4 : figure S2 réduite à la Commission ; COR en paragraphe distinct, « ordre de grandeur, non une composante de S2 ».
- Non bloquantes : « principalement », contre-calcul descriptif, compensation (Banque de France), « convergent sur
  trois faits », paiements aux détenteurs, contre-population au-dessus de 30 points de besoin cumulé, anthropie, livre,
  cartouche « projections 2026 », docstring. 54 gardes ; build 0 ; `check-all --ci` 0 ; audit des liens 0 critique.
- Leçon transversale en candidate : `~/.claude/knowledge/candidates/garde-numerique-ne-valide-pas-une-interpretation.md`.

### 2026-10-03 (soir, suite) — « Générations futures » : témoin État rétabli par la règle constante « anti-robot → changer de canal »

Règle de l'auteur (`Downloads\Regle_constante.txt`, mémoire `feedback_anti_robot_changer_de_canal`) : la part non
résidente de la dette négociable de l'État avait été retirée après un refus de script. Rétablie : CSV de la page publique
Webstat (série DET, 1999-2025), téléchargé avec l'accord de l'auteur, archivé avec son empreinte, lu par le générateur ;
6 gardes de concordance avec la série BCE (52 au total). Table des pays : « au-delà du besoin » au lieu de parts > 100 %.
Défaut trouvé à la relecture du diff du premier commit et corrigé avant lui : continuations du `git add` de
`dette-monde.yml` écrites en `\n` littéraux (heredoc — récidive de la mémoire « texte avec `\` : Write/Edit »).

### 2026-10-03 (soir) — `/dette-publique-generations-futures/` refondue en ressource de données ; COMMITÉ, NON POUSSÉ

Demande de l'auteur (plan de diffusion d'octobre, § 5) : test décisif d'abord, sur les trois arguments de la page.
Test : `D:\PRO\06_PROMOTION\RECHERCHE_GENERATIONS_FUTURES_2026-10-03\test_decisif\` (protocole avant calcul, verdict) —
les trois arguments tombent, le troisième sous condition (cumul COR + risque santé de la Commission).
- `scripts/update_dette_generations.py` (Eurostat, BCE GFS, pièces DSM 2025 et COR 2026 dans `scripts/sources_generations/`
  avec SHA256SUMS) : 46 gardes, garde vue mordre (`--mutation-garde`), empreinte vue mordre ; témoin des ratios publiés,
  vu mordre au test (683 rejets sous mutation du PIB) ; 3 figures SVG + PNG, JSON, CSV long.
- Shortcodes `gen-val`, `gen-tableau` ; jetons `{gen.*}` dans `desc-figures.html` ; source « Eurostat et BCE » dans
  `dossier-dette.html` ; carte et vignette `og-dette-generations.jpg` (`og_dossier_dette.py --generations`, aussi dans `--monde`).
- Mise à jour : `dette-monde.yml` (générateur, openpyxl épinglé, sorties dans le `git add`) ; registre `data/sources_maj.json`
  (page et générateur sur `dette-monde`, ligne `dette-generations-pieces` pour les pièces à la main).
- Vérifié : build `$?` = 0, HTML relu (jetons résolus, JSON-LD FAQ et Dataset valides), `check-all --ci` à 0,
  `audit-liens-build.py` 0 critique, 390 px : figures et tableau tiennent (débordement résiduel de 15 px commun aux pages de
  référence, dû à la barre/à la mesure en iframe). Fiche D0 écrite. Contre-expertise de la page : à faire.

### 2026-10-03 (nuit, suite) — Barres de dossier posées par le gabarit, plus aucun appel manuel ; POUSSÉ (`b53ed8c`, déploiement vérifié)

Question de l'auteur : « l'ensemble est-il structurellement acquis pour que les prochains dossiers se structurent ainsi ? »
Réponse mesurée : non, deux trous silencieux — la barre dépendait d'un appel manuel `{{< dossier >}}` (une page qui
l'oubliait entrait dans la barre des autres sans la sienne ; la page du président n'en avait pas), et les thèmes SES
étaient écrits à la main dans `enseignants-themes` (un thème neuf aurait été compté dans l'index, absent de la barre).
- `partials/barre-auto.html` (appelé par `_default/list.html` et `premier-coup/list.html`) pose la barre de toute page
  qui déclare `ressource.bloc` : `barre-bloc.html`, `barre-discipline.html` (tout se déduit des pages et des
  `disciplines` de l'index), rien pour `barre: "propre"` (dette). Shortcodes `dossier` et `enseignants-themes` retirés
  avec leurs 17 appels ; libellés des thèmes SES dans `onglet` (dont `id: droit-a-l-erreur`).
- Mesure : HTML des 12 barres de référence identique avant/après ; essai sur copie du site avec trois pages témoins
  (2ᵉ page d'institutions, 4ᵉ thème SES, 1ʳᵉ page de Littérature) : barres et carte d'index suivent seules ; faute
  trouvée par l'essai et corrigée (« Une thème »). Avertissement de build si une page de bloc n'a pas d'`onglet.long`,
  vu mordre par mutation. Build 0, `check-all --ci` 0, audit des liens 0 ; mesure 13 pages × 7 largeurs inchangée.
- Limite déclarée : un nouveau dossier DE DONNÉES qui voudrait la barre dette complète (questions, source, prolongements)
  passe aujourd'hui par `barre-bloc` (onglets seuls) ; à généraliser le jour où il existe, pas avant.

### 2026-10-03 (nuit) — /ressources/ : un dossier par discipline dans « Pour enseigner » ; POUSSÉ (`5322c22`, déploiement vérifié)

Demande de l'auteur : « un seul dossier par matière, puis, une fois sur la matière, la page avec les onglets » — SES,
Littérature et Philosophie (à construire).
- Bloc `enseigner` : `disciplines` déclarées dans `content/ressources/_index.md` ; les trois pages SES déclarent
  `ressource.discipline: "ses"` et `ressource.theme`. `layouts/ressources/list.html` + partial `ressource-discipline.html` :
  une carte SES (thèmes comptés et nommés depuis les pages, vignette de la première page) qui ouvre `/enseignants/` ;
  Littérature et Philosophie grisées, sans lien. Les trois encarts par thème disparaissent de l'index.
- Adresse : `/enseignants/` reste l'adresse de la page (courriels aux lycées avec `?src=`, ancres publiées) ;
  `/enseignants/ses/` y renvoie (`aliases`). Chapô du bloc réécrit.
- Contrôles : build 0, `check-all --ci` 0, audit des liens 0 (116 pages) ; index regardé à 1 280, 390 et 320 px, sans
  débordement.

### 2026-10-03 (soir) — Une architecture de dossier pour tous les blocs de /ressources/ ; POUSSÉ (`d0b21c1`, déploiement vérifié)

Demande de l'auteur (03/10) : « pour chaque dossier, le même type d'architecture que pour Dette » ; « Pour enseigner »
en sous-dossiers SES, Littérature, Philosophie, chacun à onglets. Choix de l'auteur : discipline en tête et thèmes en
onglets ; Littérature et Philosophie « visibles, à venir » ; barre pour les blocs d'au moins deux pages.
- **Un organe** `layouts/partials/dossier-barre.html` dessine toutes les barres ; `dossier-dette.html` et
  `enseignants-themes.html` n'y préparent plus que leurs onglets. Barres dette avant/après : HTML identique (4 pages).
- **Shortcode générique** `{{< dossier >}}` : onglets = pages du même `ressource.bloc` (tri `rang`), pastille = intitulé
  du bloc dans l'index, libellés `onglet.long` / `court` / `long_en` ; page anglaise : panneau « In French » ; rien sous
  deux entrées. Posé sur Notions (6), Corpus (2), Guides (2), FR et les 4 pages EN. Pouvoir et institutions (1 page) :
  barre à sa deuxième page. Sans date (Hugo se replie sur la date de publication).
- **Enseignants** : pastille « Pour enseigner · SES », panneau « Autres disciplines » (Littérature, Philosophie grisées,
  sans lien, `is-avenir`) — exception voulue à « aucune catégorie vide », aucune URL vide publiée.
- Chapô « Pour enseigner » de /ressources/ ; promesse du livre et « s'arrête si… » réécrits (pages dette FR/EN) ; barre
  pleine largeur sur téléphone ; libellé court EN « Abroad ».
- Contrôles : build 0, `check-all --ci` 0, audit des liens 0 ; mesure 13 pages × 7 largeurs (1 280 → 320) : aucun
  débordement, aucun onglet coupé, actif visible ; ancres enseignants sous la barre. **Écart déclaré** : Notions (6
  onglets) défile à 390 px (433 px pour 358) — tenir sans défilement exigerait d'abréger les noms des concepts.

### 2026-10-03 (fin d'après-midi) — Miroir anglais : page /en/can-public-debt-come-down/ et barre anglaise ; NI COMMITÉ NI POUSSÉ

Demande de l'auteur (03/10) : « ajuster la version anglaise en miroir de la version française ».
- `scripts/update_dette_baisse.py` bilingue : un calcul, blocs `affichage` et `affichage_en` aux mêmes clés (contrôlé),
  figures `-en` au même dessin ; les figures françaises n'ont pas bougé d'un octet ; 51 gardes, une passe pour les deux langues.
- Page `content/dette-publique-peut-elle-baisser/_index.en.md` (traduction de la version française arbitrée) ; carte
  `og-dette-baisse-en.jpg` et vignette ; `baisse-val`, `baisse-tableau`, `desc-figures` choisissent le bloc de la langue.
- Barre anglaise : cinq questions (« Can it come down? ») et « Further topics », qui renvoie aux deux prolongements
  français, marqués « in French » et `hreflang="fr"` (libellés `dossier_dette_titre_en`, `dossier_dette_role_en`).
- Renvois anglais : « separate analysis » de la comparaison internationale et « Nothing about the future » du volet 1
  pointent vers la page ; pastilles ajoutées. Workflow `dette-monde.yml` et `data/sources_maj.json` complétés.
- Contrôles : build, `check-all --ci` (11/11 pages de données conformes), audit des liens à 0, balises de langue réciproques,
  barre anglaise mesurée de 1 280 à 390 px sans débordement ni onglet coupé (rangée naturelle de 868 px à 1 280 px).
- Non traduits, déclarés : les deux prolongements (collectivités : public français, exclusion déjà déclarée ; générations
  futures : à décider).

### 2026-10-03 (après-midi) — Barre du dossier dette « A+ v2 » CONSTRUITE en local ; NI COMMITÉE NI POUSSÉE

Décision de l'auteur (03/10) : « gris, construis A+ v2 ». Maquettes et trois avis arbitrés :
`D:\PRO\06_PROMOTION\MAQUETTES_BARRE_DOSSIER_DETTE_2026-10-03\`.
- `layouts/shortcodes/dossier-dette.html` réécrit : en-tête qui défile (pastille + source en GRIS, propre à la page) ;
  rangée collante de cinq questions sans numéros (« Peut-elle baisser ? » devient un onglet, FR seulement) ; filet puis
  « Prolongements » qui déplie un panneau ; les prolongements viennent du dépôt (`dossier_dette: prolongement`, tri
  par `ressource.rang`) ; nom accessible (libellé visible puis question, texte masqué) ; onglet actif recentré sur
  téléphone. Volet `collectivites` accepté comme ancien nom de `prolongement`.
- `assets/scss/_reutiliser.scss` : modificateur `.dossier-dette--v2` (la barre des enseignants garde l'organe
  d'origine) ; bascule vers les libellés courts sous 968 px de barre (rangée naturelle mesurée : 936 px, réserve 32 px) ;
  `.sr-only` ; marge d'ancre sous les barres collantes. `_print.scss` : l'en-tête s'imprime, la rangée non.
- Pages : « Peut-elle baisser » sort des prolongements de l'index (`rang: 35`, grille du dossier) ; « Générations
  futures » reçoit la barre et déclare `dossier_dette: prolongement` ; collectivités déclare de même (fichier qui porte
  aussi le travail non commité d'une autre session).
- Mesures (build de production, 9 pages × 7 largeurs de 1 280 à 320 px) : aucun onglet coupé, onglet actif visible
  partout, page sans débordement de 1 280 à 390 px ; impression conforme ; ancres dégagées (titre à 152 px sous 132 px
  de barres). `check-all --ci` et `audit-liens-build.py` à 0.
- Défauts trouvés en mesurant : (1) titre atteint par ancre caché sous les barres collantes, DÉJÀ EN LIGNE (178 px
  masqués) — corrigé ; (2) les textes masqués s'échappaient de la bande défilante et faisaient déborder la page à
  390 px — corrigé avant tout commit ; (3) à 320 px, le bloc du livre (`appel-livre`) déborde de 19 px sur les pages
  qui le portent, DÉJÀ EN LIGNE, hors de ce chantier — NON corrigé, point ouvert.
- Ouvert : sous-titres de l'index `/ressources/` (« Le dossier, en cinq pages » s'affiche ; le chapô du bloc Dette
  est dans un fichier d'une autre session) ; version anglaise de « Peut-elle baisser ».

### 2026-10-03 (matin, suite) — Avis entrant final arbitré et appliqué ; NI COMMITÉ NI POUSSÉ

Arbitrage `D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-10-03_Solution_Dette_arbitrage.md`. Addition
complète de la décennie dans le résultat et le résumé ; mécanisme exact dans la FAQ ; légende « S : déficits (+) ou
excédents (−) primaires » ; Belgique en addition observée ; programme grec jusqu'au 20/08/2018 (MES) ; décompte des
années au-dessus du repère (neuf de baisse sur onze) ; repli retitré et bornes « de 0 à moins de 2 % » ; limites en
quatre groupes ; bloc du livre réécrit ; carte « Les déficits ont pesé plus lourd ». 51 gardes ; build, `check-all --ci`,
audit des liens, 390 et 1 280 px à 0.

### 2026-10-03 (matin) — Contre-expertise de la page construite ARBITRÉE et corrections appliquées ; NI COMMITÉ NI POUSSÉ

Audit `PRO-20261003-064640` (clos), verdict « publier après corrections » ; arbitrage
`D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20261003-064640_arbitrage.md`. Cinq corrections bloquantes acceptées :
ratio et montant distingués dès le chapô (le montant de la dette n'a baissé dans aucun des trois pays en excédent) ;
allègement taux-croissance de 2016-2025 dit concentré en 2021-2023 ; sensibilité du groupe au seuil (80 et 100 %)
affichée après la figure ; solde stabilisant dit « hors autres ajustements » partout ; troisième barre « autres
ajustements » sur la figure des pays. Programmes d'assistance datés et sourcés (Commission européenne, lu le 03/10).
Générateur : 47 gardes, encours, sensibilité, classe 0-2 % du repli, contrôle de la dette de départ contre le volet 1.
Build, `check-all --ci`, audit des liens, 390 et 1 280 px à 0 ; mutations rejouées. Ouvert : la formule « s'arrête si
une phrase cessait d'être vraie » reste sur les autres volets ; la « méthode » promise par le bloc du livre n'est pas
vérifiée contre le livre.

### 2026-10-03 — Page `/dette-publique-peut-elle-baisser/` CONSTRUITE en local ; volet 1 corrigé (PIB, témoin) ; NI COMMITÉ NI POUSSÉ

Décision de l'auteur (02/10) : « construis la page autour du constat français ». Recherche, test décisif, contre-expertise
`PRO-20261002-195300` et arbitrage : `D:\PRO\06_PROMOTION\RECHERCHE_SOLUTIONS_DETTE_2026-10-02\`.

- **Page** `content/dette-publique-peut-elle-baisser/_index.md` (français seulement) : de 2016 à 2025, l'effet
  taux-croissance retire 15,1 points au ratio de dette, les déficits primaires en ajoutent 30,6 ; sept pays partis de
  plus de 90 % fin 2015 (désignés par une règle) ; solde primaire observé et solde stabilisant ; fenêtres européennes
  en repli. Jetons `{baisse.*}`, shortcodes `baisse-val` et `baisse-tableau`.
- **Générateur** `scripts/update_dette_baisse.py` : jeu `dette_baisse` (JSON, CSV long), trois figures SVG et PNG,
  37 gardes de prose, conservation des années-pays (805 = 795 + 10, motif par écart). Vus mordre : une garde
  (`--mutation-garde`) et le témoin (`--mutation-pib`). Carte et vignette : `carte_baisse` de `og_dossier_dette.py`.
  Câblé dans `dette-monde.yml` (après `update_dette_dynamique.py`, qu'il lit) et `data/sources_maj.json`.
- **Défaut du volet 1 corrigé** (`scripts/update_dette_dynamique.py`) : (1) le « témoin comptable » était
  algébriquement égal au résidu flux-stock, il ne pouvait rien rejeter ; remplacé par les ratios qu'Eurostat publie en
  % du PIB (tolérance 0,11 point, bloquant) ; (2) le PIB venait de `nama_10_gdp` en `CP_MEUR`, donc en écus avant 1999 :
  dette de 1995 à 57,5 % au lieu des 57,8 % publiés (et que `/cout-de-la-dette-publique/` affiche). PIB de la
  notification désormais (`gov_10dd_edpt1`, B1GQ). Chiffres affichés du volet 1 : départ 57,5 → 57,8 ; fin 115,7 → 115,6 ;
  hausse 58,2 → 57,7 ; ses gardes passent sans changement de prose. Phrases « seconde identité comptable » réécrites
  (FR et EN), figures et cartes régénérées.
- **Barre du dossier : cinquième onglet essayé, MESURÉ, retiré.** À 390 px le dernier onglet finit à 406 px ; à
  1 280 px les onglets recouvrent le badge de date. La page prend la barre sans onglet actif et se range dans
  « Prolongements du dossier » (`ressource.prolongement: true`) jusqu'à décision de l'auteur sur la barre.
- **Contrôles** : build de production (code 0), HTML relu (jetons résolus, FAQPage et Dataset valides), `check-all --ci`
  à 0, `audit-liens-build.py` à 0 critique, 390 et 1 280 px sans débordement après retrait de l'onglet.
- **Ouvert** : version anglaise (exclusion déclarée) ; pastille vers la page sur `/cout-de-la-dette-publique/` et
  `/qui-paie-la-dette-publique/` (la première porte le travail non commité d'une autre session) ; programmes
  d'assistance de la Grèce, de Chypre et du Portugal cités de mémoire, non relus à la source ; scénarios officiels et
  cadre juridique européen hors de cette page ; contre-expertise de la page construite ; `llms.txt`.

### 2026-10-02 — Module de mise à jour observé depuis GitHub ; exemplaire de consultation en bandeau, POUSSÉ

- **Témoin des détecteurs lancé depuis GitHub** (`gh workflow run maj-sources.yml -f essai=true`). Premier passage
  (run 37036775085) : échec sur `sies-licence` seul — l'archive publique a répondu 503 au serveur, et le témoin en
  concluait à un détecteur en panne ; les cinq autres vérifications passaient. Ticket n° 7 ouvert par le workflow.
- **Correctif `eda7ef1`** (`scripts/maj_sources.py`) : `http_archive`, trois essais espacés (0, 20, 60 s) ; si l'archive
  reste muette, verdict **non concluant**, distinct d'échec, avec avertissement dans le run et sans ticket. Mutations :
  archive forcée à 503 → 0 échec, 1 non concluant ; tableur différent → 1 échec. Second passage depuis GitHub
  (run 37037949152) : 0 échec, 0 non concluant. Ticket n° 7 fermé.
- **Aucune API pour les trois sources en fichier** (vérifié le 02/10 : plateforme ouverte du ministère — jeux
  Parcoursup seulement —, data.gouv, INSEE dont la page à adresse fixe est en retard d'une édition). Seul signal de
  parution lisible par machine : le flux des parutions de l'INSEE.
- **Reste à observer** : aucune édition nouvelle n'a encore été adoptée en conditions réelles (seule la réadoption
  d'une édition connue a été jouée). Première occasion : Insee Première sur l'empreinte, vers le 15/10/2026.
  **Rendez-vous Outlook posé au 19/10/2026, 9 h** (page à relire, lien des exécutions, commande de reprise) ; celui
  du 16/11 sur la note du SIES devient un contrôle du module, son corps le dit.
- **Exemplaire de consultation : bandeau `428e881`.** La ligne grise sous les liens du bloc `appel-livre` était trop
  peu visible (auteur, 02/10). Bandeau pleine largeur en pied du bloc, publics en surtitre, offre en texte plein,
  bouton au contour « Demander un exemplaire » ; « Acheter le broché » reste le seul bouton plein. Six pages
  françaises, aucune page anglaise ; 1 280 et 390 px sans débordement, rendu regardé ; `check-all --ci` à 0 ;
  déploiement vérifié sur `/dette-publique-collectivites-locales/`. L'encart `consultation` des dix pages sans bloc
  d'achat est inchangé.
- **Chemins** : `scripts/maj_sources.py` ; `layouts/shortcodes/appel-livre.html`, `assets/scss/_components.scss` ;
  `CLAUDE.md` (mot « bandeau ») ; cette entrée seule.

### 2026-10-02 — Module de mise à jour des données : registre, script, workflow quotidien, POUSSÉ

Décision de l'auteur (02/10 au soir) : « construis le module de mise à jour ». Règle écrite au `CLAUDE.md`, section
« Module de mise à jour des données ».

- **Registre** `data/sources_maj.json` : sept sources (trois en fichier servies par le module, trois à API servies par
  leurs workflows `dette-*.yml`, une à la main, déclarée). Les trois générateurs des enseignants y lisent leur édition.
- **Script** `scripts/maj_sources.py` : `etat`, `detecter`, `integrer`, `essai`, `sorties`, `controle`. Détecteurs :
  note du SIES par l'archive publique de sa page ; fiches de l'État de l'enseignement supérieur par l'adresse de
  l'édition, validée sur le titre du tableau ; Insee Première par la page annuelle du SDES puis le flux des parutions.
- **Workflow** `.github/workflows/maj-sources.yml` : `integrer` chaque jour à 06:40 UTC, `essai` chaque lundi, portes
  bloquantes, commit des sorties listées par le registre, déploiement, un seul ticket ouvert en cas d'échec.
  En service depuis le push.
- **Pages sans rien en dur** : nombre de cohortes en lettres, première cohorte comparable, dates de téléchargement,
  millésimes comparés dans l'ordre du temps. La garde « trois cohortes » devient « au moins trois ».
- **Mesuré** : `essai` : six vérifications sur six (la cohorte 2023 du SIES et le fichier de l'INSEE retrouvés octet
  pour octet, le tableau 13.03 identique). **Adoption rejouée de bout en bout** : cohorte 2023 retirée du registre et
  de l'archive, `integrer` l'a retrouvée, archivée, inscrite, a relancé les générateurs ; tableur, registre et sorties
  identiques à l'état d'origine. **Refus rejoué** : pièce déjà présente, arrêt, registre remis dans son état d'avant.
  `check-all` complet à 0 (dix contrôles, dont le nouveau), build et audit des liens à 0.
- **Défaut trouvé par le témoin** : sur ce poste, Python refusait le certificat du site du SDES que le système
  accepte ; repli sur curl, sans jamais désactiver la vérification. Une panne de réseau n'est plus lue comme « pas
  encore parue ».
- **Limites** : la note du SIES dépend du délai de l'archive publique ; le filtrage du flux de l'INSEE par titre ne se
  prouve qu'un jour de parution réelle (`integrer --publication <adresse>` en secours) ; le comportement depuis les
  serveurs de GitHub a été observé ensuite (entrée ci-dessus : un échec sur 503 de l'archive, corrigé).
- **Chemins** : `data/sources_maj.json`, `scripts/maj_sources.py`, `.github/workflows/maj-sources.yml`,
  `scripts/check-all.py`, les trois `scripts/generer_*` des enseignants, `content/enseignants/ecole-et-parcours/_index.md`,
  `content/enseignants/environnement/_index.md`, leurs trois jeux `data/` et `static/` (jetons ajoutés), `CLAUDE.md` ;
  cette entrée seule.

### 2026-10-02 — Troisième thème des enseignants : Environnement (empreinte carbone) ; STOP levé, POUSSÉ

Décisions de l'auteur (02/10 au soir) : construire le thème, **lever le gel des pages** (« on construit un site
performant, point »), mettre en ligne dès que prêt. Contenu arbitré :
`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-10-02_Enseignants_Theme3_Exemplaires_arbitrage.md`.

- **Page** `/enseignants/environnement/` : activité « Émissions françaises et empreinte carbone : pourquoi deux
  totaux ? » (`#terminale-deux-totaux`), cinq questions, corrigé, méthode, encart de consultation d'*ANTHROPIE*
  (façade `ressources-offertes/anthropie-enseignants.md`). Troisième onglet de la barre `enseignants-themes`.
- **Générateur** `scripts/generer_empreinte_carbone.py` : fichier de l'Insee Première n° 2077 archivé (empreinte
  vérifiée), trois témoins (totaux recomposés, série longue contre décomposition, accord des deux tableaux), huit
  gardes ; mutation réelle rejouée, pièces restaurées. 2024 : 404 Mt et 563 Mt ; importations 284 Mt, 50 %.
  Sorties : `empreinte_carbone.json` et `.csv`, `empreinte-carbone-deux-totaux.svg` et `.png`. Shortcodes
  `empreinte-val`, `empreinte-tableau`. Carte de partage et vignette par `scripts/og_enseignants.py`.
- **Erreur évitée grâce à la contre-expertise** : mon dossier citait l'édition 2024 de la série (644 Mt en 2023,
  importations +13 %) ; l'édition 2025 révise à 583 Mt et +2 %. Tout vient désormais d'un seul fichier.
- **Impression** : plus de page blanche en fin de fiche (`_enseignants.scss`). Six fiches : 1, 1, 1, 2, 2 et 1 page.
- **Mesuré** : build `$?` = 0 ; `check-all --ci` à 0 ; audit des liens à 0 (113 pages) ; barre à trois onglets sans
  débordement à 1 280 et 390 px ; ancre dégagée (192 px contre 178) ; index `/ressources/` : trois encarts.
- **Piège rencontré** : une page datée du lendemain n'est pas construite par Hugo, sans erreur (date ramenée au jour).
- **Mise à jour** : édition annuelle de mi-octobre, qui révisera les années antérieures ; à la main en attendant le
  module de mise à jour voulu par l'auteur.
- **Chemins** : `content/enseignants/environnement/`, `content/enseignants/_index.md`,
  `content/ressources-offertes/anthropie-enseignants.md`, `layouts/shortcodes/enseignants-themes.html`,
  `empreinte-val.html`, `empreinte-tableau.html`, `scripts/generer_empreinte_carbone.py`, `scripts/og_enseignants.py`,
  `scripts/sources_enseignants/` (deux pièces, `SHA256SUMS`), `data/empreinte_carbone.json`, `static/empreinte_carbone.*`,
  `static/img/empreinte-carbone-deux-totaux.*`, `static/images/og-` et `vig-empreinte-carbone.jpg`,
  `assets/scss/_enseignants.scss`, `CLAUDE.md` ; cette entrée seule.

### 2026-10-02 — « École et parcours » : seconde activité « Après le bac, les mêmes voies pour tous ? », POUSSÉ

Issue de deux avis externes arbitrés (`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-10-02_Ecole_Parcours_Graphe_supplementaire_arbitrage.md`,
tours 1 et 2). Premier objectif du chapitre (accès à un type de formation) ; l'activité sur la licence garde le second.

- **Générateur** `scripts/generer_acces_superieur.py` : lit trois fiches officielles archivées dans
  `scripts/sources_enseignants/` (*État de l'enseignement supérieur* n° 18, fiches 13 et 09 ; n° 19, fiche 13),
  empreintes vérifiées. Bacheliers 2023 (même année que la cohorte de la licence), six catégories d'origine, quatre
  destinations à 100 % ; témoins : millésime 2024 (dérive maximale 1,2 point) et série du baccalauréat. Douze gardes ;
  l'une a mordu à l'écriture sur une affirmation fausse de ma part (« quatre catégories sur six » : cinq). Mutation
  réelle rejouée (empreinte, puis quatre gardes au moins), pièces restaurées.
- **Sorties** : `data/` et `static/acces_superieur.json`, `static/acces_superieur.csv`,
  `static/img/acces-superieur-origine.svg` et `.png`. Shortcodes `acces-val`, `acces-tableau`.
- **Page** : fiche `#terminale-apres-le-bac` placée avant la fiche licence ; introduction, méthode et front matter
  adaptés (deux activités).
- **Mesuré** : build `$?` = 0, aucun jeton non résolu ; `check-all --ci` à 0 ; audit des liens à 0 ; ancre dégagée
  (192 px, éléments collants à 178) à 1 280 et 390 px, sans débordement ; impression : deux pages par fiche, ni
  corrigé, ni autre fiche, ni encart.
- **Non fait** : série longue (deux millésimes seulement) ; la ressource d'accompagnement Éduscol du chapitre (403).
- **Chemins, pour le `git add`** : `scripts/generer_acces_superieur.py`, les trois fiches `eesr1*.html` et
  `SHA256SUMS` de `scripts/sources_enseignants/`, `data/acces_superieur.json`, `static/acces_superieur.json`,
  `static/acces_superieur.csv`, `static/img/acces-superieur-origine.svg` et `.png`, `layouts/shortcodes/acces-val.html`,
  `layouts/shortcodes/acces-tableau.html`, `content/enseignants/ecole-et-parcours/_index.md` ; cette entrée seule.

### 2026-10-02 — Exemplaire de consultation généralisé aux ressources ; carte de partage « École et parcours », POUSSÉ

- **Décision de l'auteur** (02/10) : généraliser l'exemplaire de consultation aux ressources (volume par le guichet,
  crédibilité auprès de la presse, de la recherche, des responsables publics et des associations). Ma recommandation
  d'un essai sur une seule page est écartée.
- **Ligne dans `appel-livre`** (six pages françaises qui portent un bloc d'achat, dont la page non publiée d'une autre
  session) ; **shortcode `consultation`** en fin de dix pages sans bloc d'achat : `boucle-anthropique`,
  `communs-negatifs`, `dette-technologique`, `effet-rebond`, `glossaire`, `registre-des-couts-deportes` (*Anthropie*),
  `comment-lecriture-a-transforme-la-pensee` (*L'Odyssée des idées*), `dette-publique-generations-futures` (*Dette
  publique*), `reversibilite-sociale`, `premier-coup` (*La Société du premier coup*). Publics dans
  `partials/consultation-publics.html` ; style dans `_components.scss` ; règle au `CLAUDE.md`.
- **Carte de partage** `scripts/og_enseignants.py` → `static/images/og-parcours-licence.jpg` et `vig-…`.
- **Mesuré** : build `$?` = 0, `check-all --ci` à 0, audit des liens à 0 ; 12 pages avec encart, 6 avec la ligne,
  aucune page anglaise ; 1 180 et 390 px sans débordement ; rendu regardé.
- **Non fait** : volume du stock (le guichet dit seulement « disponible ») ; exclusions : `chercheur-independant`
  (aucun livre lié), pages anglaises (guichet Amazon.fr).
- **Chemins, pour le `git add`** : `layouts/shortcodes/appel-livre.html`, `layouts/shortcodes/consultation.html`,
  `layouts/partials/consultation-publics.html`, `assets/scss/_components.scss`, les dix `content/<page>/_index.md`
  ci-dessus, `scripts/og_enseignants.py`, `static/images/og-parcours-licence.jpg`, `static/images/vig-parcours-licence.jpg`,
  `content/enseignants/ecole-et-parcours/_index.md`, `CLAUDE.md` ; cette entrée seule.

### 2026-10-02 — Couche enseignants : une page par thème, exemplaire de *La Société du premier coup*, POUSSÉ

Décisions de l'auteur après contre-expertise (`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-10-02_Enseignants_Structure_arbitrage.md`) :
structure C, navigation « École et parcours », mise en ligne au plus tard le 6/10, rien du 8 au 13/10.

- `/enseignants/` redevient la page du thème dette (titre d'origine, accordé à la campagne des 180 lycées) ; l'activité
  licence passe à `/enseignants/ecole-et-parcours/` (titre : la question de l'auteur) avec sa méthode et son encart.
- Shortcode `enseignants-themes` (classes `dossier-dette*`, aucune feuille nouvelle) ; `#droit-a-l-erreur`,
  `#terminale-licence` et `#fiche-licence` renvoient à la page fille, paramètres conservés ; sans script, l'ancre mène
  au lien de la barre. `_default/list.html` : la section enseignants ne liste pas ses pages filles.
- Façade `ressources-offertes/premier-coup-enseignants.md` ; `facade: "enseignants"` retire « Faire circuler ce
  livre » des DEUX façades (celle du livre sur la dette comprise). Stock relevé au guichet le 02/10 : disponible
  (booléen, volume inconnu).
- `_enseignants.scss` : marge d'arrivée par ancre sous les éléments collants. Figure : adresse du cartouche mise à jour.
- **Mesuré** : build `$?` = 0, `check-all --ci` à 0, audit des liens à 0 (111 pages) ; 18 arrivées par ancre (9 ancres,
  1 280 et 390 px) : titre à 192 px, éléments collants à 178 px ; redirections avec et sans paramètre ; retour arrière ;
  impressions : 1, 1, 1 et 2 pages, ni barre ni encart ; index `/ressources/` : deux encarts.
- **Non fait** : carte de partage propre à la page fille (elle emploie le PNG de la figure) ; volume du stock.
- **Chemins, pour le `git add`** (l'arbre porte le travail d'autres sessions) : `content/enseignants/`,
  `content/ressources-offertes/premier-coup-enseignants.md`, `content/ressources-offertes/dette-publique-enseignants.md`,
  `layouts/shortcodes/enseignants-themes.html`, `layouts/_default/list.html`, `layouts/ressources-offertes/single.html`,
  `assets/scss/_enseignants.scss`, `scripts/generer_parcours_licence.py`, `data/parcours_licence.json`,
  `static/parcours_licence.json`, `static/img/parcours-licence-devenir.svg` et `.png`, `CLAUDE.md` ; cette entrée seule.

### 2026-10-02 — Budget 2027 : prévision du Gouvernement sur `/cout-de-la-dette-publique/`, mesures sur `/dette-publique-collectivites-locales/`, COMMITÉ ET POUSSÉ le 04/10 après vérification (`d8c40a4`, déploiement vert, pages relues en production)

**Vérification du 04/10 (autre session, à la demande de l'auteur)** : avis du Haut Conseil retéléchargé, empreinte
identique à l'archive ; 79,2, 91, 2,9 points, 119,3 et 121,7 %, révision de 3,0 points relus p. 37, 38 et 47 ; montants
des collectivités relus dans les pages archivées (2,5 ; 2,1 ; +150 M€ ; 0,6 ; 0,7 ; 0,3 ; 43 096 363 228 €) ; somme 6,2.
**Corrigé** : la figure affichait « 91,0 » quand la source écrit « 91 » (le Gouvernement annonce 91,2) — elle affiche
désormais la précision de la source. Contrôles sur l'état exact commité (copie isolée) : générateurs `--check`,
`check-png-dette` 12/12, `check-all --ci`, build, `audit-liens-build` (117 pages, 0 défaut).

Programme de promotion de l'auteur, opportunités 1 et 2 (`D:\PRO\06_PROMOTION\REGISTRE_OPPORTUNITES_RESSOURCES.md`) ;
fiches D0 dans la feuille de route GEO. Sources lues dans le texte le 02/10 : projet de loi de finances pour 2027
(n° 3210, déposé le 01/10), avis n° 2026-5 du Haut Conseil des finances publiques.

- **Coût de la dette (FR et EN)** : `data/trajectoire_plf2026.json` renommé `data/trajectoire_plf.json` (un rôle, non un
  millésime ; l'édition précédente y descend). Paragraphe « Ce que prévoit le Gouvernement » nourri par dix jetons
  `prev_*` ; figure de la charge prolongée en pointillés jusqu'à 2027 ; étiquette de la figure longue tirée de l'édition.
  Le fichier est désormais **requis** (la prose le cite). Gardes vues mordre par mutation : prévision relevée, charge
  prévue au-dessus de l'observé, année manquante, page qui ne cite plus la source ; arrêt aussi quand l'année 2026 devient
  observée (paragraphe à réécrire). La prévision ne se soustrait pas d'une observation d'Eurostat (bases 2025 différentes).
- **Collectivités** : section `#projet-de-loi-de-finances`, tableau `coll-tableau "plf"`, question ajoutée à la FAQ,
  lignes au CSV. Montants relus par motif dans `scripts/sources_collectivites/plf_collectivites.json` (pages archivées
  des deux PDF, empreinte contrôlée ; geste annuel : `archiver_plf.py`). 45 gardes (8 nouvelles), dont deux témoins entre
  sources (contribution progressive et FCTVA chiffrés de même par le projet et par le Haut Conseil) ; six vues mordre.
- Build de production, `check-all --ci`, `audit-liens-build.py`, `check-png-dette.py` à 0 ; 390 px mesuré sur les deux
  pages (aucun débordement, le tableau défile dans son cadre).
- **Réexamen dû** : au vote de la loi de finances, au plus tard le 01/12/2026 — la section collectivités porte les
  montants d'un projet. Rapport économique annexé au projet de loi : absent du dossier de l'Assemblée le 02/10, à
  confronter quand il paraît. Texte alternatif de la figure de la charge : deux nombres y restent écrits en dur
  (antérieur à ce chantier).
- Fichiers d'autres sessions, non touchés : `_page-common.scss`, `content/ressources/_index.md`, page et données
  `pouvoirs-du-president…`.

### 2026-10-02 — `/enseignants/` : quatrième activité de SES (chapitre École), contre-expertise arbitrée, POUSSÉ

Section « Avons-nous tous le même droit à l'erreur ? » (`#droit-a-l-erreur`), fiche « Après une première année de
licence : les mêmes suites pour tous ? » (`#terminale-licence`). Décisions de l'auteur du jour : figure propre à la
page, question en titre de section et fiche descriptive, titre de page élargi, construction sur la cohorte 2023,
exception au gel étendue à cette activité.

- **Générateur** `scripts/generer_parcours_licence.py` : lit trois tableurs du SIES archivés dans
  `scripts/sources_enseignants/` (empreintes vérifiées), trois témoins (taux publiés recalculés, conservation du
  périmètre, résidu des quatre devenirs), quatorze gardes de prose. Sorties : `data/` et `static/parcours_licence.json`,
  `static/parcours_licence.csv`, `static/img/parcours-licence-devenir.svg` et `.png`. Shortcode `licence-val`.
- **Mutation rejouée** : tableur modifié sans toucher l'empreinte, arrêt sur l'empreinte ; empreinte mise à jour, arrêt
  sur trois gardes de prose ; pièces restaurées, `sha256sum -c` à 0 écart.
- **Mesuré** : build de production `$?` = 0, aucun jeton non résolu, JSON-LD valide ; `check-all --ci` à 0 ;
  `audit-liens-build.py` à 0 sur le build neuf ; 390 px sans débordement ; impression de la fiche seule : corrigé,
  autres fiches et encart du livre absents, deux pages A4.
- **Contre-expertise arbitrée le même jour** (`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-10-02_Activite_SES_Licence_arbitrage.md`) :
  « publier après corrections », appliquées. Corrigés 4, 5 et 6 réécrits ; figure « Non retrouvés », définitions au
  cartouche ; shortcode `licence-tableau` ; `_enseignants.scss` : impression d'une fiche sur toute la largeur (licence
  2 pages, les trois autres 1 page, mesuré) ; gardes ramenées à treize (deux sans qualificatif à garder retirées, une
  remplacée) ; ressource d'accompagnement Éduscol archivée. Contrôles rejoués à 0.
- **Non fait** : relecture par un enseignant ; impression sur papier et sous Firefox.
- **Mise à jour** : édition du SIES de novembre 2026, à la main (pas de workflow possible : ni API ni adresse stable).
- **Chemins de l'activité, pour le `git add`** (l'arbre porte aussi le travail non commité d'une autre session) :
  `content/enseignants/_index.md`, `layouts/shortcodes/licence-val.html`, `scripts/generer_parcours_licence.py`,
  `scripts/sources_enseignants/`, `data/parcours_licence.json`, `static/parcours_licence.json`,
  `static/parcours_licence.csv`, `static/img/parcours-licence-devenir.svg`, `static/img/parcours-licence-devenir.png`,
  `layouts/shortcodes/licence-tableau.html`, `assets/scss/_enseignants.scss`, `CLAUDE.md` ; dans `PROJECT_STATUS.md`, cette entrée seule.

### 2026-10-01 — Page `/a-propos/` accordée (variante A) et trois corrections de contenu, POUSSÉ

Les deux murs (livres avec leur ligne d'accroche, presse avec une tuile par texte) restent tels quels. En-têtes de
section courts sur filet bleu (comme Ressources, Série AWP ; ancres publiées conservées, FR/EN) ; identifiants en
pastilles (shortcode `identifiants`, les cinq du bandeau de l'accueil, source `data/author.toml`) ; **repères comptés
au build** (shortcode `reperes-auteur` : 8 working papers à DOI, 6 livres dont 4 du corpus, 20 textes publiés, 12
revues et journaux) ; working papers en registre citable — numéro, titre, date, DOI — (`partials/awp-list.html` réécrit
sur les classes du registre de l'accueil ; `.awp-list-compact` retiré) ; bouton « Me contacter ».
**Corrections validées par l'auteur** : (1) ligne de *Promesses* du mur : « et après, *distinguer* qui n'a pas pu de
qui n'a pas essayé » (le verbe manquait ; l'anglais « tell … who could not from who did not try » était correct) ;
(2) « Parution le 22 septembre 2026 » / « Published 22 September 2026 » retiré (livre paru : « 284 pages ») ;
(3) second groupe de livres nommé « Autres ouvrages » / « Other works » sur À propos et l'accueil, comme /livres/.
0 débordement à 390 et 1 280 px. `hugo --minify` 0, `check-all --ci` 0, `audit-liens-build` 0 critique.

### 2026-10-01 — `/ressources/` accordée aux pages refaites (variante B, registre à filets), POUSSÉ

Ressources, refaite en premier, gardait douze cartes crème et des blocs ouverts par un grand titre à filet. Accord avec
Série AWP et Publications (le plein pour les objets, le filet pour ce qui structure, le blanc pour le reste) : en-tête
de bloc = intitulé court + phrase en italique au-dessus d'un filet bleu (`section-title`, exempté du grand titre) ;
entrées hors dossier = lignes à filets sur deux colonnes, sans fond. Seul « plein » de la page : le dossier de
données (vignette blanche, texte teinté, inchangé) ; encart « Pour enseigner » inchangé. Même composant sur l'accueil :
la carte du Registre des coûts déportés y devient une entrée sur fond blanc. 0 débordement à 390 et 1 280 px (FR, EN,
accueil). `hugo --minify` 0, `check-all --ci` 0, `audit-liens-build` 0 critique.

### 2026-10-01 — Page `/publications/` : chronologie filtrable (variante B), POUSSÉ — fin de la refonte des pages

Les 20 publications en entrées compactes, groupées par mois : petite tuile de revue (classes `pub-thumb`, partagées
avec le mur presse d'À propos — vérifié inchangé, 3 682 px et tuiles 189×107 en ligne comme en local), revue et date,
« revue académique » sur les quatre textes `source_type: Académique`, titre vers l'article, chapô, **thèmes déduits
des AWP** déclarés (`data/themes_publications.yaml` : AWP-03 Dette publique 8, AWP-06 Numérique 7, AWP-04 Énergie 5,
AWP-02 Longue durée 3 ; plusieurs par texte), « Prolonge : » et DOI conservés. « Où ces textes ont paru » : revues et
nombres, dérivés. **Filtres par thème** (script de la page ; sans script tout reste visible). Deux paragraphes
d'introduction repliés (« Trois chantiers »). Ids `#<slug>` conservés (visés par le mur presse).
`publication-card.html` retiré avec ses styles de carte. **Défaut vu au contrôle** : `display: grid` des entrées
l'emportait sur l'attribut `hidden` du filtre — entrées comptées cachées, affichées à l'écran ; corrigé et mesuré
(5 entrées « Énergie » réellement affichées). Ma maquette disait à tort que les liens « Prolonge » ne s'affichaient
pas : ils s'affichaient, ils sont gardés. 7 518 → 6 252 px à 1 280 px ; 0 débordement à 390 px.
`hugo --minify` 0, `check-all --ci` 0, `audit-liens-build` 0 critique.

### 2026-10-01 — Page `/quest-ce-que-lanthropie/` (variante B) ; défaut du contrôle typographique corrigé, POUSSÉ

Texte de la page inchangé ; gabarit propre (`layouts/quest-ce-que-lanthropie/list.html`). En tête : la phrase
(définition canonique via le partial single-source, « proposée par » déplacée de la section Définition, mot pour
mot) ; l'encadré **« Ce que l'hypothèse affirme — et ce qu'elle n'affirme pas »** (front matter `frontiere`, FR/EN,
huit lignes tirées de la page, chacune liée à sa section ; soumis à l'auteur sur maquette, validé) ; sommaire en
pastilles **déduit des titres** (`.Fragments`). Trois questions en grand. Notions voisines (6 FR, 7 EN) en
`<details>` sous un titre « Notions voisines » sans compte en dur ; chaque ancienne ancre ouvre sa notion (script de
la page, vérifié dans le navigateur, adresse encodée comprise). « Explorer le cadre » : la liste des huit AWP
devient la frise de l'arc, lue dans `/serie-awp/` (shortcode `arc-awp`, source unique). 7 757 → 6 407 px à 1 280 px.
**Défaut corrigé dans `scripts/check-typo-fr.py`** : ses jetons `\x00N\x00` laissaient un chiffre placé entre deux
balises (`<span>1</span>`) former un faux jeton, et la restauration y injectait une autre zone — rendu « non
conclu », bloquant au déploiement (fail-safe : rien n'était écrit). Jetons à bornes distinctes `\x00N\x01` ; témoin :
le cas réel passe, un texte synthétique au même piège est restauré à l'octet et sa vraie faute est corrigée.
`hugo --minify` 0, `check-all --ci` 0. **Premier déploiement bloqué** par l'audit des liens (`audit-liens-build.py`, étape bloquante du workflow, non
lancée en local) : ancre encodée `#d%c3%a9finition` jugée sans cible ; ancres désormais écrites telles quelles
(`safeHTMLAttr`). Avant tout push : build, `check-all --ci` **et** `audit-liens-build.py` sur le build.

### 2026-10-01 — Page `/serie-awp/` : l'arc de la série comme structure (variante B), POUSSÉ

L'arc rédigé par l'auteur (fonder, déployer, appliquer, retourner, formaliser, mesurer) passe de la liste à puces du
texte au front matter `arc:` des index FR/EN — source unique de la frise et du classement. Frise de six étapes
cliquables, puis chaque papier sous son étape avec la phrase de l'arc, mot pour mot. **Garde vue mordre** : AWP-05
retiré de l'arc → build arrêté (« figure 0 fois… attendu : 1 ») ; restauré. Entrée (`awp-entree.html`, remplace
`awp-card.html`, retiré avec ses styles et `.awp-grid`) : titre en lien, sous-titre, date, JEL, **résumé complet**
(coupé à 180 signes avant), DOI, Lire, PDF, Zenodo, **citer à un clic** (BibTeX, RIS, EndNote, exports déjà produits
par chaque page AWP). Hauteur 3 815 → 4 315 px : le surcroît est celui des résumés complets, voulu. 0 débordement à
390 et 1 280 px. `hugo --minify` 0, `check-all --ci` 0.

### 2026-10-01 — Page `/livres/` refaite (variante B), POUSSÉ

Maquette choisie par l'auteur, avec sa consigne : autres ouvrages de **même taille** que le corpus hors fondateur.
« Par où commencer ? » (quatre lignes, front matter `commencer:` des index FR/EN, slug → titre et lien de la fiche,
slug inconnu = build arrêté) ; ANTHROPIE en grand (argument, autre édition via `.Translations`) ; les cinq autres en
cartes de même taille (couvertures 150 px mesurées), achat **dans** la carte. Étiquette d'axe par livre du corpus
(`axe_cadre`, `axe_cadre_en`, source citée en commentaire de chaque fiche ; Promesses : « Rencontre le cadre sans le
tester »). Réutilisés : `book-cover`, `preuve-sociale` (note datée, « Nouveauté » sous 10 avis — page FR seulement,
libellés français), `amazon-button` (Attribution, autres pays). Nouveau partial `livre-carte.html` ; `livre-card.html`
et ses styles retirés (seul `.livre-card__isbn` reste, utilisé par la fiche). 5 541 → 3 357 px à 1 280 px ; 0
débordement à 390 px FR et EN. `hugo --minify` 0, `check-all --ci` 0.

### 2026-10-01 — Accueil refait (maquette v4), Promesses dans le corpus anthropique, POUSSÉ

Sur deux avis externes arbitrés (`ARBITRATIONS\ENTRANTE_2026-10-01_Design_site_arbitrage.md`,
`…_Design_accueil_v2_arbitrage.md`) et la maquette v4 validée par l'auteur. **Ordre** : bandeau → trois axes →
frontière → « Suivre les coûts » (cartes de /ressources/, sans description ; « L'hypothèse à l'épreuve » refusé pour
intégrité) → AWP (vedette = numéro le plus élevé, registre sans DOI ni PDF) → « Les livres » (corpus `serie:
"anthropie"` en grand, autres livres 27 % plus petits, **aucun lien d'achat**, décision D2 de l'auteur) → « Dans les
revues et la presse intellectuelle ». Accueil : 9 308 → 5 543 px à 1 280 px. Styles retirés des sections remplacées
(`.home-corpus`, `.corpus-*`, `.corpus-latest`, accueil de `_ressources-index.scss`).
**Promesses** : `serie: "anthropie"`, après ANTHROPIE (weights 2/3/4). La note du 20/09 (« ne se réclame nulle part du
cadre ») était fausse : « Note de l'auteur », § « D'où vient l'anthropie, et pourquoi ce livre ne l'a pas testée »,
vérifié dans l'EPUB en vente (SHA-256 `6315fcb4…`). Présenté comme rencontrant des figures du cadre « sans prétendre
les mesurer ». Compteur 3 → 4 : bandeau FR/EN, /livres/ FR/EN, À propos FR/EN, `llms.txt`, `works.yaml` v1.21 ;
description EN de /books/ corrigée (annonçait cinq livres). Titre presse d'À propos aligné, ancres conservées.
**Défaut en ligne corrigé** : `main li { padding-left: .6em !important }` creusait 9,6 px entre la bordure d'une carte
de /ressources/ et sa vignette, et décalait pastilles et registres ; exemption des listes-composants dans
`_typography.scss`. Mesuré : 0 débordement à 390 et 1 280 px (accueil, /ressources/, /enseignants/).
`hugo --minify` 0, `check-all --ci` 0 (le contrôle des compteurs a mordu sur À propos avant correction).

### 2026-10-01 — Liens visibles, pastilles, encart d'exemplaire, index `/ressources/` hiérarchisé, POUSSÉ

Quatre commits, chacun sur maquette choisie par l'auteur, déployés et relus en ligne.
- `5baeaf0` — **liens** : la règle globale `a` donnait au lien la couleur des titres (1,14:1 contre le texte, soulignement
  à 18 %) ; bleu `--color-link` `#3A5C8F` + soulignement. Relevé sur 16 pages : seuls des liens de contenu changent.
  Shortcode **`pastilles`** (énumération de pages ; garde vue mordre) sur `/enseignants/` et les lignes « Dans le
  dossier » de Pourquoi et Et ailleurs, FR et EN ; renvoi manquant vers Pourquoi ajouté sur Et ailleurs.
- `4edd341` — shortcode **`exemplaire`** : encart « Exemplaire de consultation » avec couverture sur `/enseignants/`,
  ancre `#exemplaire` conservée, masqué à l'impression (garde vue mordre).
- `b6b3f00` — **défaut en ligne** : sur `/ressources/` et `/en/resources/`, la description de « Combien coûte » affichait
  ses jetons bruts (`{dette.interets_mdeur}`…) ; passée par `desc-figures.html`. **Index hiérarchisé** : sommaire en
  pastilles, cartes cliquables, pages `donnees:` en grille « Le dossier, en N pages », encart `ressource.encart`.
  `og_dossier_dette.py` produit aussi des vignettes `vig-*.jpg` sur fond blanc (cartes de partage inchangées à
  l'octet) ; `dette-monde.yml` les ajoute à son `git add`.
- `9434b5b` — partie texte des cartes du dossier teintée `--color-dossier-tint` `#EBEFF5`. Règle étendue aux
  ressources à venir : critère 7 bloquant de `check-ressource-modele.py` (vignette exigée ; vu mordre) et section
  « Modèle d'une ressource » du `CLAUDE.md`.

Chaque commit : `hugo --minify` 0, `check-all --ci` 0, rendu mesuré à 390 et 1280 px. **Reste ouvert** : les
sous-titres d'un bloc mixte sont rédigés pour le bloc Dette ; un autre bloc mixte appellera les siens, déclarés dans
`content/ressources/_index*.md` (fichier modifié en ce moment par la session « pouvoirs du président »).

### 2026-09-30 — `/enseignants/` corrigée avant le pilote (avis entrant « Enseignants »)

Arbitrage `ENTRANTE_2026-09-30_Enseignants_arbitrage.md`. Deux défauts graves corrigés : Première, encadré « Du
programme au document » (budget de l'État ≠ administrations publiques ≠ solde primaire) et corrigé réécrit ; question 3,
« quatre contributions », pas « trois termes ». Aussi : 87 % verrouillé (« hausse nette… dans cette décomposition
comptable »), convention de la dette de départ dite (encours de fin N-1 / PIB N, écart avec le ratio officiel expliqué),
« valeur de référence de 60 % inscrite dans les traités » et réforme de 2024 au corrigé, réserve flux-stock sur r − g,
« Terminale, justice sociale » avec un lien au programme décrit sans citer un objectif non relu, livre après « Méthode et
sources » et hors impression, titre et meta centrés sur la dette, licence précisée. **Test d'impression réel** (Chrome
sans fenêtre, PDF relu) : fiche seule 2 pages, titre présent, sans corrigé ni livre ni navigation ; page entière 7 pages
avec corrigés ; défaut trouvé et corrigé (titres hors des fiches). Firefox non testé. `LearningResource` différé.

### 2026-09-30 — `/enseignants/` : exemplaire de consultation par le guichet existant, sans contrôle d'éligibilité

Navette `PRO-20260930-210901` (close, 8 portes vertes) : option B. Page `/ressources-offertes/dette-publique-enseignants/`
= un fichier de contenu sur le gabarit « un seul livre » (même Worker, `noindex`, hors sitemap), **stock commun** avec la
page mère (décision de l'auteur), aucune donnée collectée ; bloc « Exemplaire de consultation » en fin de section dette,
après les activités. Contrôle `ac-*.fr` écarté : aucune obligation, collecte sans nécessité ; en cas d'abus, lien sur
invitation. Build rc=0, `check-all --reseau` à 0 ; page relue : `noindex`, absente du sitemap, `data-book="dette-publique"`,
seul lien Amazon = bloc de rupture caché (comme la page témoin *Promesses*).

### 2026-09-30 — Page `/enseignants/` : activités SES sur la dette publique (exception au STOP accordée par l'auteur)

Arbitrage de deux avis entrants (`ENTRANTE_2026-09-30_Dette_Pedagogie_arbitrage.md`, tours 1 et 2) : les quatre pages
dette restent des pages de recherche ; une couche d'**usage** les transforme en activités. Section `#dette-publique` :
Première (financement de l'État, objectif Éduscol cité mot pour mot, cascade « Pourquoi augmente »), Terminale
(politiques européennes ; soutenabilité attribuée à la ressource d'accompagnement ; faux jumeaux de la page
internationale ; r − g annoncé comme approfondissement), prolongement redistribution (« Qui paie »). Fiches élèves et
corrigés **par jetons** (`dyn-val`, `monde-val`, `qp-val`), aucun chiffre saisi ; bouton « Imprimer la fiche élève »
(une fiche, sans corrigé). Lien discret dans le bloc « Réutiliser » des quatre volets, FR seulement ; bloc « Pour
enseigner » du hub. Règles écrites dans ce CLAUDE.md (section « Couche pédagogique »). Build rc=0, `check-all --reseau`
à 0 (11 contrôles), HTML relu (0 jeton brut), mesure à 390 px dans un cadre : aucun débordement propre (15 px du menu
mobile commun, identiques sur « Pourquoi augmente »). Fiche D0 dans la feuille de route GEO (adoption pédagogique
identifiable ; pilote 15-25, seuil d'élargissement fixé d'avance). Non engagés : exemplaire enseignant (contrôle de
`GiftAutopilot` d'abord), pilote.

### 2026-09-30 — « Combien coûte » : palier 1978 corrigé sur signalement de P. Baubeau (EHR 2026), POUSSÉ

Signalement de Patrice Baubeau (Paris Nanterre), en réponse à la campagne de diffusion du 29/09 : sa révision de
l'indice des prix 1938-1949 (Baubeau et Teixeira, « The many prices of war and occupation », *Economic History
Review*, 2026, doi:10.1111/ehr.70127, accès libre), **lue en entier** le 30/09 avant citation — règle « aucune
référence non lue » (arbitrage PRO-20260930-103341). L'indice officiel ignorait le marché noir : inflation bien plus
forte sous l'Occupation (prix ×6,4 contre ×2,5 de début 1940 à début 1945), bien moindre ensuite (×2,3 contre ×5,9 de
début 1945 à début 1949) ; conclusion de l'article : le ratio dette/revenu national a moins monté pendant la guerre et
moins baissé après. Une phrase ajoutée au palier 1978 de `/cout-de-la-dette-publique/` et à son miroir EN, **sans
chiffre saisi** (l'article ne donne pas de ratio corrigé) ; la phrase sur les trente ans jusqu'à 1978 est conservée,
hors de la période de l'article. Emplacements écartés, avec motif : bloc « Confrontation à la recherche » (déjà cinq
références, porte sur 1995-2025) ; « Qui paie » (les salaires réels sous l'Occupation ne sont pas le service de la
dette) ; FAQ inflation de « Pourquoi » (porte sur 2021-2023). Build rc=0, `check-all --ci` à 0, phrase et lien relus
dans le HTML FR et EN. Commit `d88ea05`, réappliqué par-dessus deux commits de données du robot, en ligne à 18 h 27 ;
`lastmod` des deux pages porté au 30/09. Réponse envoyée à P. Baubeau à 18 h 55, avec l'URL de la section.

### 2026-09-30 — Le dossier dette devient le MODÈLE des ressources de données (décision de l'auteur)

Règles écrites dans ce `CLAUDE.md`, section « Modèle d'une ressource de données » : six critères **bloquants**
(`scripts/check-ressource-modele.py`, dans `check-all --ci` donc dans le déploiement) — carte de partage propre,
résultat en une phrase, bloc Réutiliser, `Dataset`, JSON + CSV du jeu, livre sans note Amazon — et douze règles de
**discipline** (architecture, hiérarchie de lecture, gardes de prose, test décisif, figures, dates, écriture, fin de page,
mise à jour, vérification avant commit, contre-expertise). Six témoins vus mordre (pages factices, retirées) ; 5/5 pages
de données conformes. Mémoire : `feedback_modele_ressource_dette`.

### 2026-09-30 — Volet 1 « Pourquoi la dette publique augmente-t-elle ? » : construit, dossier à quatre onglets

Arbitrage `PRO-20260930-092814` (option E) ; gel des nouveaux ensembles levé pour cette page par l'auteur. **Test décisif
passé** : décomposition de la variation du ratio dette/PIB (effet des intérêts, effet de la croissance nominale, solde
primaire, flux-stock) sur Eurostat 1996-2025, résidu égal au témoin comptable chaque année. `scripts/update_dette_dynamique.py`
(13 gardes de prose, dont une vue mordre), `data/dette_dynamique.json`, CSV, cascade + figure annuelle (SVG et PNG ensemble),
fiches « Réutiliser », `Dataset` générique, carte `og-dette-dynamique.jpg`, jetons `{dyn.*}` et shortcode `dyn-val`.
Barre du dossier : clés de volet stables, numéro par l'ordre ; quatre onglets tenant sans défilement à 390 px (numéros
masqués sur téléphone, sous-titres courts). Lien depuis « Combien coûte » (FR, EN sans chiffres). Branché sur
`dette-monde.yml`. **Leçon** : `hugo --quiet ... | tail` masque le code de retour — un build en échec a paru propre ;
vérifier `$?`.

### 2026-09-30 — Page internationale : hiérarchie refaite sur l'avis « forme et fond », NON POUSSÉE

Arbitrage : `D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-09-30_Dette_Internationale_forme_arbitrage.md`
(13 points ; rejetés : la formule « la monnaie compte », non établie ; le repli de la FAQ, gabarit commun au site).
Ordre « surprendre → montrer → expliquer → documenter » : figure signature en premier, « le résultat en une phrase »
(R² prix~stock), équation en deux niveaux, classement du stock descendu ; replis `<details>` (27 pays, régression,
trente ans d'écarts, OCDE, émergents) : 3 923 → 2 782 mots visibles, rien supprimé, même URL. Section euro devenue
encadré (ancre `#euro-et-taux` gardée ; toutes les ancres publiées le matin sont conservées). Cartes Japon / Suisse /
États-Unis / France-étalon (`dette-monde-cas`). **Nouveaux produits** : `static/dette_monde.csv` (UTF-8 avec BOM,
module `csv`), carte de partage `og-dette-monde.jpg` (`og_dossier_dette.py --monde`, redessinée par `dette-monde.yml`
avec les données), balisage `Dataset` (`schema-dataset-monde.html`), champ `chapo` (gabarit `list.html`), citation
prête à copier. **Défaut corrigé** : « la {pays} » en dur → noms avec article fournis par le générateur. Quatre gardes
de prose de plus (Japon, Suisse, États-Unis). `check-all --ci` à 0 ; rendu 390 px relu (débordement 0 px).

### 2026-09-30 — Page internationale PUBLIÉE (volet 3 du dossier dette), poussée sur demande de l'auteur

Brouillon retiré ; onglet « 3. Et ailleurs » ajouté au dossier dette (badge « Eurostat <année> » lu de
`data/dette_monde.json`) ; bloc `ressource` (hub `/ressources/`, rang 30, sans accès depuis l'accueil). Section
« Trente ans d'écarts avec l'Allemagne » (commit `93ea521`) : l'euro jugé par les chiffres, pays hors euro en témoins.
**Téléphone, MESURÉ à 390 px** (navigateur sans tête, build de production servi par interception) : la règle globale
« tableaux en cartes » de `_typography.scss` rendait les quatre tableaux illisibles ; neutralisée pour
`.dette-monde-table` (grille gardée, défilement dans `.table-scroll`, débordement de page 0 px). ⚠ Même règle, même
risque probable pour `.pouvoirs-table` (page présidentielle, autre session) : non mesuré ici. `check-all --ci` à 0.
Le push active `dette-monde.yml` (mercredis, et chaque jour du 13 au 20/10 pour le WEO).

### 2026-09-30 — Page internationale : corrections de la contre-expertise PRO-20260930-061613, prête à publier

Verdict de la pièce : publier après corrections, sans attendre le WEO. Arbitrage :
`D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20260930-061613_arbitrage.md` (13 points acceptés, audit clos).
« Taux implicite » partout (le « coût apparent » d'Eurostat se fonde sur la dette moyenne) ; transmission devenue un
repère conditionnel, figure et `<desc>` compris ; coefficients prix ~ euro + inflation testés sur des fenêtres de 2 à
5 ans (signes stables, fourchette publiée, **garde bloquante** si un signe s'inverse) ; émergents : dette FMI de
l'année de la charge Banque mondiale ; tableau hors UE scindé (OCDE, émergents) ; stock de clôture / de départ ;
FAQ « Pas systématiquement » et « ne permettent pas d'estimer le risque de crise » (deux gardes de prose de plus) ;
badge « Données : » lu de `releve_le` ; ancres figées sur toutes les sections. `check-all --reseau` à 0. Fiche D0
dans `D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md`. Toujours `draft: true` : la publication (retrait du
brouillon, volet 3 du dossier dette, push) attend la demande de l'auteur.

### 2026-09-30 — Page « Que peut décider le président de la République seul ? » (D3 GEO-PLUS), NON COMMITÉE

Étape 1 de `D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md` (fiche D0 écrite avant le texte).
`/pouvoirs-du-president-de-la-republique/`, vue de `data/pouvoirs_president.yaml` par le shortcode
`pouvoirs-president` : 16 pouvoirs en trois groupes (les huit dispositions de l'art. 19 sans contreseing, sept pouvoirs
contresignés, l'art. 20 pour le Gouvernement) ; 19 articles lus le 30/09 sur Légifrance (API PISTE), identifiant et
empreinte SHA-256 de chaque réponse dans la base. **Garde de preuve vue mordre** : `lu_le` retiré sur l'art. 17 →
`WARN` et fiche masquée (15 au lieu de 16) ; article cité hors registre → build arrêté. Bloc `institutions` ajouté au
hub `/ressources/`. `check-all --reseau` à 0 ; la page ouvre la première porte hors catalogue vers la fiche du livre
(signal `check-geo-coverage` levé). Relue dans le navigateur sur ordinateur ; **largeur téléphone non vue** (la
fenêtre n'a pas pu être réduite). Attend la lecture de l'auteur, puis le commit.

### 2026-09-30 — Mise à jour automatique de la page internationale (`dette-monde.yml`), contre-expertise lancée

**Mandat de l'auteur** : programmer la mise à jour. Workflow `dette-monde.yml` (commit `5f0eda0`), calqué sur
`dette-insee.yml` ; **actif seulement une fois poussé**. Leçon qui l'a façonné : **un cron hebdomadaire est aveugle au
calendrier des sources** — l'INSEE a publié le mardi 29/09, le cron passait le mercredi, il a fallu un lancement à la
main. D'où des passages quotidiens du 13 au 20/10 pour le WEO du FMI (condition de mort en tête du fichier), doublés
d'un rendez-vous Outlook le 15/10 à 9 h (lien vers les exécutions + commande de reprise). La page reste en brouillon
jusqu'à l'arbitrage de la contre-expertise `PRO-20260930-061613` (HTML autonome de la page, figures intégrées,
fabriqué par `D:\PRO\06_PROMOTION\BASES\DETTE_INTERNATIONALE\fabriquer_html_navette.py`).

### 2026-09-29 (nuit) — Page « dette publique : comparaison internationale » construite, en BROUILLON

**Quoi.** `/dette-publique-comparaison-internationale/` (`draft: true`), « Dette publique : pourquoi 100 % du PIB
ne pèse pas partout de la même façon ». Cahier des charges arrêté après trois avis externes :
`D:\PRO\06_PROMOTION\DOSSIER_PAGE_DETTE_INTERNATIONALE.md` (§ 6 à 8). **Publication après le WEO d'octobre du FMI**
(Assemblées du 12 au 18/10) : relancer le générateur, retirer `draft`, ajouter le volet 3 à `dossier-dette.html`,
relire, puis `check-all --reseau`.

**Organes.** `scripts/update_dette_monde.py` → `data/dette_monde.json` (+ `static/`), quatre SVG `static/img/dette-monde-*.svg`.
Trois niveaux jamais mêlés dans un calcul : Europe (Eurostat S.13, monnaie nationale, **identité exacte vérifiée par
assertion**), avancés hors UE (OCDE Economic Outlook, intérêts bruts GGINTP, badge « avec réserve »), émergents (FMI +
Banque mondiale, « indicatif »). Shortcodes `monde-val`, `dette-monde-tableau`, `faq-visible` (la FAQ affichée et le
JSON-LD ont désormais une seule source) ; jetons `{monde.*}` dans `desc-figures.html` ; `_dette-monde.scss`.
**Gardes de prose** : quatorze affirmations de la page vérifiées sur les données à chaque passage ; témoin par mutation
(prix suédois +1 point → exit 1, rien écrit). À données identiques, rien n'est réécrit (`releve_le` conservé).

**Défauts trouvés en route, corrigés.** (1) `_default/list.html` rendait la description brute dans le chapô — un jeton
y aurait été affiché tel quel et les insécables manquaient : passe désormais par `desc-figures` + `fr-typo`. (2) MESURÉ
dans le navigateur : les règles globales `main table` (`table-layout: fixed`, largeurs 18/32/50 % des trois premières
colonnes, `!important`) donnaient une largeur 0 aux colonnes 4 à 6 d'un tableau à six colonnes ; neutralisées pour
`.dette-monde-table` seulement. ⚠ Tout futur tableau de plus de trois colonnes dans `main` hérite du même défaut.

### 2026-09-29 — Le sitemap suit enfin les données : `lastmod` des pages dette

Trouvé en vérifiant une contre-expertise GEO (arbitrage versionné :
`D:\PRO\06_PROMOTION\ARBITRAGE_CONTRE_EXPERTISE_GEO-PLUS_2026-09-29.md`). Son grief (« deux pages,
deux dernières données ») était faux au présent : les deux pages servent T2 2026, un seul JSON.
Le défaut voisin était réel : `lastmod` saisi à la main laissait `/cout-de-la-dette-publique/`
(FR et EN) au **21/09** dans le sitemap, alors que ses données étaient passées au T2 2026 et son
texte réécrit le 29/09.

- `layouts/sitemap.xml` : une page qui déclare `donnees: [dette_officielle]` prend la date
  `releve_le` du fichier si elle est plus récente. `releve_le` ne bouge que si un chiffre bouge
  (en-tête de `update_dette_insee.py`) : aucune fraîcheur fictive au passage hebdomadaire du robot.
- Déclaration posée sur coût FR, coût EN, qui paie ; `lastmod` de la page coût porté au 29/09.
- **Témoins** : `lastmod` de texte reculé au 01/09 → sitemap au 29/09 tiré des données ; source
  inexistante → build arrêté (`errorf`). `check-all.py --ci` à 0.
- **Non couvert** : `qui_paie_donnees.json` date son relevé en toutes lettres, il n'est pas câblé.
- **Règle d'architecture adoptée le même jour** (même arbitrage, tour 2) : une question se traite
  par défaut en **section ancrée** d'une page mère, jamais par une URL par formulation ; toute
  section-question porte un **identifiant figé** (`{#…}`) — aucun `h2` du site n'en a aujourd'hui,
  l'ancre suit le libellé et casserait à la première réécriture.

### 2026-09-29 — Runners épinglés avant la bascule Ubuntu 26.04, banc de test déjà vert ⏳ ÉCHÉANCE 19/11/2026

Dossier unique : `docs/MIGRATION_RUNNER_UBUNTU26.md`. Source lue à la source
(`actions/runner-images#14748`) : `ubuntu-latest` migre vers 26.04 **du 19/10 au 19/11/2026**.

**Le risque n'était pas la migration, c'était sa fenêtre** : pendant un mois, un même workflow peut
tomber un jour sur 24.04 et le lendemain sur 26.04 sans changement de code. L'échec aurait été
*intermittent*, donc imputé à la donnée ou au réseau avant de l'être à l'image. `dette-insee.yml`
publie des données officielles, `hugo.yml` est le seul chemin d'une page vers le lecteur : attendre
l'issue du job `alerte` n'aurait pas suffi, elle arrive après une publication manquée.

- **9 déclarations `runs-on` épinglées `ubuntu-24.04`** — 7 ici, 2 dans `monitoring` (R3 : balayage
  des dépôts, seuls ces deux portent des workflows). Changement **sans effet fonctionnel** :
  `ubuntu-latest` servait déjà 24.04 (run `36543868062`, image `ubuntu24/20260920.314`).
- ⭐ **Banc `test-runner-ubuntu26.yml`, manuel, lecture seule, ne publie rien — DÉJÀ VERT**
  (run `36545145119`) : Ubuntu 26.04.1, **Python 3.14.4**, glibc 2.43, Hugo Extended par `dpkg`,
  build, `cairosvg`, gardes du script, porte bloquante : tout passe. La migration ne coûtera rien.
- **Garde `scripts/check-runner-image.py`**, dans `check-all` **hors `--ci`** (même motif que
  `check-png-dette.py`). Messages vérifiés par simulation aux trois moments : avant, pendant, après.
- **Arbitrage : ne pas migrer avant le 19/11.** 26.04 bougera deux mois encore ; migrer maintenant
  échangerait un risque nul contre un risque inconnu sur la chaîne de publication.
- **Condition de mort** : banc, garde et dossier disparaissent ensemble quand les 9 déclarations
  portent une image ≥ 26.04 et qu'un run vert l'a constaté. La garde l'annonce elle-même.

⚠ **La garde a commis le défaut qu'elle combat, à sa première exécution** : motif ancré sur la fin
de ligne, donc aveugle aux lignes portant le commentaire d'épinglage — **1 déclaration vue sur 8**,
et l'annonce « MIGRATION TERMINEE ». Faux vert, attrapé parce qu'elle a été testée avant d'être crue,
puis vue mordre sur mutation. **Deuxième fois du même jour** qu'un contrôle textuel rate par son
*vocabulaire* et non par son périmètre de fichiers, après `check-corpus-counters.py`.

### 2026-09-29 — Figure « masses comparées » : décomposition COFOG dérivée, creux de 2020 marqué, une série sortie de la couleur de l'axe

Sur un complément de contre-expertise (arbitrage complet : `docs/ARBITRAGE_GRAPHIQUE_MASSES_2026-09-29.md`).
Quatre demandes sur cinq retenues ; les onze chiffres avancés **tous vérifiés à la source** (Eurostat
`gov_10a_exp`, niveau II COFOG, 2024), écart maximal **0,0**, sommes fermées à 0,00.

- **Décomposition de santé et enseignement** sous leur étiquette : « Santé 261 » ne disait pas ce qu'il y
  a derrière, et « Enseignement 149 » se lit à tort comme 149 Md€ de professeurs. Sept codes de niveau II
  ajoutés à la requête existante, reste par soustraction — **dérivé, jamais recopié** : onze chiffres
  recopiés se seraient figés au millésime du jour où on les a lus.
- **Creux de 2020 marqué sur la courbe** (29,7). « +102 % depuis 2020 » cesse d'être une assertion à
  croire : 30, puis 60, le lecteur le voit. Valeur et année calculées, `ref` étant déjà le minimum.
- **« Ordre et sécurité » était tracé en `AXIS`** — la couleur de l'axe des abscisses. Une série de
  données portait la teinte d'un élément de structure, et la comparaison la plus frappante de la figure
  se lisait comme du quadrillage. ⛔ Le bleu ardoise proposé est **rejeté** : la charte fixe deux couleurs
  de données avec un sens (bleu = stock, orange = coût) et les quatre séries sont des dépenses ; la
  docstring protège le **test du noir et blanc** ; une teinte neuve doit passer `validate_palette.js`.
  Appliqué à la place : `CTX3 = #a5a39a`, une valeur de gris de plus entre le gris moyen et l'axe.
- **Titre autosuffisant** (« France · administrations publiques · … »), FR et EN : la figure est offerte
  en ressource réutilisable et perdait son périmètre hors de la page.
- **Gardes** sur les nouveaux postes, avant écriture : non des bandes absolues en euros — une part ne
  dérive pas avec l'inflation — mais la **part de chaque poste dans sa fonction** et un reste positif.
- ⚠ `LABELS_MASSES["note"]` n'était **lu par aucun appelant** (grep) : champ mort **retiré**. La note
  affichée est la précaution `C["masses"]`, qui porte déjà en tête la phrase qui empêche la figure d'être
  trompeuse. Deux formulations pour la même note auraient divergé.
- ⚠ **Équilibrage des deux lignes de détail par longueur de texte**, non par nombre de postes : au premier
  rendu « secondaire 64 · primaire 42 · supérieur 12 » débordait la marge. Mesuré sur le rendu, corrigé,
  re-mesuré. Marge droite portée de 168 à 196 px.

Figure construite hors dépôt et **regardée** avant toute écriture, FR et EN. Séparateur décimal vérifié
**dans le SVG**, pas à l'œil sur un PNG redimensionné : « 29,7 » / « 29.7 ». `--check` : gardes passées,
rien écrit. `check-all --ci` à 0. **Aucune sortie nouvelle** : la liste énumérée de `dette-insee.yml`
reste valable.
⚠ *Piège évité de justesse* : l'arbitrage avait d'abord été écrit sous `reports/`, **dossier gitignoré**
(`.gitignore:45`) — il serait mort avec le disque. `git check-ignore -v` avant le commit, jamais
l'intuition de rangement.

### 2026-09-29 — Un compteur faux depuis deux mois, un linter qui ne le voyait pas, et une page dont le texte n'était pas rendu

Parti d'une contre-expertise du profil MAGNIFIER « page web » (`D:\CONTRE_EXPERTISE\2026-09-29_MAGNIFIER_WEB\`),
qui signalait « six textes » sur `/serie-awp/` là où la série compte huit AWP. **Vérifié sur le rendu** : le
HTML publié le servait bien au lecteur. Trois défauts en chaîne, tous corrigés.

1. **Le compteur.** `layouts/serie-awp/list.html` portait « Six textes » / « Six texts » **en dur**.
   `.claude/external-audits/ARCHIVE/Geo-01.txt`, **daté du 2 août 2026** (§ 4.1), le signalait déjà, avec sa
   correction écrite — il a vécu deux mois. Le § 4.2 du même audit avait été corrigé, celui-ci non, et rien
   ne distinguait les deux. ⚠ **Un point ouvert d'audit archivé n'est pas fermé parce qu'il est archivé** :
   reste à balayer `ARCHIVE/` pour les autres constats jamais traités.
2. **Pourquoi `check-corpus-counters.py` ne mordait pas** — et ce n'était pas le périmètre. Il scannait bien
   `layouts/` et connaissait bien la vérité (« 8 AWP FR | 8 AWP EN ») : **tous ses motifs exigeaient
   « Working Papers » ou « AWP » accolé au nombre**. Une périphrase qui compte le corpus sans le nommer
   n'entrait jamais dans le contrôle, qui rendait « Aucune divergence détectée ✓ » et un code 0 sur la porte
   bloquante de `hugo.yml`. Le périmètre d'un contrôle textuel n'est pas que son glob de fichiers, c'est
   aussi son **vocabulaire**. Deux motifs ajoutés, ancrés sur la formulation — la méthode que le fichier
   retenait déjà pour `/a-propos/` en août ; un motif large sur « N textes » déclencherait à tort sur « Deux
   textes de méthode » (`/ressources/`), « les dix-sept textes » (`/a-propos/`) et « the first six papers »
   (`awp-07.en.md`). **Vu mordre** (2 lignes, exit 1) puis vu se taire après correction (exit 0).
3. **La page ne rendait pas son propre texte.** Le gabarit n'appelait jamais `.Content` : les deux
   paragraphes de `content/serie-awp/_index[.en].md` — dont l'arc complet AWP-01→08 — étaient écrits,
   versionnés et **invisibles**. Le chapeau en dur les remplaçait par une phrase générique. Corrigé : le
   gabarit rend `.Content`, le littéral disparaît, et **le compteur n'existe plus du tout** (le Markdown
   nomme les papers un par un). Un compteur en dur dans un template est une copie condamnée à diverger.

**Remise en forme de l'arc, FR et EN** : une phrase de 145 mots à 16 points-virgules devient une liste de six
items, rôle en tête. **Transformation conservative, prouvée** : 165 mots FR et 167 EN **identiques** à HEAD,
seule la ponctuation de liaison cède ; le contrôle a été vu mordre sur mutation avant d'être cru. Rendu
vérifié FR et EN : chapeau générique absent, arc présent, 6 items, 8 cartes intactes, **0 entité `&amp;nbsp;`
échappée**. `check-all.py --ci` à 0 ; `hugo --minify` sans warning.
⚠ *Piège d'instrument rencontré* : un premier contrôle du rendu a rendu « 0 carte » et « bloc introuvable »
— faux zéro dû à `--minify`, qui retire les guillemets d'attributs. Ne pas conclure d'un zéro sans vérifier
l'instrument.

**Propagation (R3)**, balayage FR+EN des périphrases de comptage : `/offrir-un-livre-kindle/` annonçait « les
quatre livres » alors que **les six** ont une édition Kindle — *La Société du premier coup* (B0H1619K7W) et
*Un président peut-il tenir ses promesses ?* (B0HK1ZYW7C, **paru le 22/09**) manquaient à une page de
conversion. Corrigé, descriptions tirées des fiches. ⚠ Les deux liens ajoutés sont en `/dp/<ASIN>` canonique :
les quatre autres portent des tags d'affiliation `maas` que je ne peux pas fabriquer — à uniformiser si voulu.

**Restés ouverts, nommés** : le compteur de **livres** en périphrase n'est pas outillé, sa vérité étant
ambiguë entre les 3 livres du corpus anthropique et les 6 du site (ne pas trancher à la place de l'auteur) ;
`_detect_lang` déduit la langue du **nom de fichier**, si bien que la ligne anglaise d'un gabarit bilingue est
étiquetée `[fr]` — sans effet tant que les deux comptes sont égaux, à traiter le jour où ils divergent.

### 2026-09-29 (nuit, clôture) — Trois tours de contre-expertise, fiche 02 en v2, tout poussé

**État final : `origin/main` sur `5484bd1`, déploiement vert, page vérifiée en ligne.** Cinq commits
(`e5143fd` source CND.101 · `a6320a7` figure et gardes · `e11a505` section et FAQ · `a951dd1` journal ·
`5484bd1` figure de sensibilité de la fiche).

**Deux tours de contre-expertise supplémentaires**, arbitrés par écrit
(`D:\CONTRE_EXPERTISE\2026-09-28_FICHES_RESSOURCES\REPONSE_RECUE\ARBITRAGE_0{2,3}_*`), tous deux
archivés et hachés **avant lecture** :

- **Tour 2** — deux excès de langage retirés du texte avant publication (« les trois décisions se
  valent », « ne change presque rien » : à ×1,4 l'écart reste de 40 %) ; le point D1 écarté devient une
  **borne inférieure** (« ≥ ×5,5 »), plus exact et plus fort ; « résidents » remplace « français » sur
  les porteurs de titres, le libellé contredisant le sous-titre de sa propre figure ; le refinancement
  « renouvelle une échéance aux conditions du moment » au lieu de « reporte ». Le jeu publié porte
  désormais sa **convention de signe** en toutes lettres — sans elle, un réutilisateur inversait la
  lecture sans que rien ne le signale.
- **Tour 3** — il a trouvé une surraffirmation dans ma propre correction : « trois mesures
  **indépendantes** … **au même endroit**, sur quatre millésimes » était faux trois fois (elles portent
  sur les mêmes trois observations ; le minimum tombe en D7 pour l'une, D8 pour les autres ; la preuve
  ne couvrait que 2023). La garde couvre maintenant les **douze combinaisons** année × mesure, toutes
  en D7-D8. La page, elle, ne portait rien de faux : l'excès était dans le document d'arbitrage.
- **Note méthodologique CND lue à la source** (publication 8981444) : elle confirme la chaîne
  Ines/ERFS, ne dit rien du premier vingtième — et donne un fait que personne n'avait vu, le poste est
  « impôt sur le revenu **hors crédit d'impôt** », donc le scénario fiscal porte sur un impôt brut de
  crédits. Piste documentée là où l'on n'avait qu'une hypothèse.

**Fiche 02 v2** (`scripts/figure_fiche_02_sensibilite.py` pour sa figure) : convention de signe alignée
sur l'Insee — la v1 contredisait sa source —, figure de sensibilité **refaite dans la charte et rendue
reproductible** (son script d'origine n'existait nulle part), « robustesse » renommé « sensibilité ».
Les 21 lignes de tableau de la fiche ont été relues une à une contre le jeu publié ; trois figures du
dossier de contre-expertise étaient périmées par rapport au site et ont été rafraîchies.

⚠ **Non contrôlé** : le rendu de la nouvelle section et de sa figure sur un vrai navigateur, à largeur
réelle. Le build et les linters ne voient pas cela.

### 2026-09-29 — « Qui paie » : une section et une figure, sorties d'une contre-expertise

**Motif.** Une contre-expertise reçue le 28/09 a nommé un manque réel de la page : entre des figures
descriptives et une conclusion méthodologique — « la question n'a pas de réponse en soi, elle en a une
par décision » — il manquait la démonstration. La section « Par quels canaux la charge peut se
répartir » se terminait sur un schéma **explicitement sans quantités**.

**Arbitré** (`D:\CONTRE_EXPERTISE\2026-09-28_FICHES_RESSOURCES\REPONSE_RECUE\ARBITRAGE_FICHE_02_QUI_PAIE_2026-09-28.md`,
statut ACCEPTÉ AVEC MODIFICATION). Les six valeurs de la maquette reçue ont été **reproduites au
centième** depuis nos propres sources, sans qu'aucun de ses chiffres n'entre dans le calcul. Deux
choses lui ont été opposées : son point le plus visible tient à une seule cellule instable (§ ci-dessous),
et son résultat n'est pas le plus fort que ses données contiennent.

**Fait.** Nouvelle figure `qui-paie-exposition` (6ᵉ du volet), produite par
`scripts/generer_figures_qui_paie.py` depuis le tableau Insee **CND.101** ajouté au dépôt
(`scripts/sources/insee_T_CND_101_vingtiemes_2020_2023.xlsx`, quatre millésimes). Deux panneaux :
le profil d'exposition de trois décisions, puis **de combien le choix de la décision change l'effort
d'un même groupe**. Ce second panneau porte le résultat : le rapport vaut ×5,5 aux deux extrémités de
l'échelle et **×1,4 au dixième D7** — pour les ménages médians, les trois décisions se valent. Le creux
se situe en D7 ou D8 les **quatre** millésimes 2020-2023, et il est invariant au choix du dénominateur,
qui s'élimine du rapport. Section, entrée de FAQ et carte « Réutiliser » posées dans le même geste ;
aucun chiffre en dur dans la prose (clés `exp_*` du bloc `affichage`).

- **Un point est écarté, et cela se voit** : l'impôt sur le revenu du premier vingtième pèse 60 % du
  poste fiscal de D1 quand les vingtièmes voisins sont à zéro, et varie de 1 à 2,9 selon le millésime.
  Marque creuse, sans valeur, motif au cartouche. **Condition de mort écrite dans le générateur** : si
  l'Insee corrige cette cellule, la génération s'arrête au lieu de continuer à retirer un point valide.
- **Quatre gardes bloquantes**, et `scripts/test_gardes_figure_exposition.py` les a vues **mordre** par
  mutation réelle. La première version de ce témoin concluait à tort : deux mutations étaient arrêtées
  par une autre garde que celle visée, et une troisième n'aplatissait pas réellement le U. Il vérifie
  désormais que c'est bien la garde visée qui répond.
- **Le mot « simulation » est refusé** : répartir au prorata puis diviser par le revenu affiche le
  profil d'un poste, à une constante près. La page dit *profil d'exposition*.
- **Écart déclaré** : la page n'a pas de version anglaise, à la différence du volet 1 — rien à propager.
- **Reste** : les figures 1c et 1e écrivent « 10 % » avec une espace ordinaire. La règle
  d'insécabilité vaut pour elles ; les corriger régénérerait des figures publiées un jour de diffusion.

### 2026-09-28 (nuit) — Diffusion prévue le 29/09 : cartes de partage propres aux deux volets

**Motif.** L'auteur diffuse la ressource le 29 au matin. Les deux pages du dossier servaient la carte
générique du site : quand un journaliste colle le lien dans LinkedIn, Bluesky, WhatsApp ou un CMS,
l'aperçu ne disait rien de la ressource — au moment précis où elle a besoin d'une identité. C'est ce
que le lecteur voit **avant** d'ouvrir le lien. Priorité inversée sur le `FAQPage`, et le motif est
bon : le balisage invisible ne coûte rien tant que personne ne le regarde.

**Fait** (`319eb09`) : `scripts/og_dossier_dette.py` produit `static/images/og-qui-paie-dette.jpg` et
`og-cout-dette.jpg` (1200×630), déclarées par `og_image` / `og_image_alt` dans le front matter des
trois pages (volet 2 FR, volet 1 FR et EN) — `layouts/partials/head.html` les servait déjà par ce
paramètre, aucun gabarit n'a été touché.

- **La figure est redessinée, jamais recadrée.** Un recadrage du SVG publié se casserait au premier
  changement de cadre, de marge ou de cartouche — et **en silence**, puisque personne ne regarde une
  image de partage. Elle est donc redessinée à l'échelle de la carte **à partir du jeu publié**
  (`data/qui_paie_donnees.json`, `data/dette_officielle.json`) : aucun chiffre en dur, et une donnée
  qui bouge déplace la carte comme elle déplace la page.
- **La phrase d'accroche est contrôlée**, comme l'est la même phrase dans le générateur de figures :
  si le contraste versé/reçu disparaît des données, la carte ne se fabrique pas.
- Palette et typographie communes aux figures (charte du 28/09) et au fond crème des autres cartes du
  site — une carte qui ne leur ressemblerait pas ferait deux identités.
- **Deux défauts trouvés en regardant les JPEG**, pas en relisant le code : la légende de la figure
  touchait le filet, et **aucune couleur n'était expliquée** — la figure était muette, ce qui est le
  pire défaut possible pour un aperçu qui se lit en une seconde. Clé de couleur posée dans la colonne
  de gauche, restée vide.

**À faire le 29/09 après 8 h 45** : lancer la chaîne INSEE à la main pour que le badge ne reste pas
sur `INSEE T1 2026` pendant la journée de diffusion. `dette-insee.yml` porte `workflow_dispatch` :
`gh workflow run "Donnees dette (INSEE/Eurostat)"` emprunte la chaîne testée (quatre gardes bloquantes
avant écriture, déploiement sur le SHA écrit) plutôt qu'un run local suivi d'un commit manuel.

### 2026-09-28 (nuit) — Badge du dossier, et arbitrage de la pièce « Avis-Paie_Dette »

**Badge « MAJ », signalé par l'auteur, mesuré puis corrigé (`e64337b`).** Les deux volets écrivaient
« MAJ Tx 2026 » pour **deux grandeurs différentes** : trimestre des DONNÉES sur le volet 1, relecture
ÉDITORIALE sur le volet 2. Même préfixe, même grain, même couleur, même place — seule l'infobulle les
distinguait, et le commentaire du gabarit prétendait le contraire : les libellés ne différaient qu'en
anglais. « Qui paie », qui ne porte aucune série trimestrielle, affichait donc T3 2026 quand la page
des données affichait T1 2026, et le lecteur en concluait l'inverse de la vérité. Corrigé à la racine :
`INSEE T1 2026` / `Relu 09/2026` — une révision de texte a une date, pas un trimestre ; le grain était
la vraie erreur. **Largeur mesurée avant d'écrire** : `.dossier-dette__maj` est `white-space: nowrap`
et la colonne des onglets est `minmax(0,1fr)` **sans** `nowrap`, donc tout caractère ajouté au badge
se prend sur les onglets, qui eux peuvent revenir à la ligne → libellés tenus à +2, +1 et +1 caractère,
aucune règle CSS touchée. **Rendu aux largeurs réelles non contrôlé.** Table des trimestres, devenue
sans emploi, retirée dans le même geste.

**Publication INSEE du 29/09 à 8 h 45 — aucun geste requis.** `dette-insee.yml` tourne le mercredi à
07:17 UTC, soit le 30/09 : le volet 1 passera de T1 à T2 environ 24 h après la publication, sans
intervention (décision auteur du 20/09). Mardi, la page affichera donc encore `INSEE T1 2026` alors
que le T2 sera publié. Repli si besoin le jour même : `python scripts/update_dette_insee.py` en local.

**Pièce entrante `Avis-Paie_Dette.txt`**, archivée verbatim avant lecture (SHA-256 `33E69C95…`,
14 234 o), arbitrage complet dans
`D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20260928-QUIPAIE-AVIS_arbitrage.md`.

- **Défaut silencieux corrigé** (`c1cf2fb`) : la **date de relevé** publiée dans la citation prête à
  copier était écrite à la main. Le XLSX de l'Insee avait sa garde d'empreinte ; **le registre du livre
  n'en avait aucune**, alors que la révision annuelle du livre le régénère. Il pouvait changer, les
  chiffres de la page suivre, et la date rester au 21/09 sans que rien ne le signale — une citation
  reprise sous licence CC BY aurait porté une date fausse. `REGISTRE_SHA256` + `SOURCES_RELEVEES_LE`
  gouvernent désormais la date ; **garde vue mordre** par mutation réelle d'une copie du registre.
- **Corrections de fond acceptées** : « inflation » → **inflation non anticipée**, et elle seule (une
  inflation attendue se retrouve dans les taux exigés à l'émission) ; **restructuration** = perte de
  *premier rang*, l'incidence finale dépendant de l'intermédiation — c'était une incohérence interne,
  la page martelant par ailleurs que détenir n'est pas payer ; solde de 66 Md€ rattaché à sa convention
  d'imputation ; section écologique **généralisée** aux investissements à bénéfices différés, le climat
  restant l'exemple.
- **Écarté** : son chiffre de 64,7 Md€ d'intérêts 2025 reste `NON_VERIFIE` et diverge de nos 66,6 Md€,
  dont la convention (Eurostat `D41PAY`, droits constatés, toutes APU) est écrite dans la page.
- **Confirmés par la mesure, NON corrigés** : `FAQPage` dans le JSON-LD **sans section FAQ visible, sur
  les deux volets** (5 `acceptedAnswer`, aucun `<h2>` correspondant) — le choix entre afficher les
  questions et retirer le balisage engage le GEO du site et trois gabarits, donc session dédiée ;
  `og:image` générique ; deux « relevé du » de sens différent sur la même page, même classe que le
  badge ci-dessus.
- **Décisions d'auteur en attente** : le bloc commercial en pied de page (conflit réel entre ventes et
  crédibilité, § 3 de l'arbitrage) et le titre « en France ».

### 2026-09-28 (soir) — « Qui paie » : charte graphique appliquée aux cinq figures, texte relu

**Figures** (`scripts/generer_figures_qui_paie.py`, cinq SVG + PNG régénérés). La charte du 28/09
s'applique désormais aux deux générateurs du dépôt, et non au seul volet 1 :

- **Deux couleurs de données au maximum.** L'aqua `#1baf7a` est retiré — il faisait une troisième
  couleur et avertissait en contraste. Le gris moyen `#898781` prend la série secondaire (services
  publics **valorisés par imputation** : la composante qui porte la convention de calcul), précédent
  déjà validé dans `update_dette_insee.py`. **Aucune teinte nouvelle**, donc rien à soumettre à
  `validate_palette.js`. Vérifié : l'aqua ne subsistait nulle part ailleurs dans le dépôt.
- **Étiquetage direct** : les légendes à pastilles de F2 et F5 sont supprimées ; chaque série est
  nommée à la hauteur de son segment dans la dernière catégorie, placement **calculé**
  (`etiquettes_directes`, tri + écart minimum + bornage), jamais estimé au caractère.
- **Valeur terminale en ancrage** : dernier dixième / dernier groupe d'âge en corps 12 semi-gras.
  Pour les deux panneaux classés par rang (F1), l'ancrage est la valeur **dominante**, calculée par
  `max` — dans une série sans axe du temps, « terminal » n'a pas de sens.
- **Grille horizontale seule, quatre à cinq lignes** : F2 passe de 8 graduations à 5, F5 de 10 à 4.
- **Chiffres tabulaires** sur toutes les figures ; **échelle typographique commune** aux deux
  générateurs (`TY_TITRE`…`TY_MINEUR`, mêmes noms, mêmes valeurs) ; cartouche déjà présent.
- **Sans objet, dit et non tu** : bandes datées (aucun axe du temps sur ces cinq figures) ; grille,
  valeur terminale et bandes sur le schéma F3, qui n'est pas une figure de données.

**Deux défauts trouvés en REGARDANT le PNG**, non en relisant le code — comme la charte le prévoit :
les deux clés de couleur du solde net étaient chacune du côté **opposé** aux barres qu'elles
décrivaient ; et la barre de D7 (−1,8) faisait un pixel, donc une valeur attachée à une marque
invisible. Corrigés, puis revus au rendu.

**Texte et structure.** Trois défauts de référence corrigés : un pronom sans antécédent dans
« Les générations futures » (« ils héritent de ce qu'il a financé ») ; un participe détaché de son
nom dans le paragraphe du solde financé par endettement ; « les figures ci-dessous » désignant une
figure située au-dessus. « Dixième de niveau de vie » et « unité de consommation » sont désormais
définis à leur **première** occurrence. Le faux parallèle entre l'écart D1→D10 des prélèvements et
l'intervalle min-max des transferts reçus est levé. Titre de section passé au conditionnel
(« la charge **peut** se répartir »), comme le corps et la figure. Texte alternatif de la figure par
âge rendu exact (les prélèvements chutent **pour** les 65 ans ou plus, ils ne « diminuent » pas
« après 65 ans »). **Section « Ce qu'il faut retenir » ajoutée**, sur le modèle du volet 1, à la même
place dans l'ordre des sections.

Contrôles : `check-all.py --ci` à 0 ; build Hugo sans erreur ni avertissement ; HTML produit relu —
les cinq images portent les nouvelles dimensions lues dans leur `viewBox`, aucun shortcode non rendu.
**Non contrôlé** : rendu aux cinq largeurs en navigateur (exclu par la politique de quota).
Commentaire de `qp-tableau-redistribution.html` corrigé : il justifiait le tableau par un défaut de
contraste de l'aqua, qui n'existe plus.

### 2026-09-28 — Collectivités : « ne peuvent pas reporter sur la dette » corrigé

Trouvé en rédigeant la fiche Ressources n° 3 : la règle d'or (CGCT art. L. 1612-4, relu sur Légifrance le 28/09)
interdit l'emprunt pour le fonctionnement et le remboursement du capital, pas pour investir ; Eurostat montre un
déficit local de 17,8 Md€ en 2024. Chapeau, paragraphe du « verrou » et sa phrase en gras corrigés ; la thèse
subsiste pour le fonctionnement. La page n'a toujours ni chiffre ni figure : la fiche 3 en propose trois.

### 2026-09-28 — « Qui paie » : contre-expertise des figures arbitrée, corrections locales appliquées

Arbitrage : `D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20260927-QUIPAIE-FIGURES_arbitrage.md` (option B).
- Solde net : « en moyenne par UC » partout (page, image, carte, texte alternatif) ; contraste moyenne / personnes
  tiré des données (`benef_majo_n`, `benef_dernier_moyen`, `benef_dernier_moyen_pct`) ; conventions dites
  (services imputés, pensions, revenu « avant transferts »). **Garde** dans `generer_figures_qui_paie.py` : si le
  contraste disparaît des données, la génération s'arrête — vue mordre par mutation.
- « Quatre voies » → quatre mécanismes non exhaustifs ; nœud du schéma renommé ; inflation conditionnelle ;
  rendement réel ≠ avantage par rapport à un autre placement ; définition du coût supporté ; « n'ont pas voté » ;
  croissance nominale / taux apparent ; « par UC ».
- Figure par âge déplacée parmi les constats actuels, avec ses conventions.
- Reste ouvert (non bloquant) : libellés institutionnels du panneau A de la figure de détention.

### 2026-09-28 — Rubrique « Ressources » : livraison 1 (accès) PRÊTE, non commitée, non poussée

Arbitrage : `D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20260921-105434_arbitrage_2026-09-28.md`
(contre-avis du 28/09 accepté avec modification ; quatre décisions d'auteur acceptées, « Go »).

- **Index** `/ressources/` (4 blocs, 14 entrées) et `/en/resources/` (3 blocs, 5 entrées + *Qui paie* marqué « in French »).
  Gabarit `layouts/ressources/list.html`. **La présence vient des pages** : bloc `ressource:` en front matter
  (`bloc`, `rang`, `nature`, facultatifs `intitule`, `accueil`, `en_francais` + `titre_en`). Bloc inconnu = `errorf`
  (**vu mordre** par mutation le 28/09, restauré) ; bloc vide ou `nature` absente = `warnf`.
- **Menus** FR/EN : Ressources en troisième position (poids 22). **Pied de page** : colonne « Liens utiles / Useful links »
  + lien vers la rubrique. **Accueil** : bloc « Ressources pour comprendre et discuter » avant « Trois axes », accès
  tirés de `ressource.accueil` (FR : coût, qui paie, registre ; EN : coût, registre, glossaire).
- **Retour vers l'index** au pied de chaque page ressource (`partials/ressource-retour.html`, gabarit commun + Premier coup).
- **Renommages, adresses inchangées** : guichet → « Livres offerts — accès sur invitation » (titre, partage, surtitres,
  textes alternatifs, page transparence, **images de partage régénérées** par `og_ressources_livre_base.py`) ;
  « Ressources presse » → « Presse ».
- **Maillage** posé là où il manquait : AWP-03 FR/EN → coût + qui paie + Ressources ; Anthropie → communs négatifs +
  Ressources (et point final manquant rétabli) ; glossaire FR/EN → entrée **réversibilité sociale** (définition reprise
  mot pour mot de sa page). Déjà présents, constatés : diptyque → collectivités/générations (depuis *Qui paie*), fiche du
  livre dette → deux pages, Réversibilité → Premier coup, À propos et AWP-05 → Chercheur indépendant, Odyssée → écriture.
- `static/llms.txt` : rubrique ajoutée (FR et EN).
- Contrôles : build sans erreur ni avertissement ; `check-all.py --reseau` à 0 ; HTML produit relu (blocs, entrées,
  accès, menus, pied de page, titres). **Non contrôlé** : rendu mobile et navigation clavier en navigateur (critère 7),
  exclus par la politique de quota de la session.
- **Livraison 2** (compléments du composant de réutilisation) : non commencée ; commence par l'inventaire des écarts
  à cinq états décrit dans l'arbitrage.

### 2026-09-27 — « Qui paie » : deux figures de données de plus (solde net, âge)

**Fait.** Le second volet portait deux figures de données et un schéma ; il en porte quatre et un
schéma, toutes tirées de la même source Insee déjà archivée et hachée (`scripts/sources/`, empreinte
contrôlée à chaque exécution) :

- **F4 — contributeurs nets et bénéficiaires nets par dixième** (figure 2a) : deux panneaux, deux
  unités (euros par UC, puis part de personnes) — jamais deux échelles sur un axe. Le générateur
  contrôle que `i+ii+iii` redonne le solde net publié, et que la bascule contributeur/bénéficiaire
  est unique (D8) avant de laisser la prose l'écrire.
- **F5 — prélèvements et transferts par âge du ménage** (figure 1e), dans la section des générations
  futures, avec les deux limites dans l'image et dans le texte : les pensions y sont comptées en
  transferts reçus, et une photographie d'année ne désigne aucun payeur futur.
- FAQ : une question de plus (« qui reçoit plus qu'il ne verse ? »), chiffrée par placeholders.

**Non fait, et pourquoi.** Série longue de la détention par les non-résidents (elle aurait été la
figure la plus proche du ciseau de la page du coût) : **l'AFT refuse le téléchargement automatisé
(HTTP 403)**. À reprendre par une série Banque de France identifiée, ou par un relevé manuel daté.

**Contrôles** : `check-all.py --reseau` 8/8 à 0 ; build sans avertissement ; les deux figures vues au
rendu (libellés d'axe descendus après le premier essai) ; 5 cartes dans « Réutiliser », 5 questions
en JSON-LD, aucun placeholder non résolu.

### 2026-09-27 — Amazon Attribution câblé : les clics du site vers amazon.fr deviennent mesurables jusqu'à la vente

- 14 balises (6 livres × broché/Kindle + *Anthropy* EN sur .fr), campagne « Site stephane-lalut.com - FR ».
  Elles avaient été créées le 15/08 sans jamais être posées, d'où 0 clic en six semaines. Les deux groupes
  *Promesses* ont été ajoutés le 27/09.
- **Une seule source**, `data/attribution_fr.yaml` (ASIN → maas). **Un seul organe**, `partials/amazon-href.html`,
  appelé par chaque lien de CLIC amazon.fr (bouton, popover, `appel-livre`, `amazon-buttons`, `amazon-dropdown`,
  `ressources-rupture`). Le JSON-LD garde l'URL canonique. Seule exception : les 4 liens écrits dans le corps
  de `/offrir-un-livre-kindle/` sont balisés en dur. Un gabarit `render-link` global avait été essayé, puis
  retiré : il cassait la résolution des liens relatifs du rendu par défaut (vu au diff de build).
- **Témoin** : build HEAD contre build nouveau, balises retirées. Résultat : identique, hormis les guillemets
  de minification et le hachage des images OG (dépend du dossier de build). 14/14 ASIN, 23 pages, 0 balise
  dans un JSON-LD. `check-all --ci` à 0.
- **Condition de mort** : campagne close, on retire le fichier de données et le partial ; livre retiré de la
  vente, on retire sa ligne. Limite affichée par Amazon : une partie des conversions en France et en
  Allemagne n'est pas mesurable pour l'instant, correction annoncée pour le 30/09.

### 2026-09-23 — Ressources offertes : *Promesses* ouvert, et une carte de partage par livre

- **Promesses ouvert** (`ab79293`) : 4 liens prépayés au guichet (`promesses-2027: true` sur `/stock`),
  page sortie de brouillon, slug dans `$order` ; 6 cartes sur la page mère, 6 pages à `200` au carnet.
- **Carte de partage par livre** (demande auteur) : chaque page `/ressources-offertes/<livre>/` partage
  désormais la couverture DE SON livre, la page mère garde sa carte collective. Composée au build
  (`partials/og-ressources-livre.html`, appelé par `head.html`) : fond `assets/images/og-ressources-livre-base.jpg`
  + `assets/images/livres/<livre>.jpg` ; un nouveau livre a sa carte sans geste. Fond régénérable par
  `scripts/og_ressources_livre_base.py`. Les six `og_image` recopiés ont été retirés du front matter —
  un `og_image` explicite reprend la main s'il est remis. Couverture dans le carré central 630×630
  (recadrage de l'aperçu compact WhatsApp). ⚠ Une URL déjà partagée garde l'ancien aperçu en cache
  WhatsApp : tester avec `?v=N`.
- **Carte mère refaite à six livres** (demande auteur) : grille 3×2 dans l'ordre de `$order`, même texte.
  Fabriquée par le même script, qui lit `$order` ; elle est figée : un livre ajouté n'y entre qu'en le relançant.

### 2026-09-21 (nuit, suite) — Diptyque dette, étapes 3 et 4 + P4 + pages voisines : TOUT LIVRÉ

**Fait :**

- **Figures de « Qui paie »** — `scripts/generer_figures_qui_paie.py` (local, PNG rendus dans la même
  exécution que les SVG, arrêt si cairosvg manque : pas de dérive possible, donc pas de contrôle de plus).
  **F1** détention, deux panneaux sans lien de proportion, depuis le **registre du livre** (même source que
  la p. 101) ; **F2** prélèvements et transferts par dixième, Insee Analyses n° 118 figure 1c, fichier
  archivé dans `scripts/sources/` et contrôlé par empreinte ; **F3** schéma non quantitatif. Sorties :
  `static/img/qui-paie-*`, `data/figures_qui_paie.json`, `data/` + `static/qui_paie_donnees.json`.
  Les phrases qualitatives de la page (« plus de la moitié », « varient beaucoup moins ») sont vérifiées
  par le générateur. `maj_edition.py` du livre relance ce script (étape bloquante) : la figure suit le registre.
- **Page « Qui paie »** : section « Ce que les données permettent de voir » (F1, F2 + tableau), F3 dans les
  canaux, bloc « Réutiliser » (étape 4) avant le prolongement, ancre de tête. Aucun chiffre en dur : shortcode
  `qp-val`, placeholders `{qp.*}` dans la FAQ. Shortcode `figure-svg` : dimensions lues dans le SVG.
- **P4** — « À l'échelle d'un foyer » sur « Combien coûte » FR et EN, calculé au build (`interets-par-foyer`) :
  charge Eurostat de l'année / foyers fiscaux du registre (DGFiP Statistiques n° 32, lu à la source). Précaution
  de l'arbitrage dans le texte.
- **Pages voisines** `/dette-publique-generations-futures/` et `/dette-publique-collectivites-locales/`
  réécrites au conditionnel (même diagnostic que « qui paie ») ; r < g avec le solde primaire.
- **`reutiliser.html`** : texte des données paramétrable (`donnees=`), licence nommant les producteurs réels.
- **JSON-LD FAQ, tout le site** : les réponses sortaient avec `&#39;` au lieu de l'apostrophe (texte échappé
  pour le HTML puis mis en JSON) — 44 pages, 0 entité après correction (`schema-faqpage.html`).
- **Défaut du registre du livre trouvé en construisant F1** : sous-secteurs 2 840 / 310 / 240 / 70 portés par
  aucune publication ; INSEE IR n° 79 dit 2 822,7 / 293,1 / 275,7 / 69,0. Corrigé à la source (registre,
  p. 102) ; extrait cité sur la fiche du livre aligné.

**Contrôles** : `check-all.py --reseau` 8/8 à 0 ; build sans avertissement ; rendu des trois figures vu
(légende de F2 et cadres de F3 corrigés après le premier rendu) ; anciennes formules : 0 sur quatre pages,
témoin positif sur les versions commitées.

**Reste** : EN du volet 2 non fait (P8, décision de l'arbitrage) ; figures de « qui paie » hors JSON-LD
(les quatre de la page du coût y sont).

### 2026-09-21 (nuit) — Diptyque dette, étape 2 : « Qui paie » réécrit, bandeau commun posé

**Fait** (arbitrage `D:\PRO\.claude\external-audits\ARBITRATIONS\PRO-20260921-DIPTYQUE_arbitrage.md`, § 6, étape 2) :

- **`/qui-paie-la-dette-publique/` réécrit** : thèse au conditionnel (la répartition dépend des
  usages, du financement et des ajustements ; certaines configurations *peuvent* reporter des coûts
  sur les moins mobiles) ; repère de méthode (emprunteur / créancier / bénéficiaire / celui qui
  supporte le coût, et le contrefactuel) ; quatre canaux (prélèvements, dépenses, inflation,
  restructuration ; le refinancement ne désigne aucun perdant) ; **les trois réparations** —
  avantages transmis avec la dette, financement du créancier ≠ gain net, éviction écologique à
  établir cas par cas ; objections (dont r < g **avec le solde primaire**) ; section des limites ;
  livre **après** la méthode, par `appel-livre` en fin de page. FAQ dérivée du corps : plus aucun
  chiffre en dur (« 82 % », « plus de moitié », « créanciers étrangers » retirés).
- **Bandeau commun** `{{< dossier-dette volet="1|2" >}}` (shortcode + `_reutiliser.scss`) sur « Combien
  coûte » FR et EN et sur « Qui paie » ; fonction de chaque volet affichée ; sur la page anglaise,
  le volet 2 est signalé « in French » (`hreflang="fr"`). Il remplace la ligne en italique de tête.
- **Capillarité** — mêmes affirmations sur deux pages voisines, corrigées : fiche du livre (l'extrait
  cité de la p. 102 est aligné sur **l'édition en ligne**, relue dans le PDF publié : 2 840 / 240 /
  310 Md€, « non-résidents », plus de « 30 milliards s'envolent » ; « montre » → « soutient ») ;
  `/dette-publique-generations-futures/` (FAQ et § 2 : « non-résidents », daté T1 2026, source BdF via AFT).

**Contrôles** : `hugo --minify` code 0 ; `check-all.py --reseau` 8/8 à 0 ; rendu relu (bandeaux sur les
trois pages, FAQ JSON-LD à 4 questions, première mention du livre après « D'où vient cette analyse ») ;
recherche des anciennes formulations : 0 sur le site, témoin positif sur la version précédente.

**Reste ouvert, dans l'ordre de l'arbitrage :** P4 (charge par foyer) suspendu ; **étape 3** figures
F1 (détention, depuis le registre du livre — voir le point 3 ci-dessous), F2 (Insee Analyses n° 118,
**à vérifier à la source avant construction**), F3 (schéma non quantitatif) ; **étape 4** bloc
« Réutiliser » de « Qui paie ». Pages voisines, non réécrites (hors périmètre) : l'ouverture
« la réponse tient en une phrase » de `/dette-publique-collectivites-locales/` et la FAQ catégorique
(« n'ont pas voix au chapitre », « vers les groupes captifs ») de `/dette-publique-generations-futures/`
relèvent du même diagnostic.

### 2026-09-21 — Pages dette : ponts réciproques posés ; figures suivantes À REPRENDRE après le 23/09

**Fait.** Pont visible dans les deux sens entre « Combien coûte » et « Qui paie vraiment » : en tête
de la page du coût (FR et EN, sous l'ancre « Réutiliser ») ; sous le compteur partagé de la page
« qui paie ». Arrêt volontaire ensuite : quota hebdomadaire à 93 % pour un seuil d'arrêt fixé
par l'auteur à 95 %.

**À reprendre — décidé, non construit :**

1. ✅ **FAIT le 2026-09-21** — graphe taux de marché / taux apparent. Série Eurostat `irt_lt_mcby_a` vérifiée à la source (1970-2025) ; accessoire, donc non bloquante si elle manque. Figure `taux-marche-apparent(-en)`, 4ᵉ carte « Réutiliser », grille passée en 2 colonnes. *Constat en la dessinant : les deux courbes se superposent jusqu'en 2011 ; l'écart ne s'ouvre qu'avec la plongée des taux, puis le bond de 2022 — le texte le dit ainsi.* Ancienne consigne : **Graphe taux de marché / taux apparent** (page du coût), validé par l'auteur. Il montre le
   retard de transmission que la page affirme. Série : taux à long terme Eurostat (critère de
   convergence, annuel, France) — **code du jeu à vérifier à la source** avant de coder. Même
   API, bibliothèque standard : aucune dépendance CI. Nouvelle figure du générateur + entrée dans
   `data/figures_dette.json` : la carte « Réutiliser » suit d'elle-même ; la garde imposera
   l'ajout au `git add` du workflow.
2. **Durée de vie moyenne et part indexée** — ⛔ **pas en dur dans la prose** (page
   auto-alimentée, décision verrouillée). Par le générateur, depuis une source primaire
   AFT / Banque de France à identifier ; étiquetées « dette négociable de l'État ».
3. **Détention, sur « qui paie »** : figure web dérivée du **registre du livre**
   (`03_LIVRES/dette-publique/01_SOURCE/REGISTRE_DONNEES.yaml`, bloc `infographie_detention`),
   même source que la p. 101 — jamais une seconde série. Garder son articulation : dette de
   toutes les administrations par sous-secteur, puis détenteurs de la seule part de l'État.
   Cadence annuelle (révision du livre). Le générateur vit dans le dépôt `D:\PRO`, la figure
   dans celui du site : commit site à chaque révision, et contrôle de dérive par empreinte
   (modèle `check-png-dette.py`).
   ✅ FAQ de « qui paie » : chiffres en dur **retirés** le 21/09 (nuit) ; F1 pourra y réintroduire
   des valeurs, dérivées du registre.

### 2026-09-21 — Bloc « Réutiliser » : composant à cartes, source unique des figures

**Motif.** Contre-expertise sur les maquettes A/B/C (`PRO-20260921-MAQUETTES-REUTILISER`, pièce
entrée hors navette, arbitrée) : les six fichiers se cachaient dans des parenthèses. Variante A+
retenue.

**Source unique.** `update_dette_insee.py` écrit `data/figures_dette.json` (titre, « ce que
montre », source et période, précaution, fichiers ; FR et EN). La précaution y est la même phrase
que dans le cartouche de l'image : une seule définition, dans `LABELS_CARTOUCHE`. Fichier séparé
du jeu public, dont l'empreinte décide de la date de relevé.

**Composant.** `{{< reutiliser >}}` : une carte par figure, précaution en évidence, PNG en action
principale ; citation au format du site, résumé en trois phrases, données. Taille et ratio des
vignettes lus dans les SVG réels. Aucune ligne de JavaScript nouvelle (`copy-citation.js`) ni de
style de bouton nouveau (`how-to-cite__btn`). `{{< reutiliser-ancre >}}` en tête de page et
`{{< fig-actions >}}` sous chaque figure du corps. JSON-LD : figures en `ImageObject` avec licence.

**À retenir pour les captures.** Le HTML référence son CSS par une URL absolue de production : une
capture sur `hugo server` affiche la page avec le CSS **en ligne**, donc sans les styles non encore
poussés. Construire avec `--baseURL http://127.0.0.1:<port>/` dans un dossier temporaire et le
servir tel quel.

### 2026-09-21 — Page dette : figures citables, droits par type, résumé repris

**Motif.** Contre-expertise `PRO-20260921-064850` (arbitrage archivé) : la page est
transmise comme ressource, mais elle sollicitait l'achat avant d'exposer sa méthode, sa
licence n'apparaissait qu'une fois en fin de page, et ses figures circulaient **nues** —
aucune ne portait sa source, son millésime ni sa précaution.

**Figures.** `update_dette_insee.py` pose désormais un cartouche de trois lignes au pied
des six SVG (source + millésime, précaution de lecture, licence + URL). Le cadre gagne
48 px ; les `height` des `<img>` ont suivi dans les deux pages et dans
`partials/dette-chiffres.html`, faute de quoi le ratio annoncé au navigateur mentirait.
La longueur des lignes n'a pas été estimée : **mesurée au rendu** — la première version, en
deux lignes, sortait du cadre sans rien casser.

**PNG.** Option `--png` : six PNG à 1440 px dérivés des SVG. **Rendus par la CI** depuis
ce jour, par une étape délibérément non bloquante — l'installation de la bibliothèque de
rendu porte `continue-on-error`, et `rendre_png()` ne lève jamais : si elle échoue, le
script le dit, poursuit, et les *données* sont publiées quand même. Faire dépendre la mise
à jour des chiffres d'une bibliothèque d'images suspendrait l'essentiel à l'accessoire.

Le premier arbitrage excluait ce chaînage ; il était trop binaire — GitHub Actions isole
une étape. Deux vérifications l'ont ouvert : le rendu simulé avec la police de repli d'un
runner Linux (DejaVu Sans, sensiblement plus large) montre que le cartouche tient ; et
l'isolation était déjà dans le code.

Cette tolérance a un prix, et c'est lui que garde `scripts/check-png-dette.py` : une
installation qui échoue publierait des SVG neufs à côté de PNG anciens, sans erreur.
Empreinte du SVG source, branché dans `check-all.py` hors `--ci` — un PNG périmé ne doit
pas bloquer le déploiement du site. Témoin vérifié dans les deux sens (0 → 1 → 0).
Condition de mort réécrite : il disparaît le jour où le rendu ne peut plus échouer
séparément de la publication des données.

La garde de cohérence du script (« toute sortie doit figurer dans le `git add` du
workflow ») est étendue aux PNG et au manifeste : un quatrième graphique ajouté demain
aurait sinon un PNG régénéré en CI et jamais publié. Témoin par mutation réelle du
workflow (1 → 0).

**Constaté en production le même jour** (run `35578048777`, déclenchement manuel) : étape de rendu verte, six PNG rendus et committés par la CI (`ff6c721`), SVG et données inchangés. Le PNG rendu sur le runner a été **regardé** : police de repli réelle, cartouche intact. Désormais la CI est la source des PNG — un `--png` local produirait un rendu différent (autre police) pour un contenu identique.

**Pages.** Bloc « Réutiliser cette page » : droits énoncés **par type** — données, graphiques,
texte — au point de téléchargement, plus trois phrases citables (question, apport, limite).
L'appel au livre est passé après la section méthodologique.

### 2026-09-19 — Ressources offertes : phrase de transmission, « relais » retiré, note Amazon datée

**Demande de l'auteur.** Zone de transmission de `/ressources-offertes/` et des cinq pages par livre :
« Vous pensez qu'un proche, un collègue ou un lecteur de votre connaissance pourrait être intéressé ?
Vous pouvez lui transmettre librement cette page par le moyen de votre choix. »

**Remarques externes arbitrées** (pièce archivée verbatim + SHA-256 `6600ACE9…39BB`, arbitrage
`.claude/external-audits/ARBITRATIONS/anthropie-site-20260919-ressources-offertes_arbitrage.md`) :
« relais » retiré aux deux endroits (« un lecteur, un proche, une bibliothèque ou l'auteur » ; « il devient,
s'il le souhaite, un passeur ») ; chaîne « Des livres achetés → des lecteurs invités → le savoir circule »
(le dispositif n'est pas un un-pour-un) ; « intéressé par ce livre » sur les pages par livre ; compte Amazon.fr annoncé dès l'accroche ;
note Amazon **datée** — nouveau champ `amazon_rating_date` dans les cinq fiches (la date vivait en
commentaire YAML), affichée « Note relevée en septembre 2026 » par `partials/preuve-sociale.html`, `warnf`
si absent (témoin : mutation sur Livresque → avertissement, restauré) ; page `/transparence-contacts/`
renommée « Transparence et données personnelles », URL et ancres inchangées. Accordéons du bas de page :
rejetés. `check-all.py --reseau` : tout à 0.

### 2026-09-17 — *Livresque des mots* : broché P15 (694 p., index des auteurs), nouvelle couverture, sous-titre

**Livre.** Le broché P15 a été accepté par KDP le 17/09 : sommaire, « Promenades dans le livre » et
**index des auteurs** (672 → 694 pages). Registre `data/works.yaml` v1.20 : `pages` 694, `subtitle_fr`
aligné sur la page de titre de l'intérieur et la couverture (« Anthologie inédite & éclectique de
citations » ; « inédite » avait été écarté tant que seule la fiche KDP le portait). `corpus_stats`
inchangés.

**Surfaces.** Fiche (sous-titre, pagination, FAQ « a-t-il un index ? », corps, pied), page méthode et
corpus (694 pages, index, FAQ sans pagination figée), page « offrir un livre de culture générale »
(l'objet littéraire ne se dit plus « jamais consulté »), ligne du mur `/a-propos/` FR et EN,
`static/llms.txt`. Formule retenue par l'auteur : « un fil pour flâner, un index pour retrouver ».

**Couverture.** Nouvel outil `scripts/og_couverture_livre.py` : fiche 1000×1500 tirée du master HD et
couverture reposée dans les images de partage à la pose mesurée de l'ancienne (SIFT + RANSAC :
échelle 0,200, ±4°, résidu 0,2 px ; couvertures voisines mesurées pour le masquage). **Témoin avant
écriture** : recomposition avec l'ancienne couverture, écart lissé 1,0 à 1,4 niveau sur les trois
images (`og-home`, `og-ressources-offertes`, `-dark`) ; **mutation** : un décalage de 1 px le porte à 5,4
(seuil 3). Deux défauts du témoin corrigés en route : écart brut dominé par le grain (réduction
Lanczos + rotation bicubique retenues, 4,1 contre 6,4 à 15) et flou qui mêlait la couverture voisine
au bord (lissage normalisé sur la zone visible).

**Wikidata.** Dossier `Wikidata/Import_Wikidata_Laura_2026-09-17_Livresque_P15/` : pages 672 → 694 et
sous-titre sur `Q140517745`, à exécuter par Laura quand amazon.fr affiche 694 pages.

### 2026-09-16 — Couverture de *Dette publique* : nouvelle charte ; DOI propre de la recension RFSE

**Couverture.** `assets/images/livres/dette-publique-qui-paie-vraiment.jpg` remplacée par le recto
KDP du 16/09 (décision auteur) : bleu nuit d'ANTHROPIE `#011331` (mesuré sur sa couverture Kindle)
et accent orange brûlé `#C85A2A` au lieu du marine et du jaune. Même cadrage que l'ancienne image
(recto réduit à 1000×1500, vérifié : échelle 0,488, décalage nul), mêmes tables JPEG, progressif ;
chroma 4:4:4 pour les traits orange fins (92 → 148 Ko). Une seule source sert la fiche, les
vignettes, le mur auteur et l'image de partage : build local sans erreur, variantes `_hu_`
renouvelées. Masters et traçabilité : `03_LIVRES\dette-publique\_INDEX.md`.

**DOI.** `check-all --reseau` échouait sur un fait externe nouveau : Cairn a attribué à la recension
Lemoine seule le DOI `10.3917/rfse.036.0247d` (lu à la source Crossref ; résout vers la page 247d).
Écrit en retour : `doi_review` au registre (v1.19, même logique que `wikidata_review`), `doi` de la
fiche, et lecture de `doi_review` par `sondage-noeuds-externes.py` — **témoin par mutation** : sans
la ligne, l'écart revient ; restauration vérifiée par empreinte. ⏸ Reste externe : l'item de la
recension seule `Q141072266` n'a toujours pas de DOI sur Wikidata (geste de navette, non fait ici).

**Vérifié chez l'éditeur (même jour, sur demande de l'auteur).** Crossref : `…0247` = bloc « Comptes
rendus d'ouvrages » (7 recenseurs) ; `…0247a` à `…0247g` = les 7 recensions, `…0247d` = Lemoine par
Stéphane Lalut ; `…0247h` n'existe pas. Cairn (navigateur) : la page `-page-247d` porte
`citation_doi` `…0247d` et « Par Stéphane Lalut » ; le sommaire du numéro ne liste plus que 247a-247g ;
**la page du bloc `-page-247` est « Page non trouvée »** — c'est elle que visaient `url_externe` et
`works.yaml`, donc la carte `/publications/` menait à une page morte. Repointés vers `-page-247d` ;
témoin par mutation de `check-fiches-registre.py` (lien divergent → écart ; restauré par empreinte).
⚠ Le résolveur DOI de Cairn (`v4.reseaucairn.info`) répondait 503 pour les deux DOI ce jour-là, y
compris en navigateur : panne côté éditeur, pas un verdict sur les DOI.

**ORCID corrigé (sur demande de l'auteur, session ouverte dans son navigateur).** L'œuvre put-code
`224566476` décrivait le bloc (« Comptes rendus d'ouvrages », DOI `…0247`, 7 contributeurs) : titre,
sous-titre, lien et DOI passés à la recension seule (`…0247d`, relation *self*), 6 contributeurs du
bloc retirés, ISSN conservé. Readback API publique : conforme ; `…0247` absent du profil, 37 œuvres
(pas de doublon). **Wikidata** : lot prêt pour Laura, `Wikidata/Import_Wikidata_Laura_2026-09-16_RFSE_DOI_recension/`
(DOI + pages + numéro + P361 sur `Q141072266`, P953 mort retiré des deux items) — non exécuté.

### 2026-09-15 — Relevé post-lancement : l'instrument GEO mesurait faux depuis un mois

Créneau du 15/09 (fiche `T1_SONDES_EN_2026-09-15.md`, ouvert par le déploiement France du 22/07).
Relevé exécuté : `reports/geo_audit/RELEVE_POST-LANCEMENT_2026-09-15.md`.

**Résultat principal — `audit_geo_v2.py` rendait des verdicts inversés sur l'étage Éligibilité**,
le seul étage qui autorise une correction directe du site : un faux ❌ y pousse à « réparer » ce
qui fonctionne. Cause unique, cinq surfaces : Hugo minifie et écrit les attributs **sans
guillemets** (`href=/awp/awp-01/citation.bib`) alors que les motifs exigeaient `href="…"` — 75 href
réels lus comme 1. Deux coquilles rendaient en plus leur contrôle incapable de dire autre chose
qu'« absent » : `sid=` pour `id=`, et `b<nom>` pour `\b<nom>`. Mesuré contre la source : BibTeX /
RIS / PDF Zenodo **présents et servis en 200** (déclarés ❌ contrat), **6** ancres `id` sur h2/h3
FR et EN (déclarées 0), RSS **annoncé** (déclaré absent), **21** directives `User-agent:` dont tous
les bots IA de citation (0 sur 8 déclarés). Le rapport du 11/08 portait les mêmes erreurs.

**Quatrième défaut, ailleurs** : les quatre `⚠️ API` de Wikidata ne venaient pas de Wikidata mais
du poste — `CERTIFICATE_VERIFY_FAILED, certificate has expired`, en 0,1 s, avalé par le `except`.
Seul `*.wikidata.org` échoue ; OpenAlex, Zenodo, Crossref, GitHub, OpenLibrary passent. **Le remède
vivait déjà dans le dépôt** : `check-wikidata-registre.py` le porte depuis le 02/09 — jamais
propagé à l'autre organe de la même famille, qui n'en comptait que deux. Après propagation :
19 / 8 / 15 / 14 claims.

**Corrigé** (`scripts/audit_geo_v2.py`, `scripts/audit_geo_v2.sh`) : un seul helper `attr_values()`
pour tout le fichier — la règle vit à un endroit, pas en cinq copies ; contexte TLS `certifi` ;
section **B.3** qui rend désormais le **motif** de chaque échec réseau (un `⚠️ API` muet a coûté un
diagnostic complet) ; ancres comptées sur `<h2>/<h3>` et non sur tous les `id` de la page (bon
dénominateur, mauvais grain) ; rapports écrits dans `reports/geo_audit/audit_geo_v2/` au lieu de
s'empiler à côté de leur générateur.

**Témoins** : contre-témoins tenus — `Markdown raw` reste 💡 (réellement absent), `Bingbot` reste 💡
(nommé seulement dans un **commentaire** du robots.txt : le contrôle corrigé cherche une directive,
pas une occurrence du mot). Aucune régression : sur les 104 ✅ du témoin, zéro perdu ; ✅ 104 → 115,
❌ 6 → 3, 💡 35 → 27, ⚠️ 5 → 1 — les ❌ et ⚠️ restants sont les **lignes de légende**. Le témoin de
l'état fautif est conservé (`audit_geo_v2/2026-09-15_TEMOIN_avant-correctif.md`).

**Non fait, et pourquoi** : les sondes S1–S6 et Search Console exigent la double lecture connecté /
navigation privée — geste d'auteur. L'étage Visibilité observée reste donc à **0 %** de couverture
pour ce passage ; *non mesuré* n'est pas *absent*. Les quatre échéances « T1 15/09 » du registre
des collisions sont marquées **échues et non relevées**, pas repoussées.

**Points ouverts** : écart Crossref `10.3917/rfse.036.0247d` (recension Lemoine, absente du
registre — arbitrage éditorial) ; `reports/` entièrement gitignoré (`.gitignore:45`), donc le
protocole d'engagement et les **baselines T0 non régénérables** vivent hors versionnement, filet =
sauvegarde `G:\_BACKUP_SITE_ANTHROPIE_2026-09-03\` — modifier le périmètre versionné d'un dépôt à
remote public est un arbitrage non rendu ; `anthropic-ai` (legacy) absent des directives robots.

**Collision anthropie.org** : push du **14/09** (le registre portait 23/07), 6 issues, 39 Mo, site
200 — production vivante, réception toujours nulle (0 star / fork / watcher depuis le 02/08). Pas
de fusion machine sur le canal testé : les deux objets sortent distincts. Déclencheur P3 (page
comparative) **reste fermé**.

**Nommage** : le 15/09 s'appelait « T1 » dans trois fichiers, à côté du **T1 d'octobre** du
protocole — deux objets sous un nom, dans l'index qu'on lit en premier. Le relevé porte désormais
un nom de rôle ; `GEO_PROTOCOLE_MESURE.md` § 5 et la fiche de sondes portent la distinction.

### 2026-09-14 — OpenAlex : 37 travaux soumis, et le profil revendiqué n'était pas celui que je croyais

**Geste exécuté dans le navigateur de l'auteur, à sa demande explicite.** Résultat : **46
publications analysées, 37 ajoutées, 9 déjà présentes, 0 introuvable** ; le profil affiche
« 37 pending », application annoncée sous 1 à 2 jours.

**Correction de ma recommandation du matin.** J'avais conclu « l'ancre est l'entité qui porte
l'ORCID », soit `A5134537460`. La page des réglages du compte dit autre chose : **un profil est
déjà revendiqué, et c'est `A5130851063`** — celle que la checklist du 22/08 nommait, qui porte 9
travaux et **pas** l'ORCID. Le critère ORCID était juste dans l'ignorance de ce fait ; il ne
l'était plus une fois la revendication connue.

**Arbitrage retenu — consolider sur le profil déjà revendiqué**, pour trois raisons qui vont
toutes dans le même sens : il est **éditable immédiatement** (l'autre exigerait une nouvelle
revendication, en revue manuelle puisque l'adresse du compte n'est pas institutionnelle) ; il est
**déjà déclaré** en `sameAs` sur le site et en P10283 sur Wikidata, donc en changer imposerait de
modifier ces deux surfaces ; et OpenAlex fusionne précisément ainsi — « l'entité vidée devient
inerte », il n'existe pas de bouton de fusion, déplacer les travaux **est** la fusion.

**Moyen employé** : l'option « Add from CV », qui accepte un simple `.txt` de liste de
publications. Une liste de 46 titres + DOI a été générée depuis l'API OpenAlex (les 10 entités)
**et** depuis `data/works.yaml` pour les **6 DOI SSRN** — ces six-là n'apparaissaient sur aucune
des entités inventoriées et auraient été manqués par la seule voie API. Un par un dans
l'interface, l'opération aurait demandé une centaine et demie d'actions ; elle en a demandé
quinze.

**Procédure vérifiée à la source ce jour** (`help.openalex.org/how-to/fixing-authors/`) : la page
auteur n'affiche **aucun bouton « Claim » quand le profil est déjà revendiqué** — ce qui explique
que je ne l'aie pas trouvé et m'a conduit aux réglages du compte, où le profil revendiqué est
nommé.

⏰ **À vérifier le 2026-09-17** (J+3) : `works_count` de `A5130851063` doit passer de 9 à 46, et
il faudra regarder **si l'ORCID migre** vers cette entité en même temps que les travaux qui le
portaient. S'il ne migre pas, le point redevient ouvert — l'identité aurait alors ses travaux
d'un côté et son identifiant chercheur de l'autre. Relance : `python scripts/openalex_identite.py`.

### 2026-09-14 — Identité OpenAlex : le geste auteur était bloqué par une liste qui n'existait pas

**D6 attendait depuis le 22/08 sans que rien ne le dise.** La procédure était vérifiée à la
source (pas de fonction « fusionner » : on revendique une entité, puis on lui rattache les
travaux des autres **par DOI**), mais la liste des DOI à rattacher n'existait nulle part et aucun
script ne la produisait. Le geste n'était donc pas « en attente de l'auteur » : il était
**inexécutable**. La liste citée le 22/08 en comptait 12, le relevé du 13/09 parlait de 44 sans
les énumérer.

**Mesuré ce jour par l'API publique** (`scripts/openalex_identite.py`, nouveau) : **46 travaux
distincts** répartis sur 10 entités, dont **16 déjà sur l'ancre** et **30 à rattacher**.

**L'ancre ne se choisit plus à la main : c'est l'entité qui porte l'ORCID.** L'API répond
`A5134537460` (16 travaux, ORCID `0009-0002-1794-4895`). La checklist du 22/08 nommait
`A5130851063`, qui porte 9 travaux et **pas** l'ORCID — ancrer dessus fixait l'identité sur une
entité minoritaire et sans signal. Point réglé par la mesure, pas par un arbitrage.

**Pourquoi les DOI vont par paires** : Zenodo émet un DOI *concept* et un DOI de *version*, et
OpenAlex indexe les deux comme deux travaux. Les rattacher tous les deux est correct ; cela
explique que 23 publications donnent 46 entrées.

La liste brute est remise à l'auteur dans `Downloads\OPENALEX_DOI_A_RATTACHER.txt`, prête à
coller. L'outil porte sa condition de mort : il disparaît quand deux exécutions à un mois
d'intervalle rendent « A RATTACHER : 0 ».

### 2026-09-14 — Dépôt d'AWP-07/08 : la question supposait un manque, et le manque ne se mesure pas

Contre-expertise `anthropie-site-20260914-003955` (`REASONING_AUDIT`, paquet monté cette nuit par
une autre session). Réponse `D65B8C75…475E`, 14 858 octets, **archivée verbatim avant lecture**,
parité d'empreinte vérifiée. Arbitrage complet dans `ARBITRATIONS/`.

**Verdict retenu : NE PAS DÉPOSER — mais l'argument change une troisième fois.** Le paquet
plaidait « on ne joue pas six acceptations contre une septième ». La réponse a montré que cette
asymétrie est mal spécifiée et que l'argument tient plutôt à la valeur d'attente. **Les deux
raisonnaient sur une prémisse que personne n'avait testée** : qu'AWP-07 et AWP-08 souffrent de
n'avoir aucun relais.

**Le point le plus fort de la réponse, vérifiable dans le paquet lui-même** : AWP-07 **n'est pas
sans relais**, il est engagé sur le relais 2 et toujours en examen. Or la règle verrouillée dit
« au plus un relais disciplinaire ». Le déposer ailleurs maintenant en engagerait **deux à la fois
sur le même papier** : l'option B ne manque pas de prudence, elle **viole une décision déjà
verrouillée**. Retirée du jeu, pas ajournée.

**Et la fonction de perte est assise sur rien.** Le paquet chiffrait le coût à « potentiellement
les six papiers déjà en ligne ». La source ne dit que « *may lead to rejections and account
closure* » : entre fermeture d'un compte et disparition des records publiés, **il manque un maillon
que personne n'a établi**. Tant qu'il n'est pas lu à la source, c'est une perte supposée.

⭐ **La mesure qui déplace tout, et que la réponse réclamait sans pouvoir la faire.** Compteurs du
dépôt canonique, seize records dérivés du registre :

| Papier | Relais | Jours | Vues/jour | DL/jour |
|---|---|---:|---:|---:|
| AWP-01 à AWP-06 | oui | 130 à 225 | **1,54** (moyenne) | **4,99** (moyenne) |
| **AWP-07** | **aucun** | 71 | **1,65** | **11,06** |
| **AWP-08** | **aucun** | 53 | **1,70** | **3,38** |

**Les deux papiers sans aucun relais font légèrement mieux que les six qui en ont un, sur les deux
compteurs.** ⚠ **Correction du 14/09, tour 2 : cette lecture était trop forte.** Un taux par jour
écrase une courbe qui décroît, donc il **favorise mécaniquement les papiers jeunes** ; et le protocole
de mesure du 04/07 documente un **incident de comptage Zenodo le 15/05**, qui sépare exactement mes
deux groupes. **La comparaison à âge égal n'est pas faisable** — l'interface ne rend que des cumuls.
À retenir : **la prémisse n'est pas testable**, et non « le manque n'existe pas ».

⚠ **Deux réserves, en sens opposés, et elles sont dans l'arbitrage.** Le **biais d'âge joue en
leur faveur** — 53 et 71 jours contre 130 à 225, et le trafic d'un dépôt est plus dense au début ;
`n = 2` contre `n = 6`. Et le compteur de téléchargements est **celui que la réponse demande de
suspendre** : AWP-07 EN affiche **679 téléchargements pour 57 vues, ratio 11,9, extrême du
corpus** — premier record à inspecter le jour où la provenance sera vérifiée. Le compteur robuste
est celui des **vues**, et l'écart y subsiste. Conclusion honnête : **aucun déficit mesurable**,
pas « déficit prouvé absent ».

🔧 **Défaut trouvé dans notre propre appareil, et corrigé dans le même geste.** `zenodo_stats.py`
portait une liste **codée en dur de cinq records** ; `zenodo_stats_full.py` la même. **AWP-06, 07
et 08 en étaient absents — en silence** : le tableau s'arrêtait, voilà tout. La décision du jour
portait précisément sur les deux papiers que l'instrument ne regardait pas. C'est la classe que
`check_deposits_status.py` documente déjà en tête (« un manquant déguisé en zéro ») et que le
`CLAUDE.md` du dépôt pose en règle — *la présence vient du dépôt, une exclusion peut être légitime,
le silence jamais*. **La leçon avait été appliquée à un script et pas à son voisin, dans le même
dossier.** La liste est désormais **dérivée de `data/works.yaml`** — seize records, huit papiers,
deux langues ; tout AWP du registre sans record est signalé avec son motif ; une erreur d'API est
déclarée **non mesurée** et jamais lue comme un zéro ; et une indisponibilité est réessayée trois
fois avant de conclure — Zenodo rendait `504` la veille. Vu mordre : la sortie déclare « Tous les
AWP du registre ont été mesurés ».

**L'option « diffuser sans redéposer » a déjà une tâche nommée et en attente.** La réponse la
désigne comme l'angle le plus prometteur ; ce n'est pas un espace vierge. Le bilan à 90 jours y a
trouvé un défaut majeur toujours ouvert : **l'identité de l'auteur sur le principal index
bibliographique ouvert est fragmentée en dix entités portant 44 travaux** — mesuré le 13/09, neuf
le 22/08. **C'est le seul défaut de diffusion réellement mesuré du dossier**, il s'aggrave à chaque
dépôt, et sa réparation est un geste auteur de coût faible qui porte sur les huit papiers à la
fois.

**Décision humaine, et ce n'est pas celle que le paquet posait** : faut-il traiter cette
fragmentation **avant** de rouvrir la question des relais ? Rien d'autre n'est en attente — le
rendez-vous du **11/10** sur le relais 2 reste la seule échéance, et le ratio téléchargements/vues
ne porte plus aucune décision tant que sa provenance n'est pas décomposée.

**Tour 2 du 14/09 — et la règle qui dissout la question était déjà dans le dépôt.** Pièce
`24E6B92C…94E6`, 15 017 octets, archivée verbatim avant lecture, en annexe (créneau déjà servi).

⭐ **`reports/geo_audit/GEO_PROTOCOLE_MESURE.md`, 2026-07-04, statut « protocole d'engagement »,
§ 3** : *« Seul un signal de traction déclenche une action : citation d'usage par un tiers, mail
entrant, backlink `.edu`, demande de positionnement, reprise presse. **Une métrique de volume seule
ne déclenche jamais rien** (elle contextualise). »* **Toute la question des relais est une question
de volume** — téléchargements, vues, ratio, les 105 du relais 1 — et **aucun signal de traction n'a
été rapporté.** Il n'y avait donc pas de décision à prendre. Le même fichier désigne par ailleurs
l'index bibliographique ouvert comme **« le vrai KPI »** du régime long, et rappelle un **incident
de comptage Zenodo du 15/05** qui rend les valeurs absolues fragiles. **Un paquet, trois tours de
contradiction et deux arbitrages ont été produits sans que ce fichier soit ouvert** — et c'est moi
qui l'ai manqué en premier.

⚠ **Correction de ma mesure d'hier, et le tour 2 a raison.** J'avais conclu que la prémisse « les
deux derniers papiers souffrent de l'absence de relais » **ne tenait pas**, sur des taux par jour.
Deux défauts, tous deux dans le sens qui fabriquait mon résultat : un taux par jour **écrase une
courbe décroissante** et favorise donc mécaniquement les papiers jeunes ; et l'incident de comptage
du 15/05 **sépare exactement mes deux groupes**. La comparaison à âge égal n'est pas faisable —
l'interface ne rend que des cumuls, et aucun relevé ancien n'est conservé. **À retenir : la
prémisse n'est pas testable, pas « le manque n'existe pas ».** Sous la règle du § 3, cela ne change
rien à la décision.

**Apports neufs et retenus de ce tour** : le vrai actif risqué n'est pas les six papiers mais la
**valeur d'option du canal pour les papiers à venir**, que le paquet ignorait ; et un rejet
définitif **coûte moins qu'annoncé** — le papier reste public avec son DOI, seule l'option de
distribution est perdue. Les deux erreurs du dossier allaient dans le même sens, celui de
l'immobilité. **Non vérifié** : son intuition que les six papiers relayés serviraient déjà de
portes d'entrée vers tout le corpus — la page du premier papier est bien **la plus cliquée du
site** (131 clics, 1,04 %), mais le parcours interne exigerait l'instrument de fréquentation, non
lisible.

### Synthèse — huit décisions, coût nul

| # | Décision | Qui |
|---|---|---|
| **D1** | **Aucune soumission d'AWP-07 ni d'AWP-08 au relais 1.** Le volume ne déclenche rien ; AWP-07 engagerait un second relais simultané contre une règle verrouillée ; AWP-08 est le moins compatible ; la perte inclut l'option pour les papiers futurs. | tranché |
| **D2** | **La question « relais » est close**, pas ajournée : elle ne se rouvre que sur un **signal de traction**, jamais sur un chiffre de volume. | tranché |
| **D3** | **Pas de critère de succès nouveau** : celui du protocole du 04/07 s'applique tel quel. | tranché |
| **D4** | **Le ratio téléchargements/vues sort du moteur décisionnel** — provenance inconnue, endogénéité au lien du site depuis le 13/09, incident de comptage du 15/05. Descriptif seulement, en tendance trimestrielle. | tranché |
| **D5** | **Correction du journal** ci-dessus appliquée. | fait |
| **D6** | **Le seul défaut de diffusion réel et réparable reste l'identité fragmentée sur l'index bibliographique** — dix entités, 44 travaux, en aggravation. Le protocole en fait **le vrai KPI** : ce n'est pas un à-côté. | **auteur** |
| **D7** | **Rendez-vous du 11/10 maintenu**, et ce jour-là on lit le **rendement de la cohorte**, pas un nombre de jours. | armé |
| **D8** | **Aucune nouvelle contre-expertise sur ce sujet** : trois tours, verdict convergent, inconnues restantes soit non mesurables soit exclues par le protocole. Une quatrième serait surnuméraire. | tranché |

**Ces huit décisions ne coûtent rien** : aucune soumission, aucun développement, aucun instrument
nouveau. Le seul geste restant demande une authentification et porte sur les huit papiers à la fois.

*Un dispositif de contradiction externe ne remplace pas la lecture de son propre appareil : il la
suppose. Quand elle manque, il produit du raisonnement juste sur une question qui n'avait pas lieu
d'être posée — et c'est plus coûteux qu'une erreur, parce que cela ressemble à du travail.*

**D6 élucidé le 14/09 — et la cause n'est pas chez nous.** Le rapport du 22/08 présentait
l'identité auteur fragmentée sur l'index bibliographique comme un défaut structurel à réparer.
**Trois vérifications à la source disent autre chose.**

| Maillon | Mesure du 14/09 | Verdict |
|---|---|---|
| Nos dépôts portent-ils l'ORCID ? | audit complet, 17 enregistrements | **0 bloquant** |
| L'index intermédiaire le transmet-il ? | 3 dépôts testés, pris parmi ceux qu'OpenAlex montre *sans* | **3/3 portent `nameIdentifiers`** |
| Que voit OpenAlex ? | travaux inspectés | **21 avec ORCID, 26 sans** |

**La chaîne est saine de bout en bout ; c'est OpenAlex qui n'a pas encore re-fusionné.** Nos
métadonnées ont été corrigées tout au long d'août et début septembre — les dépôts testés portent
des dates de mise à jour au 17/08, 31/08 et 13/09. **Les fiches parasites ont été créées avant ces
corrections**, à partir de métadonnées alors incomplètes. Ce n'est pas un défaut à réparer, c'est
un retard à observer.

**Indice, et je ne le prends pas pour une tendance** : la fiche ancre portait **15 travaux le
13/09, 16 le 14/09**. Un point ne fait pas une courbe, mais il est cohérent avec le mécanisme.

⛔ **Correction d'une consigne fausse** : l'ancienne fiche de rappel désignait `A5130851063` comme
la fiche à revendiquer. **Elle ne porte que 9 travaux sur 47 et pas l'ORCID.** L'ancre est
`A5134537460` — 16 travaux, ORCID rattaché. Revendiquer l'autre aurait ancré l'identité sur une
fiche minoritaire et sans signal.

**Une fiche tranchée qui était en suspens** : `A5138641837` est bien la sienne — « La commune,
variable d'ajustement de la République ? », *Revue Projet* 2026, `10.3917/pro.412.0078`. Son
absence d'ORCID s'explique : Cairn ne le transmet pas.

**Décision : mesurer avant d'agir, au 11/10 — le même jour que le rendez-vous déjà armé sur
MPRA.** Un seul rendez-vous, pas deux. Coût de l'attente : nul, l'index se lit « mensuel, passif »
d'après le protocole du 04/07. **Condition de mort écrite** : l'ancre a absorbé → dossier clos
sans geste ; rien n'a bougé → dix minutes de revendication ; l'auteur le fait avant → vérification
à la source sous 48 h et clôture. Pas de quatrième issue, et le dossier ne se reconduit pas.

**Dossier auteur autoportant monté au sas** — `D:\CONTRE_EXPERTISE\2026-09-14_IDENTITE_OPENALEX\`,
quatre fichiers, ouvert dans l'explorateur : ce que c'est, ce qui a été mesuré, la marche à suivre
si l'auteur choisit d'agir, et les **31 DOI à coller, tous avec un DOI, aucune saisie manuelle**.
**Procédure vérifiée à la source ce jour** — la documentation d'OpenAlex énonce « *Fixing authors :
No ticket needed — claim it and fix it yourself* ». La revendication passe par une
authentification : c'est la seule raison pour laquelle ce dossier existe.

⛔ **CORRECTION, une heure plus tard : tout ce qui précède sur l'ancre est caduc, et le geste était
déjà fait.** Une autre session a exécuté la consolidation le matin même, avec l'auteur, dans son
navigateur : **46 publications analysées, 37 ajoutées, 9 déjà présentes, 0 introuvable**, profil à
« 37 pending », application sous un à deux jours. **Et sur `A5130851063`, pas sur `A5134537460`.**

**Pourquoi mon critère était faux, et c'est instructif.** Je raisonnais sur les interfaces publiques,
qui ne montrent qu'une chose : quelle fiche porte l'ORCID. **Elles ne montrent pas qu'une
revendication existe déjà** — cela ne se lit que dans les réglages du compte, en étant connecté.
`A5130851063` était déjà revendiquée, donc **éditable immédiatement**, quand l'autre aurait exigé une
nouvelle revendication en revue manuelle ; elle est en outre déjà déclarée en `sameAs` sur le site
et en `P10283` sur Wikidata. *Le critère ORCID était juste tant que la revendication existante était
inconnue.* Une mesure extérieure ne pouvait pas atteindre ce fait.

**Ce qui reste vrai de mon relevé** : la chaîne de métadonnées est saine de bout en bout — c'est ce
qui explique que les 37 soumissions devraient prendre sans résistance. **Ce qui est retiré** : la
recommandation d'ancre, et l'échéance au 11/10. **La bonne date est le 2026-09-17**, posée par la
session qui a agi : `A5130851063` doit passer de 9 à 46 travaux, et surtout **l'ORCID doit migrer
avec les travaux qui le portaient**. S'il ne migre pas, l'identité se recoupe autrement — les travaux
d'un côté, l'identifiant chercheur de l'autre — et le point rouvre sous une forme différente.

**Le dossier du sas est neutralisé** : marche à suivre et liste de DOI renommées `PERIME`, `01`
réécrit en « rien à faire », correction portée en tête de `02`. ⚠ **Le
dossier avait été ouvert dans l'explorateur avant que je voie les commits de l'autre session** : c'est
la fenêtre où l'auteur aurait pu suivre une consigne fausse. J'avais relevé les sessions pairs en début
de session, pas avant d'écrire — **le relevé se refait avant de produire, pas une fois par jour.**



### 2026-09-14 — Contrôle des dépôts : la décision était dans le code, la sortie disait le contraire

Contrôle demandé sur la foi de l'audit plateformes du **2026-08-02**, dont la recommandation n°1
était « déposer AWP-07 et AWP-08 sur SSRN ». Deux prémisses de la consigne sont périmées, et
`check_deposits_status.py` le montre : **AWP-07 n'a jamais été déposé sur SSRN** (`status:
planned` dans `works.yaml`, page auteur vérifiée le 17/08) — il n'y a donc aucune acceptation à
attendre ; et SSRN est passé en **NO-GO pour AWP-07/08** le 2026-08-17, source relue : *frameworks*
en « Content types that are typically NOT accepted », critère d'entrée « original findings »,
rejets finaux sans appel, et « high submission volumes may lead to rejections **and account
closure** » sur un compte qui porte six acceptations. Rien déposé, donc rien à porter dans
`works.yaml`.

**Défaut corrigé dans le même passage.** La grille imprimée par le script annonçait
« **GO (EN)** — SocArXiv/OSF, accepté à tout stade », alors que le canal est **clos aux papiers
conceptuels depuis le 2026-08-05** après deux refus sur le fond d'AWP-01 EN — décision écrite
vingt lignes plus haut dans le même fichier, en commentaire, et contredite par la sortie. La
section OSF aggravait la lecture : « file d'attente restante : aucune » suivi de « ne déposer le
suivant qu'après acceptation du précédent » se lit comme une invitation à déposer, alors que la
file est vide **par décision, pas par disponibilité**. Les deux lignes disent maintenant ce que le
dépôt sait. Classe *état déclaré ≠ état réel*, appliquée à un instrument : ce qu'il imprime est ce
que l'auteur lit, et c'est sur cette lecture que se déposerait un papier.

**MPRA** : rien à rouvrir, arbitré le 13/09 — AWP-07 (`130468`) est « Under review », pas refusé,
et 97 % de sa cohorte d'août est dans le même cas ; vérification au **11/10/2026**, sur le
rendement de la cohorte et non sur un nombre de jours.

### 2026-09-13 — PDF des AWP : on ne peut pas les ouvrir, on ne pouvait que les télécharger — et le bouton de l'autre langue mentait

**Point de départ, une question d'auteur sur téléphone** : depuis un iPhone, un PDF du site
n'arrive pas à l'écran, il atterrit dans Fichiers → Sur mon iPhone → Téléchargements. Mesuré
plutôt que supposé — `curl -sIL` sur un fichier Zenodo, avec et sans `?download=1`, même
réponse dans les deux cas :

```
content-type: application/octet-stream
content-disposition: attachment; filename=AWP-08_reversibilite_sociale.pdf
```

`attachment` **interdit** l'affichage dans l'onglet et `application/octet-stream` empêche même
le navigateur de savoir que c'est un PDF. Le parcours n'était donc pas un défaut d'ergonomie du
site : c'était la seule issue possible tant qu'un bouton pointait vers ce lien. Zenodo expose en
revanche un lecteur intégré, `/records/<id>/preview/<fichier>`, qui rend le même PDF en HTML
(`text/html`, viewport `device-width`, pdf.js) — lisible d'un tap, sans téléchargement. Non
encapsulable (`x-frame-options: sameorigin`), donc ouvert en onglet.

**Arbitrage auteur du jour** : « les instruments de mesure ne sont pas prioritaires ; le service
au lecteur l'est — toujours simple pour le lecteur ». Trois conséquences appliquées dans le même
commit :

1. `partials/awp-preview-url.html` (nouveau) — un seul organe qui dérive l'URL du lecteur, trois
   appelants. Rend une chaîne vide hors Zenodo, l'appelant doit tester : un futur PDF hébergé
   ailleurs ne peut pas produire un bouton « Lire en ligne » qui téléchargerait.
2. Sidebar de l'article : **Lire en ligne** en action principale, puis **Télécharger le PDF (FR)**
   — l'ancien libellé « PDF (FR) » ne prévenait pas qu'il déclenchait un téléchargement. Carte de
   liste : « Lire le PDF », qui mène au lecteur.
3. **Routage de convergence désarmé côté site.** `data/convergence_routing.json` promouvait la
   notice Zenodo en bouton principal quand un record manquait de vues : **11 records sur 17** ce
   jour, soit une majorité d'articles plaçant une fiche de métadonnées devant le texte. Le
   collector continue de produire le fichier ; il ne pilote plus l'ordre des CTA.

**Défaut préexistant trouvé par le contrôle de la sortie, pas par la relecture du template.**
Le bouton PDF de l'autre langue était faux sur **16 pages sur 16** : absent sur les 8 pages FR,
et sur les 8 pages EN il portait le libellé « (FR) » au-dessus du fichier **anglais**. Cause :
`$.Site.GetPage .url` recevait une URL de sortie (`/en/awp/awp-08/`) là où `GetPage` résout un
chemin de contenu — nil côté FR, page courante côté EN. Corrigé par `.Translations`, le lien
natif que Hugo établit entre `awp-NN.md` et `awp-NN.en.md` ; la langue du libellé se **dérive**
désormais de la page pointée au lieu d'être recopiée. Classe *état déclaré ≠ état réel* : rien
n'échouait, le bouton servait simplement l'autre fichier.

**Mesures après correction** — 16 pages construites : lecture en ligne présente 16/16, bouton de
traduction correct 16/16 (0 faux, 0 absent) ; les 16 URL de lecture répondent 200 **et** servent
un lecteur pdf.js 16/16 ; contre-témoin sur un nom de fichier inexistant : 0, le contrôle sait
donc distinguer. `python scripts/check-all.py --reseau` : 6 contrôles, tout à 0. Premier essai du
contrôle écarté : sa regex exigeait `href="…"` que le `--minify` supprime, et il rendait 16 faux
« absent » — un parseur qui ne sait pas lire n'a pas trouvé un vide.

**Point fermé le 2026-09-14, arbitrage délégué par l'auteur.** `data/convergence_routing.json`
est supprimé du dépôt : plus aucun template ne le lisait, et un fichier de configuration que
personne ne lit finit par être cru. Côté collector, `--route` n'écrit plus rien et le dit, le
lanceur quotidien `data/convergence.bat` perd l'option, et la section du rapport s'intitule
désormais « Contrôleur de routage — DÉSARMÉ (mesure seule) » — sans quoi elle aurait continué
d'affirmer chaque jour une action qui n'a plus lieu. La mesure, elle, est intégralement conservée :
c'est l'action qui tombe, pas le diagnostic. Vérifié le 2026-09-14 : `--route` relancé n'a pas
recréé le fichier. Détail du geste dans `01_SITE/collector/PROJECT_STATUS.md`.

Vérifié aussi dans le même passage : aucune autre surface du site n'est pilotée par un instrument
de mesure. Les `site.Data` restants sont l'identité auteur, les chiffres de dette et les registres
d'œuvres — du contenu, pas des compteurs. La règle « le lecteur d'abord » n'a donc qu'un seul cas
d'application ici, et il est traité.

### 2026-09-13 — Rappel J+90 : l'audit existait déjà ; ce qui a bougé, et trois cellules remplies

**Le rappel qui a sonné ce jour demande un travail fait le 22/08.** `audits/diagnostic-compare-2026-08-22.md`
est l'audit J+90 — J+91 exactement, base `diagnostic-2026-05-23.md`, HEAD `b399315`, 244 commits.
Il couvre la checklist entière, y compris les quatre décisions propres au J+90 (§ 7) et les trois
gestes auteur (§ 7.5). **Il n'est pas refait.** Le rappel, lui, n'avait pas de condition de mort :
il a survécu à son objet — et son § A3 disait déjà que **c'est la checklist qui a vieilli**, pas le
dossier. Sa suppression est un **geste auteur**.

Ce qui suit n'est donc pas un second J+90 : c'est **l'écart mesuré depuis le 22/08**, plus les
cellules que le § 5.7 déclarait non lues et que la session a pu lire.

**G3 — ORCID : FAIT.** Le dossier porte 38 travaux et le DOI `10.3917/rfse.036.0247` y est.
⚠ Il y entre sous le titre générique de Cairn, « Comptes rendus d'ouvrages », et non sous le titre
de la recension : c'est la classe de dégradation de titre que le dossier connaît déjà côté SSRN.
Le geste a porté ; ce qu'il a déposé mérite d'être relu.

**G1 — OpenAlex : aggravé, et la checklist désigne la mauvaise fiche.** Chaque entité a été
vérifiée **par ses travaux**, pas par son nom affiché :

| | 22/08 | 13/09 |
|---|---|---|
| entités confirmées siennes (par DOI) | 9 | **9, portant 44 travaux** |
| + entité portant son ORCID, non confirmée par DOI | — | **1** (`A5135768240`) |
| homonyme au statut incertain, à ne pas revendiquer | — | 1 (`A5138641837`) |
| DOI à rattacher | 12 | **44 distincts** |

⛔ **`A5130851063`, l'identifiant que la checklist nomme, ne porte que 9 des 44 travaux et
n'a pas l'ORCID.** L'entité la plus riche est **`A5134537460`** — 15 travaux, ORCID
`0009-0002-1794-4895` attaché. Revendiquer celle de la checklist, c'est ancrer l'identité sur une
entité minoritaire et sans signal ORCID. **L'ancre proposée change ; le choix reste à l'auteur.**
Et la liste de 12 DOI du 22/08 est périmée : elle en compte 44 aujourd'hui.

**Cellules du § 5.7 remplies ce jour — Search Console, lue via Chrome.** Trois mois glissants au
13/09 : **354 clics, 53 700 impressions, CTR 0,7 %, position moyenne 6,8.**

| Page | Clics | Impressions | CTR |
|---|---|---|---|
| `/awp/awp-01/` | 131 | 12 606 | 1,04 % |
| **`/en/quest-ce-que-lanthropie/`** | 105 | **36 457** | **0,29 %** |
| `/` | 33 | 560 | 5,9 % |
| `/livres/lodyssee-des-idees/` | 18 | 239 | 7,5 % |
| `/quest-ce-que-lanthropie/` | 13 | 1 915 | 0,68 % |

**Le fait central, et il n'était pas prévu par la checklist.** La page concept **anglaise** porte
**68 % des impressions du site** et les convertit à **0,29 %**. Au niveau des requêtes, la grappe
anglaise (`anthropy`, `anthropy meaning`, `anthropy definition`, `what is anthropy`) pèse
**26 236 impressions pour 65 clics — 0,25 %** ; la grappe française (`anthropie`, `anthropie
définition`, `l'anthropie`) pèse **11 608 impressions pour 122 clics — 1,05 %**. L'anglais est vu
deux fois plus et cliqué quatre fois moins. ⚠ **Observation à vérifier avant d'en faire une cause** :
la page concept EN vit sur un **slug français**, `/en/quest-ce-que-lanthropie/` — ce que voit un
lecteur anglophone dans la SERP. Toucher cette URL engage 36 000 impressions : **arbitrage auteur,
rien n'a été modifié.**

**Confusion « Anthropocène » : mesurée, et négligeable.** Requêtes contenant `anthropoc` sur trois
mois : **5 impressions, 0 clic**, position 5,4 — soit **0,009 %** du total. La crainte portée par
la checklist depuis mai est levée par un chiffre, pas par une impression.

**Cellules restées non lues, et le motif de chacune — ce ne sont pas des zéros.**

| Instrument | État au 13/09 | Motif mesuré |
|---|---|---|
| **Zenodo** (téléchargements par AWP) | **non lu** | `zenodo_stats.py` → **HTTP 504 deux fois** avec jeton ; `curl` sans jeton → **403** sur l'API *et* sur la page publique (client refusé) ; navigation navigateur non autorisée sur le domaine. L'instrument est en défaut, ce n'est pas un résultat nul. |
| **GoatCounter** | non lu | tableau privé, inchangé depuis le 22/08 |
| **Bing « AI Performance »** | non lu | authentification interactive |
| **SSRN** `11065608` | non concluant | 403 anti-bot, comme au J+0 et au J+90 |
| **Backlinks `.edu`, mentions presse** | non instruit | recherche manuelle |

**La position ne sauve pas l'explication simple — mesuré, puis écarté.** L'hypothèse la moins
coûteuse était que la page anglaise se classe plus bas et que son CTR suive. Elle est fausse :
« anthropy meaning » est en position **5,4** pour **0,3 %**, « anthropie définition » en position
**5,6** pour **0,9 %**. Position voisine, CTR trois fois moindre. Par pays, l'écart États-Unis /
France vaut **une** position (7,0 contre 6,1) et un facteur **cinq** de CTR (0,3 % contre 1,5 %).
Le classement n'explique pas l'écart ; autre chose le fait.

**La page anglaise a déjà fait le travail de désambiguïsation — et ça ne suffit pas.** Sa FAQ
porte **14 entrées**, deux de plus que la française, dont **quatre distinctions explicites** :
l'entreprise d'intelligence artificielle au nom voisin, un **rassemblement britannique nommé
*Anthropy***, l'ère géologique, et le principe cosmologique homonyme. Le contenu dit donc déjà,
noir sur blanc, ce que la page n'est pas — et le CTR reste à 0,29 %. **Cela désavantage
l'hypothèse « la page ne dit pas assez ce qu'elle est » et renforce celle de l'intention de
recherche.** Le levier restant n'est pas dans la page : il est dans ce que l'utilisateur voit
**avant** de cliquer.

⚠ **Une erreur de cette session, corrigée avant tout envoi et dite ici.** La première version du
paquet affirmait l'inverse — que la page anglaise ne portait aucune distinction avec l'entreprise
d'IA. L'affirmation venait d'une **lecture tronquée** du fichier source, arrêtée à la vingt-deuxième
ligne, et non d'une mesure : conclure de ce que l'instrument ne montre pas. Elle était rangée en
« fait établi, ne pas revérifier », c'est-à-dire à l'endroit exact où un contradicteur ne l'aurait
pas contrôlée. Le paquet a été refait, le créneau d'audit écrasé délibérément, et **la correction
est écrite dans le paquet lui-même** (§ 10) pour que le contradicteur sache ce qui a basculé.

⚖ **Contre-expertise ouverte — `anthropie-site-20260913-101742`, type FACT_CHECK, statut
`AWAITING_MANUAL_SEND`.** La question est décidable et son coût est réel : faut-il réécrire la page
anglaise — titre, description, FAQ, voire URL canonique — ou ce CTR tient-il à une intention de
recherche que la page ne peut pas satisfaire ? Les deux réponses commandent des gestes opposés, et
l'une engage 36 457 impressions par trimestre de façon peu réversible. Six hypothèses numérotées,
la plus fragile en tête et **déclarée comme telle** : celle du chemin d'URL en langue étrangère a
été formée *en regardant l'URL*, pas en mesurant. Six décisions sont verrouillées dans le paquet
pour qu'il ne rouvre rien — le nom du concept, l'interdit des pages par requête, la clôture de la
confusion « Anthropocène », le bilan du 22/08, le dépôt canonique, le bilinguisme.

**Vérifié, pas supposé** : la pièce du sas est **octet pour octet** celle de l'OUTBOX
(`21903538…411778` des deux côtés, 12 329 octets), il n'existe **aucune copie survivante** de la
version fautive — le créneau a été écrasé en place, vérifié par énumération du sas et de
l'OUTBOX —, et son encodage est sain : BOM UTF-8, **zéro** caractère de remplacement — le
contrôle par `grep` rendait ici un faux zéro, seule la lecture Python fait foi, et `.claude/` est bien couvert par `.gitignore:15`, donc aucun risque de
fuite par le remote public. **L'envoi reste un geste auteur** ; le dossier a été ouvert dans
l'explorateur.

**Réponse reçue le 13/09, archivée puis arbitrée.** Capture verbatim `67DE1E80…2EB8`, 15 609
octets, archivée **avant toute lecture** ; copie déposée et copie d'archive vérifiées identiques
octet pour octet. Statut `RESPONSE_ARCHIVED`, arbitrage dans `ARBITRATIONS/`.

⚠ **Le `FACT_CHECK` demandé n'a pas été livré.** Le paquet réclamait, pour chacune des six
hypothèses, un verdict avec **URL, date de source et citation exacte**. La réponse n'en porte
**aucune** : les six hypothèses sont exactement aussi peu vérifiées qu'avant. La réponse se
désigne elle-même comme une relecture « avant envoi au contradicteur » — elle s'est comprise
comme un contrôle amont. **La vérification factuelle reste entièrement à faire**, et le dossier
révisé devra partir vers un canal de recherche sourcée. Ce n'est pas une perte : un audit de
raisonnement non demandé qui trouve un défaut réel vaut mieux qu'une vérification complaisante.
Mais il faut nommer ce qui est rendu, sinon on classe « vérifié » un dossier qui ne l'est pas.

**`ACCEPTÉ` — et cela invalide l'architecture du paquet, pas ses mesures.** Le § 6 posait :
*si H1 ou H2 est confirmée, alors le CTR n'est pas un défaut de la page, donc ne rien toucher*.
C'est faux. Une SERP structurellement difficile explique **le plancher général** ; elle ne dit
rien de **notre distance au plafond atteignable**. Une page peut très bien sous-performer de
moitié à l'intérieur d'un environnement déjà pauvre. **H3 — le contrefactuel chiffré — devient
la charnière de la décision, à la place de H1.** J'avais construit un dossier qui demandait une
cause là où la décision dépend d'un **écart à une référence** : « pourquoi 0,29 % ? » n'était
pas la bonne question.

**`REJETÉ` — bon instrument, calcul exact, conclusion fausse.** Le contradicteur isole le
sous-ensemble explicitement définitionnel (12 612 impressions, 38 clics, 0,301 % — arithmétique
re-vérifiée, exacte) et conclut que le redressement attendu si les homonymes étaient la cause
principale **« n'apparaît pas »**. Il l'a comparé à la **page entière** au lieu de la **requête
nue**, la seule vraiment ambiguë :

| Découpage | Impressions | Clics | CTR |
|---|---|---|---|
| `anthropy` **nue** | 13 624 | 27 | **0,198 %** |
| sous-ensemble **définitionnel** | 12 612 | 38 | **0,301 %** |

**Le redressement existe : ×1,52.** Et le **témoin français**, sur le même découpage, l'établit
comme un fait de langue : `anthropie` nue 1,049 % → `anthropie définition` 0,912 %, soit
**×0,87 — en français le qualificatif DÉGRADE**. La même opération produit un effet **inverse**
dans les deux langues : signature d'une contamination présente côté anglais, absente côté
français. Retenu malgré tout : la contamination **ne peut pas porter seule** le déficit, 0,301 %
restant très loin du français. *Cause de son erreur : il a mesuré son mécanisme sur une seule
population, alors que le contrôle français était dans le paquet qu'il lisait.*

**Décidé sans arbitrage d'auteur** : le changement d'URL canonique est **écarté** — son bénéfice
repose sur l'hypothèse la plus spéculative du dossier, pendant que son coût est réel ; le paquet
est **révisé** avant tout nouvel envoi (le lien « H1 ou H2 ⇒ ne rien faire » disparaît, H1 se
scinde en requête nue / requêtes définitionnelles, trois hypothèses s'ajoutent — extrait
réellement affiché, sous-performance à configuration comparable, fraction de trafic récupérable) ;
et **la réécriture de titre et description devient un test réversible**, pas un remède.

⚠ **Un angle mort que le paquet n'avait pas** : la métadonnée écrite n'est pas l'extrait affiché,
le moteur réécrit. Sans contrôle de ce qui s'affiche réellement, un test de réécriture peut
rendre un **faux négatif** — texte changé, extrait inchangé, et l'on conclurait que le message
n'y fait rien.

**Restent à l'auteur, et seulement eux** : le relevé manuel des SERP réelles sur quatre à six
requêtes — interroger un moteur de façon automatisée n'entre pas dans ce que cette session
s'autorise — et **une question stratégique que personne n'a posée** : la page anglaise porte
68 % des impressions pour 30 % des clics, mais *faut-il* récupérer ce CTR ? Cent clics
trimestriels de plus sur une page de concept ne valent pas mécaniquement un effort équivalent
placé ailleurs. La consultation a éclairé le « comment » ; le « faut-il » n'appartient pas à
l'arbitrage.

🔧 **Incident du dispositif, trouvé par sa propre garde.** L'import de la réponse a **refusé** de
mettre à jour l'état : deux lignes de ledger pour un seul audit. Cause : l'identifiant est lu
**dans le paquet**, donc la reprise forcée de 10:21 a réutilisé celui de 10:17, puis le ledger a
**ajouté** une ligne au lieu de remplacer — la garde d'import (« exactement une ligne par
audit ») avait raison, c'est l'écrivain qui avait tort. La capture verbatim, elle, avait bien eu
lieu : le verrou essentiel a tenu. Ledger sauvegardé puis assaini — la ligne périmée pointait un
chemin dont les octets avaient changé, sa trace est passée en colonne `notes` de la ligne qui
survit. `New-ExternalAudit.ps1` corrigé pour **remplacer** au lieu d'ajouter, sauvegarde
`.bak-20260913`, ASCII pur et syntaxe PowerShell revérifiées. Aucun identifiant perdu, aucun
doublon restant — contrôlé par énumération.

**Tour 2 — pièce externe reçue le 13/09 à 11:23, archivée puis arbitrée.** Capture verbatim
`420B124D…7889`, 4 886 octets, posée **avant lecture**, parité d'empreinte vérifiée.
⚠ **Enregistrée en annexe, pas en consultation** : l'import refuse un second dépôt dans un
créneau déjà servi — un paquet, une réponse. L'enregistrer autrement aurait exigé de fabriquer
un envoi qui n'a pas eu lieu. Le ledger ne la compte pas ; l'archive la conserve.

**Elle concède les deux verdicts du tour 1** : son passage précédent n'était pas le `FACT_CHECK`
demandé, et le redressement ×1,52 existe — « ma formulation était trop forte ». Sa seule
contestation porte sur le témoin français, qui ne serait pas un contrôle *causal* puisque langue,
SERP, concurrents et géographie changent ensemble. **`ACCEPTÉ` sur la méthode, `REJETÉ` sur la
cible** : elle attaque une conclusion que l'arbitrage n'avait pas tirée — il disait déjà que la
contamination « ne peut pas porter seule le déficit ». Et l'usage étroit survit : le bras français
ne servait pas à estimer le CTR anglais atteignable, mais de **témoin négatif sur l'opération** —
si un qualificatif définitionnel augmentait mécaniquement le CTR, le français le montrerait aussi ;
il montre l'inverse. Cela écarte une explication concurrente, cela n'en établit aucune.

**`ACCEPTÉ` et exécuté dans la foulée : la décomposition par intention.** Mesure à la source sur
la page seule — 375 requêtes, le top 10 couvrant **76 %** des impressions :

| Classe d'intention | Impressions | Clics | CTR |
|---|---|---|---|
| requête **nue / ambiguë** | 13 544 | 29 | **0,21 %** |
| **définitionnelle explicite** | 12 987 | 41 | **0,32 %** |
| **francophone servie par la page ANGLAISE** | 1 327 | 8 | **0,60 %** |
| **navigationnelle homonyme** | **0 identifiée** | — | — |

**Terminal** : mobile 21 405 impressions à 0,3 %, ordinateur 9 150 à 0,3 %, tablette 543 à 0,2 %.
**Le CTR est identique sur les trois** — la dimension réclamée n'explique rien, et c'est un
résultat, pas une case vide. Elle reste utile : **69 % des impressions sont mobiles**, là où
l'extrait affiché est le plus court.

⚠ **Deux gardes sur cette table.** Le zéro d'homonymes **ne confirme ni n'infirme** la
contamination : la console ne montre que les requêtes où ce site a été affiché, et qui tape le nom
de l'entreprise ne voit jamais cette page. Et les taux élevés de la queue sont du **bruit** —
`anthropie meaning` à 3,7 %, c'est 2 clics sur 54 impressions.

**La taille de l'enjeu, enfin chiffrée — et c'est elle qui répond au « faut-il ? ».** Sur le bloc
définitionnel, seule population où une réécriture d'extrait peut agir (12 987 impressions à
0,32 %) : porté à 0,50 % il rendrait **+24 clics par trimestre** ; au taux définitionnel français
de 0,91 %, **+77** ; au taux français sur requête nue, **+95**. À rapporter aux **354 clics
trimestriels du site entier** : entre 7 % et 27 % du trafic total. **Considérable en proportion,
modeste en volume.**

⚠ **Un facteur de la formule reste non mesurable.** Le tour 2 propose de convertir en valeur
d'opportunité — impressions récupérables × gain de CTR × **valeur d'un clic**. Les deux premiers
sont désormais chiffrés ; le troisième ne l'est pas, et le dépôt sait pourquoi : aucun clic sortant
n'est instrumenté (`GEO_COMMERCIAL_FUNNEL.md`, constat F8, pages vues seules). **La décision sera
jugée, pas calculée.**

**Une fuite mineure, nommée et non traitée** : 1 327 impressions de requêtes **françaises** sont
servies par la page **anglaise** à 0,60 %, quand la page française convertit à 1,05 % sur la même
requête — environ **6 clics par trimestre**. Trop petit pour un chantier, trop net pour un silence.

**Bilan des deux tours** : un défaut logique réel que je n'avais pas vu, une conclusion fausse que
sa propre recommandation contredisait, et **zéro source sur les deux passages**. Le `FACT_CHECK`
reste entier. Lire le verdict et le motif séparément était la bonne discipline : accepter en bloc
aurait fait entrer une fausseté au dossier, refuser en bloc y aurait laissé mon raccourci.

**Contre-expertise : NON, et le test R4 dit pourquoi.** Deux des trois conditions manquent.
*Une décision que la réponse changerait* : la seule encore ouverte est le test B — réécrire la
description. Il est **réversible et coûte une demi-heure** ; on n'achète pas d'information pour
décider d'un geste gratuit et annulable. *Un point faible que je ne peux pas lever seul* : un
seul, ce que la SERP affiche réellement — mais c'est une **observation de cinq minutes**, pas une
contre-analyse ; payer un avis sur un écran qu'on peut regarder est de la surnumérarité au sens
propre. *Un coût réel à se tromper* : C est gelée, B est réversible, et la question stratégique
n'appartient à aucun contradicteur. Deux tours ont eu lieu ; un troisième rouvrirait C ou
chercherait une confirmation.

**Vérification de la page servie — et une fausse alerte de ma part, corrigée sur pièce.** Un
premier passage d'extraction a rendu « pas de description, pas de canonique, pas de hreflang ».
**C'était mon expression régulière**, qui supposait un ordre d'attributs alors que le HTML est
minifié sans guillemets. Relu dans le brut : canonique auto-référente, `hreflang` `en` / `fr` /
`x-default`, description, `og:`/`twitter:`, deux blocs JSON-LD dont un `FAQPage`. **La page est
techniquement saine.** ⭐ Conséquence directe : la « fuite francophone » de 1 327 impressions
**n'est pas un défaut de `hreflang`** — la déclaration est correcte, c'est Google qui choisit.
Question close, rien à corriger.

**Le seul défaut objectif trouvé, et il est mesurable :** la description servie faisait
**88 caractères** là où le moteur en affiche **~155 sur ordinateur et ~120 sur mobile** — et
**69 % des impressions de cette page sont mobiles**. Deux tiers de l'espace d'extrait étaient
inutilisés, ce qui augmente aussi la probabilité que le moteur substitue son propre texte.

**Test B posé — une seule variable, non poussé.** La description passe à 150 caractères, dont la
coupe mobile tombe sur une clause complète. **Le titre n'est pas touché** : son suffixe vient de
`head.html:11` et vaut pour tout le site ; le changer ferait varier deux choses à la fois.
`lastmod` **n'est pas bousculé** — le corps n'a pas changé, et une fausse fraîcheur serait une
faute. Rendu vérifié **par la sortie du build**, pas par relecture de la source : les 150
caractères sortent bien dans `public/`.

⚗ **Protocole pré-enregistré — écrit avant le déploiement, pour que le résultat ne se lise pas
après coup.**

- **Population** : les cinq requêtes définitionnelles de cette page — `anthropy meaning`,
  `anthropy definition`, `what is anthropy`, `antropy meaning`, `anthrophy meaning`.
- **Référence** : **12 987 impressions, 41 clics, 0,316 %**, trois mois glissants au 13/09.
- **Relecture** : trois mois après déploiement, mêmes requêtes, même page.
- ⚠ **Garde préalable, sans quoi le test est NUL** : vérifier que l'extrait **affiché** a
  réellement changé. S'il n'a pas changé, on n'a pas testé la description — on a testé la
  réécriture du moteur, et le résultat ne dit rien.
- **Règle de décision, et elle est adossée au bruit** : l'écart-type du comptage est de
  **6,4 clics**. Donc **< 0,45 %** (≤ 2,7 σ) → **non concluant**, ne rien généraliser ;
  **≥ 0,50 %** (3,7 σ, soit +24 clics) → **levier réel**, appliquer le même traitement aux autres
  pages anglaises à fort volume ; **retour sous 0,32 %** → annuler, la description précédente est
  conservée en commentaire dans le fichier pour que le retour arrière soit immédiat.
- **Ce que le test ne dira pas** : si le gain vient de la longueur, du contenu ou de la levée de
  confusion. Une seule variable a bougé, mais elle en porte trois.

**Une seule modification du site, et c'est une expérience** : la description de la page concept
anglaise. Tout le reste de cette entrée est du journal, plus le renvoi ajouté au § 5.7 du rapport
du 22/08. Le paquet de contre-expertise vit hors dépôt suivi.

### 2026-09-13 — MPRA, sonde AWP-07 à J+32 : le contrôle ne mesurait rien, et la sonde non plus

`check_deposits_status.py` rendait, pour le dépôt test du 12/08 (`130468`), l'étiquette
**« EN MODERATION »**. Elle reposait sur une seule règle : `401/403 => encore en review`.
**Contre-témoin passé ce jour : la règle ne discrimine rien.**

| Identifiant interrogé | HTTP | Corps | OAI-PMH `GetRecord` |
|---|---|---|---|
| `130468` — sonde du 12/08 | **401** | 381 o, « 401 Unauthorized » | `idDoesNotExist` |
| `128604` — lot bloqué du 07/04 | **401** | 381 o, identique | `idDoesNotExist` |
| `99999999` — **identifiant qui n'a jamais existé** | **401** | 381 o, identique | `idDoesNotExist` |
| `129034` — AWP-06, témoin positif | **200** | 30 293 o, titre réel | notice complète, `datestamp 2026-05-15T17:20:43Z` |

Un dépôt en file, un refus, un retrait et un identifiant absurde rendent **la même réponse, à
l'octet près**, sur les deux interfaces publiques. « En modération » n'était pas une mesure, c'était
la valeur par défaut de tout ce qui n'est pas un enregistrement public. **Ce qui est établi au
13/09 : `130468` n'est pas publié. Rien de plus.** La seule source qui tranche est le compte auteur
MPRA (*Manage deposits*) — **elle a été lue par l'auteur le jour même** : **tous** les dépôts,
la sonde du 12/08 comme le lot du 07/04, y sont **« Under review »**. Aucun refus. L'indécidable
est levé, et il l'est par une notification de guichet, jamais par un code HTTP.

**Correction posée dans le même geste** : le script interroge désormais le contre-témoin à
**chaque exécution** et compare les codes au lieu de les interpréter ; l'étiquette devient
`NON PUBLIE (indiscernable : en file / refuse / retire)` ; un code inédit est signalé comme tel au
lieu d'être absorbé ; et si **aucun** `200` ne sort de la série, le détecteur se déclare
possiblement en panne plutôt que de rendre sept verdicts. C'est la **seconde occurrence de la même
classe dans ce fichier** : `SSRN_SANS_ID` porte déjà, depuis le 17/08, la note « un manquant déguisé
en zéro ». La leçon avait été appliquée à SSRN et pas à MPRA, dans le même écran.

**Les durées, maintenant qu'elles veulent dire quelque chose.** AWP-06, déposé **seul**
le 08/05, était en ligne le **15/05** : sept jours. AWP-07, déposé seul et espacé le 12/08,
est à **32 jours** ; le lot de six du 07/04 est à **159 jours**. La consigne couvre deux cas
— accepté → déposer AWP-08 seul et espacé ; silence à J+14 → attendre J+30 — et **J+30 est
passé le 11/09**. Reste à savoir ce que ces jours mesurent.

**Contre-population : la sonde ne mesurait rien parce qu'elle n'avait pas de témoin.** « Tous nos
dépôts sont *Under review* » explique 100 % d'**une seule** population — la nôtre. Mesure du 13/09
sur les **voisins d'identifiant**, c'est-à-dire les dépôts d'autres auteurs posés aux mêmes dates
(EPrints attribue l'identifiant au dépôt ; vérifié sur pièce : `130482` porte
« Date Deposited: 16 Aug 2026 ») :

| Bande | Dépôts contemporains de | Publiés chez les autres auteurs |
|---|---|---|
| `130455-130484` | notre sonde du **12/08** | **1 sur 29** — 3 % |
| `129020-129049` | AWP-06, accepté en 7 j le **15/05** | **16 sur 29** — 55 % |
| `128592-128621` | notre lot du **07/04** | **7 sur 25** — 28 % |

**Notre sonde est dans la majorité écrasante de sa cohorte, pas dans une exception.** 97 % des
dépôts d'août sont, comme elle, non publiés : son silence à J+32 ne dit donc **rien** sur le compte.
Et notre lot d'avril n'est pas non plus un cas isolé — 72 % de ses voisins sont dans le même état.
**L'hypothèse « le blocage suit le compte » perd son appui ; celle du lot ne le retrouve pas.** Ce
qui ressort est plus simple : la file de MPRA ne draine plus les cohortes récentes.

⚠ **Deux réserves, dites et non lissées.** La bande d'avril (28 %) est **moins** publiée que celle
de mai (55 %) alors qu'elle est plus ancienne : inexpliqué, et aucune hypothèse n'est proposée ici
faute de mesure. Et un `401` chez un autre auteur mélange lui aussi file d'attente et refus — les
taux ci-dessus sont un **plancher** de lenteur, pas une mesure propre de la file.

⚠ **Ce que cette mesure oblige à rouvrir, sans le trancher.** La doctrine du dépôt échelonné
(`CLAUDE.md` § 3 ter) s'appuie sur un chiffre : « 5 dépôts en 18 minutes le 07/04 restés bloqués
118 jours, alors qu'un dépôt isolé le 08/05 a été accepté en 7 jours ». Ces deux dépôts
appartiennent à **deux cohortes de rendement très différent** — 28 % contre 55 %. La comparaison
n'isole donc pas l'effet du lot ; elle peut n'en mesurer aucun. Cela **ne réfute pas** la doctrine,
qui garde un appui indépendant (le refus SocArXiv du 14/05 invoquait explicitement une suspicion
de *reference spamming*). **La doctrine n'est pas touchée : sa révision est un arbitrage d'auteur,
et ce qui est signalé ici, c'est que sa preuve chiffrée n'a jamais eu de contre-population.**

**Décision de la sonde, et elle est nette.** AWP-07 est en examen, pas refusé ; sa lenteur est
celle de sa cohorte. Donc : **aucun dépôt nouveau** — la condition d'AWP-08 est l'*acceptation*
d'AWP-07, pas l'écoulement d'un délai ; **aucune relance** — réclamer contre un délai que 97 % des
dépôts contemporains subissent serait du bruit, sur un compte dont une réclamation a déjà été
rejetée le 04/08 ; **aucune échéance courte** — la prochaine vérification n'a d'intérêt qu'après un
mouvement de cohorte, pas après un nombre de jours.

⏰ **Report arbitré par l'auteur le 13/09 : vérification dans quatre semaines, soit le 11/10/2026.**
La bonne lecture ce jour-là n'est pas « combien de jours » mais **le rendement de la cohorte d'août** :
relancer la mesure de contre-population ci-dessus et comparer au 3 % du 13/09. Un taux qui monte
sans nous dit quelque chose du compte ; un taux qui reste bas ne dit rien de nous.

### 2026-09-13 — Search Console, J+7 du relevé du 02/09 : les deux listes de publications sont indexées

Rappel armé le 02/09 (RDV Outlook du 09/09), exécuté ce jour par inspection d'URL dans Search
Console, propriété `sc-domain:stephane-lalut.com`, via Chrome. Relevé lu à la source, page par page :

| URL | Verdict | Dernière exploration | Canonique déclarée | Canonique retenue par Google |
|---|---|---|---|---|
| `/en/publications/` | **indexée** | 2 sept. 2026, 14:47:44 | elle-même | **l'URL inspectée** |
| `/publications/` | **indexée** | 11 sept. 2026, 22:33:19 | elle-même | **l'URL inspectée** |

Les deux constats du 02/09 sont levés. `/en/publications/` était « détectée, actuellement non
indexée » et n'avait jamais été explorée : elle l'a été le jour même de la demande, à 14:47, et
elle est aujourd'hui sur Google — la demande d'indexation a donc porté. `/publications/`, qui
n'avait plus été explorée depuis le 31/07, l'a été le 11/09 à 22:33, **le soir même d'une seconde
demande** déposée à la parution du compte rendu Pugh (`00_PILOTAGE/HANDOFF.md` : « indexation de
`/publications/` demandée le 11/09 au soir »). Aucune demande n'a été déposée ce jour : les deux
pages sont indexées, elle serait sans objet.

**La branche conditionnelle du rappel ne se déclenche pas, et son hypothèse tombe avec elle.**
Elle prévoyait, en cas de non-indexation, de chercher pourquoi Google déprioriserait la liste
anglaise, la piste nommée étant le quasi-doublon : `content/publications/` ne porte qu'un seul
fichier anglais, `_index.en.md`, pour 21 notices — vérifié ce jour — donc la liste EN rend bien
les cartes FR par repli. Le fait de contenu est exact ; il n'a rien empêché. Google a retenu
chaque page comme sa propre canonique, sans regrouper l'une sur l'autre : il n'y a pas de doublon
du point de vue de l'index, donc pas de remède à proposer. Ni `hreflang` ni maillage interne ne
sont touchés.

**Ce que ce relevé ne dit pas, et il faut le dire.** Les deux dates d'exploration suivent chacune
une demande manuelle — le 02/09 pour la page EN, le 11/09 pour la page FR. Elles ne mesurent donc
pas le rythme d'exploration spontané, ni d'un côté ni de l'autre, et l'écart apparent entre le
02/09 et le 11/09 ne mesure que l'écart entre les deux demandes. La question du rythme ne se posera
qu'à une parution **non** accompagnée d'une demande, ou le jour où une notice réellement anglaise
sera publiée sous `/en/publications/`. Aucun dispositif n'est armé pour cela : il n'y a pas de
défaut constaté à surveiller.

**Dispositif éteint.** Le relevé du 02/09 portait sa condition de mort — « à revérifier à J+7 ;
passé ce délai, ce relevé redevient une hypothèse ». Elle est remplie : le relevé est refait à la
source, il n'y a plus rien à surveiller, et le RDV Outlook du 09/09 n'a plus d'objet. **Sa
suppression est un geste auteur** : Outlook n'est pas piloté d'ici.

### 2026-09-13 — /ressources-offertes/ : relevé Amazon du jour, et « Nouveauté » au lieu d'un compte maigre

**Relevé Amazon.fr**, un mois après celui du 12/08, lu fiche par fiche : ANTHROPIE 4,4 (22 → 26),
Dette Publique 4,2 → 4,3 (27 → 29), Livresque des mots 4,1 (87 → 88), L'Odyssée des idées 4,4
(162 → 165), La Société du premier coup 5,0 sur 4 avis — sa première note. Aucune en baisse.

**Badge « Nouveauté »** (demande auteur). La règle proposée — moins de 6 mois → badge à la place
de la note — aurait masqué les 165 avis de L'Odyssée, dont l'édition a dix semaines. Arbitrage
retenu : **c'est le nombre d'avis qui déclenche**, pas l'âge. Note dès `socialProofMinReviews`
(10) ; en dessous, « Nouveauté » si la parution est dans `noveltyWindowMonths` (6) ; sinon rien,
soit l'affichage d'avant. La bascule vers la note se fait au 10e avis, sans geste.

Trois points de méthode, chacun trouvé par un contrôle et non par relecture :

1. **La date du front matter n'est pas la parution** (signalé par l'auteur) : `date` porte
   l'édition courante — L'Odyssée affiche 2026-07-03 pour un livre paru le 19/02/2024, dont elle
   a hérité les avis (ASIN Kindle conservé comme ancre). Sans correctif, un livre de deux ans
   réédité se serait annoncé « nouveauté ». La fenêtre lit désormais `first_published`, repli sur
   `date`. Écart ouvert : `works.yaml:612` dit « première édition 2023 », Amazon dit février 2024
   — sans effet sur une fenêtre de 6 mois, non tranché.
2. **`time.AsTime` est obligatoire** : comparée telle quelle à un `time.Time`, une valeur de front
   matter rend `gt` toujours faux — badge qui ne s'allume jamais, panne muette. Le témoin T4
   (« le badge doit disparaître ») passait alors **par accident** ; seul T2, qui exige qu'il
   s'allume, l'a révélé.
3. **Une règle, un exemplaire** : la note était dupliquée dans `list.html` et `single.html`. Les
   deux appellent maintenant `partials/preuve-sociale.html` ; le seuil et la fenêtre vivent dans
   `params.toml`, jamais en dur dans un gabarit.

Mesure : build 0.147.0 vert ; sur la liste et sur les cinq fiches, quatre notes et un badge, aucun
livre n'affichant les deux ; témoin par mutation réelle 4/4 (seuil franchi → note ; sous seuil et
parution récente → badge ; `first_published` retiré → faux badge ; remis → rien), fichiers
restaurés à l'identique. `check-all.py --ci` 0/3.

### 2026-09-13 — Vignettes de publication : liseré bleu nuit sur la variante crème

La variante crème de la tuile logo (`.pub-thumb--logo--cream`) avait pour fond `#FAFAF6`,
soit **exactement** `--color-bg` ; son cadre 160×107 ne se séparait du fond que par un filet
`#EEEBE6`, douze unités d'écart mesurées en `getComputedStyle` sur le site en ligne. Dix tuiles
sur vingt étaient dans ce cas : l'alternance navy/crème ne se lisait plus comme un damier mais
comme une case sur deux manquante — sur `/publications/` comme sur le mur presse d'`/a-propos/`.

Correction : `border: 1px solid rgba(27, 42, 78, 0.35)`, liseré tiré de l'accent bleu nuit
(`#1B2A4E`) et non d'un gris de filet, dilué pour rester discret face aux tuiles navy pleines.
Un seul point patché, `assets/scss/_publication-card.scss` : le mur presse réemploie le gabarit
des cartes publications, donc les deux pages sont servies par la même règle.

Vérifié par la sortie et non par le code : build local Hugo 0.147.0, `getComputedStyle` rend
`rgba(27, 42, 78, 0.35) 1px` sur les deux pages, captures avant/après. `check-all.py --reseau`
sort 6 contrôles à 0.

### 2026-09-11 — Publication : compte rendu Pugh, *Sociologie du travail* vol. 68 n° 2

Compte rendu CR26023 de *The Last Human Job* (Allison J. Pugh, Princeton UP, 2024), mis en ligne
le 09/09 sur OpenEdition : https://journals.openedition.org/sdt/50224. Fiche
`content/publications/sociologie-du-travail-pugh.md` selon `docs/CHECKLIST_AJOUT_PUBLICATION.md`
(logo, noindex, hors sitemap). Première parution dans la revue : `source_type` Académique, et la
revue entre dans la table § 2 de `NOTES_PUBLICATIONS.md` (commit `docs:` séparé).

**Fil remontant** : `related: [awp-01, awp-06]`. Le compte rendu lit le « paradoxe tragique » de
Pugh comme un report : ce que les organisations ne mesurent pas passe aux personnes qui exercent le
travail relationnel et à celles qu'elles accompagnent, c'est le déplacement que pose AWP-01 ;
scripts, métriques et chatbots « mieux que rien » en sont le versant numérique, celui d'AWP-06.
`related_book: anthropie-ordre-ici-dette-ailleurs`.

**Registres synchronisés dans le même commit** : `data/works.yaml` v1.18 (`art-sdt-pugh-2026-09` ;
42 œuvres = 29 articles + 8 AWP + 5 livres, compte relu par lecture YAML) ; `data/intent_matrix.yaml`
v1.5 (entrées travail + IA/numérique) ; `presse_objets` FR/EN (« Travail de connexion » /
« Connective labour ») ; `static/llms.txt`, où la revue rejoint la liste.

**La consigne de l'éditrice vaut pour chaque surface.** Le texte est sous CC BY-NC-ND 4.0 : le
post-print peut aller en archive ouverte institutionnelle, jamais sur Academia, Mendeley,
ResearchGate ou SSRN, et l'éditrice demande de renvoyer vers la page de consultation plutôt que vers
le PDF. Carte, `ItemList`, flux RSS et registre pointent `…/sdt/50224` ; `sdt/pdf/50224` apparaît
0 fois dans `public/`. La même règle est écrite dans la navette Wikidata (`P953`) et dans les notes
de l'entrée du registre. Message de l'éditrice archivé verbatim :
`D:\PRO\08_ARTICLES\SOCIOLOGIE DU TRAVAIL\Tire_a_part_CR26023_2026-09.txt`, SHA-256 `946acc82…c1ac0e`
identique à la pièce reçue.

**Preuves** : `hugo --minify` vert ; carte sur `/publications/` et `/en/publications/`, sur AWP-01,
AWP-06 et leurs miroirs EN, et dans « Dernières parutions » de l'accueil FR et EN ; tuile du mur
presse FR et EN ; `ListItem` en position 1, `ScholarlyArticle`, `isPartOf` *Sociologie du travail* ;
`&lt;em&gt;` absent ; fiche noindex et absente des trois sitemaps ; `check-all --reseau` à 0 sur
6 contrôles ; `check_forme.py` conforme sur les deux chapôs.

**Après push (`4b46eb1`, demande de l'auteur)** : déploiement (run 34632443818) et IndexNow
(34632443848 : 59 URL, HTTP 200) verts. Relu en ligne, cache contourné : carte sur `/publications/`
FR/EN, l'accueil FR/EN et AWP-06 ; objets du mur presse FR/EN ; fiche noindex ; `llms.txt` à jour ;
`sdt/pdf/50224` absent.

**Restes nommés** :

1. **DOI** : ✅ `10.4000/16rju`, déposé chez Crossref le 11/09 à 18:54 UTC, auteur rattaché à son
   ORCID ; il résout vers la page de consultation. Clé `doi` posée en fiche et au registre. La notice
   ne porte que l'année : la date du bloc « Pour citer » (09/09) est gardée.
2. **Wikidata** : ✅ item **Q141435769** créé par Laura le 11/09 à 20:09 UTC, readback API conforme
   (12 déclarations) ; écriture en retour faite — `wikidata` au registre, `wikidata_qid` en fiche,
   donc `sameAs` dans l'`ItemList`. Dossier : `Wikidata/Import_Wikidata_Laura_2026-09-11_Recension_SdT_Pugh/`.
3. **ORCID** : ✅ fait le 11/09 par saisie manuelle dans la session de l'auteur (Chrome).
   Relu à l'API publique : 38 works, put-code `226452428`, type `book-review`, visibilité
   publique, lien = page de consultation, langue `fr`. DOI ajouté le soir même (identifiant
   `doi`, relation *self*, relu à l'API) : la notice Crossref portant l'ORCID, son import
   automatique se regroupera avec cette entrée au lieu de la doubler.
4. **Search Console** : demander l'indexation de `/publications/` après le push (checklist § 4).

### 2026-09-09 — Open Library, ticket 1605786 : réponse du 07/09 dépouillée, le fantôme d'index survit

Réponse de Sapphire (Internet Archive) datée du **07/09**, deux phrases, qui répondent au tour
**précédent** — la suppression des éditions doublons est « une exception », les candidatures
bénévoles sont revues « as time allows ». **La seule demande du message du 03/09 n'y est pas
traitée** : la réindexation de `OL45424565W`.

**Mesuré à la source le 09/09**, et non déduit de l'échange :

| Objet | Mesure | Verdict |
|---|---|---|
| `OL45424565W` (donnée) | `/type/redirect` → `/works/OL45424564W`, `last_modified` 2026-08-26T14:21 UTC | fusion **vraie** |
| `search.json?q=author_key:OL16378291A` | `numFound = 6`, dont `/works/OL45424565W` à **0 édition** | index **faux** |
| Page auteur publique | affiche « **6 works** », le work fantôme cité 13 fois dans le HTML | ce que le lecteur voit est faux |
| `OL45424600W`, `OL45424545W` (mêmes fusions du 26/08) | `numFound = 0` chacun | **désindexées correctement** |
| `OL16378291A` (donnée) | révision 4, `remote_ids` = wikidata + viaf + goodreads | **soldé** |
| `usergroup/librarians.json` (157 m.) et `super-librarians.json` (26 m.) | `st_phane_lalut` **absent des deux** | LiT **non accordé**, 18 j après l'envoi |

Les deux redirections sœurs prouvent que ce n'est pas le comportement normal d'une redirection :
**un seul document Solr n'a pas été retiré**. C'est la classe *état déclaré ≠ état réel* — rien
n'échoue, la donnée est juste, et le catalogue public montre un doublon vide sous le nom d'un livre.

Défaut de méthode relevé et corrigé dans la session : un premier `curl -o` a écrit un fichier de
**0 octet** sans erreur, et le `grep` qui l'a lu a rendu « 0 occurrence » — soit exactement
l'inverse de la vérité. *Un parseur qui ne sait pas lire n'a pas trouvé un vide* : la mesure n'a
été retenue qu'après contrôle de la taille du corps récupéré (80 613 octets).

**Fait** : relance courte rédigée sur le seul point non traité →
`reports/openlibrary/RELANCE_TICKET_1605786_2026-09-09.txt`. **Envoi = geste auteur.**

Rédaction reprise après relecture de l'auteur, sur un défaut réel de la première version. Le
« just to be clear, record deletion is not something we typically do » n'est pas une remarque
générale : il répond à une phrase précise du message du 02/09 — *« I will treat an edition
duplicate as a deletion request rather than a merge from now on »* —, c'est-à-dire à un
**précédent que nous venions d'annoncer**. Un simple accusé de réception (« understood on both
counts ») laissait cette intention debout ; la lettre la **retire** explicitement. Deux autres
conséquences : le sujet LIT est **clos par écrit** (« no need to reply ») plutôt que passé sous
silence, ce qui évite qu'OL redoute une relance de plus ; et la demande de réindexation est
d'emblée **sortie de la classe visée par l'avertissement** — ni modification d'enregistrement,
ni faveur, mais le reliquat d'une fusion déjà faite. ⭐ *Répondre à un avertissement de
support, c'est retirer le geste qui l'a déclenché, pas en accuser réception.*

### 2026-09-02 — Publication : « Le passé recalculé » (En attendant Nadeau n° 249)

Recension de l'*Histoire culturelle de l'IA* (Alexandre Gefen dir., CNRS Éditions, 380 p.),
parue le 02/09. Fiche `content/publications/en-attendant-nadeau-gefen.md` selon
`docs/CHECKLIST_AJOUT_PUBLICATION.md` (logo, noindex, hors sitemap).

**Fil remontant** : `related: [awp-02, awp-06]` — l'histoire longue d'un principe et la
question de l'anachronisme (AWP-02) ; la base matérielle de l'IA, dont les travailleurs du
clic que le volume tient à la marge (AWP-06). `related_book: lodyssee-des-idees` — histoire
culturelle des idées jusqu'à l'intelligence artificielle.

**Registres synchronisés dans le même commit** : `data/works.yaml` v1.14
(`art-ean-gefen-2026-09` ; 41 œuvres = 28 articles + 8 AWP + 5 livres, compte réel vérifié) ;
`data/intent_matrix.yaml` v1.4 (inscription, entrées IA/numérique + histoire des idées) ;
`presse_objets` FR/EN (« Histoire de l'IA » / « History of AI »). `static/llms.txt` inchangé :
sa section publications énumère les revues, En attendant Nadeau y figure déjà.

**Preuves** : `hugo --minify` vert ; carte présente sur `/publications/`, `/en/publications/`,
`/awp/awp-02/`, `/awp/awp-06/` et leurs miroirs EN ; tuile du mur presse `/a-propos/` FR et
EN ; URL dans l'ItemList JSON-LD ; `&lt;em&gt;` absent du rendu ; fiche noindex et absente du
sitemap ; `check-corpus-counters`, `check-fiches-registre`, `check-geo-coverage` à 0 ;
`audit_works` 0 échec.

**Après push (`a60a0c8`, rebasé sur le commit Wayback du 01/09)** : déploiement et IndexNow
verts (59 URL, HTTP 200). **Search Console, 02/09** (commande auteur, via Chrome) :
indexation demandée sur 8 URL — `/publications/`, `/en/publications/`, `/a-propos/`,
`/en/a-propos/`, `/awp/awp-02/`, `/awp/awp-06/` et les deux miroirs EN des AWP.
**Relevé externe daté** : `/publications/` n'avait plus été explorée depuis le 31/07 ;
`/en/publications/` était **« détectée, actuellement non indexée »**, jamais explorée — la
liste anglaise n'existait pas pour Google avant cette demande. À revérifier à J+7 par
inspection d'URL ; passé ce délai, ce relevé redevient une hypothèse. **Rappel armé** : RDV
Outlook du 2026-09-09 09h00, rappel actif, corps = la commande à coller (canal doctrinal,
un seul). La vérification elle-même exige la session Search Console : aucune routine cloud
ni script ne peut l'exécuter sans identifiants API que l'auteur devrait créer lui-même.
**→ Rappel soldé le 13/09 : les deux URL sont indexées, dispositif éteint (entrée du 13/09).**

**Wikidata, même session — deux items « à créer » qui existaient déjà.** Question auteur : les
publications doivent-elles être sur Wikidata ? Réponse actée : oui pour les recensions en revue à
comité de lecture avec DOI, non pour la presse intellectuelle sans DOI (notabilité, auto-promotion).
Les deux recensions *Lectures* (Kaba, Ridde) ont été annoncées « à créer » sur la foi de
`works.yaml` ; la recherche `haswbstatement:P356=<DOI>` à la source a rendu **`Q141072264`** et
**`Q141072265`**, créés le **15/08 par Laura** dans le lot du livre `Q141072263` et jamais
reportés au registre — la classe même que le `README.md` de `Wikidata/` décrit. Fait : écriture
en retour (`works.yaml` v1.15), dossier daté reconstruit
`Wikidata/Import_Wikidata_Laura_2026-08-15_Recensions_Lectures/` avec readback API. Exclusion
déclarée : les fiches publications ne portent pas de `wikidata_qid` et aucun gabarit ne l'émet ;
un `sameAs` par item de l'`ItemList` reste un point ouvert nommé.

**Navette préparée le 02/09 pour Laura** (commande auteur) : références `S854` + `S813` sur `P50` et
`P356` des deux items — dossier `Wikidata/Import_Wikidata_Laura_2026-09-02_References_Lectures/`
(4 lignes, lien direct), **en attente d'exécution** ; readback API à faire ensuite, puis ✅ dans
le `README_LAURA.md` du dossier. **Exécutée par Laura le 02/09 à 15h05 UTC** : readback du 03/09
conforme (1 référence sur `P50` et `P356` des deux items, 8 propriétés, aucune déclaration nouvelle).
**Reste** : les 2 descriptions es/de de `Q138909233`, ajoutées au lot après sa première version, n'ont
pas été posées — lien direct `deeplink_reste.txt` (2 commandes) dans le même dossier.
**Posées par Laura le 02/09 à 22h51 UTC** ; readback du 03/09 : textes identiques au lot, 17 propriétés,
rien d'autre touché. Navette close, aucun reste.

**Vérification de `Q138909233` (commande auteur, 02/09, relecture API).** Identifiants tous
présents et conformes à `data/author.toml` (ORCID, OpenAlex, Google Scholar, Academia, SSRN, IdRef,
SocArXiv ; en plus VIAF et OpenLibrary `OL16378291A`, l'auteur canonique post-fusion) ; `P800`
porte les 5 livres, le concept, la série et les 8 AWP. **Deux défauts** : descriptions es/de
fautives (corrections ajoutées à la navette du 02/09, 6 lignes désormais) ; et surtout **19 items
portent `P50` → auteur alors que le registre n'en connaissait que 9** — les 8 AWP
(Q139771989…994, Q140446195, Q140680750), la série (Q139040913) et l'item de la recension RFSE
seule (Q141072266, distinct du bloc à DOI Q140892752) n'existaient nulle part dans `data/` ni
`content/`. Fait : `works.yaml` v1.16 (10 QID écrits en retour) ; `wikidata_qid` posé sur les
16 fiches AWP (FR+EN, même item) ; `head.html` ajoute ce QID au `sameAs` du `ScholarlyArticle`
— la chaîne « item → registre → fiche → sameAs » est bouclée pour les AWP comme pour les livres ;
`check-fiches-registre.py` étendu aux AWP (parité registre ↔ fiche FR et EN). Mapping AWP ↔ QID
confirmé par égalité des DOI Zenodo FR sur les 8.

**Protocole (commande auteur : « éviter cela à l'avenir ; d'autres trous ? »).** La classe est « un
nœud externe connaît une œuvre, le registre l'ignore » ; le seul contrôle qui la voit part du **nœud**
vers le registre, jamais l'inverse. (1) `scripts/check-wikidata-registre.py` : requête inverse
`haswbstatement:P50=Q138909233` contre tous les QID du registre, deux sens, témoin par mutation sur
copie (QID retiré → écart ; QID inexistant → « inexistant » ; ancien doublon Livresque `Q138911600`
→ « redirigé ») ; raccordé aux trois checklists, au `README.md` de `Wikidata/` (le bloc ✅ cite
désormais le commit d'écriture en retour et la sortie du script) et au `CLAUDE.md`. Pas de tir
mensuel en CI : le geste qui crée le trou est une clôture de navette, c'est là que le contrôle se
lance. (2) Même logique appliquée aux autres nœuds (`scripts/sondage-noeuds-externes.py`, condition
de mort écrite en tête) : **Crossref par auteur** → le DOI Cairn de l'article Revue Projet
(`10.3917/pro.412.0078`) n'était ni au registre ni en fiche — écrit, la carte l'affiche ;
**OpenLibrary par auteur** → 4 livres sur 5 sans bloc `openlibrary` au registre, les œuvres
canoniques post-fusion ne vivaient que dans ce journal — écrites (v1.17) ; **site ↔ registre**
(19 fiches / 19 articles publiés, deux sens) et **listes manuelles** (`intent_matrix`,
`presse_objets` FR/EN) : à zéro ; **Zenodo** : la direction communauté → registre est déjà couverte
par `zenodo_audit_complet.py` (jeton requis, à lancer par l'auteur) ; **ORCID / OpenAlex** :
couverts par `audit_works.py`. Sondage relancé après écritures : 0 écart. Exclusion déclarée : les
fiches livres n'émettent pas de `sameAs` OpenLibrary (point ouvert GEO, pas un trou de registre).

### 2026-09-02 (suite) — Chaîne d'activation SEO/GEO à chaque publication ou livre (commande auteur)

**Relevé d'abord, construction ensuite.** Ce qui s'activait déjà seul à un push : build et déploiement,
sitemaps FR/EN, IndexNow (Bing/Yandex/Naver, 59 URL), flux RSS par section, JSON-LD (Person, Book,
ScholarlyArticle, ItemList), archivage Wayback mensuel. Ce qui restait manuel ou muet, et que le relevé
a montré : `/a-propos/`, `/serie-awp/` et `/en/publications/` **sans `lastmod`** dans le sitemap — une
parution changeait le mur presse sans qu'un moteur en soit averti ; le flux RSS des publications
pointait la **fiche interne noindex** au lieu de l'article ; l'`ItemList` de `/publications/` ne portait
que nom et URL ; l'accueil décrivait les publications par une phrase fixe ; les fiches d'articles à
item Wikidata ne l'émettaient pas. Google ne reçoit rien d'IndexNow : sa découverte tient au sitemap,
aux liens internes depuis les pages les plus explorées, et à la demande manuelle (checklist § 4).

**Construit — tout dérive du dépôt, aucune valeur recopiée** :

- `layouts/sitemap.xml` (surcharge du gabarit embarqué 0.147) : une page portant `aggregates:` prend
  pour `lastmod` la fiche la plus récente des sections qu'elle agrège, lue sur le site FR ; posé sur
  `/a-propos/`, `/serie-awp/`, `/publications/` (FR+EN). Preuve : `/a-propos/` et `/en/publications/`
  → `2026-09-02`, `/serie-awp/` → `2026-07-23` (AWP-08). Aucune fausse fraîcheur : pas de `:git`.
- `layouts/publications/rss.xml` : items = publications FR, `<link>` et `<guid>` = l'article externe,
  description = chapô dans la langue du flux ; autodiscovery `rel=alternate` déjà émise par `head.html`.
- `head.html` : chaque `ListItem` de `/publications/` porte l'objet complet — `Article` ou
  `ScholarlyArticle` selon `source_type`, `datePublished`, `isPartOf` (revue), `identifier` (DOI),
  `sameAs` (Wikidata) — depuis le front matter des fiches ; `wikidata_qid` posé sur les 3 fiches
  d'articles à item (RFSE → item de la recension seule `Q141072266` ; Lectures Kaba, Ridde).
- `layouts/index.html` : bloc « Dernières parutions » (3 dernières, FR et EN, liens vers l'article)
  dérivé du corpus — la page la plus explorée porte la nouveauté au build suivant, sans geste.
- `scripts/check-all.py` : un seul geste pour tous les contrôles (`--ci` hors réseau, `--reseau`
  complet) ; `check-fiches-registre.py` étendu aux **articles** (fiche retrouvée par `url_externe`,
  QID attendu = `wikidata_review` sinon `wikidata`) ; témoin : QID faussé sur la fiche Kaba → le
  runner sort 1 avec l'écart nommé, puis restauration.
- **Porte CI** : `hugo.yml` exécute `check-all.py --ci` après le build et avant l'artefact — un
  dépôt incohérent ne se déploie pas. Les contrôles réseau restent locaux (checklists, `CLAUDE.md`).

**Écarté, et dit** : générer `llms.txt` au build — doctrine du 15/08 (neutre pour Google, on n'y
investit plus) ; automatiser la demande d'indexation Google — pas d'API (URL Inspection est en
lecture seule, Indexing API réservée aux offres d'emploi/directs) ; pages nouvelles par requête —
anti-doorway. **Reste manuel, et gardé** : Search Console à chaque parution (checklist § 4), navette
Wikidata (Laura), OpenLibrary pour un livre. Vérification : `check-all --reseau` à 0 sur 6 contrôles ;
build vert ; IndexNow se déclenchera au push (`layouts/**`, `content/**` dans ses chemins).

### 2026-08-17 — La dette passe en anglais : `/en/cost-of-french-public-debt/`

**Motif** (question auteur sur le déséquilibre 14 mailles FR / 3 EN) : le vrai écart n'était
pas le nombre, mais celui entre **la dépense et la surface** — *ANTHROPY* en vente, campagne
Ads US live, et trois pages de traction pour les recevoir. La dette est le seul terrain où
l'actif est **non substituable** : un jeu de données sous licence ouverte, pas de la prose.

**L'arbitrage qui commandait tout le reste.** Le bloc `affichage` du JSON contient des chaînes
**préformatées en français** — `3 536,1`, `T1 2026`, `17/08/2026`. Les afficher sur une page
anglaise aurait été **faux**, pas seulement inélégant. L'invariant du pipeline étant « tous les
nombres viennent du JSON, Hugo reste bête », la locale se règle **dans le script** : un bloc
`affichage_en`, **36 clés identiques**, produit par le **même corps de fonction**
(`bloc_affichage(nb, quarter, date)`) — les deux blocs ne peuvent donc diverger sur les
*valeurs*, seulement sur le format.

**Figures.** Les deux SVG portaient leur texte en dur en français. Générateurs paramétrés par
locale (`LABELS_CISEAU`, `LABELS_TAUX`) → `ciseau-dette-interets-en.svg`,
`taux-apparent-dette-en.svg`. Défaut trouvé au rendu : la même figure affichait `117.5 %` et
`1.3% in 2020` — l'espace insécable avant `%` est une **règle française** qui était codée en
dur pour les deux locales. Passée en donnée de locale (`pct`).

**Câblage, sans toucher aux appelants** : `dette-val` choisit le bloc par `.Page.Lang` ;
`desc-figures.html` par `site.Language.Lang` — l'idiome déjà employé par `livre-card.html`,
donc **aucun des sept appelants** n'a été modifié. Le `Dataset` devient bilingue en restant
**UN SEUL jeu de données** : `distribution`, `about` (Q3024794), `isBasedOn` et `license`
identiques ; seules les étiquettes changent.

**Preuves** : page EN 29 761 o, **zéro forme française** (aucun de `3 536,1`, `T1 2026`,
`117,5`, `66,6`, `17/08/2026`) et toutes les formes anglaises présentes ; **FR non régressée**,
son `Dataset` reste `inLanguage: fr`, aucune fuite anglaise ; témoin par mutation sur la figure
EN (creux forcé en 2012 → l'étiquette suit) ; EN au sitemap ; `hugo --minify` vert ;
**4 linters à 0**. `llms.txt` complété. Le `git add` du workflow reçoit les 2 nouvelles figures
— même piège d'énumération que la veille.

**⏸ Exclusion déclarée, pas silence** : le compteur animé (`dette-chiffres.html`) porte ses
libellés **en dur en français** ; il est donc **absent de la page EN** plutôt que d'y imprimer
du français — c'est exactement le défaut déjà payé sur l'édition ANTHROPY. Le localiser est un
point ouvert nommé. Autre point : la page EN est une **adaptation** rédigée nativement, pas un
passage par la chaîne `PROCEDURE_TEXTE_COURT` ; une relecture par un anglophone natif (P3H)
reste recommandée pour un premier texte de ce couple locale × genre.

### 2026-08-16 (suite) — `Wikidata/` versionné et câblé ; un défaut d'écriture en retour trouvé et corrigé

**Constat de départ** : `Wikidata/` (71 fichiers, 703 Ko — navette complète, batches
QuickStatements, générateur Python) n'était **ni suivi par git, ni ignoré** : simplement
jamais ajouté. Quatre mois en **exemplaire unique sur un seul disque**, sans historique ni
copie distante. C'était le risque réel, et le versionnement le corrige.

**Contrôle d'exposition avant ajout** (le dépôt est **public**, et son `.gitignore` porte
déjà deux cicatrices de ce type) : aucun secret, aucun jeton, aucune clé. Le seul contact
trouvé est l'e-mail professionnel de l'auteur, **déjà présent dans le dépôt suivi**
(`data/works.yaml:143`) ; « Laura » n'y figure qu'en prénom, dans des consignes
opératoires, et **déjà présent** dans `PROJECT_STATUS.md`, `works.yaml` et deux checklists.
Exposition nouvelle : **nulle**.

**Écarté du versionnement, motif mesuré** : `Import_..._2026-07-06.zip` — ses 3 fichiers
sont **byte-identiques au SHA-256** à leurs versions en clair du même dossier. Versionner
les deux, c'est programmer leur divergence.

**⚠ DÉFAUT RÉEL TROUVÉ ET CORRIGÉ — écriture en retour, pas journal.** `Q141072263`
(*La Société du premier coup*) existait sur Wikidata **depuis le 15/08** — readback API :
ISBN `978-2-9586347-6-6` (P212), auteur `Q138909233` (P50), `P856` vers la fiche. Or
`data/works.yaml` disait encore `wikidata: "" # todo — item du livre à créer`, et la fiche
n'avait **aucun `sameAs`** : l'item était invisible depuis le site. Même classe que le
défaut qui avait motivé l'écriture de `check-fiches-registre.py` (Livresque, 11/08), un
livre plus tard. Corrigé aux deux endroits ; `Q141072263` sort désormais dans le HTML de
la fiche ; linter à 0.

**Cause nommée** : la convention de navette a lâché quand le travail est passé du **lot
préparé** au **deep-link d'une ligne collé en session**. Les gestes du 15/08 et du 16/08
n'avaient laissé aucun dossier. Règle désormais écrite dans `Wikidata/README.md` : **tout
geste Wikidata laisse un dossier daté, même s'il tient en une commande**, et se clôt par
un readback API. Le dossier du 16/08 est créé et sert de modèle.

**Correction d'une affirmation de la session** : j'avais annoncé un « trou de traçabilité »
de trois mois dans `CHANGELOG.md`. **Faux, la mesure le dit** : les 9 QID de `works.yaml`
sont tous documentés par les dossiers datés. Le CHANGELOG n'est qu'un **récit** qui double
le registre ; en cas de contradiction, **les dossiers datés font foi** — c'est désormais
écrit dans le README.

**Contrôle automatique envisagé puis ÉCARTÉ PAR LA MESURE** : un diff « QID connus du
dossier vs QID du registre » produirait **61 faux positifs sur 70** (vocabulaire courant,
et jusqu'à l'exemple factice `Q1234567`). Le suivi repose donc sur le dossier daté, pas sur
un garde-fou qui crierait dans le vide.

**Autres instruments du même type, versionnés au passage** : `scripts/zenodo_inventory.py`,
`zenodo_stats.py`, `zenodo_stats_full.py`, `audit_scholar.sh`. **Câblage** : `CLAUDE.md`
(contextualisations du dépôt) et § 8 ci-dessous.

**Rangé, motif mesuré** : `test.md` était un rapport « Audit GEO v2 » mal nommé et
`stats.txt` le brouillon ayant produit `zenodo_stats_full.py` — tous deux reproductibles,
donc ignorés comme `reports/`. Une seule règle `/_*.txt` remplace `_prompt-*.txt` et couvre
les quatre familles qui lui échappaient.

**🗑 `AGENTS.md` SUPPRIMÉ (décision auteur, 16/08).** Ce n'était pas seulement un dispositif
mort — la revue Codex est remplacée par le panel interne — c'était un **doublon divergent de
`CLAUDE.md` qui déclarait un état faux**, mesuré sur trois points : il annonçait « AWP-01..05 »
quand `content/awp/` en compte **9** ; il ignorait **3 des 4 linters** du dépôt
(`check-geo-coverage`, `check-console-encoding`, `check-fiches-registre`) ; et il renvoyait à
un `.Codex/rules/` **qui n'a jamais existé**. Une session qui l'aurait lu aurait travaillé sur
une carte périmée en croyant suivre les conventions.
Fichier **jamais versionné** : archivé avant suppression, copie **SHA-256 vérifiée** dans
`G:\_BACKUP_SUPPRESSIONS_2026-08-16\AGENTS.md_anthropie-site_20260816` (récupération, pas
prévention).

**⚠ Même défaut un étage plus haut, NON traité — arbitrage auteur en attente** :
`~\.Codex\AGENTS.md` existe (2 378 o, **dernière modification le 31/05**) face à
`~\.claude\CLAUDE.md` (20 855 o, à jour). Il ne contient **aucune** des quatre règles ratifiées
depuis : capillarité, force de décroissance, « pas de report », external-audits. Hors du
périmètre de ce dépôt, donc laissé intact.

**🗑 Les 5 derniers non-suivis ARCHIVÉS PUIS SUPPRIMÉS (décision auteur, 16/08)** — deux briefs
de chantiers **exécutés depuis** (`BRIEF-CLAUDE-CODE-REDESIGN.md` 16/04,
`BRIEF-HARMONISATION-GABARITS.md` 17/04, tous deux renvoyant à un référentiel
`INVENTAIRE-SEO…` disparu) et trois traces datées (`AUDIT_AWP06_COHERENCE.md` 11/05 —
audit en lecture seule, `docs/memo-stephane-lalut-2026-05-08.md`,
`docs/stats_zenodo_2026-04-22.md`). Aucun n'avait jamais été committé : la suppression aurait
été sans retour.
Protocole appliqué, le même que pour `AGENTS.md` : **copie → vérification SHA-256 → suppression
seulement ensuite**, puis **relecture de l'archive APRÈS coup** contre son manifeste (6/6
conformes). `G:\_BACKUP_SUPPRESSIONS_2026-08-16\` porte désormais 7 fichiers / 86 720 o, dont
`_MANIFESTE_SHA256.txt` qui donne pour chaque pièce son empreinte **et son chemin d'origine**
dans le dépôt — le manifeste manquait au geste de la veille, il est rétabli pour `AGENTS.md`
aussi.

**Effet de bord acquis, et c'est le vrai suivi** : `git status` ne signale **plus aucun fichier
non suivi**. C'était la condition qui avait permis à `Wikidata/` de se cacher quatre mois — un
statut bruyant où plus personne ne lit les `??`. Désormais, **tout non-suivi qui apparaît est
un signal**, sans qu'aucun dispositif n'ait été ajouté pour l'obtenir.

### 2026-08-16 — Page dette : la PR mensuelle vide désamorcée, et la compilation publiée comme **jeu de données** (CC BY 4.0)

**Question auteur** : la page `/cout-de-la-dette-publique/` peut-elle suivre les mises à jour
INSEE, et comment la référencer dans Wikidata ? Réponse mesurée, pas déclarée : `python
scripts/update_dette_insee.py --check` exécuté en séance — INSEE + Eurostat rapatriés, gardes
passées, **T1 2026 = 3 536,1 Md€ / 117,5 %**, intérêts **2025 = 66,6 Md€**. La page était donc
déjà à jour, et **aucun chiffre n'y est écrit en dur** (tout passe par `dette-val` ou les
placeholders `{dette.*}` ; clé inconnue = échec de build).

**Défaut trouvé et corrigé (commit `94bf48e`)** — à données identiques, le script réécrivait
quand même les deux fichiers, par les seuls champs `releve_le`. Le `git diff --quiet` de
`dette-insee.yml` était donc **toujours faux** : le workflow aurait ouvert **une PR par mois
pour 4 lignes de date**, là où il annonce ~4 gestes/an. État déclaré ≠ état réel ; rien
n'aurait cassé, l'usure serait tombée sur le merge humain, seule barrière de publication —
exactement la cause de mort inscrite dans sa propre clause de décroissance. Correctif :
comparaison du paquet **privé de ses horodatages** (`_hors_dates`). Aucun champ nouveau — un
`verifie_le` exigerait un commit mensuel pour rester vrai, soit le défaut qu'on corrige.
Témoins : inchangé → diff vide ; `dette_mdeur` mutée à `9 999,9` → réécriture, valeur vraie
restaurée, date du jour.

**Ajout (commit `2dc8016`) — JSON-LD `Dataset`.** La page n'émettait que du `FAQPage` : sa
compilation était lue comme de la prose alors qu'elle expose déjà `/dette_officielle.json` en
accès libre. Partial `layouts/partials/schema-dataset-dette.html`, émis sur la seule page
portant `dataset_dette: true` (jamais un gate sur une URL). **Rien n'y est recopié** :
provenance, unités, millésimes, date et identité auteur se dérivent de
`data/dette_officielle.json` + `data/author.toml` — prouvé par mutation (`2099`,
`MUTATION-TEMOIN`, `1999-01-01` traversent tous les trois jusqu'au balisage). `about` pointe
**Q3024794** (dette publique de la France), en cohérence avec le geste Wikidata demandé sur
l'item du livre.

**Licence — décision auteur : CC BY 4.0 sur la COMPILATION** (assemblage, grandeurs dérivées,
mise en cohérence) ; les séries brutes restent INSEE et Eurostat. Portée sur les **trois
surfaces qui distribuent la donnée**, parce que le fichier voyage seul : prose de la page,
`license` du JSON-LD, champ `_licence` **dans** le paquet JSON. `llms.txt` aligné.

**Défaut de classe corrigé au passage** : les libellés destinés aux lecteurs étaient en ASCII
(« interets verses », « sante », « securite », « francaise »). La contrainte console cp1252,
qui ne porte que sur `print()`, avait été appliquée par habitude à des chaînes qui partent
dans le JSON public, dans le `Dataset` et dans le `<title>`/`<desc>` du SVG (texte des
lecteurs d'écran). Corrigé **à la source**, donc propagé aux trois surfaces d'un coup ;
l'invariant du docstring dit désormais la distinction, pour qu'une session future ne
« répare » pas ces accents en ASCII.

**Preuves** : `hugo --minify` vert ; 2 blocs JSON-LD (`FAQPage` + `Dataset`), 9
`variableMeasured` ; octets JSON et SVG décodent en UTF-8 sans BOM ; idempotence (2ᵉ exécution
→ « CONTENU INCHANGE », aucun diff) ; **4 linters à 0** (corpus-counters, console-encoding,
geo-coverage, fiches-registre). Rien poussé.

**✅ EN LIGNE le même jour** — push auteur `37054d6..19ed171`, déploiement Hugo en succès.
Vérifié **par la sortie réelle**, pas par le code retour : page 200, **2 blocs JSON-LD**
(`FAQPage` + `Dataset`), `license` CC BY 4.0 dans le balisage **et** dans la prose, `about`
→ Q3024794, 9 `variableMeasured`, accents corrects ; endpoint `/dette_officielle.json` 200,
porteur de `_licence` et **SHA-identique au dépôt** ; `<title>` du SVG accentué en ligne.

**✅ Wikidata — geste Laura exécuté et relu par l'API** : `Q138910896` `P921` porte désormais
**3 valeurs** — anthropie (`Q138827949`), `Q3024789` (*dette de l'État*, générique) et
**`Q3024794`** (*dette publique de la France*), rang normal ; 12 propriétés au total, donc
aucun effet de bord. Les deux surfaces concordent enfin : le `about` du `Dataset` et le `P921`
de l'item du livre désignent le même nœud, celui où atterrit toute résolution d'entité sur la
dette publique française.

**✅ Second graphe FAIT le 16/08 (demande auteur)** — `static/img/taux-apparent-dette.svg`,
posé dans « Le mécanisme » : la courbe du **taux apparent** 1996-2025, le chaînon causal que
la page racontait sans le montrer. Généré par le même script, **rien en dur** — témoin par
mutation directe de `build_svg_taux` : creux forcé en 2012 et fin à 5,55 → étiquettes et
`<desc>` suivent (2020→2012, 2,0→5,5). Palette **validée par le script du référentiel**
(6 contrôles PASS, ΔE 24,7 protan / 33,6 vision normale) ; couleur = slot 2, celle des
intérêts dans la figure voisine, parce que **la couleur suit l'entité** (le coût), pas le rang.
Série unique → pas de légende, étiquetage direct des 3 seuls points que la prose cite.
Deux écarts assumés au référentiel, **déclarés** : pas de couche de survol (l'actif est servi
en `<img>` et vaut comme image citable — les valeurs vivent dans la prose et le JSON public,
qui tient lieu de vue tableau) ; et la verticale pointillée du creux a été **retirée** — non
étiquetée, elle était indiscernable d'une grille en pointillés (anti-pattern), et le creux est
déjà porté par son point.

**⚠ Deux défauts attrapés pendant ce geste, avant qu'ils ne dorment** :
(a) le `git add` de `dette-insee.yml` **énumère les fichiers** — la nouvelle courbe aurait été
régénérée en CI puis **jamais committée**, donc figée en ligne pendant que le reste
s'actualise, sans erreur ni trace. Corrigé, avec le commentaire qui dit pourquoi l'énumération
est un piège ;
(b) le figcaption écrit en markdown dans un bloc HTML brut **n'est pas rendu** par Goldmark —
les backticks et le lien seraient sortis en clair. Vu en contrôlant la SORTIE, pas la source.
Réécrit en `<code>` et `<a href>`.

**⏸ Reste nommé (1)** : **DOI Zenodo du jeu de données**, écarté pour l'instant — coût
récurrent (~4 dépôts/an) avant toute mesure de retour du `Dataset`.

### 2026-08-15 (soir) — Registre EN INTÉGRAL `/en/register-of-offloaded-costs/` : traduction native des 165 jalons via le module de traduction (commande auteur)

**Commande auteur** : « la même page » qu'en FR, « traduction parfaite et native, voir module
de traduction » — renverse l'adaptation du matin. Un QR sera intégré à l'édition EN dans un
second temps (corrections chirurgicales auteur) : **cette page est sa cible**.

**Découvertes d'audit qui ont cadré l'exécution** (capitaliser sur l'existant) :
- le chapitre 177 du pipeline livre (`work/anthropie/en/passes/177-registre-…-qr-code.*`)
  est la **page QR** : le livre imprimé ne contient PAS les 168 jalons — il renvoie par QR
  au registre en ligne (« Scan the QR code opposite ») ; `_production_en/qr_en.png` existe ;
- **nom canonique EN = « Register of Offloaded Costs »** — décision auteur déjà rendue
  (script `app70_register_canonical.py`, défaut LING-F-01) ; grille = « Order created /
  Debt displaced » (paires P4 du ch. 177) ; la fiche EN portait « deported » (non canonique,
  CORRIGÉ) et des noms d'âges non conformes au livre publié (nav de l'EPUB EN : Foundational
  Programs, **The Extractive Empires**, Industrialization and **Nation-States** — CORRIGÉS).

**Chaîne appliquée** (PROCEDURE_TEXTE_COURT, pack en-US) : P0 source scellée =
`registre_couts_deportes.json` @ `a209a97` (complétude par construction : zip ordre-strict,
165/165) · P1 traduction par lots avec terminologie AUTHOR_VALIDATED injectée
(decisions_terminologiques : anthropy, external memory, State-machine, entropic debt,
system of exploitation… + false_friends + forbidden_calques) · gates déterministes étage 1
PASS (1 faux positif qualifié : « La Boétie ») · **P3B 2 réviseurs indépendants à contexte
vierge** (fidélité : 36 findings/165 lus ; natif US : 84 findings/165 lus) · **P4 arbitrage**
fidélité > voix > fluidité > élégance : **100 correctifs appliqués par mutation prouvée**
(dont 3 faux-amis réels : « evidence »→self-evidence sur Descartes, « recover »→co-opt sur
récupération situationniste, « counterpart »→counterweight ; « sanctuarize » inexistant ;
« letters of exchange »→bills of exchange) ; **2 rejets documentés** : « Humanity Beside
Itself » (collocation AUTHOR_VALIDATED_TITLE App_22, les réviseurs ne pouvaient pas la
connaître) et « Hygienism » (nom attesté du mouvement). Apostrophes Chicago mécanisées.

**Livré** : `data/registre_couts_deportes_en.json` (165 jalons EN, âges canoniques, dates
en-US, catégories mappées ×21 — Mémoriel→Memory, Psychique→Psychological, jamais les
faux-amis) ; shortcode `registre-ages` bilingue (labels + data par langue) ; page EN
miroir de la FR (7 FAQ JSON-LD, mêmes sections) ; **URL canonique
`/en/register-of-offloaded-costs/` + alias depuis l'URL du matin** ; i18n déjà posé.
Vérifié : build 0, compteurs 0, couverture 0 signal, 165 details/ancres, hreflang croisé,
rendu navigateur contrôlé (accordéons, arbitrages en place). **Commits locaux — push
auteur NON exécuté ce tour (pas de demande explicite)** ; IndexNow partira au push.

### 2026-08-15 (jour, 2) — Adaptation EN `/en/register-of-deported-costs/` + push auteur (mandat explicite du tour)

**Adaptation, pas traduction** (doctrine intent_matrix) : la page EN présente le Registre
(grille, 7 âges aux noms canoniques de la fiche EN, trajectoire spatial→social→cognitif,
« What the Register does not say »), donne **3 exemples adaptés** (outils, Néolithique,
marchés 2024) et renvoie pour le registre complet à l'édition EN *ANTHROPY* (632 p., qui
contient l'épilogue *Register of deported costs*) et à la version FR en ligne. **Les 165
jalons FR restent exclusifs à la page FR — jamais de traduction mécanique du corpus.**
Nom canonique retenu : « Register of Deported Costs » (= épilogue de la fiche EN publiée).
7 FAQ EN (JSON-LD validé), 0 cannibalisation avec /en/quest-ce-que-lanthropie/.

Maillage EN : fiche livre EN (`ressources_livre` + lien Contents + lastmod), page concept
EN (« Three pages extend the framework »), glossaire EN (entrée + désambiguïsation croisée
coupled-cost-registers), llms.txt § English, intent_matrix (en-adaptations). Au passage,
le titre du bloc « Ressources et données du livre » passé en **i18n** (`book_resources`
FR/EN) — il était en dur en français dans `layouts/livres/single.html` et serait apparu
en français sur la fiche EN.

Vérifié : build 0, YAML 0, compteurs 0, couverture GEO 0 signal (EN maille reconnue,
fraîche), hreflang ×3 sur la page FR, les deux sitemaps. **Push auteur exécuté ce tour
(mandat explicite « Push »)** — IndexNow part au push. Chaîne QR dette re-vérifiée en
ligne : compagnon github.io = redirection vivante vers /cout-de-la-dette-publique/?src=compteur-qr.

### 2026-08-15 (jour) — Maille `/registre-des-couts-deportes/` : rapatriement de l'ancien mini-site GitHub (commande auteur)

**Commande auteur** : refaire pour la page GitHub `ProjectPulse-source/anthropie` ce qui a été
fait pour le compteur dette — rapatrier dans le site, au design du site, « en autant de
réponses claires » pour le GEO grand public. Constat d'audit : le dépôt GitHub **est** le
dépôt du site (même remote) ; l'ancien mini-site (2025) ne survit que dans la branche
`backup-mini-site` et n'est plus servi nulle part. Son actif unique jamais rapatrié : le
**Registre des coûts déportés** (165 jalons rédigés « ordre créé / dette déportée » ; le
livre en compte 168).

**Livré :**
- `data/registre_couts_deportes.json` — 165 jalons **dérivés par script** (session, one-shot)
  depuis l'ancien `index.html`, typographie FR appliquée (insécables), affectation aux
  **7 âges du livre publié** (Sommaire de la fiche = vérité ; l'ancien mini-site portait un
  découpage antérieur, non repris) par bornes chronologiques. Répartition : 8/7/33/18/32/32/35.
  Le JSON est désormais la source maintenue ; `_meta` documente la provenance.
- Nouvelle maille `/registre-des-couts-deportes/` : réponse directe, grille de lecture,
  trajectoire spatial→social→cognitif (postface), registre complet rendu par le shortcode
  `registre-ages` (`<details>` ancrés par jalon, compteurs dérivés au build — **aucun nombre
  en dur**), section « Ce que le Registre ne dit pas », 7 FAQ (JSON-LD FAQPage validé).
  Anti-cannibalisation tenue : zéro FAQ définitionnelle anthropie/dette.
- Maillage : fiche livre ANTHROPIE (`ressources_livre` + lien Sommaire + lastmod), page
  concept (lien « histoire longue » + lastmod), glossaire (entrée « Registre des coûts
  déportés » + désambiguïsation croisée avec « registres de coûts couplés » AWP-06),
  `llms.txt`, `intent_matrix` v1.2 (2 requêtes couvertes, exemption commande-auteur
  documentée), NASSE_GEO_ETENDUE.md (cluster 4, gates passées), README du dépôt réécrit
  (la page GitHub devient un nœud du maillage : présentation + points d'entrée + note
  branche backup).
- Vérifié : build 0, `check-corpus-counters` 0, `check-geo-coverage` 0 signal (maille
  reconnue, fraîche, maillée), 165 `<details>`/ancres uniques, page dans `fr/sitemap.xml`,
  203 insécables posés dans le corps.

**Écartés (readback)** : Wikidata (graphe auteur clos 15/08 — rien à rouvrir, aucune
notabilité pour une page) ; ItemList JSON-LD des 165 jalons (poids ~50 Ko sans rich result) ;
redirections des anciennes URLs `*.html` (mortes depuis la bascule Hugo, aucun QR connu —
à la différence du compteur) ; miroir EN (candidat noté, doctrine « adapter, pas traduire »,
décision auteur). **Écart connu** : 165 jalons en ligne vs 168 au livre — les 3 manquants
n'étaient pas dans l'ancienne page ; à compléter un jour depuis le PDF broché si souhaité
(édition directe du JSON).

**Push auteur dû** (s'ajoute à la file : site d'abord, puis compagnon dette). IndexNow
partira seul au push (`content/**`).

### 2026-08-15 (nuit, 3) — Retours auteur `Modifs_Site.txt` appliqués (`27cee45`)

Ressource unique de la fiche livre **remontée avant les Working Papers** et reformulée
(le QR mis en avant — le double lien signalé avait déjà disparu au push précédent) ;
formules « honnêteté » supprimées (« louche lorsqu'on s'en réclame » — auteur) ; le
paradoxe budgets-en-hausse / services-dégradés rendu **causal et exact** : effet Baumol
(un service fait de personnes suit les salaires, pas la productivité) + besoins croissant
plus vite que le PIB (vieillissement, progrès médical, judiciarisation) → un budget stable
couvre chaque année moins de la demande, sans baisser ; la dette ne crée pas l'écart,
elle **pince la marge de rattrapage**. Corps + FAQ 5 alignés. Redirection QR **ratifiée
par l'auteur**. Push auteur dû.

### 2026-08-15 (nuit, 2) — Rapatriement du compteur sur la page ; compagnon → REDIRECTION (décision auteur)

**Décision auteur** (renversement PARTIEL de l'arbitrage externe 022215, signalé, non
effacé : le compagnon perd son rôle d'« annexe interactive » — design obsolète, hors
site). Exécuté (site `c82c21d`, compagnon `3f47597`, **2 push auteur dus : site
D'ABORD, compagnon ensuite**) :
- **Compteur animé rapatrié** sur `/cout-de-la-dette-publique/` : bloc `live` dans le
  JSON (ancre, fin de trimestre ISO, croissance annuelle calculée sur 4 trimestres —
  gardes 0-15 %), rendu en data-attributes, JS inline sans AUCUN nombre en dur,
  étiquette « extrapolation mécanique… ni observation ni prévision » (formulation du
  réviseur 033932), sans-JS = rien de cassé (hidden). Vérifié en navigateur : compteur
  en marche (≈ +6 400 €/s), mathématique contrôlée. Pas de fetch INSEE côté navigateur
  (choix assumé : cohérence compteur/ligne officielle ; l'« API automatisée » = le
  pipeline + PR).
- **Chaîne causale 4 maillons** pour non-spécialistes ajoutée sous le bloc (emprunt →
  stock → prix moyen → intérêts → qui paiera).
- **Tous les renvois site → compagnon retirés** (partial, page, fiche livre — la
  ressource fiche pointe la page et mentionne le QR).
- **Compagnon = page de redirection** (meta refresh + JS + lien) vers
  `/cout-de-la-dette-publique/?src=compteur-qr` (param = mesure des arrivées QR),
  canonical vers la page, noindex ; **l'URL github.io reste vivante À VIE** (QR imprimé
  dans les EPUB vendus — interdiction de renommer/supprimer dépôt ou compte, README à
  jour) ; le nœud healthcheck la surveille.

### 2026-08-15 (soir) — Chantier dette EXÉCUTÉ : B-minimal + page coût + pipeline + compagnon réparé — EN ATTENTE DES 2 PUSH AUTEUR

**GO auteur reçu** (chiffres automatiques + courbes croisées + « incontournable GEO »). Panel
interne convoqué (3 sièges) avant implémentation ; synthèse d'arbitre : variante **PR** (jamais
de publication sans merge humain), page satellite plutôt que section, une seule courbe (le
ciseau — pas de courbe « services publics » fabriquée), équivalences à millésime unique.
⚠ Constat de données qui corrige la demande : la corrélation « dette↑ → santé/éducation↓ »
est FAUSSE dans les agrégats (santé 8,1→8,9 % PIB ; éducation stable) — le récit publié est
le ciseau (coût qui baisse pendant que l'encours monte, retournement 2022) + équivalences de
masses 2024 + section « ce que les données ne montrent pas ».

**Livré (5 commits site `9761b7b`→`0b9774e`, build + linters verts, rendu vérifié en navigateur) :**
- `scripts/update_dette_insee.py` — INSEE SDMX (010777616/608) + Eurostat (D41PAY, COFOG) ;
  gardes : bandes, ancres consolidées, delta vs committé, non-régression, écriture atomique,
  exit 1 sans écriture (témoin positif : mutation réelle exercée) ; produit
  `data/dette_officielle.json` (bloc `affichage` FR précalculé + équivalences 2024) +
  endpoint public `/dette_officielle.json` + `static/img/ciseau-dette-interets.svg`.
- Bloc chiffré au build sur la page pont (partial `dette-chiffres` : errorf si absent, warnf
  si périmé >290 j — la garde vit dans le BUILD) ; placeholders `{dette.*}` dans
  `desc-figures` (couvre le JSON-LD FAQPage) ; shortcode `dette-val` — AUCUN chiffre en dur.
- **Nouvelle page `/cout-de-la-dette-publique/`** (propriété « combien coûte » ; « qui paie »
  reste EXCLUSIF au pont) : ciseau SVG 2 panneaux, équivalences (intérêts 2024 = 7,2× les
  tribunaux GF0303, > poste GF03 entier, 40 % de GF09, 23 % de GF07), 5 FAQ chiffrées par
  placeholders, honnêteté explicite (pic ratio = T1 2021, pas aujourd'hui). intent_matrix +
  llms.txt à jour (exemption « réaction/anticipation » signalée : le signal = commande auteur).
- Fiche livre : bloc « Ressources et données du livre » (frontmatter `ressources_livre`).
- `.github/workflows/dette-insee.yml` : cron mensuel → fetch+gardes → build gate → **PR**
  (merge humain = publication) ; issue si échec ; condition de décroissance en tête.
- **Compagnon** (clone `D:\PRO\90_SAS\EN_COURS\dette-publique-france`, 3 commits `42620d4`→`9108b35`) :
  JSON de repli régénéré (était 2 docs concaténés, illisible), ancre d'extrapolation recalée
  (T1 2026, +5,7 %/an observé), idbank faux 001694056 + clé fictive supprimés, **titre du
  livre corrigé (« Dette Souveraine » ×5 → vrai titre)**, **bouton Amazon réparé (était
  `href='#'`)** → `/dp/2958634736`, og:image existante, backlinks vers pont/coût/fiche,
  pipeline propre supprimé (condition de mort : les données viennent du site). Rendu vérifié
  en navigateur : `[INSEE Live] Source : insee-live — période : 2026-Q1`.

**✅ Porte ⓪ FRANCHIE — contre-expertise contenu `033932` ARBITRÉE, CORRIGÉE et CLOSE
le 15/08 soir** (réponse ChatGPT ; canal Perplexity non rendu, compensé par
auto-vérifications à la source : D41REC 3,9 Md€ → brut/net marginal ; TR 1 561,6 Md€).
Verdict « publiable après corrections ciblées », **toutes appliquées** (commits site
`0958455`, compagnon `60b1479`) : **taux apparent** ajouté (le chaînon stock→charge :
6,5 % en 1996 → 1,2 % creux 2020 → 2,0 % en 2025, série publiée dans le JSON) ; double
base **+124 %/2020 et +80 %/2019** ; **intérêts/recettes 4,3 %** (2025) ; clause COFOG
GF0303 vs mission Justice ; hiérarchie observation→mécanisme→lecture (« peut être lue »,
plus d'« anesthésiait » causal) ; « pic historique » → « maximum de la série disponible »
(révision-résistant) ; absorbeurs élargis ; compagnon : « premier poste budgétaire de
l'État » RETIRÉ (faux en APU). Écartés conformes : dette/habitant, projection, zone euro.
Arbitrage : `ARBITRATIONS\anthropie-site-20260815-033932_arbitrage.md`.

**✅ Portes ① et ② FRANCHIES le 15/08 (nuit) — les deux push exécutés par l'auteur, LIVE
VÉRIFIÉ** : page 200 + bloc stylé (contrôle visuel), endpoint `/dette_officielle.json` 200,
SVG 200, JSON compagnon valide en ligne (2026-T1), IndexNow notifié automatiquement.
Ligne healthcheck du compagnon AJOUTÉE au workflow (commit suivant). **RESTENT : ③ 2FA
sur le compte ProjectPulse-source (geste auteur) ; ④ merges des futures PR de données
(~4/an) ; arbitrage d'emplacement du clone compagnon (aujourd'hui `D:\PRO\90_SAS\EN_COURS\`,
le sas — à migrer vers un emplacement pérenne ou à re-cloner à la demande).**

### 2026-08-15 — Rattachement compteur de dette : architecture B-minimal ARBITRÉE, en attente de GO auteur

**Saisine auteur** : rattacher le compteur `ProjectPulse-source/dette-publique-france`
(GitHub Pages, cible du QR imprimé dans l'EPUB *Dette publique*) au site, avec l'idée de
faire de la fiche livre « un incontournable GEO ». Audit gate 0 (lecture seule) puis
contre-expertise externe `anthropie-site-20260815-022215` (REASONING_AUDIT, cycle complet
CLOS le jour même). **Aucune modification du site ni du compteur dans cette session.**

**Décision retenue** (détail : `.claude/external-audits/ARBITRATIONS/anthropie-site-20260815-022215_arbitrage.md`) :
un seul actif citationnel — `/qui-paie-la-dette-publique/` reçoit un bloc chiffré compact
**au build** (période INSEE, montant, % PIB, source, date de relevé) ; compteur = preuve
visuelle (6 gestes de durcissement puis STOP — son JSON de repli est corrompu, données
2025-T2, cron disparu, 0 lien retour) ; fiche livre = conversion (bloc « ressources »,
jamais de FAQ informationnelle — garde-fou GEO-04 intact). Page « en chiffres » NON
ouverte (critère durci : réponse non substituable). Pas de sous-domaine pour le SEO.
INSEE 2026-T1 vérifié à la source : **3 536,1 Md€ / 117,5 % du PIB** (idbanks 010777616/608).

**Faits neufs vérifiés (sources primaires, 15/08)** : les bots de search sont
`OAI-SearchBot`/`Claude-SearchBot` (pas GPTBot/ClaudeBot) ; Google **rend le JS** — mais
le contenu essentiel ne doit jamais en dépendre (invariant multi-canaux) ; **rich result
FAQ retiré de Google Search le 15/06/2026** (les FAQ du site gardent leur valeur
lecteur/LLM, l'argument rich result est mort) ; `llms.txt` officiellement neutre pour
Google. → mémoire `reference_geo_crawlers_et_faq_2026`.

**EN ATTENTE AUTEUR** : ① GO chantier site (B-minimal) ; ② GO chantier compteur (6 gestes) ;
③ emplacement du clone local (`D:\anthropie\dette-publique-france`, hors `D:\PRO`).

### 2026-08-13 — Maintien souverain d'ANTHROPY EN à 1,99 USD ; consignations US/CA révoquées

Décision auteur : « Je conserve ANTHROPY à 1,99 USD pour l'instant. » Conséquences
au registre des prix (dépôt Ads) : la vitrine $1.99 relue le 12/08 à 21:55Z était
l'état réel — ratifié —, pas un retard de propagation. `promo_scheduled_end` passe
à `null` (fenêtre ouverte, fin à la prochaine déclaration) et les
`normal_price_observed_return` US et CA du 12/08 sont **révoqués** (CA par
déduction PRIMARY_CONVERSION, à confirmer). À re-consigner au vrai retour à 12,99.
⚠ Signalé à la session Ads via le registre : (1) les enchères US se restaurent
automatiquement le 13/08 alors que la promo continue — cohérence à arbitrer ;
(2) le Countdown UK du 21-27/08 exige la stabilité du prix .co.uk avant le 20/08 —
vérifier que le maintien USD ne s'y propage pas par conversion.

### 2026-08-12 (nuit) — AWP-07 déposé sur MPRA ; correctif Search Console images

1. **MPRA : AWP-07 déposé — paper #130468, in review** (mandat auteur explicite,
   dépôt TEST espacé pour sonder le blocage referee du 04/08). Formulaire complet :
   titre + sous-titre canoniques, abstract Zenodo intégral, 12 mots-clés, JEL
   B41/B52/D62/Q57, bibliographie complète extraite du PDF (References est un champ
   OBLIGATOIRE MPRA), PDF 220 kB. Vue « Manage deposits » relevée au passage :
   AWP-01..05 Under Review (AWP-01 modifié le 02/08), AWP-06 Live Archive.
   Registre + `scripts/check_deposits_status.py` mis à jour ; contrôle J+14 posé
   au calendrier (26/08). Règle maintenue : AWP-08 seulement après ACCEPTATION.
2. **Search Console (mail Google du 12/08)** : champs `license` et
   `acquireLicensePage` manquants sur les ImageObject — ajoutés au JSON-LD des
   couvertures (layouts/livres/single.html) ; `license` pointe la nouvelle section
   « Droits d'utilisation des images » (#droits-images) de /transparence-contacts/,
   `acquireLicensePage` pointe /contact/. Vérifié dans le build.
3. Hors dépôt site, même session : prix Kindle consignés dans le registre Ads
   (Anthropie/Dette constat fiche + US/CA déclaration auteur ; Livresque consigné
   à 21:43Z après résolution de la contradiction : la vitrine 5,00 € était un
   affichage **Prime Reading** — prix réservé aux clients Prime, PAS le prix
   catalogue ; KDP vérifié à 12,99 par l'auteur. ⚠ Fait commercial nouveau pour
   la session Ads : Amazon a fait entrer Livresque en Prime Reading) ; collector
   documentaire relancé (PID 24720) ; rappel fin promo Premier coup créé (17/08).

### 2026-08-12 (soir) — Notes Amazon dépôt-dérivées ; contrôles SSRN/OSF/MPRA consignés

1. **Notes Amazon rafraîchies** (commit `352a04a`) : Odyssée 4,4/162 · Livresque
   4,1/87 · Dette 4,2/27 · Anthropie 4,4/22. **Trou détecté par l'auteur** : la
   routine relisait une liste figée de 4 livres ; le Premier coup — sur
   `/ressources-offertes/` depuis le 10/08 — n'était pas relevé. Règle actée :
   la liste se **dérive de `content/livres/*.md`** (anciens mis à jour, nouveaux
   relevés d'office). Relevé Premier coup : **5,0/2 — non affiché** (2 avis =
   preuve non matérielle ; champs absents = pas d'étoiles, garde en place).
   Procédure inscrite : mémoire de routine + `docs/CHECKLIST_AJOUT_LIVRE.md` § 2.
2. **SSRN — contrôle clos** (page auteur relue en direct le 12/08) : 6 papiers,
   108 téléchargements, AWP-07/08 absents. AWP-07 n'a jamais été déposé sur
   SSRN → rien à « accepter » → pas de dépôt AWP-08. La file réelle d'AWP-07/08
   est MPRA (après déblocage) ; grille du 03/08 défavorable à SSRN de toute façon.
3. **MPRA** : relance envoyée le 02/08 12:43 (vérifié dans les Envoyés) ; aucune
   réponse à J+10. Prochaine décision auteur : 2e relance vs attente.
4. **OSF** : transition consignée au registre (fin créations 16/11/2026,
   projets read-only 19/02/2027 ; preprints et DOI persistent — z6x38 non
   menacé). Action unique avant novembre : vérifier l'absence de projets actifs
   sur ymkpj.
5. Monitoring `anthropie-monitoring` : les échecs du 06/08 sont résolus (runs
   verts le 12/08).

### 2026-08-12 (suite) — Arbitrages auteur : related_book, rattrapage intent_matrix, registre resynchronisé

Trois gestes sur décision auteur, dans la foulée de l'ajout EAN du matin :

1. **`related_book: livresque-des-mots`** ajouté à la fiche EAN « Parler sans
   savoir à qui » (l'essai sur le quant-à-soi du livre éclaire l'anthologie).
2. **`data/intent_matrix.yaml` v1.1 — rattrapage** : la règle d'inscription du
   § 0 était restée sans exécution depuis la création de la matrice (aucune
   publication inscrite). Nouvelle entité `publications-presse` : 18 inscriptions
   chronologiques (objet au vocabulaire `presse_objets`, sujets d'entrée
   périphériques, fil remontant AWP + livre). Le fil est un miroir du front
   matter des fiches — source de vérité — à répercuter dans le même commit.
3. **`data/works.yaml` : 5 `related_works` resynchronisés** sur les fiches
   (terrestres, fressoz, carton-malm, vuillemey, grande-conversation) : le
   maillage des fiches avait été enrichi à la parution d'AWP-06/AWP-07
   (checklist § 1.4), le registre n'avait jamais suivi — même classe
   « état déclaré ≠ état réel » que les compteurs du matin.

### 2026-08-12 — Publication EAN « Parler sans savoir à qui » (hors-série États du livre)

**Saisine** : ajout au site de la publication du 2026-08-11 — essai original (non
recension) pour le hors-série n°9 d'En attendant Nadeau, « États du livre ».
Exécution par la checklist `docs/CHECKLIST_AJOUT_PUBLICATION.md` :

- Fiche `content/publications/en-attendant-nadeau-parler-sans-savoir-a-qui.md`
  (logo, noindex + hors sitemap, chapo FR/EN, fil remontant `related: [awp-06]` —
  même maillage IA/numérique que les fiches EAN Welgryn et Neel-Chavez).
  Pas de `related_book` : l'essai ne recense ni n'éclaire un livre du catalogue.
- `data/works.yaml` : entrée `art-ean-parler-2026-08`, registre v1.13,
  `meta.last_updated` 2026-08-12 ; total_works 38 → 40 (le compte déclaré était
  déjà en retard d'une unité avant l'ajout — recalé sur les 40 entrées réelles :
  27 articles + 8 AWP + 5 livres).
- Murs presse `/a-propos/` FR + EN : `presse_objets` « Livre et algorithmes » /
  « Books and algorithms ».
- `static/llms.txt` : aucun changement requis (la section publications liste les
  revues, EAN y figure déjà ; aucune énumération par article).
- `data/intent_matrix.yaml` : non modifiée — constat : aucune publication n'y est
  inscrite par slug malgré la doctrine d'inscription ; suivi de la pratique
  établie, écart signalé à l'auteur.
- Au passage (classe « état déclaré ≠ état réel ») : les compteurs de section en
  commentaire de `works.yaml` avaient dérivé (« PUBLIÉS (10) » pour 12 entrées,
  articles publiés restés sous « EN ATTENTE ») — compteurs durs retirés des
  en-têtes, le champ `status` de chaque entrée fait foi.

### 2026-08-11 (nuit) — `/doctor` : le `CLAUDE.md` violait la règle de surface qu'il énonce

**Saisine** : `/doctor` (santé de l'installation Claude Code). Résultat de l'appareil
lui-même : **rien à réparer**. Installation npm unique (`D:\npm-global`), pas de résidu
natif ni de `~/.claude/local`, cinq fichiers de configuration qui parsent, quatre
définitions d'agents valides et sans collision de nom, version `2.1.227` = dernière
publiée, `defaultMode: auto` déjà actif au scope utilisateur et non masqué par le projet.
Aucune extension inutilisée à désinstaller : `panel` 28 usages, `capture-kiosque` 0 mais
installée le 26/07 pour un besoin épisodique (gardée), aucun plugin, aucun serveur MCP
local. Fenêtre : 50 transcripts, 13/07 → 11/08.

**Le vrai défaut est éditorial, et c'est le nôtre.** Trois blocs de `CLAUDE.md`
recopiaient ce que le dépôt sait déjà — et avaient **dérivé sans bruit** :
« AWP-01..05 » quand il y en a huit ; six sections `content/` listées quand il y en a
vingt-six ; quinze partials SCSS énumérés quand `main.scss` en importe vingt-et-un ;
sept partials cités sur trente-trois. Quatre énoncés faux dans le fichier que **toute**
session lit avant d'agir.

**C'est exactement la « règle de surface » du 11/08 au matin, appliquée à
l'instruction au lieu du gabarit.** La règle dit : *« Toute valeur dérivable se dérive —
la recopier, c'est programmer sa dérive. »* Elle a été écrite pour les gabarits Hugo.
Le `CLAUDE.md` qui la porte était lui-même une liste recopiée. Le défaut n'a pas été
trouvé par un linter : il l'a été en confrontant le fichier au dépôt, c'est-à-dire
exactement comme les six occurrences fondatrices l'avaient été — en regardant.
**Portée à retenir : la règle vaut pour la documentation d'instruction, pas seulement
pour le code de rendu.** Un `check-corpus-counters.py` ne regarde pas `CLAUDE.md`.

**Correctifs appliqués** (aucun commit, diff laissé à la revue) :

- `CLAUDE.md` — les trois énumérations dérivables remplacées par des pointeurs
  (`layouts/partials/`, `assets/scss/main.scss`, « lire un fichier existant »). Conservé
  verbatim tout ce qui ne se dérive pas : le gotcha `hero-flowfield.js` (promu en ⚠, il
  est désormais le point de la section), la convention `[params.design]`, le gabarit
  160×107, le lien `faq` → `schema-faqpage.html`. −14 lignes / +6, ≈ 755 tokens résidents
  par session.
- `CLAUDE.md` § Méthodologie de patch — retrait du renvoi n° 3 vers `.claude/rules/` :
  **ce répertoire n'a jamais existé dans ce dépôt.** Chaque session partait en lecture à
  vide. Le renvoi reste dans `~/.claude/CLAUDE.md`, qui est chargé dans tous les projets.
- `.claude/settings.local.json` (gitignoré) — 99 → 88 règles. Retirés : quatre
  blancs-seings (`Bash(python *)`, `Bash(PYTHONIOENCODING=utf-8 python *)`, un wrapper
  `sh -c`, un `rm -f` destructif pré-approuvé sur `02-DATA_RAW/`) et sept règles mortes
  ou malformées (deux blobs `curl`+`python -c` de 769 et 485 caractères, une parenthèse
  non fermée, trois cibles absentes du dépôt **et** de l'historique git — vérifié).
  Sauvegarde pré-édition dans le scratchpad de session.

**Suite immédiate — deux gates étaient rouges en permanence sous Windows.** Le retrait du
blanc-seing `Bash(PYTHONIOENCODING=utf-8 python *)` a rendu visible ce qu'il masquait :
`scripts/check-corpus-counters.py` **sortait 1 sur corpus sain**, parce que
`UnicodeEncodeError` se déclenche en imprimant la ligne de *succès* (« ✓ », hors cp1252).
Le gate que `CLAUDE.md` déclare bloquant avant commit ne pouvait donc jamais rendre 0 sur
cette machine — et son échec est **indiscernable d'une divergence réelle** pour qui ne lit
que le code de sortie, ce que la consigne demande précisément de faire. Son docstring
annonçait « Encodage UTF-8 forcé pour Windows » : **état déclaré ≠ état réel**, règle
d'audit n° 7, dans le gate lui-même. Même défaut sur `scripts/audit_works.py`, en pire :
il meurt ligne 566 (« 📖 Lecture de… »), **avant tout appel réseau** — il n'a donc jamais
pu tourner sous Windows autrement que préfixé.

*Correctif* : garde `sys.stdout.reconfigure(encoding="utf-8")` en tête des deux fichiers
(+21 lignes, additions pures). **Vérifié par la sortie, pas par relecture** :
`check-corpus-counters` rend 0 de bout en bout avec le ✓ affiché ; `audit_works` bascule
`cp1252 → utf-8` à l'import et imprime les huit glyphes qui le tuaient. Les trois linters
sûrs sortent 0.

*Ce que le challenge a évité* — trois fois de suite, l'analyse initiale était fausse :
(1) le premier scanner comptait `# -*- coding: utf-8 -*-` comme une garde, alors que ce
cookie déclare l'encodage de la **source** et ne protège rien : deux fichiers classés
« protégés » ne l'étaient pas ; (2) le deuxième comptait les caractères **n'importe où**
dans le fichier — commentaires, docstrings, écritures en UTF-8 incluses — et annonçait
9 fichiers à corriger ; (3) l'analyse AST, restreinte aux littéraux atteignant réellement
`print()`, ramène le périmètre à **4, dont 2 suivis**. `audit_geo_v2.py` et ses 1372
occurrences n'imprime rien de fautif : il aurait été patché pour rien. **Mesurer la sortie
plutôt que lire le code n'a pas seulement corrigé le diagnostic, il a divisé le patch
par cinq.**

*Restent 2 fichiers non suivis*, laissés intacts (fichiers de travail) :
`scripts/check_dates_coherence.py` (2 `print()` fautifs) et `scripts/fix_dates_en.py`
(3) — ce dernier étant un mutateur de contenu, il n'a été ni exécuté ni modifié.

*Arbitrage tranché (auteur, même session) : le linter est installé.*
`scripts/check-console-encoding.py` — analyse AST, ni exécution ni réseau. Il ne signale
un fichier que s'il cumule **(1)** un littéral hors cp1252 atteignant `print()` **et**
**(2)** l'absence de reconfiguration réelle de `sys.stdout` : sans la condition (2) il
crierait sur les fichiers réparés. Le cookie `coding:` est délibérément exclu des motifs
de garde — c'est ce qui avait produit le faux négatif initial. Portée assumée comme
**borne inférieure** : l'analyse statique voit les littéraux, pas un caractère arrivant
par variable. Enregistré dans `CLAUDE.md` (un linter que personne ne lance est mort).

*Testé par mutation réelle, jamais par relecture* — les deux mutations sont détectées et
aucune ne survit : (A) script fautif ajouté dans `scripts/` → exit 1, fichier nommé, puis
supprimé ; (B) garde retirée d'un vrai fichier déjà réparé → exit 1, fichier nommé, puis
restauré avec **SHA-256 identique avant/après** (`ac3e81c9…4c5cd2ad`). Les 4 linters
sortent 0 sous console cp1252 sans préfixe. 2 scripts non suivis également réparés
(`check_dates_coherence.py`, `fix_dates_en.py` — enjeu accru sur le second, qui modifie
du front matter : un crash en cours d'impression laisserait une passe partiellement
appliquée sans compte rendu).

**Règle de conduite actée par l'auteur, appliquée à elle-même dans la foulée.** Le build
de déploiement remontait un avertissement : cinq actions GitHub épinglées ciblent Node 20,
déprécié, et GitHub les force provisoirement sur Node 24. J'avais classé cela « pas à
traiter ce soir ». **Arbitrage auteur : non.** Un défaut identifié dont la correction est
connue et disponible se traite dans la session même — et en priorité quand il appartient
à la classe qui *ne se signale pas au moment où elle casse* (dépréciation, sursis
fournisseur, garde qui ne garde rien, état déclaré ≠ état réel). Ces défauts ne coûtent
rien tant qu'ils dorment, puis coûtent une panne qu'on ne rattache pas à sa cause et qui
en déclenche d'autres. Inscrit dans `~/.claude/CLAUDE.md` (portée transverse à tous les
projets) et en mémoire `feedback_pas_de_report_solution_disponible`.

*Exécution* — 5 pins relevés dans 4 workflows : `checkout` v4→v7.0.1,
`configure-pages` v4→v6.0.0, `upload-pages-artifact` v3→v5.0.0, `deploy-pages` v4→v5.0.0,
`github-script` v7→v9.0.0. Les ruptures ont été qualifiées **contre l'usage réel du
dépôt**, pas contre le changelog en général : v6 de `checkout` change la persistance des
identifiants et v7 bloque les PR de fork sur `pull_request_target`/`workflow_run` — aucun
workflow ici n'est concerné ; la rupture v5 de `configure-pages` ne touche que l'entrée
`static_site_generator: next`, non utilisée. Seule rupture réellement dangereuse :
**`upload-pages-artifact` v4 exclut les fichiers cachés de l'artefact** — écarté par la
mesure, un build local montre que `public/` n'en contient aucun (sinon il aurait fallu
`include-hidden-files: true`, et la perte aurait été silencieuse).

*Défaut attrapé par le contrôle des pins* : le SHA retenu pour `github-script` n'était pas
un commit. La ref `v9.0.0` est un **tag annoté** — `.object.sha` renvoie l'objet-tag, pas
le commit visé. Dans un `uses:`, cela casse au runtime avec un message opaque. Les cinq
pins sont désormais vérifiés un par un via `repos/<action>/commits/<sha>`. **À refaire
systématiquement lors d'un repin : résoudre le tag, ne jamais recopier `.object.sha`.**

**Point de vigilance non traité** : `memory/MEMORY.md` (index de 207 fiches) est devenu
le plus lourd fichier chargé à chaque session, ≈ 4 360 tokens estimés — devant les deux
`CLAUDE.md` réunis. Rien de cassé, mais c'est le premier poste à examiner si le contexte
se tend.

### 2026-08-11 (soir) — Dossier GEO EXPERIENCE : aucun outil installé, une doctrine de la note actée

**Saisine** : `GEO EXPERIENCE/GEO_Experience-01..04.txt` (hors dépôt, gitignoré) —
audit de six dépôts GEO (GEO-optim/GEO, geo-citation-lab, elmohq/elmo,
Auriti-Labs/geo-optimizer-skill, Cognitic-Labs/geoskills, oneglanse), en vue
d'outillage et de veille.

**Verdict, après 4 navettes arbitrées : AUCUNE INSTALLATION.** Motifs, dans l'ordre
de force : (1) **OneGlanse = NO-GO doctrinal** — il automate les interfaces web
consommateur authentifiées (Camoufox, sessions ChatGPT/Gemini/Perplexity/Claude), ce
que la règle non négociable n°1 d'`external-audits` interdit ; la question ne se
discute pas sur ses mérites techniques. (2) **Redondance** — l'appareil existant
(`GEO_PROTOCOLE_MESURE.md`, 18 prompts, `intent_matrix.yaml`, `GEO_QUERY_MATRIX.csv`,
`audit_geo_v2.py`, `check-geo-coverage.py`) couvre déjà ce que ces outils apportent ;
Citation Lab se réduit à trois concepts (source sélectionnée / contenu absorbé /
entité exposée), soit un paragraphe de protocole, pas une installation. (3) **Le coût
réel n'est pas l'API mais la lecture humaine** — 18 × N répétitions × N moteurs, et
l'absorption ne se code pas, elle se lit. (4) **Le protocole § 3 interdit déjà à toute
métrique de volume de déclencher une action** : un score mieux mesuré déciderait
toujours de rien.

**Défaut réel trouvé, et c'est le seul acquis du dossier** : le score T0 « 5-6/18 »
circulait **sans sa couverture** — un moteur sur cinq interrogé, 19 cellules sur 90,
soit 21 %. Le symétrique exact existait dans l'appareil éditorial : `MODULE_RETRO-LAB`
présentait « 18,0 → 18,2 » comme *la preuve par la mesure* qu'une passe améliore la
note, sur un instrument qui n'a jamais déclaré sa matérialité. **Même défaut, deux
appareils.**

**Acte — doctrine de la note, arbitrée par l'auteur (9 amendements), appliquée des
deux côtés** : une note ne circule jamais nue ; quatre objets à ne jamais fondre en un
seul (granularité de la grille · **couverture pondérée**, preuve directe vs inférence ·
**fiabilité empirique**, méthode déclarée a priori mais valeur estimée sur les
réplications observées · **seuil de matérialité** fixé a priori) ; « bande de seuil »
requalifiée en **zone de revue décisionnelle**, qui ne déclenche une notation
complémentaire que si une décision dépend réellement du franchissement ; la réplication
estime l'incertitude, elle **ne crée pas de matérialité** ; une divergence
interne/externe déclenche une **investigation de calibration**, jamais une moyenne
silencieuse ni un verdict automatique de défaut de grille ; **trois étages** —
Conformité / Note / Traction, la traction n'autorisant **jamais à elle seule** une
correction de l'objet, seulement une hypothèse à instruire.

**Fichiers touchés** — `MODULE_RETRO-LAB` **v1.4** (invariant 9, § Trois étages, 2
lignes au gate d'entrée, contrôle bloquant ② à six, garde-fou anti-invariant imaginaire,
requalification 18,0 → 18,2 en **non-dégradation**) ; v1.3 archivée avec empreinte —
`_ARCHIVE_MODULES\MODULE_RETRO-LAB_v1.3_2026-08-07.md`, SHA-256 `6FB8AD94…13DD38`
(**première révision du control plane restituable à l'identique** ; l'exigence de
versionnement du § Versionnement reste entière). `GEO_PROTOCOLE_MESURE.md` **§ 6**
(doctrine transposée ; **±3/18 requalifié en seuil de matérialité**, ce n'était pas un
seuil de bruit) et `GEO_PROMPTS_T0.md` (résultat réécrit par moteur avec couverture).
Ces deux derniers vivent dans `reports/` — **gitignoré**, donc hors commit.

**Priorité qui en découle pour T1 (octobre)** : *finir la couverture avant de raffiner
l'instrument.* Compléter ChatGPT, Copilot et Claude sur les 18 intentions vaut plus que
toute réplication statistique sur Perplexity. Six variables à relever en plus du ✔/✘
(coût nul, même lecture) : source trouvée · citée · entité mentionnée · **concept repris**
· concurrent dominant · **collision sémantique**. Motif : c'est la colonne « concurrent
cité » — jamais le score — qui a produit le seul résultat actionnable de T0 (prompt 7,
« dette technologique » capté par « dette technique » au sens logiciel). Et **archiver
les réponses brutes** : seul coût de non-exécution irrécupérable du dossier.

**Passage unique d'Auriti — EXÉCUTÉ le 11/08, test de valeur marginale RÉUSSI (une
trouvaille réelle sur treize recommandations).** Exécution : venv isolé hors dépôt,
wheels uniquement (aucun `setup.py`), sans les extras `openai`/`anthropic`/`mcp` — donc
aucun appel LLM possible, zéro euro, aucune clé. Contrôle avant exécution : le paquet ne
lit que des variables `GEO_*` et `PERPLEXITY_API_KEY`, aucune définie ici. Venv supprimé
après coup, rien de persistant. Rapport : `reports/geo_audit/AURITI_PASSAGE_UNIQUE_2026-08-11.json`.
Son score (67/100) est ignoré par doctrine — 4 de ses 13 recommandations sont des
pseudo-standards de son invention (`/.well-known/ai.txt`, `/ai/summary.json`,
`/ai/faq.json`, `/ai/service.json`, plus WebMCP) que **rien ne lit** ; Google écrit
explicitement qu'aucune donnée structurée particulière n'est requise pour ses fonctions
génératives. Écartés aussi : en-têtes HSTS/CSP/X-Frame-Options (GitHub Pages ne pose pas
d'en-têtes de réponse), « image sans alt » (**faux positif vérifié** : figure dans un
conteneur `aria-hidden="true"`, l'`alt` vide est la bonne pratique), « keyword stuffing
amazon 9,1 % » (artefact des liens d'achat légitimes — noté comme observation
spéculative, non actionnable).

**La trouvaille, et le correctif — `fix(schema)` : l'accueil pointait vers un auteur
introuvable.** L'accueil émettait `author`/`publisher` → `{"@id": ".../a-propos/#person"}`
sans jamais définir ce nœud dans le document. Le lien existait **en intention** ; il
**pointait dans le vide**. Pour un moteur qui ne lit que la page la plus récupérée du
site, l'auteur était un identifiant opaque : ni nom, ni ORCID, ni Wikidata — alors que
`data/author.toml` porte 9 identifiants externes. Encore la règle de surface du 11/08 :
la donnée existe au dépôt, la surface ne la reçoit pas, **en silence**.

⚠ **Pourquoi `audit_geo_v2.py` ne pouvait pas le voir** : `scripts/audit_geo_v2.py:245`
—`if URL_ABOUT and URL_ABOUT in html_cache:`— il teste `Person`/`sameAs`/`jobTitle`,
les bons champs, mais **uniquement sur `/a-propos/`**. Il vérifie que l'ancre d'entité
existe *quelque part*, jamais qu'elle existe *là où les moteurs arrivent d'abord*.
**Classe de défaut, pas instance** : notre auditeur contrôle des propriétés sur des
surfaces présumées.

**Mesure préventive PRISE — `audit_geo_v2.py` § A.2 bis, « Références `@id` — aucun
identifiant opaque ».** Règle retenue après calibrage sur le site réel : *tout `@id` cité
sur une page doit y être accompagné d'au moins un `@type`*. La formulation naïve — « tout
`@id` doit résoudre dans le document » — a été **écartée** : elle aurait signalé en faux
positifs les arêtes inter-pages **délibérées** du site-graphe (nœud concept
`#concept`, série AWP). La bonne frontière n'est pas *où le nœud est hébergé*, c'est
*est-il typé là où il est cité* : une référence typée et nommée livre une entité à un
moteur qui ne lit que cette page ; un `@id` nu ne livre qu'un pointeur.

**Calibrage vérifié dans les deux sens, sur fixture qui échoue** (le site en ligne porte
encore le défaut, le correctif n'étant pas déployé) : ❌ sur **Accueil FR et Accueil EN**
(`author, publisher` → `/a-propos/#person`), ✅ sur les **8 autres pages** auditées —
à-propos, définition, série, AWP FR/EN, trois livres. Zéro faux positif.

✅ **Déployé et vérifié le 11/08 à 04h38** (push `a1cf42a..c2fec20`, Actions *Deploy Hugo*
et *IndexNow* verts). Contrôle de non-régression passé : les deux accueils en ligne portent
désormais `@graph` = `WebSite` + `Person` (nom, jobTitle par langue, **9 identifiants
externes**), et **A.2 bis sort 10/10 en vert** — les deux ❌ sont devenus ✅, les huit autres
n'ont pas bougé. Le garde-fou a donc été observé rouge puis vert sur le même contrôle : il
mesure bien ce qu'il prétend mesurer.

Correctif appliqué dans `layouts/partials/schema-website.html` : `@graph` portant le
`WebSite` **et** un nœud `Person` minimal de même `@id` (nom, url, jobTitle, 9 `sameAs`)
— la référence se résout dans le document, sans duplication : `description` et
`knowsAbout` restent sur `/a-propos/`, qui demeure le nœud canonique. Au passage,
`$personID` cessait d'être **recopié en dur** : il se dérive de `data/author.toml`, avec
deux `warnf` (registre sans `canonicalProfileUrl`, registre sans `sameAs`).
**Garde-fou testé par mutation réelle** — champ retiré → `WARN` observé au build →
`data/author.toml` restauré, SHA-256 identique. Vérifié sur les deux accueils (FR et EN).
Build 0 warning, `check-geo-coverage` et `check-fiches-registre` à 0.

⚠ **Piège d'outillage à connaître** : `scripts/check-corpus-counters.py` sort **1** dans
un terminal cp1252 — non pas sur une divergence, mais parce qu'il **plante en imprimant
son message de succès** (`✓` non encodable). Verdict réel : « Aucune divergence
détectée ». Le lancer avec `PYTHONIOENCODING=utf-8` → exit 0. Ne pas lire ce 1 comme un
échec de corpus.

### 2026-08-11 — Le mur « Auteur » de /a-propos/ itère enfin sur le dépôt

**Défaut trouvé par l'auteur** : *La Société du premier coup*, publiée la veille,
était **absente de `/a-propos/`** — sans erreur, sans warning, sans trace.

**Cause** : les deux murs de la page étaient construits **à l'envers l'un de
l'autre**. Le mur presse itère sur `content/publications/` et n'utilise
`presse_objets` que comme table d'étiquettes avec repli — une publication
nouvelle y entre seule. Le mur livres, lui, itérait sur une **liste écrite à la
main** (`wall_corpus` / `wall_autres`) : un livre hors liste était invisible.

**Règle posée, commune aux deux murs** : *la présence vient du dépôt, l'éditorial
du front matter.* `partials/auteur-wall.html` lit désormais `content/livres/`
(groupé par `serie`, trié par `weight`) ; `wall_lignes` est une table de
surcharges par slug. Conséquences :

- `meta` **se dérive de `pages`** quand il n'est pas écrit — la valeur EN
  d'ANTHROPY (632 p.) n'est plus recopiée à la main, elle vient de sa fiche ;
- une `line` manquante n'efface plus le livre : la tuile s'affiche et le build
  émet `WARN auteur-wall :`. **Testé pour de vrai**, par mutation puis
  restauration du fichier — et le premier test a été un faux négatif : `--quiet`
  étouffe le warning. La CI (`hugo --minify`, sans `--quiet`) le laisse passer.

Les deux checklists, qui ne mentionnaient **ni l'un ni l'autre mur**, portent
maintenant l'étape — c'était la racine documentaire du trou.

### 2026-08-10 — *La Société du premier coup* en vente : vague 2 exécutée, 3e livre du corpus

**Mise en vente KDP le 2026-08-10** — broché `2958634760` (= ISBN-10 de
978-2-9586347-6-6), Kindle `B0H1619K7W`, 138 p., 13,90 € / 5,99 €.

Bascule de la **vague 2** de `docs/ARCHITECTURE_GEO_PREMIER_COUP.md`, préparée en
local depuis le 29/07 et jamais commitée :

- **fiche `/livres/la-societe-du-premier-coup/`** — paratexte écrit (elle n'était
  qu'une coquille : `description`, corps et `faq` vides), liens canoniques `/dp/`
  sur 7 marchés × 2 formats, FAQ book-scoped à 4 questions, `related_awp: awp-08` ;
- **`/premier-coup/` sorti de `draft`** — la **vague 1 n'avait jamais été poussée**,
  alors que l'adresse est **imprimée page 105** d'un livre désormais en vente : le
  compagnon répondait 404 sur une promesse imprimée. C'est le vrai défaut trouvé au
  passage, pas la fiche ;
- **maillage** — `/reversibilite-sociale/` → fiche, AWP-08 (FR+EN) → fiche via
  `related_book`, fiche → compagnon + maille + `/quest-ce-que-lanthropie/`.

**Compteur de corpus 2 → 3 livres** (home FR/EN, `content/livres/_index*.md`,
`static/llms.txt`) : `scripts/check-corpus-counters.py`, étendu au corpus de livres
le 10/08, aurait fait échouer le commit sans ces gestes. Registres synchronisés :
`data/works.yaml` (v1.12, `book-premier-coup`, total_works 38), `data/intent_matrix.yaml`.

**Deux décisions du jour, notées pour ne pas les re-litiger :**

1. **Page ressource offerte : fermée puis ouverte le soir même.** À la publication de
   la fiche, l'entrée du guichet s'activait d'elle-même (mécanisme C8) alors que
   `/stock` ne connaissait pas `premier-coup` : carte « momentanément indisponibles »
   sans stock derrière. Slug retiré. **Le soir, les 10 liens prépayés fournis par
   l'auteur ont été importés** (`gift.py autopilot` : 10 importés, 0 doublon, fichier
   source purgé, 8 poussés sur l'étagère, 2 en réserve ; `premier-coup` ouvert dans
   `open_books`), et les deux surfaces ont été ouvertes : slug remis dans `$order` et
   page propre `/ressources-offertes/la-societe-du-premier-coup/` sortie de draft
   (noindex, hors sitemap et hors RSS, comme ses quatre sœurs).
2. **Arbitrage « ne jamais inscrire ce livre à Select » supprimé** (décision auteur) :
   tous les titres sont en Select, Amazon est la seule place de distribution. La
   consigne traînait dans un bloc déjà marqué `[HISTORIQUE]` de
   `ARBITRAGE_FINAL_RESSOURCES_2026-07-31.md`, dont le § 3 disait déjà l'inverse.

**Correctif de gabarit** : `price` est stocké au format schema.org (point décimal).
Les trois autres livres ayant des prix entiers, l'affichage n'avait jamais eu à
trancher — « 13.90 € » serait parti en production. `layouts/livres/single.html`
affiche désormais la virgule hors anglais, sans toucher au JSON-LD (`"price": "13.90"`).

**Ajout du même jour** : le **sous-titre s'affiche sous le H1** de la fiche livre
(`book-single__subtitle`, idiome des AWP). La carte `/livres/` l'affichait déjà, la
fiche non — pour un livre dont le sous-titre porte l'argument, la surface la plus lue
était celle qui le perdait. Profite aussi à *L'Odyssée des idées* et à *Livresque des
mots* ; ANTHROPIE et *Dette publique* n'ont pas ce champ.

**Restent dus** : item Wikidata + OpenLibrary du livre, stock du guichet (liste en
cours côté auteur), et le relevé `amazon_rating`/`amazon_reviews` quand des avis
existeront (les deux champs absents = pas d'étoiles, anti preuve sociale inversée).
**Dépôt légal BnF** : opération auteur, hors chaîne — bloquant de rien.

### 2026-08-09 — /a-propos/ refondue : Auteur → Presse → Chercheur, deux murs de vignettes (FR + EN)

**Ordre inversé.** La page déployait Chercheur avant Auteur. Nouvel ordre :
Auteur (les 4 livres) → Dans la presse et les revues (les 17 textes) →
Chercheur (AWP) → Contact. Gradient d'accessibilité et gradient de preuve.
**La ligne ORCID · Google Scholar · Zenodo est remontée sous le premier
paragraphe**, indépendamment de l'ordre des sections : ce sont les ancres
d'identité les plus fortes de la page, les enterrer à trois écrans les
affaiblit.

**Mur Auteur** (`partials/auteur-wall.html`) : vignette de couverture +
mention d'édition + une ligne montée en HOOK (loi contre-intuitive) puis
RAISON DE CLIQUER. Titre, URL et vignette viennent de `content/livres/<slug>.md`
via `livres-merged.html` — la fiche native de la langue l'emporte (ANTHROPY sur
le site EN), sinon repli FR avec marqueur « In French ».

**Mur presse** (`partials/presse-wall.html`) : une tuile par texte, l'**objet**
en grand. Constat qui a décidé la forme — en lisant les 17 chapôs, *le thème
est invariant* (le déplacement du coût) ; le réduire à un thème donnerait 17
étiquettes identiques. C'est l'objet qui varie, et il montre l'étendue du cadre
appliqué. Le survol ne porte qu'un **bonus** (le titre complet) : objet et revue
restent lisibles sans souris, donc le mur fonctionne au tactile. Gabarit de
tuile réemployé de `publication-card.html` (`.pub-thumb--logo`, alternance
navy/crème) ; couleur de survol `--color-pivot` (#4A6FA5), le second bleu de la
palette, contraste ≈ 4,9:1 (AA).

**Effet de bord utile** : chaque carte de `/publications/` porte désormais
`id="<slug>"` et un `scroll-margin-top` — **toute recension est adressable en
profondeur** (`/publications/#rfse-lemoine-chasseurs-detats`). Le mur pointe
vers ces ancres : 17 liens internes ajoutés, aucun lien sortant direct.

**Mécanisme d'injection** : le découpage de `.Content` sur `<!-- AWP_LIST -->`
est remplacé par trois shortcodes (`mur-livres`, `mur-presse`, `liste-awp`) —
le marqueur tenait pour une injection, pas pour trois. `layouts/a-propos/list.html`
se réduit à `.Content`.

**Corrigé au passage** : `_components.scss:466` utilisait `rgb(0 0 0 / 18%)`
(bloc `.companion-banner`, travail en cours non commité) — syntaxe refusée par
le compilateur SCSS de Hugo 0.147, **tout `main.scss` cessait de compiler** et
le build CI aurait échoué au push.

**Vérifications** : build FR+EN sans erreur ; jeu de pages généré identique à
`HEAD` (86 fichiers, aucun ajout ni perte, comparé par worktree) ;
`check-corpus-counters.py` = 0 divergence ; `check-geo-coverage.py` = exit 0,
seul signal préexistant `la-societe-du-premier-coup` (livre encore en draft) ;
17 liens du mur ↔ 17 ancres, correspondance exacte, en FR comme en EN.

**Correctif d'affichage (même jour, apres mise en ligne)** : les trois `---` du
markdown dessinaient un second filet horizontal par-dessus celui que
`.home-section h2` porte deja (`border-top`, `_page-common.scss:70`) — trait
double avant chaque section, dans les deux langues. Separateurs retires : le
titre porte seul sa separation, comme sur toutes les autres pages du site. Les
`---` des fiches livres sont conserves : ils y precedent un paragraphe, pas un
`h2`, donc aucun doublon. Second correctif : les `h3` issus du markdown se
rendaient a 18 px serif sans graisse, indiscernables du corps a 16 px ; regle
ajoutee dans `_page-common.scss` en miroir de celle des `h2`, portee a 21 px
(valeur deja en service dans `_ressources-offertes`). `:not([class])` limite la
regle aux titres du markdown — tous les `h3` de gabarit portent une classe.
Perimetre reel constate : `/a-propos/` FR et EN seulement.

**Decision auteur — plus d'annee dans le mur Auteur (2026-08-09)** : le
millesime de l'edition courante compressait une decennie de travail en deux ans
(Livresque 1re ed. 2021 non deposee, L'Odyssee ecrite en 2022, ANTHROPIE mure
sur des annees). J'avais recommande l'intervalle origine -> edition courante ;
l'auteur a propose la suppression pure et simple, qui est le meilleur choix :
elle supprime aussi le probleme de reconciliation. Les registres ne s'accordent
pas — `works.yaml` donne Livresque au 2022-12-20 (edition deposee, pas la 1re)
et commente L'Odyssee « premiere edition 2023 », la ou l'auteur retient 2022
(ecriture) et debut 2024 (mise en ligne). Afficher une de ces annees creait une
divergence visible avec Wikidata, la BnF et Amazon. Le rang d'edition
(« 3e edition », « Nouvelle edition ») porte la duree sans nommer d'annee, et
les dates exactes restent la ou elles font foi : `datePublished` schema.org de
chaque fiche livre (verifie : Livresque 2022-12-20), `works.yaml`, Wikidata.
Effet de bord favorable : la page ne vieillit plus toute seule.
**Reste a arbitrer un jour** : l'ecart entre les annees d'origine reelles et les
annees deposees n'est toujours pas documente dans `works.yaml`.

**Reste ouvert** : les 17 « objets » (FR et EN) sont des brouillons machine à
valider ; la phrase d'intro qui énumérait les médias a été supprimée au profit
du mur — arbitrage GEO non tranché (une énumération en prose s'extrait mieux
qu'une série de tuiles) ; `/en/independent-researcher/` n'existe pas, la
section Researcher EN n'y renvoie donc pas.

### 2026-08-05 — SocArXiv clos pour les conceptuels ; RFSE parue → « Académique » activée ; navette Laura groupée

**SocArXiv — AWP-01 EN refusé une 2e fois (digest OSF du 04/08)** : « does not
meet our criteria for scholarly social science research ». Rapproché du refus
en lot du 14/05 (« Arts & Humanities » + suspicion « reference spamming ») et
de l'acceptation d'AWP-06 (09/05). Décision : **canal clos pour les papiers
conceptuels** — pas de 3e tentative, pas de réponse au modérateur, dépôt
AWP-02 prévu le 06/08 **annulé** (il était conditionné à l'acceptation
d'AWP-01), file d'attente vidée dans `check_deposits_status.py`. AWP-06 reste
en ligne (licence CC-BY 4.0 toujours à poser). Conséquence GEO : la
découvrabilité d'AWP-01 ES repose sur site + Zenodo — le chantier `/es/`
(Pareto point 2 du 03/08) monte en valeur marginale ; aucun dépôt plateforme
à prévoir pour la version ES.

**RFSE 2026/1 (n° 36) en ligne sur Cairn (04/08)** : recension Lemoine,
*Chasseurs d'États*, dans le bloc « Comptes rendus d'ouvrages », pp. 247-265,
DOI commun 10.3917/rfse.036.0247 (7 recenseurs). Fiche
`content/publications/rfse-lemoine-chasseurs-detats.md` créée + `works.yaml`
v1.11. **Décision auteur : option (b)** — catégorie « Académique » activée
(première revue à comité de lecture), Lectures et Revue de la régulation
reclassées (fiches + miroirs works.yaml + table §2 de NOTES_PUBLICATIONS.md).
Le tiré à part Cairn (accès libre jusqu'au 03/09/2026) est réservé à la
diffusion directe — jamais sur le site (lien expirant). `llms.txt` : liste des
supports complétée (Revue Projet manquait — classe « péremption d'état » ; +
RFSE).

**Wikidata — navette Laura groupée** :
`Wikidata/Import_Wikidata_Laura_2026-08-05_ES_RFSE/` (README + deep-link +
bloc de repli). Bloc 1 = ES sur Q139771989, **P953 corrigé vers le concept
21766183** (le batch du 03/08 dans Downloads figeait la v1 21766184, périmée
depuis la v2 — il est remplacé par cette navette). Bloc 2 = création de
l'item « Comptes rendus d'ouvrages » (P1433 Q3428732, P50 Q138909233 rang 4,
P2093 pour les 6 co-recenseurs, DOI/pages/numéro). Pas de P921 (bloc
multi-ouvrages, l'ouvrage recensé n'a pas d'item) ; pas de P973 vers la fiche
site (noindex, corps quasi vide). **Transmission à Laura après push.**

**Exécutée le jour même** : push auteur (`09529b3..3d7241b`, carte RFSE servie
40 s après), navette exécutée par Laura, **item créé Q140892752**, readback
API **23/23 conforme** (P50 rang 4 sourcé, DOI, P1433 Q3428732, 6 P2093,
P953 Cairn). Q139771989 porte désormais label + description ES et le P953
espagnol sur le concept 21766183 — **AWP-01 est trilingue sur Wikidata**.
QID reporté dans `works.yaml` (art-rfse-lemoine-2026, champ `wikidata`).

### 2026-08-03 (fin) — AWP-01 ES **v2 publiée** ; pourquoi on ne supprime pas une v1

**v2 publiée** : `10.5281/zenodo.21775366`. Corrige deux appels de note orphelins
restés dans le corps après la fusion des blocs, dont **le second renvoyait à la
mauvaise note** (la renumérotation avait déplacé la réfutabilité de la position 2
à la 3). Diff : 2 lignes, **0 mot changé**. Trouvé par le manifeste de
conservation, construit le jour même — aucun contrôle antérieur ne pouvait le voir.

**Correction retenue : retirer les appels, pas les renuméroter.** Le PDF français
de référence n'a aucun appel dans le corps ; ses notes sont des notes de fin
flottantes. Fidèle au pivot, et la classe de défaut disparaît par construction.

**Question tranchée : supprimer la v1 et republier sous un autre DOI ?** Non — et
ce n'est pas un arbitrage de goût, c'est indisponible. Vérifié : (1) Zenodo
n'offre au propriétaire qu'un `request_deletion` vers les curateurs, réservé aux
motifs légaux/copyright/données personnelles, pas aux corrections éditoriales ;
(2) **les deux DOI étaient `findable` chez DataCite une seconde après
publication** — donc déjà exposés à OpenAIRE, BASE, CORE, OpenAlex. Le compteur
à 0 téléchargement mesure des clics humains, pas la moisson machine, qui a déjà
eu lieu ; (3) un DOI retiré ne disparaît jamais : il devient une pierre tombale,
et une pierre tombale **se lit comme une rétractation** — le signal le plus
lourd de l'édition académique, pour un renvoi de note. La chaîne v1→v2 est la
vie normale d'un working paper ; le DOI de concept `21766183` résout vers la v2,
donc quiconque cite le concept ne voit jamais la v1.

**Réciprocité recalée** : le record français pointait sur `21766184`, DOI de
**version**, qui fige la v1. Il pointe désormais sur le concept `21766183`.
Règle : **une relation entre œuvres se pose sur le concept, une relation entre
états sur la version.**

**Convention mixte assumée dans `AWPS`** : l'espagnol est suivi par son concept
(il a des versions), les autres par leur recid de version. Migration complète
tentée le même jour, vérifiée sur les 16 records, et **revertée** : le contrôle
de liaison de traduction compare les relations telles que les records les
*déclarent*, et elles pointent vers des DOI de version — le passage au concept
faisait passer 16 records sur 17 en bloquant sans qu'aucun dépôt n'ait changé.
Leçon : **un registre doit parler la même langue que les données qu'il contrôle.**

Audit : **0 bloquant sur 17 records**.

### 2026-08-03 (suite) — AWP-01 ES **PUBLIÉ**, et trois records qui se croyaient en communauté

**Publié sur décision auteur** : `10.5281/zenodo.21766184`, 9 pages, communauté
admise, réciprocité `isSourceOf` posée sur le record français 19266862.
Audit : **0 bloquant sur 17 records**. L'outillage n'a toujours pas de commande
`--publish` — la publication a été faite par appel ponctuel, la doctrine tient.

**Contre-expertise externe reçue avant publication : verdict PDF BLOCKING, et
elle avait raison.** Huit défauts corrigés, dont deux que j'avais manqués et un
que j'avais annoncé corrigé sans l'être :

- `<html lang>` : mon patch avait un `replace(…, 1)` qui a frappé **le
  commentaire explicatif que je venais d'insérer** — il contenait la chaîne en
  exemple — au lieu du code, plus bas. J'avais vérifié la présence du drapeau
  `--lang`, jamais le HTML émis. **Contrôler l'entrée ne vaut pas contrôler la
  sortie** ;
- **double frontmatter** sur trois pages : `extract_body` cherchait « Licence »
  quand l'espagnol écrit « Licencia », et **renvoyait alors la source entière**
  au lieu d'échouer. Un fail-open ; c'est lui qui fabriquait un document
  plausible et faux. Rendu fail-closed ;
- libellés JEL/citation/licence encore français en page 2 ; espace française
  avant les deux-points (`ORCID :`) ; deux appareils de notes concurrents avec
  la note de réfutabilité en double ; notice bibliographique auto-contradictoire ;
  citation hors format de série (d'où la perte de l'italique du titre).

**Trois arbitrages contre l'auditeur, sur preuve** : sa refonte de la page 2 est
**refusée** — la page 2 quasi vide est la maquette de série, vérifiée sur le PDF
français de référence ; son atténuation de « dicen los ingenieros » est
**refusée** — le pivot français porte la même attribution ; son grief « deux
sections Notas » était partiellement un artefact d'extraction, mais **le fond
était juste** et le défaut réel a été corrigé.

**Angle mort de l'auditeur Zenodo corrigé, et il cachait un vrai trou** : le
contrôle de communauté lisait `metadata.communities` du record — c'est-à-dire la
**demande** d'inclusion, pas l'admission. Publier avec ce champ ouvre une requête
que la communauté doit accepter ; tant qu'elle dort, le record n'est dans aucune
communauté mais déclare la sienne, et l'audit passait au vert. **AWP-08 FR et EN
étaient hors communauté depuis leur dépôt du 02/08** — donc invisibles dans la
collection — pendant que l'audit les donnait conformes. Trois demandes acceptées
(AWP-01 ES, AWP-08 FR, AWP-08 EN) ; le contrôle interroge désormais la liste des
membres, seule source qui distingue « a demandé » de « est dedans ». Éprouvé par
corruption : un record hors communauté est bien signalé.

### 2026-08-03 — Ouverture de l'espagnol : chaîne ES et générateur PDF durci

**Chaîne complète exécutée** sur AWP-01 (`0000-TRADUCTIONS ESPAGNOL/AWP-01/`,
hors dépôt) : P0 stabilisation de source → P1 traduction en trois lots →
P2 critique bilingue → P3 relecture native semi-aveugle → fabrication PDF →
brouillon Zenodo **21766184** (DOI préréservé `10.5281/zenodo.21766184`,
`language: spa`, communauté `anthropie-working-papers`, relation
`isDerivedFrom → 10.5281/zenodo.19266862`, PDF attaché, ORCID au record).
**Non publié — la publication reste un geste d'auteur, aucun script ne publie.**

**Après publication, deux actes restent** : ajouter `"es": "21766184"` à `AWPS`
dans `scripts/zenodo_audit_complet.py` (l'auditeur ne voit pas les brouillons —
il porte 0 bloquant sur 16 records publiés, l'espagnol lui est encore invisible),
et poser la réciprocité `isSourceOf` sur le record français 19266862.

**Deux incidents de fabrication à retenir, de même famille** — un dispositif ne
se tait pas parce que tout va bien, il se tait quand il n'a rien pour voir :

1. *Une perte de 290 mots (10,5 % de l'article) n'a violé aucune règle écrite* :
   tous les contrôles du moteur de traduction sont des **détecteurs de présence**,
   aucun ne voit une absence. Cause immédiate : une extraction de source passée
   par `head`. Rattrapée par les deux passes P2, indépendamment. Règle consignée
   dans `stylecards/es_native.md`.
2. *Le générateur PDF était monolingue sans le dire* : sur une source espagnole
   il ne tombait pas en erreur, il sortait dix pages propres à l'œil et fausses
   sur cinq points (césure sous dictionnaire français, étiquettes de front matter,
   affiliation reconnue au mot « Économiste » — d'où **la ligne d'affiliation
   rendue à la place de la date**, police substituée en silence par Times+Cambria,
   flèche `↩` de note web embarquant une quatrième police). Corrigé, éprouvé,
   documenté : `PROCEDURE DE FABRICATION AWP/ARCHIVES/PATCH_2026-08-03_MULTILINGUE_ES.md`.

**Garde-fou ajouté au générateur** (extension de l'étape 8 existante, pas une
couche neuve) : contrôle des polices réellement embarquées dans le PDF **fini**.
Éprouvé par corruption sur les 14 PDF du corpus — 8 conformes, 6 alertes réelles.

**Ce que ce contrôle a révélé, hors mission et non traité** : toute la série
**anglaise publiée** (AWP-01, 02, 03, 04, 07) est composée en Times/Helvetica et
non en EB Garamond, avec des polices **non embarquées** pour quatre records sur
cinq (rendu variable selon le lecteur, hors profils d'archivage PDF/A) ; ces
fichiers ne viennent pas de ce générateur. **AWP-02 FR** embarque DejaVu-Serif à
côté d'EB Garamond (substitution partielle : un glyphe manquant). Records déjà
publiés → reprise = arbitrage d'auteur, consigné ici pour ne pas être
re-découvert dans six mois.

### 2026-08-01/02 — Contrôle visibilité EN, sync registres, arbitrages GEO-01/02/03

**Contrôle GEO EN (01/08, mode IA Google + WebSearch neutre)** : le concept
est VISIBLE en anglais — « The Socioeconomic Hypothesis » (Lalut) en section 2
du mode IA EN sur « anthropy » ; requête conceptuelle sans le mot entièrement
construite sur l'hypothèse ; **SSRN 6543618 n°1 hors personnalisation** (le
dépôt SSRN est devenu le premier actif EN). Nuance auteur : « Anthropy » nue
en navigation privée FR = entités commerciales seules (bataille de fréquence
de corpus — ne se corrige pas on-site). **Verdict : plateau on-site, maillage
auto-génératif par inférence de requêtes REJETÉ** (anti-doorway, moratoire,
non-cannibalisation). Topo : `Downloads/TOPO_GEO_EN_2026-08-01.md`.

**Sync registres avec l'édition anglaise du 21/07 (3 commits)** :
**9d106f2** `works.yaml` v1.10 (bloc `english_edition`, `site_pages.en`,
`abstract_short.en`) + `intent_matrix.yaml` (condition doctrine remplie) ;
**10cb115** `llms.txt` (AWP-08 manquant, « eight », édition EN) ;
**912bf1d** `check-geo-coverage.py` section [5] miroir EN (12/12 ok).
Hors dépôt : `08_ENGLISH_STRATEGY.md` interdit n°1 annoté caduc (ANTHROPIE
seul) ; `12_IMPLEMENTATION_BACKLOG.md` statuts rafraîchis et sourcés (B8/C1/
C2/C4/C6/D1/D4 = faits ; C5 seul incertain ; C7 échéance 24/08) ;
fiche T1 `reports/geo_audit/T1_SONDES_EN_2026-09-15.md` (5 sondes, double
lecture connecté/privé + instrumentation).

**Arbitrage GEO-03 (02/08, investigation externe)** : déploiement France
effectif le **22/07** (AI Mode généralisé, AIO sélectif) — le re-test
« ~23/09 » est fusionné dans T1 15/09. Guide Google màj 10/07 : RAG sur
ranking classique + query fan-out (pas de canal IA séparé) ; « no special
schema.org markup needed » → **gel de tout schema motivé par l'IA** ;
éligibilité snippets = condition d'inclusion (vérifié : 0 nosnippet sur le
site). Search Console : rapports « Search generative AI » + toggle (défaut =
inclus) à surveiller. Attente clics : **−30/−50 % de CTR** sur requêtes
couvertes — piloter aux impressions/absorption, pas aux clics. Recherche
2026 : réécritures « citables » agressives peuvent dégrader le retrieval
(anti-surcouche corroboré) ; viser l'absorption (densité de preuves
extractibles). GEO-01/02/03 : arbitrages rendus, notes closes.

**Rattrapage log — vague « nasse » de juillet (post-09/07, cf. git log)** :
mailles P0/P1 (fd041d7, 1692057), `/communs-negatifs/` (8d9492c),
`/chercheur-independant/` (d5b0e4e), `/livresque/methode-et-corpus/`
(affbc96), **linter `scripts/check-geo-coverage.py`** (318f703), **AWP-08**
FR+EN (04456c9, 23/07), **édition anglaise ANTHROPY** sur le site
(c67176e, 21/07), mailles EN (c2b1623, 1b6ba69), og:image par entité
(f6fb13a, cc43dbe). Wikidata : import fait, état vérifié par API le 01/08
(af4ba03). Obsolètes dans l'entrée du 09/07 : « baseline avant le 23/09 »
(lancement advenu le 22/07) ; T0 requêtes = fait le 09/07.

### 2026-08-02 (suite) — Multilingue : sondes ES/DE, dossier Wikidata, checklist langue

Sondes mode IA : ES = « antropía » occupé par le sens anthropisation, concept
absent ; DE = requête conceptuelle résolue vers **Lessenich /
Externalisierungsgesellschaft** (mêmes trois axes) — gate antériorité OK
(AWP-07 le démarque déjà). Verdict : aucune page ES/DE/JA sans produit ;
levier = entité Wikidata. Dossier de contre-expertise
`Downloads/WIKIDATA_LANGUES_Q138827949_2026-08-02.md` (corrections ES/DE/IT
dont dérive « mécanisme »→« hypothèse », ajouts it/pt/ja/zh/ru + ar/ko
recommandés ; import via Laura après arbitrage auteur). **Édition ES
d'ANTHROPIE annoncée par l'auteur (semaines à venir)** →
`docs/CHECKLIST_AJOUT_LANGUE.md` créée (séquence entité → produit → dépôt
tiers → surfaces → mesure, codifie le playbook EN ; contre-analyse GEO-04).

**Contre-expertise externe (ChatGPT) intégrée le 02/08** — verdicts amendés
et actés : moratoire on-site devient CONDITIONNEL (pages dérivées de
requêtes interdites ; nouvelle page = objet autonome + besoin observé +
lacune réelle) ; déclencheur langue assoupli (« actif public vérifiable »,
3 états privé/pré-ancrage/déploiement — checklist amendée) ; sur-affirmation
« SSRN n°1 mondial » corrigée (résultat daté/localisé, réplication sous
contrôle) ; « chaque langue a son Kapp » → chaque COMMUNAUTÉ intellectuelle
(ES : entrer par externalización de costes puis economía ecológica, CEPAL en
voisin, jamais en filiation) ; Wikidata GO RESTREINT (corrections ES/DE/IT,
labels latins par défaut ja/zh/ru/pt, AR/KO suspendus — addendum du dossier
Downloads) ; règle complétée « l'état interne suit l'acte, l'état externe
expire » (CLAUDE.md). **DÉCOUVERTE VÉRIFIÉE : collision de concept avec
anthropie.org** (« L'Anthropie », édifice 12 couches, anonyme, CC0, GitHub
créé 29/04/2026, 0 star, empreinte recherche quasi nulle au 02/08) →
`reports/geo_audit/REGISTRE_COLLISIONS.md` créé (9 entrées), sonde S6 de
veille ajoutée au T1, signature composée adoptée (« Anthropie — l'hypothèse
du déplacement du désordre, formulée par Stéphane Lalut »). Grille de
reprise en 4 niveaux (hébergement/mention/citation/application) intégrée
au T1 — les mesures d'août prouvent la récupération machine, pas encore
l'usage autonome par des tiers : c'est l'objectif des échéances 24/08+.

### 2026-07-09 — Rounds GEO-03/GEO-04 : indexation réparée, site-graphe ancré, lot 1 exécuté

Missions `_Consignes_GEO-03/04/05.txt` (audits + GO auteur item par item).

**GEO-03 (commis le 09/07, poussé sur GO)** : `fix(indexnow)` **2f3dae2** — le
workflow soumettait les **2 sitemaps XML** au lieu des pages depuis le passage
multilingue (la racine est un sitemapindex, IndexNow n'expanse pas) ; récursion
+ garde-fou <10 URLs = échec explicite. `docs(geo)` **d1785c6** checklists
ajout livre/publication. `fix(seo)` **b250cdf** aliases
`/en/what-is-anthropy/` (+ racine) — répare le **backlink Wikidata Q138827949
P973** qui pointait un 404 depuis mai. ⚠ push bloqué : les jetons git/gh
n'ont pas le scope `workflow` — `gh auth refresh -s workflow` requis.

**GEO-04 (doctrine)** : `data/intent_matrix.yaml` (matrice d'intentions 5
cercles, statuts, en-tête anti-doorway dur — AUCUNE page ne se crée depuis ce
fichier), `docs/CHECKLIST_AJOUT_CONCEPT.md`, hooks checklists (**1098329**).
Décision d'architecture : works.yaml reste le registre canonique unique —
aucun des 10 fichiers YAML parallèles suggérés n'est créé. Rapport complet :
`reports/geo_audit/GEO04_KNOWLEDGE_GRAPH_PROPAGATION.md` (local, gitignoré).

**Lot 1 site-graphe (GO _Consignes_GEO-05, 6 commits atomiques)** :
① **1b73852** nœud `DefinedTerm #concept` émis sur la page concept FR+EN —
le sommet était référencé par AWP/livres/série mais défini nulle part ;
② **6cc3beb** FAQ rendues sur les 4 fiches livres (book-scoped strict : la
question « qui paie la dette publique ? » reste la propriété exclusive de la
page pont) + `schema-faqpage` résout les placeholders `{citations}` via
desc-figures ; ③ **4aeb00c** chiffres canoniques page offrir via source
unique (shortcode stat : fallback `stats_isbn` + séparateur nommé `nbsp`) ;
④ **750c7d3** bloc « Du même auteur » (BEM `.book-others`) ; ⑤ **5f76680**
EN : « Order here. Debt elsewhere. » + « a quotation anthology in the
lineage of the commonplace book » sur /en/books/ ; ⑥ **a387298** fraîcheur
légère : `lastmod` manuel aux dates git réelles (concept, AWP-01/02/05/06,
fiches livres) + `dateModified` JSON-LD conditionnel (`ne .Lastmod .Date`).
**Jamais `enableGitInfo`** (checkout CI shallow = fake-freshness globale).
⑦ BreadcrumbList **différé** (bénéfice quasi nul à 2 niveaux, décision auteur).

Restent (hors dépôt ou à la demande) : run manuel IndexNow post-push (lire le
nombre d'URLs au log), baseline GoatCounter clics amazon-outbound avant le
23/09 (lancement AI Overviews France), T0 requêtes Google FR distinct des 18
prompts assistants, item Wikidata Livresque à créer, lecture intent_matrix
par la routine GEO trimestrielle (arbitrage auteur).

### 2026-07-04 — MODIFICATION DURABLE DE LA RÈGLE : levée anticipée du gel structurel

Décision explicite de l'auteur (session GEO du 04/07) : le gel structurel 90 j
(échéance initiale ~2026-08-12) est **levé de manière anticipée et la règle est
modifiée durablement**. Nouveau régime :

- les interventions sur le site se font **à la demande de l'auteur**, validées
  par diff avant commit (méthodologie inchangée) — plus de fenêtre calendaire ;
- la doctrine de fond demeure : **diffusion > optimisation**, conversion par
  autorité, pas de contenu creux, quota de pages maîtrisé, protocole de mesure
  (`reports/geo_audit/GEO_PROTOCOLE_MESURE.md`) inchangé ;
- conséquence immédiate : la « rafale » planifiée pour le 12-26 août est
  **publiée ce jour** (2 pages-ponts + 2 pages offrir + GoatCounter events).

Contexte : audit GEO complet + méta-analyse croisée du 04/07 (13 + 8 livrables,
`reports/geo_audit/` et `reports/geo_authority_conversion_audit/`), 16 commits
de phase 1/1-bis/GEO-01/QEA déployés le même jour, passe Zenodo (verbatim +
dates) exécutée, dossier Wikidata prêt pour import.

### 2026-06-15 — Clôture du journal post-90j de l'audit GEO (harmonisation définition + DOI AWP-05)

Round demandé par l'auteur : « faire toutes les améliorations nécessaires pour
améliorer la visibilité GEO », sur la base de `audits/diagnostic-2026-05-23.md`.
Gel 90 j **explicitement levé** pour ces items (la worklist GEO différée du
journal post-90j *est* l'objet de la demande). Périmètre **non structurel** :
routing, hreflang, sitemap, canonical, JSON-LD machine = intacts ; seuls du
contenu/wording et un DOI de citation sont touchés.

**Re-audit read-only préalable (clé) :** l'audit du 23/05 (`c8a44a3`) était
largement périmé. **5 des 7 items du journal avaient déjà été traités** entre
`c8a44a3` et `fd9c353` : distinction Anthropocène (page concept), 9ᵉ `sameAs`
SocArXiv (`data/author.toml`), sous-titre AWP-06 propagé en `citation_title`/
`headline`, `about=Anthropie` conditionné à `serie != autres-ouvrages`
(`livres/single.html:77`), `ItemList` sur `/livres/` (`livres/list.html`).
Seuls 2 chantiers restaient réellement ouverts.

**Correctifs appliqués (2 commits atomiques) :**

- **`feat(geo)` `e6c6b8a`** — single-source du **verbatim** de la définition
  canonique (`canonicalDefinition` de `params.toml`/`hugo.toml`) sur les
  surfaces à plus forte autorité : accueil FR (`layouts/index.html:19`, 1ʳᵉ
  phrase du lede alignée sur le verbatim, nuance spatial/temporel/social
  conservée, symétrie avec le lede EN déjà canonique) ; AWP-01 FR+EN et AWP-06
  FR via `{{< canonical-definition >}}` en ouverture (paraphrase rétrogradée
  en « Plus précisément / More precisely »). AWP-06 EN inchangé (verbatim déjà
  en incise). Drafts `audits/phase2-drafts/` marqués appliqués. Closes l'item
  n°1 (priorité GEO du journal). Build OK, verbatim rendu vérifié sur 4 surfaces.

- **`content(awp)` `53c1c65`** — uniformisation du DOI exposé d'**AWP-05**
  (seul des 6 à exposer son **concept** DOI `…19269486` au lieu du **version**
  DOI `…19269487` de son `pdf_url` et des 5 autres). Aligné sur la convention
  « version DOI » du 29/05 — sens qui *rentre* dans la convention, jamais
  l'inverse (bascule version→concept toujours interdite). `awp-05.md`
  (doi_zenodo + url_zenodo) et `awp-05.en.md` (translation.doi cross-link).
  Version DOI vérifiée via `api.zenodo.org`. Closes l'item n°3.

**Journal post-90j de `audits/diagnostic-2026-05-23.md` : intégralement clos**
(5 items déjà faits + 2 ce jour). Reprise du gel jusqu'à l'échéance
~2026-08-12. Les indicateurs externes du § 6 de l'audit restent à surveiller
sans intervention (OpenAlex, téléchargements Zenodo, AI Performance).

### 2026-06-04/05 — Liens Amazon canoniques + purge anthropie.fr (correctif bloquant hors-gel)

Round `_Commandes-158` (audit READ_ONLY puis patch sur GO explicite). Deux défauts
bloquants avérés corrigés, gel 90 j respecté (même classe que l'intervention du 29/05).

- **`fix(livres)` `4341fd7`** : les 21 liens Amazon des 3 fiches livres étaient des
  **shorteners** (`amzn.eu/d/…`, `a.co/…`) avec **collisions avérées** (Dette DE/IT
  pointaient le shortener d'un autre livre ; Livresque CA = lien FR). Remplacés par
  les **URL canoniques `/dp/<ASIN>`** + **boutons séparés Broché / Kindle par marché**
  (`url_amazon_<mkt>` / `url_amazon_<mkt>_kindle`, partial `amazon-button.html`).
  L'`Offer.url` du JSON-LD devient canonique. ASIN vérifiés contre les données de
  compte KDP ; **vérifié en production** : 0 shortener, 5/5 liens échantillonnés
  résolvent vers le bon livre (dont les ex-collisions .it/.ca et les Kindle .es).
  Prérequis posé pour les tags **Amazon Attribution** (câblage prévu septembre 2026).
- **`docs` `c2a77a2`** : purge des mentions « site pour anthropie.fr »
  (CLAUDE.md/AGENTS.md/README → stephane-lalut.com). **Dossier domaine CLOS** :
  anthropie.fr n'a jamais été détenu (aftermarket Premium GoDaddy) — aucun rachat,
  aucune redirection. La production n'émettait aucune référence (vérifié :
  sitemap/canonical/llms.txt = 0 hit). Les mentions historiques exactes
  (§ correctif `/presse/` ci-dessous, docs/memo) sont conservées.

### 2026-05-29 — Audit GEO/SEO/sécurité + 4 correctifs ciblés (intervention hors-gel, non structurelle)

Audit read-only en 5 lots (GEO/IA, maillage, SEO, performance, sécurité) demandé par l'auteur. Verdict : **0 défaut bloquant** ; le gel 90 jours n'est donc pas rompu sur le fond. 4 commits atomiques appliqués sur des défauts *utiles* (non structurels) — routing, JSON-LD, `citation_*`, hreflang, canonical : **intacts**.

**Correctifs (commits `0e4d026`, `60b1db8`, `75920d9`, `44fb770`) :**

- **`/presse/`** (`fix(seo)`) : page orpheline (0 lien entrant), indexable et au sitemap, au contenu vacant et à l'e-mail `contact@anthropie.fr` **non délivrable** (domaine `anthropie.fr` sans enregistrement MX, vérifié par DNS ; le domaine vivant est `stephane-lalut.com`/OVH). Passée en `noindex` + sortie du sitemap (`_build.list: never`, `render: always`). **Mécanisme `noindex` créé** dans `head.html` (flag front matter `noindex: true` → `<meta name="robots" content="noindex, follow">`) — n'existait nulle part auparavant. E-mail mort remplacé par un lien vers `/contact/` (formulaire Formspree). *Étape B à la main de l'auteur : remplir le kit presse, retirer les 2 blocs front matter, ajouter le lien colonne « Ressources » du footer.*

- **`scripts/audit_works.py`** (`fix(audit)`) : faux positifs `citation_*`. `hugo --minify` retire les guillemets d'attribut (`name=citation_title`) que la regex exigeait → 12 pages AWP conformes signalées à tort. Les 11 balises `citation_*` + le JSON-LD ScholarlyArticle sont bien présents (vérifié sur le live). Warnings : **18 → 6** (reste = DOI SSRN externes, attendus).

- **CI** (`fix(ci)` + `chore(ci)`) : actions GitHub épinglées au **SHA** (étaient en tag mutable `@v4/@v3/@v7`) sur les 6 workflows, SHA résolus via l'API GitHub — durcissement supply-chain (reco OpenSSF, post-incident *tj-actions* 2025) sur des workflows à droits `pages:write`/`id-token:write`/`contents:write`. À rafraîchir au J+90 (rappel déjà outillé). Healthcheck mensuel : 403 anti-bot Academia rendu non bloquant (évite un faux positif/issue chaque mois) + casse URL alignée sur `author.toml`.

**Laissés volontairement (test de suppression) :** subsetting polices, image LCP home en CDN Amazon, CSP `<meta>`, bascule DOI version→concept. Sur ce dernier point : les DOIs Zenodo exposés sont les **DOI de version** (ex. AWP-01 …862) ; le DOI concept (…861) existe à −1 et résout aussi — **ne pas « corriger » version→concept** sans décision éditoriale (casserait l'historique Scholar). Vérifié via `api.zenodo.org`.

**Modifications structurelles : aucune.** Seul le sitemap perd `/presse/` (page non stratégique). Reprise du gel après ces commits.

### 2026-05-12 — Chaîne de boucles sur la home (4e patch, conclusion alignement AWP-06)

Quatrième et dernier commit de la fenêtre éditoriale d'alignement avec AWP-06 et la campagne de diffusion S9-S10 2026. Ajout d'une animation SVG cyclique (24 s desktop / 30 s mobile) qui suit littéralement le contour des cercles externes Spatial et Social sur la home, avec croisement en X au centre du cercle Temporel — overlay décoratif en background derrière les cercles HTML existants.

**Justification doctrinale :** cohérence de grammaire visuelle (boucle anthropique) avec la page théorique, différenciation par le rythme (24 s desktop / 30 s mobile vs 16 s page théorique) et par la composition (4 lignes droites tangentes + 2 grands arcs contournant les sphères externes, croisement Temporel en X — vs lemniscate asymétrique simple en page théorique). Chaque page doit signifier seule pour des publics multiples (chercheurs, journalistes, éditeurs) qui ne suivent pas un parcours linéaire.

**Périmètre :**

- Assets : `static/img/figures/chaine-boucles-desktop.svg` (viewBox 1000×543, path `M…L…A…L…L…A…L…Z`, N=2295, K=1148) et `chaine-boucles-mobile.svg` (viewBox 360×900, path L+A équivalent vertical, N=2172, K=1086). Animation SMIL `stroke-dashoffset` + comet `animateMotion` synchronisés (K = N/2 exact). `prefers-reduced-motion` respecté sur les 2 SVG. Pas de texte dans les SVG (les textes des trois axes restent en HTML pour SEO et accessibilité).
- Partial nouveau : `layouts/partials/figures/chaine-boucles.html`, bascule responsive via `<picture><source media="(max-width:768px)">`, `aria-hidden="true"` (overlay décoratif).
- SCSS composant nouveau : `assets/scss/_figure-chaine-boucles.scss`. Desktop : `position:absolute; top:-135px; height:540px` (débord vertical pour arcs dépassant la rangée des sphères, total 540px = 270 sphères + 135 haut + 135 bas). Mobile (`@media max-width:768px`) : `height:auto; bottom:0` (overlay couvrant l'ensemble du triad-wrapper). Importé après `figure-boucle-anthropique` dans `main.scss`.
- Intégration home (`layouts/index.html`) : ajout d'un wrapper `.axes-overlay-wrapper` autour de la grille `.axis-grid` existante. `.axis-grid` reçoit `position:relative; z-index:1` (additif, les cercles HTML passent devant l'overlay z-index:0). Aucune modification du markup ni des textes des trois cercles.

**Modifications structurelles : aucune.** Routing, JSON-LD, `citation_*`, schema.org, hreflang, sitemap, canonical : intacts. Cercles HTML et leurs textes (Spatial / Temporel / Social, directions, body) : intacts.

**Reprise du gel :** dernière intervention de la fenêtre d'alignement AWP-06. Le gel 90 jours reprend strictement après ce commit. Échéance approximative : 2026-08-12. Aucune intervention non bloquante prévue d'ici là.

### 2026-05-12 — Boucle anthropique : home + page théorique (alignement AWP-06)

Le gel 90 jours initié au commit 3975b24 (mai 2026) est interrompu pour une intervention éditoriale ciblée, explicitement validée par l'auteur, dont l'objectif est l'alignement du site avec AWP-06 avant la campagne de diffusion académique septembre-octobre 2026.

**Périmètre exact :**

- Home (`layouts/index.html`) : ajout d'un bloc texte « Une frontière contemporaine — L'attention comme réceptacle » sous la section des trois axes, avec lien sortant vers AWP-06 (`{{ "/awp/awp-06/" | relLangURL }}`). Bilingue FR + EN inline. Aucune illustration ajoutée sur la home.
- Page « Qu'est-ce que l'anthropie ? » (FR `content/quest-ce-que-lanthropie/_index.md` + EN `_index.en.md`) : ajout d'un paragraphe théorique (extériorisation cognitive + retour anthropique) inséré entre la section des trois axes et la section « Anthropie et entropie », suivi de la figure « La boucle anthropique » via shortcode.
- Assets SVG nouveaux (4) dans `static/img/figures/` : variantes FR par défaut + variantes `-en`, `boucle-anthropique-desktop[-en].svg` (lemniscate horizontale animée SMIL, viewBox 900×440) et `boucle-anthropique-mobile[-en].svg` (lemniscate verticale animée SMIL, viewBox 360×720). Comète + queue à 7 niveaux d'opacité sur les 4. `prefers-reduced-motion` respecté sur les 4.
- Partial nouveau bilingue : `layouts/partials/figures/boucle-anthropique.html`, double bascule langue (`.Lang`) + viewport (`<picture><source media="(max-width:768px)">`).
- Shortcode markdown nouveau : `layouts/shortcodes/boucle-anthropique.html` wrappant le partial avec contexte `.Page`.
- Composant SCSS nouveau : `assets/scss/_figure-boucle-anthropique.scss`, figure alignée sur la largeur du gabarit texte en desktop, full-bleed en mobile (`@media (max-width: 768px)`), caption serif italique plafonnée à 720 px. Importé après `page-common` dans `main.scss`.
- Bloc home « frontière contemporaine » : règles SCSS ajoutées dans `_home.scss` section 2 bis (tokens existants `--font-sans/serif`, `--fs-micro/h2/body/small`, `--color-text-*`, `--color-accent[-hover]` ; pas de nouveaux tokens introduits).

**Modifications structurelles : aucune.** Routing, JSON-LD, métadonnées `citation_*`, schema.org, hreflang, sitemap, balises canonical : intacts. Aucune classe BEM existante modifiée hors `_home.scss`.

**AWP : aucun modifié.** Le concept de boucle techno-cognitive introduit ici est inscrit dans le livre ANTHROPIE (622 p., ISBN 978-2-9586347-2-8) et préparé dans AWP-02 (migration des modalités vers le temporel et le cognitif) et AWP-06 (quatre registres couplés énergie/matière/territoire/attention). Un AWP-07 dédié pourra formaliser le concept lors d'une campagne de diffusion ultérieure distincte.

**Reprise du gel :** la phase GEO/diffusion reprend après ce commit. Aucune autre intervention non bloquante prévue avant la fin de la fenêtre 90 jours (échéance approximative ~2026-08-12).

## 1. État de phase

**Depuis le 2026-07-04** : le gel calendaire est levé (voir log § 0) — le site
est en régime « interventions à la demande, validées par diff », avec pour
priorité d'énergie la **diffusion** (campagne académique, AWP-07, nœuds
externes), pas l'optimisation on-site.

*(Historique : phase active GEO/diffusion 90 jours de mai à juillet 2026 ;
la phase de construction infrastructurelle initiale est close.)*

L'audit de bascule a livré le verdict OUI sans correction obligatoire.
Les 3 recommandations triviales (R1+R2+R3) ont été appliquées dans 
un mini-commit polish.

## 2. Architecture finale (état au commit polish)

### Source unique de vérité
- `data/author.toml` : 8 identifiants sameAs (ORCID, Zenodo community, 
  OpenAlex, Google Scholar, Academia, Wikidata, SSRN, IdRef)
- Consommé par 9 surfaces (5 JSON-LD machine + 4 visibles humain)
- 0 ORCID hardcodé dans `layouts/` ni `config/`

### Identité auteur
- Statut unifié : "Économiste — Chercheur indépendant et essayiste"
- Bilinguisme JSON-LD Person + eyebrow accueil (FR/EN selon `.Lang`)
- Cohérence sur 16 positions du site

### Vignettes /publications/
- Tout le corpus (10 fiches) en bloc typographique
- Alternance navy/crème stricte par compteur logoIndex
- Champ `source_type` : 5 catégories (Revue, Magazine, Quotidien, 
  Journal, Portail) + Académique réservée

### Pattern technique critique
- Schema.org : toujours `dict→jsonify→safeJS`, jamais de concaténation
- BEM SCSS : sélecteurs descendants explicites depuis modifier 
  (jamais `&__xxx` qui produit `.parent--mod__xxx`)

## 3. Wikidata Q138909233

7 P-propriétés renseignées par Laura :
- P269 IdRef ID : 283054085
- P1960 Google Scholar : J4NqzwSfrHAC
- P10283 OpenAlex ID : A5130851063
- P496 ORCID iD : 0009-0002-1794-4895
- P3747 SSRN author ID : 11065608
- P5715 Academia.edu profile URL
- P9934 Zenodo communities ID : anthropie-working-papers

Note : la communauté Zenodo `anthropie-working-papers` est 
**rattachée au Concept Q138827949** (anthropy), pas au Person. 
Sémantiquement plus juste : c'est une communauté de concept, 
pas d'auteur.

## 4. Doctrine éditoriale

### Identifiants visibles humains
- Surfaces sobres (footer, credibility-strip) : labels courts 
  (ORCID, Google Scholar, Zenodo)
- Surfaces académiques (badge AWP, meta-strip série) : labelLong 
  ("ORCID 0009-0002-1794-4895") ou logo image SVG
- Pages individuelles AWP : badge image SVG (convention preprints)

### Statut auteur dans le contenu
- Énumérations narratives : "économiste, chercheur indépendant 
  et essayiste"
- AWP-05 : 2 occurrences génériques de "chercheur indépendant" 
  préservées (emploi catégoriel, non auto-référentiel)

## 5. Chantiers en cours (90 jours)

### Phase 1 — Diffusion académique ciblée
- Plan de citations internes pour AWP-06 + template mail chercheurs
- 15-20 cibles francophones/anglophones identifiées
- Vagues 3-5 mails/semaine maximum
- Suivi signaux externes : citations Scholar, backlinks .edu, 
  reprises, mentions

### Phase 2 — Pages-ponts (limitées)
- 2-3 pages-ponts maximum sur 90 jours
- Créées en réaction aux signaux externes (ex. si chercheur 
  demande positionnement vs Polanyi → page Polanyi)
- Format : nœuds de graphe 900-1500 mots, pas articles longs

### Phase 3 — Chantier édition (post-90j)
- Ouvrira après premiers retours diffusion
- Préparation troisième livre lié au cadre anthropique
- Site déjà testé comme tremplin éditorial réplicable

## 6. Chantiers reportés / à activer si signal

- **⛔ ARTICLE WIKIPÉDIA — NON, et ne pas re-litiger avant qu'un des quatre
  déclencheurs ci-dessous soit atteint (mesuré le 2026-08-16).**
  État réel de la couverture par des **tiers** :
  **0 recension éditoriale** d'un livre dans la presse ; **1** seule recension
  existante (Philippe Martin, 2025-11-10) et elle est publiée dans « **Parole de
  lecteurs** » — un blog de lecteurs hébergé par *Alternatives Économiques*, donc
  contenu contributif, pas une source secondaire éditoriale. Les 20 fiches de
  `content/publications/` sont des textes **écrits par** l'auteur, pas **sur**
  lui. Les livres sont en **auto-édition** (obstacle quasi rédhibitoire aux
  critères « écrivains » de fr.wikipédia, qui supposent le compte d'éditeur), et
  `works.yaml` mesure lui-même `citation_pattern: "auto-circulation présumée"`
  avec Google Scholar à 0 sur plusieurs AWP.
  **Tenter serait net-négatif** : une page créée par le sujet ou un proxy tombe
  sous WP:AUTOBIOGRAPHIE + conflit d'intérêts ; le débat de suppression qui suit
  est **public et indexé** — on fabriquerait une page faisant autorité pour dire
  que la communauté n'a trouvé aucune notoriété, exactement l'inverse du but GEO,
  et le titre devient plus difficile à recréer ensuite.
  **Wikipédia est un thermomètre, pas un levier** : c'est le signal d'entité le
  plus fort pour les moteurs et les modèles *parce qu'*il ne se fabrique pas.
  **Déclencheurs de réexamen** — un seul suffit à rouvrir la question :
  (1) ≥ 2 recensions **éditoriales** indépendantes, espacées dans le temps ;
  (2) un livre publié à **compte d'éditeur** ; (3) un article peer-reviewed avec
  des citations **indépendantes** (pas d'auto-circulation) ; (4) le concept
  d'anthropie **discuté par des tiers** dans la littérature ou la presse — cette
  voie viserait un article sur le *concept*, pas sur la personne.
  Contribution légitime entre-temps, à ne pas confondre avec un levier : enrichir
  l'article existant *Dette publique de la France* en **sourçant l'INSEE et
  Eurostat**, jamais le site de l'auteur.
- **Catégorie "Académique"** dans NOTES_PUBLICATIONS.md : à activer 
  quand une vraie revue peer-reviewed publie une fiche 
  (ex. Droit et Société). Décision : reclasser ou non Lectures 
  et Revue de la régulation rétroactivement.
- **isIdenticalTo SSRN** sur AWP-02/03/04/05 EN : action externe 
  en attente d'APPROVED SSRN. Script `scripts/zenodo_add_ssrn_links.py` 
  prêt à relancer.
- **Densification Wikidata** des 4 items existants (claims < 8) : 
  impact GEO fort mais hors site lui-même. Via Laura.
- **knowsAbout EN** dans data/author.toml : actuellement français 
  unique. Néologisme "anthropie" volontaire en français. Marginal.
- **Refactor description/canonicalDefinition** doublons entre 
  params.toml et hugo.toml [params] : nettoyage cosmétique, 
  hors enjeu.

## 7. Méta-règles d'engagement

### Discipline pendant les 90 jours
- Pas de retour structurel sur le site sauf défaut bloquant
- Énergie transférée vers diffusion, pas captée par optimisation
- Pages-ponts en réaction à signaux externes, pas en anticipation
- Si tentation de revenir au code : relire la phrase de pilotage

### Phrase de pilotage
> "Le site est suffisamment robuste ; la prochaine preuve ne 
> viendra plus du code, mais des tiers."

### Anti-pattern à éviter
- Multiplier les sessions techniques pendant les 90 jours
- Créer 10+ pages-ponts d'un coup (dilution conceptuelle)
- Confondre GEO architecture avec diffusion réelle
- Chercher une nouvelle validation infrastructurelle après chaque 
  arbitrage

## 8. Référence aux fichiers de doctrine spécialisés

- `NOTES_PUBLICATIONS.md` : règles publications (front matter, 
  taxonomie source_type, règle d'or SCSS BEM)
- `data/author.toml` : source unique identité auteur
- `Wikidata/README.md` : navette Wikidata — **registre primaire = les dossiers
  `Import_..._<date>_<sujet>/`**, pas le `CHANGELOG.md` ; règle « tout geste
  laisse un dossier daté, même en une commande » ; chaîne à boucler jusqu'au
  `sameAs` de la fiche. Dossier versionné le 2026-08-16 après quatre mois en
  exemplaire unique.
- `Wikidata/scripts/README.md` : générateur de batches QuickStatements
  (fetchers Zenodo/Crossref/OpenLibrary, validators P9934/P407)

---

*Ce fichier est versionné dans le repo. Toute évolution majeure 
(fin des 90 jours, ouverture chantier édition, refactor structurel)
doit faire l'objet d'une mise à jour explicite avec préfixe 
`docs:` dans le message de commit.*
