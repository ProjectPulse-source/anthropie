---
title: "Que peut décider la France dans l'Union européenne ?"
description: "À trois, la France, l'Allemagne et l'Italie pèsent {ue.pop_frdeit} % de la population de l'Union retenue par le Conseil pour {ue.pop_annee}, mais ne peuvent pas bloquer seules un texte à la majorité qualifiée ordinaire, quand les Vingt-Sept votent. Ce que la France décide seule, ce qu'elle décide avec les autres États et ce qu'elle peut empêcher : le traité sur l'Union européenne et le TFUE cités mot pour mot, la règle de vote au Conseil, les votes publics de la France sur des actes législatifs du {ue.debut} au {ue.fin}, dont les {ue.n_actes} où elle n'a pas voté pour ({ue.fr_c} contre, {ue.fr_a} abstentions), chacun relié au résultat publié par le Conseil et à l'acte paru au Journal officiel, et la transposition des directives au {ue.tr_date}. Données ouvertes."
chapo: "La France fixe elle-même ses programmes scolaires : les traités laissent aux États le contenu de l'enseignement. Au Conseil de l'Union, elle peut bloquer seule une harmonisation de la TVA, qui exige l'unanimité ; à la majorité qualifiée ordinaire, quand les Vingt-Sept votent, elle doit trouver au moins trois alliés pour bloquer un texte. Dans les votes législatifs publics du Conseil, du {ue.debut} au {ue.fin}, elle a voté contre {ue.fr_contre}, et les {ue.fr_c_l} textes ont été adoptés ; elle s'est abstenue {ue.fr_abst} et a voté pour dans tous les autres cas."
date: 2026-10-06
lastmod: 2026-12-15
journal:  # révisions qui changent la lecture de la page
  - {date: 2026-12-15, texte: "Ajout : le service d'information au public du Conseil confirme qu'aucun vote n'est enregistré dans sa base au 17 mai 2021 (réponse du 14/12/2026, qui n'est pas une position officielle du Conseil) ; les deux entrées restent hors du compte."}
  - {date: 2026-12-13, texte: "Ajout : la primauté du droit de l'Union sur la loi française, ses conditions et ses limites devant la Constitution, d'après les arrêts fondateurs et cinq affaires jugées de 2020 à 2025 ; ce qu'une loi contraire expose, et les voies pour modifier une obligation européenne ou cesser d'y être soumis ; question nouvelle dans « Avant d'évaluer une promesse européenne »."}
  - {date: 2026-12-12, texte: "Refonte sur le modèle de la page sur le niveau des élèves : votes du Conseil prolongés jusqu'au 11 décembre 2026 (aucun vote contre ni abstention nouveaux de la France) ; ce qu'il faut à la France pour former une minorité de blocage, calculé sur la population que le Conseil retient pour 2026 ; confrontation des lectures du vote final à la recherche ; synthèse et questions fréquentes."}
  - {date: 2026-12-12, texte: "Retrait d'une précision de provenance qui ne reposait que sur une correspondance privée ; les deux entrées restent écartées du compte, sur les pièces publiques."}
  - {date: 2026-11-27, texte: "Précision de méthode : les deux fiches du 17 mai 2021 figurent dans les données ouvertes historiques du Conseil (procédures 4637 et 4782, provenance précisée par le coauteur du jeu SWP) ; qu'elles soient deux votes distincts n'est pas établi, la seconde pouvant être un doublon de la première."}
  - {date: 2026-11-19, texte: "Correction : selon la Commission, la hausse du retard moyen de la France est modérée ; seule celle de la Hongrie ne l'est pas. Les valeurs de 120 % et de +3,2 mois sont lues par le générateur."}
  - {date: 2026-11-18, texte: "Corrections après relecture des sources : la page compte 49 bases juridiques soumises à l'unanimité dans 46 articles, sans les deux règles de procédure qu'elle écarte ; le tableau de la transposition est publié chaque année ; elle dit que le Conseil ne peut, sauf exceptions, amender une proposition de la Commission qu'à l'unanimité (article 293 du traité sur le fonctionnement de l'Union)."}
  - {date: 2026-11-05, texte: "Ajout : selon la même édition du tableau d'affichage, le déficit de transposition de la France a augmenté de 120 % et sa durée moyenne de retard de 3,2 mois. Précision : le Conseil ne peut amender seul une proposition contre la France, mais le texte peut changer sans son accord."}
donnees: [promesses_europe]
og_title: "Que peut décider la France dans l'Union européenne ? — compétences, règles de vote et votes de la France au Conseil — S. Lalut"
og_image: "images/og-europe-promesse.jpg"
og_image_alt: "Carte de partage : « La France au Conseil de l'UE » — nombre de votes contre et d'abstentions des États membres dans les votes publics du Conseil sur des actes législatifs ; la France, en bleu, est en bas de la liste."
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html)
  jeu: "promesses_europe"
  nom: "Compétences et règles de vote de l'Union européenne, votes publics des États membres au Conseil (2009-2026) et transposition des directives par la France"
  description: "Typologie des compétences du TFUE (art. 2 à 6, texte consolidé de 2016) ; inventaire des bases juridiques de la procédure législative ordinaire, contrôlé contre la liste du Secrétariat général du Conseil, et des bases où le Conseil statue à l'unanimité ; votes contre, abstentions et non-participations de chaque État membre dans les votes publics du Conseil sur des actes législatifs, du {ue.debut} au {ue.fin}, contrôlés contre le jeu SWP / GESIS (doi 10.7802/2560) jusqu'au {ue.fin_temoin} ; décompte, note du Conseil et acte publié des cinq actes où la France n'a pas voté pour ; indicateurs de transposition de la France au {ue.tr_date} (Commission)."
  couverture_temporelle: "2009/2026"
  couverture_spatiale: "Union européenne"
  variables:
    - {nom: "Votes des États membres au Conseil : contre, abstention, ne participe pas", unite: "votes publics"}
    - {nom: "Décompte au Conseil des actes où la France n'a pas voté pour : pour, contre, abstention, ne participe pas", unite: "États membres"}
    - {nom: "Bases juridiques du TFUE selon la règle de décision", unite: "paragraphes du traité"}
    - {nom: "Déficits de transposition et de conformité", unite: "% des directives du marché unique"}
    - {nom: "Population de chaque État membre retenue pour la majorité qualifiée (2026)", unite: "habitants et % de la population de l'Union"}
  sources:
    - "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:12016E/TXT"
    - "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:12016M/TXT"
    - "https://www.consilium.europa.eu/en/general-secretariat/corporate-policies/transparency/voting-results/"
    - "https://doi.org/10.7802/2560"
    - "https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32025D2427"
    - "https://single-market-scoreboard.ec.europa.eu/enforcement-tools/transposition_en"
  mots: ["Union européenne", "Conseil de l'Union européenne", "majorité qualifiée", "unanimité", "compétences de l'Union", "principe d'attribution", "TFUE", "transposition", "promesses"]
  fichiers: ["promesses_europe.csv", "promesses_europe.json"]
  doi: "10.5281/zenodo.23212664"
  apropos: "promesses électorales et institutions politiques françaises"
faq:
  - question: "La France peut-elle bloquer une loi européenne ?"
    answer: "Cela dépend de la règle de vote que le traité fixe pour la matière. À la majorité qualifiée, la règle la plus fréquente, aucun État ne bloque seul : en principe, une minorité de blocage doit réunir au moins quatre membres du Conseil, et quand, en application des traités, certains États ne prennent pas part au vote, elle se calcule sur les seuls États participants (article 238, paragraphe 3, du TFUE). Là où le traité exige l'unanimité, par exemple pour la fiscalité indirecte (article 113 du TFUE) ou le cadre financier pluriannuel (article 312), un seul vote contre suffit à empêcher l'adoption ; une abstention, non."
  - question: "Que peut décider la France sans l'Union européenne ?"
    answer: "Tout ce que les traités n'ont pas attribué à l'Union appartient aux États (traité sur l'Union européenne, art. 4 et 5) : le traité nomme lui-même la sécurité nationale, qui reste de la seule responsabilité de chaque État. Dans la santé, l'industrie, la culture, le tourisme, l'éducation, la protection civile et la coopération administrative, la loi demeure nationale et l'Union ne fait qu'appuyer, coordonner ou compléter l'action des États (TFUE, art. 6), sans exclure d'autres compétences de l'Union dans le même secteur, comme les normes de qualité et de sécurité des médicaments (art. 168, § 4). Dans tous les cas, la France décide dans le respect du droit de l'Union : elle ne peut pas, par exemple, dans le domaine d'application des traités, discriminer en raison de la nationalité."
  - question: "Le droit européen prime-t-il sur la Constitution française ?"
    answer: "Pour la Cour de justice de l'Union, oui : la primauté vaut aussi contre les constitutions nationales. Pour les juges français, la Constitution reste au sommet de l'ordre interne, et la participation de la France à l'Union y est elle-même inscrite (art. 88-1). Le Conseil constitutionnel réserve les principes inhérents à l'identité constitutionnelle de la France ; le Conseil d'État, les exigences constitutionnelles que le droit de l'Union ne protège pas de manière équivalente. Sous la Constitution, lorsqu'une loi est incompatible avec une règle européenne d'effet direct dans le litige, le juge doit la laisser inappliquée si aucune interprétation conforme n'est possible. Ni le président ni le Parlement n'ont donc le pouvoir de se dispenser seuls d'une obligation européenne."
  - question: "Combien de fois la France a-t-elle voté contre une loi européenne ?"
    answer: "Dans les votes publics du Conseil de l'Union européenne sur des actes législatifs, du {ue.debut} au {ue.fin}, la France a voté contre {ue.fr_contre} et s'est abstenue {ue.fr_abst}. Les textes contre lesquels elle a voté ont été adoptés à la majorité qualifiée. Sur le même relevé, l'Allemagne a voté contre {ue.de_c} fois et les Pays-Bas {ue.nl_c} fois ; ces comptes bruts ne mesurent pas l'influence d'un État."
  - question: "Un vote pour de la France veut-il dire qu'elle a obtenu ce qu'elle voulait ?"
    answer: "Pas nécessairement. Le vote final enregistre la position de la France au dernier moment, après une négociation qu'il ne montre pas : un vote pour est compatible avec un texte qui lui donne l'essentiel de ce qu'elle demandait, avec un compromis où elle a cédé sur certains points, ou avec un ralliement à un texte qu'elle aurait voulu autre. Le décompte des votes ne permet pas de départager ces lectures ; il faudrait des sources sur la négociation, acte par acte."
  - question: "La France transpose-t-elle les directives européennes à temps ?"
    answer: "Selon le tableau d'affichage du marché unique de la Commission, au {ue.tr_date}, {ue.tr_def} % des directives de ce marché dont l'échéance était passée n'avaient pas été notifiées comme entièrement transposées par la France, comme en moyenne dans l'Union. L'objectif fixé par le Conseil européen en 2007 est de 1 % ; la Commission a proposé de le ramener à 0,5 %. Les directives qu'elle tenait pour mal transposées, d'après ses procédures d'infraction, représentaient {ue.tr_conf} % pour la France. La moyenne de l'Union était de {ue.tr_conf_ue} %. Selon la même édition, le déficit de la France a augmenté de {ue.tr_hausse} % par rapport à l'édition précédente."
