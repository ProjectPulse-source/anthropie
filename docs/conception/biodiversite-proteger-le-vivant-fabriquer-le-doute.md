# Fiche de conception — Biodiversité : protéger le vivant, fabriquer le doute (escale 233, en accès libre)

Page : `/biodiversite-proteger-le-vivant-fabriquer-le-doute/` (FR seul, comme la collection) · ouverte le 2026-12-08 · créée par `creer_escale.py` sur le modèle de la
collection (`CLAUDE.md` du site) ; la fiche de la page pilote (`flaubert-le-pourfendeur-des-idees-recues.md`) porte la forme commune.

## Étude préalable

### Motif d'admission

Diffusion éditoriale (une escale entière de *L'Odyssée des idées*, en vente en français) ; consolidation de l'autorité
thématique (domaine « environnement|histoire-idees » de la carte des compétences) ; utilité documentaire pour les relais nommés ci-dessous.

### Demande, publics et relais

Relais : 7 organismes des campagnes dont le raccord cite l'escale (parmi eux, Loiret nature environnement et la Société d'histoire naturelle de la Moselle) (inventaire du 08/12, `ESCALES_ACCES_LIBRE_2026-12-08\INVENTAIRE\inventaire_escales.csv`) ; la
page sert dans la réponse à un accord. Demande de recherche : non mesurée avant publication. Publics : membres des
sociétés savantes et associations concernées, enseignants, lecteurs curieux (non vérifié).

### Domaine et compétence

Ligne « Énergie, climat, matières » de la carte des compétences ; statut inchangé (une escale
n'établit pas une spécialité). Production reliée : *L'Odyssée des idées* (fiche du livre, rubrique « Escales »).

## Forme

`corpus`, grille de la collection : texte du livre jamais réécrit, écrit par le générateur depuis l'EPUB, retrouvé mot
pour mot dans l'intérieur imprimé (p. 624-626) ; date repère ; renvois du livre ; sources et repères ; citer ou
reproduire ; lien vers le livre ; formule C.

## Fiche de conception

### Question centrale

Que dit l'escale « Biodiversité : protéger le vivant, fabriquer le doute », et peut-on la lire, la citer et la transmettre telle que le livre la publie ?

### Enjeu

Pour les relais, un texte signé à lire, transmettre ou reproduire ; pour l'auteur, un texte du livre en accès libre,
attribué et citable.

### Croyance initiale

Celle que l'escale discute ; la page n'y ajoute rien.

### Découverte principale

Celle de l'escale, dans les termes du livre.

### Mécanisme explicatif

Celui de l'escale ; la page n'y ajoute rien.

### Preuve décisive

Le texte du livre (EPUB en vente, intérieur imprimé p. 624-626) ; citations vérifiées à la source (voir « Sources et
repères » de la page).

### Pouvoir discriminant

Sans objet : aucune donnée ni figure ; la page publie un texte, contrôlé mot pour mot.

### Limite

Français seulement ; aucune spécialité revendiquée ; ce que dit l'escale reste le choix de l'auteur.

### Valeur finale

Un texte d'auteur lisible sans compte, imprimable, citable, reproductible avec mention de la source.

### Singularité

Le texte intégral d'une escale, avec ses repères et sa manière de le citer, absent de la fiche du livre.

### Raccords

Retenu : le livre (référence, rubrique « Escales », `isPartOf`), et /decouplage-energie-croissance/ (Pour aller plus loin).
Écartés : la définition de l'anthropie, les working papers, les escales renvoyées (sans page : renvoi en texte).
Retenus d'office (point 7 du modèle) : l'exemplaire de consultation (ligne de `escale-reference`) ; les liens
entrants de la fiche du livre, de la page de l'exemplaire offert et des pages partenaires. Lien retour : depuis `/decouplage-energie-croissance/` (« Pour aller plus loin », nature de la page cible : la page mesure aujourd'hui la question que *Halte à la croissance ?* posait en 1972).

## Fiche D0

Dans `D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md` : reprise ou citation attribuée par un tiers ; relevés
J+7, J+14, J+31, J+90 et six mois, comme la page pilote.

## Étapes de la méthode

- Choix de l'escale : Choisie le 08/12/2026 : la 248 (archéologie, dont le partenaire a accepté) attend la vérification de deux formules attribuées à James C. Scott et à Jean-Paul Demoule (recherche plein texte de Google Books hors quota ce jour) ; 7 relais (associations de protection de la nature), aucune citation dans le texte, domaine « Énergie, climat, matières » ; prolonge la page « L'économie mondiale se découple-t-elle de l'énergie ? ».
- Texte de l'EPUB retrouvé mot pour mot dans l'intérieur imprimé (p. 624-626) : fait (2026-12-08, `creer_escale.py`).
- Citations vérifiées à la source : sans objet dans le texte (aucune citation entre guillemets) ; références de la page lues
  le 08/12/2026 : article premier et date de la Convention dans le texte français du secrétariat, titres des règlements
  européens dans Cellar (`D:\PRO\06_PROMOTION\ESCALES_ACCES_LIBRE_2026-12-08\VERIFICATION_233\`).
- Relecture du chapeau, de la description et des sources (l'instantané l'atteste) : fait (08/12/2026).
- Chaîne `chaine_escale.py` (texte et PDF, carte, build de la CI, instantané, `check-all --ci`, liens, dates, témoin,
  recette 320-1600 px, recette de la formule C, maquette) : fait (08/12/2026), toutes étapes à 0 défaut.
- Panel de lecteurs, vérification contradictoire, gate éditorial : non fait (texte du livre publié, jamais réécrit ;
  la page n'ajoute qu'un appareil documentaire relu).
- Lien retour depuis la page du site qui prolonge l'escale (point 7 du modèle) : fait (08/12/2026), depuis
  `/decouplage-energie-croissance/` ; liens entrants automatiques vérifiés sur la page « Offrir un livre de culture générale ».
- Maquette transmise à l'auteur : fait (08/12/2026) ; « pousse » : fait (08/12/2026, site `57dcbcdf`) ; témoin sur la page
  servie : fait (1 073 mots identiques à l'EPUB ; PDF, carte et vignette servis identiques au dépôt ; balisage `Chapter` →
  `isPartOf` ; liens vérifiés depuis le découplage, la page « offrir », la fiche du livre, une page partenaire, `/ressources/`
  et `llms.txt`) ; carte des compétences : fait (08/12/2026, ligne « Énergie, climat, matières »).
