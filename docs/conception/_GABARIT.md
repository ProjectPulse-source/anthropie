# Fiche de conception — <titre de la page>

<!-- Gabarit de toute page de ressource neuve ou refondue (point d'entrée : skill `ressource-site` de D:\PRO ; méthode :
CLAUDE.md du site, section « Production des ressources »). Copier en docs/conception/<slug>.md, remplir AVANT d'écrire
la page, déclarer `ressource.conception: "docs/conception/<slug>.md"` dans le front matter (FR et EN).
Contrôle bloquant : scripts/check-ressource-modele.py, règle 12 — chaque intitulé ci-dessous présent, chacun suivi d'un
texte réel (une section vide ou contenant « À REMPLIR » arrête le déploiement). Une étape non faite s'écrit « non fait »
avec son motif : la fiche dit l'état réel, jamais l'état souhaité.
Étude préalable (auteur, 04/12/2026) : ses trois intitulés sont exigés de toute page NEUVE datée du 05/12/2026 ou après
(même règle 12 ; page française, ou page anglaise sans page française) ; une refonte ne les remplit que si elle change la
question de la page. Dans ces trois champs, chaque affirmation porte sa preuve (lien, relevé, date) ou la mention
« non vérifié » : le contrôle constate la présence d'un texte, la lecture juge son contenu. -->

Page : `/<slug>/` (FR) · `/en/<slug-en>/` (EN) · ouverte le AAAA-MM-JJ

## Étude préalable

### Motif d'admission

À REMPLIR — un au moins des quatre motifs (auteur, 04/12/2026), chacun avec son fait : diffusion éditoriale (le livre
porté, et la langue dans laquelle il s'achète) ; contribution scientifique (le résultat, et la littérature lue qui ne le
contient pas) ; utilité documentaire ou pédagogique (l'usager nommé et ce qu'il fait de la page) ; consolidation de
l'autorité thématique (le domaine de la carte des compétences dont la page relie ou synthétise les productions).

### Demande, publics et relais

À REMPLIR — publics visés ; demande attendue et sa date, avec ses preuves (requêtes observées, questions de lecteurs ou
de destinataires, échéance datée) ; questions de découverte dans les deux langues, formulées sans le nom de l'auteur ni
le mot du concept ; relais nommés d'avance (personnes, sites, revues, lettres), ou « aucun relais identifié » et ce qui
fera trouver la page. La demande peut être qualitative : un besoin explicite et documenté vaut preuve. Une date et un
relais ne prouvent pas la demande ; l'absence de relais ne prouve pas l'absence d'utilité. Aucune note, aucun seuil.
Demande non mesurable : l'écrire ; la page reste admissible comme contribution scientifique originale, en documentant
la littérature lue, la question restée ouverte, le résultat ou l'hypothèse testable et le public pertinent.

### Domaine et compétence

À REMPLIR — ligne de la carte des compétences que la page enrichit (territoire, domaine ; carte :
`D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md`), statut du domaine avant la page (établie, émergente,
sous-reconnue, à développer), et productions de l'auteur déjà parues sur le sujet (livres, articles et recensions chez
des tiers, working papers, ressources) : chacune reliée par la page, avec son lien, ou écartée avec son motif.

## Forme

À REMPLIR — une des formes de la section « Production des ressources » (données, juridique-institutionnel,
explicatif-causal, notion, corpus, usage) et pourquoi ; ses critères propres, recopiés en une ligne chacun.

## Fiche de conception

### Question centrale

À REMPLIR

### Enjeu

À REMPLIR

### Croyance initiale

À REMPLIR — le malentendu : « À l'arrivée, le lecteur pourrait croire que… ; après lecture, il doit pouvoir expliquer
pourquoi… » (règle du 12/12/2026, « Aller au bout de la démonstration »).

### Découverte principale

À REMPLIR

### Mécanisme explicatif

À REMPLIR

### Preuve décisive

À REMPLIR

### Pouvoir discriminant

À REMPLIR — page de données : les explications rivales réellement soutenues (par qui), le témoin qui les départage en ne
changeant qu'une variable à la fois, et la réponse écrite, sans note, à quatre questions : que révèle le graphe qu'une
série isolée ne montre pas ? quelles explications départage-t-il ? résiste-t-il à un autre périmètre, indicateur ou
période (variante calculée, pas affirmée) ? quel levier, contrainte ou risque aide-t-il à voir ? Si le graphe ne tranche
rien, l'écrire : la page le dira (« ce graphe décrit, il ne tranche pas »), sans rivale inventée. Page sans données :
« sans objet » et pourquoi. (Comité de lecteurs du 26/10/2026, arbitrage PRO-20261026-033434.)

### Limite

À REMPLIR

### Objection la plus forte

À REMPLIR — l'objection qui pourrait renverser la découverte, le test qui lui répond et son sort : réfutée, la conclusion
reste sans atténuation ; réussie, le champ est réduit ou la conclusion corrigée. Puis les deux questions : « Qu'affirmons-nous de
trop ? Que savons-nous que nous n'avons pas encore dit ? »

### Formats relus isolément

À REMPLIR — carte d'index (description), chapô, résultats en tête de section, légendes et textes alternatifs, titres des
volets repliés, réponses de la FAQ, texte à réutiliser, traduction : chacun relu seul ; pour chacun, ce qu'il affirme de trop
et ce qu'il doit dire. Un format qu'on peut retirer sans rien perdre est coupé ou reçoit une fonction.

### Valeur finale

À REMPLIR

### Singularité

À REMPLIR — « cette page existe parce qu'elle révèle X, que le lecteur ne découvre pas dans Y » (Y lu, pas supposé).

### Raccords

À REMPLIR — définition de l'anthropie, livre, working paper, pages voisines : chacun retenu (avec la phrase qui le
porte) ou écarté (avec son motif).

## Fiche D0

À REMPLIR — résultat visé au plus près de la finalité, diagnostics, état initial, dates de relevé (feuille de route GEO).

## Étapes de la méthode

À REMPLIR — une ligne par étape, « fait (date, preuve) » ou « non fait (motif) » : plan d'outils
(`outils_du_produit.py ressource`), protocole du type, scénarios d'architecture, panel avant, contre-expertise de phase A,
gardes vues mordre, figures téléphone, relecture de langue, recette 320-1280 (`recette.py`), feuilles blanches
(`recette_feuilles.py <build> page=pages-ressources`, la page y entre d'elle-même ; depuis le 18/12/2026), panel après, gate
éditorial, relecture phrase à phrase FR et EN, instantané de relecture, contre-expertise de la page, accord de l'auteur,
ligne du registre des ressources (sujets) et ligne du domaine dans la carte des compétences ; depuis le 12/12/2026 : premier
écran à 390 px, impression réelle, clavier, cas limites fictifs des gardes de seuil, cohérence des versions (FR, EN, dépôt
archivé), contrôle de sens (« quel mot ferait dire à la preuve davantage qu'elle n'établit ? »).
