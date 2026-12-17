---
title: "Qui peut faire adopter une loi ?"
description: "Déposer un texte, le faire venir en séance, obtenir le dernier mot : la Constitution répartit ces clés entre le Gouvernement, les parlementaires et les deux assemblées. Elle confie le vote de la loi au Parlement, et trois situations sont à distinguer (article 49.3, ordonnances budgétaires, référendum). L'origine des lois promulguées depuis 2012, rapprochée loi par loi entre l'Assemblée nationale, le Sénat et le Journal officiel, le sort des propositions de loi déposées et les engagements de responsabilité. Données ouvertes."
chapo: "Le Parlement vote la loi (article 24). Le Premier ministre, les députés et les sénateurs peuvent en prendre l'initiative. Si les deux assemblées adoptent une proposition de loi dans les mêmes termes, le Gouvernement ne dispose d'aucun droit de veto général. En cas de désaccord persistant, lui seul peut demander à l'Assemblée nationale de trancher (article 45), sauf notamment pour une révision de la Constitution. Sous la XVIe législature (2022-2024), {ado.P16} des {ado.N16} lois ordinaires promulguées hors traités étaient issues d'une proposition d'un député ou d'un sénateur ; pourtant, à la dissolution de juin 2024, {ado.Zpct16} % des propositions de loi ordinaires déposées en premier lieu à l'Assemblée nationale n'y avaient jamais été examinées en séance, d'après ses données. Comment expliquer cet écart ?"
date: 2026-10-06
lastmod: 2026-12-13
journal:  # révisions qui changent la lecture de la page
  - {date: 2026-12-13, texte: "Données relevées au 12 décembre 2026 : les lois promulguées et les engagements de responsabilité depuis le 6 octobre, dont ceux de décembre 2026 sur les textes budgétaires pour 2027 ; une ouverture qui répond d'abord à la question du titre ; une confrontation à la recherche ; la révision de la Constitution exclue du dernier mot de l'Assemblée nationale. Le même jour, après publication : la session 2025-2026 au tableau par session (39 lois sur 55 issues d'une proposition), les lois rapprochées une à une du baromètre de l'Assemblée ; la règle de 2008 sur l'article 49, alinéa 3, confrontée à la recherche."}
  - {date: 2026-11-19, texte: "Précision : toutes les lois promulguées depuis 2012 sont passées par le Parlement, le dernier référendum datant du 29 mai 2005 ; le chapô dit que les propositions sont plus nombreuses que les projets à l'Assemblée."}
  - {date: 2026-11-18, texte: "Corrections après relecture des sources : en lecture définitive, l'engagement de la responsabilité du Gouvernement vaut adoption définitive du texte ; les lois spéciales de décembre 2024 et de décembre 2025 sont comptées parmi les lois de finances, comme le prévoit la loi organique relative aux lois de finances ; les comptes de propositions portent sur les textes déposés en premier lieu à l'Assemblée nationale."}
  - {date: 2026-11-06, texte: "Correction : la page disait que l'Assemblée nationale n'admet aucune compensation d'une charge ; selon sa fiche n° 52, son Bureau l'admet au dépôt d'une proposition de loi, l'article 40 restant opposable ensuite."}
donnees: [promesses_adopter]
date_suit: [promesses_referendum]  # date du dernier référendum (ref-val dernier, 19/11/2026)
og_title: "Qui peut faire adopter une loi ? — l'origine des lois, les propositions sans séance, l'ordre du jour et l'article 49.3 — S. Lalut"
og_image: "images/og-adopter-promesse.jpg"
og_image_alt: "Carte de partage : qui est à l'origine des lois promulguées ? Lois ordinaires, par législature, de la XIVe à la XVIIe (en cours au 12/12/2026) : projets du Gouvernement, propositions déposées à l'Assemblée nationale et au Sénat."
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html)
  jeu: "promesses_adopter"
  nom: "Origine des lois promulguées de 2012 à 2026, propositions de loi déposées à l'Assemblée et engagements de responsabilité (art. 49, al. 3)"
  description: "Origine formelle au dépôt initial (projet du Gouvernement, proposition déposée à l'Assemblée nationale ou au Sénat) des lois promulguées de la XIVe à la XVIIe législature, rapprochée loi par loi entre les données de l'Assemblée nationale, la base Dosleg du Sénat et le Journal officiel : lois ordinaires (hors traités, lois de finances, de financement de la sécurité sociale, organiques et constitutionnelles), toutes natures hors traités, et lois promulguées entre deux législatures ; propositions de loi ordinaires déposées à l'Assemblée et restées sans examen en séance avant la fin de la législature, y compris après retrait de l'écart net avec les bulletins statistiques ; engagements de responsabilité du Gouvernement sur un texte (art. 49, al. 3) par législature, et lois financières promulguées qui en ont fait l'objet."
  couverture_temporelle: "2012/2026"
  couverture_spatiale: "France"
  variables:
    - {nom: "Lois promulguées par origine", unite: "lois"}
    - {nom: "Propositions de loi déposées et sans examen en séance", unite: "textes"}
    - {nom: "Engagements de responsabilité (art. 49, al. 3)", unite: "engagements"}
  sources:
    - "https://data.assemblee-nationale.fr/"
    - "https://data.senat.fr/dosleg/"
    - "https://www.legifrance.gouv.fr/constitution"
  mots: ["loi", "proposition de loi", "projet de loi", "Parlement", "ordre du jour", "article 49.3", "article 45", "Assemblée nationale", "Sénat", "promesses"]
  fichiers: ["promesses_adopter.csv", "promesses_adopter.json"]
  doi: "10.5281/zenodo.23212664"
  apropos: "promesses électorales et institutions politiques françaises"
faq:
  - question: "Qui peut proposer une loi en France ?"
    answer: "Selon l'article 39 de la Constitution, « {ado.cit_art39} » Un texte du Gouvernement est un projet de loi ; un texte d'un député ou d'un sénateur est une proposition de loi. Dans le champ étudié ({ado.champ}), {ado.P16} des {ado.N16} lois promulguées sous la XVIe législature étaient issues d'une proposition, {ado.G16} d'un projet. Une proposition n'est toutefois pas recevable si elle crée ou aggrave une charge publique, ni si elle diminue les ressources publiques sans compenser la perte par une autre recette (article 40, tel que l'Assemblée nationale l'applique) ; au dépôt, l'Assemblée admet cependant qu'une charge soit compensée, l'article 40 restant opposable ensuite."
  - question: "Une loi peut-elle être adoptée sans vote du Parlement sur son texte ?"
    answer: "Trois situations sont à distinguer : l'engagement de responsabilité du Gouvernement, qui fait considérer un texte comme adopté à une étape sans qu'il soit soumis au vote des députés, sauf censure (articles 49, alinéa 3, et 50) ; la mise en vigueur ou en œuvre d'un budget par ordonnance si le Parlement ne s'est pas prononcé dans les délais, sans loi votée (articles 47 et 47-1) ; l'adoption d'une loi par référendum (article 11)."
