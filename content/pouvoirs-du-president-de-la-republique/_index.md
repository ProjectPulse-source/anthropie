---
title: "Que peut décider le président de la République seul ?"
description: "Ce que la Constitution permet au président de faire sans contreseing, à quelles conditions, et qui d'autre intervient : les {pv.n_renvois} dispositions visées par l'article 19, lues acte par acte, chaque élément appuyé sur une citation exacte. Données ouvertes."
chapo: "Le président nomme le Premier ministre. Peut-il le révoquer ? En droit, non : la Constitution de 1958 prévoit qu'il ne met fin à ses fonctions que sur la présentation, par le Premier ministre, de la démission du Gouvernement. En règle générale, un acte du président porte aussi la signature du Premier ministre et, le cas échéant, des ministres responsables : c'est le contreseing. L'article 19 en dispense les actes prévus par {pv.n_renvois} dispositions. Sur les {pv.n_actes} actes que la page distingue dans ces dispositions, {pv.n_encadres_acte} font intervenir quelqu'un d'autre, avant ou après le président, dans le texte même de leur disposition ; {pv.n_seuls_acte} seulement ne le font pas : {pv.seuls_acte_liste}. Ses pouvoirs les plus visibles (armées, grâce, traités, nominations aux emplois civils et militaires) ne sont pas dans la liste de l'article 19 : ils sont contresignés."
date: 2026-09-30
lastmod: 2026-12-13
journal:  # révisions qui changent la lecture de la page (partials/page-date-visible.html affiche la plus récente)
  - {date: 2026-12-13, texte: "Seconde reprise : textes relus sur Légifrance le 12 décembre 2026 ; la réponse au premier écran (les actes qui ne font intervenir personne d'autre dans leur disposition) ; ce que la Constitution exige d'un Gouvernement sans majorité, avec les motions de censure par législature depuis 2012 ; la promulgation contresignée ; une confrontation à la recherche ; précisions après relecture des sources. Le même jour, après publication : une citation de Pierre Avril rendue à sa thèse (la formule citée décrivait la lecture qu'il réfute) ; la question du départ du Premier ministre sans condition de majorité ; la procédure de l'article 13 pour les nominations au Conseil constitutionnel, selon l'autorité qui nomme."}
  - {date: 2026-11-29, texte: "Méthode : la lecture case par case est faite par un modèle de langage sous la responsabilité de l'auteur, et non par une « équipe de rédaction » ; faute de relecture par un juriste, le classement garde un statut exploratoire ; ce que les contre-analyses ont fait compléter est dit (limites des articles 54, 56 et 61, critère du compte par acte)."}
  - {date: 2026-11-18, texte: "Corrections après relecture des sources : la page cite trois décisions du Conseil d'État, et non deux ; elle ajoute que la déclaration de guerre est autorisée par le Parlement (article 35) ; l'avis conforme du Conseil supérieur de la magistrature lie le président ; la figure de l'article 19 porte la date de sa lecture."}
donnees: [pouvoirs_president_donnees]
textes_lus: pouvoirs_president  # dates de lecture sur Légifrance (lu_le) affichées sous le chapô : partials/page-date-visible.html
og_title: "Que peut décider le président de la République seul ? — le texte, citation par citation — S. Lalut"
og_image: "images/og-pouvoirs-president.jpg"
og_image_alt: "Carte de partage : « Décider seul : ce que dit le texte » — un tableau de douze lignes, une par acte que la page distingue dans les huit dispositions visées par l’article 19 de la Constitution, qui dispense ces actes de contreseing, et de quatre colonnes : exigé avant l’acte, autre acteur pour la suite, pouvoir de même nature détenu par d’autres, autre encadrement écrit ; case pleine quand l’article énonce l’élément, cité mot pour mot."
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html)
  jeu: "pouvoirs_president_donnees"
  nom: "Les actes du président de la République dispensés de contreseing : inventaire de l'article 19, acte par acte, en citations"
  description: "Pour chacun des actes que la page distingue dans les huit dispositions que l'article 19 de la Constitution dispense de contreseing (art. 8 al. 1, 11, 12, 16, 18, 54, 56, 61) : l'acte, ce que le texte exige avant lui (proposition, consultation ou acte d'un autre acteur), l'autre acteur appelé à intervenir pour la suite, les autres autorités disposant d'un pouvoir de même nature et l'autre encadrement écrit, chacun appuyé sur une citation exacte de l'article, vérifiée contre le texte en vigueur lu sur Légifrance, avec sa temporalité, son caractère facultatif et la justification de son classement ; et les articles qui répartissent le pouvoir législatif et le pouvoir réglementaire (art. 13, 19, 21, 34, 37, 38, 47, 49)."
  couverture_temporelle: "2026"
  couverture_spatiale: "France"
  variables:
    - {nom: "Attribut de l'acte (acte, condition, autre acteur, partage, limite)", unite: "présent ou absent dans le texte de l'article"}
    - {nom: "Citation exacte de l'article", unite: "texte"}
    - {nom: "Temporalité, caractère facultatif et justification du classement", unite: "texte"}
  sources:
    - "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356/"
  mots: ["président de la République", "contreseing", "article 19", "Constitution de 1958", "pouvoirs du président", "domaine de la loi"]
  fichiers: ["pouvoirs_president_donnees.csv", "pouvoirs_president_donnees.json"]
  doi: "10.5281/zenodo.23212664"
  apropos: "promesses électorales et institutions politiques françaises"
