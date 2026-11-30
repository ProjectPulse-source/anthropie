---
title: "Transition énergétique ou transfert entropique ?"
awp_number: "AWP-04"
date: 2026-03-10
lastmod: 2026-11-30
draft: false
date_suit: ["empreinte_carbone", "empreinte_matieres"]  # valeurs affichees (raccourcis empreinte-val, matieres-val)
journal:  # revisions qui changent la lecture de la page
  - {date: 2026-11-30, texte: "Empreinte matières de la France ajoutée (Eurostat, 2010-2023) : deux comptabilités des matières, sans déplacement croissant de l'extraction vers l'étranger en tonnes, et minerais métalliques extraits presque entièrement hors du territoire."}
  - {date: 2026-11-29, texte: "Fiche étoffée après deux vérifications contradictoires : données d'empreinte de l'Insee (série 1990-2025) et étude Insee Analyses n° 126 ; parts minières datées (AIE, 2023) ; coût de Cigéo selon l'arrêté du 30 mars 2026 ; écart entre deux comptabilités non présenté comme preuve d'un déplacement ; effet rebond distingué du retour d'un désordre (AWP-07 v2) ; trois critères d'appréciation."}
outputs:
  - HTML
  - BibTeX
  - RIS
  - EndNote
description: "La transition énergétique peut-elle réduire certains dommages tout en en déplaçant d'autres ? Ce working paper rapproche comptabilité carbone, extraction minière, dettes technologiques et effet rebond pour examiner où, quand et sur qui portent les coûts de la transition, et propose trois critères pour en apprécier les résultats."
doi_zenodo: "10.5281/zenodo.19269244"
wikidata_qid: "Q139771992"  # item de l'œuvre (FR+EN) — alimente sameAs du ScholarlyArticle
url_zenodo: "https://zenodo.org/records/19269244"
jel_codes: ["Q42", "Q56", "O33"]
keywords: ["transition énergétique", "anthropie", "transfert entropique", "extraction minière", "effet rebond", "effet Jevons"]
keywords_en: ["energy transition", "anthropy", "entropic transfer", "mining", "rebound effect", "Jevons paradox"]
faq:
  - question: "La transition énergétique réduit-elle l'entropie sociale ?"
    answer: "Le cadre anthropique ne nie pas les réductions obtenues. Il demande d'examiner aussi ce que la transition déplace dans l'espace (extraction, raffinage), reporte dans le temps (déchets, fin de vie) et engendre (nouveaux usages), et ce qui rend ces coûts plus ou moins visibles."
  - question: "Qu'est-ce que l'effet Jevons dans ce contexte ?"
    answer: "C'est le cas extrême de l'effet rebond : lorsque la hausse des usages porte la consommation au-dessus de celle qui aurait prévalu sans le gain d'efficacité. Le working paper de mars 2026 y lisait une manifestation du retour du désordre ; la version 2 d'AWP-07 (novembre 2026) précise que le rebond peut ajouter une charge nouvelle sans constituer, à lui seul, le retour d'un désordre antérieurement déplacé."
pdf_url: "https://zenodo.org/records/19269244/files/AWP-04_transition_energetique.pdf"
language: "fr"
publication_date: "2026-03-10"
translation:
  doi: "10.5281/zenodo.19439921"
  url: "/en/awp/awp-04/"
  title: "Energy transition or entropic transfer?"
related:
  - awp-02
  - awp-03
  - awp-06
related_book: "anthropie-ordre-ici-dette-ailleurs"
---

La transition énergétique peut-elle réduire certains dommages environnementaux tout en en déplaçant d'autres&nbsp;? Décarboner l'électricité, électrifier les transports, gagner en efficacité&nbsp;: ces transformations peuvent produire des bénéfices réels. Mais les lieux du bénéfice ne sont pas toujours ceux du coût. Les moments non plus. Et ceux qui bénéficient de la transition ne sont pas nécessairement ceux qui en supportent les conséquences.