ressource:  # index /ressources/ (layouts/ressources/list.html)
  type: ["juridique-institutionnel"]  # protocole de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/qui-peut-faire-adopter-une-loi.md"  # fiche de conception (règle 12 du site)
  bloc: "promesses"
  livres: ["un-president-peut-il-tenir-ses-promesses"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 20
  refonte: "2026-12-13"
  nature: "Données de l'Assemblée nationale, du Sénat et du Journal officiel, rapprochées loi par loi ; données ouvertes"
onglet:  # barre du dossier de son bloc (partials/barre-bloc.html, posée par le gabarit)
  long: "Qui peut faire adopter une loi ?"
  court: "Adopter"
  role: "dépôt, séance, dernier mot, 49.3"
---

<div class="carte-point carte-point--lecture">

<p class="carte-point__titre">Sous la XVIe législature, comment la plupart des lois ont-elles pu être issues de propositions, alors que la plupart des propositions des députés n'ont pas atteint la séance&nbsp;?</p>

Les deux résultats ne partent pas des mêmes textes. Le premier part des lois et remonte à leur origine&nbsp;: sur les {{< ado-val "N16" >}} lois ordinaires promulguées hors traités sous la XVIe législature, {{< ado-val "AN16" >}} sont issues d'une proposition déposée à l'Assemblée, {{< ado-val "SEN16" >}} d'une proposition déposée au Sénat, {{< ado-val "G16" >}} d'un projet du Gouvernement. Le second part des propositions et suit leur sort&nbsp;: sur les {{< ado-val "NZ16" >}} propositions de loi ordinaires déposées en premier lieu à l'Assemblée, {{< ado-val "Z16" >}} n'y ont pas été examinées en séance avant la dissolution, d'après ses données. Les propositions sont bien plus nombreuses que les projets&nbsp;: une petite part d'entre elles, en aboutissant, peut fournir la plupart des lois ordinaires promulguées hors traités, alors même que la majorité des propositions des députés n'a pas atteint la séance.

<div class="carte-point__acces">

Accès directs&nbsp;: [qui dépose les lois](#origine-des-lois) · [les propositions qui arrivent en séance](#propositions-en-seance) · [l'article&nbsp;49, alinéa&nbsp;3, et le budget](#article-49-3) · [juger une promesse de loi](#trois-questions)

</div>

</div>

{{< reutiliser-ancre >}}

La Constitution confie le vote de la loi au Parlement (art.&nbsp;24)&nbsp;: «&nbsp;{{< ado-val "cit_art24" >}}&nbsp;» Trois situations s'en distinguent. L'engagement, par le Premier ministre, de la responsabilité du Gouvernement fait considérer un texte comme adopté à une étape, sauf si une motion de censure est adoptée (art.&nbsp;49, al.&nbsp;3). Si le Parlement ne s'est pas prononcé dans les délais, les dispositions d'un projet de loi de finances ou de financement de la sécurité sociale (le budget de l'État ou celui de la sécurité sociale) peuvent être mises en vigueur (art.&nbsp;47) ou en œuvre (art.&nbsp;47-1) par ordonnance, sans devenir une loi votée. Enfin, une loi peut être adoptée par référendum (art.&nbsp;11)&nbsp;; aucune ne l'a été depuis 2012, le dernier référendum datant du {{< ref-val "dernier" >}}. Cette page suit donc la voie qu'ont prise toutes les lois promulguées depuis 2012, celle du Parlement, engagements de responsabilité compris&nbsp;: qui a déposé chacune d'elles, si les propositions de loi déposées à l'Assemblée nationale ont été examinées en séance, combien de fois la responsabilité du Gouvernement a été engagée sur un texte.

## Qui est à l'origine des lois promulguées&nbsp;? {#origine-des-lois}

Les lois viennent-elles surtout du Gouvernement&nbsp;? L'origine formelle de chaque loi promulguée, c'est-à-dire qui a déposé le texte, permet de le vérifier. Un texte du Gouvernement est un projet de loi&nbsp;; un texte d'un député ou d'un sénateur, une proposition de loi. Une loi promulguée est une loi adoptée que le président de la République a rendue exécutoire&nbsp;; une législature est la durée du mandat d'une Assemblée nationale, d'une élection à la suivante. Le compte porte sur les lois ordinaires, celles qui suivent la procédure commune. Il laisse de côté les lois qui ont leur procédure ou leur origine propre&nbsp;: {{< ado-val "champ_def" >}}.

<div class="figure-lecture">
{{< figure-svg fichier="adopter-origine" alt="Barres à 100 % par législature, de la XIVe à la XVIIe en cours : part des lois issues d’une proposition déposée à l’Assemblée nationale, d’une proposition déposée au Sénat, d’un projet du Gouvernement ; des pointillés marquent la moitié, un triangle la borne basse quand l’origine de certaines lois ne repose que sur une source. La part d’origine parlementaire est sous la moitié pour la XIVe et au-dessus pour les suivantes ; à droite, la part toutes natures hors traités. Les valeurs sont dans le tableau sous la figure." >}}Lois promulguées, rattachées à la législature de leur promulgation, selon l'origine du texte au dépôt initial. Champ étudié&nbsp;: lois promulguées, {{< ado-val "champ" >}}.{{< /figure-svg >}}
<div class="figure-lecture__texte">
<div class="resultat-phrase">

Dans le champ étudié, la part des lois promulguées issues d'une proposition déposée par un parlementaire est de {{< ado-val "Ppct14" >}}&nbsp;% sous la XIVe législature (2012-2017), puis dépasse la moitié&nbsp;: {{< ado-val "Ppct15" >}}&nbsp;% sous la XVe (au moins {{< ado-val "Pminpct15" >}}&nbsp;% avec les seules origines confirmées par l'Assemblée nationale et par le Sénat), {{< ado-val "Ppct16" >}}&nbsp;% sous la XVIe et {{< ado-val "Ppct17" >}}&nbsp;% sous la XVIIe, en cours au {{< ado-val "releve" >}}.

</div>

**Ce que l'origine ne dit pas.** Elle dit qui a déposé le texte, non qui l'a voulu ni ce qu'il est devenu. Une proposition de loi peut avoir été préparée avec un ministère ou soutenue par le Gouvernement&nbsp;; un projet peut être profondément modifié par le Parlement. La hausse de la part des propositions ne mesure donc pas une autonomie croissante des parlementaires&nbsp;: aucune de ces séries n'observe ces influences.

</div>
</div>

{{< fig-actions id="origine" >}}

{{< ado-tableau "lois" "Les valeurs de la figure en tableau" >}}

**Ce qui, sous la XVe, fait passer la part au-dessus de la moitié.** De la XIVe à la XVe législature, les lois du champ issues d'une proposition passent de {{< ado-val "P14" >}} à {{< ado-val "P15" >}}, celles issues d'un projet du Gouvernement reculent de {{< ado-val "G14" >}} à {{< ado-val "G15" >}}. Si les projets étaient restés au nombre de {{< ado-val "G14" >}}, les {{< ado-val "P15" >}} lois d'origine parlementaire de la XVe n'auraient représenté que {{< ado-val "cf_g" >}}&nbsp;% des lois du champ&nbsp;: une minorité. Face à {{< ado-val "G15" >}} projets, les {{< ado-val "P14" >}} lois d'origine parlementaire de la XIVe auraient représenté {{< ado-val "cf_p" >}}&nbsp;% des lois du champ. Avec le décompte complet, sans la borne basse, le recul des projets aurait donc suffi à porter la part au-dessus de la moitié, la hausse des propositions non. Si l'on ne retient que les {{< ado-val "Pmin14" >}} lois d'origine parlementaire confirmées par les deux sources (données de l'Assemblée nationale et base Dosleg du Sénat) sous la XIVe, face aux {{< ado-val "G15" >}} lois issues de projets sous la XVe, la part tombe à {{< ado-val "cf_pm" >}}&nbsp;%&nbsp;; elle baisse encore si l'on compte aussi parmi les lois non parlementaires de la XVe celles dont l'origine ne repose que sur le Sénat. Dans ces cas, il faut les deux mouvements pour dépasser la moitié. Ce calcul décompose un résultat&nbsp;; il ne dit pas pourquoi moins de projets du Gouvernement sont devenus des lois.

**Le champ change-t-il la réponse&nbsp;?** Pour la XVe législature, oui. Sous la XVe, {{< ado-val "Ppct15" >}}&nbsp;% des lois du champ étudié sont d'origine parlementaire, mais {{< ado-val "Ptotpct15" >}}&nbsp;% seulement toutes natures réunies hors traités ({{< ado-val "Ptot15" >}} lois sur {{< ado-val "Ntot15" >}}). Ce second compte réintègre les lois financières, organiques et constitutionnelles&nbsp;; il donne aussi {{< ado-val "Ptotpct14" >}}&nbsp;% sous la XIVe, {{< ado-val "Ptotpct16" >}}&nbsp;% sous la XVIe et {{< ado-val "Ptotpct17" >}}&nbsp;% sous la XVIIe. **Que les lois d'origine parlementaire soient majoritaires sous la XVe dépend donc du champ retenu.** Sous les XVIe et XVIIe, elles le sont dans les deux comptes.

Les lois financières, organiques et constitutionnelles sont écartées du compte principal parce que leur origine ou leur procédure est fixée à part. Les articles&nbsp;47 et 47-1 de la Constitution ne parlent que de projets de loi de finances ou de financement de la sécurité sociale, et toutes les lois de finances et de financement de la sécurité sociale viennent ici d'un projet du Gouvernement. Les lois spéciales de décembre&nbsp;2024 et de décembre&nbsp;2025, qui ont permis de continuer à percevoir les impôts faute de loi de finances votée à temps, y sont comptées&nbsp;: la loi organique relative aux lois de finances leur donne le caractère de lois de finances (article&nbsp;1er), bien que l'Assemblée et le Sénat les classent parmi les lois ordinaires. Les lois organiques suivent leurs propres règles (art.&nbsp;46)&nbsp;: faute d'accord entre les deux assemblées, l'Assemblée nationale ne peut les adopter en dernière lecture qu'à la majorité absolue de ses membres, et celles qui concernent le Sénat doivent être votées dans les mêmes termes par les deux assemblées. Les lois autorisant un traité, toutes issues d'un projet, n'entrent dans aucun calcul de part&nbsp;: le tableau qui suit ne fait que les dénombrer.

<details class="repli"><summary>La lettre de l'article&nbsp;46</summary>

Article&nbsp;46&nbsp;: «&nbsp;{{< ado-val "cit_art46c" >}}&nbsp;» Et&nbsp;: «&nbsp;{{< ado-val "cit_art46d" >}}&nbsp;»

</details>

{{< ado-tableau "natures" "Toutes natures hors traités, par législature" >}}

Enfin, {{< ado-val "HLn" >}} lois promulguées en {{< ado-val "HLmois" >}}, après la dissolution de l'Assemblée et avant la XVIIe législature, ne relèvent d'aucune législature&nbsp;: elles ont leur ligne dans le premier tableau, celui des valeurs de la figure, et toutes sont d'origine parlementaire.

<details class="repli"><summary>Ce qui a été vérifié, et comment</summary>

Pour chaque loi promulguée depuis juin 2012, les données ouvertes de l'Assemblée nationale et la base Dosleg du Sénat sont rapprochées par le numéro de la loi au Journal officiel. Pour toutes les lois présentes dans les deux sources, celles-ci donnent la même origine. Certaines lois des XIVe et XVe législatures manquent aux fichiers de l'Assemblée, parce que leur dossier a été ouvert sous la législature précédente&nbsp;: leur origine ne repose que sur le Sénat, d'où la borne «&nbsp;au moins&nbsp;» du tableau et le triangle de la figure.

Deux contrôles s'y ajoutent. Session par session, de 2017-2018 à 2025-2026, les lois promulguées hors traités sont, une à une, celles que compte le baromètre de l'application des lois, publié par l'Assemblée nationale à partir des données de la Direction de l'information légale et administrative (DILA), et les traités écartés sont ses conventions&nbsp;; venu du même producteur que les données de l'Assemblée, ce témoin confirme le champ, non l'origine. Et le Sénat écrit, pour 2024-2025&nbsp;: «&nbsp;{{< ado-val "cit_senat_origine" >}}&nbsp;»&nbsp;; le décompte loi par loi donne {{< ado-val "s2425_P" >}} lois d'origine parlementaire sur {{< ado-val "s2425_N" >}}. Pour 2023-2024, il donne {{< ado-val "s2324_P" >}} sur {{< ado-val "s2324_N" >}}, soit {{< ado-val "s2324_pct" >}}&nbsp;%, que le tableau arrondit à {{< ado-val "s2324_arr" >}}&nbsp;%&nbsp;; le Sénat, cité ci-dessus, retient l'unité inférieure. Le Sénat parle de lois adoptées, ce relevé de lois promulguées&nbsp;: les deux comptes coïncident pour 2024-2025. Pour la session 2025-2026, close le 30&nbsp;septembre 2026, le rapport du Sénat sur l'application des lois, qui donne le compte du Sénat, n'est pas encore paru&nbsp;: l'origine de chacune des {{< ado-val "s2526_N" >}}&nbsp;lois repose sur les données de l'Assemblée et la base Dosleg du Sénat, qui concordent. À champ constant, la part des lois issues d'une proposition passe de {{< ado-val "s2425_arr" >}}&nbsp;% ({{< ado-val "s2425_P" >}} sur {{< ado-val "s2425_N" >}}) en 2024-2025 à {{< ado-val "s2526_arr" >}}&nbsp;% ({{< ado-val "s2526_P" >}} sur {{< ado-val "s2526_N" >}}) en 2025-2026&nbsp;: {{< ado-val "s_moinsP" >}}&nbsp;lois de moins issues d'une proposition, {{< ado-val "s_plusG" >}} de plus issues d'un projet. Un écart d'une session à l'autre ne fait pas une tendance&nbsp;: le tableau ne dit ni un retournement durable ni un recul du pouvoir des parlementaires. Son champ (toutes natures, hors traités, par date de promulgation) n'est pas celui de la figure par législature&nbsp;: les lignes du tableau ne s'ajoutent pas à celles de la figure et ne se comparent pas à elles.

{{< ado-tableau "sessions" "Par session (du 1er octobre au 30 septembre, selon la date de promulgation), lois de toutes natures sauf les traités" >}}

</details>

## Combien de propositions de loi arrivent en séance&nbsp;? {#propositions-en-seance}

<div class="paire">
<div>

Peu. Dans chacune des trois législatures closes, environ {{< ado-val "Zdix" >}} propositions de loi ordinaires sur dix déposées en premier lieu à l'Assemblée nationale n'avaient pas été examinées en séance à la fin de la législature, d'après les données de l'Assemblée&nbsp;: {{< ado-val "Z14" >}} sur {{< ado-val "NZ14" >}} sous la XIVe ({{< ado-val "Zpct14" >}}&nbsp;%), {{< ado-val "Z15" >}} sur {{< ado-val "NZ15" >}} sous la XVe ({{< ado-val "Zpct15" >}}&nbsp;%), {{< ado-val "Z16" >}} sur {{< ado-val "NZ16" >}} sous la XVIe ({{< ado-val "Zpct16" >}}&nbsp;%). La XVIIe, en cours, n'est pas comptée.

</div>
<div>

L'absence d'examen en séance ne vaut ni rejet ni interdiction, et le contenu d'une telle proposition n'a pas forcément disparu&nbsp;: il peut être repris par un autre texte, ou par un amendement. Ces fractions ne se comparent pas non plus d'une législature à l'autre comme des taux&nbsp;: la XVIe, écourtée par la dissolution, a laissé aux textes moins de la moitié du temps d'examen de la XIVe (durée médiane entre dépôt et fin de législature, calculée sur l'ensemble des propositions de loi déposées à l'Assemblée&nbsp;: {{< ado-val "med16" >}} jours, contre {{< ado-val "med14" >}}).

</div>
</div>

<details class="repli"><summary>Test de sensibilité&nbsp;: retirer l'écart net entre les dépôts des données de l'Assemblée et ceux de ses bulletins</summary>

Ces nombres comptent les dépôts dans les données ouvertes de l'Assemblée. Ses bulletins statistiques en comptent un peu moins&nbsp;: {{< ado-val "exces14" >}}, {{< ado-val "exces15" >}} et {{< ado-val "exces16" >}} propositions de moins selon la législature, sans liste qui permette d'identifier les textes en cause. Si l'on retire tout cet excès à la fois du total et des propositions restées sans examen, il en reste {{< ado-val "Zw14" >}} sur {{< ado-val "Nw14" >}}, {{< ado-val "Zw15" >}} sur {{< ado-val "Nw15" >}} et {{< ado-val "Zw16" >}} sur {{< ado-val "Nw16" >}}&nbsp;: toujours environ {{< ado-val "Zdix" >}} sur dix. L'écart retiré est un solde&nbsp;: des textes comptés d'un seul côté, dans un sens comme dans l'autre, peuvent se compenser, si bien que ce solde peut cacher des différences texte par texte, que l'absence de liste ne permet pas de vérifier.

{{< ado-tableau "e1" "Les valeurs en tableau, avec le test de sensibilité au retrait de l'écart net" >}}

</details>

**Comment ces deux constats tiennent-ils ensemble&nbsp;?** Ils ne se contredisent pas, parce qu'ils ne partent pas des mêmes textes. Le premier part des lois promulguées, rattachées à la législature de leur promulgation, y compris celles qui sont issues d'une proposition du Sénat&nbsp;; le second part des propositions déposées à l'Assemblée, rattachées à la législature de leur dépôt. Une petite part des propositions, en aboutissant, peut fournir la majorité des lois promulguées, parce que les propositions sont bien plus nombreuses que les projets&nbsp;: selon les bulletins de l'Assemblée, {{< ado-val "bul14" >}} propositions de loi y ont été déposées en premier lieu sous la XIVe législature, contre {{< ado-val "pjl14" >}} projets&nbsp;; parmi les textes déposés en premier lieu à l'Assemblée, le rapport entre propositions et projets dépasse cinq dans chacune des trois législatures closes.

| Ce que ces mesures établissent | Ce qu'elles n'établissent pas |
|---|---|
| Qui a déposé chaque loi promulguée, au dépôt initial | Qui a voulu ou rédigé le texte, ni ce que les amendements en ont fait |
| Que la plupart des propositions déposées à l'Assemblée n'ont pas été examinées en séance avant la fin de leur législature | Pourquoi&nbsp;: aucune des données lues ne relie ce sort à une décision d'ordre du jour, ni à l'irrecevabilité financière de l'article&nbsp;40 |
| Le nombre d'engagements de responsabilité et les textes qui en ont fait l'objet | Le contenu des lois qui en sont issues, ni ce qu'un vote aurait donné |

## Qui décide de ce qui vient en séance&nbsp;? {#ordre-du-jour}

<div class="paire">
<div>

Chaque assemblée, d'abord&nbsp;: selon l'article&nbsp;48, «&nbsp;{{< ado-val "cit_art48a" >}}&nbsp;» Le même article réserve au Gouvernement deux semaines de séance sur quatre, pour les textes et les débats dont il demande l'inscription, dans l'ordre qu'il fixe. L'article lui donne aussi, à sa demande, une priorité pour certains textes, dont les projets de budget de l'État et de la sécurité sociale. Et il garantit un jour de séance par mois aux groupes d'opposition et aux groupes minoritaires.

L'ordre du jour est donc partagé, et une priorité d'ordre du jour ne garantit pas l'adoption d'un texte.

</div>
<div>

Une autre règle limite ce que les parlementaires peuvent proposer&nbsp;: leurs propositions et amendements ne sont pas recevables si leur adoption diminue les ressources publiques, ou crée ou aggrave une charge publique (art.&nbsp;40). Selon l'Assemblée nationale, l'article&nbsp;40 interdit de compenser une charge, mais permet de compenser une perte de recettes par une autre recette, le «&nbsp;gage&nbsp;». Au dépôt d'une proposition de loi, le Bureau de l'Assemblée admet toutefois qu'une charge soit compensée&nbsp;; l'article&nbsp;40 peut ensuite être opposé au texte à tout moment de la discussion. Les données de cette page ne disent pas lequel de ces filtres a écarté telle ou telle proposition&nbsp;: elles ne contiennent ni les décisions d'inscription à l'ordre du jour, ni les déclarations d'irrecevabilité.

</div>
</div>

<details class="repli"><summary>La lettre des articles&nbsp;48 et 40</summary>

Article&nbsp;48, alinéa&nbsp;2&nbsp;: «&nbsp;{{< ado-val "cit_art48" >}}&nbsp;» Alinéa&nbsp;3&nbsp;: «&nbsp;{{< ado-val "cit_art48c" >}}&nbsp;» Alinéa&nbsp;5&nbsp;: «&nbsp;{{< ado-val "cit_art48e" >}}&nbsp;»

Article&nbsp;40&nbsp;: «&nbsp;{{< ado-val "cit_art40" >}}&nbsp;»

Selon la fiche de synthèse n°&nbsp;52 de l'Assemblée nationale (septembre 2023), à propos des «&nbsp;ressources publiques&nbsp;», au pluriel&nbsp;: «&nbsp;{{< ado-val "cit_fiche52" >}}&nbsp;» Pour «&nbsp;une charge publique&nbsp;», au singulier, «&nbsp;{{< ado-val "cit_fiche52b" >}}&nbsp;». Pour le dépôt des propositions de loi, elle précise&nbsp;: «&nbsp;{{< ado-val "cit_fiche52c" >}}&nbsp;» Selon la même fiche, le Gouvernement ou tout député peut ensuite opposer l'article&nbsp;40 à tout moment (article&nbsp;89 du Règlement de l'Assemblée).

</details>

## Qui a le dernier mot entre les deux assemblées&nbsp;? {#voie-ordinaire}

Le principe est l'accord (Constitution, art.&nbsp;45)&nbsp;: «&nbsp;{{< ado-val "cit_art45a" >}}&nbsp;» Quand l'accord ne vient pas, l'article&nbsp;45 fixe une séquence, et chaque étape a son acteur.

1. Une commission mixte paritaire, composée de députés et de sénateurs en nombre égal, peut être réunie pour proposer un texte sur les points encore en discussion. Elle peut l'être après deux lectures dans chaque assemblée, ou après une seule si le Gouvernement a engagé la procédure accélérée sans que les Conférences des présidents des deux assemblées s'y opposent conjointement. La réunir revient au Premier ministre ou, pour une proposition de loi, aux présidents des deux assemblées agissant conjointement.
2. Le texte de cette commission passe par le Gouvernement&nbsp;: c'est lui qui peut le soumettre aux deux assemblées, et aucun amendement n'y est recevable sans son accord.
3. En cas d'échec, seul le Gouvernement peut donner le dernier mot à l'Assemblée nationale&nbsp;: si la commission n'aboutit pas à un texte commun, ou si ce texte n'est pas adopté, il peut, après une nouvelle lecture dans chaque assemblée, demander à l'Assemblée nationale de statuer définitivement. C'est vrai aussi d'une proposition de loi. Le Gouvernement peut ouvrir cette procédure&nbsp;; il ne garantit pas que l'Assemblée vote le texte. Il ne peut pas l'ouvrir pour tous les textes&nbsp;: le projet ou la proposition de révision de la Constitution doit être «&nbsp;{{< ado-val "cit_art89" >}}&nbsp;» (art.&nbsp;89), et l'article&nbsp;46 précise&nbsp;: «&nbsp;{{< ado-val "cit_art46d" >}}&nbsp;»

Le Gouvernement dispose enfin d'un outil de séance, le vote unique (art.&nbsp;44)&nbsp;: s'il le demande, l'assemblée se prononce par un seul vote sur tout ou partie du texte, en ne retenant que les amendements qu'il a proposés ou acceptés. L'assemblée vote toujours, mais sur le texte tel que le Gouvernement l'accepte.

<details class="repli"><summary>La lettre des articles&nbsp;45 et 44</summary>

Article&nbsp;45, alinéa&nbsp;2&nbsp;: «&nbsp;{{< ado-val "cit_art45d" >}}&nbsp;» Alinéa&nbsp;3&nbsp;: «&nbsp;{{< ado-val "cit_art45e" >}}&nbsp;» Alinéa&nbsp;4&nbsp;: «&nbsp;{{< ado-val "cit_art45f" >}}&nbsp;»

Article&nbsp;44, alinéa&nbsp;3&nbsp;: «&nbsp;{{< ado-val "cit_art44c" >}}&nbsp;»

</details>

## Que change l'article 49, alinéa 3&nbsp;? {#article-49-3}

Il permet au Premier ministre, après délibération du Conseil des ministres, d'engager la responsabilité du Gouvernement devant l'Assemblée nationale sur un texte&nbsp;: le texte est alors considéré comme adopté à cette étape de son examen, sans être soumis au vote des députés, sauf si une motion de censure, déposée dans les vingt-quatre heures qui suivent, est adoptée. L'alinéa vise les projets de loi de finances et de financement de la sécurité sociale&nbsp;; hors de ces textes, le Premier ministre ne peut y recourir que pour un autre projet ou une proposition de loi par session. L'engagement vaut pour l'étape en cours&nbsp;: le texte n'est adopté définitivement que si cette étape est la dernière (lecture définitive, ou texte de commission mixte paritaire déjà adopté par le Sénat)&nbsp;; sinon, l'examen continue. Un même projet peut recevoir plusieurs engagements, y compris au cours d'une même lecture&nbsp;; chacun est compté une fois.

La motion de censure vise le Gouvernement, et l'alinéa&nbsp;2 ne la laisse adopter qu'à la majorité des membres composant l'Assemblée, seuls les votes favorables étant recensés. Si elle est adoptée, le texte n'est pas considéré comme adopté à cette étape, et le Premier ministre doit remettre au président de la République la démission du Gouvernement (art.&nbsp;50).

<details class="repli"><summary>La lettre des articles&nbsp;49 et 50</summary>

Article&nbsp;49, alinéa&nbsp;3&nbsp;: «&nbsp;{{< ado-val "cit_art49a" >}}&nbsp;» Et&nbsp;: «&nbsp;{{< ado-val "cit_art49b" >}}&nbsp;» Alinéa&nbsp;2&nbsp;: «&nbsp;{{< ado-val "cit_art49c" >}}&nbsp;»

Article&nbsp;50&nbsp;: «&nbsp;{{< ado-val "cit_art50" >}}&nbsp;»

</details>

{{< figure-svg fichier="adopter-493" alt="Barres horizontales par législature : engagements de responsabilité sur un projet de loi de finances ou de financement de la sécurité sociale, et sur un autre projet ou une proposition, avec sous chaque barre le nombre de textes distincts et les motions de censure adoptées. Ceux de la XIVe et de la XVe portent sur d’autres projets ; ceux de la XVIe portent en majorité, et ceux de la XVIIe en cours en totalité, sur des projets de loi de finances ou de financement de la sécurité sociale. Les valeurs sont dans le tableau sous la figure." >}}Engagements de responsabilité du Gouvernement sur un texte, chacun compté une fois, selon les catégories de l'article&nbsp;49, alinéa&nbsp;3&nbsp;: le projet de loi de programmation des finances publiques y relève de la catégorie «&nbsp;un autre projet&nbsp;». Ce relevé porte sur tous les textes, lois de finances comprises.{{< /figure-svg >}}

{{< fig-actions id="493" >}}

{{< ado-tableau "engagements" "Les valeurs de la figure en tableau" >}}

Sous la XIVe législature, la responsabilité du Gouvernement a été engagée {{< ado-val "E14" >}} fois, sur {{< ado-val "Etextes14" >}} projets de loi qui n'étaient ni des projets de loi de finances ni des projets de loi de financement de la sécurité sociale&nbsp;; sous la XVe, {{< ado-val "Efois15" >}}&nbsp;; sous la XVIe, {{< ado-val "E16" >}} fois sur {{< ado-val "Etextes16" >}} textes, dont {{< ado-val "Efin16" >}} engagements sur des projets de loi de finances ou de financement de la sécurité sociale et {{< ado-val "Eautre16" >}} sur le projet de loi de programmation des finances publiques&nbsp;; sous la XVIIe, en cours, au {{< ado-val "releve" >}}, {{< ado-val "E17" >}} fois sur {{< ado-val "Etextes17" >}} textes, tous financiers. La fiche de l'Assemblée nationale consacrée à cette procédure donne les mêmes totaux jusqu'à la XVIe&nbsp;: «&nbsp;{{< ado-val "cit_fiche64" >}}&nbsp;»

Compter en lois plutôt qu'en engagements change l'image. Sous la XVIe législature, {{< ado-val "Lfineng16" >}} des {{< ado-val "Lfin16" >}} lois de finances ou de financement de la sécurité sociale promulguées ont fait l'objet d'au moins un engagement à l'une des étapes de leur examen&nbsp;; les autres n'en ont eu aucun. Sous la XVIIe, en cours, c'est {{< ado-val "Lfineng17" >}} sur {{< ado-val "Lfin17" >}} au {{< ado-val "releve" >}}. Ces nombres décrivent la procédure suivie, non le contenu des textes ni ce qu'un vote aurait donné, et ils n'expliquent pas pourquoi l'usage diffère d'une législature à l'autre.

Aucune motion de censure n'a été adoptée sur ces engagements, de la XIVe à la XVIe législature. Le {{< ado-val "censure_date" >}}, la responsabilité du Gouvernement a été engagée sur le {{< ado-val "censure_etape" >}} du {{< ado-val "censure_texte" >}}&nbsp;; la même fiche indique&nbsp;: «&nbsp;{{< ado-val "cit_censure" >}}&nbsp;». Le texte n'a pas été considéré comme adopté à cette étape, et le Premier ministre a dû remettre la démission du Gouvernement.

**Le budget pour {{< ado-val "bud_annee" >}}, en cours d'examen&nbsp;: {{< ado-val "bud_n_eng" >}} engagements de responsabilité pour deux projets de loi.** L'Assemblée nationale a rejeté en première lecture {{< ado-val "bud_rejets" >}}&nbsp;; après l'échec, pour chacun, de la commission mixte paritaire, le Premier ministre a engagé la responsabilité du Gouvernement en nouvelle lecture {{< ado-val "bud_eng" >}}. {{< ado-val "censure_attente" >}} La séquence illustre trois règles de cette page&nbsp;: une priorité d'ordre du jour ne garantit pas l'adoption&nbsp;; un engagement vaut pour une étape, et l'examen continue&nbsp;; un même projet peut en recevoir plusieurs au cours d'une même lecture.

**Les deux autres situations.** Si le Parlement ne s'est pas prononcé dans le délai que fixe la Constitution, les dispositions du projet de budget de l'État ou de celui de la sécurité sociale peuvent être mises en vigueur (art.&nbsp;47) ou en œuvre (art.&nbsp;47-1) par ordonnance. Ces ordonnances ne constituent pas une loi votée&nbsp;: elles appliquent les dispositions d'un projet. Le référendum, lui, adopte une loi sans vote du Parlement sur son texte&nbsp;: si le résultat est favorable au texte, le président de la République promulgue la loi (art.&nbsp;11). Quand il est organisé sur proposition du Gouvernement, l'article&nbsp;11 ne prévoit pas de vote du Parlement&nbsp;: le Gouvernement fait devant chaque assemblée une déclaration suivie d'un débat. La page [Un président peut-il recourir au référendum&nbsp;?](/un-president-peut-il-recourir-au-referendum/) en fait le compte.

<details class="repli"><summary>La lettre des articles&nbsp;47, 47-1 et 11</summary>

Article&nbsp;47&nbsp;: «&nbsp;{{< ado-val "cit_art47c" >}}&nbsp;» Article&nbsp;47-1&nbsp;: «&nbsp;{{< ado-val "cit_art471c" >}}&nbsp;»

Article&nbsp;11&nbsp;: «&nbsp;{{< ado-val "cit_art11a" >}}&nbsp;» Et&nbsp;: «&nbsp;{{< ado-val "cit_art11b" >}}&nbsp;»

</details>

<details class="repli"><summary>Ce qui a été vérifié, et comment</summary>

Les engagements sont lus dans les dossiers législatifs de l'Assemblée nationale, et dénombrés par deux voies différentes du même producteur, qui donnent les mêmes dates. Ils sont comparés, session par session, aux bulletins statistiques de l'Assemblée&nbsp;: mêmes nombres d'engagements et de motions. Une seule date diffère, d'un jour, pour un engagement de novembre 2022&nbsp;; le compte rendu officiel de la séance confirme la date des données. Pour quelques motions, les données ne contiennent pas l'acte de vote&nbsp;; les bulletins donnent leurs scrutins, tous sous la majorité requise. Les lois financières concernées sont retrouvées par l'identifiant de dossier de l'Assemblée, commun aux deux fichiers&nbsp;; le script qui produit cette page vérifie que chaque engagement rangé parmi ceux qui visent un projet de loi de finances ou de financement de la sécurité sociale porte bien sur une loi de cette nature, et qu'aucun autre engagement ne porte sur une telle loi.

</details>

{{< confrontation-recherche verifie="2026-12-12" publie="oui" resume="ce que pèse l'origine d'une loi" >}}
**Ce que nous observons.** L'origine formelle, au dépôt, de chaque loi promulguée depuis 2012&nbsp;; le sort des propositions déposées à l'Assemblée&nbsp;; les engagements de responsabilité. Qui a écrit les textes, et ce qu'ils pèsent, n'est pas mesuré ici.

**Ce qu'apportent les autres travaux.** La hausse prolonge une série plus longue. Selon les décomptes annuels du Sénat, qui comptent aussi les lois de finances et les lois organiques, mais non les conventions internationales, la part des lois issues d'une proposition est restée entre 7 et 25&nbsp;% d'une législature à l'autre de 1959 à 2007, sauf de 1997 à 2002 (35&nbsp;%)&nbsp;; elle dépasse un tiers après la révision de 2008, qui a partagé l'ordre du jour entre le Gouvernement et les assemblées, puis la moitié depuis 2022 (décomptes regroupés ici par législature, à l'année près, et recalculés à partir des effectifs de chaque ligne&nbsp;: le tableau du Sénat imprime pour 2008-2009 un total de «&nbsp;435&nbsp;» lois au lieu de 45, et pour 2024-2025 une part des projets de «&nbsp;33&nbsp;%&nbsp;» quand ils sont 11 sur 56).

**Ce qui fragilise cette lecture.** L'origine d'une loi ne mesure pas son poids et ne désigne pas son auteur. En 2014-2015 et 2015-2016, les propositions de loi représentaient respectivement 29 et 54&nbsp;% des lois adoptées, mais moins de 11&nbsp;% puis 17,4&nbsp;% des articles et 5 à 10&nbsp;% du volume des textes, selon deux membres des services de l'Assemblée (Schenberg et Thiers, 2017). En 2021-2022, la procédure accélérée, que seul le Gouvernement peut engager, l'a été sur 22 des 30&nbsp;propositions de l'Assemblée examinées au Sénat (calcul à partir du rapport annuel du Sénat)&nbsp;: le Gouvernement a accéléré l'examen de ces 22&nbsp;textes, ce qui ne dit pas qui les a écrits. La hausse n'est pas non plus l'effet de la seule absence de majorité&nbsp;: de 1988 à 1992, sous des gouvernements minoritaires mais avant le partage de l'ordre du jour, la part est restée à 14&nbsp;% (décomptes du Sénat). Et si tous les engagements récents portent sur des textes financiers, la règle de 2008, qui limite le recours à un autre texte par session quand il reste illimité pour les budgets, ne suffit pas à l'expliquer&nbsp;: elle n'a entraîné, selon de Saint-Sernin, ni baisse significative du recours ni «&nbsp;recentrage à l'égard des textes financiers ou de financement&nbsp;», et il a fallu attendre 2022 pour qu'il porte de nouveau sur des textes budgétaires&nbsp;; de 1988 à 1991, Michel Rocard avait engagé la responsabilité de son gouvernement le plus souvent sur des textes non financiers, 16&nbsp;fois sur 28 (d'après de Saint-Sernin, 2023).

