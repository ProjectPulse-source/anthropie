---
title: "Pourquoi la dette publique augmente-t-elle ?"
description: "La dette publique française a doublé en part de PIB en trente ans. Intérêts et croissance se sont presque compensés, en deux périodes opposées ; les déficits hors intérêts apportent l'essentiel de la hausse. Dépenses ou recettes : la réponse change avec les années comparées. Décomposition Eurostat."
chapo: "Entre {dyn.annee_depart} et {dyn.annee_fin}, la dette publique française est passée de {dyn.dette_depart} % à {dyn.dette_fin} % du PIB : elle a doublé en part de la richesse produite. Sur ces {dyn.hausse} points de PIB, les déficits publics hors intérêts, dits primaires, en apportent {dyn.deficits_primaires}. Ce bilan dit par où la dette a augmenté, pas pourquoi les déficits ont existé."
og_title: "Pourquoi la dette publique augmente-t-elle ?"
og_image: "images/og-dette-dynamique.jpg"
og_image_alt: "Carte de partage : « Pourquoi la dette a doublé » — cascade de la dette française en points de PIB, de 1995 à 2025 : intérêts, croissance nominale, déficits primaires, ajustements flux-stock."
date: 2026-09-30
lastmod: 2026-11-17
# Volet 1 du dossier dette (arbitrage PRO-20260930-092814, option E). Créé le 30/09/2026 sur décision de l'auteur,
# qui lève pour cette page le gel des nouveaux ensembles jusqu'au 25/10 (feuille de route GEO). Test décisif passé :
# la décomposition se referme exactement (résidu flux-stock = témoin comptable), scripts/update_dette_dynamique.py.
# Refonte du 11/10/2026 (scénario B+, arbitrage de phase A : D:\PRO\06_PROMOTION\RECHERCHE_LYCEES_LECTURE_2026-10-09\
# REFONTE_PILOTE\DETTE\PHASE_A_ARBITRAGE_POURQUOI_AUGMENTE.md). Bilingue : toute correction se reporte dans _index.en.md.
donnees: [dette_dynamique]
journal:  # révisions qui changent la lecture de la page (partials/page-date-visible.html affiche la plus récente)
  - {date: 2026-11-17, texte: "Reprise : sources relues, comparaison à l'aveugle des versions et vérification contradictoire. Le renvoi vers « Inflation » ne promet plus une mesure que cette page ne fait pas ; « avant 2008 », « seul le FMI » et « apparu après 2008 » corrigés sur pièce (garde nouvelle du générateur) ; taux de Clavères défini comme au Trésor-Éco n° 334 ; mécanisme de l'inflation précisé dans la réponse fréquente."}
  - {date: 2026-11-06, texte: "Ajout : section « Baisses d'impôts ou recettes qui ralentissent ? », qui sépare, avec les comptes de la Cour des comptes, les mesures décidées de l'évolution spontanée des prélèvements obligatoires, et montre qu'une part du recul des recettes tient à la façon de compter les crédits d'impôt restituables, dont le CICE, qui a son pendant en dépense."}
  - {date: 2026-11-05, texte: "Correction : la page attribuait à la Commission une « part conjoncturelle et ponctuelle » du déficit qu'elle calculait elle-même, en rapprochant le solde observé d'Eurostat et le solde structurel de la Commission (deux éditions, deux dénominateurs). Ce chiffre est retiré ; seul reste celui du FMI, tiré d'une même édition."}
  - {date: 2026-11-02, texte: "Comptes d'Eurostat du 21 octobre 2026 : en 2025, le taux implicite repasse légèrement au-dessus de la croissance nominale ; « la croissance l'emporte chaque année depuis 2017, sauf en 2020 » devient « jusqu'en 2024 »."}
  - {date: 2026-10-18, texte: "Ajout : section « Conjoncture ou structure ? », le déficit primaire corrigé du cycle selon la Commission, le FMI et l'OCDE, et sa décomposition en recettes et dépenses."}
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html)
  jeu: "dette_dynamique"
  nom: "Pourquoi la dette publique française augmente : décomposition de la variation du ratio dette/PIB"
  description: "Décomposition annuelle, de {dyn.annee_depart} à {dyn.annee_fin}, de la variation du ratio dette/PIB des administrations publiques françaises en effet des intérêts, effet de la croissance nominale, solde primaire et ajustements flux-stock ; dépenses, recettes et solde en % du PIB ; solde primaire corrigé du cycle selon la Commission européenne (AMECO, avec ses recettes et dépenses corrigées), le FMI et l'OCDE ; ratios contrôlés contre ceux que publie Eurostat ; décomposition de l'évolution des prélèvements obligatoires (taux de l'INSEE, mesures nouvelles et évolution spontanée selon la Cour des comptes). Séries des producteurs lues par programme, sauf les chiffres repris des rapports de la Cour des comptes, transcrits et vérifiés contre ces rapports."
  couverture_temporelle: "{dyn.annee_depart}/{dyn.annee_fin}"
  couverture_spatiale: "France"
  doi: "10.5281/zenodo.23995830"  # DOI de concept Zenodo (toujours la dernière version), publié le 06/11/2026 ; dépôt = ces fichiers moins les séries du FMI (réutilisation commerciale soumise à autorisation)
  variables:
    - {nom: "Variation du ratio dette/PIB", unite: "points de PIB"}
    - {nom: "Effet des intérêts", unite: "points de PIB", description: "contribution comptable au ratio, non somme versée"}
    - {nom: "Effet de la croissance nominale", unite: "points de PIB"}
    - {nom: "Contribution du solde primaire", unite: "points de PIB", description: "déficit hors intérêts ; négative en cas d'excédent"}
    - {nom: "Ajustements flux-stock", unite: "points de PIB"}
    - {nom: "Dépenses, recettes et solde des administrations publiques", unite: "% du PIB"}
  sources:
    - "https://ec.europa.eu/eurostat/databrowser/view/gov_10dd_edpt1/default/table?lang=fr"
    - "https://ec.europa.eu/eurostat/databrowser/view/gov_10a_main/default/table?lang=fr"
    - "https://economy-finance.ec.europa.eu/economic-research-and-databases/economic-databases/ameco-database_en"
    - "https://www.imf.org/external/datamapper/datasets/FM"
    - "https://data-explorer.oecd.org/"
    - "https://www.insee.fr/fr/statistiques/2381412"
    - "https://www.vie-publique.fr/rapport/303867-la-situation-et-les-perspectives-des-finances-publiques-2026"  # Cour des comptes, rapport de juin 2026 (dernier millésime des mesures nouvelles)
  mots: ["dette publique", "France", "déficit primaire", "effet boule de neige", "taux implicite", "croissance nominale", "dépenses publiques", "recettes publiques", "Eurostat"]
  fichiers: ["dette_dynamique.csv", "dette_dynamique.json"]
  citation: ["https://doi.org/10.5281/zenodo.23143030"]  # AWP-09 : méthode et témoin de cette décomposition
