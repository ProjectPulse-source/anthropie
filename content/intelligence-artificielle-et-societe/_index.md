---
title: "Intelligence artificielle et société : coûts, savoir et pouvoir"
og_image: "images/og-texte-ia.jpg"
description: "Chacun sur son terrain, six textes de Stéphane Lalut parus en 2026 dans En attendant Nadeau, Terrestres et Sociologie du travail montrent un signal pris pour ce qu'il devait établir : une dépendance pour une nécessité, une métrique pour le travail accompli, l'absence de recours pour une décision juste. Avec deux de ses livres et le working paper AWP-06, ils traitent l'intelligence artificielle comme fait économique, historique, politique, culturel et social."
chapo: "L'intelligence artificielle promet de simplifier le travail, d'améliorer les décisions et de faciliter l'accès au savoir. Mais que deviennent les coûts qu'elle ne montre pas, le travail qu'elle prétend remplacer, les erreurs qu'une administration ne corrige pas quand personne ne les conteste ? Et qui vérifie ses réponses ? À partir de six textes parus en 2026 dans trois revues, de deux de ses livres et d'un document de travail, l'économiste Stéphane Lalut en propose une lecture économique, historique et sociale."
date: 2026-12-04
lastmod: 2026-12-12
og_title: "Intelligence artificielle et société — S. Lalut"
journal:  # révisions qui changent la lecture de la page (registre interne, jamais affiché)
  - date: 2026-12-04
    texte: "Création du dossier (commande /dossier-ia-societe, décision de l'auteur du 04/12/2026), après lecture intégrale des six textes, des passages des deux livres et des pages liées ; citations vérifiées sur les versions parues ; vérification contradictoire arbitrée le même jour (fil élargi aux six textes, attributions précisées)."
  - date: 2026-12-05
    texte: "Refonte de forme (maquette D+, arbitrée le 05/12/2026 après deux vérifications contradictoires et un test du premier écran) : chapô qui part des questions du lecteur, phrase du fil en exergue avec ceux qui supportent le report, quatre axes, réponse en tête de chaque question, tableau du report, schémas, confrontation à la recherche sur la nécessité ; aucune conclusion modifiée."
  - date: 2026-12-12
    texte: "Ajout, dans « Qui vérifie, quand la réponse est fluide ? », de l'étude préenregistrée le 12/12/2026 sur la dette de vérification devant les juges (protocole déposé sur Zenodo, DOI 10.5281/zenodo.25137597), sur mandat de l'auteur ; aucun résultat annoncé."
# Maquette D+ (partials/fil-axes.html ; shortcodes tableau-report, chaine-etapes) : chaque phrase reprend la page.
fil:
  phrase: "Ce qu'un dispositif ne voit pas ou ne compte pas ne disparaît pas pour autant : il passe à d'autres."
  legende: "Aux quartiers marseillais où s'installent des data centers, à ceux dont le travail échappe aux métriques, à ceux qui contestent le moins, à l'usager qui doit vérifier. Le fil qui relie ces textes ; lecture établie sur ceux parus de janvier au 3 novembre 2026."
axes:  # libellés lus dans les titres de la page
  - nom: "Nécessité"
    ancres: ["necessite"]
  - nom: "Coûts"
    ancres: ["couts", "travail"]
  - nom: "Pouvoir"
    ancres: ["administration"]
  - nom: "Savoir"
    ancres: ["verification", "histoire"]
report:
  titre: "Qui supporte ce qui ne se compte pas ?"
  chapo: "Le même mouvement sur quatre terrains : ce que le dispositif montre, ce qu'il laisse hors du compte, et sur qui cela retombe."
  colonnes: ["Ce qui se voit", "Ce qui n'est pas compté", "Qui le supporte"]
  lignes:
    - voit: "La fluidité du cloud"
      compte: "la chaleur et l'électricité des data centers"
      qui: "des quartiers populaires de Marseille"
      texte: "« “Votre cloud, notre fournaise” », *Terrestres*, 22 janvier 2026"
      ancre: "couts"
    - voit: "Le travail mesuré"
      compte: "le travail de relation, que les métriques ne saisissent pas"
      qui: "ceux qui l'exercent et ceux qu'ils accompagnent"
      texte: "compte rendu de *The Last Human Job*, *Sociologie du travail*, 2026"
      ancre: "travail"
    - voit: "L'absence de recours"
      compte: "l'erreur qu'aucun recours ne signale"
      qui: "ceux qui contestent le moins"
      texte: "« Gouverner sans être contredit », *En attendant Nadeau*, 3 novembre 2026"
      ancre: "administration"
    - voit: "Une réponse fluide"
      compte: "sa vérification"
      qui: "l'usager et l'enseignant"
      texte: "*ANTHROPIE*, 2025, p. 589 et 606-607"
      ancre: "verification"
  note: "Ce tableau isole le report commun à quatre textes. La nécessité et l'histoire relèvent d'autres mouvements : un récit puis une installation ; des ancêtres institués après coup. Chaque ligne mène à la question qui la développe."