**Ce qui reste ouvert.** Aucune des études lues ne chiffre la part des lois votées qui ont été préparées dans un ministère&nbsp;; aucune mesure du contenu des lois des XVIe et XVIIe législatures n'a été lue&nbsp;; les sources lues ne séparent pas l'effet des règles de 2008, celui de la majorité relative et celui de la raréfaction des projets déposés.

**Références lues**

- Sénat, Direction de la Séance, *Rapport statistique annuel*, «&nbsp;Comparaisons statistiques pluriannuelles&nbsp;», tableau&nbsp;E, «&nbsp;Origine des lois promulguées depuis 1959&nbsp;», session 2024-2025.
- Schenberg, R. et Thiers, É., «&nbsp;Le temps législatif à l'Assemblée nationale. Regard sur la révision constitutionnelle de 2008 et ses effets&nbsp;», *Débats du LIEPP*, n°&nbsp;3, Sciences Po, 2017.
- Sénat, Direction de la Séance, *La séance plénière et l'activité du Sénat (1er&nbsp;octobre 2021 - 30&nbsp;septembre 2022)*, tome&nbsp;I, 2023.
- de Saint-Sernin, J., «&nbsp;“49.3 budgétaire” et “49.3 social”&nbsp;», XIe Congrès français de droit constitutionnel, Toulon, 2023.
{{< /confrontation-recherche >}}