faq:
  - question: "Que peut décider le président de la République seul ?"
    answer: "La Constitution ne parle pas de décider seul. L'article 19 dispense de contreseing (celui du Premier ministre et, le cas échéant, des ministres responsables) les actes prévus par {pv.n_renvois} dispositions : nommer le Premier ministre et mettre fin à ses fonctions, soumettre un texte au référendum, dissoudre l'Assemblée nationale, exercer les pouvoirs exceptionnels, s'adresser au Parlement, saisir le Conseil constitutionnel d'un traité, lui déférer une loi, nommer au Conseil constitutionnel. Sur les {pv.n_actes} actes qu'elles contiennent selon le découpage de l'auteur, {pv.n_encadres_acte} font intervenir, dans leur propre article, un autre acteur avant ou après le président, par exemple par une proposition pour le référendum, par une consultation puis des élections pour la dissolution. Intervenir ne veut pas toujours dire empêcher. Les autres actes du président sont contresignés."
  - question: "Le président peut-il renvoyer le Premier ministre ?"
    answer: "Non, pas en droit. L'article 8 décrit une seule voie : le président met fin aux fonctions du Premier ministre « sur la présentation par celui-ci de la démission du Gouvernement ». Le président peut demander au Premier ministre de partir, mais cette demande ne met pas fin aux fonctions du Premier ministre : il faut encore que celui-ci présente la démission du Gouvernement. L'article 50 décrit le cas où cette démission devient obligatoire : lorsque l'Assemblée nationale adopte une motion de censure ou désapprouve le programme ou une déclaration de politique générale du Gouvernement. Cette obligation naît d'un vote de l'Assemblée ; le texte n'en donne pas le déclenchement au président."
  - question: "Qui fixe les impôts : le président, le Gouvernement ou le Parlement ?"
    answer: "L'article 34 réserve à la loi « l'assiette, le taux et les modalités de recouvrement des impositions de toutes natures ». Une promesse fiscale relève donc de la loi, mais pas toujours d'un vote sur le texte : sur un projet de loi de finances, le Premier ministre peut, après délibération du Conseil des ministres, engager la responsabilité du Gouvernement, et le projet est considéré comme adopté si aucune motion de censure n'est votée (article 49, alinéa 3). Et si le Parlement ne s'est pas prononcé dans le délai que fixe l'article 47, les dispositions du projet peuvent être mises en vigueur par ordonnance. Enfin, si la loi de finances n'est pas promulguée avant le début de l'année, c'est encore une loi votée, la loi spéciale, qui autorise la perception des impôts : ce fut le cas en décembre 2024 et en décembre 2025. Dans aucun de ces cas la signature du président ne suffit."
  - question: "Le Gouvernement nommé par le président peut-il se maintenir sans majorité à l'Assemblée ?"
    answer: "Oui, tant qu'aucune majorité absolue ne vote sa censure et qu'il n'est pas désapprouvé par l'Assemblée après avoir engagé sa responsabilité sur son programme ou sur une déclaration de politique générale : une motion de censure n'est adoptée qu'à la majorité des membres de l'Assemblée nationale (article 49). Sous la XVIe législature (2022-2024), aucune des {pv.cens16_n} motions mises aux voix ne l'a été. Sous la XVIIe, au {pv.cens_releve}, une motion a été adoptée, le {pv.cens17_adopt_date}, et une déclaration de politique générale a été désapprouvée, le {pv.dpg_ko_date} : chaque fois, l'article 50 obligeait le Premier ministre à remettre la démission du Gouvernement."