chaines:
  chronologies:
    titre: "Deux chronologies de la dépendance"
    rangs:
      - libelle: "D'ordinaire"
        etapes:
          - t: "l'usage s'installe"
          - t: "la dépendance advient"
          - t: "on s'en inquiète"
      - libelle: "Ici, selon la recension"
        ton: "cout"
        etapes:
          - t: "un récit annonce l'avenir"
          - t: "la technique s'installe : école, armée, hôpital, administration"
          - t: "l'usage suit ; la preuve reste à faire"
    note: "D'après « La nécessité fabriquée » (*En attendant Nadeau*, 5 mai 2026) : « ordinairement, on s'inquiète d'un assujettissement après qu'il est advenu ; ici, le mouvement précède l'usage ». La rangée orange est la chronologie que décrit la recension : un mécanisme, pas une trajectoire inéluctable ; la question ouverte, plus bas, dit ce qui l'éprouverait."
  boucle:
    titre: "Pourquoi l'erreur se reproduit"
    rangs:
      - etapes:
          - t: "L'administration calcule et décide"
            d: "de façon à être le moins contestée possible"
          - t: "Une erreur frappe quelqu'un"
          - t: "Seul un recours la signale"
            d: "elle n'apprend ses erreurs que par les recours"
          - t: "Qui conteste le moins en a le moins les moyens"
            ton: "cout"
          - t: "Leurs erreurs ne remontent pas"
            d: "« le modèle les reproduit »"
    retour: "↺ Et la boucle recommence : pour cette administration, « le silence des administrés vaut approbation »."
    note: "D'après l'expérience de pensée de Rainer Mühlhoff, restituée par la recension « Gouverner sans être contredit » (*En attendant Nadeau*, 3 novembre 2026). Le quatrième maillon, en orange, est celui que vise la condition posée par la recension."
  verification:
    titre: "Qui paie la vérification ?"
    rangs:
      - etapes:
          - t: "Une réponse fluide"
            d: "rapide, bien formée, convaincante"
          - t: "Un élément se révèle douteux"
            d: "une référence, une citation, une affirmation"
          - t: "Quelqu'un doit le contrôler"
            d: "chercher, lire, confronter aux sources"
          - t: "La charge retombe"
            d: "sur l'usager, l'enseignant, l'éditeur, le juge"
            ton: "cout"
    note: "Schéma d'un report de la vérification, d'après *ANTHROPIE* (p. 589 et 606-607) ; la dernière étape, en orange, dit sur qui retombe la charge. Il ne dit pas que ce report coûte toujours plus que ce que l'outil fait gagner."
faq:
  - question: "Qu'a écrit Stéphane Lalut sur l'intelligence artificielle ?"
    answer: "En 2026, quatre textes dans En attendant Nadeau (recensions des livres de Lou Welgryn et Théo Alves Da Costa, d'Alexandre Gefen et de Rainer Mühlhoff, et un article sur le livre face aux algorithmes), un article dans Terrestres sur les data centers de Marseille et un compte rendu de The Last Human Job d'Allison Pugh dans Sociologie du travail. S'y ajoutent le working paper AWP-06 sur les infrastructures numériques, des passages de ses livres ANTHROPIE (2025) et L'Odyssée des idées (2026), et des pages de son site sur les data centers, la dette technologique, le Phèdre de Platon face à l'IA et la vérification d'une citation en classe de Première."
  - question: "Quel est le fil commun de ces textes sur l'IA ?"
    answer: "Chacun sur son terrain, ils montrent un signal visible ou mesurable pris pour ce qu'il devait établir : une dépendance pour une nécessité, la fluidité du cloud pour une absence de coûts, une métrique pour le travail accompli, l'absence de recours pour une décision juste, une ressemblance pour une filiation, les traces d'un lecteur pour son jugement. Ce que le signal laisse dehors ne disparaît pas : il passe à des quartiers, à des travailleurs, à des administrés ou à des usagers. D'où quatre questions, sur la nécessité, les coûts, le pouvoir de contester et le savoir. Ce fil est une lecture de ces textes, faite après eux."
  - question: "Ces textes sont-ils des travaux techniques sur l'intelligence artificielle ?"
    answer: "Non. Ce sont trois recensions, un compte rendu, deux articles, le working paper AWP-06 et des passages de livres d'un économiste et essayiste : ils traitent l'IA comme fait économique, historique, politique, culturel et social. ANTHROPIE en expose le principe technique en quelques lignes (des corrélations apprises pour prédire le mot suivant) afin d'en lire les effets, sans recherche technique propre. Seule une page du site mesure, à partir des séries de RTE, ce que les data centers réservent et consomment sur le réseau électrique français."
  - question: "Où lire ces textes ?"
    answer: "Les textes d'En attendant Nadeau et de Terrestres sont en accès libre sur les sites des revues ; le compte rendu de Sociologie du travail est en libre accès sur OpenEdition (DOI 10.4000/16rju) ; le working paper AWP-06 est déposé sur Zenodo (DOI 10.5281/zenodo.20025421). Les liens figurent sur cette page."
domaine:  # domaine de la carte des compétences porté par ce dossier ; les productions s'y rattachent par `domaines: ["ia"]` (partials/dossier-domaine.html)
  cle: "ia"
  libelle: "Dossier : Intelligence artificielle et société"  # libellé des liens de retour (À propos, /publications/, fiches des working papers)
ressource:  # index /ressources/ (layouts/ressources/list.html)
  refonte: 2026-12-05  # page neuve du 04/12/2026 ; refonte de forme D+ relue phrase à phrase (FR et EN) et contrôlée le 05/12/2026
  type: ["corpus"]  # protocole de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/intelligence-artificielle-et-societe.md"  # fiche de conception (règle 12)
  bloc: "ia"
  livres: ["anthropie-ordre-ici-dette-ailleurs", "lodyssee-des-idees"]
  rang: 10
  nature: "Dossier — textes publiés"
---

## Ce qui relie ces textes {#synthese}

