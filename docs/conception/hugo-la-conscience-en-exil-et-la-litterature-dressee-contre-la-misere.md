# Fiche de conception — Hugo, la conscience en exil et la littérature dressée contre la misère (escale 136, en accès libre)

Page : `/hugo-la-conscience-en-exil-et-la-litterature-dressee-contre-la-misere/` (FR seul, comme la collection) · ouverte le 2026-12-09 · créée par `creer_escale.py` sur le modèle de la
collection (`CLAUDE.md` du site) ; la fiche de la page pilote (`flaubert-le-pourfendeur-des-idees-recues.md`) porte la forme commune.

## Étude préalable

### Motif d'admission

Diffusion éditoriale (une escale entière de *L'Odyssée des idées*, en vente en français) ; consolidation de l'autorité
thématique (domaine « histoire-idees|langue-litterature » de la carte des compétences) ; utilité documentaire pour les relais nommés ci-dessous.

### Demande, publics et relais

Relais : 2 organismes des campagnes dont le raccord cite l'escale (la Société des amis de la cathédrale de Strasbourg et Theys patrimoine) (inventaire du 08/12, `ESCALES_ACCES_LIBRE_2026-12-08\INVENTAIRE\inventaire_escales.csv`) ; la
page sert dans la réponse à un accord. Demande de recherche : non mesurée avant publication. Publics : membres des
sociétés savantes et associations concernées, enseignants, lecteurs curieux (non vérifié).

### Domaine et compétence

Ligne « Histoire des idées, langue et culture générale » de la carte des compétences ; statut inchangé (une escale
n'établit pas une spécialité). Production reliée : *L'Odyssée des idées* (fiche du livre, rubrique « Escales »).

## Forme

`corpus`, grille de la collection : texte du livre jamais réécrit, écrit par le générateur depuis l'EPUB, retrouvé mot
pour mot dans l'intérieur imprimé (p. 355-357) ; date repère ; renvois du livre ; sources et repères ; citer ou
reproduire ; lien vers le livre ; formule C.

## Fiche de conception

### Question centrale

Que dit l'escale « Hugo, la conscience en exil et la littérature dressée contre la misère », et peut-on la lire, la citer et la transmettre telle que le livre la publie ?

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

Le texte du livre (EPUB en vente, intérieur imprimé p. 355-357) ; citations vérifiées à la source (voir « Sources et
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

Retenu : le livre (référence, rubrique « Escales », `isPartOf`), et /citations-celebres-verifiees/ (Pour aller plus loin).
Écartés : la définition de l'anthropie, les working papers, les escales renvoyées (sans page : renvoi en texte).
Retenus d'office (point 7 du modèle) : l'exemplaire de consultation (ligne de `escale-reference`) ; les liens
entrants de la fiche du livre, de la page de l'exemplaire offert et des pages partenaires. Lien retour : depuis `/citations-celebres-verifiees/` (« Pour aller plus loin », première destination, nature de la page cible : la page relit les citations prêtées à Hugo).

## Fiche D0

Dans `D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md` : reprise ou citation attribuée par un tiers ; relevés
J+7, J+14, J+31, J+90 et six mois, comme la page pilote.

## Étapes de la méthode

- Choix de l'escale : Choisie le 09/12/2026 : ses huit citations, confirmées par une vérification externe, ont été relues à la source (Wikisource) ; elle prolonge la page « Citations célèbres : qu'ont vraiment écrit Hugo, Voltaire, Molière, La Fontaine et Wilde ? » ; la 248 attend encore la source d'une formule attribuée à Jean-Paul Demoule.
- Texte de l'EPUB retrouvé mot pour mot dans l'intérieur imprimé (p. 355-357) : fait (2026-12-09, `creer_escale.py`).
- Citations vérifiées à la source : fait (09/12/2026) ; huit passages retrouvés mot pour mot dans Wikisource (discours du
  17 juillet 1851, « Ultima verba », déclaration du 18 août 1859, préfaces des *Misérables*, éditions de 1862 et de 1908, et
  d'*Hernani*), après une vérification externe arbitrée (`D:\CONTRE_EXPERTISE\2026-12-08_ESCALES\VERIFICATIONS_2026-12-09\`) ;
  pièces : `D:\PRO\06_PROMOTION\ESCALES_ACCES_LIBRE_2026-12-08\VERIFICATION_136\`.
- Relecture du chapeau, de la description et des sources (l'instantané l'atteste) : fait (09/12/2026).
- Chaîne `chaine_escale.py` (texte et PDF, carte, build de la CI, instantané, `check-all --ci`, liens, dates, témoin,
  recette 320-1600 px, recette de la formule C, maquette) : fait (09/12/2026), toutes étapes à 0 défaut (premier passage
  arrêté : page datée dans le futur, absente du build ; garde posée dans `creer_escale.py`).
- Panel de lecteurs, vérification contradictoire, gate éditorial : non fait (texte du livre publié, jamais réécrit ;
  la page n'ajoute qu'un appareil documentaire relu).
- Lien retour (point 7 du modèle) : fait (09/12/2026), depuis `/citations-celebres-verifiees/` (première destination de
  « Pour aller plus loin ») ; liens entrants automatiques.
- Maquette écrite (09/12/2026) ; mise en ligne demandée par l'auteur le même jour : faite (site `40761ee5`) ; témoin sur la
  page servie : fait (1 172 mots identiques à l'EPUB ; PDF, carte et vignette identiques au dépôt ; balisage `Chapter` →
  `isPartOf` ; liens vérifiés depuis les citations, la page « offrir », la fiche du livre, une page partenaire,
  `/ressources/` et `llms.txt`) ; carte des compétences : fait (09/12/2026).