faq:
  - question: "Les intérêts font-ils monter la dette ?"
    answer: "Oui : ils sont une charge réelle, qui accroît le besoin de financement. Mais la croissance du PIB nominal fait baisser le ratio dette/PIB en agrandissant son dénominateur, et sur trente ans elle a presque compensé la contribution comptable des intérêts ({dyn.effet_interets} points, contre {dyn.effet_croissance} de baisse). Cette compensation est faite de deux périodes opposées : avant {dyn.tc_bascule}, l'effet net a ajouté {dyn.tc_avant_abs} points au ratio ; depuis, il en a retiré {dyn.tc_apres_abs}. En {dyn.annee_fin}, selon des comptes encore révisables, taux implicite et croissance nominale étaient presque égaux ({dyn.taux_implicite_dernier} % et {dyn.croissance_derniere} %)."
  - question: "La dette vient-elle de trop de dépenses ou de pas assez de recettes ?"
    answer: "Ces comptes ne le tranchent pas : un déficit primaire est un écart, qui peut venir de l'une, de l'autre ou des deux. Sur les séries d'Eurostat, le diagnostic change avec les années comparées : de {dyn.ofce_debut} à {dyn.ofce_fin}, les recettes publiques varient de {dyn.ofce_rec} {dyn.ofce_rec_pt} de PIB et les dépenses hors intérêts de {dyn.ofce_dep_hi} ; de {dyn.tresor_debut} à {dyn.tresor_fin}, les dépenses hors intérêts de {dyn.tresor_dep_hi} et les recettes de {dyn.tresor_rec} ; de {dyn.tresor_debut} à {dyn.ofce_fin}, les recettes de {dyn.croise_rec} et les dépenses hors intérêts de {dyn.croise_dep_hi}. L'année d'arrivée compte autant que l'année de départ."
  - question: "L'inflation fait-elle baisser la dette ?"
    answer: "Elle peut faire baisser le ratio quand elle porte la croissance du PIB nominal au-dessus du taux d'intérêt moyen payé sur la dette (le taux implicite). De 2021 à 2023, la croissance nominale — hausse des prix comprise — a produit un effet taux-croissance de −{dyn.effet_2021_2023} points, alors que les déficits primaires en ajoutaient {dyn.deficits_2021_2023} ; cette décomposition ne sépare pas la part des prix de celle de la croissance réelle. L'inflation ne le fait pas sans coût : elle réduit la valeur réelle des créances nominales, et elle renchérit les titres indexés sur l'inflation."
  - question: "Un déficit primaire, est-ce trop de dépenses ?"
    answer: "Pas nécessairement : c'est un écart entre dépenses et recettes hors intérêts, qui peut venir de dépenses en hausse, de recettes en baisse, ou d'une récession qui fait les deux à la fois. Ces données mesurent l'écart ; elles ne disent pas lequel de ses deux termes il faudrait corriger."