Ce qu'un dispositif ne voit pas ou ne compte pas ne disparaît pas pour autant&nbsp;: il passe à d'autres. La chaleur et l'électricité des data centers pèsent sur des quartiers populaires de Marseille&nbsp;; ce que les métriques ne saisissent pas du travail de relation retombe sur ceux qui l'exercent et sur ceux qu'ils accompagnent&nbsp;; l'erreur qu'aucun recours ne signale se reproduit chez ceux qui contestent le moins&nbsp;; la vérification d'une réponse fluide revient à l'usager et à l'enseignant. La nécessité, elle, se fabrique en deux temps&nbsp;: un **récit**, qui présente la technique comme l'infrastructure du futur, puis une **installation** dans l'école, l'armée, l'hôpital et l'administration, avant même l'usage. Récit, installation et **report** ne forment pas une séquence que chaque texte décrirait&nbsp;: ce sont des mouvements que certains textes documentent, chacun sur son terrain.

{{< tableau-report >}}

Ces textes ne disent pas que l'intelligence artificielle est mauvaise. Ils demandent où va ce qu'elle rend fluide, et qui garde les moyens de le voir et de le contester.

<details class="repli"><summary>Le fil, texte par texte</summary>

Chacun sur son terrain, les six textes que Stéphane Lalut a publiés en revue sur l'intelligence artificielle montrent un signal visible ou mesurable pris pour ce qu'il devait établir&nbsp;: une dépendance pour une nécessité, la fluidité du cloud pour une absence de coûts, une métrique pour le travail accompli, l'absence de recours pour une décision juste, une ressemblance pour une filiation, les traces d'un lecteur pour son jugement.

