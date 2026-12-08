# Fiche de conception — Gutenberg : la pensée rendue reproductible (escale 58, en accès libre)

Page : `/gutenberg-la-pensee-rendue-reproductible/` (FR seul, comme la collection) · ouverte le 2026-12-08 · créée par `creer_escale.py` sur le modèle de la
collection (`CLAUDE.md` du site) ; la fiche de la page pilote (`flaubert-le-pourfendeur-des-idees-recues.md`) porte la forme commune.

## Étude préalable

### Motif d'admission

Diffusion éditoriale (une escale entière de *L'Odyssée des idées*, en vente en français) ; consolidation de l'autorité
thématique (domaine « histoire-idees » de la carte des compétences) ; utilité documentaire pour les relais nommés ci-dessous.

### Demande, publics et relais

Relais : 6 organismes des campagnes dont le raccord cite l'escale (parmi eux, les Amis du musée de l'imprimerie et les Amis de la BnF) (inventaire du 08/12, `ESCALES_ACCES_LIBRE_2026-12-08\INVENTAIRE\inventaire_escales.csv`) ; la
page sert dans la réponse à un accord. Demande de recherche : non mesurée avant publication. Publics : membres des
sociétés savantes et associations concernées, enseignants, lecteurs curieux (non vérifié).

### Domaine et compétence

Ligne « Histoire des idées, langue et culture générale » de la carte des compétences ; statut inchangé (une escale
n'établit pas une spécialité). Production reliée : *L'Odyssée des idées* (fiche du livre, rubrique « Escales »).

## Forme

`corpus`, grille de la collection : texte du livre jamais réécrit, écrit par le générateur depuis l'EPUB, retrouvé mot
pour mot dans l'intérieur imprimé (p. 164-166) ; date repère ; renvois du livre ; sources et repères ; citer ou
reproduire ; lien vers le livre ; formule C.

## Fiche de conception

### Question centrale

Que dit l'escale « Gutenberg : la pensée rendue reproductible », et peut-on la lire, la citer et la transmettre telle que le livre la publie ?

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

Le texte du livre (EPUB en vente, intérieur imprimé p. 164-166) ; citations vérifiées à la source (voir « Sources et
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

Retenu : le livre (référence, rubrique « Escales », `isPartOf`), et /comment-lecriture-a-transforme-la-pensee/ (Pour aller plus loin).
Écartés : la définition de l'anthropie, les working papers, les escales renvoyées (sans page : renvoi en texte).
- **Retenu (08/12/2026) — l'exemplaire de consultation** : « Journalistes, enseignants, chercheurs, responsables publics ou associatifs : un exemplaire de consultation du livre vous est offert. » (ligne de l'organe `escale-reference`, sans couverture ni bouton ; règle du 02/10/2026, toute ressource le propose). **Liens entrants** : la fiche du livre, la page de l'exemplaire offert et les cartes des pages partenaires listent les escales publiées (`partials/escales-du-livre.html`). Lien retour de `/comment-lecriture-a-transforme-la-pensee/` : « …Gutenberg, dont l'escale se lit en accès libre. »

## Fiche D0

Dans `D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md` : reprise ou citation attribuée par un tiers ; relevés
J+7, J+14, J+31, J+90 et six mois, comme la page pilote.

## Étapes de la méthode

- Choix de l'escale : Choisie le 08/12/2026 comme la plus pertinente pour les sociétés savantes et clubs : 6 relais ciblés, une seule citation (Hugo), vérifiée ; prolonge la page « Comment l'écriture a-t-elle transformé la pensée ? ».
- Texte de l'EPUB retrouvé mot pour mot dans l'intérieur imprimé (p. 164-166) : fait (08/12/2026, `creer_escale.py`).
- Citation vérifiée à la source : fait (08/12/2026) ; « Ceci tuera cela », Victor Hugo, *Notre-Dame de Paris*, livre V,
  chapitre II, texte de l'édition de 1844 lu sur Wikisource (pièces : `D:\PRO\06_PROMOTION\ESCALES_ACCES_LIBRE_2026-12-08\VERIFICATION_58\`).
- Relecture du chapeau, de la description et des sources : fait (08/12/2026) ; instantané dans `docs/relectures/`.
- Chaîne `chaine_escale.py` : fait (08/12/2026) ; `check-all --ci` à 0 (après deux insécables corrigées dans les
  sources), liens et dates conformes, témoin de la page construite identique à l'EPUB (1 092 mots), recette 320-1600 px
  sans écart, recette de la formule C sans défaut, maquette HTML écrite.
- Panel de lecteurs, vérification contradictoire, gate éditorial : non fait (texte du livre publié, jamais réécrit ;
  la page n'ajoute qu'un appareil documentaire relu).
- Maquette transmise à l'auteur : fait (08/12/2026) ; « pousse » : fait (08/12/2026, site `b2e8b0e6`) ; témoin sur la page
  servie : fait (1 092 mots identiques à l'EPUB ; PDF, carte et vignette servis identiques au dépôt ; balisage `Chapter`
  → `isPartOf` présent ; carte dans `/ressources/`, ligne dans `llms.txt`) ; carte des compétences : fait (08/12/2026).