Ce working paper, publié en mars 2026, applique à la transition énergétique l'[anthropie](/quest-ce-que-lanthropie/), l'hypothèse selon laquelle les systèmes sociaux déplacent le désordre plutôt qu'ils ne le résolvent. Extraction minière, dettes technologiques, limites de la comptabilité carbone et effet rebond sont largement documentés, mais souvent étudiés sous des angles distincts. L'apport du papier est de les rapprocher dans une même grille de lecture&nbsp;: où et quand les coûts apparaissent, qui les supporte, et ce qui les rend plus ou moins visibles.

## Réduire les dommages ou les déplacer&nbsp;? {#reduire-ou-deplacer}

Le papier ne conteste pas les bénéfices de la transition&nbsp;; il demande à quelles conditions on les obtient. Tout en réduisant certains dommages, une transition peut en déplacer d'autres ou engendrer des charges nouvelles, et ces trois phénomènes peuvent coexister. Le papier reconnaît des avancées réelles, l'essor du solaire ou la chute du coût des batteries, et laisse ouvert leur bilan d'ensemble.

| Bénéfice recherché | Charge à examiner | Ce qui peut la rendre moins visible |
|---|---|---|
| Mobilité électrique | Extraction et raffinage des métaux | Distance et chaînes de sous-traitance |
| Électricité nucléaire bas carbone | Gestion à long terme des déchets radioactifs | Écart de temps entre bénéfice et coût |
| Production renouvelable | Fin de vie des équipements | Attention portée à la seule phase d'usage |
| Efficacité énergétique accrue | Hausse des usages | Mesure de la seule efficacité unitaire |

Ce tableau est une grille d'analyse, non un bilan de ces technologies.

## Deux comptabilités, deux regards sur les émissions {#deux-comptabilites}

La première comptabilise les émissions des unités résidentes françaises. La seconde, l'empreinte carbone, estime les émissions associées à la demande finale intérieure, investissement compris, que les biens et services soient produits en France ou à l'étranger. Selon l'Insee, de {{< empreinte-val "annee_depart" >}} à {{< empreinte-val "annee" >}}, les émissions des unités résidentes ont baissé de {{< empreinte-val "evol_emissions" >}}&nbsp;% et l'empreinte de {{< empreinte-val "evol_empreinte" >}}&nbsp;%&nbsp;; les émissions importées sont passées de {{< empreinte-val "importee_depart" >}} à {{< empreinte-val "importee" >}}&nbsp;Mt, et leur part dans l'empreinte de {{< empreinte-val "part_importee_depart" >}}&nbsp;% à {{< empreinte-val "part_importee" >}}&nbsp;%.

La baisse des émissions est réelle, mais la composition de l'empreinte a changé. Les évolutions diffèrent selon les périodes&nbsp;: d'après la série publiée en octobre 2026, l'empreinte augmente entre 1990 et 2010, avant de diminuer à un rythme proche de celui des émissions des unités résidentes. Une autre étude de l'Insee constate même que, de 2010 à 2025, l'empreinte hors émissions directes des ménages a baissé de 23&nbsp;% pendant que la demande finale intérieure augmentait de 18&nbsp;% en volume, surtout grâce à la décarbonation des produits ([Insee Analyses n°&nbsp;126](https://www.insee.fr/fr/statistiques/9070970)). Tout progrès n'est donc pas un simple déplacement.