## Comment juger une promesse qui demande une loi&nbsp;? {#trois-questions}

Trois questions situent une promesse de loi, sans rien supposer de son contenu.

1. **Qui déposera le texte&nbsp;?** Le Gouvernement ou un parlementaire. Une proposition ou un amendement de parlementaire ne peut créer ou aggraver une charge publique, et une perte de recettes doit y être compensée par une autre recette (art.&nbsp;40, selon la lecture qu'en fait l'Assemblée nationale). Au dépôt d'une proposition, l'Assemblée nationale admet toutefois qu'une charge soit compensée, l'article&nbsp;40 restant opposable ensuite. L'article&nbsp;40 ne vise pas les textes du Gouvernement.
2. **Qui l'inscrira à l'ordre du jour&nbsp;?** Le Gouvernement sur ses semaines prioritaires, une assemblée sur les siennes, un groupe d'opposition ou minoritaire sur son jour mensuel (art.&nbsp;48).
3. **Qui aura le dernier mot&nbsp;?** Les deux assemblées doivent s'accorder sur un même texte. Dans les conditions de l'article&nbsp;45, le Gouvernement peut toutefois demander à l'Assemblée nationale de statuer définitivement, sauf notamment pour une révision de la Constitution ou une loi organique relative au Sénat. Saisi avant la promulgation, le Conseil constitutionnel peut encore censurer tout ou partie du texte (art.&nbsp;61).