| Un signal visible ou mesurable… | …pris pour | Ce que le texte montre | Le texte |
|---|---|---|---|
| une dépendance | une nécessité | l'industrie «&nbsp;se rend nécessaire avant même d'avoir prouvé sa nécessité&nbsp;»&nbsp;; quatre verrous&nbsp;: l'école, l'armée, l'hôpital, l'administration | [«&nbsp;La nécessité fabriquée&nbsp;»](#necessite), recension, *En attendant Nadeau*, 05/05/2026 |
| la fluidité du cloud | une absence de coûts | «&nbsp;Le numérique promet la fluidité. Il produit la friction, ailleurs.&nbsp;» La chaleur et l'électricité des data centers pèsent sur des quartiers populaires de Marseille | [«&nbsp;“Votre cloud, notre fournaise”&nbsp;»](#couts), article, *Terrestres*, 22/01/2026 |
| une métrique | le travail accompli | ce que les organisations ne peuvent ni mesurer ni standardiser «&nbsp;ne disparaît pas. Ce reste est transféré&nbsp;», sur ceux qui exercent le travail de relation et sur ceux qu'ils accompagnent | [compte rendu de *The Last Human Job*](#travail), *Sociologie du travail*, 2026 |
| l'absence de recours | une décision juste | les erreurs de ceux qui contestent le moins «&nbsp;ne remontent pas, le modèle les reproduit&nbsp;» | [«&nbsp;Gouverner sans être contredit&nbsp;»](#administration), recension, *En attendant Nadeau*, 03/11/2026 |
| une ressemblance | une filiation | «&nbsp;les ancêtres ne sont pas trouvés, ils sont institués&nbsp;» | [«&nbsp;Le passé recalculé&nbsp;»](#histoire), recension, *En attendant Nadeau*, 02/09/2026 |
| les traces d'un lecteur | son jugement | le livre «&nbsp;vaut sans administrer la preuve de ce qu'il vaut&nbsp;» | [«&nbsp;Parler sans savoir à qui&nbsp;»](#verification), article, *En attendant Nadeau*, 11/08/2026 |

</details>

## Comment une technique devient-elle nécessaire avant d'avoir fait ses preuves&nbsp;? {#necessite}

{{< comprendre >}}**En s'installant avant d'être utilisée.** D'ordinaire, on s'inquiète d'une dépendance après qu'elle est advenue. Pour l'intelligence artificielle, la recension décrit l'ordre inverse&nbsp;: un récit présente la technique comme l'infrastructure du futur, puis elle s'installe dans l'école, l'armée, l'hôpital et l'administration, avant même l'usage. Une fois les investissements engagés, revenir en arrière coûte cher, et la nécessité paraît établie sans avoir été prouvée.{{< /comprendre >}}

{{< chaine-etapes id="chronologies" >}}

<p class="surtitre-bloc">Ce que disent les textes</p>

Dans [«&nbsp;La nécessité fabriquée&nbsp;»](https://www.en-attendant-nadeau.fr/2026/05/05/le-grand-enfumage/) (*En attendant Nadeau*, 5&nbsp;mai 2026), recension de *IA. Le grand enfumage* de Lou Welgryn et Théo Alves Da Costa, Stéphane Lalut dégage un mécanisme que le livre rend visible sans l'isoler comme tel&nbsp;: l'industrie de l'IA «&nbsp;se rend nécessaire avant même d'avoir prouvé sa nécessité&nbsp;». Le livre en établit la raison économique, que la recension résume ainsi&nbsp;: «&nbsp;faute de pouvoir être rentable au sens classique, l'industrie doit devenir indispensable&nbsp;». Le récit est l'instrument central de cette fabrication&nbsp;; quand il ne suffit plus, l'industrie passe en force, et la recension lit ses quatre points d'enracinement (l'école, l'armée, l'hôpital, l'administration) comme quatre verrous qui «&nbsp;renversent la chronologie habituelle de la dépendance&nbsp;: ordinairement, on s'inquiète d'un assujettissement après qu'il est advenu&nbsp;; ici, le mouvement précède l'usage&nbsp;». Elle signale enfin le scénario que le livre n'examine pas&nbsp;: celui où la rentabilité finirait par advenir grâce à cette fabrication même.

Le working paper [AWP-06](/awp/awp-06/) décrit l'autre face du mécanisme&nbsp;: comment le coût d'une infrastructure numérique devient une dette, par l'engagement, la garantie publique et l'irréversibilisation (notion résumée dans la page [«&nbsp;Qu'est-ce que la dette technologique&nbsp;?&nbsp;»](/dette-technologique/)). La page de données [«&nbsp;Data centers&nbsp;: les gigawatts réservés annoncent-ils la consommation&nbsp;?&nbsp;»](/data-centers-puissance-reservee/) éprouve l'annonce sur les séries du gestionnaire du réseau, RTE&nbsp;: une puissance réservée n'est encore ni une consommation, ni un engagement irréversible.

<p class="surtitre-bloc">Ce qu'en dit la recherche</p>

Qu'une technique s'impose avant d'avoir fait ses preuves est un objet d'étude ancien&nbsp;: les promesses attirent investissements et alliés et créent des irréversibilités (Borup *et al.*, 2006), et un choix précoce peut verrouiller une trajectoire «&nbsp;pas nécessairement efficace&nbsp;» (Arthur, 1989). D'où une précaution&nbsp;: le succès ultérieur d'une technique ne démontre pas qu'elle était indispensable avant les décisions qui l'ont installée, ni que les voies écartées auraient été moins efficaces.

Ce rapprochement est fait par cette page&nbsp;: la recension ne cite pas ces travaux. À lire aussi, dans une autre revue&nbsp;: Maxime Colleret et Mahdi Khelfaoui, [«&nbsp;D'une révolution avortée à une autre&nbsp;?&nbsp;»](https://doi.org/10.7202/1075904ar), *Recherches sociographiques*, 2020 (en accès libre), qui compare au Québec la promesse de l'IA à celle, plus ancienne, des nanotechnologies.

<details class="repli"><summary>Sources, discussion et précautions</summary>

**Ce que la recherche établit.** Pour la sociologie des attentes, les promesses sont performatives&nbsp;: elles attirent alliés et investissements, distribuent rôles et obligations, et créent des irréversibilités (Borup, Brown, Konrad et van Lente, 2006). L'économie de l'innovation montre comment des événements précoces verrouillent une trajectoire «&nbsp;pas nécessairement efficace&nbsp;», et comment les anticipations renforcent ce verrouillage (Arthur, 1989). Quant au «&nbsp;cycle du hype&nbsp;», modèle d'un cabinet de conseil (Gartner, 1995) souvent invoqué pour décrire ces emballements, une revue de la littérature conclut à son manque de reproductibilité (Dedehayir et Steinert, 2016).

**Ce que la recension isole dans le cas de l'IA.** Le livre décrit la stratégie de l'industrie et ses points d'enracinement&nbsp;; la recension les lit comme «&nbsp;quatre verrous déposés simultanément&nbsp;» (l'école, l'armée, l'hôpital, l'administration), qui «&nbsp;renversent la chronologie habituelle de la dépendance&nbsp;». Elle signale aussi le scénario que le livre n'examine pas&nbsp;: une rentabilité qui adviendrait grâce à cette fabrication même. C'est un mécanisme connu, la prophétie autoréalisatrice de Merton (1948), que Pierre-Benoît Joly applique aux promesses technoscientifiques (2010) en citant Bruno Latour&nbsp;: une technique «&nbsp;n'est pas utilisée parce qu'elle est efficace&nbsp;; elle devient efficace parce qu'elle est utilisée&nbsp;». D'où une précaution&nbsp;: le succès ultérieur d'une technique ne démontre pas qu'elle était indispensable avant les décisions qui l'ont installée, ni que les voies écartées auraient été moins efficaces (Arthur, 1989&nbsp;; Joly, 2010). Le prophète, notait Merton, «&nbsp;citera le cours des événements comme la preuve qu'il avait raison&nbsp;».

**Ce qui reste ouvert.** Deux questions distinctes&nbsp;: la rentabilité de l'industrie, dont parle la recension, et l'effet de l'IA sur la productivité de l'économie, que mesurent les chiffrages. L'une peut advenir sans l'autre&nbsp;: une industrie peut devenir rentable en captant des rentes sans gains généraux, et l'économie peut gagner en productivité sans que l'industrie en tire profit. Les chiffrages ne portent pas tous sur la même grandeur&nbsp;: au plus 0,66&nbsp;% de productivité globale des facteurs en dix ans, en cumul (Daron Acemoglu, économiste au MIT, 2025)&nbsp;; 0,25 à 0,6&nbsp;point par an pendant dix ans (trois économistes de l'OCDE, 2024)&nbsp;; 7&nbsp;% de PIB mondial en dix ans (Goldman Sachs, banque d'investissement, 2023).

1. M. Borup, N. Brown, K. Konrad, H. van Lente, «&nbsp;The sociology of expectations in science and technology&nbsp;», *Technology Analysis & Strategic Management*, 18 (3-4), 2006, p.&nbsp;285-298, [doi:10.1080/09537320600777002](https://doi.org/10.1080/09537320600777002).
2. W. B. Arthur, «&nbsp;Competing Technologies, Increasing Returns, and Lock-In by Historical Events&nbsp;», *The Economic Journal*, 99 (394), 1989, p.&nbsp;116-131, [doi:10.2307/2234208](https://doi.org/10.2307/2234208).
3. O. Dedehayir, M. Steinert, «&nbsp;The hype cycle model: A review and future directions&nbsp;», *Technological Forecasting and Social Change*, 108, 2016, p.&nbsp;28-41, [doi:10.1016/j.techfore.2016.04.005](https://doi.org/10.1016/j.techfore.2016.04.005).
4. R. K. Merton, «&nbsp;The Self-Fulfilling Prophecy&nbsp;», *The Antioch Review*, 8 (2), 1948, p.&nbsp;193-210, [doi:10.2307/4609267](https://doi.org/10.2307/4609267).
5. P.-B. Joly, «&nbsp;On the economics of techno-scientific promises&nbsp;», dans M. Akrich *et al.* (dir.), *Débordements*, Presses des Mines, 2010, p.&nbsp;203-221, en accès libre, [doi:10.4000/books.pressesmines.747](https://doi.org/10.4000/books.pressesmines.747).
6. D. Acemoglu, «&nbsp;The simple macroeconomics of AI&nbsp;», *Economic Policy*, 40 (121), 2025, p.&nbsp;13-58, [doi:10.1093/epolic/eiae042](https://doi.org/10.1093/epolic/eiae042)&nbsp;; F. Filippucci, P. Gal, M. Schief, «&nbsp;Miracle or Myth? Assessing the macroeconomic productivity gains from Artificial Intelligence&nbsp;», *OECD Artificial Intelligence Papers*, n°&nbsp;29, 2024, [doi:10.1787/b524a072-en](https://doi.org/10.1787/b524a072-en)&nbsp;; Goldman Sachs Research, «&nbsp;Generative AI could raise global GDP by 7%&nbsp;», page de la banque, 5&nbsp;avril 2023.

Références lues dans leur texte, sauf Arthur (1989), Acemoglu (2025) et le document de l'OCDE (2024), cités d'après le résumé de leurs auteurs, et Goldman Sachs, d'après la page de la banque. Citations anglaises traduites par cette page. État de la question au 5&nbsp;décembre 2026.

</details>

<p class="surtitre-bloc">La question ouverte</p>

L'installation de l'intelligence artificielle dans ces institutions précède-t-elle l'évaluation de ses bénéfices&nbsp;? Pour l'éprouver, il faudrait rapprocher, institution par institution, les décisions de déploiement, les évaluations préalables et les résultats constatés.

## Où vont les coûts que l'IA ne montre pas&nbsp;? {#couts}

{{< comprendre >}}**Ailleurs, et sur d'autres.** «&nbsp;Le numérique promet la fluidité. Il produit la friction, ailleurs&nbsp;», écrit Stéphane Lalut dans *Terrestres*. Cette fluidité repose sur des câbles et des data centers, qui consomment de l'électricité et rejettent de la chaleur en des lieux précis&nbsp;: à Marseille, ils pèsent sur des quartiers populaires.{{< /comprendre >}}

{{< vignettes-pages pages="/data-centers-puissance-reservee/" >}}

<p class="surtitre-bloc">Ce que disent les textes</p>

Dans un article d'intervention paru dans *Terrestres*, revue d'écologie politique, [«&nbsp;“Votre cloud, notre fournaise”&nbsp;: résister à la dématérialisation depuis Marseille&nbsp;»](https://www.terrestres.org/2026/01/22/resister-a-la-dematerialisation-depuis-marseille/) (22&nbsp;janvier 2026), Stéphane Lalut part d'un lieu, Marseille, où atterrissent des câbles sous-marins et où des data centers s'installent dans des quartiers populaires, pour demander qui en supporte les coûts et qui décide de leur implantation. «&nbsp;Le numérique promet la fluidité. Il produit la friction, ailleurs.&nbsp;» Même le verdissement que les opérateurs affichent est, selon lui, «&nbsp;comptable, pas physique&nbsp;». «&nbsp;Le numérique est un système de transfert&nbsp;»&nbsp;: l'article propose d'enquêter sur ce transfert (qui absorbe le désordre&nbsp;? où&nbsp;? par quelles techniques est-il rendu invisible&nbsp;?) et d'en faire un objet de délibération locale.

Le jalon «&nbsp;Psittacisme 2.0&nbsp;» d'[*ANTHROPIE*](/livres/anthropie-ordre-ici-dette-ailleurs/) (2025, p.&nbsp;605-608) part du principe des grands modèles de langage, des corrélations apprises pour prédire le mot suivant, et dresse la liste des reports qui accompagnent leur arrivée&nbsp;: vers les infrastructures matérielles, les travailleurs déplacés, les créateurs dont les œuvres servent de carburant, les institutions «&nbsp;sommées de rattraper&nbsp;», chacun de nous «&nbsp;invité à vérifier, contextualiser, assumer&nbsp;».

## Que devient le travail que l'IA prétend remplacer&nbsp;? {#travail}

{{< comprendre >}}**Il s'use avant même d'être automatisé.** Selon l'enquête d'Allison Pugh, ce sont d'abord les scripts et les métriques qui usent le travail de relation. Ce que les organisations ne peuvent ni mesurer ni standardiser ne disparaît pas&nbsp;: il retombe sur ceux qui exercent ce travail et sur ceux qu'ils accompagnent, et la relation personnalisée tend à devenir un bien de luxe.{{< /comprendre >}}

<div class="citation-exergue">

> «&nbsp;ne disparaît pas. Ce reste est transféré&nbsp;»

<p class="legende-bloc">Compte rendu de <em>The Last Human Job</em>, <em>Sociologie du travail</em>, 2026.</p>

</div>

<p class="surtitre-bloc">Ce que disent les textes</p>

Dans son [compte rendu de *The Last Human Job*](https://journals.openedition.org/sdt/50224) d'Allison Pugh (*Sociologie du travail*, vol.&nbsp;68, n°&nbsp;2, 2026, DOI [10.4000/16rju](https://doi.org/10.4000/16rju)), Stéphane Lalut restitue la thèse de la sociologue américaine&nbsp;: le travail de relation (*connective labor*) est usé par les scripts et les métriques bien avant l'automatisation. Il lit dans l'enquête un mécanisme de transfert&nbsp;: ce que les organisations ne peuvent ni mesurer ni standardiser «&nbsp;ne disparaît pas. Ce reste est transféré&nbsp;», sur les personnes qui exercent ce travail et sur celles qu'elles accompagnent, d'autant plus durablement que les métriques tendent à faire disparaître ce qu'elles ne saisissent pas. Le livre montre ce transfert socialement asymétrique&nbsp;: la connexion humaine personnalisée tend à devenir un bien de luxe. Le compte rendu rapproche enfin l'enquête d'un article paru dans la même revue sur le travail qui fabrique l'IA (Camille Girard-Chanudet, 2025), qu'il lit en miroir&nbsp;: si l'IA repose elle-même sur un travail humain fragile, celui qu'elle prétend remplacer est déjà affaibli par les dispositifs de mesure qui le gouvernent.

[*L'Odyssée des idées*](/livres/lodyssee-des-idees/) (2026) consacre une escale à ce travail caché, «&nbsp;Digital Labor&nbsp;: les petites mains de l'intelligence artificielle&nbsp;» (escale&nbsp;246, p.&nbsp;656-658, à partir de l'enquête d'Antonio Casilli), et sa dernière escale prolonge la question vers les robots&nbsp;: «&nbsp;qui décide quels gestes méritent d'être automatisés&nbsp;?&nbsp;» (escale&nbsp;250, p.&nbsp;670).

## Une administration qui calcule peut-elle encore savoir qu'elle se trompe&nbsp;? {#administration}

{{< comprendre >}}**Pas si elle n'apprend ses erreurs que par les recours.** Ceux qui contestent le moins sont ceux qui en ont le moins les moyens&nbsp;: leurs erreurs ne remontent pas, et le modèle les reproduit. D'où la condition que pose la recension&nbsp;: «&nbsp;la correction d'une injustice administrative ne peut reposer sur les seules personnes qu'elle frappe&nbsp;».{{< /comprendre >}}

{{< chaine-etapes id="boucle" >}}

<p class="surtitre-bloc">Ce que disent les textes</p>

[«&nbsp;Gouverner sans être contredit&nbsp;»](https://www.en-attendant-nadeau.fr/2026/11/03/gouverner-sans-etre-contredit-muhlhoff/) (*En attendant Nadeau*, 3&nbsp;novembre 2026) recense *Intelligence artificielle & nouveau fascisme* du philosophe Rainer Mühlhoff (Agone). Le cœur du livre est une expérience de pensée&nbsp;: une administration qui décide de manière à être le moins contestée possible, et n'apprend ses erreurs que par les recours. Or ceux qui contestent le moins sont ceux qui en ont le moins les moyens&nbsp;: «&nbsp;leurs erreurs ne remontent pas, le modèle les reproduit&nbsp;», et, pour cette administration, «&nbsp;le silence des administrés vaut approbation&nbsp;». Stéphane Lalut éprouve la thèse sur un précédent européen que le livre ne cite qu'en note&nbsp;: l'affaire néerlandaise des allocations de garde d'enfants, où les garanties existaient et ont longtemps échoué. La défaillance n'y était pas seulement celle d'un modèle&nbsp;: la commission d'enquête parlementaire impute le désastre à l'application d'une législation rigide plus qu'au modèle seul, et met en cause la justice administrative. La recension en tire une condition&nbsp;: «&nbsp;la correction d'une injustice administrative ne peut reposer sur les seules personnes qu'elle frappe&nbsp;». Et, contre une lecture qui ferait du calcul probabiliste le problème, elle rappelle la loi française de 1898 sur les accidents du travail&nbsp;: ce qui distingue un usage d'un autre «&nbsp;n'est donc pas la probabilité elle-même, mais la destination qu'on lui donne&nbsp;». Sa conclusion&nbsp;: «&nbsp;Le danger commence quand une société perd les moyens de savoir qu'elle se trompe.&nbsp;»

Le jalon «&nbsp;Algorithmes&nbsp;: prédire sans voir, gouverner sans nom&nbsp;» d'*ANTHROPIE* (p.&nbsp;586-590) suit la même logique dans la justice prédictive américaine&nbsp;: le risque calculé met de l'ordre dans les audiences, l'erreur et la stigmatisation «&nbsp;retombent sur les mêmes populations&nbsp;».

## Qui vérifie, quand la réponse est fluide&nbsp;? {#verification}

{{< comprendre >}}**Celui qui la reçoit.** Une réponse bien formée ne dit pas si elle est juste&nbsp;: «&nbsp;L'ordre phrastique impeccable déporte le désordre de la vérification&nbsp;», écrit *ANTHROPIE*. La charge passe à l'usager, à l'enseignant, à l'éditeur, au juge&nbsp;: le livre la nomme «&nbsp;dette de vérification&nbsp;».{{< /comprendre >}}

{{< chaine-etapes id="verification" >}}

<p class="surtitre-bloc">Deux pages du site</p>

{{< vignettes-pages pages="/enseignants/litterature/,/comment-lecriture-a-transforme-la-pensee/" >}}

<p class="surtitre-bloc">Ce que disent les textes</p>

Pour les réponses des grands modèles de langage, *ANTHROPIE* décrit un report de la vérification&nbsp;: «&nbsp;L'ordre phrastique impeccable déporte le désordre de la vérification&nbsp;» (p.&nbsp;589)&nbsp;; le livre parle plus loin d'une «&nbsp;dette de vérification&nbsp;» qui «&nbsp;bascule sur l'usager, l'éditeur, le juge&nbsp;» (p.&nbsp;607). Il en suit les effets à l'école, où une part de la charge passe à l'enseignant, «&nbsp;tenu de vérifier, contextualiser, réécrire&nbsp;» (p.&nbsp;606).

Le report vers le juge se prête à une mesure. Une étude, dont le protocole est préenregistré depuis le 12&nbsp;décembre&nbsp;2026, examine les décisions de justice qui consignent des références juridiques fausses, recensées par la base de Damien Charlotin&nbsp;: elle se propose de mesurer qui accomplit le travail de vérification qu'elles exigent, et qui en supporte le coût. Ses hypothèses, ses règles de décision et sa grille de codage ont été déposées avant que soient codées les affaires appelées à les éprouver&nbsp;: [«&nbsp;La dette de vérification devant les juges&nbsp;: protocole préenregistré&nbsp;»](https://doi.org/10.5281/zenodo.25137597) (Zenodo, 2026).

Deux pages du site traitent cette question. [«&nbsp;Comment l'écriture a-t-elle transformé la pensée&nbsp;?&nbsp;»](/comment-lecriture-a-transforme-la-pensee/) confronte les deux objections du *Phèdre* de Platon à l'écriture aux critères proposés en 2026 pour juger la dépendance à l'IA&nbsp;: une réponse juste n'est pas encore un savoir. L'[activité de littérature pour la Première](/enseignants/litterature/) fait comparer aux élèves deux réponses sur l'auteur d'une citation célèbre, rédigées sur le modèle de celles d'un assistant d'IA, puis chercher la réponse dans les œuvres elles-mêmes.

[«&nbsp;Parler sans savoir à qui&nbsp;»](https://www.en-attendant-nadeau.fr/2026/08/11/parler-sans-savoir-a-qui-ia/) (*En attendant Nadeau*, hors-série «&nbsp;États du livre&nbsp;», 11&nbsp;août 2026) oppose deux régimes culturels. Les formes dominantes se règlent désormais sur les traces de leurs destinataires&nbsp;: Spotify «&nbsp;oriente la suite de l'écoute avant même que vous ayez su si vous aimiez la précédente&nbsp;». Le livre, lui, s'adresse à un lecteur qu'il ne peut ni qualifier d'avance ni rectifier en cours de route&nbsp;; il «&nbsp;vaut sans administrer la preuve de ce qu'il vaut&nbsp;». Ce que le livre conserve, conclut l'article, «&nbsp;c'est un risque&nbsp;: parler sans retour, et tenir que quelque chose vaut même quand rien ne le confirme&nbsp;».

L'escale de *L'Odyssée des idées* consacrée aux algorithmes (escale&nbsp;244, p.&nbsp;651-653) part de la typologie de Dominique Cardon (popularité, autorité, réputation, prédiction) et en tire une leçon&nbsp;: les algorithmes «&nbsp;reconduisent nos habitudes en les donnant pour des choix&nbsp;»&nbsp;; une société qui «&nbsp;se rêve mesurable, prévisible, optimisable&nbsp;» paie ce rêve, car «&nbsp;ce qui ne se mesure pas s'efface&nbsp;».

## D'où vient l'intelligence artificielle&nbsp;? {#histoire}

{{< comprendre >}}**D'une histoire que l'on reconstruit après coup.** Le nom «&nbsp;intelligence artificielle&nbsp;», note la recension, «&nbsp;ne décrit pas un objet&nbsp;: il institue un champ, qui se choisira ensuite des ancêtres&nbsp;». Encore faut-il distinguer la filiation, qui suppose une transmission, de l'analogie, qui n'est qu'une ressemblance&nbsp;: c'est la règle que la recension trouve absente du volume qu'elle discute.{{< /comprendre >}}

<div class="citation-exergue">

> «&nbsp;les ancêtres ne sont pas trouvés, ils sont institués&nbsp;»

<p class="legende-bloc">«&nbsp;Le passé recalculé&nbsp;», <em>En attendant Nadeau</em>, 2&nbsp;septembre 2026.</p>

</div>

<p class="surtitre-bloc">Ce que disent les textes</p>

[«&nbsp;Le passé recalculé&nbsp;»](https://www.en-attendant-nadeau.fr/2026/09/02/le-passe-recalcule/) (*En attendant Nadeau*, 2&nbsp;septembre 2026) recense l'*Histoire culturelle de l'IA* dirigée par Alexandre Gefen (CNRS Éditions). Stéphane Lalut salue un volume qui défait le mythe d'une naissance en 1956, à Dartmouth, et relève ce qu'il laisse sans règle commune&nbsp;: d'un chapitre à l'autre, préfiguration, généalogie, anticipation et filiation ne sont pas distinguées, et le volume «&nbsp;abandonne au lecteur le soin de distinguer la filiation de l'analogie&nbsp;». Le nom même, note-t-il, «&nbsp;ne décrit pas un objet&nbsp;: il institue un champ, qui se choisira ensuite des ancêtres&nbsp;». Il relève aussi que le passé y est instruit quand le présent n'est que constaté&nbsp;: le livre analyse «&nbsp;beaucoup moins les dispositifs, les travailleurs et les choix qui fabriquent aujourd'hui son évidence&nbsp;». Sa conclusion&nbsp;: «&nbsp;les ancêtres ne sont pas trouvés, ils sont institués&nbsp;».

La dernière escale de *L'Odyssée des idées* (escale&nbsp;250, p.&nbsp;667-670), qui [se lit en accès libre](/lesprit-puis-le-corps-le-numerique-apprend-a-parler-puis-a-agir/), arrive au même constat en examinant un à un les penseurs dont on fait les ancêtres de la machine pensante&nbsp;: la filiation Descartes, Spinoza, Newton, Leibniz «&nbsp;est une reconstruction, et aucun d'eux n'avait notre projet&nbsp;»&nbsp;; «&nbsp;la postérité les a enrôlés dans une histoire qu'ils n'avaient pas écrite&nbsp;». L'escale consacrée à Turing (escale&nbsp;191, p.&nbsp;526-527) part de sa conférence du 20&nbsp;février 1947 devant la London Mathematical Society&nbsp;: refusant à la machine intelligente le privilège de l'infaillibilité, il y plaçait l'erreur au cœur de l'intelligence.

## Ce que sont ces textes {#limites}

- **Une lecture de l'intelligence artificielle comme fait économique, historique, politique, culturel et social.** Aucun de ces textes n'étudie le fonctionnement des modèles&nbsp;: *ANTHROPIE* en expose le principe en quelques lignes (p.&nbsp;605) pour en lire les effets.
- **Des lectures critiques et un texte d'intervention.** Trois recensions et un compte rendu discutent les enquêtes et les thèses d'autres auteurs, dont ils dégagent un mécanisme, un précédent ou une règle absente&nbsp;; l'article de *Terrestres* est un texte d'intervention. Une seule mesure originale&nbsp;: celle de la page sur les data centers, sur le réseau électrique français.
- **Une lecture faite après coup.** Le fil décrit ici est une lecture de ces textes, faite après leur parution&nbsp;; les quatre questions qui organisent la page n'en font pas une théorie.

## Les textes, un par un {#corpus}

| Texte | Genre, revue, date | Ouvrage discuté | Ce que le texte apporte |
|---|---|---|---|
| [«&nbsp;“Votre cloud, notre fournaise”&nbsp;»](https://www.terrestres.org/2026/01/22/resister-a-la-dematerialisation-depuis-marseille/) | article, *Terrestres*, 22/01/2026 | — | les data centers de Marseille lus comme transfert de coûts vers des quartiers&nbsp;; la notion de dette entropique |
| [«&nbsp;La nécessité fabriquée&nbsp;»](https://www.en-attendant-nadeau.fr/2026/05/05/le-grand-enfumage/) | recension, *En attendant Nadeau*, 05/05/2026 | L. Welgryn et T. Alves Da Costa, *IA. Le grand enfumage* (Payot) | la nécessité fabriquée avant d'être prouvée&nbsp;; quatre verrous&nbsp;; le scénario non examiné |
| [AWP-06](/awp/awp-06/) | working paper, Zenodo, 07/05/2026 | — | le coût d'infrastructure devenu dette&nbsp;; quatre [registres de coûts couplés](/glossaire/#registres-de-couts-couples) |
| [«&nbsp;Parler sans savoir à qui&nbsp;»](https://www.en-attendant-nadeau.fr/2026/08/11/parler-sans-savoir-a-qui-ia/) | article, *En attendant Nadeau*, 11/08/2026 | — | le livre, forme qui ne se règle pas sur les traces de ses lecteurs |
| [«&nbsp;Le passé recalculé&nbsp;»](https://www.en-attendant-nadeau.fr/2026/09/02/le-passe-recalcule/) | recension, *En attendant Nadeau*, 02/09/2026 | A. Gefen (dir.), *Histoire culturelle de l'IA* (CNRS Éditions) | filiation ou analogie&nbsp;: la règle historiographique absente&nbsp;; le présent non instruit |
| [Compte rendu de *The Last Human Job*](https://journals.openedition.org/sdt/50224) | compte rendu, *Sociologie du travail*, 09/09/2026, DOI 10.4000/16rju | A. J. Pugh (Princeton University Press) | le transfert du non-mesuré, lu dans l'enquête&nbsp;; la lecture en miroir du travail qui fabrique l'IA |
| [«&nbsp;Gouverner sans être contredit&nbsp;»](https://www.en-attendant-nadeau.fr/2026/11/03/gouverner-sans-etre-contredit-muhlhoff/) | recension, *En attendant Nadeau*, 03/11/2026 | R. Mühlhoff, *Intelligence artificielle & nouveau fascisme* (Agone) | le précédent néerlandais&nbsp;; la loi de 1898&nbsp;; les conditions d'une décision révisable |
| [*ANTHROPIE*](/livres/anthropie-ordre-ici-dette-ailleurs/), jalons 2013 et 2022 | livre, 2025 | — | algorithmes et grands modèles de langage lus comme reports de coûts (p.&nbsp;586-590, 605-608) |
| [*L'Odyssée des idées*](/livres/lodyssee-des-idees/), escales 191, 244, 246 et 250 | livre, 2026 | — | Turing&nbsp;; les algorithmes et nos traces&nbsp;; le travail caché&nbsp;; la lignée reconstruite et l'automatisation du geste |

## Un prolongement possible&nbsp;: l'hypothèse de l'auteur {#hypothese-auteur}

Le fil de ces textes rejoint une hypothèse que l'auteur développe dans ses livres et ses working papers, et qu'il présente comme telle&nbsp;:

{{< canonical-definition >}}

Les recensions et le compte rendu ne l'appliquent pas&nbsp;: ils discutent les livres d'autres auteurs, et le rapprochement est fait ici, après coup.

## Questions fréquentes {#questions-frequentes}

{{< faq-visible >}}