Les matières se comptent aussi de deux façons. La consommation intérieure apparente additionne les matières extraites en France et les importations, puis soustrait les exportations, les échanges étant comptés au poids des produits. L'empreinte matières compte ces échanges en équivalent matières premières, c'est-à-dire avec les matières extraites en amont pour les produire&nbsp;: elle estime ainsi l'extraction mondiale nécessaire à la demande finale française. Selon [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/env_ac_rme/default/table?lang=fr), de {{< matieres-val "annee_depart" >}} à {{< matieres-val "annee" >}}, l'empreinte matières de la France est passée de {{< matieres-val "rmc_depart" >}} à {{< matieres-val "rmc" >}}&nbsp;millions de tonnes et sa consommation apparente de {{< matieres-val "dmc_depart" >}} à {{< matieres-val "dmc" >}}&nbsp;millions. Le solde net des échanges, en équivalent matières premières, représentait entre {{< matieres-val "part_min" >}} et {{< matieres-val "part_max" >}}&nbsp;% de l'empreinte jusqu'en {{< matieres-val "annee_avant" >}}, puis {{< matieres-val "part" >}}&nbsp;% en {{< matieres-val "annee" >}}, une seule année qui ne suffit pas à établir une tendance&nbsp;; cette dernière baisse tient surtout, comptablement, aux combustibles fossiles. À l'échelle de l'ensemble des matières, ces données ne montrent donc pas de hausse durable du poids des importations nettes dans l'empreinte&nbsp;; elles n'excluent ni des déplacements propres à un matériau, ni une recomposition des dépendances. Les tonnes additionnent des matières très différentes&nbsp;: elles ne mesurent ni la gravité des dommages, ni la vulnérabilité des approvisionnements.

En mars 2026, le papier présentait l'écart entre les deux comptabilités comme la mesure du transfert. Deux conventions ne démontrent pas, à elles seules, un déplacement, ni que la transition en soit la cause. Un indicateur peut être exact sans rendre compte de l'ensemble du phénomène&nbsp;: c'est ce que le papier appelle l'invisibilisation, non nécessairement une dissimulation, mais une sélection de ce qui devient visible à travers les instruments de mesure. À l'échelle des entreprises, les émissions indirectes de la chaîne de valeur (le «&nbsp;Scope&nbsp;3&nbsp;» du GHG Protocol) illustrent la difficulté de mesurer ce qui se produit au-delà des activités qu'une entreprise contrôle directement&nbsp;; le mécanisme européen d'ajustement carbone aux frontières vise, notamment, à limiter les fuites de carbone.

## Où sont supportés les coûts de la transition&nbsp;? {#ou-sont-supportes-les-couts}

Les technologies de la transition reposent sur des métaux dont l'extraction et le raffinage sont concentrés&nbsp;: dans son rapport de 2023, l'Agence internationale de l'énergie estimait que la République démocratique du Congo fournissait 70&nbsp;% du cobalt, et la Chine 60&nbsp;% de l'extraction des terres rares et 90&nbsp;% de leur raffinage (*Energy Technology Perspectives 2023*). Les comptes de matières d'Eurostat donnent un ordre de grandeur pour la France&nbsp;: en {{< matieres-val "annee" >}}, son empreinte en minerais métalliques atteignait {{< matieres-val "metaux_rmc" >}}&nbsp;millions de tonnes, et presque rien de ce minerai n'est extrait sur son territoire. Elle valait {{< matieres-val "metaux_ratio" >}}&nbsp;fois sa consommation apparente de ces minerais, un écart qui reflète notamment le minerai mobilisé en amont du métal et des produits importés&nbsp;; il ne mesure pas un déplacement de l'extraction. Une dépendance peut d'ailleurs devenir plus stratégique sans devenir plus lourde en tonnes. Entre le véhicule électrique utilisé en Europe et les mines de cobalt de Kolwezi s'interposent des milliers de kilomètres, des opérations de raffinage, des contrats et des chaînes de sous-traitance. Cette distance n'annule pas les bénéfices de l'électrification, mais elle complique la perception de certains de ses coûts matériels et humains. La comparaison pertinente est celle du cycle de vie, face à un véhicule thermique qui a aussi ses coûts, et l'innovation peut redessiner ces dépendances, comme les batteries sans cobalt (LFP).

Le papier rapproche cette dissociation d'un précédent historique, les mines d'argent du Laurion, dont l'exploitation contribuait au fonctionnement de la démocratie athénienne. L'analogie éclaire un mécanisme&nbsp;; elle n'en constitue pas une démonstration.

## Quand les coûts de la transition seront-ils supportés&nbsp;? {#quand-les-couts-seront-supportes}

