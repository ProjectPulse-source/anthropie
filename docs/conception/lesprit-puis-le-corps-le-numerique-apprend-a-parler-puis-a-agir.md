# Fiche de conception — L’esprit, puis le corps : le numérique apprend à parler, puis à agir (escale 250, en accès libre)

Page : `/lesprit-puis-le-corps-le-numerique-apprend-a-parler-puis-a-agir/` (FR seul, comme la collection) · ouverte le 2026-12-09 · créée par `creer_escale.py` sur le modèle de la
collection (`CLAUDE.md` du site) ; la fiche de la page pilote (`flaubert-le-pourfendeur-des-idees-recues.md`) porte la forme commune.

## Étude préalable

### Motif d'admission

Diffusion éditoriale (une escale entière de *L'Odyssée des idées*, en vente en français) ; consolidation de l'autorité
thématique (domaine « numerique|histoire-idees » de la carte des compétences) ; utilité documentaire pour les relais nommés ci-dessous.

### Demande, publics et relais

Relais : aucun organisme des campagnes ne cite cette escale ; elle sert le domaine « Intelligence artificielle et société » de la carte des compétences et le dossier du site qui la cite (inventaire du 08/12, `ESCALES_ACCES_LIBRE_2026-12-08\INVENTAIRE\inventaire_escales.csv`) ; la
page sert dans la réponse à un accord. Demande de recherche : non mesurée avant publication. Publics : membres des
sociétés savantes et associations concernées, enseignants, lecteurs curieux (non vérifié).

### Domaine et compétence

Ligne « Intelligence artificielle et société » de la carte des compétences ; statut inchangé (une escale
n'établit pas une spécialité). Production reliée : *L'Odyssée des idées* (fiche du livre, rubrique « Escales »).

## Forme

`corpus`, grille de la collection : texte du livre jamais réécrit, écrit par le générateur depuis l'EPUB, retrouvé mot
pour mot dans l'intérieur imprimé (p. 667-670) ; date repère ; renvois du livre ; sources et repères ; citer ou
reproduire ; lien vers le livre ; formule C.

## Fiche de conception

### Question centrale

Que dit l'escale « L’esprit, puis le corps : le numérique apprend à parler, puis à agir », et peut-on la lire, la citer et la transmettre telle que le livre la publie ?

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

Le texte du livre (EPUB en vente, intérieur imprimé p. 667-670) ; citations vérifiées à la source (voir « Sources et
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

Retenu : le livre (référence, rubrique « Escales », `isPartOf`), et /intelligence-artificielle-et-societe/ (Pour aller plus loin).
Écartés : la définition de l'anthropie, les working papers, les escales renvoyées (sans page : renvoi en texte).
Retenus d'office (point 7 du modèle) : l'exemplaire de consultation (ligne de `escale-reference`) ; les liens
entrants de la fiche du livre, de la page de l'exemplaire offert et des pages partenaires. Lien retour : depuis `/intelligence-artificielle-et-societe/` (FR et EN), dans la phrase qui cite déjà « la dernière escale de L'Odyssée des idées ».

## Fiche D0

Dans `D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md` : reprise ou citation attribuée par un tiers ; relevés
J+7, J+14, J+31, J+90 et six mois, comme la page pilote.

## Étapes de la méthode

- Choix de l'escale : Choisie le 09/12/2026 comme sixième et dernière escale de la collection : dernière escale du livre, territoire de l'intelligence artificielle absent de la collection, écho à Gutenberg (la machine qui reproduisait le texte, puis celle qui le produit), déjà citée par le dossier « Intelligence artificielle et société ».
- Texte de l'EPUB retrouvé mot pour mot dans l'intérieur imprimé (p. 667-670) : fait (2026-12-09, `creer_escale.py`).
- Citations vérifiées à la source : fait (09/12/2026). Une seule citation, la réplique d'ouverture, produite par
  ChatGPT : sans autre source que le livre, et dite telle dans « Sources et repères ». Repères lus : Turing 1950
  (Crossref, DOI 10.1093/mind/LIX.236.433) ; proposition de Dartmouth du 31 août 1955 et ses quatre signataires (notice
  d'*AI Magazine*, vol. 27, n° 4, 2006) ; *R.U.R.* publiée en 1920 (Wikisource tchèque). Non retrouvé en ligne : le
  texte de Čapek attribuant le mot à son frère Josef (*Lidové noviny*, 1933, selon la tradition) ; la phrase du livre
  reste telle quelle, la page ne l'appuie d'aucune référence. Pièces : `06_PROMOTION\ESCALES_ACCES_LIBRE_2026-12-08\VERIFICATION_250\`.
- Relecture du chapeau, de la description et des sources : fait (09/12/2026). Chapeau corrigé : il faisait finir l'escale
  sur la question démocratique, qui vient trois paragraphes avant la fin (l'escale se referme sur la question du
  *Guépard*) ; « le nom d'intelligence artificielle » devenu « l'expression ». Instantané refait par la chaîne.
- Chaîne `chaine_escale.py` (texte et PDF, carte, build de la CI, instantané, `check-all --ci`, liens, dates, témoin,
  recette 320-1600 px, recette de la formule C, maquette) : fait (09/12/2026), toutes étapes vertes. Première passe
  arrêtée par le témoin du PDF (« ᵉ » de « XXᵉ » absent de Georgia) : `generer_extrait.py` corrigé (espace fine
  insécable, exposants, police de secours), les cinq PDF déjà publiés refaits. Carte renommée `og-texte-esprit-corps.jpg` :
  le nom « ia » écrasait la carte du dossier IA (rétablie ; doublons désormais refusés).
- Panel de lecteurs, vérification contradictoire, gate éditorial : non fait (texte du livre publié, jamais réécrit ;
  la page n'ajoute qu'un appareil documentaire relu), sauf décision contraire de l'auteur.
- Lien retour depuis la page du site qui prolonge l'escale, s'il y a relation (point 7 du modèle) : fait (09/12/2026),
  depuis `/intelligence-artificielle-et-societe/` (FR et EN), dans la phrase qui cite l'escale (pages corrigées au passage :
  667-670 et non 667-668) ; les liens entrants (fiche du livre, exemplaire offert, pages partenaires) sont automatiques.
- Maquette montrée à l'auteur, « pousse », témoin sur la page servie, carte des compétences : fait (09/12/2026).
  « Pousse » de l'auteur ; site `2123ad96`, déploiement 48356287926 (portes bloquantes et contrôle de fumée verts).
  Version servie attestée : texte = EPUB (1 589 mots), PDF et cartes servis identiques aux fichiers déposés, aucune
  coupure fautive, dossier IA corrigé servi (FR, EN), balisage visible sain. Ligne IA de la carte des compétences et
  ligne de `llms.txt` écrites le même jour.