ressource:  # index /ressources/ (layouts/ressources/list.html)
  accueil: 3  # ordre sur l'accueil (maquette du 04/11/2026, arbitrage PRO-20261104-181823)
  type: ["juridique-institutionnel"]  # protocole de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/pouvoirs-du-president-de-la-republique.md"  # fiche de conception (règle 12 du site)
  refonte: "2026-12-13"
  bloc: "promesses"
  livres: ["un-president-peut-il-tenir-ses-promesses"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 10
  nature: "Le texte de la Constitution, citation par citation ; données ouvertes"
onglet:  # barre du dossier de son bloc (partials/barre-bloc.html, posée par le gabarit)
  long: "Que peut décider le président seul ?"
  court: "Décider"
  role: "signatures et conditions"
---

<div class="carte-point carte-point--lecture">

<p class="carte-point__titre">Quand un autre acteur intervient, peut-il empêcher l'acte du président&nbsp;?</p>

Le compte de la page s'en tient à la lettre de chaque disposition, non à la pratique. **Intervenir ne veut pas toujours dire empêcher**&nbsp;: avant de dissoudre, le président doit consulter le Premier ministre et les présidents des deux assemblées, sans avoir à obtenir leur accord. À l'inverse, il ne peut soumettre un projet de loi au référendum sans une proposition du Gouvernement ou des deux assemblées, et les commissions parlementaires peuvent s'opposer à ses nominations de membres du Conseil constitutionnel. Ce qu'il fait de ses pouvoirs dépend enfin de la majorité à l'Assemblée nationale, que le texte ne lui donne pas.

<div class="carte-point__acces">

Accès directs&nbsp;: [les actes sans contreseing](#sans-contreseing) · [les pouvoirs contresignés](#pouvoirs-contresignes) · [le rôle de la majorité](#politique-de-la-nation) · [évaluer une promesse](#avant-d-evaluer)

</div>

</div>

{{< reutiliser-ancre >}}

«&nbsp;{{< pv-val "cit8a" >}} {{< pv-val "cit8b" >}}&nbsp;» (article&nbsp;8). La nomination tient à la seule signature du président&nbsp;; la fin des fonctions suppose un acte du Premier ministre, la démission qu'il présente.

Pour confronter l'image d'un président qui décide seul à ce que dit le texte, la page part de la liste, établie par la Constitution, des actes que le président signe **sans contreseing**, c'est-à-dire sans la signature du Premier ministre ou d'un ministre à côté de la sienne. Elle les lit un par un, et ne note un élément que s'il est écrit, mot pour mot, dans l'article qui prévoit l'acte.

*Statut&nbsp;: lecture documentaire de la Constitution, sans certification juridique. Chaque citation est vérifiée mot pour mot&nbsp;; son classement est une lecture, justifiée case par case [plus bas](#methode).*

<div class="figure-lecture">
{{< figure-svg fichier="pouvoirs-article19" alt="Tableau de douze lignes regroupées par article, une par acte que la page distingue dans les huit dispositions visées par l’article 19, qui dispense ces actes de contreseing, et de quatre colonnes : exigé avant l’acte (proposition, consultation ou acte d’un autre acteur), autre acteur pour la suite, pouvoir de même nature détenu par d’autres, autre encadrement écrit. Trois actes seulement n’ont ni élément exigé avant l’acte ni autre acteur pour la suite : nommer le Premier ministre, adresser un message au Parlement et désigner le président du Conseil constitutionnel ; les neuf autres font intervenir quelqu’un d’autre. Les cases pleines sont énumérées, citation par citation, dans la section sur la méthode." >}}Le tableau&nbsp;: des lignes, une par acte, regroupées par disposition visée à l'article&nbsp;19&nbsp;; une colonne par élément. Case pleine&nbsp;: l'article lui-même énonce l'élément, cité mot pour mot&nbsp;; case vide&nbsp;: cet article ne le contient pas, ce qui ne dit rien des autres articles ni de la pratique. Autre acteur pour la suite&nbsp;: institution, autorité ou corps électoral auquel l'article attribue une intervention distincte, postérieure à l'acte présidentiel, y compris facultative&nbsp;; les simples modalités matérielles d'exécution de l'acte ne sont pas comptées.{{< /figure-svg >}}
<div class="figure-lecture__texte">
<div class="resultat-phrase">

Dans les {{< pv-val "n_renvois" >}} dispositions dont l'article&nbsp;19 de la Constitution dispense les actes de contreseing, l'auteur distingue {{< pv-val "n_actes" >}} actes&nbsp;: {{< pv-val "n_encadres_acte" >}} font intervenir quelqu'un d'autre, avant ou après le président, dans le texte même de leur article.

**Ce compte s'en tient au texte de chaque article, pas à la pratique ni au reste de la Constitution.**

Intervenir ne veut pas toujours dire empêcher&nbsp;: avant de dissoudre, le président doit consulter le Premier ministre et les présidents des deux assemblées, sans avoir à obtenir leur accord. Restent {{< pv-val "n_seuls_acte" >}} actes&nbsp;: {{< pv-val "seuls_acte_liste" >}}. Pour eux, l'article ne prévoit ni proposition, consultation ou acte d'un autre acteur avant, ni intervention d'un autre acteur ensuite. Ces {{< pv-val "n_actes" >}}&nbsp;actes résultent du découpage, retenu par cette page, des dispositions que cite l'article&nbsp;19&nbsp;; leur compte ne mesure ni les pouvoirs propres du président ni son autonomie politique.

</div>
</div>
</div>

{{< fig-actions id="article19" >}}

## Que signifie «&nbsp;décider seul&nbsp;» pour un président&nbsp;? {#decider-seul}

L'article&nbsp;19 pose la règle&nbsp;: «&nbsp;{{< pv-val "cit19" >}}&nbsp;» Les exceptions sont donc les actes qu'aucun ministre n'a à signer. C'est, dans le texte, ce qui se rapproche le plus de «&nbsp;décider seul&nbsp;», sans se confondre avec lui.

**Sans contreseing ne veut pas dire sans condition.** Le texte peut exiger, avant l'acte, une proposition (pour le référendum), une consultation (pour la dissolution) ou l'acte d'un autre acteur (la démission que présente le Premier ministre). Il peut faire intervenir ensuite les électeurs, le Parlement ou le Conseil constitutionnel, parfois à titre seulement facultatif&nbsp;: une déclaration devant le Congrès, les deux assemblées réunies, peut être suivie d'un débat, sans vote. Il peut aussi reconnaître à d'autres autorités un pouvoir de même nature. Le texte peut enfin limiter l'acte dans le temps, dans son objet ou dans son effet. Ce sont les quatre colonnes du tableau ci-dessus&nbsp;; un même acte peut en remplir plusieurs.

<div class="paire">
<div>

**Trois niveaux de lecture.** Le tableau et les comptes ne portent que sur le texte de l'article visé par l'article&nbsp;19. Les fiches ci-dessous ajoutent ce que disent d'autres articles, des lois organiques (prévues par la Constitution pour en préciser certaines règles) et trois décisions du Conseil d'État. La section sur la politique de la Nation traite enfin de la pratique. Ces deux derniers niveaux changent la portée d'un acte, jamais le contenu d'une case.

</div>
<div>

Un exemple. Pour nommer le Premier ministre, l'article&nbsp;8 ne fait intervenir personne d'autre. Mais le Gouvernement nommé relève de l'article&nbsp;20&nbsp;: «&nbsp;{{< pv-val "cit20b" >}}&nbsp;». Si l'Assemblée nationale le censure, le Premier ministre doit remettre la démission du Gouvernement (article&nbsp;50).

</div>
</div>

## Quels actes le président signe-t-il sans contreseing&nbsp;? {#sans-contreseing}

Une fiche par disposition, soit {{< pv-val "n_renvois" >}}&nbsp;: la réponse courte d'abord, puis, en dépliant, le détail citation par citation (ce que le texte exige avant l'acte, qui intervient ensuite, ce que l'acte produit, ce que d'autres textes ajoutent). Elles se lisent à la lumière de l'article&nbsp;5, qui charge le président de veiller au respect de la Constitution et d'assurer, «&nbsp;{{< pv-val "cit5" >}}&nbsp;».

{{< pouvoirs-president vue="sans_contreseing" >}}

## Quels pouvoirs lui prête-t-on en propre alors qu'ils sont contresignés&nbsp;? {#pouvoirs-contresignes}

Chef des armées, droit de grâce, traités, décrets délibérés en Conseil des ministres, nominations aux emplois civils et militaires&nbsp;: ce sont les attributions les plus visibles de la fonction, et aucune ne figure dans la liste de l'article&nbsp;19. Lorsqu'elles donnent lieu à un acte du président, cet acte est soumis au contreseing que prévoit cet article. Certaines font en outre intervenir le Parlement ou une autre institution&nbsp;: une partie des traités ne peut être ratifiée qu'en vertu d'une loi, et certaines nominations passent par un avis des commissions parlementaires ou par le Conseil supérieur de la magistrature.

{{< pouvoirs-president vue="contresigne" >}}

## Qui fixe les règles que le citoyen ressent&nbsp;? {#qui-fixe-les-regles}

**Signer ne suffit pas à gouverner.** Une baisse d'impôt, une réforme, une règle nouvelle&nbsp;: par quelles autres signatures que la sienne une promesse du président doit-elle passer&nbsp;? Le texte range les règles en deux catégories. **La loi**, adoptée par le Parlement ou par référendum (article&nbsp;11), couvre les matières de l'article&nbsp;34, dont l'impôt. **Le règlement** couvre le reste&nbsp;: «&nbsp;{{< pv-val "cit37" >}}&nbsp;» (article&nbsp;37). Le Premier ministre exerce le pouvoir réglementaire (article&nbsp;21). Exception&nbsp;: les décrets délibérés en Conseil des ministres, que le président signe (article&nbsp;13) et qui sont contresignés (article&nbsp;19). Enfin, avec l'autorisation du Parlement, le Gouvernement peut prendre par ordonnances des mesures qui relèvent de la loi (article&nbsp;38).

{{< pouvoirs-president vue="regles" >}}

Une promesse qui porte sur un impôt passe donc par le Parlement, mais pas toujours par un vote sur le texte. Sur un projet de loi de finances, le Premier ministre peut, après délibération du Conseil des ministres, que le chef de l'État préside (article&nbsp;9), engager la responsabilité du Gouvernement (article&nbsp;49, alinéa&nbsp;3). Dans ce cas, «&nbsp;{{< pv-val "cit49" >}}&nbsp;», sauf si une motion de censure est votée. La même procédure vaut pour les projets de loi de financement de la sécurité sociale et, une fois par session, pour un autre texte. Et si le Parlement ne s'est pas prononcé dans le délai que fixe l'article&nbsp;47, les dispositions du projet peuvent être mises en vigueur par ordonnance. Ces procédures sont détaillées dans la page «&nbsp;[Qui peut faire adopter une loi&nbsp;?](/qui-peut-faire-adopter-une-loi/)&nbsp;». Une promesse qui passe par un décret fait, elle aussi, intervenir d'autres signatures que celle du président&nbsp;: celle du Premier ministre, ou le contreseing si le décret est délibéré en Conseil des ministres.

## Qui détermine la politique de la Nation&nbsp;? {#politique-de-la-nation}

**Pourquoi, alors, l'Élysée semble-t-il tout décider&nbsp;?** La réponse ne tient pas à la liste de l'article&nbsp;19&nbsp;; elle part de l'article&nbsp;20&nbsp;: «&nbsp;{{< pv-val "cit20" >}}&nbsp;» Il dispose de l'administration et de la force armée, et il répond devant le Parlement.

**Plus précisément, le Gouvernement répond devant l'Assemblée nationale.** Une motion de censure ne peut être adoptée qu'à la majorité des membres de l'Assemblée nationale (article&nbsp;49)&nbsp;; si elle l'est, «&nbsp;{{< pv-val "cit50" >}}&nbsp;» (article&nbsp;50). Le Gouvernement ne peut donc se maintenir ni contre une majorité absolue de députés qui vote sa censure, ni lorsque l'Assemblée désapprouve son programme ou une déclaration de politique générale (article&nbsp;50). Le Premier ministre peut aussi présenter sa démission sans avoir été censuré (article&nbsp;8).

<div class="paire">
<div>

**Quand la majorité de l'Assemblée soutient le président**, le Gouvernement qu'il a nommé conduit la politique sur laquelle le président a été élu&nbsp;: c'est une explication plausible, non démontrée ici, de l'image d'un président qui décide de tout. Ce lien relève de l'exercice politique, que le texte ne décrit pas. Lorsqu'un Premier ministre part à la demande du président, ce qui relève de la même pratique, ses fonctions ne prennent fin, en droit, que sur la démission qu'il présente (article&nbsp;8). Le texte ne rend cette démission obligatoire qu'après un vote de l'Assemblée (article&nbsp;50).

</div>
<div>

**Quand la majorité de l'Assemblée est opposée au président**, c'est-à-dire en cohabitation, le même texte donne une autre présidence&nbsp;: le Gouvernement, responsable devant cette majorité, détermine et conduit la politique de la Nation, et le président garde les actes dispensés de contreseing, avec leurs conditions. La dissolution lui permet de redemander une majorité aux électeurs&nbsp;; ce sont eux qui la donnent.

</div>
</div>

**Ne pas être renversé n'est pas avoir une majorité.** Le texte n'exige pas que le Gouvernement dispose d'une majorité qui le soutienne&nbsp;: il tombe si une majorité absolue vote sa censure, ou si, ayant engagé sa responsabilité sur son programme ou sur une déclaration de politique générale, il est désapprouvé par l'Assemblée nationale (articles&nbsp;49 et 50). Le registre des scrutins de l'Assemblée nationale montre comment cette règle a joué. Sous les XIVe et XVe législatures (2012-2022), la plus forte motion de censure a réuni {{< pv-val "cens1415_max" >}}&nbsp;voix, pour {{< pv-val "cens1415_max_req" >}} requises. Sous la XVIe (2022-2024), {{< pv-val "cens16_n" >}}&nbsp;motions ont été mises aux voix et aucune n'a été adoptée, la plus forte à {{< pv-val "cens16_max" >}}&nbsp;voix pour {{< pv-val "cens16_max_req" >}} requises ({{< pv-val "cens16_max_date" >}}). Sous la XVIIe, au {{< pv-val "cens_releve" >}}, une motion a été adoptée le {{< pv-val "cens17_adopt_date" >}}, par {{< pv-val "cens17_adopt_voix" >}}&nbsp;voix pour {{< pv-val "cens17_adopt_req" >}} requises, et une déclaration de politique générale a été désapprouvée le {{< pv-val "dpg_ko_date" >}}, par {{< pv-val "dpg_ko_contre" >}}&nbsp;voix contre {{< pv-val "dpg_ko_pour" >}}&nbsp;: chaque fois, l'article&nbsp;50 obligeait le Premier ministre à remettre la démission du Gouvernement. Les {{< pv-val "cens17_rejet" >}} autres motions sont restées sous la majorité requise, la plus forte à {{< pv-val "cens17_max" >}}&nbsp;voix pour {{< pv-val "cens17_max_req" >}} ({{< pv-val "cens17_max_date" >}}).

| Législature | Motions de censure mises aux voix | Adoptées | La plus forte des motions rejetées | Déclarations de politique générale soumises au vote (art.&nbsp;49, al.&nbsp;1) |
|---|---|---|---|---|
| XIVe (2012-2017) | {{< pv-val "cens14_n" >}} | {{< pv-val "cens14_adopt" >}} | {{< pv-val "cens14_max" >}}&nbsp;voix pour {{< pv-val "cens14_max_req" >}} requises ({{< pv-val "cens14_max_date" >}}) | {{< pv-val "conf14_ok" >}} approuvées, {{< pv-val "conf14_ko" >}} désapprouvée |
| XVe (2017-2022) | {{< pv-val "cens15_n" >}} | {{< pv-val "cens15_adopt" >}} | {{< pv-val "cens15_max" >}}&nbsp;voix pour {{< pv-val "cens15_max_req" >}} requises ({{< pv-val "cens15_max_date" >}}) | {{< pv-val "conf15_ok" >}} approuvées, {{< pv-val "conf15_ko" >}} désapprouvée |
| XVIe (2022-2024) | {{< pv-val "cens16_n" >}} | {{< pv-val "cens16_adopt" >}} | {{< pv-val "cens16_max" >}}&nbsp;voix pour {{< pv-val "cens16_max_req" >}} requises ({{< pv-val "cens16_max_date" >}}) | aucune |
| XVIIe (depuis 2024, au {{< pv-val "cens_releve" >}}) | {{< pv-val "cens17_n" >}} | {{< pv-val "cens17_adopt" >}} ({{< pv-val "cens17_adopt_voix" >}}&nbsp;voix pour {{< pv-val "cens17_adopt_req" >}} requises, {{< pv-val "cens17_adopt_date" >}}) | {{< pv-val "cens17_max" >}}&nbsp;voix pour {{< pv-val "cens17_max_req" >}} requises ({{< pv-val "cens17_max_date" >}}) | {{< pv-val "conf17_ko" >}} désapprouvée ({{< pv-val "dpg_ko_date" >}}) |

*Source&nbsp;: Assemblée nationale, registres des scrutins publics (données ouvertes), relevés le {{< pv-val "cens_releve" >}}&nbsp;; pour la fin de la XIVe législature (décembre 2016 à février 2017), absente du fichier ouvert, analyses des scrutins publiées par l'Assemblée. Une motion de censure n'est adoptée qu'à la majorité des membres composant l'Assemblée, seuls les votes favorables étant recensés (art.&nbsp;49, al.&nbsp;2)&nbsp;; une déclaration de politique générale est approuvée à la majorité des suffrages exprimés.*

Ces votes décrivent la marge d'un Gouvernement devant l'Assemblée&nbsp;; ils ne mesurent ni ce que le président décide, ni les raisons de chaque vote. Le droit répartit les pouvoirs&nbsp;; la majorité conditionne leur exercice politique.

{{< confrontation-recherche verifie="2026-12-12" publie="oui" resume="ce que la science politique dit de la majorité" >}}
**Ce que nous observons.** Le texte de la Constitution&nbsp;: le président nomme le Premier ministre et ne peut pas le révoquer&nbsp;; {{< pv-val "n_seuls_acte" >}} des {{< pv-val "n_actes" >}}&nbsp;actes que la page distingue ne font intervenir personne d'autre dans leur disposition. Et le registre des scrutins de l'Assemblée nationale, de 2012 au {{< pv-val "cens_releve" >}}. Ce que le président décide, selon qu'il a ou non une majorité, n'est pas mesuré ici.

**Ce qu'apportent les autres travaux.** La science politique comparée classe la France parmi les régimes «&nbsp;premier-présidentiels&nbsp;», sur un critère que cette page vérifie dans le texte&nbsp;: le président nomme le Premier ministre mais ne peut pas le révoquer, et seule l'Assemblée nationale peut renverser le Gouvernement (Shugart, 2005&nbsp;; Elgie, 2009). Pour la France, Robert Elgie juge «&nbsp;très nette&nbsp;» la différence entre un président en cohabitation et un président qui a nommé un Premier ministre soutenu par une majorité fidèle (notre traduction). Jean-Claude Colliard, directeur adjoint puis directeur du cabinet du président de la République de 1981 à 1988, décrivait la cohabitation comme le passage «&nbsp;d'une permanente capacité de décider à une éventuelle capacité d'empêcher&nbsp;» (1994)&nbsp;; la défense et la diplomatie sont pourtant restées pour l'essentiel présidentielles (Carcassonne, 1997). Hors cohabitation, la démission demandée au Premier ministre, «&nbsp;si elle n'est pas inscrite dans les textes, a été utilisée par tous les présidents de la Ve&nbsp;République&nbsp;», écrivait Colliard en 1994&nbsp;; en janvier 2024, Élisabeth Borne a démissionné à la demande du président (Bendjaballah et Sauger, 2025).

**Ce qui fragilise cette lecture.** Les travaux qui contestent que la majorité explique tout. Pour Pierre Avril, le général de Gaulle avait imposé sa pratique «&nbsp;dès l'origine&nbsp;», et la révision de 1962, qui a institué l'élection du président au suffrage universel, fut «&nbsp;une conséquence avant d'être une cause&nbsp;» (1989). La prééminence présidentielle a donc précédé le temps où une majorité stable, acquise au président, a tenu l'Assemblée nationale. La qualification de la démission demandée divise les juristes&nbsp;: Marie-Anne Cohendet y voit une violation de la Constitution (1999), quand Pierre Avril range l'ensemble de la pratique présidentielle parmi des «&nbsp;conventions&nbsp;» de la Constitution (1989). Et ce qu'une Assemblée sans majorité fait au président reste discuté&nbsp;: Maurice Duverger y voyait un président affaibli, Cindy Skach un président porté à intervenir davantage (rapportés par Elgie). Depuis 2022, la France a retrouvé des gouvernements minoritaires&nbsp;; en 2024, le Gouvernement nommé après les élections législatives a construit sa stratégie sur la bienveillance attendue du Rassemblement national, avant d'être censuré (Bendjaballah et Sauger, 2023 et 2025).

**Ce qui reste ouvert.** Aucune des études lues ne mesure l'influence du président selon la configuration de la majorité, ni ne couvre l'année 2025&nbsp;; aucune ne porte sur l'image publique d'un président qui décide de tout, que vise l'explication de cette page.

**Références lues**

- Shugart, M.&nbsp;S., «&nbsp;Semi-Presidential Systems: Dual Executive and Mixed Authority Patterns&nbsp;», *French Politics*, 3(3), 2005, p.&nbsp;323-351.
- Elgie, R., «&nbsp;Duverger, Semi-presidentialism and the Supposed French Archetype&nbsp;», *West European Politics*, 32(2), 2009, p.&nbsp;248-267 (lu dans le manuscrit de l'auteur, déposé dans DORAS, l'archive ouverte de l'université de la ville de Dublin).
- Colliard, J.-C., «&nbsp;Que peut le président&nbsp;?&nbsp;», *Pouvoirs*, n°&nbsp;68, 1994, p.&nbsp;15-29.
- Carcassonne, G., «&nbsp;Le Premier ministre et le domaine dit réservé&nbsp;», *Pouvoirs*, n°&nbsp;83, 1997, p.&nbsp;65-74.
- Avril, P., «&nbsp;Une revanche du droit constitutionnel&nbsp;?&nbsp;», *Pouvoirs*, n°&nbsp;49, 1989, p.&nbsp;5-13.
- Cohendet, M.-A., «&nbsp;Cohabitation et constitution&nbsp;», *Pouvoirs*, n°&nbsp;91, 1999, p.&nbsp;33-57.
- Bendjaballah, S. et Sauger, N., «&nbsp;France: Political Developments and Data for 2022&nbsp;» et «&nbsp;… for 2024&nbsp;», *European Journal of Political Research Political Data Yearbook*, 62(1), 2023, et 64(1), 2025.
{{< /confrontation-recherche >}}

{{< pouvoirs-president vue="gouvernement" >}}

## Avant d'évaluer une promesse présidentielle, que faut-il vérifier&nbsp;? {#avant-d-evaluer}

Une promesse de campagne ne se juge pas à sa formule, mais au chemin qu'elle devra suivre. Cinq vérifications, chacune appuyée sur une page de ce dossier, s'appliquent à toute promesse, quel que soit le candidat qui la porte&nbsp;:

1. **Qui signe&nbsp;?** L'acte relève-t-il du président sans contreseing, et que son article exige-t-il alors avant lui, et qui fait-il intervenir après&nbsp;? Ou d'autres signatures sont-elles nécessaires&nbsp;? Voir [les actes sans contreseing](#sans-contreseing), et [qui fixe les règles](#qui-fixe-les-regles).
2. **Faut-il une loi, et qui peut la faire voter&nbsp;?** Voir [qui peut faire adopter une loi](/qui-peut-faire-adopter-une-loi/), et, pour une réforme soumise aux électeurs, [le référendum](/un-president-peut-il-recourir-au-referendum/).
3. **La décision se prend-elle à Paris&nbsp;?** Dans certaines matières, elle se prend dans l'Union européenne, avec d'autres États&nbsp;: voir [ce que la France peut décider dans l'Union européenne](/ce-que-la-france-peut-decider-dans-l-union-europeenne/).
4. **Une fois votée, la mesure s'applique-t-elle, et en combien de temps produit-elle ses effets&nbsp;?** Voir [l'application des lois](/une-loi-votee-s-applique-t-elle-tout-de-suite/) et [le temps qu'il faut pour former un médecin](/une-promesse-peut-elle-produire-ses-effets-en-cinq-ans/).
5. **Selon quel critère observable dira-t-on qu'elle est tenue&nbsp;?** Un indicateur, un acte, un seuil ou une échéance, fixés d'avance. Voir [comment savoir si une promesse est tenue](/comment-savoir-si-une-promesse-est-tenue/).

Ces questions ne disent pas si une promesse est bonne ou mauvaise&nbsp;: elles disent ce dont sa réalisation dépend. Qu'un autre acteur intervienne ne veut pas toujours dire qu'il peut empêcher&nbsp;: cela dit au moins que le résultat ne tient pas à une seule signature. Et elles portent sur les autorisations et les procédures, non sur les moyens&nbsp;: crédits votés en loi de finances, agents et services pour exécuter, collectivités et opérateurs qui appliquent, juge qui peut être saisi. Une promesse peut franchir toutes les étapes de ce dossier et manquer de ces moyens.

## Comment le tableau est-il établi&nbsp;? {#methode}

**Lecture documentaire de la Constitution, sans certification juridique.** Deux choses sont à distinguer. Que chaque citation figure mot pour mot dans le texte en vigueur&nbsp;: un script le vérifie à chaque génération des données, sur la réponse de Légifrance archivée pour chaque texte, et refuse d'écrire sinon. Que chaque citation soit rangée dans la bonne colonne&nbsp;: c'est une lecture, faite case par case par un modèle de langage sous la responsabilité de l'auteur&nbsp;; aucun juriste ne l'a relue à ce jour, et ce classement garde donc un statut exploratoire. Des contre-analyses, réalisées elles aussi par des modèles de langage et arbitrées par écrit, ont fait compléter plusieurs cases (notamment les limites des articles&nbsp;54, 56 et 61) et écrire le critère qui donne le compte par acte. Chaque classement porte sa justification, chaque case vide décisive aussi&nbsp;: ces justifications figurent dans le repli ci-dessous et dans les données.

<div class="paire">
<div>

**Le critère.** Un acte est retenu quand le texte de sa disposition (pour l'article&nbsp;8, son premier alinéa, seul visé par l'article&nbsp;19) n'exige avant lui ni proposition, ni consultation, ni acte d'un autre acteur, et ne fait intervenir aucun autre acteur pour la suite, même de façon facultative. Les pouvoirs partagés et les autres encadrements écrits n'entrent pas dans le critère. Appliqué acte par acte, il retient {{< pv-val "n_seuls_acte" >}} actes sur {{< pv-val "n_actes" >}}. Le découpage en {{< pv-val "n_actes" >}} actes est celui de la page&nbsp;: un autre, qui compterait à part le message par lequel le président informe la Nation (article&nbsp;16) ou la promulgation de la loi adoptée par référendum (article&nbsp;11), changerait le nombre d'actes.

</div>
<div>

**Autre acteur pour la suite**&nbsp;: institution, autorité ou corps électoral auquel l'article attribue une intervention distincte, postérieure à l'acte présidentiel, y compris facultative. Les simples modalités matérielles d'exécution de l'acte ne sont pas comptées. Le Conseil constitutionnel saisi d'un traité ou d'une loi statue&nbsp;: c'est une intervention distincte. La lecture du message que le président adresse aux assemblées n'est pas comptée&nbsp;: c'est la manière dont le message leur parvient, non une intervention distincte. Un acte retenu n'est donc pas un acte accompli sans personne&nbsp;; ainsi, la nomination du Premier ministre produit un Gouvernement responsable devant le Parlement.

</div>
</div>

<details class="repli"><summary>Compté par disposition&nbsp;: pourquoi une version antérieure trouvait un autre nombre</summary>

Une version antérieure de ces données, publiée sur ce site le 6&nbsp;octobre 2026, puis déposée sur Zenodo le 7, comptait par disposition&nbsp;: chacune y était représentée par le premier acte que son article attribue au président. Le critère actuel, appliqué disposition par disposition, retient {{< pv-val "n_seuls_renvoi" >}} dispositions sur {{< pv-val "n_renvois" >}}, autant que cette version, dont le critère écartait aussi les pouvoirs partagés&nbsp;; appliqué acte par acte, il retient {{< pv-val "n_seuls_acte" >}} actes sur {{< pv-val "n_actes" >}}.

L'acte qui échappait au premier compte est la désignation du président du Conseil constitutionnel, que l'article&nbsp;56 mentionne après la nomination de trois membres. Ces nominations passent par un avis des commissions parlementaires&nbsp;; la désignation du président du Conseil n'en demande aucun.

</details>

<details class="repli"><summary>Les citations qui remplissent le tableau, acte par acte, et la raison de chaque classement</summary>

{{< pouvoirs-president vue="citations" >}}

</details>

## Ce que cette page ne dit pas {#limites}

Pour le droit, elle s'en tient aux textes en vigueur, lus sur Légifrance (et à l'article&nbsp;17 dans sa version de 1958, pour comparaison), et à trois décisions du Conseil d'État lues dans leur texte intégral. Elle ne décrit pas la pratique des institutions au-delà de ce que la section sur la politique de la Nation en dit, et elle n'est pas un avis juridique. Là où le texte se tait, par exemple sur la possibilité, pour le président, de refuser de signer une ordonnance, la page le dit sans trancher. Les comptes ne mesurent ni l'autonomie du président ni le nombre de ses pouvoirs propres.

{{< aller-plus-loin pages="/que-peut-faire-un-president-promesse-par-promesse" >}}

{{< appel-livre slug="un-president-peut-il-tenir-ses-promesses" sur="Suivre une promesse au-delà de la signature" avis="non" >}}
Cette page dit qui signe. Le livre pose la question suivante&nbsp;: par quelle chaîne passe une promesse de campagne, une fois l'élu en place&nbsp;? Il propose une grille en quatre zones — ce qu'un président décide dans sa propre chaîne de pouvoir, ce qu'il doit faire voter, ce qu'il doit négocier avec ceux dont la signature manque, et ce qui reste hors de sa main — et l'éprouve sur neuf promesses écrites, datées et signées. Il ne donne aucun conseil de vote.
{{< /appel-livre >}}

## Questions fréquentes {#questions-frequentes}

{{< faq-visible colonnes="2" >}}

## Sources {#sources}

Lois spéciales n°&nbsp;2024-1188 du 20&nbsp;décembre 2024 et n°&nbsp;2025-1316 du 26&nbsp;décembre 2025 citées dans les questions fréquentes (Légifrance, lues le 12&nbsp;décembre 2026). Registres des scrutins publics de l'Assemblée nationale, XIVe à XVIIe législatures (données ouvertes, relevés le 12&nbsp;décembre 2026), et, pour les scrutins n<sup>os</sup>&nbsp;1355 à 1380 de la XIVe, absents de ces données, leurs analyses publiées par l'Assemblée.

Tous les textes juridiques cités ici ont été lus dans leur version en vigueur, sur Légifrance, à la date indiquée&nbsp;; l'article&nbsp;17 l'a été aussi dans sa version de 1958, pour la comparaison qu'en fait la fiche du droit de grâce. Chaque fiche renvoie aux textes sur lesquels elle repose.

{{< pouvoirs-president vue="sources" >}}

**Télécharger les données** (licence CC BY 4.0)&nbsp;: [CSV](/pouvoirs_president_donnees.csv), en format long, une ligne par citation ou par case vide, avec sa temporalité, son caractère facultatif et la justification de son classement&nbsp;; [JSON](/pouvoirs_president_donnees.json), avec les définitions, les critères de compte et le compte rendu des contrôles. Ce jeu de données est aussi archivé sur Zenodo, avec les six autres de la même série et leur note de méthode&nbsp;: [doi:10.5281/zenodo.23212664](https://doi.org/10.5281/zenodo.23212664), identifiant commun à toutes les versions, qui mène à la plus récente, celle du 12&nbsp;octobre 2026, déjà acte par acte. Les versions du 7&nbsp;octobre 2026, une ligne par disposition, y restent consultables&nbsp;; les corrections apportées depuis, dont deux justifications de classement, n'y figurent pas encore.

{{< reutiliser figures="figures_pouvoirs" jeu="pouvoirs_president_donnees" sources="Légifrance (Constitution du 4 octobre 1958)" donnees="L'inventaire des huit dispositions visées par l'article 19, acte par acte : chaque élément avec sa citation exacte, son article, sa date de lecture, sa temporalité et la justification de son classement, et les articles qui répartissent le pouvoir législatif et le pouvoir réglementaire ; le même contenu existe en CSV, en format long, lisible dans un tableur." >}}
Cette page lit dans le texte de la Constitution les {{< pv-val "n_renvois" >}} dispositions que l'article&nbsp;19 dispense de contreseing. Acte par acte, selon le découpage de la page, elles en contiennent {{< pv-val "n_actes" >}}&nbsp;; pour {{< pv-val "n_seuls_acte" >}} seulement, {{< pv-val "seuls_acte_liste" >}}, leur article ne prévoit ni proposition, consultation ou acte d'un autre acteur avant, ni intervention d'un autre acteur pour la suite&nbsp;; ce compte décrit le texte de chaque article, non la pratique. L'impôt relève de la loi (art.&nbsp;34), votée par le Parlement ou adoptée sans vote sur le texte (art.&nbsp;49, al.&nbsp;3)&nbsp;; faute de vote dans le délai, le projet de loi de finances peut être mis en vigueur par ordonnance (art.&nbsp;47)&nbsp;; le Premier ministre exerce le pouvoir réglementaire (art.&nbsp;21), hors les décrets délibérés en Conseil des ministres, que le président signe et qui sont contresignés.
{{< /reutiliser >}}