Une loi adoptée n'est pas encore une loi appliquée&nbsp;: la page [Une loi votée s'applique-t-elle tout de suite&nbsp;?](/une-loi-votee-s-applique-t-elle-tout-de-suite/) prend le relais. Et la page [Que peut décider le président seul&nbsp;?](/pouvoirs-du-president-de-la-republique/) traite de ce qu'il décide sans passer par la loi.

## Ce que cette page ne dit pas {#limites}

Elle ne mesure pas l'influence du Gouvernement sur les propositions de loi, ni celle du Parlement sur les projets&nbsp;: l'origine d'une loi n'est pas son contenu, et les amendements ne sont pas comptés. Elle ne relie pas le nombre d'engagements de responsabilité à la composition de l'Assemblée&nbsp;: une coïncidence de dates n'établit pas un lien. Elle ne dit pas ce que deviennent les propositions sans examen en séance, ni pourquoi elles n'y sont pas venues. Les décomptes de dépôts diffèrent de ceux des bulletins de l'Assemblée, sans rapprochement possible texte par texte&nbsp;: le constat sur les propositions restées sans examen vaut aussi après retrait de l'écart net entre les deux comptes. Elle ne compte ni les ordonnances budgétaires ni les lois référendaires.

{{< appel-livre slug="un-president-peut-il-tenir-ses-promesses" sur="Ce qu'il faut faire voter" avis="non" >}}
Cette page dit qui dépose les lois, qui les fait venir en séance, qui a le dernier mot et ce que permet l'article 49.3. Le livre suit neuf promesses écrites, datées et signées, le long de la chaîne qui va de la décision à son résultat&nbsp;: ce qu'un président décide dans sa propre chaîne de pouvoir, ce qu'il doit faire voter, ce qu'il doit négocier, et ce qui ne dépendra jamais de lui. Il ne donne aucun conseil de vote.
{{< /appel-livre >}}