Le papier distingue trois dettes, au sens de coûts et de responsabilités qui s'étendent dans l'avenir. Les déchets radioactifs&nbsp;: le coût industriel de référence du stockage géologique Cigéo a été fixé par arrêté du 30&nbsp;mars 2026 à 33,36&nbsp;milliards d'euros, aux conditions économiques de janvier 2025, hors fiscalité applicable au projet, pour une période de référence de 151&nbsp;ans à compter de 2016. Les infrastructures renouvelables&nbsp;: pales en composites difficiles à recycler, panneaux solaires et batteries à traiter en fin de vie. Le numérique&nbsp;: déchets électroniques, obsolescence et renouvellement des équipements.

Le report dans le temps d'un coût matériel ne signifie pas nécessairement que son financement est lui aussi reporté. L'identification et le provisionnement des charges futures peuvent limiter le transfert financier entre générations, sans supprimer les responsabilités et les risques qui subsistent à long terme.

## Quand les gains d'efficacité stimulent les usages {#gains-efficacite-usages}

Une amélioration de l'efficacité énergétique ne se traduit pas toujours par une économie d'énergie équivalente. Si elle stimule les usages, une partie de l'économie attendue peut disparaître&nbsp;: c'est l'[effet rebond](/effet-rebond/). Lorsque la hausse des usages porte la consommation au-dessus de celle qui aurait prévalu sans l'amélioration, on parle de paradoxe de Jevons. Des surfaces éclairées plus étendues ou des véhicules plus lourds peuvent absorber des gains d'efficacité&nbsp;; ils n'établissent pas à eux seuls un paradoxe de Jevons.

Indépendamment de l'effet rebond, de nouveaux usages peuvent aussi accroître les besoins énergétiques&nbsp;: dans son scénario central publié en 2026, l'Agence internationale de l'énergie prévoit que la consommation électrique mondiale des centres de données pourrait passer d'environ 485&nbsp;TWh en 2025 à 950&nbsp;TWh en 2030. Le working paper de mars 2026 interprétait l'effet rebond comme une manifestation du retour du désordre. La version&nbsp;2 d'[AWP-07](/awp/awp-07/), publiée en novembre 2026, précise que le rebond peut ajouter une charge nouvelle sans constituer, à lui seul, le retour d'un désordre antérieurement déplacé.

## Comment limiter les transferts de coûts&nbsp;? {#limiter-les-transferts}

Le papier ne demande pas d'abolir tout déplacement, ce que l'hypothèse anthropique tient pour impossible, mais d'en réduire l'ampleur. Il propose trois critères d'appréciation complémentaires&nbsp;:

- **réduire la distance spatiale**&nbsp;: limiter, lorsque c'est possible et pertinent, la dissociation géographique entre bénéfices et coûts. Où les conséquences sont-elles supportées&nbsp;?
- **limiter le report temporel**&nbsp;: réduire les charges laissées sans traitement ou sans financement aux générations suivantes, explicitation du critère du papier, qui demande de raccourcir la distance entre le bénéfice et le coût. Quelles obligations transmettons-nous&nbsp;?
- **rendre les transferts visibles**&nbsp;: identifier les charges résiduelles et ceux qui les supportent, pour qu'elles puissent être évaluées et débattues. Que savons-nous des conséquences de nos choix&nbsp;?

Ce sont des critères complémentaires, non des conditions suffisantes&nbsp;: une production locale n'est pas nécessairement moins polluante, et une gestion différée, correctement financée et encadrée, n'est pas nécessairement moins efficace. Le partage des coûts entre groupes sociaux au sein des pays consommateurs reste, de l'aveu du papier, hors de son champ.

## Repenser les critères de réussite de la transition {#criteres-de-reussite}

Le cadre anthropique n'oppose pas partisans et détracteurs de la transition. Il déplace la question&nbsp;: à quelles conditions une transition est-elle réussie&nbsp;? Une transition ne s'évalue pas seulement à ce qu'elle améliore, mais aussi à ce qu'elle déplace, à ce qu'elle reporte et à ce qu'elle engendre. Le papier invite finalement à renverser l'ordre des questions&nbsp;: déterminer d'abord les niveaux de consommation et les contraintes que nous jugeons non négociables, puis examiner les trajectoires énergétiques compatibles avec eux. Fixer d'abord les seuils, ensuite les chemins.
