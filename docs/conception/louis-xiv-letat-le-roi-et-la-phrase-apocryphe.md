# Fiche de conception — Louis XIV : l’État, le roi et la phrase apocryphe (escale 78, en accès libre)

Page : `/louis-xiv-letat-le-roi-et-la-phrase-apocryphe/` (FR seul, comme la collection) · ouverte le 2026-12-16 · créée par `creer_escale.py` sur le modèle de la
collection (`CLAUDE.md` du site) ; la fiche de la page pilote (`flaubert-le-pourfendeur-des-idees-recues.md`) porte la forme commune.

## Étude préalable

### Motif d'admission

Diffusion éditoriale (une escale entière de *L'Odyssée des idées*, en vente en français) ; consolidation de l'autorité
thématique (domaine « histoire-idees » de la carte des compétences) ; utilité documentaire pour les relais nommés ci-dessous.

### Demande, publics et relais

Relais : 1 organisme des campagnes dont le raccord cite l'escale (Le Vieux Marly, proposition de lecture du 3 décembre 2026, sans réponse : relais non acquis) (inventaire du 08/12, `ESCALES_ACCES_LIBRE_2026-12-08\INVENTAIRE\inventaire_escales.csv`) ; la
page sert dans la réponse à un accord. Demande de recherche, mesurée par un témoin : article « Louis XIV », 866 063 consultations en douze mois, 3e des 250 escales (`ESCALES_ACCES_LIBRE_2026-12-08\DEMANDE\demande_wikipedia.csv`, consultations humaines de l'article Wikipédia en français, décembre 2025-novembre 2026) ; article de la phrase « L'État, c'est moi », médiane de 1 086 consultations par mois (arbitrage PRO-20261216-052543, décision 2). Une consultation de Wikipédia ne dit pas qu'un lecteur cherche ce texte : elle situe le sujet. Publics : membres des
sociétés savantes et associations concernées, enseignants, lecteurs curieux (non vérifié).

### Domaine et compétence

Ligne « Histoire des idées, langue et culture générale » de la carte des compétences ; statut inchangé (une escale
n'établit pas une spécialité). Production reliée : *L'Odyssée des idées* (fiche du livre, rubrique « Escales »).

## Forme

`corpus`, grille de la collection : texte du livre jamais réécrit, écrit par le générateur depuis l'EPUB, retrouvé mot
pour mot dans l'intérieur imprimé (p. 216-218) ; date repère ; renvois du livre ; sources et repères ; citer ou
reproduire ; lien vers le livre ; formule C.

## Fiche de conception

### Question centrale

Que dit l'escale « Louis XIV : l’État, le roi et la phrase apocryphe », et peut-on la lire, la citer et la transmettre telle que le livre la publie ?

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

Le texte du livre (EPUB en vente, intérieur imprimé p. 216-218) ; citations vérifiées à la source (voir « Sources et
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

Retenu : le livre (référence, rubrique « Escales », `isPartOf`), et /le-pouvoir-de-machiavel-a-foucault/ (Pour aller plus loin).
Écartés : la définition de l'anthropie, les working papers, les escales renvoyées (sans page : renvoi en texte).
Retenus d'office (point 7 du modèle) : l'exemplaire de consultation (ligne de `escale-reference`) ; les liens
entrants de la fiche du livre, de la page de l'exemplaire offert et des pages partenaires. Lien retour : depuis `/le-pouvoir-de-machiavel-a-foucault/` (section « 1655 · Louis XIV », ligne « Dans le livre » : le nom de l'escale devient le lien ; la page pose la même question et cite les mêmes sources) — à poser avec la mise en ligne.

## Fiche D0

Dans `D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md` : reprise ou citation attribuée par un tiers ; relevés
J+7, J+14, J+31, J+90 et six mois, comme la page pilote.

## Étapes de la méthode

- Choix de l'escale : Choisie le 16/12/2026 par l'auteur (lot « phrases et reconnaissance », arbitrages PRO-20261216-052543 et PRO-20261216-062706) : la question « Louis XIV a-t-il dit “L'État, c'est moi” ? » est cherchée ; les deux paroles du texte ont été relues à la source (Voltaire, Duclos, Dangeau) ; prolonge la page « Le pouvoir, de Machiavel à Foucault », qui pose la même question.
- Texte de l'EPUB retrouvé mot pour mot dans l'intérieur imprimé (p. 216-218) : fait (2026-12-16, `creer_escale.py`).
- Citations vérifiées à la source : fait le 16/12/2026 (Voltaire, *Siècle de Louis XIV*, ch. 25 ; Duclos, *Mémoires secrets*, 1791, plus ancienne attestation imprimée repérée de la formule ; Dangeau, mémoire publié au *Journal*, t. XVI, p. 128) ; pièces et verdicts : `D:\PRO\06_PROMOTION\ESCALES_ACCES_LIBRE_2026-12-08\VERIFICATION_78\`. Le texte tient ; aucune correction.
- Relecture du chapeau, de la description et des sources (l'instantané l'atteste) : fait le 16/12/2026, avant la chaîne (instantané `docs/relectures/`).
- Chaîne `chaine_escale.py` : fait le 16/12/2026 (texte et PDF, carte et vignettes, build de la CI, typographie, balisage visible, instantané, `check-all --ci` à 0, liens, dates, témoin mot à mot de la page construite, recette 320-1600 px, recette de la formule C à 0 défaut, maquette `D:\PRO\06_PROMOTION\MAQUETTES_ESCALE_FLAUBERT_2026-12-08\`).
- Panel de lecteurs, vérification contradictoire, gate éditorial : non fait (texte du livre publié, jamais réécrit ;
  la page n'ajoute qu'un appareil documentaire relu), sauf décision contraire de l'auteur.
- Lien retour depuis la page du site qui prolonge l'escale (point 7 du modèle) : fait le 16/12/2026, depuis `/le-pouvoir-de-machiavel-a-foucault/` (nom de l'escale dans la ligne « Dans le livre », texte visible inchangé ; lien constaté sur la page servie).
- Maquette montrée à l'auteur, « commite et publie » (16/12/2026), site `9d597371`, déploiement 49750146662 réussi ; témoin sur la page servie : texte identique à l'EPUB mot pour mot, titre pour les moteurs et PDF servis, contre-épreuve en échec sur une autre page ; ligne de `static/llms.txt` ; carte des compétences : fait (16/12/2026, ligne « Histoire des idées »).
