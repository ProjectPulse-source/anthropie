# Fiche de conception — Flaubert : le pourfendeur des idées reçues (escale 141 de *L'Odyssée des idées*, en accès libre)

Page : `/flaubert-le-pourfendeur-des-idees-recues/` (FR seul : le livre n'a pas d'édition anglaise et traduire l'escale
serait la réécrire ; exclusion déclarée par `lang_repli`) · ouverte le 2026-12-08 · commande `/escales-acces-libre` de
`D:\PRO` ; arbitrage `D:\CONTRE_EXPERTISE\2026-12-08_ESCALES\ESCALES-01_arbitrage_2026-12-08.md` ; chantier
`D:\PRO\06_PROMOTION\ESCALES_ACCES_LIBRE_2026-12-08\` (vérification des citations, générateur, inventaire).

Page pilote d'une forme neuve : le texte intégral d'une escale du livre publié, à adresse permanente, avec son PDF.
Elle ne remplace pas la page de notion (`/tabula-rasa-locke/`, texte neuf tiré d'une escale) : deux formats, deux
usages (arbitrage du 08/12, D2).

## Étude préalable

### Motif d'admission

- **Diffusion éditoriale** : la page donne à lire une escale entière de *L'Odyssée des idées*, en vente en français
  (broché et Kindle, Amazon.fr) ; le lecteur juge la voix du livre sur pièce. Le lien vers le livre reste discret, sans
  prix ni couverture (arbitrage du 08/12 ; risque de lecture promotionnelle nommé au dossier, § 7).
- **Consolidation de l'autorité thématique** : domaine « Histoire des idées, langue et culture générale » de la carte
  des compétences (statut *sous-reconnue*, liaison *partielle*, carte du 04/12) ; la page y ajoute un texte de l'auteur
  en accès libre, attribué et citable, relié au livre et à une page du domaine.
- **Utilité documentaire** : l'association des Amis de Flaubert et de Maupassant peut transmettre le lien à ses
  membres ou reproduire le texte, avec mention de la source (accord du 07/12/2026).

### Demande, publics et relais

- **Publics** : les membres d'une société d'amis d'un écrivain, lecteurs de Flaubert ; le lecteur qui cherche ce
  qu'est le *Dictionnaire des idées reçues* ; enseignants et élèves de lettres (non vérifié : aucune requête relevée).
- **Demande** : qualitative et documentée. Le 07/12/2026, l'association des Amis de Flaubert et de Maupassant a
  accepté l'offre de livres et demandé un texte de présentation (« Oui, nous voulons bien un texte de présentation » :
  relevé des réponses du 08/12, `06_PROMOTION\REPONSES_COURRIELS\`, fil 2) ; l'escale lui donne un texte de l'auteur sur
  l'écrivain qu'elle défend. Demande de recherche : non mesurée (le site n'a aucune page sur Flaubert, donc aucune
  impression à relever avant publication).
- **Questions de découverte** (sans le nom de l'auteur) : « Que dit le Dictionnaire des idées reçues de Flaubert ? » ;
  « Qu'est-ce qu'une idée reçue chez Flaubert ? » ; « Pourquoi Flaubert recueillait-il les lieux communs ? » ; en
  anglais, "What is Flaubert's Dictionary of Received Ideas about?", "What did Flaubert mean by received ideas?" : sans
  page anglaise, la page ne peut répondre qu'en français (limite déclarée).
- **Relais nommés** : les Amis de Flaubert et de Maupassant (réponse du fil 2 avec l'adresse de la page). Ensuite,
  dans la réponse à un accord seulement, les associations dont le raccord cite une escale (une quinzaine, arbitrage
  REPONSES-0812-02). Une campagne « texte en accès libre » vers des relais spécialisés (études flaubertiennes,
  enseignants, bibliothèques) relève d'une décision de l'auteur, non prise : aucun autre envoi n'est prévu.

### Domaine et compétence

- **Ligne de la carte** : « Histoire des idées, langue et culture générale » (`histoire-idees`, `langue-litterature`) ;
  statut avant la page : sous-reconnue ; liaison constatée : partielle (les pages du domaine renvoient à *L'Odyssée des
  idées*, peu entre elles).
- **Productions reliées par la page** : *L'Odyssée des idées* (lien vers la fiche du livre ; la fiche relie la page en
  retour par `ressource.livres`) ; `/citations-celebres-verifiees/` (« Pour aller plus loin », motif aux raccords).
- **Écartée** : `/tabula-rasa-locke/`, tirée du même livre et déjà reliée par sa fiche ; un second lien ferait catalogue.
- **Ce que la page n'établit pas** : une spécialité flaubertienne (arbitrage du 08/12 ; règle de reconnaissance des
  territoires du 04/12, `data/author.toml`). Aucun `knowsAbout` nouveau.

## Forme

`corpus` : la page publie une entrée d'un corpus, le texte d'une escale du livre, sans rien démontrer. Critères
`corpus`, un par ligne :

- **grille uniforme** : titre, signature, ligne de l'escale (livre, numéro, édition), date repère expliquée, texte
  intégral, renvois du livre, références, manière de citer, reproduction libre ; mêmes champs, même ordre pour toute
  escale publiée ensuite (organe `escale-reference`, front matter `ressource.extrait`) ;
- **entrée datée et sourcée** : date repère 1875 expliquée (« pas une date de publication ») ; référence du livre avec
  ISBN et pages de l'édition imprimée (368-370) ;
- **fidélité au livre publié** : texte lu dans l'EPUB en vente par le générateur, jamais retapé ; trouvé identique, mot
  pour mot, dans l'intérieur imprimé (p. 368-370) ; témoins mot à mot sur le PDF et sur la page servie ;
- **ancre stable** : l'adresse de la page, et `#texte` pour le texte ;
- **périmètre écrit en tête** : ce qui vient du livre (le texte, annoncé « Texte intégral, tel que publié dans le livre »,
  en section continue) et ce qui n'en vient pas (chapeau, sources et repères, citation, appareil) ;