ressource:  # index /ressources/ (layouts/ressources/list.html)
  type: ["quantitatif", "explicatif-causal"]  # protocole de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/pourquoi-la-dette-publique-augmente.md"  # fiche de conception (règle 12)
  refonte: "2026-10-11"  # date de la relecture attestée ; absente = page pas encore refondue
  bloc: "dette"
  livres: ["dette-publique-qui-paie-vraiment"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 5
  nature: "Séries officielles (Eurostat) décomposées et calculs de l'auteur"
---

{{< dossier-dette volet="hausse" >}}

{{< reutiliser-ancre >}}

<p class="donnees-ligne"><span class="badge-donnees">Données mises à jour le {{< dyn-val "date_donnees" >}}</span> France, administrations publiques, séries Eurostat de {{< dyn-val "annee_depart" >}} à {{< dyn-val "annee_fin" >}}. Télécharger&nbsp;: <a href="/dette_dynamique.csv">CSV</a> · <a href="/dette_dynamique.json">JSON</a> · <a href="#sources">méthode</a></p>

## Comment se décompose la hausse du ratio dette/PIB&nbsp;? {#cascade}

<div class="figure-lecture">
<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/dette-dynamique-cascade-m.svg" width="300" height="643">
    <img src="/img/dette-dynamique-cascade.svg" alt="Cascade en points de PIB : la dette française part de {{< dyn-val "dette_depart" >}} % fin {{< dyn-val "annee_depart" >}} ; l'effet des intérêts l'aurait poussée de {{< dyn-val "effet_interets" >}} points, la croissance du PIB nominal en efface {{< dyn-val "effet_croissance" >}} ; les déficits primaires ajoutent {{< dyn-val "deficits_primaires" >}} points et les ajustements flux-stock {{< dyn-val "flux_stock" >}} ; la dette atteint {{< dyn-val "dette_fin" >}} % fin {{< dyn-val "annee_fin" >}}. Contributions comptables cumulées, non des sommes versées." width="720" height="413" loading="lazy">
  </picture>
  <figcaption>Décomposition cumulée de la variation du ratio dette/PIB, France, {{< dyn-val "annee_depart" >}}-{{< dyn-val "annee_fin" >}}, en points de PIB (Eurostat). Bleu&nbsp;: le stock&nbsp;; orange&nbsp;: ce qui le fait monter&nbsp;; gris&nbsp;: ce qui le fait baisser.</figcaption>
</figure>
<div class="figure-lecture__texte">
<div class="resultat-phrase">

**Le résultat en une phrase.** Les intérêts ({{< dyn-val "effet_interets" >}} points) et la croissance du PIB nominal (−{{< dyn-val "effet_croissance" >}}) se compensent presque&nbsp;: leur effet net n'est que de {{< dyn-val "effet_net" >}} {{< dyn-val "effet_net_pt" >}} sur trente ans, mais il additionne deux périodes opposées, {{< dyn-val "tc_avant" >}} points avant {{< dyn-val "tc_bascule" >}} et {{< dyn-val "tc_apres" >}} depuis&nbsp;; les ajustements flux-stock, ce qui ne passe pas par le déficit, ajoutent {{< dyn-val "flux_stock_nb" >}} points.

</div>

**Comment des intérêts payés peuvent-ils «&nbsp;s'annuler&nbsp;»&nbsp;?** Ils ne s'annulent pas&nbsp;: ils sont une charge réelle&nbsp;; toutes choses égales par ailleurs, ils augmentent le besoin de financement et contribuent à accroître la dette. Mais la page mesure un ratio, la dette rapportée à la richesse produite dans l'année, et cette richesse grossit elle aussi.

</div>
</div>

<div class="paire">
<div>

Prenez une dette égale au PIB et isolez les intérêts, sans autre dépense, recette ni opération financière, en les finançant par un nouvel emprunt&nbsp;: si les intérêts de l'année augmentent la dette d'un cinquantième et que le PIB augmente aussi d'un cinquantième, la dette a augmenté en euros, mais le ratio n'a pas bougé. Les intérêts n'ont pas disparu&nbsp;: c'est la progression du dénominateur qui compense leur effet sur le ratio.

</div>
<div>

Les {{< dyn-val "effet_interets" >}} points «&nbsp;effacés&nbsp;» pour l'essentiel par la croissance sont donc des contributions, cumulées sur trente ans, à l'évolution d'un ratio, pas une somme versée égale à {{< dyn-val "effet_interets" >}}&nbsp;% du PIB. Qui reçoit ces intérêts et qui supporte ce que la dette coûte est l'objet de [Qui paie vraiment la dette publique&nbsp;?](/qui-paie-la-dette-publique/)

</div>
</div>

## Année par année, quels termes contribuent à la variation du ratio&nbsp;? {#annee-par-annee}

<div class="figure-lecture">
<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/dette-dynamique-annuelle-m.svg" width="300" height="725">
    <img src="/img/dette-dynamique-annuelle.svg" alt="Barres empilées par année, de {{< dyn-val "annee_premiere_variation" >}} à {{< dyn-val "annee_fin" >}}, en points de PIB : déficits primaires en orange, effet taux-croissance en bleu, ajustements flux-stock en gris, variation du ratio en point noir. Deux pics, 2009 (+{{< dyn-val "hausse_2009" >}} points) et 2020 (+{{< dyn-val "hausse_2020" >}}) ; un effet taux-croissance de −{{< dyn-val "effet_2021_2023" >}} points en 2021-2023." width="720" height="369" loading="lazy">
  </picture>
  <figcaption>Contributions annuelles à la variation du ratio dette/PIB, France (Eurostat). La somme des trois barres égale la variation, marquée par le point noir. Ici, les couleurs désignent des termes, non le sens de leur effet comme dans la cascade.</figcaption>
</figure>
<div class="figure-lecture__texte">

Trois périodes se dégagent&nbsp;: l'effet taux–croissance domine la première, les déficits primaires les deux suivantes, et l'effet taux–croissance change de signe dans la dernière. La bascule de {{< dyn-val "tc_bascule" >}}, qui partage la série en deux pour l'effet taux–croissance, tombe à l'intérieur de la deuxième période.

</div>
</div>

<div class="paire">
<div>

**{{< dyn-val "p1_lib" >}}&nbsp;: l'effet taux–croissance.** Le ratio gagne {{< dyn-val "p1_hausse_abs" >}} points. Le taux implicite de la dette, c'est-à-dire le taux moyen auquel revient l'ensemble de la dette, dépasse alors, en moyenne, la croissance nominale&nbsp;: l'effet taux–croissance ajoute {{< dyn-val "p1_taux_croissance_abs" >}} points, quand le solde primaire, proche de l'équilibre et parfois excédentaire, contribue pour {{< dyn-val "p1_deficits" >}}.

**{{< dyn-val "p2_lib" >}}&nbsp;: les déficits primaires.** Le ratio gagne {{< dyn-val "p2_hausse_abs" >}} points, dont {{< dyn-val "p2_deficits" >}} par les déficits primaires et {{< dyn-val "p2_taux_croissance" >}} par l'effet taux–croissance. L'année 2009 compte à elle seule {{< dyn-val "hausse_2009" >}} points&nbsp;: le déficit primaire se creuse, le PIB recule et les ajustements flux-stock pèsent aussi, trois mouvements qui coïncident avec la crise financière.

</div>
<div>

**{{< dyn-val "p3_lib" >}}&nbsp;: la croissance nominale freine le ratio, les déficits le poussent.** Le ratio gagne {{< dyn-val "p3_hausse_abs" >}} points. En 2020, il bondit de {{< dyn-val "hausse_2020" >}} points, avec la crise sanitaire. De 2021 à 2023, la forte croissance du PIB nominal, hausse des prix comprise, fait baisser le ratio&nbsp;: l'effet taux–croissance retire {{< dyn-val "effet_2021_2023" >}} points au ratio, plus que les déficits primaires n'en ajoutent ({{< dyn-val "deficits_2021_2023" >}}). Cette décomposition ne sépare pas la part des prix de celle de la croissance réelle&nbsp;; [L'inflation a-t-elle allégé la dette&nbsp;?](/inflation-et-dette-publique/) mesure autre chose&nbsp;: ce que l'inflation non prévue de 2021-2023 a retiré à la valeur réelle des paiements promis sur la dette de l'État à taux fixe. Depuis 2024, le ratio remonte.

</div>
</div>

<div class="paire">
<div>

**Le taux implicite remonte depuis son point bas de {{< dyn-val "ti_creux_an" >}}, surtout par un saut en 2022.** Après {{< dyn-val "ti_creux" >}}&nbsp;% en {{< dyn-val "ti_creux_an" >}}, il augmente légèrement en 2021 ({{< dyn-val "ti_2021" >}}&nbsp;%), bondit en 2022 ({{< dyn-val "ti_2022" >}}&nbsp;%), puis progresse plus lentement. Ce saut ne vient pas seulement du renouvellement des titres aux taux nouveaux&nbsp;: en 2022, l'inflation a aussi fortement accru la charge comptabilisée des obligations de l'État indexées sur les prix, selon le rapport du Sénat sur les comptes de l'année. Les comptes présentés ici ne permettent pas de séparer la part de chaque mécanisme dans le taux implicite de l'ensemble des administrations publiques.

</div>
<div>

**Les comptes de {{< dyn-val "annee_fin" >}} restent révisables.** Ceux de cette page sont les séries d'Eurostat {{< dyn-val "maj_long" >}}. {{< dyn-val "insee_phrase" >}} Cette année-là, taux implicite ({{< dyn-val "taux_implicite_dernier" >}}&nbsp;%) et croissance nominale ({{< dyn-val "croissance_derniere" >}}&nbsp;%) sont presque égaux, et l'effet taux–croissance est voisin de zéro&nbsp;: un écart aussi mince ne dit pas dans quel sens l'effet ira ensuite.

</div>
</div>

Sur les {{< dyn-val "annees_total" >}} années de la série, le solde primaire n'a été excédentaire que {{< dyn-val "annees_excedent" >}} fois. Ce décompte décrit une récurrence&nbsp;; il ne dit pas si chacun de ces déficits était souhaitable, évitable ou conjoncturel.

## Trop de dépenses ou pas assez de recettes&nbsp;? {#depenses-recettes}

Le déficit primaire est l'écart entre les dépenses hors intérêts et les recettes publiques. Il ne dit pas si cet écart vient d'une hausse des dépenses, d'une baisse des recettes ou des deux à la fois. Pour le décrire, il faut choisir deux années et comparer, entre elles, dépenses et recettes en part de PIB. Les séries d'Eurostat donnent alors des réponses différentes selon les années choisies.

- **De {{< dyn-val "ofce_debut" >}} à {{< dyn-val "ofce_fin" >}}**, la période retenue par l'OFCE&nbsp;: les recettes publiques varient de {{< dyn-val "ofce_rec" >}} {{< dyn-val "ofce_rec_pt" >}} de PIB, les dépenses hors intérêts de {{< dyn-val "ofce_dep_hi" >}}. Le recul des recettes domine.
- **De {{< dyn-val "tresor_debut" >}} à {{< dyn-val "tresor_fin" >}}**, la période retenue par la direction générale du Trésor&nbsp;: les dépenses hors intérêts varient de {{< dyn-val "tresor_dep_hi" >}} {{< dyn-val "tresor_dep_hi_pt" >}}, les recettes de {{< dyn-val "tresor_rec" >}}. La hausse des dépenses domine.
- **De {{< dyn-val "tresor_debut" >}} à {{< dyn-val "ofce_fin" >}}**, la fenêtre commune aux deux&nbsp;: les dépenses hors intérêts varient de {{< dyn-val "croise_dep_hi" >}} {{< dyn-val "croise_dep_hi_pt" >}}, les recettes de {{< dyn-val "croise_rec" >}}. Le recul des recettes domine de nouveau.

<div class="paire">
<div>

**Le diagnostic dépend des deux bornes.** Il change avec l'année de départ, mais aussi avec l'année d'arrivée&nbsp;: en finissant en {{< dyn-val "ofce_fin" >}} plutôt qu'en {{< dyn-val "tresor_fin" >}}, la même année de départ donne la conclusion inverse. Deux comparaisons exactes, sur des périodes différentes, peuvent donc conduire à des constats descriptifs opposés — aucune ne suffit, à elle seule, à établir les causes des déficits ni à désigner la politique qu'il aurait fallu conduire. La page mesure un même indicateur d'Eurostat sur ces fenêtres&nbsp;; elle ne rend pas équivalents les travaux de l'OFCE et du Trésor, qui diffèrent aussi par leurs définitions et leurs questions&nbsp;: devant l'un ou l'autre de ces travaux, il faut d'abord demander&nbsp;: «&nbsp;de quelle année à quelle année&nbsp;?&nbsp;». Deux fenêtres également exactes ne sont pas pour autant également pertinentes&nbsp;: une période se justifie par la question posée (l'effet de décisions prises depuis telle date, la situation d'avant une crise), non par le résultat qu'elle donne. 

</div>
<div>

**Ce qui retourne la conclusion entre les deux fenêtres qui partent de {{< dyn-val "tresor_debut" >}}, ce sont les recettes.** Les dépenses hors intérêts varient de la même quantité dans les deux fenêtres, à l'arrondi près&nbsp;; les recettes, elles, remontent de {{< dyn-val "rec_fin_abs" >}} {{< dyn-val "rec_fin_pt" >}} de PIB en {{< dyn-val "tresor_fin" >}}. Sur {{< dyn-val "tresor_debut" >}}-{{< dyn-val "tresor_fin" >}}, la hausse des dépenses ne l'emporte sur le recul des recettes que de {{< dyn-val "tresor_marge" >}}&nbsp;point&nbsp;: une révision des comptes de cet ordre suffirait à retourner le constat. Le constat sur {{< dyn-val "ofce_debut" >}}-{{< dyn-val "ofce_fin" >}}, qui s'arrête avant {{< dyn-val "tresor_fin" >}}, ne dépend pas de cette révision. C'est l'atténuation du recul des recettes, non un mouvement des dépenses, qui fait basculer leur poids relatif. Ces mouvements sont mesurés en part de PIB&nbsp;: ils peuvent venir du numérateur, du dénominateur, ou des deux. Et un déficit qui se réduit n'a pas disparu&nbsp;: en {{< dyn-val "tresor_fin" >}}, le solde primaire reste déficitaire et la dette continue de monter. Ces comparaisons, sur des comptes encore révisables, ne disent pas quelles décisions ont produit ces mouvements, ni ce qu'il faudrait corriger. Ce que l'OFCE et la direction générale du Trésor en concluent, et sur quels objets, est confronté plus bas.

</div>
</div>

## Conjoncture ou structure&nbsp;? {#conjoncture}

Un déficit peut tenir à la conjoncture&nbsp;: quand l'activité reste sous son niveau potentiel (celui qu'elle pourrait soutenir durablement sans tensions sur les prix), les recettes fléchissent et certaines dépenses augmentent, puis le déficit se résorbe avec la reprise. Il peut aussi être structurel, et demeurer quand l'économie revient à son potentiel. Trois institutions estiment ce partage, chacune avec sa méthode&nbsp;: la Commission européenne, le FMI et l'OCDE.

<div class="figure-lecture">
<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/dette-dynamique-conjoncture-m.svg" width="300" height="778">
    <img src="/img/dette-dynamique-conjoncture.svg" alt="Courbes du solde primaire corrigé du cycle, en % du PIB potentiel : FMI depuis 1996, Commission et OCDE depuis 2010, et solde observé en gris. Sur {{< dyn-val "cs_avant_lib" >}} puis {{< dyn-val "cs_apres_lib" >}} : Commission {{< dyn-val "cs_ce_avant" >}} puis {{< dyn-val "cs_ce_apres" >}}, FMI {{< dyn-val "cs_fmi_avant" >}} puis {{< dyn-val "cs_fmi_apres" >}}, OCDE {{< dyn-val "cs_ocde_avant" >}} puis {{< dyn-val "cs_ocde_apres" >}}." width="720" height="373" loading="lazy" decoding="async">
  </picture>
  <figcaption>Solde primaire corrigé du cycle selon trois estimations (FMI depuis 1996, Commission et OCDE depuis 2010), et solde primaire observé (Eurostat). Les zones grises marquent les deux périodes comparées.</figcaption>
</figure>
<div class="figure-lecture__texte">

**Sur {{< dyn-val "cs_apres_lib" >}}, le déficit ne se résorberait pas avec la seule conjoncture.** Corrigé du cycle, le solde primaire est plus bas sur {{< dyn-val "cs_apres_lib" >}} que sur {{< dyn-val "cs_avant_lib" >}} dans les trois estimations&nbsp;: de {{< dyn-val "cs_ce_saut_pt" >}} selon la Commission ({{< dyn-val "cs_ce_avant" >}}&nbsp;% puis {{< dyn-val "cs_ce_apres" >}}&nbsp;% du PIB potentiel), de {{< dyn-val "cs_fmi_saut_pt" >}} selon le FMI ({{< dyn-val "cs_fmi_avant" >}}&nbsp;% puis {{< dyn-val "cs_fmi_apres" >}}&nbsp;%) et de {{< dyn-val "cs_ocde_saut_pt" >}} selon l'OCDE ({{< dyn-val "cs_ocde_avant" >}}&nbsp;% puis {{< dyn-val "cs_ocde_apres" >}}&nbsp;%). Sur {{< dyn-val "cs_apres_lib" >}}, l'écart, calculé ici, entre le solde observé et le solde corrigé du cycle que le FMI publie dans la même édition est de {{< dyn-val "cs_fmi_conj_pt" >}}, l'un rapporté au PIB, l'autre au PIB potentiel.

**Ce sont trois estimations, et elles ne coïncident pas.** La Commission et l'OCDE retirent aussi les mesures ponctuelles (recettes ou dépenses exceptionnelles, sans lendemain), le FMI non&nbsp;; et chacune repose sur une estimation de la production potentielle, qui n'est pas une mesure et se révise. La page donne les trois valeurs, sans en faire la moyenne.

</div>
</div>

<div class="paire">
<div>

**En moyenne sur {{< dyn-val "cs_long_lib" >}}, le solde corrigé du cycle était proche de l'équilibre.** Des trois soldes de la figure, seul celui du FMI y est tracé avant 2010&nbsp;; l'OCDE publie son solde sous-jacent depuis 1995, et la Commission son solde corrigé du cycle depuis 1978. Son solde primaire corrigé du cycle vaut en moyenne {{< dyn-val "cs_fmi_long" >}}&nbsp;% du PIB potentiel sur {{< dyn-val "cs_long_lib" >}}, {{< dyn-val "cs_fmi_crise" >}}&nbsp;% sur {{< dyn-val "cs_crise_lib" >}}, {{< dyn-val "cs_fmi_avant" >}}&nbsp;% sur {{< dyn-val "cs_avant_lib" >}}, puis {{< dyn-val "cs_fmi_apres" >}}&nbsp;% sur {{< dyn-val "cs_apres_lib" >}}. Cette moyenne réunit des excédents à la fin des années 1990 et des déficits dès 2002&nbsp;: le déficit corrigé précède la crise de 2008&nbsp;; creusé après elle, il a été en partie résorbé, et celui d'après 2020 ne l'est pas à ce jour. Cette succession date les dégradations&nbsp;; elle ne suffit pas à établir que les crises les ont produites.

</div>
<div>

**Par où&nbsp;: les recettes sur la période récente, les dépenses sur la longue.** Les recettes et les dépenses hors intérêts corrigées du cycle que publie la Commission redonnent exactement son solde corrigé. De {{< dyn-val "cs_avant_lib" >}} à {{< dyn-val "cs_apres_lib" >}}, ce solde baisse de {{< dyn-val "cs_ca_saut_pt" >}}&nbsp;: les recettes corrigées reculent de {{< dyn-val "cs_rec_pt" >}}, les dépenses corrigées varient de {{< dyn-val "cs_dep" >}}&nbsp;point. Le solde structurel cité plus haut baisse de {{< dyn-val "cs_ce_saut_pt" >}}, un écart qui peut tenir à ce qu'il retire aussi les mesures ponctuelles, surtout présentes en 2019. Depuis {{< dyn-val "cs_long_lib" >}} en revanche, les dépenses corrigées ont augmenté de {{< dyn-val "cs_l_dep" >}}&nbsp;points de PIB potentiel et les recettes de {{< dyn-val "cs_l_rec" >}}&nbsp;: sur la longue période, la hausse des dépenses domine. Comme pour les fenêtres de l'OFCE et du Trésor plus haut, la réponse dépend des années comparées.

</div>
</div>

**Ce que ce partage ne dit pas.** Une recette corrigée du cycle qui baisse mêle les baisses d'impôts décidées et le rendement spontané de l'impôt, qui peut croître moins vite que l'économie. Ces séries ne séparent pas les deux&nbsp;: elles disent où le déficit s'est creusé, et que la conjoncture ne suffit pas à l'expliquer, non quelles décisions l'ont creusé. Les comptes de la Cour des comptes les séparent&nbsp;; la section suivante les rapproche des séries d'Eurostat et de l'INSEE, et montre qu'une part de ce recul des recettes a son pendant en dépense.

<details class="repli"><summary>Les valeurs année par année, les définitions et les éditions</summary>

| Année | Commission, structurel | FMI, corrigé du cycle | OCDE, sous-jacent | Observé (Eurostat) |
|---|---|---|---|---|
| 2015 | {{< dyn-val "cs_2015_ce" >}} | {{< dyn-val "cs_2015_fmi" >}} | {{< dyn-val "cs_2015_ocde" >}} | {{< dyn-val "cs_2015_obs" >}} |
| 2016 | {{< dyn-val "cs_2016_ce" >}} | {{< dyn-val "cs_2016_fmi" >}} | {{< dyn-val "cs_2016_ocde" >}} | {{< dyn-val "cs_2016_obs" >}} |
| 2017 | {{< dyn-val "cs_2017_ce" >}} | {{< dyn-val "cs_2017_fmi" >}} | {{< dyn-val "cs_2017_ocde" >}} | {{< dyn-val "cs_2017_obs" >}} |
| 2018 | {{< dyn-val "cs_2018_ce" >}} | {{< dyn-val "cs_2018_fmi" >}} | {{< dyn-val "cs_2018_ocde" >}} | {{< dyn-val "cs_2018_obs" >}} |
| 2019 | {{< dyn-val "cs_2019_ce" >}} | {{< dyn-val "cs_2019_fmi" >}} | {{< dyn-val "cs_2019_ocde" >}} | {{< dyn-val "cs_2019_obs" >}} |
| 2020 | {{< dyn-val "cs_2020_ce" >}} | {{< dyn-val "cs_2020_fmi" >}} | {{< dyn-val "cs_2020_ocde" >}} | {{< dyn-val "cs_2020_obs" >}} |
| 2021 | {{< dyn-val "cs_2021_ce" >}} | {{< dyn-val "cs_2021_fmi" >}} | {{< dyn-val "cs_2021_ocde" >}} | {{< dyn-val "cs_2021_obs" >}} |
| 2022 | {{< dyn-val "cs_2022_ce" >}} | {{< dyn-val "cs_2022_fmi" >}} | {{< dyn-val "cs_2022_ocde" >}} | {{< dyn-val "cs_2022_obs" >}} |
| 2023 | {{< dyn-val "cs_2023_ce" >}} | {{< dyn-val "cs_2023_fmi" >}} | {{< dyn-val "cs_2023_ocde" >}} | {{< dyn-val "cs_2023_obs" >}} |
| 2024 | {{< dyn-val "cs_2024_ce" >}} | {{< dyn-val "cs_2024_fmi" >}} | {{< dyn-val "cs_2024_ocde" >}} | {{< dyn-val "cs_2024_obs" >}} |
| 2025 | {{< dyn-val "cs_2025_ce" >}} | {{< dyn-val "cs_2025_fmi" >}} | {{< dyn-val "cs_2025_ocde" >}} | {{< dyn-val "cs_2025_obs" >}} |

En % du PIB potentiel (en % du PIB pour le solde observé)&nbsp;; un nombre négatif est un déficit.

**Trois définitions.** Le solde primaire structurel de la Commission retire l'effet estimé du cycle et les mesures ponctuelles&nbsp;; il n'est publié pour la France que depuis 2010. Le solde primaire sous-jacent de l'OCDE procède de même. Le solde primaire corrigé du cycle du FMI retire l'effet du cycle seulement. Les recettes et les dépenses corrigées du cycle sont celles de la Commission (série AMECO), dont la différence redonne, chaque année, son solde primaire corrigé du cycle.

**Pourquoi le solde observé d'Eurostat diffère de celui du FMI.** Le solde primaire de cette page est calculé hors intérêts versés&nbsp;; celui du FMI, hors intérêts nets, versés moins reçus. L'écart entre les deux égale donc les intérêts reçus par les administrations publiques&nbsp;: {{< dyn-val "cs_int_long" >}}&nbsp;point de PIB en moyenne sur {{< dyn-val "cs_long_lib" >}} et {{< dyn-val "cs_int_apres" >}}&nbsp;point sur {{< dyn-val "cs_apres_lib" >}}, à quelques centièmes près. C'est pour l'essentiel une différence de définition.

**Éditions.** Commission européenne, {{< dyn-val "cs_ed_ameco" >}}&nbsp;; FMI, {{< dyn-val "cs_ed_fmi" >}}&nbsp;; OCDE, {{< dyn-val "cs_ed_ocde" >}}. Les trois ont été publiées à des dates différentes et seront révisées.

</details>

## Baisses d'impôts ou recettes qui ralentissent&nbsp;? {#mesures}

<div class="paire">
<div>

Une recette peut reculer en part de PIB parce que la loi l'a réduite, ou parce qu'à législation inchangée elle croît moins vite que l'économie. La Cour des comptes sépare chaque année ces deux mouvements pour les prélèvements obligatoires (impôts et cotisations sociales)&nbsp;: leur évolution spontanée, à législation constante, et les mesures nouvelles, hausses ou baisses décidées, chiffrées par l'administration. Cumulées depuis 2015 et ramenées aux deux périodes de la section précédente, ses séries permettent d'éprouver une lecture du déficit récent&nbsp;: des baisses d'impôts pérennes, dont le coût serait resté masqué jusqu'en 2023 par des recettes dynamiques.

**Plus d'un tiers du recul des recettes observées tient à la façon de compter les crédits d'impôt restituables, et il a son pendant en dépense.** Ces crédits peuvent être remboursés au-delà de l'impôt dû. Selon les règles européennes, Eurostat, comme la Commission, compte donc les impôts avant ces crédits et range les crédits parmi les dépenses&nbsp;; l'INSEE et la Cour calculent les prélèvements obligatoires nets de ces crédits.

</div>
<div>

Or le plus important d'entre eux, le crédit d'impôt pour la compétitivité et l'emploi (CICE), a été remplacé en 2019 par une baisse pérenne des cotisations patronales&nbsp;: la recette brute a baissé, la dépense de crédit d'impôt aussi. Les crédits d'impôt qu'Eurostat ajoute aux recettes passent de {{< dyn-val "mn_ptc_avant" >}}&nbsp;% du PIB sur {{< dyn-val "cs_avant_lib" >}} à {{< dyn-val "mn_ptc_apres" >}}&nbsp;% sur {{< dyn-val "cs_apres_lib" >}}. Nets de ces crédits, les prélèvements obligatoires reculent de {{< dyn-val "mn_po" >}}&nbsp;{{< dyn-val "mn_po_pt" >}} de PIB, et non de {{< dyn-val "mn_tr" >}} comme les recettes totales, corrigées du cycle ou non&nbsp;; le reste, écart de rapprochement entre ces séries, varie de {{< dyn-val "mn_hors_po" >}}&nbsp;{{< dyn-val "mn_hors_po_pt" >}}. Retirée aussi des dépenses hors intérêts observées, la même série porte leur hausse à environ {{< dyn-val "mn_dep_nette" >}}&nbsp;{{< dyn-val "mn_dep_nette_pt" >}} de PIB au lieu de {{< dyn-val "mn_dep" >}}. Ce chiffre reste une estimation&nbsp;: dans ses comptes actuels, en base 2020, l'INSEE enregistre la dépense de crédit d'impôt l'année où naît le droit, et la recette l'année où le crédit s'impute. Le solde, lui, ne change pas&nbsp;: c'est le partage entre recettes et dépenses qui change.

</div>
</div>

**Les mesures, à elles seules, retirent davantage que ce recul net.**

| Entre {{< dyn-val "cs_avant_lib" >}} et {{< dyn-val "cs_apres_lib" >}} | Points de PIB |
|---|---|
| Prélèvements obligatoires nets des crédits d'impôt (INSEE), variation observée | {{< dyn-val "mn_po_sg" >}} |
| Mesures nouvelles cumulées, hors CICE | {{< dyn-val "mn_mes" >}} |
| Remplacement du CICE (année double de 2019, puis contrecoups) | {{< dyn-val "mn_cice" >}} |
| Évolution spontanée plus rapide que le PIB (effet d'élasticité cumulé) | {{< dyn-val "mn_el" >}} |
| Écart de bouclage | {{< dyn-val "mn_ecart" >}} |

<div class="paire">
<div>

Dans cette reconstitution, les mesures cumulées retirent {{< dyn-val "mn_mes_abs" >}}&nbsp;{{< dyn-val "mn_mes_abs_pt" >}}, près du double du recul observé&nbsp;: des recettes spontanément plus dynamiques que le PIB en compensent encore {{< dyn-val "mn_el_abs" >}}. Pour 2017-2022, la Cour publie en base 2020, en points de PIB, des mesures de {{< dyn-val "mn_c_mes" >}} et une évolution spontanée de {{< dyn-val "mn_c_sp" >}}&nbsp;; en rapportant, comme elle le fait pour 2018-2023, le cumul des mesures en euros au PIB de la dernière année, le même calcul donne ici {{< dyn-val "mn_tc_mes" >}} et {{< dyn-val "mn_tc_sp" >}}. Rapportées chacune au PIB de son année, comme dans le tableau, ces mesures pèsent {{< dyn-val "mn_t_mes" >}}. D'une année à l'autre, l'écart de bouclage avec le taux publié par l'INSEE ne dépasse pas {{< dyn-val "mn_ec_max" >}}&nbsp;{{< dyn-val "mn_ec_max_pt" >}}.

**Le masquage, puis la normalisation.** De 2017 à 2022, l'élasticité compense presque exactement les baisses décidées, dont la Cour détaille les montants&nbsp;; parmi les plus fortes&nbsp;: suppression de la taxe d'habitation ({{< dyn-val "mn_th" >}}&nbsp;Md€), baisse des impôts de production ({{< dyn-val "mn_ip" >}}&nbsp;Md€) et du taux de l'impôt sur les sociétés ({{< dyn-val "mn_is" >}}&nbsp;Md€), réforme du barème de l'impôt sur le revenu ({{< dyn-val "mn_ir" >}}&nbsp;Md€). Le taux de prélèvements obligatoires de 2022, {{< dyn-val "mn_po2022" >}}&nbsp;% du PIB, est ainsi proche de celui de 2017, {{< dyn-val "mn_po2017" >}}&nbsp;%. Puis l'élasticité se retourne et retire {{< dyn-val "mn_el_2324" >}}&nbsp;{{< dyn-val "mn_el_2324_pt" >}} en 2023 et 2024&nbsp;: les baisses décidées ne sont alors plus compensées dans le taux de prélèvements. La Cour l'écrivait dès juillet 2024&nbsp;: ce dynamisme spontané «&nbsp;masquait encore, fin 2022, l'effet des baisses de prélèvements obligatoires intervenues depuis 2018&nbsp;».

</div>
<div>

De 2024 à {{< dyn-val "mn_fin" >}}, les mesures nouvelles changent de sens et rendent {{< dyn-val "mn_mes_24fin" >}}&nbsp;{{< dyn-val "mn_mes_24fin_pt" >}}. Celles de 2024 comprennent une baisse de {{< dyn-val "mn_fru" >}}&nbsp;Md€ de la contribution des banques au fonds de résolution unique européen, sans effet sur le solde public&nbsp;; hors ces prélèvements affectés à l'Europe, elles atteignent {{< dyn-val "mn_24_hors_ue" >}}&nbsp;Md€. Le cumul des mesures depuis 2015 passe de {{< dyn-val "mn_cum_2023" >}} en 2023 à {{< dyn-val "mn_cum_fin" >}} en {{< dyn-val "mn_fin" >}}. Près de {{< dyn-val "mn_tempo_md" >}}&nbsp;Md€ des hausses de 2025, soit {{< dyn-val "mn_tempo_pt" >}}&nbsp;{{< dyn-val "mn_tempo_pt_pt" >}} de PIB, viennent de dispositifs annoncés comme temporaires, dont deux ont été prorogés en 2026.

**Ce que ce test établit, et ce qu'il laisse ouvert.** Le mécanisme, la Cour le décrit elle-même&nbsp;: des baisses de prélèvements, pour l'essentiel pérennes, compensées jusqu'en 2022 par des recettes spontanément dynamiques, dont l'effet a paru en 2023 et 2024. Le test en mesure la portée entre les deux périodes. Sur le recul de {{< dyn-val "mn_tr" >}}&nbsp;{{< dyn-val "mn_tr_pt" >}} des recettes observées, {{< dyn-val "mn_ptc" >}} tient au recul des crédits d'impôt restituables, la fin du CICE pour l'essentiel, qui a son pendant en dépense. Sur le recul net de {{< dyn-val "mn_po" >}}&nbsp;{{< dyn-val "mn_po_pt" >}}, mesures, CICE et élasticité laissent un écart de bouclage de {{< dyn-val "mn_ecart" >}}. C'est une décomposition comptable, non une attribution causale&nbsp;: l'administration chiffre les mesures pour l'essentiel à comportements inchangés, sans leur effet sur l'activité ni sur les assiettes, et ces effets se mêlent à l'évolution dite spontanée. Une partie des mesures est temporaire, une autre sans effet sur le solde public. Enfin, le test décrit un changement entre deux périodes&nbsp;; il ne dit pas pourquoi le déficit était déjà élevé auparavant.

</div>
</div>

## Comment le calcul fonctionne {#identite}

Chaque année, le ratio dette/PIB bouge sous l'effet de trois termes. L'**effet taux–croissance**&nbsp;: les intérêts de l'année accroissent la dette, quand la croissance du PIB nominal — croissance réelle et hausse des prix — fait baisser le ratio même sans remboursement&nbsp;; leur solde est positif quand le taux implicite dépasse la croissance nominale, négatif dans le cas inverse. Le **déficit primaire**&nbsp;: l'écart entre les dépenses publiques hors intérêts et les recettes publiques, qui en mesure l'ampleur, pas la cause. Les **ajustements flux-stock**&nbsp;: la dette qui bouge sans passer par le déficit (trésorerie mise en réserve, prêts et participations, écarts de valorisation), obtenue ici comme résidu. La cascade présente l'effet taux–croissance en ses deux composantes, intérêts et croissance&nbsp;: d'où ses quatre marches pour trois termes.

<details class="repli"><summary>L'identité exacte, terme à terme</summary>

<div class="equation" role="group" aria-label="La variation du ratio de dette décomposée">
  <p class="equation__titre">Ce qui fait bouger le ratio dette/PIB d'une année à l'autre</p>
  <div class="equation__ligne">
    <span class="equation__terme"><b>l'effet taux–croissance</b><small>intérêts moins croissance du PIB nominal</small></span>
    <span class="equation__op" aria-label="plus">+</span>
    <span class="equation__terme"><b>le déficit primaire</b><small>dépenses hors intérêts moins recettes</small></span>
    <span class="equation__op" aria-label="plus">+</span>
    <span class="equation__terme"><b>les ajustements flux-stock</b><small>ce qui ne passe pas par le déficit</small></span>
    <span class="equation__op" aria-label="égale">=</span>
    <span class="equation__terme equation__terme--resultat"><b>la variation du ratio</b><small>en points de PIB</small></span>
  </div>
  <p class="equation__exacte">Identité exacte&nbsp;: d<sub>t</sub> − d<sub>t−1</sub> = (i − g) / (1 + g) × d<sub>t−1</sub> − solde primaire<sub>t</sub> + flux-stock<sub>t</sub>, avec d le ratio dette/PIB, i le taux implicite (intérêts de l'année / dette de fin d'année précédente) et g la croissance du PIB nominal.</p>
</div>

</details>

## Ce que cette décomposition ne dit pas {#limites}

- **Une décomposition comptable, non une explication causale.** Elle dit par quel terme la dette a bougé&nbsp;; elle ne dit pas pourquoi les déficits ont existé, ni s'ils étaient évitables, ni qui en porte la responsabilité.
- **Des contributions, non des sommes versées.** Les points de PIB de la cascade mesurent l'effet sur un ratio, cumulé sur trente ans&nbsp;; ils ne disent pas combien a été payé, à qui, ni quand.
- **Des termes qui ne sont pas indépendants.** En récession, les recettes baissent et certaines dépenses montent&nbsp;: le déficit primaire dépend lui-même de la croissance.
- **L'inflation n'efface pas la dette sans coût.** Elle réduit la valeur réelle des créances nominales, et cette perte a des porteurs&nbsp;: c'est l'objet de [Qui paie vraiment la dette publique&nbsp;?](/qui-paie-la-dette-publique/)
- **Rien sur l'avenir.** La suite dépend de l'écart entre le taux implicite et la croissance nominale, et du solde primaire&nbsp;: ce qu'il a fallu ailleurs pour que la dette baisse est l'objet de [La dette publique peut-elle baisser&nbsp;?](/dette-publique-peut-elle-baisser/)
- **Une dernière année révisable.** Les comptes de {{< dyn-val "annee_fin" >}} sont ceux des séries d'Eurostat {{< dyn-val "maj_court" >}}.
- **Une série qui commence en {{< dyn-val "annee_depart" >}}.** Les intérêts harmonisés d'Eurostat ne remontent pas plus loin&nbsp;; la courbe longue de la dette, depuis 1978, est dans [Combien coûte la dette publique&nbsp;?](/cout-de-la-dette-publique/)

{{< confrontation-recherche verifie="2026-11-06" publie="oui" resume="le poids des déficits primaires est retrouvé sur cinquante ans&nbsp;; lire la quasi-annulation des intérêts et de la croissance comme une neutralité est mis en danger&nbsp;; dépenses ou recettes&nbsp;: le diagnostic dépend de la période et de la comparaison retenues" >}}
**Mesuré ici.** La décomposition annuelle du ratio français de {{< dyn-val "annee_depart" >}} à {{< dyn-val "annee_fin" >}}, sur les séries d'Eurostat, contrôlée contre les ratios publiés. Aucun des textes lus ne décompose cette fenêtre avec cette source&nbsp;: la mesure se valide par reproduction, non par citation.

**Cohérent avec.** L'audit citoyen de 2014 imputait «&nbsp;un gros tiers&nbsp;» de la hausse de la dette de 1980 à 2012 à l'effet des taux d'intérêt, qu'il nomme effet «&nbsp;boule de neige&nbsp;» et que cette page appelle effet taux–croissance, et «&nbsp;près des deux tiers&nbsp;» au cumul des déficits primaires. Les deux analyses ne portent ni sur les mêmes bornes, ni nécessairement sur le même contrefactuel (la situation de référence à laquelle on compare)&nbsp;; sur leur période commune, de fin {{< dyn-val "annee_depart" >}} à fin {{< dyn-val "cit_fin" >}}, l'effet taux–croissance pèse ici {{< dyn-val "cit_tc" >}} points sur {{< dyn-val "cit_hausse" >}}, devant les déficits primaires ({{< dyn-val "cit_def" >}}) et les ajustements flux-stock ({{< dyn-val "cit_sfa" >}}), que l'audit ne présente pas à part&nbsp;: réunis, ces deux derniers termes passent devant. La confrontation de leurs méthodes est exposée dans le working paper [AWP-09](/awp/awp-09/). Sur 1970-2023, avec les comptes de l'Insee et une base historique, Auclert, Philippon et Ragot trouvent que les déficits primaires et les ajustements flux-stock représentent 88 points d'une hausse de près de 90 (de 21&nbsp;% à 110&nbsp;% du PIB), et un effet «&nbsp;boule de neige&nbsp;» proche de zéro en moyenne&nbsp;: même identité, autre période, autre source, et un déficit primaire qui inclut les ajustements que la page isole. Clavères, à la direction générale du Trésor, retrouve la même chronologie des signes&nbsp;: le taux apparent de la dette passe au-dessus de la croissance nominale dans le courant des années 1980, et la croissance repasse au-dessus à partir de 2016. Ce taux apparent a la même définition que le taux implicite de cette page (les intérêts rapportés à la dette de fin d'année précédente), mais il est calculé sur d'autres séries, des bases historiques et internationales dont celle du FMI. L'OFCE (Heyer, Plane, Ragot, Sampognaro et Timbeau) rattache aux déficits une hausse de la dette de 53 points en France de 2000 à 2024, contre 44 en Espagne, 27 en Italie et 5 en Allemagne, sans décomposer ces hausses. La direction générale du Trésor décrit une dette qui augmente presque continûment depuis 2001, les réductions du déficit ne permettant, dans les périodes favorables, que de stabiliser le ratio, et un déficit resté supérieur au solde stabilisant (le déficit qui maintiendrait le ratio constant) jusqu'en 2019. Elle qualifie la période 2001-2007 de «&nbsp;relative stabilité&nbsp;»&nbsp;; la série de la page y enregistre néanmoins une hausse de {{< dyn-val "dette_2001" >}}&nbsp;% à {{< dyn-val "dette_2007" >}}&nbsp;% du PIB, et l'OFCE estime que près de la moitié de l'écart de déficit avec la zone euro s'était formée avant la crise de 2007-2008.

**Mis en danger par.** Toute lecture de la quasi-annulation des intérêts et de la croissance comme une neutralité. La coïncidence dépend du point de départ, à une dizaine de points près (Auclert, Philippon et Ragot), et l'écart entre taux et croissance a changé de signe en cours de période (Clavères). Les données de la page le confirment&nbsp;: l'effet taux-croissance a pesé {{< dyn-val "tc_avant" >}} points avant {{< dyn-val "tc_bascule" >}}, {{< dyn-val "tc_apres" >}} depuis. La Note du CAE, elle, interprète ce constat comptable comme résultant directement des choix budgétaires («&nbsp;notre dette est la conséquence directe de nos choix budgétaires&nbsp;»), tout en jugeant difficile d'estimer la part des crises, qu'une estimation de l'OFCE, citée par la Note, situe autour de la moitié de la hausse depuis 2007.

**Non établi.** Lequel, des dépenses ou des recettes, a creusé les déficits récents. L'OFCE, qui propose une trajectoire d'ajustement plus progressive, fait débuter la période récente à l'élection présidentielle de 2017 et attribue l'essentiel de la dégradation du solde structurel à une baisse non financée des prélèvements obligatoires, qui ont diminué de 2,5 points de PIB de 2017 à 2024&nbsp;; sur cette période, selon lui, la dépense totale reste stable en part de PIB et la dépense primaire recule légèrement en part de PIB potentiel (sur les séries d'Eurostat, en part du PIB effectif, la dépense totale varie de {{< dyn-val "ofce_dep" >}} {{< dyn-val "ofce_dep_pt" >}}). La direction générale du Trésor, pour qui la consolidation «&nbsp;pourrait passer en priorité&nbsp;» par la réduction de la dépense, part de 2019, situation d'avant la crise sanitaire, et relève que plusieurs dépenses (charge d'intérêts, sécurité sociale, administrations centrales et locales) ont participé à la dégradation de 2,7 points du solde jusqu'en 2025, tout en notant que des réformes ont réduit durablement les recettes. Sur la fenêtre commune, l'OFCE et la direction générale du Trésor convergent sur un fait&nbsp;: la dépense publique a moins progressé en France que dans la zone euro (1,8 point contre 2,6 pour l'un, 1,6 contre 2,4 pour l'autre)&nbsp;; les séries d'Eurostat en retrouvent le sens et l'ordre de grandeur (dépenses {{< dyn-val "croise_dep" >}} {{< dyn-val "croise_dep_pt" >}}, recettes totales {{< dyn-val "croise_rec" >}}). Ils n'analysent toutefois pas ensuite le même objet&nbsp;: l'OFCE explique l'écart entre la France et la zone euro, qu'il rattache surtout aux recettes, la direction générale du Trésor décompose la dégradation du solde français sur 2019-2025&nbsp;; et les recettes totales d'Eurostat ne sont pas les prélèvements obligatoires de l'OFCE. Sur les séries d'Eurostat, le diagnostic dépend des deux bornes de la fenêtre (section «&nbsp;Trop de dépenses ou pas assez de recettes&nbsp;?&nbsp;»). La Cour des comptes sépare, pour les prélèvements obligatoires, les mesures décidées de l'évolution spontanée&nbsp;; ses rapports de 2017 à 2026 nourrissent la section «&nbsp;Baisses d'impôts ou recettes qui ralentissent&nbsp;?&nbsp;», qui retrouve sa décomposition de 2017-2022 et mesure ce que les crédits d'impôt changent au partage entre recettes et dépenses. Les causes, enfin&nbsp;: la Note du CAE attribue la dégradation récente à la crise sanitaire, aux boucliers tarifaires sur l'énergie et à des baisses d'impôts non financées, la direction générale du Trésor aux crises successives et aux mesures de soutien, en citant aussi la charge de la dette, l'effort de défense et le vieillissement de la population&nbsp;; mais aucun des textes lus ne fournit une décomposition causale des déficits primaires observés de {{< dyn-val "annee_depart" >}} à {{< dyn-val "annee_fin" >}}.

**Références lues**

- Auclert, A., Philippon, T. et Ragot, X., «&nbsp;Quelle trajectoire pour les finances publiques françaises&nbsp;?&nbsp;», *Les notes du Conseil d'analyse économique*, n°&nbsp;82, juillet 2024.
- Clavères, G., «&nbsp;Taux d'intérêt, croissance et soutenabilité de la dette publique&nbsp;», *Trésor-Éco*, n°&nbsp;334, direction générale du Trésor, octobre 2023.
- Heyer, É., Plane, M., Ragot, X., Sampognaro, R. et Timbeau, X., «&nbsp;Quelles trajectoires pour les finances publiques de la France&nbsp;?&nbsp;», *Blog de l'OFCE*, 2025.
- Direction générale du Trésor, «&nbsp;Finances publiques&nbsp;: une situation dégradée, un redressement nécessaire&nbsp;», *Trésor-Éco*, n°&nbsp;403, septembre 2026.
- Cour des comptes, *La situation et les perspectives des finances publiques*, éditions de juin ou juillet 2017 à 2026 (décomposition de l'évolution des prélèvements obligatoires&nbsp;; juillet 2023, p.&nbsp;31&nbsp;; juin 2026, p.&nbsp;27-30).
- Heyer, É., Plane, M., Ragot, X., Sampognaro, R. et Timbeau, X., «&nbsp;Quelles trajectoires pour les finances publiques de la France&nbsp;?&nbsp;», document de travail de l'OFCE n°&nbsp;13, juillet 2025.
{{< /confrontation-recherche >}}

<div class="retenir">

<p class="retenir__surtitre">Synthèse</p>

## Ce qu'il faut retenir {#retenir}

Une fois les intérêts et la croissance presque compensés, ce qui reste dans la décomposition Eurostat utilisée ici, ce sont les déficits primaires, {{< dyn-val "part_deficits" >}}&nbsp;% de la hausse&nbsp;: hors intérêts, les comptes publics n'ont été excédentaires que {{< dyn-val "annees_excedent" >}} années sur {{< dyn-val "annees_total" >}}. Ces chiffres distinguent les termes de la hausse, pas les motifs des décisions budgétaires.

Cette quasi-annulation est une compensation dans le temps, non une neutralité. Avant {{< dyn-val "tc_bascule" >}}, le taux implicite dépassait le plus souvent la croissance nominale, et l'effet taux-croissance a ajouté {{< dyn-val "tc_avant_abs" >}} points au ratio&nbsp;; depuis, la croissance nominale l'emporte chaque année jusqu'en {{< dyn-val "tc_fin_neg" >}}, sauf en 2020, quand le PIB a reculé, et l'effet a pesé {{< dyn-val "tc_apres" >}} points. En {{< dyn-val "annee_fin" >}}, selon des comptes encore révisables, le taux implicite repasse légèrement au-dessus de la croissance nominale ({{< dyn-val "taux_implicite_dernier" >}}&nbsp;% contre {{< dyn-val "croissance_derniere" >}}&nbsp;%)&nbsp;: l'écart est trop mince pour dire qu'une nouvelle période commence. Tant que les deux restent aussi proches, le sens d'évolution du ratio dépend du solde primaire, aux ajustements flux-stock près&nbsp;; si l'écart se confirme, le ratio montera davantage à solde primaire égal.

Dépenses ou recettes&nbsp;: les comptes décrivent des mouvements, ils ne désignent pas de responsable, et leur réponse change avec les deux années que l'on compare. Ce qu'il a fallu ailleurs pour que la dette baisse est l'objet de [La dette publique peut-elle baisser&nbsp;?](/dette-publique-peut-elle-baisser/)

</div>

## Questions fréquentes {#questions}

{{< faq-visible colonnes="2" >}}

**Dans le dossier dette publique**

{{< pastilles label="Dans le dossier dette publique" >}}
- [Combien coûte la dette publique&nbsp;?](/cout-de-la-dette-publique/)
- [Qui paie vraiment la dette publique&nbsp;?](/qui-paie-la-dette-publique/)
- [Et ailleurs&nbsp;?](/dette-publique-comparaison-internationale/)
- [Peut-elle baisser&nbsp;?](/dette-publique-peut-elle-baisser/)
{{< /pastilles >}}

{{< appel-livre slug="dette-publique-qui-paie-vraiment" sur="Pour prolonger l’analyse" avis="non" >}}
Cette page montre par quels termes la dette a augmenté. Elle ne dit pas qui en supporte le coût, ni par quels canaux il se déplace — vers le contribuable, vers l'épargnant par l'inflation, vers des services publics dont la marge se resserre — selon les décisions prises pour l'ajuster. Le livre suit ces canaux un par un, chiffres officiels à l'appui, pour montrer dans quelles configurations chacun supporte un coût. Il propose une méthode en trois questions — les faits sont-ils établis, le système tient-il sa promesse, qui décide — et, pour les issues qu'il envisage, le partage entre qui paie et qui gagne.
{{< /appel-livre >}}

## D'où viennent ces chiffres {#sources}

<div class="paire">
<div>

Eurostat, administrations publiques (S.13), comptes nationaux SEC 2010, en monnaie nationale&nbsp;: dette de Maastricht ([`gov_10dd_edpt1`](https://ec.europa.eu/eurostat/databrowser/view/gov_10dd_edpt1/default/table?lang=fr)), intérêts dus ([`gov_10a_main`](https://ec.europa.eu/eurostat/databrowser/view/gov_10a_main/default/table?lang=fr), D41PAY, comptés en droits constatés), capacité ou besoin de financement (B9), PIB nominal publié avec la notification de déficit et de dette (`gov_10dd_edpt1`, B1GQ)&nbsp;; dépenses (TE), recettes (TR) et solde en % du PIB tels qu'Eurostat les publie (`gov_10a_main`). Le solde primaire est le solde des administrations publiques augmenté des intérêts (D41PAY). Chaque année, l'identité est appliquée telle qu'écrite plus haut&nbsp;; les ajustements flux-stock sont le résidu. Le script compare ensuite, année par année, le ratio de dette et le solde primaire qu'il calcule à ceux qu'Eurostat publie en pourcentage du PIB, et s'arrête au-delà de 0,11 point d'écart. Les chiffres calculés sur les séries d'Eurostat viennent tous du même script, relancé à chaque publication des sources, qui vérifie les principales affirmations chiffrées et s'arrête si leurs conditions ne sont plus remplies&nbsp;; leur formulation fait l'objet d'une relecture éditoriale. Les chiffres attribués à d'autres études (CAE, OFCE, direction générale du Trésor) sont repris tels qu'elles les publient. Charge d'indexation des titres de l'État en 2022&nbsp;: Sénat, [rapport sur le projet de loi de règlement du budget 2022](https://www.senat.fr/rap/l22-771-1/l22-771-17.html).

</div>
<div>

Section «&nbsp;Baisses d'impôts ou recettes qui ralentissent&nbsp;?&nbsp;»&nbsp;: mesures nouvelles, évolution spontanée et croissance du PIB en valeur transcrites des rapports de la Cour des comptes sur la situation et les perspectives des finances publiques, au dernier millésime de chaque année, et vérifiées contre les rapports archivés&nbsp;; taux de prélèvements obligatoires nets des crédits d'impôt de l'INSEE ([comptes nationaux, base 2020](https://www.insee.fr/fr/statistiques/2381412))&nbsp;; crédits d'impôt payables (PTC) et recettes totales d'Eurostat (`gov_10a_main`). Chaque année, l'identité de la Cour, Δτ = τ<sub>t−1</sub>&nbsp;×&nbsp;(s&nbsp;−&nbsp;g)&nbsp;/&nbsp;(1&nbsp;+&nbsp;g) + mesures nouvelles&nbsp;/&nbsp;PIB, avec s la croissance spontanée et g celle du PIB, est confrontée au taux publié par l'INSEE&nbsp;; le script s'arrête si l'écart dépasse 0,3&nbsp;point une année, ou si le calcul s'éloigne de plus de 0,15&nbsp;point de la décomposition que la Cour publie pour 2017-2022.

La méthode de cette décomposition (l'identité, le témoin que forment les ratios publiés par Eurostat et l'erreur qu'il a rejetée) et son rapprochement avec trois lectures publiques de la même dette (l'audit citoyen de 2014, la Fondation iFRAP, la Cour des comptes) sont exposés dans le working paper [AWP-09 — *Ce que les comptes publics permettent d'établir sur le déplacement de la charge de la dette*](/awp/awp-09/) (DOI&nbsp;: 10.5281/zenodo.23143030, PDF en accès libre).

</div>
</div>

{{< dette-methode >}}

{{< reutiliser figures="figures_dynamique" jeu="dette_dynamique" sources="Eurostat, INSEE, Cour des comptes, Commission européenne (AMECO), FMI et OCDE" reserve="du FMI" donnees="La décomposition annuelle de la variation du ratio dette/PIB, France, avec ses quatre termes, le taux implicite et la croissance nominale ; dépenses, recettes et solde en % du PIB ; le même contenu existe en CSV, une ligne par année." >}}
De fin {{< dyn-val "annee_depart" >}} à fin {{< dyn-val "annee_fin" >}}, le ratio dette/PIB français est passé de {{< dyn-val "dette_depart" >}}&nbsp;% à {{< dyn-val "dette_fin" >}}&nbsp;%. Sur ces {{< dyn-val "hausse" >}} points, les déficits primaires en apportent {{< dyn-val "deficits_primaires" >}}, les ajustements flux-stock {{< dyn-val "flux_stock_nb" >}} et l'effet net des intérêts et de la croissance nominale {{< dyn-val "effet_net_nb" >}}, fait de deux périodes opposées. C'est une décomposition comptable, non une attribution causale&nbsp;: elle ne dit pas pourquoi les déficits ont existé, et la réponse «&nbsp;dépenses ou recettes&nbsp;» change avec les deux années comparées.
{{< /reutiliser >}}