## Questions fréquentes {#questions-frequentes}

{{< faq-visible >}}

## Sources {#sources}

<div class="paire">
<div>

**Assemblée nationale**, données ouvertes des dossiers législatifs des XIVe à XVIIe législatures (version du {{< ado-val "releve" >}})&nbsp;; bulletins statistiques annuels&nbsp;; fiches de synthèse n°&nbsp;64 «&nbsp;La mise en cause de la responsabilité du Gouvernement&nbsp;» et n°&nbsp;52 sur la recevabilité financière des initiatives parlementaires.

</div>
<div>

**Sénat**, base Dosleg (version du {{< ado-val "releve" >}})&nbsp;; rapport d'information n°&nbsp;802 (2025-2026) sur l'application des lois, p.&nbsp;44.

**Journal officiel**, données de la DILA&nbsp;; **Constitution**, art.&nbsp;11, 24, 39, 40, 44, 45, 46, 47, 47-1, 48, 49, 50, 61 et 89, lus sur Légifrance (API).

</div>
</div>

Les chiffres, les citations, les contrôles et les figures sont produits par un script unique. Il lit l'origine des lois, les propositions et les engagements dans les données de l'Assemblée nationale, du Sénat et du Journal officiel, et retrouve chaque citation mot pour mot dans son document archivé. Les dépôts comptés par les bulletins statistiques de l'Assemblée, publiés pour la plupart en image, sont transcrits à la main (un bulletin publié en texte a été lu par extraction, puis relu) et servent au test de sensibilité au retrait de l'écart net et au rapport des propositions aux projets&nbsp;; les engagements des bulletins, lus dans leur texte, servent de témoin. Le script s'arrête si une donnée ne remplit plus les conditions dont dépendent les principales phrases. **Télécharger les données** (licence CC BY 4.0)&nbsp;: [CSV](/promesses_adopter.csv), en format long&nbsp;; [JSON](/promesses_adopter.json), avec les définitions et le compte rendu des contrôles. Ce jeu est aussi archivé sur Zenodo, avec les six autres de la même série et leur note de méthode, sous un identifiant permanent à citer&nbsp;: [doi:10.5281/zenodo.23212664](https://doi.org/10.5281/zenodo.23212664), commun à toutes les versions, qui mène à la plus récente, celle du 12&nbsp;octobre 2026&nbsp;; les corrections apportées depuis n'y figurent pas encore.