- **aucune modification sans trace** : le texte ne change qu'avec une édition du livre (générateur relancé, journal).

## Fiche de conception

### Question centrale

Que dit l'escale « Flaubert : le pourfendeur des idées reçues » du *Dictionnaire des idées reçues*, et peut-on lire,
citer et transmettre ce texte tel que le livre le publie ?

### Enjeu

- **L'association et ses membres** : un texte signé à lire, transmettre ou reproduire, sans pièce jointe.
- **Le lecteur qui ne connaît pas l'auteur** : juger la voix du livre sur pièce plutôt que sur une présentation.
- **L'auteur** : un texte du livre en accès libre, attribué, citable, dont la conformité au livre se prouve.
- **Le politique** : sans objet.

### Croyance initiale

Le *Dictionnaire des idées reçues* serait un sottisier d'époque, et la bêtise qu'il vise, l'ignorance.

### Découverte principale

Celle de l'escale : une idée reçue n'est ni une ignorance ni seulement une idée fausse, c'est une opinion qui circule
sans auteur et dispense de penser ; Flaubert ne la réfute pas, il la transcrit, et cette retenue la condamne.

### Mécanisme explicatif

Celui que l'escale expose : la familiarité d'une formule tient lieu de preuve et le nombre de ceux qui la répètent,
de vérité ; l'impersonnalité du recueil retourne la parole commune contre elle-même. La page n'y ajoute rien.

### Preuve décisive