ressource:  # index /ressources/ (layouts/ressources/list.html)
  type: ["juridique-institutionnel", "quantitatif"]  # protocoles de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/ce-que-la-france-peut-decider-dans-l-union-europeenne.md"  # fiche de conception (règle 12 du site)
  refonte: "2026-12-12"
  bloc: "promesses"
  livres: ["un-president-peut-il-tenir-ses-promesses"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 70
  prolongement: true
  nature: "Traités (EUR-Lex), votes du Conseil de l'UE contrôlés par un second jeu, résultats et actes relus à la source, Commission ; données ouvertes"
onglet:  # panneau « Prolongements » de la barre du dossier (partials/barre-bloc.html)
  long: "Que peut décider la France dans l'Union européenne ?"
  court: "Europe"
  role: "seule, à plusieurs, malgré elle"
---

<div class="carte-point carte-point--lecture">

<p class="carte-point__titre">Que disent les votes de la France au Conseil&nbsp;?</p>

Sur les {{< ue-val "entrees" >}}&nbsp;entrées du relevé des votes législatifs publics du Conseil, du {{< ue-val "debut" >}} au {{< ue-val "fin" >}}, **{{< ue-val "fr_pour" >}} indiquent un vote favorable de la France**, {{< ue-val "fr_a" >}} une abstention et {{< ue-val "fr_c" >}} un vote contre&nbsp;: les gouvernements français ont donc approuvé presque tous les textes de ce relevé. Pour savoir ce qu'ils ont obtenu, il faut remonter du vote à la négociation.

<div class="carte-point__acces">

Accès directs&nbsp;: [les {{< ue-val "n_actes" >}}&nbsp;actes où la France n'a pas voté pour](#votes-au-conseil) · [ce qu'il lui faut pour bloquer](#regles-de-vote) · [évaluer une promesse européenne](#avant-d-evaluer)

</div>

</div>

{{< reutiliser-ancre >}}

<p class="donnees-ligne"><span class="badge-donnees">Données mises à jour le {{< ue-val "releve" >}}</span> Traités en vigueur (TUE et TFUE, version consolidée de 2016)&nbsp;; Conseil de l'Union européenne&nbsp;: votes publics du {{< ue-val "debut" >}} au {{< ue-val "fin" >}} et population retenue pour la majorité qualifiée en {{< ue-val "pop_annee" >}}&nbsp;; Commission&nbsp;: transposition au {{< ue-val "tr_date" >}}. Télécharger&nbsp;: <a href="/promesses_europe.csv">CSV</a> · <a href="/promesses_europe.json">JSON</a> · <a href="#sources">méthode</a></p>

## Que peut décider la France seule&nbsp;? {#decider-seule}

<div class="resultat-phrase">

La France décide seule dans les matières que les traités n'ont pas confiées à l'Union, comme la sécurité nationale, et dans celles où l'Union ne fait qu'appuyer, coordonner ou compléter l'action des États, comme l'éducation ou la culture&nbsp;; elle y décide dans le respect du droit de l'Union.

</div>

<div class="paire">
<div>

Ce que les traités n'ont pas confié à l'Union reste aux États&nbsp;: c'est le principe d'attribution (traité sur l'Union européenne, ou TUE, art.&nbsp;4 et 5). Le traité nomme lui-même une matière qui reste nationale&nbsp;: «&nbsp;{{< ue-val "cit_tue4_2" >}}&nbsp;» (TUE, art.&nbsp;4, §&nbsp;2). Dans d'autres domaines, la loi reste nationale et l'Union ne fait qu'appuyer, coordonner ou compléter l'action des États, sans harmoniser leurs législations&nbsp;: {{< ue-val "appui" >}} (traité sur le fonctionnement de l'Union européenne, ou TFUE, art.&nbsp;2, §&nbsp;5, et art.&nbsp;6).

</div>
<div>

Détenir une compétence ne dispense pas de respecter les règles communes en l'exerçant. Chaque État doit assurer l'exécution des obligations nées des traités (coopération loyale, TUE, art.&nbsp;4, §&nbsp;3) et ne peut pas, dans le domaine d'application des traités, discriminer en raison de la nationalité (TFUE, art.&nbsp;18)&nbsp;; une loi française qui touche aux échanges peut en outre rencontrer les libertés de circulation du marché intérieur. Un même secteur peut d'ailleurs relever de plusieurs compétences&nbsp;: la compétence d'appui ne permet pas, sur ce seul fondement, d'harmoniser les lois nationales, mais en santé, par exemple, le traité permet aussi à l'Union de fixer des normes de qualité et de sécurité pour les organes, le sang, les médicaments et les dispositifs médicaux (TFUE, art.&nbsp;168, §&nbsp;4).

</div>
</div>

<details class="repli"><summary>Les articles cités, mot pour mot</summary>

Le TUE pose la règle&nbsp;: «&nbsp;{{< ue-val "cit_tue4_1" >}}&nbsp;» (art.&nbsp;4, §&nbsp;1). Le principe d'attribution&nbsp;: «&nbsp;{{< ue-val "cit_tue5_2" >}}&nbsp;» (art.&nbsp;5, §&nbsp;2). Dans les domaines d'appui, de coordination et de complément, les actes de l'Union «&nbsp;{{< ue-val "cit_2_5b" >}}&nbsp;» (TFUE, art.&nbsp;2, §&nbsp;5). La coopération loyale&nbsp;: «&nbsp;{{< ue-val "cit_tue4_3" >}}&nbsp;» (TUE, art.&nbsp;4, §&nbsp;3). La non-discrimination&nbsp;: «&nbsp;{{< ue-val "cit_18" >}}&nbsp;» (TFUE, art.&nbsp;18).

Les deux traités sont cités dans leur version consolidée de 2016, c'est-à-dire les textes en vigueur, modifications successives intégrées, publiés au Journal officiel de l'Union européenne&nbsp;; la page ne dépouille pas la jurisprudence de la Cour qui les interprète&nbsp;; la primauté et ses limites font l'objet d'un examen ciblé ci-dessous.

</details>

**«&nbsp;La France décide seule&nbsp;» ne veut pas dire «&nbsp;le président décide seul&nbsp;».** Une décision nationale peut exiger une loi, un décret ou l'intervention d'autres autorités françaises&nbsp;: la page [Que peut décider le président de la République seul&nbsp;?](/pouvoirs-du-president-de-la-republique/#decider-seul) les distingue.

### Et si une décision française se heurte au droit de l'Union&nbsp;? {#primaute}

**Lorsqu'une loi française est incompatible avec une règle européenne d'effet direct dans le litige, le juge doit la laisser inappliquée si aucune interprétation conforme n'est possible&nbsp;; il ne l'abroge pas** (Cour de justice, arrêt *Popławski*, 2019). La Cour de cassation a écarté dès 1975 une loi postérieure au traité (arrêt *Cafés Jacques Vabre*), et le Conseil d'État a accepté en 1989 de contrôler une telle loi au regard du traité (arrêt *Nicolo*), sur le fondement de l'article&nbsp;55 de la Constitution&nbsp;; le Conseil constitutionnel, lui, rattache la primauté à l'article&nbsp;88-1. La primauté n'est pas énoncée dans les articles des traités&nbsp;: la Cour de justice l'a posée en 1964 (arrêt *Costa*), et la déclaration n°&nbsp;17 annexée au traité de Lisbonne la rappelle expressément.

**Au-dessus des lois, la Constitution&nbsp;: la Cour de justice et les juges français ne reconnaissent pas la même autorité ultime.** Pour la Cour de justice, la primauté vaut aussi contre la Constitution d'un État (arrêt *Internationale Handelsgesellschaft*, 1970). Pour les juges français, la Constitution reste au sommet de l'ordre juridique interne, et deux réserves en découlent. Face à une loi qui se borne à transposer une directive précise et inconditionnelle, le Conseil constitutionnel limite son contrôle de fond aux principes inhérents à l'identité constitutionnelle de la France, sauf consentement du constituant. Le Conseil d'État écarterait l'application d'une directive ou d'un règlement, dans la stricte mesure nécessaire, si elle privait de garanties effectives une exigence constitutionnelle que le droit de l'Union ne protège pas de manière équivalente. Le traité impose bien à l'Union de respecter l'identité nationale des États, «&nbsp;{{< ue-val "cit_tue4_2id" >}}&nbsp;» (TUE, art.&nbsp;4, §&nbsp;2)&nbsp;; mais, selon la Cour de justice, une cour constitutionnelle qui juge un acte adopté par l'Union contraire à cette identité doit saisir la Cour de justice, seule compétente pour l'invalider (arrêt *Commission contre Pologne*, 2025). Le désaccord porte donc aussi sur l'autorité qui tranche en dernier ressort.

**La Constitution permet de traiter un conflit avec un traité avant sa ratification.** Lorsque le Conseil constitutionnel, saisi au titre de l'article&nbsp;54, constate une incompatibilité, la ratification ne peut être autorisée qu'après une révision de la Constitution&nbsp;: ce fut le cas pour Maastricht, Amsterdam, le traité de 2004 et Lisbonne. Ce règlement préalable ne couvre ni le droit adopté ensuite par l'Union, ni l'interprétation qu'en donne la Cour de justice.

**Sur ce terrain, dans trois affaires de 2021, les juges français ont rappelé leurs réserves sans les opposer au droit de l'Union&nbsp;; en Allemagne et en Pologne, des juges constitutionnels sont allés jusqu'au refus.** Les trois affaires françaises portaient sur la conservation des données de connexion et le temps de travail des gendarmes (Conseil d'État), et sur le réacheminement des étrangers non admis (Conseil constitutionnel). La Cour constitutionnelle allemande a jugé en 2020 qu'un arrêt de la Cour de justice sur les rachats de titres publics de la BCE avait été rendu, pour le contrôle de la proportionnalité, hors de son mandat&nbsp;; la procédure de la Commission a été close en 2021 sur des engagements formels de l'Allemagne. Le Tribunal constitutionnel polonais a déclaré en 2021 plusieurs articles du traité contraires à la Constitution polonaise, dans la mesure où ils la priveraient de son rang de loi suprême&nbsp;; saisie par la Commission, la Cour de justice a constaté en 2025 le manquement de la Pologne.

**Une loi contraire au droit de l'Union ne suffit donc pas à s'en affranchir.** Elle peut rester en vigueur tout en étant laissée inappliquée par le juge, et l'État s'expose à une procédure en manquement. Pour modifier une obligation européenne ou cesser d'y être soumise, la France dispose d'autres voies&nbsp;: obtenir la modification d'un acte de l'Union, ou une dérogation quand le droit de l'Union la prévoit&nbsp;; contester la légalité d'un acte devant la Cour de justice (TFUE, art.&nbsp;263)&nbsp;; faire réviser les traités, ce qui suppose, en procédure ordinaire, l'accord et la ratification de tous les États (TUE, art.&nbsp;48)&nbsp;; se retirer de l'Union (TUE, art.&nbsp;50). Mais tant qu'elle reste soumise à une obligation européenne, ni le président ni le Parlement n'ont le pouvoir de s'en dispenser seuls.

<details class="repli"><summary>Le détail des textes et des affaires</summary>

**L'effet direct.** Une règle européenne dépourvue d'effet direct ne peut être invoquée pour écarter une loi contraire&nbsp;; une directive ne peut pas, par elle-même, créer d'obligations à la charge d'un particulier (arrêt *Popławski*, points 62 à 68). Le juge doit d'abord chercher une interprétation de la loi conforme au droit de l'Union (point&nbsp;58).

**La primauté inscrite dans le traité de 2004, qui n'a pas été ratifié, et non reprise dans les articles du traité de Lisbonne.** Le traité de 2004 établissant une Constitution pour l'Europe posait expressément que cette Constitution et le droit adopté par les institutions de l'Union priment le droit des États membres (art.&nbsp;I-6). Le Conseil constitutionnel avait jugé que cet article ne modifiait pas la portée de la primauté, telle qu'elle résulte de l'article&nbsp;88-1, et que le nom de ce traité était sans incidence sur la place de la Constitution française au sommet de l'ordre juridique interne (décision n°&nbsp;2004-505 DC). Le traité de Lisbonne ne l'a pas repris&nbsp;; selon l'avis du Service juridique du Conseil annexé à la déclaration n°&nbsp;17, cette absence ne change rien à l'existence du principe ni à la jurisprudence de la Cour de justice.

**La Constitution au sommet, et les deux réserves.** Le Conseil d'État et la Cour de cassation jugent que la supériorité des traités sur les lois ne vaut pas contre les dispositions constitutionnelles (arrêts *Sarran*, 1998, et *Fraisse*, 2000). Le Conseil constitutionnel fonde sa réserve d'identité sur l'article&nbsp;88-1 (décisions de 2006 et de 2021). Saisi d'une question prioritaire de constitutionnalité, il ne contrôle une loi qui se borne à transposer une directive précise et inconditionnelle au regard des droits et libertés que la Constitution garantit que si elle met en cause une règle ou un principe inhérent à l'identité constitutionnelle de la France, sans protection équivalente dans le droit de l'Union (décision n°&nbsp;2021-940 QPC, point&nbsp;13). Le Conseil d'État a posé sa propre réserve en 2021 (décision *French Data Network*, point&nbsp;5). Au titre de l'article&nbsp;54, le Conseil constitutionnel a exigé une révision de la Constitution avant la ratification des traités de Maastricht, d'Amsterdam, de 2004 et de Lisbonne (décisions de 1992, 1997, 2004 et 2007).

**Les données de connexion devant le Conseil d'État (2021).** Le traité réserve la sécurité nationale à chaque État (TUE, art.&nbsp;4, §&nbsp;2). En 2020, la Cour de justice a pourtant jugé qu'une mesure nationale prise pour la protéger n'échappe pas, pour ce seul motif, au droit de l'Union, et que celui-ci ne permet d'imposer aux opérateurs une conservation généralisée et indifférenciée des données de trafic et de localisation que face à une menace grave pour la sécurité nationale, réelle et actuelle ou prévisible (arrêt *La Quadrature du Net*, point&nbsp;99 et dispositif). Devant le Conseil d'État, le gouvernement soutenait que la Cour avait excédé sa compétence. Le Conseil d'État a écarté l'argument&nbsp;: il ne lui appartient pas de contrôler le respect par la Cour de la répartition des compétences entre l'Union et les États. Il a jugé que la sauvegarde des intérêts fondamentaux de la Nation, la prévention des atteintes à l'ordre public, la lutte contre le terrorisme et la recherche des auteurs d'infractions ne bénéficient pas, en droit de l'Union, d'une protection équivalente à celle de la Constitution&nbsp;; mais, pour chaque disposition examinée, il a conclu qu'appliquer le droit de l'Union ne les privait pas de garanties effectives. Il a admis la conservation généralisée des données de trafic et de localisation au titre d'une menace grave pour la sécurité nationale, à condition que cette menace soit réexaminée au moins une fois par an&nbsp;; les données d'identité civile, de comptes et de paiements et les adresses IP n'étaient pas visées par ce réexamen. Il a écarté la loi française en tant qu'elle imposait la conservation généralisée pour d'autres finalités, et laissé au gouvernement six mois pour limiter ces finalités et adapter sa réglementation (décision *French Data Network*, points 46, 58 et 59).

**Le temps de travail des gendarmes devant le Conseil d'État (2021).** Saisi du refus de transposer aux militaires de la gendarmerie la directive de 2003 sur le temps de travail, le Conseil d'État a rappelé sa réserve et jugé que la libre disposition de la force armée, exigence constitutionnelle, ne bénéficie pas en droit de l'Union d'une protection équivalente. Il a pourtant tranché par l'interprétation de la directive et de son champ, sans se prononcer sur cette exigence, et rejeté la requête (décision du 17&nbsp;décembre 2021, n°&nbsp;437125).

**Le réacheminement des étrangers devant le Conseil constitutionnel (2021).** Saisi d'une question posée par Air France sur l'obligation faite aux transporteurs aériens de réacheminer les étrangers dont l'entrée en France est refusée, le Conseil constitutionnel a reconnu un principe inhérent à l'identité constitutionnelle de la France&nbsp;: l'interdiction, tirée de l'article&nbsp;12 de la Déclaration de 1789, de déléguer à des personnes privées des compétences de police administrative générale inhérentes à l'exercice de la force publique. Il a jugé que la loi ne déléguait rien de tel, la décision de réacheminer restant aux autorités chargées du contrôle à la frontière, et l'a déclarée conforme (décision n°&nbsp;2021-940 QPC).

**L'Allemagne (2020-2021).** Le 5&nbsp;mai 2020, la Cour constitutionnelle fédérale allemande a jugé que l'arrêt par lequel la Cour de justice avait validé le programme de rachats de titres publics de la BCE avait été rendu, pour son contrôle de la proportionnalité, hors de son mandat (*ultra vires*), et que les décisions de la BCE l'étaient aussi. La Commission avait engagé une procédure d'infraction&nbsp;; elle l'a close le 2&nbsp;décembre 2021, après que l'Allemagne eut formellement déclaré reconnaître les principes d'autonomie, de primauté, d'effectivité et d'application uniforme du droit de l'Union, ainsi que l'autorité de la Cour de justice, dont les décisions sont définitives et obligatoires.

**La Pologne (2021-2025).** Le 7&nbsp;octobre 2021, le Tribunal constitutionnel polonais, saisi par le Premier ministre, a jugé plusieurs dispositions du traité sur l'Union européenne contraires à la Constitution polonaise, en tant notamment qu'elles priveraient celle-ci de son rang de loi suprême ou permettraient aux juges d'en écarter les dispositions. Le 18&nbsp;décembre 2025, la Cour de justice a jugé que la Pologne, au vu de cet arrêt et d'un autre du 14&nbsp;juillet 2021, avait manqué à ses obligations au titre de la protection juridictionnelle effective (TUE, art.&nbsp;19, §&nbsp;1) et des principes d'autonomie, de primauté, d'effectivité et d'application uniforme du droit de l'Union&nbsp;; elle a aussi constaté que le Tribunal, en raison d'irrégularités dans la nomination de trois de ses membres en 2015 et de sa présidente en 2016, ne satisfaisait pas aux exigences d'un tribunal indépendant et impartial, établi préalablement par la loi. L'article&nbsp;4, §&nbsp;2, TUE, y juge-t-elle, n'autorise pas une cour constitutionnelle ou suprême à écarter une norme du droit de l'Union au motif qu'elle méconnaîtrait l'identité nationale telle que cette cour la définit&nbsp;; si celle-ci estime qu'un acte de droit dérivé la méconnaît, elle doit saisir la Cour de justice d'une question préjudicielle (TFUE, art.&nbsp;267), seule la Cour pouvant constater l'invalidité d'un acte de l'Union (affaire C-448/23, points 229 et 230, et dispositif).

**Les voies pour changer une obligation européenne.** La révision ordinaire des traités exige que les gouvernements arrêtent les modifications «&nbsp;{{< ue-val "cit_48_4a" >}}&nbsp;» et que tous les États les ratifient «&nbsp;{{< ue-val "cit_48_4b" >}}&nbsp;» (TUE, art.&nbsp;48, §&nbsp;4). Les procédures simplifiées ont leurs propres conditions&nbsp;: une décision du Conseil européen révisant les politiques internes de l'Union, prise à l'unanimité, doit être approuvée par chaque État et ne peut accroître ses compétences (§&nbsp;6)&nbsp;; la «&nbsp;passerelle&nbsp;» qui fait passer une matière de l'unanimité à la majorité qualifiée exige l'unanimité du Conseil européen et l'approbation du Parlement européen, ne vaut pas pour les décisions ayant des implications militaires ou de défense, et échoue si un seul parlement national s'y oppose dans les six mois (§&nbsp;7). Le retrait, décidé par un État «&nbsp;{{< ue-val "cit_50_1" >}}&nbsp;», ne change pas la règle pour les autres&nbsp;; les traités cessent de s'appliquer à cet État à l'entrée en vigueur de l'accord de retrait ou, à défaut, deux ans après la notification, sauf prorogation décidée à l'unanimité avec lui (TUE, art.&nbsp;50, §&nbsp;1 et 3). La procédure en manquement est décrite plus bas, dans la section sur la transposition&nbsp;: elle ne conduit pas d'office à une sanction financière.

</details>

## Dans quelles matières l'Union décide-t-elle&nbsp;? {#competences}

Le TFUE range les compétences attribuées à l'Union en trois catégories principales (art.&nbsp;2 à 6).

<div class="liste-cartes">

1. **Compétence exclusive** (art.&nbsp;3)&nbsp;: seule l'Union légifère, les États ne le pouvant que si elle les y habilite ou pour appliquer ses actes. Elle couvre {{< ue-val "exclusives" >}}, ainsi que certains accords internationaux.
2. **Compétence partagée** (art.&nbsp;4)&nbsp;: l'Union et les États peuvent légiférer, les États dans la mesure où l'Union n'a pas exercé la sienne. Elle couvre notamment le marché intérieur, l'agriculture et la pêche, l'environnement, les transports et l'énergie.
3. **Appui, coordination, complément** (art.&nbsp;6)&nbsp;: les États gardent leurs lois&nbsp;; l'Union appuie, coordonne ou complète leur action, et ses actes, même législatifs, ne peuvent pas harmoniser les lois nationales (art.&nbsp;2, §&nbsp;5). Cela couvre la santé humaine, l'industrie, la culture, l'éducation et les autres domaines nommés dans la section précédente&nbsp;: la France fixe par exemple elle-même ses programmes scolaires (art.&nbsp;165).

</div>

<details class="repli"><summary>Ce que disent les articles 2 à 6 du TFUE</summary>

L'article&nbsp;2, §&nbsp;1, sur la compétence exclusive&nbsp;: «&nbsp;{{< ue-val "cit_2_1" >}}&nbsp;» L'article&nbsp;2, §&nbsp;2, sur la compétence partagée&nbsp;: «&nbsp;{{< ue-val "cit_2_2" >}}&nbsp;» La liste des compétences partagées n'est pas fermée&nbsp;: est partagée toute compétence attribuée qui n'est ni exclusive ni d'appui (art.&nbsp;4, §&nbsp;1). Pour la recherche, le développement technologique, l'espace, la coopération au développement et l'aide humanitaire, l'action de l'Union ne peut pas empêcher les États d'exercer leur propre compétence (art.&nbsp;4, §&nbsp;3 et 4). L'Union dispose aussi d'une compétence exclusive pour certains accords internationaux (art.&nbsp;3, §&nbsp;2).

Les États coordonnent en outre leurs politiques économiques et de l'emploi selon les modalités du traité, et l'Union peut prendre des initiatives pour coordonner leurs politiques sociales (art.&nbsp;5)&nbsp;; la politique étrangère et de sécurité commune suit les règles propres du TUE (art.&nbsp;2, §&nbsp;4).

</details>

{{< ue-tableau "competences" "Les domaines, cités dans le texte du traité" >}}

Là où l'Union est compétente, reste à savoir qui écrit le texte, et qui le vote.

## Qui met un texte à l'agenda, qui le propose, qui l'adopte&nbsp;? {#initiative}

Trois pouvoirs se distinguent.

<div class="paire">
<div>

**Proposer** revient en règle générale à la Commission (TUE, art.&nbsp;17, §&nbsp;2&nbsp;; TFUE, art.&nbsp;294, §&nbsp;2). Un gouvernement peut demander un texte européen&nbsp;; il ne le dépose pas.

**Mettre un sujet à l'agenda** lui reste ouvert, s'il agit avec d'autres. Le Conseil peut demander à la Commission de lui soumettre des propositions, et, si elle ne le fait pas, elle doit lui en donner les raisons (TFUE, art.&nbsp;241). Dans la coopération judiciaire en matière pénale et la coopération policière, les actes peuvent aussi être adoptés «&nbsp;{{< ue-val "cit_76" >}}&nbsp;» (art.&nbsp;76).

</div>
<div>

**Adopter** revient, dans la procédure législative ordinaire, au Parlement européen et au Conseil de l'Union européenne. Deux institutions portent un nom voisin&nbsp;: au Conseil de l'Union européenne siège un ministre de chaque État, selon le sujet traité (agriculture, finances, environnement…)&nbsp;; au Conseil européen siègent les chefs d'État ou de gouvernement, qui fixent les orientations générales et ne votent pas les lois (TUE, art.&nbsp;15, §&nbsp;1&nbsp;: «&nbsp;{{< ue-val "cit_tue15" >}}&nbsp;»). Les votes de cette page sont ceux du Conseil de l'Union européenne.

</div>
</div>

**Ce que la proposition change pour la France.** Une fois la proposition déposée, le Conseil ne peut l'amender qu'à l'unanimité, sauf dans les cas que le traité énumère (conciliation avec le Parlement européen, procédures budgétaires et financières)&nbsp;; la Commission, elle, peut modifier sa proposition tant que le Conseil n'a pas statué (TFUE, art.&nbsp;293). Hors ces exceptions, le Conseil ne peut pas amender lui-même la proposition contre le vote de la France, et une majorité d'États, la France comprise, ne suffit pas non plus à l'amender. Le texte peut pourtant changer sans son accord&nbsp;: la Commission peut modifier sa proposition et, dans la procédure législative ordinaire, le Conseil peut adopter à la majorité qualifiée les amendements du Parlement que la Commission a repris, en première lecture, ou qui ont reçu son avis favorable, en deuxième lecture (TUE, art.&nbsp;16, §&nbsp;3&nbsp;; TFUE, art.&nbsp;293 et 294).

<details class="repli"><summary>Les articles cités, mot pour mot</summary>

L'initiative de la Commission&nbsp;: «&nbsp;{{< ue-val "cit_17_2" >}}&nbsp;» (TUE, art.&nbsp;17, §&nbsp;2)&nbsp;; l'article qui décrit la procédure législative ordinaire s'ouvre ainsi&nbsp;: «&nbsp;{{< ue-val "cit_294_2" >}}&nbsp;» (TFUE, art.&nbsp;294, §&nbsp;2). La demande du Conseil, et ce qui suit un refus&nbsp;: «&nbsp;{{< ue-val "cit_241" >}}&nbsp;» (TFUE, art.&nbsp;241). Le Conseil de l'Union européenne réunit un représentant de chaque État membre au niveau ministériel (TUE, art.&nbsp;16, §&nbsp;2).

L'article&nbsp;293 du TFUE, premier paragraphe&nbsp;: lorsque le Conseil statue sur proposition de la Commission, «&nbsp;{{< ue-val "cit_293_1" >}}&nbsp;». Deuxième paragraphe&nbsp;: «&nbsp;{{< ue-val "cit_293_2" >}}&nbsp;».

</details>

## Selon quelle règle le Conseil décide-t-il&nbsp;? {#regles-de-vote}

<div class="figure-lecture">
<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/europe-blocage-m.svg" width="300" height="1224">
    <img src="/img/europe-blocage.svg" alt="Cinq barres, en pourcentage de la population de l'Union retenue par le Conseil pour {{< ue-val "pop_annee" >}}, à la majorité qualifiée ordinaire, les Vingt-Sept prenant part au vote et tous les autres États votant pour, avec le seuil de {{< ue-val "pop_seuil_blocage" >}}&nbsp;% : la France seule, {{< ue-val "pop_fr" >}}&nbsp;%, ne bloque pas ; avec l'Allemagne, {{< ue-val "pop_frde" >}}&nbsp;%, ne bloque pas ; avec l'Italie, {{< ue-val "pop_frdeit" >}}&nbsp;%, ne bloque pas, faute d'un quatrième État ; avec {{< ue-val "pop_plus_petit" >}}, {{< ue-val "pop_avec_plus_petit" >}}&nbsp;%, bloque ; la France avec les trois États les moins peuplés ({{< ue-val "pop_petits" >}}), {{< ue-val "pop_fr_petits" >}}&nbsp;%, ne bloque pas, faute de population." width="720" height="523" loading="lazy">
  </picture>
  <figcaption>Minorité de blocage au Conseil en {{< ue-val "pop_annee" >}}&nbsp;: part de la population et nombre d'États, exemples théoriques ({{< ue-val "pop_decision" >}}&nbsp;; calcul de l'auteur).</figcaption>
</figure>
<div class="figure-lecture__texte">
<div class="resultat-phrase">

À la majorité qualifiée ordinaire, quand les Vingt-Sept votent, la France, qui représente {{< ue-val "pop_fr" >}}&nbsp;% de la population de l'Union retenue par le Conseil pour {{< ue-val "pop_annee" >}}, ne peut pas bloquer seule un texte&nbsp;: il lui faut soit au moins trois autres États pesant ensemble plus de {{< ue-val "pop_manque" >}}&nbsp;% de la population, soit {{< ue-val "pop_n_etats_bloc_l" >}}&nbsp;États, elle comprise, qui ne votent pas pour, quelle que soit leur population.

</div>

À l'unanimité, en revanche, le seul vote contre de la France suffit à empêcher l'adoption. La règle applicable dépend de la base juridique, l'article du traité sur lequel l'acte est fondé.
</div>
</div>

Le cas général est la **majorité qualifiée**, définie comme «&nbsp;{{< ue-val "cit_16_4" >}}&nbsp;» (TUE, art.&nbsp;16, §&nbsp;4)&nbsp;; quand le Conseil ne statue ni sur proposition de la Commission ni sur proposition du haut représentant de l'Union pour les affaires étrangères et la politique de sécurité, il faut «&nbsp;{{< ue-val "cit_238_2" >}}&nbsp;» (TFUE, art.&nbsp;238, §&nbsp;2). Le même article&nbsp;16 ajoute&nbsp;: «&nbsp;{{< ue-val "cit_tue16" >}}&nbsp;». C'est la règle générale&nbsp;; quand, en application des traités, tous les membres du Conseil ne prennent pas part au vote, la majorité qualifiée et la minorité de blocage se calculent sur les seuls États participants (TFUE, art.&nbsp;238, §&nbsp;3). Aucun État ne forme donc seul une minorité de blocage, et la France peut être mise en minorité.

**Ce qu'il faut à la France pour bloquer.** Par la population, il lui faut au moins trois autres États qui représentent ensemble plus de {{< ue-val "pop_manque" >}}&nbsp;% de la population de l'Union. Avec l'Allemagne et l'Italie, elle atteint {{< ue-val "pop_frdeit" >}}&nbsp;%, mais à trois États seulement&nbsp;: un quatrième, quel qu'il soit, suffit alors. Avec les trois États les moins peuplés, elle reste loin du seuil. Une minorité de blocage peut aussi réunir {{< ue-val "pop_n_etats_bloc_l" >}}&nbsp;États qui ne votent pas pour, quelle que soit leur population, puisque la majorité qualifiée en exige quinze. Ce calcul dit ce qu'exige la règle, non quelles coalitions se forment&nbsp;; il vaut pour {{< ue-val "pop_annee" >}}&nbsp;: le Conseil fixe chaque année la population de chaque État d'après les chiffres d'Eurostat ({{< ue-val "pop_decision" >}}), et le relevé des votes, plus bas, couvre aussi des années où s'appliquaient d'autres chiffres de population et, plus tôt encore, d'autres règles de vote. Il concerne la majorité qualifiée ordinaire, celle des textes proposés par la Commission ou par le haut représentant&nbsp;: quand le Conseil statue sans proposition de l'un ou de l'autre (majorité dite renforcée, 72&nbsp;% des membres), la règle des quatre États ne s'applique pas, et la France, l'Allemagne et l'Italie ({{< ue-val "pop_frdeit" >}}&nbsp;%) y bloquent à trois.

La majorité qualifiée ne vaut pourtant pas pour tout changement du texte&nbsp;: on l'a vu, quand le Conseil statue sur proposition de la Commission, il «&nbsp;ne peut amender la proposition que statuant à l'unanimité&nbsp;», sauf aux étapes de conciliation de la procédure législative et pour certaines décisions budgétaires (TFUE, art.&nbsp;293, §&nbsp;1). Un État peut donc empêcher seul une modification que la Commission n'accepte pas&nbsp;; à la majorité qualifiée, il ne peut pas empêcher seul l'adoption d'une proposition que la Commission soutient.

Le relevé des votes, plus bas, traverse trois régimes de la majorité qualifiée&nbsp;: les voix pondérées, puis la double majorité avec la faculté de demander l'ancien calcul, puis la double majorité seule. Les voix des États ont été pondérées jusqu'au {{< ue-val "dm_fin_ancien" >}}. La double majorité s'applique depuis le {{< ue-val "dm_debut" >}}&nbsp;; jusqu'au {{< ue-val "dm_option_fin" >}}, un membre du Conseil pouvait encore demander l'ancien calcul (protocole n°&nbsp;36 sur les dispositions transitoires).

Dans d'autres matières, le Conseil statue à l'**unanimité**&nbsp;: la fiscalité indirecte, les ressources propres de l'Union ou le cadre financier pluriannuel, par exemple (tableau ci-dessous).

**Voter contre ou s'abstenir.** À la majorité qualifiée, voter contre et s'abstenir empêchent tous deux que la voix de l'État contribue à la majorité favorable. Mais les deux positions ne disent pas la même chose politiquement. À l'unanimité, une abstention ne bloque pas&nbsp;: un vote contre suffit à bloquer. Le traité l'écrit ainsi&nbsp;: «&nbsp;{{< ue-val "cit_238_4" >}}&nbsp;» (TFUE, art.&nbsp;238, §&nbsp;4).

{{< ue-tableau "instruments" "La règle de vote, matière par matière, pour une sélection de bases juridiques" >}}

<details class="repli"><summary>Combien de bases juridiques, et comment elles ont été comptées</summary>

Le relevé fait dans le TFUE compte {{< ue-val "n_plo" >}}&nbsp;bases de la procédure législative ordinaire, dans {{< ue-val "n_plo_art" >}}&nbsp;articles, et {{< ue-val "n_una" >}}&nbsp;bases où le Conseil statue à l'unanimité, dans {{< ue-val "n_una_art" >}}&nbsp;articles&nbsp;; ces dernières fondent des actes législatifs et non législatifs. Les mentions de l'unanimité qui règlent la procédure sans fonder un acte (l'amendement par le Conseil de la proposition de la Commission, art.&nbsp;293, §&nbsp;1&nbsp;; les amendements du Parlement qui ont reçu un avis négatif de la Commission, art.&nbsp;294, §&nbsp;9) sont écartées, comme les autres articles qui décrivent la procédure. Ces nombres ne mesurent ni le poids des matières, ni la fréquence des actes adoptés sur chacune de ces bases.

Le texte est la version consolidée du TFUE publiée au Journal officiel de l'Union européenne le 7&nbsp;juin 2016. Chaque domaine des articles&nbsp;3, 4 et 6 est cité mot pour mot, et la complétude de chaque liste est vérifiée sur le texte. {{< ue-val "n_cond" >}}&nbsp;autres bases suivent une procédure qui dépend de la mesure (articles&nbsp;83, §&nbsp;2, et 136, §&nbsp;1). Les {{< ue-val "n_plo" >}}&nbsp;bases de la procédure législative ordinaire et ces {{< ue-val "n_cond_min" >}}&nbsp;bases conditionnelles ont été comparées à la liste que le Secrétariat général du Conseil publiait en 2010 dans son guide de cette procédure (annexe&nbsp;III, {{< ue-val "n_temoin" >}}&nbsp;bases distinctes). La comparaison a fait apparaître des bases qui renvoient à la procédure sans la nommer (articles&nbsp;42, 62 et 177)&nbsp;; une fois celles-ci lues et ajoutées, les deux listes concordent exactement. Les mentions qui ne fondent pas un acte (freins d'urgence, passerelles, articles qui décrivent la procédure) sont écartées&nbsp;; le fichier de données donne le motif de chacune.

La liste des bases à l'unanimité repose sur la présence du mot «&nbsp;unanimité&nbsp;»&nbsp;: une base qui renverrait à cette règle sans employer le mot échapperait au relevé, et aucune autre source ne dresse cette liste sur le même périmètre. Un inventaire universitaire de 2014 (S.&nbsp;Polidori, *Eurostudium3w*) compte {{< ue-val "polidori_tfue" >}}&nbsp;dispositions du TFUE à l'unanimité, Conseil européen compris&nbsp;; ce n'est pas la même unité, et il ne permet donc pas de contrôler ce relevé.

</details>

## Comment la France vote-t-elle au Conseil&nbsp;? {#votes-au-conseil}

<div class="figure-lecture">
{{< figure-svg fichier="europe-votes" alt="Barres horizontales, une par État membre, triées par total : votes contre en foncé, abstentions en clair, avec les deux nombres après chaque barre ; la France, en bleu, est en bas de la liste. Les valeurs sont dans le tableau sous la figure." >}}Votes contre et abstentions de chaque État membre dans les votes publics du Conseil de l'Union européenne sur des actes législatifs, du {{< ue-val "debut" >}} au {{< ue-val "fin" >}}. Le Royaume-Uni n'y figure que jusqu'à son retrait, la Croatie depuis son adhésion en 2013, et le Danemark et l'Irlande ne participent pas à certains actes&nbsp;: ces comptes bruts ne constituent pas un classement d'influence.{{< /figure-svg >}}
<div class="figure-lecture__texte">
<div class="resultat-phrase">

Dans les votes publics du Conseil de l'Union européenne sur des actes législatifs, du {{< ue-val "debut" >}} au {{< ue-val "fin" >}}, la France a voté contre {{< ue-val "fr_contre" >}} et s'est abstenue {{< ue-val "fr_abst" >}}&nbsp;; elle a voté pour dans tous les autres cas.

</div>

Un pays qui vote rarement contre n'est pas nécessairement un pays qui obtient davantage. Ces barres montrent des votes, pas des rapports de force.
</div>
</div>

{{< fig-actions id="votes" >}}

Les {{< ue-val "n_actes" >}}&nbsp;textes ont tous été adoptés. Sur les {{< ue-val "fr_c_l" >}} contre lesquels elle a voté, la France a été mise en minorité&nbsp;: c'est la majorité qualifiée à l'œuvre. À la majorité qualifiée, ses {{< ue-val "fr_a_l" >}} abstentions ne contribuent pas plus qu'un vote contre à réunir la majorité favorable. Chaque ligne du tableau renvoie au résultat publié par le Conseil et à l'acte paru au Journal officiel, dont la date, postérieure au vote, est celle de la signature. La colonne «&nbsp;Second jeu&nbsp;» rapproche chaque décompte de celui du jeu de données de l'Institut allemand pour les affaires internationales et de sécurité (SWP), qui s'arrête au {{< ue-val "fin_temoin" >}}.

{{< ue-tableau "france" "Les actes où la France n'a pas voté pour" "ouvert" >}}

**Deux votes contre que le Conseil n'atteste pas.** Le second jeu de données, tiré des fichiers du Conseil par la SWP, compte deux votes contre supplémentaires de la France, datés du {{< ue-val "ecart_date" >}}, sans titre ni objet. L'auteur les a cherchés dans les publications du Conseil&nbsp;: son récapitulatif des actes du mois ne mentionne ni réunion ni acte législatif ce jour-là, et sa recherche des votes n'en rend aucun entre le {{< ue-val "ecart_avant" >}} et le {{< ue-val "ecart_apres" >}}. Ces deux entrées ne sont donc pas comptées. Ne pas les avoir retrouvées ne prouve pas qu'aucun vote n'ait eu lieu&nbsp;: ce qu'elles désignaient reste inconnu, et le détail de la recherche est donné plus bas, dans le bloc «&nbsp;Comment le relevé a été fait et contrôlé&nbsp;».

{{< ue-tableau "etats" "Les votes de chaque État membre en tableau" >}}

Sur le même relevé, l'Allemagne a voté contre {{< ue-val "de_c" >}}&nbsp;fois et s'est abstenue {{< ue-val "de_a" >}}&nbsp;fois. Les Pays-Bas ont voté contre {{< ue-val "nl_c" >}}&nbsp;fois, la Pologne {{< ue-val "pl_c" >}}&nbsp;fois. La Hongrie l'a fait {{< ue-val "hu_c" >}}&nbsp;fois.

**Ce que ces chiffres ne disent pas.** Ils décrivent la position formelle des États au vote final. Ils ne mesurent ni leur influence dans la négociation, ni ce qu'ils ont obtenu ou cédé, ni leur capacité générale à bloquer une décision. Le relevé ne couvre que les votes **publics** sur des actes **législatifs**&nbsp;: ni les actes non législatifs, ni la politique étrangère, ni les discussions qui précèdent le vote.

<details class="repli"><summary>Comment le relevé a été fait et contrôlé</summary>

**Le relevé.** Le Conseil a cessé de publier ses fichiers de données ouverts (notice revue le 10&nbsp;mars 2025)&nbsp;; ses résultats de vote ne se lisent plus que sur sa page de recherche, qui refuse les requêtes automatisées, et, acte par acte, dans les notes «&nbsp;résultat de vote&nbsp;» de son registre. Le relevé a donc été fait dans un navigateur, le {{< ue-val "releve" >}}, page par page&nbsp;: {{< ue-val "entrees" >}}&nbsp;entrées, exactement le total qu'affiche cette recherche&nbsp;; filtrée tour à tour sur la France et sur l'Allemagne, elle rend les mêmes entrées. Parmi ces votes, {{< ue-val "qmv" >}} relevaient de la majorité qualifiée et {{< ue-val "una" >}} de l'unanimité&nbsp;; la majorité qualifiée sans proposition de la Commission en concerne {{< ue-val "qmv_sp" >}}. Le Conseil affiche {{< ue-val "doublons_l" >}}&nbsp;entrées en double, identiques dans tous leurs champs&nbsp;: le nombre d'actes est compris entre {{< ue-val "entrees_min" >}} et {{< ue-val "entrees" >}}. Ces doublons ne portent ni vote contre ni abstention (le Danemark ne participe pas à l'un d'eux) et ne changent aucun compte de votes contre ou d'abstentions&nbsp;; sans eux, la part des entrées où la France vote pour reste de {{< ue-val "fr_pour_pct_sd" >}}&nbsp;%, comme avec eux ({{< ue-val "fr_pour_pct" >}}&nbsp;%).

**Le second jeu de données.** Le jeu constitué par l'Institut allemand pour les affaires internationales et de sécurité (SWP) à partir des données du Conseil, du {{< ue-val "debut" >}} au {{< ue-val "fin_temoin" >}}, a été rapproché du relevé acte par acte, puis État par État&nbsp;: les comptes de votes contre et d'abstentions de {{< ue-val "etats_identiques" >}}&nbsp;États sur {{< ue-val "etats_total" >}} sont identiques dans les deux sources, et les écarts des autres s'expliquent par les différences décrites ci-dessous, que détaille le fichier de données. Un acte voté le 28&nbsp;mars 2023 manque au jeu SWP, pourtant arrêté deux semaines plus tard. Deux autres entrées du jeu SWP, sans titre et adoptées à l'unanimité, n'ont pas pu être corroborées&nbsp;; elles ne changent aucun compte de votes contre ou d'abstentions.

**Les deux entrées du {{< ue-val "ecart_date" >}}.** Parmi les sources consultables aujourd'hui, elles ne figurent que dans le jeu SWP, sans titre ni objet, chacune avec la France seule contre. Elles portent des identifiants de procédure de vote des fichiers ouverts du Conseil, 4637 et 4782, que celui-ci ne publie plus. Qu'elles correspondent à deux votes distincts n'est pas établi&nbsp;: elles portent la même date et la même répartition des votes, et la seconde n'a aucune métadonnée, si bien qu'elle peut être un doublon de la première. Le récapitulatif mensuel des actes du Conseil pour mai 2021 (document ST&nbsp;8962/21, publié le 28&nbsp;juin 2021) ne mentionne aucune réunion du Conseil ce jour-là&nbsp;; pour ce jour, il ne porte qu'un acte, une décision de politique étrangère et de sécurité commune adoptée par procédure écrite, hors du champ des actes législatifs, et il ne signale aucune procédure écrite législative dans le mois. La recherche des votes du Conseil, consultée le 12&nbsp;octobre 2026, rend des votes le {{< ue-val "ecart_avant" >}}, puis le {{< ue-val "ecart_apres" >}}, et aucun entre les deux&nbsp;; le registre des documents du Conseil ne contient aucun résultat de vote la semaine du {{< ue-val "ecart_date" >}}, alors qu'il contient ceux de la semaine précédente. Faute de corroboration, le compte publié ne les intègre pas. Interrogé le 26&nbsp;novembre 2026, le service d'information au public du Secrétariat général du Conseil a répondu le 14&nbsp;décembre qu'aucun vote n'est enregistré dans sa base de données à cette date&nbsp;; il n'a pas pu rechercher les deux procédures, dont les identifiants ne renvoient plus à aucune page, et précise que sa réponse ne constitue pas une position officielle du Conseil. Quel acte elles concernaient, et s'il s'agit d'une erreur de saisie, d'un doublon ou d'un vote jamais publié, aucune des pièces lues ne permet de le dire.

**Les cinq actes.** Pour chacun, la note «&nbsp;résultat de vote&nbsp;» du Conseil et l'acte publié au Journal officiel, en français et en anglais, ont été archivés le 12&nbsp;octobre 2026. Le décompte est lu dans l'annexe de la note et sur la page de recherche du Conseil&nbsp;; le script qui produit les chiffres et les contrôles de la page (voir «&nbsp;Sources&nbsp;») vérifie dans les pièces archivées la procédure, la date du vote et, dans l'acte, son numéro, sa date et la mention de la décision du Conseil à cette date. Les {{< ue-val "n_actes_temoin" >}}&nbsp;votes couverts par le jeu SWP, jusqu'au {{< ue-val "fin_temoin" >}}, y ont le même décompte, que le script recalcule depuis ce jeu&nbsp;; les {{< ue-val "n_actes_source" >}} suivants sont documentés à la source, sans second jeu&nbsp;: le script relit, pour chacun, le vote de chaque État dans l'annexe archivée de la note du Conseil. {{< ue-val "n_ponderes_maj" >}} de ces votes, antérieurs au {{< ue-val "dm_debut" >}}, ont été comptés en voix pondérées.

**Ce que le producteur du second jeu écrivait déjà.** Deux chercheurs de la SWP, dont l'un des deux auteurs du jeu, écrivaient en décembre&nbsp;2021, dans un document de travail&nbsp;: «&nbsp;{{< ue-val "swp21_cit" >}}&nbsp;». Le relevé de cette page compte, de 2010 à 2021, {{< ue-val "swp21_contre" >}}&nbsp;vote contre et {{< ue-val "swp21_abst" >}}&nbsp;abstentions de la France&nbsp;: le même compte, qui ne comprend donc pas les {{< ue-val "swp24_ecart" >}}&nbsp;votes contre du {{< ue-val "ecart_date" >}} que porte le jeu de données. En avril&nbsp;2024, le même institut écrivait, pour la période de 2010 à septembre&nbsp;2023&nbsp;: «&nbsp;{{< ue-val "swp24_cit" >}}&nbsp;». Le relevé de cette page compte {{< ue-val "swp24_nonpour" >}}&nbsp;votes contre ou abstentions sur cette période. Si «&nbsp;outvoted&nbsp;» compte aussi, en 2024, les abstentions, ce que la phrase de 2021 ne faisait pas, l'écart numérique est de {{< ue-val "swp24_ecart" >}}&nbsp;occurrences, soit autant que les {{< ue-val "swp24_ecart" >}}&nbsp;entrées litigieuses du {{< ue-val "ecart_date" >}}. Faute de liste nominative des {{< ue-val "swp24_annonce" >}}&nbsp;votes retenus dans l'analyse de 2024, cette concordance ne permet pas d'établir qu'il s'agisse des mêmes actes.

</details>

## La France a presque toujours voté pour au Conseil&nbsp;: a-t-elle obtenu ce qu'elle voulait&nbsp;? {#voter-oui}

Le vote final n'enregistre que la dernière étape d'une séquence. **D'abord**, chaque gouvernement arrive avec une position&nbsp;: ce qu'il demande, ce qu'il refuse. **Ensuite**, le texte se négocie. La Commission peut modifier sa proposition tant que le Conseil n'a pas statué, le Parlement européen arrête ses propres positions et, du côté des gouvernements, «&nbsp;{{< ue-val "cit_16_7" >}}&nbsp;» (TUE, art.&nbsp;16, §&nbsp;7). **Puis** un texte final, qui peut s'écarter de ce que chaque État demandait au départ, est mis aux voix. **Enfin**, chaque État vote pour ou contre, s'abstient ou ne participe pas.

Un «&nbsp;oui&nbsp;» à cette dernière étape est compatible avec trois histoires&nbsp;: l'État a obtenu l'essentiel de ce qu'il demandait, il a contribué à un compromis sans tout obtenir, ou il s'est rallié à un texte qu'il aurait voulu autre. Le décompte ne permet pas de les départager. Il faudrait, pour cela, des sources sur la négociation elle-même, acte par acte, que le relevé des votes ne contient pas. Le vote final est une observation, non l'historique des préférences et des concessions.

**Ce que la recherche ajoute.** Le vote final permet de dire que le gouvernement français a accepté le texte soumis au Conseil&nbsp;; il ne révèle ni ce que ce gouvernement demandait au départ, ni ce qu'il a dû abandonner en chemin. Dans le relevé de cette page, l'Allemagne a voté contre {{< ue-val "de_c" >}}&nbsp;fois et la France {{< ue-val "fr_c" >}}&nbsp;fois. Sur un autre terrain, celui des réformes de la zone euro de 2010 à 2015, Degner et Leuffen trouvent pour la France et l'Allemagne des distances moyennes voisines entre positions initiales et accords obtenus, et l'étude de Lundgren et ses coauteurs les range parmi les cinq États les moins favorisés par l'issue de ces réformes. Un vote final et la distance entre une position initiale et un accord ne mesurent pas la même chose, même lorsqu'ils portent sur une même réforme. **Pour juger du succès d'un gouvernement dans une négociation, il faut comparer ce qu'il demandait avec ce qu'il a obtenu&nbsp;: compter ses refus ne suffit pas.** Le ralliement d'un gouvernement à un texte qu'il désapprouvait est documenté au Conseil&nbsp;; aucun des travaux lus ne mesure sa fréquence parmi les votes de la France.

{{< confrontation-recherche verifie="2026-12-12" publie="oui" resume="votes et négociations" >}}
**Ce que nous observons.** Les votes publics du Conseil sur des actes législatifs, du {{< ue-val "debut" >}} au {{< ue-val "fin" >}}&nbsp;: la France a voté contre {{< ue-val "fr_contre" >}} et s'est abstenue {{< ue-val "fr_abst" >}}. Ses positions de départ et ce qu'elle a obtenu ne sont pas mesurés ici.

**Ce qu'apportent les autres travaux.** De 2010 à 2021, sur 1&nbsp;154&nbsp;votes, la France a voté contre une fois et s'est abstenue deux fois&nbsp;: le taux de contestation le plus bas des vingt-huit États&nbsp;; celui de l'Allemagne est de 4,85&nbsp;% (Pourebrahimi, tableau&nbsp;3.10, dont les nombres concordent avec ceux de cette page). Sur les votes de 1998 à 2004, Hayes-Renshaw, van&nbsp;Aken et Wallace voyaient déjà deux explications possibles&nbsp;: ou bien la France obtient que ses intérêts soient pris en compte, ou bien sa culture politique la porte à «&nbsp;apparaître, au stade final de la décision, du côté de la majorité&nbsp;» (notre traduction).

**Ce qui fragilise cette lecture.** Les travaux suivants, qui contestent la première explication si on la tient pour générale. Dans la réforme de la zone euro, de 2010 à 2015, la France, l'Allemagne et l'Italie figurent parmi les cinq États pour lesquels l'issue s'écarte le plus de la position de départ (Lundgren et coauteurs)&nbsp;; sur ces réformes, la distance moyenne de la France à l'issue est voisine de celle de l'Allemagne, 43,6 contre 47 sur une échelle de 100 (Degner et Leuffen)&nbsp;; ces travaux sur les réformes de la zone euro ne valent pas deux confirmations indépendantes sur les votes législatifs, et une proximité de moyennes ne démontre aucune équivalence. Le vote final tait par ailleurs une partie des désaccords&nbsp;: sur les textes débattus en public par les ministres des finances de 2010 à 2015, parmi les gouvernements qui avaient surtout exprimé leur désaccord, 18&nbsp;% seulement ont ensuite voté contre ou se sont abstenus (Wratil et Hobolt)&nbsp;; de 2004 à 2016, au moins un État a joint une déclaration formelle à 26,89&nbsp;% des actes législatifs, et au moins un a voté contre sur 12,72&nbsp;% d'entre eux (Hagemann, Bailer et Herzog). Stéphanie Novak, qui a interrogé les délégations, décrit une «&nbsp;norme ancienne et bien implantée de ralliement des perdants&nbsp;». Le ralliement est donc documenté au Conseil.

**Ce qui reste ouvert.** Ce que la France a obtenu après 2015&nbsp;: aucune des études lues ne le mesure. Laquelle des lectures vaut pour chacun des textes du relevé, et si la France joint des déclarations à ses votes favorables.

**Références lues**

- Pourebrahimi Andouhjerdi, A., *Essays on legislative decision-making in the European Union*, thèse de doctorat, université de Leiden, 2025, hdl 1887/4175838.
- Hayes-Renshaw, F., van&nbsp;Aken, W. et Wallace, H., «&nbsp;When and Why the Council of Ministers of the EU Votes Explicitly&nbsp;», Institut universitaire européen, document de travail RSCAS 2005/25 (publié dans le *Journal of Common Market Studies*, 44(1), 2006).
- Lundgren, M., Bailer, S., Dellmuth, L., Tallberg, J. et Târlea, S., «&nbsp;Bargaining success in the reform of the Eurozone&nbsp;», *European Union Politics*, 20(1), 2019, manuscrit accepté.
- Degner, H. et Leuffen, D., «&nbsp;Franco-German cooperation and the rescuing of the Eurozone&nbsp;», *European Union Politics*, 20(1), 2019.
- Wratil, C. et Hobolt, S., «&nbsp;Public deliberations in the Council of the European Union: Introducing and validating DICEU&nbsp;», *European Union Politics*, 20(3), 2019.
- Hagemann, S., Bailer, S. et Herzog, A., «&nbsp;Signals to Their Parliaments? Governments' Use of Votes and Policy Statements in the EU Council&nbsp;», *Journal of Common Market Studies*, 57(3), 2019, manuscrit accepté.
- Novak, S., «&nbsp;L'opacité du consensus. La prise de décision au Conseil de l'Union européenne&nbsp;», *La Vie des idées*, 26&nbsp;juin 2009.
{{< /confrontation-recherche >}}

## La France transpose-t-elle les directives à temps&nbsp;? {#transposition}

<div class="figure-lecture">
<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/europe-transposition-m.svg" width="300" height="799">
    <img src="/img/europe-transposition.svg" alt="Deux courbes, part des directives du marché unique non transposées à temps, par édition du tableau d'affichage de la Commission, de {{< ue-val "tr_s_debut" >}} à {{< ue-val "tr_s_fin" >}} : France en bleu, moyenne de l'Union en gris, objectif de 1&nbsp;% en tirets. La France est sous la moyenne dans {{< ue-val "tr_s_sous" >}} des {{< ue-val "tr_s_comp" >}} éditions comparées ; son déficit va de {{< ue-val "tr_s_min" >}}&nbsp;% ({{< ue-val "tr_s_min_an" >}}) à {{< ue-val "tr_s_max" >}}&nbsp;% ({{< ue-val "tr_s_max_an" >}}) ; à la dernière édition, la France et la moyenne sont à {{< ue-val "tr_def" >}}&nbsp;%. Aucune donnée pour la France en novembre 2011." width="720" height="463" loading="lazy">
  </picture>
  <figcaption>Déficit de transposition des directives du marché unique, France et moyenne de l'Union, édition par édition (Commission européenne, tableaux d'affichage&nbsp;; série reconstituée par l'auteur).</figcaption>
</figure>
<div class="figure-lecture__texte">
<div class="resultat-phrase">

Selon le tableau d'affichage de la Commission, au {{< ue-val "tr_date" >}}, {{< ue-val "tr_def" >}}&nbsp;% des directives du marché unique arrivées à échéance n'avaient pas été notifiées comme entièrement transposées par la France, autant qu'en moyenne dans l'Union et au-dessus de l'objectif de 1&nbsp;% fixé par le Conseil européen&nbsp;; sur la série que l'auteur a reconstituée à partir de {{< ue-val "tr_s_n" >}}&nbsp;éditions, la France n'avait plus atteint ni dépassé cette moyenne depuis l'édition de {{< ue-val "tr_s_dern_egal" >}}, et elle était en dessous dans {{< ue-val "tr_s_sous" >}} des {{< ue-val "tr_s_comp" >}} éditions comparées depuis {{< ue-val "tr_s_debut" >}}.

</div>

Après le vote, la France doit appliquer les actes qui la lient, même si elle a voté contre.
</div>
</div>

Pour une directive, le traité dit&nbsp;: «&nbsp;{{< ue-val "cit_288" >}}&nbsp;» (TFUE, art.&nbsp;288)&nbsp;; chaque directive fixe la date avant laquelle la transposer. La Commission mesure chaque année, dans son tableau d'affichage du marché unique, la part des directives de ce marché qui ne sont pas transposées à temps&nbsp;: c'est le déficit de transposition.

<div class="paire">
<div>

Au {{< ue-val "tr_date" >}}, ce déficit était de {{< ue-val "tr_def" >}}&nbsp;% en France, la même valeur que la moyenne de l'Union. Cela représente {{< ue-val "tr_retard" >}}&nbsp;directives sur {{< ue-val "tr_dues" >}}&nbsp;: celles dont la Commission n'avait pas reçu la notification complète au {{< ue-val "tr_notif" >}}, pour les directives arrivées à échéance au plus tard le {{< ue-val "tr_date" >}}&nbsp;; c'est un indicateur de notification, distinct du déficit de conformité, présenté ci-dessous. Cet indicateur ne dit ni combien de directives ont connu un retard depuis résorbé, ni si leur transposition est juridiquement correcte. La Commission compte aussi les directives qu'elle tient pour mal transposées, d'après ses procédures d'infraction&nbsp;: c'est le déficit de conformité, de {{< ue-val "tr_conf" >}}&nbsp;% pour la France. La moyenne de l'Union est de {{< ue-val "tr_conf_ue" >}}&nbsp;%. Une procédure engagée n'est pas un manquement constaté par la Cour. La Commission range la France parmi les {{< ue-val "tr_double" >}}&nbsp;États qui cumulent un déficit de transposition élevé et un déficit de conformité élevé.

</div>
<div>

**La France perd son avance sur la moyenne européenne.** Entre l'édition précédente et la dernière, son déficit est passé de {{< ue-val "tr_prec" >}}&nbsp;% à {{< ue-val "tr_def" >}}&nbsp;%, celui de l'Union de {{< ue-val "tr_prec_ue" >}}&nbsp;% à {{< ue-val "tr_def_ue" >}}&nbsp;%&nbsp;; l'écart favorable à la France, de {{< ue-val "tr_ecart_prec" >}}&nbsp;{{< ue-val "tr_ecart_prec_pt" >}}, a disparu. La France rejoint donc une moyenne qui s'est elle-même dégradée de {{< ue-val "tr_hausse_pts_ue" >}}&nbsp;point, quand son propre déficit augmentait de {{< ue-val "tr_hausse_pts" >}}&nbsp;point. La même édition du tableau d'affichage cite la France parmi les États dont le déficit connaît, par rapport à l'édition précédente, une hausse que la Commission qualifie d'inquiétante («&nbsp;<span lang="en">worrying rise</span>&nbsp;»&nbsp;: «&nbsp;<span lang="en">France and Hungary ({{< ue-val "tr_hausse" >}}%)</span>&nbsp;»). Elle la compte aussi parmi ceux dont la durée moyenne de retard s'allonge le plus (+{{< ue-val "tr_mois_hausse" >}}&nbsp;mois&nbsp;: la plus forte des hausses que la Commission juge modérées&nbsp;; seule celle de la Hongrie est plus marquée).

</div>
</div>

La série longue situe ce mouvement&nbsp;: sur {{< ue-val "tr_s_comp" >}}&nbsp;éditions comparées, la France a été sous la moyenne de l'Union dans {{< ue-val "tr_s_sous" >}}, à égalité dans {{< ue-val "tr_s_egal" >}} et au-dessus dans {{< ue-val "tr_s_dessus" >}}&nbsp;; son déficit a varié de {{< ue-val "tr_s_min" >}}&nbsp;% ({{< ue-val "tr_s_min_an" >}}) à {{< ue-val "tr_s_max" >}}&nbsp;% ({{< ue-val "tr_s_max_an" >}}), et n'a dépassé l'objectif de 1&nbsp;% que dans {{< ue-val "tr_s_sup1" >}}&nbsp;éditions. **Cette série situe la France par rapport à la moyenne à chaque date&nbsp;; elle ne mesure pas une évolution à périmètre constant**&nbsp;: l'auteur l'a reconstituée à partir de {{< ue-val "tr_s_n" >}}&nbsp;éditions du tableau d'affichage, entre lesquelles ont changé le nombre de directives suivies, le rythme de publication et la composition de l'Union.

<details class="repli"><summary>Relevé des valeurs et objectif fixé</summary>

La Commission ne publie la dernière édition que dans un tableau interactif, sans fichier&nbsp;: ses valeurs ont été relevées sur une capture archivée, et les moyennes de l'Union contrôlées sur le texte de la Commission. La série de la figure a été relevée édition par édition dans les tableaux d'affichage de la Commission (documents de 2009 à 2020, pages conservées par l'archive web de l'Union pour 2021 à 2025)&nbsp;; chaque valeur a été rapprochée de celle que rappelle l'édition suivante, quand elle existe&nbsp;; la valeur de la France manque pour novembre 2011, faute d'édition retrouvée. Le Conseil européen a fixé en 2007 un objectif de déficit de transposition de 1&nbsp;%. La Commission a proposé de le ramener à 0,5&nbsp;% (Acte pour le marché unique de 2011, communication de mars 2023), mais ses tableaux d'affichage continuent de mesurer les États par rapport à l'objectif de 1&nbsp;%.

</details>

{{< ue-tableau "transposition" "Les indicateurs de transposition de la France" >}}

Un retard peut ouvrir une procédure en manquement&nbsp;: la Commission, après avoir mis l'État en mesure de présenter ses observations, émet un avis motivé, puis, si l'État ne s'y conforme pas dans le délai fixé, peut saisir la Cour de justice (TFUE, art.&nbsp;258)&nbsp;; un autre État peut aussi la saisir, après en avoir saisi la Commission (art.&nbsp;259). Lorsque l'État n'a pas communiqué ses mesures de transposition d'une directive adoptée selon une procédure législative, la Cour peut, dès qu'elle constate le manquement, lui infliger une somme forfaitaire ou une astreinte, dans la limite du montant indiqué par la Commission (art.&nbsp;260, §&nbsp;3).

## Avant d'évaluer une promesse européenne, que faut-il vérifier&nbsp;? {#avant-d-evaluer}

Une promesse de campagne qui touche à l'Europe s'examine en six questions, dans cet ordre.

1. **La matière a-t-elle été attribuée à l'Union&nbsp;?** Sinon, ou si l'Union n'y fait qu'appuyer, coordonner ou compléter l'action des États, la France décide seule, dans le respect des règles communes&nbsp;; si la compétence est partagée, la marge dépend de ce que l'Union a déjà adopté.
2. **La promesse suppose-t-elle de passer outre une obligation européenne&nbsp;?** Si oui, par quel mécanisme juridique la France entend-elle la modifier ou cesser d'y être soumise&nbsp;? Une loi nationale contraire ne suffit pas ([voir plus haut](#primaute)).
3. **Qui doit proposer&nbsp;?** En règle générale, la Commission&nbsp;: la France peut demander une proposition, par le Conseil ou avec d'autres États, mais non la déposer seule.
4. **Quelle règle de vote la base juridique fixe-t-elle&nbsp;?** À la majorité qualifiée, la France peut être mise en minorité&nbsp;; à l'unanimité, son vote contre suffit à bloquer, son abstention non.
5. **Que devra faire la France après l'adoption&nbsp;?** Appliquer un règlement, transposer une directive avant la date fixée, sous le contrôle de la Commission et de la Cour.
6. **Que montrera le vote final&nbsp;?** La position de la France au dernier moment, non ce qu'elle a obtenu en chemin.

<div class="retenir">

<p class="retenir__surtitre">Synthèse</p>

## Ce qu'il faut retenir {#retenir}

Dire «&nbsp;je changerai la règle européenne&nbsp;» laisse une question en suspens&nbsp;: qui devra dire oui&nbsp;? Dans les matières que les traités n'ont pas confiées à l'Union, et dans celles où l'Union ne fait qu'appuyer l'action des États, comme l'éducation, la France décide seule, dans le respect du droit de l'Union. Ailleurs, la Commission propose en règle générale&nbsp;; le Conseil, où la France siège avec les autres gouvernements, statue et, dans la procédure législative ordinaire, adopte le texte avec le Parlement européen. Dans les votes législatifs publics du Conseil, du {{< ue-val "debut" >}} au {{< ue-val "fin" >}}, la France a voté contre {{< ue-val "fr_contre" >}}, s'est abstenue {{< ue-val "fr_abst" >}} et a voté pour dans tous les autres cas&nbsp;: ses gouvernements ont approuvé presque tous les textes, et ce qu'ils ont obtenu se lit dans la négociation, non dans le vote. À celui qui promet de bloquer un texte européen, demandons si le refus de la France suffit et, dans le cas contraire, sur quels alliés il compte. À celui qui promet de le remplacer, demandons qui proposera le nouveau texte et quelle majorité l'adoptera. À celui qui promet de passer outre une règle européenne, demandons par quelle voie la France la modifiera ou cessera d'y être soumise&nbsp;: une loi contraire ne suffit pas. **Empêcher une décision et en faire adopter une autre sont deux promesses distinctes.**

</div>

{{< appel-livre slug="un-president-peut-il-tenir-ses-promesses" sur="Changer les règles européennes" avis="non" >}}
Cette page trace la frontière entre ce que la France décide seule, ce qu'elle décide avec les autres États et ce qu'elle peut empêcher. Le livre suit deux préférences françaises jusqu'à la règle européenne, l'une adoptée, l'autre bloquée, et confronte les promesses de «&nbsp;changer l'Europe&nbsp;» à ce que le traité permet. Il ne donne aucun conseil de vote.
{{< /appel-livre >}}

## Ce que cette page ne dit pas {#limites}

- **Si l'Union décide trop ou trop peu, et si la France y pèse beaucoup ou peu**&nbsp;: aucun des indicateurs présentés ne permet d'en juger.
- **L'influence de chaque État**&nbsp;: la page ne rapporte pas les votes contre et les abstentions au nombre de votes auxquels chaque État pouvait prendre part&nbsp;; une telle normalisation demanderait de construire ces dénominateurs, et ne dirait toujours rien de l'influence.
- **Les coalitions**&nbsp;: le calcul de la minorité de blocage dit ce qu'exige la règle, non quelles coalitions se forment.
- **Les autres décisions de l'Union**&nbsp;: la page ne compte ni les actes de la Commission, ni les décisions de la Banque centrale européenne, ni les arrêts de la Cour de justice, ni les votes du Conseil sur des actes non législatifs, comme ceux qui portent sur la signature d'un accord commercial. Ainsi, les décisions de janvier&nbsp;2026 sur la signature de l'accord entre l'Union et le Mercosur, adoptées par procédure écrite, sont hors du relevé, quel qu'ait été le vote de chaque État.
- **La jurisprudence**&nbsp;: la page ne dépouille pas de manière exhaustive la jurisprudence de la Cour qui interprète les traités&nbsp;; la primauté et ses limites font l'objet d'un examen ciblé, à partir des arrêts fondateurs et de cinq affaires jugées de 2020 à 2025.
- **Les dates**&nbsp;: les votes sont arrêtés au {{< ue-val "fin" >}} et la transposition au {{< ue-val "tr_date" >}}&nbsp;; la population est celle que le Conseil retient pour {{< ue-val "pop_annee" >}}.

## Questions fréquentes {#questions-frequentes}

{{< faq-visible colonnes="2" >}}

## Sources {#sources}

<div class="paire">
<div>

**Traité sur l'Union européenne**, version consolidée, Journal officiel de l'Union européenne C&nbsp;202 du 7&nbsp;juin 2016 (EUR-Lex), art.&nbsp;4, 5, 15, 16, 17, 19, 48 et 50&nbsp;; déclaration n°&nbsp;17 relative à la primauté, annexée à l'acte final de la conférence intergouvernementale qui a adopté le traité de Lisbonne, avec l'avis du Service juridique du Conseil du 22&nbsp;juin 2007.

</div>
<div>

**Traité sur le fonctionnement de l'Union européenne**, même Journal officiel, art.&nbsp;2 à 6, 18, 76, 238, 241, 258 à 260, 263, 267, 288, 293 et 294, ensemble du traité pour les bases juridiques&nbsp;; protocole n°&nbsp;36 sur les dispositions transitoires.

</div>
</div>

**Primauté et Constitution.** Cour de justice de l'Union européenne, arrêts du 15&nbsp;juillet 1964, *Costa contre E.N.E.L.*, affaire 6/64&nbsp;; du 17&nbsp;décembre 1970, *Internationale Handelsgesellschaft*, affaire 11/70&nbsp;; du 24&nbsp;juin 2019, *Popławski*, affaire C-573/17, points 58 à 68&nbsp;; du 6&nbsp;octobre 2020, *La Quadrature du Net e.a.*, affaires jointes C-511/18, C-512/18 et C-520/18, point&nbsp;99 et dispositif&nbsp;; du 18&nbsp;décembre 2025, *Commission contre Pologne*, affaire C-448/23, points 229 et 230, et dispositif (EUR-Lex). Constitution du 4&nbsp;octobre 1958, art.&nbsp;54, 55 et 88-1. Conseil constitutionnel, décisions n°&nbsp;92-308 DC du 9&nbsp;avril 1992, n°&nbsp;97-394 DC du 31&nbsp;décembre 1997, n°&nbsp;2004-505 DC du 19&nbsp;novembre 2004, n°&nbsp;2006-540 DC du 27&nbsp;juillet 2006, n°&nbsp;2007-560 DC du 20&nbsp;décembre 2007 et n°&nbsp;2021-940 QPC du 15&nbsp;octobre 2021. Conseil d'État, Assemblée, 20&nbsp;octobre 1989, *Nicolo*, n°&nbsp;108243&nbsp;; 30&nbsp;octobre 1998, *Sarran et autres*, n°&nbsp;200286&nbsp;; 21&nbsp;avril 2021, *French Data Network et autres*, n°&nbsp;393099&nbsp;; 17&nbsp;décembre 2021, n°&nbsp;437125. Cour de cassation, chambre mixte, 24&nbsp;mai 1975, *Société des cafés Jacques Vabre*, n°&nbsp;73-13.556&nbsp;; Assemblée plénière, 2&nbsp;juin 2000, *Fraisse*, n°&nbsp;99-60.274. Commission européenne, paquet d'infractions du 2&nbsp;décembre 2021 (clôture de la procédure engagée contre l'Allemagne). Cour constitutionnelle fédérale d'Allemagne, arrêt du 5&nbsp;mai 2020, 2 BvR 859/15 et autres. Tribunal constitutionnel de Pologne, arrêt du 7&nbsp;octobre 2021, K&nbsp;3/21.

<div class="paire">
<div>

**Conseil de l'Union européenne**, recherche des résultats de vote sur les actes législatifs (relevé du {{< ue-val "releve" >}})&nbsp;; notes «&nbsp;résultat de vote&nbsp;» du registre public des documents, liées aux cinq actes du tableau&nbsp;; récapitulatif mensuel des actes du Conseil, mai 2021 (ST&nbsp;8962/21, 28&nbsp;juin 2021)&nbsp;; Secrétariat général du Conseil, *Guide to the ordinary legislative procedure*, 2010, annexe&nbsp;III (doi 10.2860/74684).

</div>
<div>

**Conseil de l'Union européenne**, décision (UE, Euratom) 2025/2427 du 17&nbsp;novembre 2025 modifiant son règlement intérieur, annexe&nbsp;III (population de chaque État membre pour la majorité qualifiée, applicable en 2026), Journal officiel de l'Union européenne, série&nbsp;L, 27&nbsp;novembre 2025 (EUR-Lex, CELEX 32025D2427).

</div>
</div>

<div class="paire">
<div>

**Journal officiel de l'Union européenne** (EUR-Lex), les cinq actes du tableau, liés ligne par ligne.

</div>
<div>

**Ondarza, Nicolai von et Bochtler, Paul**, *Public Voting Data of the Council of the EU*, version 2.0.0, SWP, 2023, doi [10.7802/2560](https://doi.org/10.7802/2560), licence CC BY 4.0.

</div>
</div>

**Commission européenne**, tableau d'affichage du marché unique et de la compétitivité, transposition, édition arrêtée au {{< ue-val "tr_date" >}}.

Les chiffres, les contrôles et les figures sont produits par un script unique. Il relit les traités archivés, où il retrouve chaque citation mot pour mot, puis le jeu SWP et les pièces archivées des cinq actes. Les comptes de votes par État, relevés dans le navigateur, et le décompte de chaque acte, lu dans l'annexe de la note du Conseil, sont transcrits dans le script, qui s'arrête si le recalcul depuis le jeu SWP les contredit sur la période commune, hors des écarts expliqués dans le fichier de données&nbsp;; les votes postérieurs à mars 2023 n'ont pas de second jeu. Pour les deux votes contre du jeu SWP que le compte écarte, le script relit le récapitulatif archivé des actes du Conseil de mai 2021 et vérifie qu'entre les deux votes qui les encadrent dans la recherche du Conseil (votes transcrits dans le script), le jeu SWP ne contient aucune autre entrée. La population de chaque État est lue par le script dans la décision archivée du Conseil, et le script s'arrête si les parts qu'il en calcule ne redonnent pas, à l'arrondi près, celles que publie la décision&nbsp;; le calcul de la minorité de blocage est de l'auteur. Les indicateurs de transposition sont transcrits d'une capture, et leurs moyennes de l'Union contrôlées sur le texte de la Commission. **Télécharger les données** (licence CC BY 4.0)&nbsp;: [CSV](/promesses_europe.csv), en format long&nbsp;; [JSON](/promesses_europe.json), avec les bases juridiques, les écarts expliqués, les cinq actes et le compte rendu des contrôles. Ce jeu est aussi archivé sur Zenodo, avec les six autres jeux de la même série et leur note de méthode, sous un identifiant permanent&nbsp;: [doi:10.5281/zenodo.23212664](https://doi.org/10.5281/zenodo.23212664), identifiant commun à toutes les versions, qui mène à la plus récente, celle du 12&nbsp;octobre 2026&nbsp;; les corrections apportées depuis n'y figurent pas encore.

{{< reutiliser figures="figures_europe" jeu="promesses_europe" sources="TUE et TFUE, Conseil de l'UE, Journal officiel, SWP / GESIS et Commission" donnees="Les votes contre, abstentions et non-participations de chaque État membre au Conseil, les cinq actes où la France n'a pas voté pour, avec leur décompte et leurs références, les bases juridiques du TFUE par règle de décision et les indicateurs de transposition de la France ; le même contenu existe en CSV, en format long, lisible dans un tableur." >}}
Dans les matières que les traités n'ont pas confiées à l'Union, et dans celles où l'Union ne fait qu'appuyer l'action des États, comme l'éducation, la France décide seule, en respectant les règles communes. Ailleurs, la Commission propose en règle générale, et le Conseil vote le plus souvent à la majorité qualifiée, parfois à l'unanimité&nbsp;; à la majorité qualifiée, la France ne bloque un texte qu'avec au moins trois autres États. Dans les votes publics du Conseil sur des actes législatifs, du {{< ue-val "debut" >}} au {{< ue-val "fin" >}}, la France a voté contre {{< ue-val "fr_contre" >}}, et les {{< ue-val "fr_c_l" >}} textes ont été adoptés&nbsp;; elle s'est abstenue {{< ue-val "fr_abst" >}} et a voté pour dans tous les autres cas&nbsp;: ces votes ne disent pas ce qu'elle a obtenu ou cédé dans la négociation.
{{< /reutiliser >}}