{{< reutiliser figures="figures_adopter" jeu="promesses_adopter" sources="Assemblée nationale, Sénat (Dosleg), Journal officiel, Légifrance" donnees="L'origine des lois promulguées par législature, par nature et par session, les propositions de loi déposées à l'Assemblée et restées sans examen en séance, et les engagements de responsabilité de l'article 49, alinéa 3 ; le même contenu existe en CSV, en format long, lisible dans un tableur." >}}
Dans le champ étudié ({{< ado-val "champ" >}}), la part des lois promulguées issues d'une proposition déposée par un parlementaire est de {{< ado-val "Ppct14" >}}&nbsp;% sous la XIVe législature, {{< ado-val "Ppct15" >}}&nbsp;% sous la XVe (au moins {{< ado-val "Pminpct15" >}}&nbsp;% si l'on ne retient que les origines parlementaires confirmées par les données de l'Assemblée nationale et par celles du Sénat), {{< ado-val "Ppct16" >}}&nbsp;% sous la XVIe et {{< ado-val "Ppct17" >}}&nbsp;% sous la XVIIe en cours&nbsp;; toutes natures hors traités, la XVe passe sous la moitié ({{< ado-val "Ptotpct15" >}}&nbsp;%). Environ {{< ado-val "Zdix" >}} propositions de loi ordinaires sur dix déposées en premier lieu à l'Assemblée n'ont pas été examinées en séance avant la fin de leur législature, de la XIVe à la XVIe, d'après les données de l'Assemblée&nbsp;; le constat tient aussi après retrait de l'écart net entre ces données et ses bulletins statistiques. La responsabilité du Gouvernement a été engagée {{< ado-val "E16" >}} fois sous la XVIe législature au titre de l'article&nbsp;49, alinéa&nbsp;3, dont {{< ado-val "Efin16" >}} sur des projets de loi de finances ou de financement de la sécurité sociale.
{{< /reutiliser >}}