Le texte du livre (EPUB en vente ; intérieur imprimé, p. 368-370, ISBN 978-2-9586347-4-2) et les citations de Flaubert
relues dans l'édition Conard de 1910, p. 415-416, transcription validée de Wikisource sur le fac-similé de la BnF :
deux épigraphes, « Académie française », « Absinthe » (`ESCALES_ACCES_LIBRE_2026-12-08\VERIFICATION_CITATIONS\`).

### Pouvoir discriminant

Sans objet : aucune donnée ni figure ; la page publie un texte. Ce qui se départage est matériel : le texte servi est-il
celui du livre (témoin mot à mot), les citations de Flaubert concordent-elles avec une édition de contrôle (oui).

### Limite

- L'édition du *Dictionnaire* employée pour la rédaction n'est pas documentée ; Conard 1910 est une édition de
  contrôle, non la source de la rédaction, et la page ne dit pas l'inverse. L'entrée « Absinthe » y est plus courte
  que dans d'autres éditions : le passage marqué « […] » n'y figure pas (dit dans le repli de vérification).
- La date repère 1875 est une convention du livre, pas une date de publication : la page le dit.
- Français seulement ; aucune spécialité flaubertienne revendiquée.

### Valeur finale

Un texte d'auteur lisible sans compte, imprimable (PDF de deux pages), citable (référence prête à copier, adresse
permanente), reproductible librement avec mention de la source ; sa conformité au livre et aux textes de Flaubert est
vérifiée et dite.

### Singularité

Cette page existe parce qu'elle donne le texte intégral d'une escale, tel que publié, avec ses références et sa manière
de le citer, que le lecteur ne trouve ni sur la fiche du livre (`/livres/lodyssee-des-idees/`, présentation seulement)
ni sur `/tabula-rasa-locke/` (texte neuf tiré d'une escale, non l'escale).

### Raccords

- **Retenu — le livre** : « Cette escale est l'une des 250 de *L'Odyssée des idées*… » (organe `escale-reference`,
  lien vers la fiche) ; `ressource.livres` (la fiche du livre relie la page) ; balisage `Chapter` → `isPartOf` le livre.
- **Retenu — `/citations-celebres-verifiees/`** (« Pour aller plus loin ») : l'escale décrit la phrase qui circule sans
  auteur et sans être pensée ; cette page vérifie des phrases célèbres qui circulent sous une forme que leurs auteurs
  n'ont pas écrite. Même objet, autre méthode ; elle n'est pas dans la navigation visible de la page.
- **Écartée — la définition de l'anthropie** : la page n'applique pas le cadre.
- **Écartés — les working papers** : aucun ne traite de Flaubert ni des idées reçues (titres relus, `data/works.yaml`).
- **Écartées — les escales 142, 132 et 167** (renvois du livre) : aucune n'a de page ; renvoi en texte seulement.
- **Écartée — `/offre-culturelle/amis-flaubert-maupassant/`** : offre temporaire, hors index ; la page permanente ne
  mentionne aucune offre (arbitrage du 08/12 : dissocier la ressource permanente de l'offre temporaire).
- **Retenu (08/12/2026) — l'exemplaire de consultation** : « Journalistes, enseignants, chercheurs, responsables publics ou associatifs : un exemplaire de consultation du livre vous est offert. » (ligne de l'organe `escale-reference`, sans couverture ni bouton ; règle du 02/10/2026, toute ressource le propose). **Liens entrants** : la fiche du livre, la page de l'exemplaire offert et les cartes des pages partenaires listent les escales publiées (`partials/escales-du-livre.html`). Lien retour de `/citations-celebres-verifiees/` (« Pour aller plus loin », nature de la page cible).

## Fiche D0

Inscrite dans `D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md` (section de la page). Résultat visé, au plus
près de la finalité : une reprise ou une citation attribuée du texte par un tiers (bulletin, site, enseignant,
assistant d'IA), avec le bon nom et le bon texte ; lecture en six dimensions (transmission, reconnaissance, recherche,
assistants d'IA, découverte de l'œuvre, effet économique) et cinq niveaux (visibilité, citation, attribution
nominative, recommandation, fréquentation). Relevés J+7, J+14, J+31, J+90 et six mois après la publication. Aucun
tableau de bord ni registre nouveau.

## Étapes de la méthode

- Plan d'outils (`outils_du_produit.py ressource`), 08/12 : retenus — méthode et fiche, relecture de langue, recette ;
  écartés — MAGNIFIER (texte publié, jamais réécrit), séries statistiques et votes (sans objet), panel (ci-dessous).
- Étude préalable : fait (08/12, ci-dessus).
- Protocole du type (`corpus`) : fait (08/12, « Forme »).
- Scénarios d'architecture : fait — maquette de la vérification contradictoire (`Réponse.txt`, § 3) et projet du
  dossier (§ 4), arbitrés le 08/12 (ESCALES-01) ; écarts déclarés : ni durée de lecture, ni question au chapeau.
- Contre-expertise de phase A : fait (dossier et réponse du 08/12, arbitrage ESCALES-01).
- Vérification des citations de Flaubert : fait (08/12, Conard 1910, quatre citations conformes ; pièces archivées).
- Panel avant et après : non faits (motif : politique de quota au-delà de 90 %, comités réservés aux tâches à risque
  élevé ; le texte est celui du livre publié, seuls le chapeau et l'appareil sont neufs).
- Gardes vues mordre, figures téléphone : sans objet (aucun jeu, aucune figure). Témoin du texte (générateur) : fait
  (08/12) — PDF, page source et page construite identiques à l'EPUB (929 mots) ; vu mordre sur une copie de la page
  construite où un mot était changé (« morte » → « vive », arrêt au mot 921).
- Recette 320-1600 px (`recette.py`) : fait (08/12) — écart à 320 et 390 px (l'identifiant de copie passait sous
  l'en-tête collant) corrigé par un attribut, puis recette OK ; captures à 390 px relues : titre de l'encadré
  « Comment citer » corrigé (`_how-to-cite.scss`), phrase de la date repère sortie des capitales.
- Relecture de langue (`check_langue.py`, texte servi) : fait (08/12), aucun signalement.
- Relecture phrase à phrase du texte servi : fait (08/12) pour ce que la page ajoute (chapeau, lignes de l'escale,
  annonce du texte, références, vérification, citation) ; le texte de l'escale est celui du livre, établi par le témoin.
- Gate éditorial : exactitude tenue (texte du livre, citations contrôlées, aucune édition présentée comme source de la
  rédaction) ; clarté tenue ; accroche, progression, originalité : celles de l'escale, que la page ne touche pas ;
  valeur finale tenue (lire, citer, imprimer, transmettre). Aucun P0 ni P1.
- Instantané de relecture : fait (08/12, 97 phrases, `docs/relectures/flaubert-le-pourfendeur-des-idees-recues.txt`) ;
  `ressource.refonte` posé au 08/12.
- Contre-expertise de la page construite : non faite (motif : la vérification contradictoire du 08/12 a jugé le projet
  et le texte ; la page n'ajoute que le chapeau et l'appareil ; proposable après publication).
- Registre des ressources : fait (08/12, sujets `histoire-idees|langue-litterature`, reconnue par
  `boucle_promotion.py verifier`). Carte des compétences : fait (08/12, ligne du domaine et journal). Fiche D0 : fait
  (08/12, feuille de route).
- Accord de l'auteur et publication : fait (« pousse » du 08/12, site `cbef1741`). Attestation de la version servie : fait (08/12) — texte servi identique à l'EPUB (témoin `--temoin-html`, 929 mots), PDF servi identique au fichier du dépôt (SHA-256), balisage `Chapter` → `isPartOf` présent, citation avec l'adresse de production, fiche du livre qui relie la page.

- **Version D** (arbitrages ESCALES-02 et -03 du 08/12, `D:\CONTRE_EXPERTISE\2026-12-08_ESCALES\MAQUETTES\`) : fait (08/12) —
  surtitre (`_default/list.html`), chapeau-question (propre à cette escale), ligne de lecture et liberté de reproduction
  avant le texte, texte en section continue avec lettrine (`_escale.scss`), « Sources et repères » (texte d'auteur,
  source primaire, édition de contrôle, variante de Bismut), « Citer ou reproduire ce texte », livre ; métadonnées de
  navigation (`extrait.periode`, `extrait.renvois`) ; clics comptés sur la copie et le PDF. Recette : contrôles 0,
  recette 320-1600 OK, témoin du texte construit identique à l'EPUB ; première phrase à 557 px sur 390 × 844 (795 avant)
  et à 418 sur 1280 × 900 (607) ; sur 320 × 640, première ligne seule au bas du premier écran (limite) ; impression
  produite ; texte en section titrée pour les lecteurs d'écran ; LanguageTool sans signalement ; instantané refait.
  En attente de l'auteur : reproduction partielle ou non ; phrase de présentation du livre.
  Publiée sur « pousse » (site `9e957a1a`, 08/12) ; version servie attestée le même jour : texte identique à l'EPUB
  (témoin `--temoin-html`), PDF servi identique au dépôt, surtitre, chapeau-question, variante de Bismut, plus aucune
  « citation de Flaubert » attribuée à tort, balisage `Chapter` → `isPartOf`, section titrée, clics comptés.
- **Rangement dans l'index** (décision de l'auteur, 08/12 : « il faut ranger la page », et quelques autres escales
  suivront pour les réseaux et le référencement) : fait (08/12) — rubrique « Escales de L'Odyssée des idées »
  (`bloc: escales`, rang 141), ligne d'appartenance « Escales en accès libre », carte de partage et vignette ; recette
  320-1600 OK sur la page et sur `/ressources/` ; première phrase à 602 px sur 390 × 844 ; instantané refait.
- **Forme : fond blanc, colonne de lecture, formule C** (arbitrages ESCALES-04 et -05 ; décisions de l'auteur du 08/12 :
  fond blanc, tailles cohérentes avec le site, formule C retenue sur maquette HTML) : publiée sur « pousse » (site
  `c47390fe`) ; version servie attestée le 08/12 : texte identique à l'EPUB ; à 1 440 px, colonne de repères, ensemble
  centré (240/240 px), 67 caractères par ligne (133 avant) ; 18 et 17 px inchangés ; aucun débordement ; maquette
  `06_PROMOTION\MAQUETTES_ESCALE_FLAUBERT_2026-12-08\STYLE_BLANC\maquette_C_construite.html`.
