---
title: "Les étudiants vont-ils plus mal que les autres jeunes ?"
description: "Dépression déclarée, traitements, patients hospitalisés, suicides : ce que les séries officielles disent de la santé mentale des étudiants et des autres jeunes. De 2019 à {etu.hosp_der}, le taux de jeunes femmes de 18 à 24 ans hospitalisées pour un geste auto-infligé a augmenté de {etu.hosp_f_var} %, celui des jeunes hommes de {etu.hosp_h_var} % ; chez les étudiants, l'épisode dépressif déclaré est passé de {etu.etu_2017} % à {etu.etu_2021} % de 2017 à 2021. Chez les 18-25 ans, la hausse estimée des étudiants est plus faible que celle des jeunes en emploi ou sans emploi ni formation (écart non testé) ; pour la dépression, nous n'avons trouvé aucune analyse nationale publiée qui compare leur évolution à âge et sexe égaux. Données Santé publique France, DREES, Assurance maladie, Eurostat, Insee, reprises et recalculées."
chapo: "La dépression déclarée a fortement augmenté chez les étudiants de 2017 à 2021, et les traitements comme le taux de jeunes hospitalisés pour un geste auto-infligé vont dans le même sens et indiquent une dégradation réelle dans cette classe d'âge. Mais cette dégradation touche d'abord les jeunes femmes, commence avant l'université et avant le covid, et elle ne se limite pas aux étudiants : dans la comparaison publiée par situation d'activité (18-25 ans, 2017-2021), la hausse estimée de la dépression déclarée est plus forte chez les jeunes en emploi ou sans emploi ni formation, sans que l'écart soit testé. En niveau, après ajustement sur l'âge et le sexe, les étudiants de 18 à 25 ans, élèves du secondaire compris, la déclarent plus souvent que les jeunes en emploi (Baromètres santé de 2005 à 2021)."
date: 2026-11-08
lastmod: 2026-12-16
journal:  # révisions qui changent la lecture de la page (registre interne, jamais affiché)
  - {date: 2026-11-08, texte: "Correction : la page disait qu'aucune comparaison nationale publiée ne répondait à la question du titre. Elle intègre Husky et coauteurs (2023), qui comparent l'évolution 2017-2021 des 18-25 ans par situation d'activité (hausse la plus faible chez les étudiants, écart non testé), et Melchior et coauteurs (2022), comparaison de niveau ajustée ; la question ouverte devient l'évolution à âge et sexe égaux ; CONFINS sur trois vagues (Macalli et coauteurs, 2021) ajouté (arbitrages PAGE_03 à PAGE_05)."}
  - {date: 2026-11-17, texte: "Correction : l'absence d'analyse publiée comparant l'évolution des étudiants et des autres jeunes à âge et sexe égaux vaut pour la dépression ; pour les idées et les tentatives de suicide, Husky et coauteurs (2024) l'ont faite (description, corps, limites, deux réponses fréquentes, résumé réutilisable, llms.txt). Aussi : l'Observatoire national du suicide observe la hausse « dès 2016 » ; « plus touchées » précisé indicateur par indicateur ; une réponse fréquente retrouve « écarts non testés ». Vérification contradictoire du 17/11/2026, correction anticipée sur le reste du lot (exception décidée par l'auteur)."}
  - {date: 2026-11-18, texte: "Mise à jour et corrections après relecture des sources : niveau 2024 du Baromètre de Santé publique France chez les personnes en études, donné sans comparaison avec 2021 ; parution du millésime 2025 de la dépense par étudiant (Depp), citée à côté de la série de la page ; champs territoriaux des sources ; demande à Santé publique France datée ; valeur 2018 des lycéens classée « calculée » dans le CSV ; recherche bibliographique refaite le 18 novembre 2026."}
og_title: "Les étudiants vont-ils plus mal que les autres jeunes ? Dépression, soins, hôpital — S. Lalut"
og_image: "images/og-etudiants-mal.jpg"
og_image_alt: "Carte de partage : « Les étudiants vont-ils plus mal que les autres jeunes ? » — deux courbes depuis 2012 : le taux de jeunes femmes de 18 à 24 ans hospitalisées pour un geste auto-infligé, en baisse jusqu'en 2014, à peu près plat jusqu'en 2017, puis en forte hausse, et celui des jeunes hommes, qui remonte après 2017, plus modérément."
# Troisième onglet du bloc « École, lycée et université », premier sur le supérieur. Recherche :
# D:\PRO\06_PROMOTION\RECHERCHE_MALAISE_ETUDIANT_2026-10-23 (note de l'auteur du 23/10, six contre-expertises arbitrées,
# sources relues dans leur document original le 06/11, texte v1 dans REDACTION\). Aucun chiffre saisi : jetons {etu.*} et
# shortcode etu-val (scripts/update_malaise_etudiant.py, extrait figé et empreintes dans scripts/sources_malaise_etudiant/).
# Français seulement : statistique et débat français, comme les pages voisines du bloc (exclusion déclarée).
lang_repli: "/en/resources/"  # pas de version anglaise (exclusion déclarée) : cible de l'onglet EN, partials/lang-cible.html
donnees: [malaise_etudiant]
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html) ; jetons résolus au build
  jeu: "malaise_etudiant"
  nom: "Santé mentale des étudiants et des jeunes : dépression déclarée, traitements, hospitalisations, suicides, dépense par étudiant"
  description: "Séries officielles reprises et recalculées : épisode dépressif déclaré par situation professionnelle (Santé publique France, 2010, 2017, 2021) et chez les 18-24 ans par sexe (2017, 2021), chez les 18-25 ans par situation d'activité (Husky et al., 2023), patients hospitalisés pour geste auto-infligé par âge et par sexe depuis 2012 (DREES), traitements antidépresseurs ou régulateurs de l'humeur des 20-24 ans (Assurance maladie), suicides des 20-24 ans (Eurostat, CépiDc), risque de dépression des lycéens (EnCLASS), dépense par étudiant en euros constants (Insee, compte de l'éducation), part des femmes parmi les étudiants et les non-étudiants de 18 à 24 ans et simulation de l'effet de composition."
  couverture_temporelle: "2010/2025"
  couverture_spatiale: "France"
  variables:
    - {nom: "Épisode dépressif caractérisé au cours des douze derniers mois", unite: "%", description: "déclaré, Baromètre santé ; étudiants, chômeurs, actifs occupés ; 18-24 ans par sexe ; 18-25 ans par situation d'activité (Husky et al., 2023)"}
    - {nom: "Patients hospitalisés pour geste auto-infligé", unite: "pour 100 000 habitants", description: "par sexe et classe d'âge, recalculés à partir des effectifs par âge détaillé"}
    - {nom: "Traitements antidépresseurs ou régulateurs de l'humeur", unite: "% de la population", description: "20-24 ans, par sexe, hors pathologies psychiatriques repérées"}
    - {nom: "Taux de suicide", unite: "pour 100 000 habitants", description: "20-24 ans, par sexe"}
    - {nom: "Risque important de dépression des lycéens", unite: "%", description: "EnCLASS, par sexe"}
    - {nom: "Dépense par étudiant", unite: "euros constants de 2024", description: "enseignement supérieur, et par filière en 2024"}
  sources:
    - "https://beh.santepubliquefrance.fr/beh/2023/2/pdf/2023_2_1.pdf"
    - "https://beh.santepubliquefrance.fr/beh/2025/14/pdf/2025_14.pdf"
    - "https://www.santepubliquefrance.fr/sites/default/files/cadic_files/documents/spf00006678.pdf"
    - "https://data.drees.solidarites-sante.gouv.fr/"
    - "https://data.ameli.fr/pages/data-pathologies/"
    - "https://ec.europa.eu/eurostat/databrowser/view/hlth_cd_acdr2/default/table"
    - "https://www.insee.fr/fr/statistiques/8612572"
  mots: ["santé mentale", "étudiants", "malaise étudiant", "dépression", "jeunes", "jeunes femmes", "geste auto-infligé", "tentative de suicide", "antidépresseurs", "lycéens", "université", "dépense par étudiant"]
  fichiers: ["malaise_etudiant.csv", "malaise_etudiant.json"]
  apropos: "santé mentale des étudiants et des jeunes en France"
faq:
  - question: "Les étudiants vont-ils plus mal que les autres jeunes ?"
    answer: "Cela dépend des jeunes auxquels on les compare, et de la question posée. De 2017 à 2021, la part des étudiants déclarant un épisode dépressif dans l'année est passée de {etu.etu_2017} % à {etu.etu_2021} %, la plus forte hausse estimée parmi les situations professionnelles de 18 à 75 ans publiées par Santé publique France ({etu.h_etu}, écarts non testés), mais ces groupes n'ont ni le même âge ni la même composition par sexe. Chez les 18-25 ans, la hausse estimée est plus faible chez les étudiants ({etu.hk_etu_h}) que chez les jeunes en emploi ({etu.hk_emp_h}) et ceux sans emploi ni formation ({etu.hk_neet_h}), sans test de l'écart entre ces hausses (Husky et coauteurs, 2023). En niveau, après ajustement, les étudiants déclarent plus souvent un épisode dépressif que les jeunes en emploi sur les Baromètres santé de 2005 à 2021, et présentent plus souvent des symptômes dépressifs dans l'enquête EPICOV de 2020-2021. Pour la dépression, nous n'avons trouvé aucune analyse nationale publiée qui compare l'évolution des étudiants et des autres jeunes à âge et sexe égaux ; pour les idées et les tentatives de suicide, Husky et coauteurs (2024) l'ont fait, sans montrer que l'évolution des étudiants soit plus défavorable que celle des autres jeunes."
  - question: "La santé mentale des jeunes s'est-elle vraiment dégradée, ou en parle-t-on davantage ?"
    answer: "Elle s'est dégradée : des indicateurs qui enregistrent des actes, et non des réponses à un questionnaire, vont dans le même sens. De 2019 à {etu.hosp_der}, le taux de jeunes femmes de 18 à 24 ans hospitalisées pour un geste auto-infligé a augmenté de {etu.hosp_f_var} % (données DREES, calcul de l'auteur) ; la part des femmes de 20 à 24 ans traitées par antidépresseurs ou régulateurs de l'humeur, hors pathologie psychiatrique repérée, est passée de {etu.ad_f_2017} % en 2017 à {etu.ad_f_2024} % en 2024 (Assurance maladie). Une partie de la hausse des déclarations peut toutefois tenir à une parole plus libre."
  - question: "Les jeunes femmes sont-elles plus touchées ?"
    answer: "Oui pour la dépression déclarée, les traitements et les hospitalisations pour un geste auto-infligé ; pour les suicides, plus rares chez elles, c'est la hausse de leur taux qui les distingue. Chez les 18-24 ans, l'épisode dépressif déclaré est passé de {etu.f1824_2017} % à {etu.f1824_2021} % chez les femmes entre 2017 et 2021, de {etu.h1824_2017} % à {etu.h1824_2021} % chez les hommes (Santé publique France, Baromètre santé). Le taux de jeunes femmes hospitalisées pour un geste auto-infligé a augmenté de {etu.hosp_f_var} % de 2019 à {etu.hosp_der}, celui des jeunes hommes de {etu.hosp_h_var} % (données DREES, calcul de l'auteur). Au lycée, {etu.lyc_f_2024} % des filles présentent un risque important de dépression en 2024, contre {etu.lyc_g_2024} % des garçons (EnCLASS)."
  - question: "Le malaise des étudiants vient-il du covid ?"
    answer: "Les séries disponibles ne le font pas commencer avec lui. La part des étudiants déclarant un épisode dépressif était déjà passée de {etu.etu_2010} % en 2010 à {etu.etu_2017} % en 2017 (Santé publique France, Baromètre santé, estimations dont l'écart n'est pas testé), et le taux de jeunes femmes hospitalisées pour un geste auto-infligé remonte dès 2018 (données DREES, calcul de l'auteur). La hausse s'accélère ensuite : un rôle amplificateur du confinement est plausible (une enquête en ligne auprès de volontaires trouve les étudiants plus souvent atteints de symptômes dépressifs que les non-étudiants pendant les confinements), mais ces séries n'en mesurent pas la part."
ressource:  # index /ressources/ (layouts/ressources/list.html)
  type: ["explicatif-causal", "quantitatif"]  # protocoles de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/les-etudiants-vont-ils-plus-mal.md"  # fiche de conception (regle 12)
  refonte: "2026-11-08"  # page de données nouvelle : née refondue (relecture phrase à phrase et contre-expertise du 08/11)
  bloc: "ecole"
  livres: ["la-societe-du-premier-coup"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 30
  nature: "Séries officielles reprises et recalculées (Santé publique France, DREES, Assurance maladie, Eurostat, Insee) ; six causes du débat confrontées aux données"
onglet:  # barre du dossier de son bloc (partials/barre-bloc.html, posée par le gabarit)
  long: "Les étudiants vont-ils plus mal que les autres jeunes ?"
  court: "Étudiants"
  role: "santé mentale, 18-24 ans"
---

{{< reutiliser-ancre >}}

<p class="donnees-ligne"><span class="badge-donnees">Données mises à jour le {{< etu-val "date_donnees" >}}</span> Santé publique France&nbsp;: Baromètre santé (BEH 2023 n°&nbsp;2 et 2025 n°&nbsp;14), EnCLASS 2024&nbsp;; DREES, patients hospitalisés pour geste auto-infligé depuis 2012&nbsp;; Assurance maladie, cartographie des pathologies&nbsp;; Eurostat (CépiDc-Inserm)&nbsp;; Insee, compte de l'éducation. Télécharger&nbsp;: <a href="/malaise_etudiant.csv">CSV</a> · <a href="/malaise_etudiant.json">JSON</a> · <a href="#sources">méthode</a></p>

## Le malaise déclaré est-il confirmé par les soins&nbsp;? {#malaise-confirme-par-les-soins}

<div class="figure-lecture">
<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/etudiants-hospit-m.svg" width="300" height="713">
    <img src="/img/etudiants-hospit.svg" alt="Deux courbes de 2012 à {{< etu-val "hosp_der" >}}, patients hospitalisés pour un geste auto-infligé, pour 100 000 habitants : femmes de 18 à 24 ans {{< etu-val "hosp_f_2012" >}} en 2012, {{< etu-val "hosp_f_2014" >}} en 2014, {{< etu-val "hosp_f_2017" >}} en 2017, {{< etu-val "hosp_f_2019" >}} en 2019, {{< etu-val "hosp_f_der" >}} en {{< etu-val "hosp_der" >}} ; hommes de 18 à 24 ans {{< etu-val "hosp_h_2012" >}} en 2012, {{< etu-val "hosp_h_2017" >}} en 2017, {{< etu-val "hosp_h_2019" >}} en 2019, {{< etu-val "hosp_h_der" >}} en {{< etu-val "hosp_der" >}}." width="720" height="389" loading="lazy">
  </picture>
  <figcaption>Patients hospitalisés pour un geste auto-infligé, 18-24 ans, par sexe (DREES, calcul de l'auteur).</figcaption>
</figure>
<div class="figure-lecture__texte">
<div class="resultat-phrase">

**Le résultat en une phrase.** De 2019 à {{< etu-val "hosp_der" >}}, le taux de jeunes femmes de 18 à 24 ans hospitalisées pour un geste auto-infligé a augmenté de {{< etu-val "hosp_f_var" >}}&nbsp;%, celui des jeunes hommes de {{< etu-val "hosp_h_var" >}}&nbsp;% (données DREES, calcul de l'auteur)&nbsp;: **les données de soins vont dans le même sens que les déclarations chez les jeunes adultes, d'abord chez les jeunes femmes&nbsp;; mais ces séries ne distinguent pas les étudiants des autres jeunes.**

</div>
</div>
</div>

Le Baromètre santé de Santé publique France suit l'épisode dépressif des étudiants&nbsp;: en 2021, {{< etu-val "etu_2021" >}}&nbsp;% des étudiants déclarent un épisode dépressif caractérisé (au moins deux semaines de tristesse ou de perte d'intérêt, avec d'autres symptômes et un retentissement sur la vie quotidienne) au cours des douze derniers mois, contre {{< etu-val "etu_2017" >}}&nbsp;% en 2017 et {{< etu-val "etu_2010" >}}&nbsp;% en 2010. Parmi les quatre situations professionnelles que le bulletin analyse, c'est chez eux que la hausse estimée est la plus forte&nbsp;: {{< etu-val "h_etu" >}} chez les étudiants, {{< etu-val "h_chom" >}} chez les chômeurs, {{< etu-val "h_actifs" >}} chez les actifs occupés et {{< etu-val "h_retr" >}} chez les retraités. Ces écarts ne sont pas testés&nbsp;: rien ne dit qu'ils dépassent l'incertitude de l'enquête.

Ce classement ne dit pas que les étudiants se dégradent plus que les autres jeunes. Chez l'ensemble des 18-24&nbsp;ans, étudiants compris, la part passe de {{< etu-val "t1824_2017" >}}&nbsp;% en 2017 à {{< etu-val "t1824_2021" >}}&nbsp;% en 2021 ({{< etu-val "t1824_hausse" >}})&nbsp;: une hausse plus forte, pour un niveau du même ordre en 2021 ({{< etu-val "etu_2021" >}}&nbsp;% chez les étudiants). Les deux groupes se recouvrent et n'ont pas les mêmes âges&nbsp;: on ne peut pas en conclure que les jeunes non étudiants se dégradent davantage, seulement que la «&nbsp;plus forte hausse&nbsp;» des étudiants ne vaut que parmi les situations professionnelles.

<div class="paire">
<div>

Une comparaison publiée, dans une même tranche d'âge, va dans le même sens. Sur les mêmes enquêtes, restreintes aux 18-25&nbsp;ans, Mathilde Husky et ses coauteurs, parmi lesquels deux auteurs du bulletin, comparent les jeunes selon leur situation d'activité. De 2017 à 2021, la part des étudiants déclarant un épisode dépressif passe de {{< etu-val "hk_etu_2017" >}}&nbsp;% à {{< etu-val "hk_etu_2021" >}}&nbsp;% ({{< etu-val "hk_etu_h" >}}), celle des jeunes en emploi de {{< etu-val "hk_emp_2017" >}}&nbsp;% à {{< etu-val "hk_emp_2021" >}}&nbsp;% ({{< etu-val "hk_emp_h" >}}), celle des jeunes sans emploi, ni études, ni formation de {{< etu-val "hk_neet_2017" >}}&nbsp;% à {{< etu-val "hk_neet_2021" >}}&nbsp;% ({{< etu-val "hk_neet_h" >}}). La hausse estimée des étudiants est la plus faible des trois.

</div>
<div>

**Cet ordre ne prouve pas que leur hausse ait été moindre.** L'article ne teste pas l'écart entre les trois hausses, et rien ne dit qu'il dépasse l'incertitude des mesures. Les «&nbsp;étudiants&nbsp;» de l'article comprennent en outre les élèves du secondaire de 18 à 25&nbsp;ans, quand le bulletin compare des étudiants de 18 à 75&nbsp;ans&nbsp;: âges et échantillons diffèrent, ce qui peut expliquer, avec l'aléa d'échantillon, des niveaux un peu différents ({{< etu-val "hk_etu_2021" >}}&nbsp;% contre {{< etu-val "etu_2021" >}}&nbsp;% en 2021).

</div>
</div>

Un questionnaire mesure ce que l'on déclare. Or déclarer plus n'est pas forcément souffrir plus&nbsp;: la parole sur la santé mentale a pu se libérer, et une partie de la hausse peut en venir. Pour savoir si quelque chose a changé au-delà des mots, il faut des indicateurs d'une autre nature, qui enregistrent des actes plutôt que des réponses.

Trois d'entre eux vont dans le même sens chez les jeunes adultes.

- **Ce que l'on soigne.** La part des jeunes femmes de 20 à 24 ans traitées par antidépresseurs ou régulateurs de l'humeur, hors pathologie psychiatrique repérée, passe de {{< etu-val "ad_f_2017" >}}&nbsp;% en 2017 à {{< etu-val "ad_f_2021" >}}&nbsp;% en 2021 puis à {{< etu-val "ad_f_2024" >}}&nbsp;% en 2024 (Assurance maladie). Pour l'ensemble des 20-24 ans, la hausse commence dès 2018, avant le covid.
- **Ce qui conduit à l'hôpital.** Les jeunes femmes de 18 à 24 ans hospitalisées pour un geste auto-infligé (tentative de suicide, automutilation) étaient {{< etu-val "hosp_f_2019" >}} pour 100&nbsp;000 en 2019&nbsp;; elles sont {{< etu-val "hosp_f_der" >}} en {{< etu-val "hosp_der" >}}, soit {{< etu-val "hosp_f_var" >}}&nbsp;% de plus (données DREES, calcul de l'auteur).
- **Ce qui est irréversible.** Les suicides de jeunes femmes de 20 à 24 ans restent rares, une centaine par an, mais leur taux a augmenté de {{< etu-val "sf_var" >}}&nbsp;% entre 2018-2019 et 2021-2023 (de {{< etu-val "sf_avant" >}} à {{< etu-val "sf_apres" >}} pour 100&nbsp;000&nbsp;; Eurostat, CépiDc-Inserm). Celui des hommes du même âge est resté à peu près stable ({{< etu-val "sm_var" >}}&nbsp;%). En 2024, {{< etu-val "s_n24" >}}&nbsp;décès contre {{< etu-val "s_n23" >}} l'année précédente&nbsp;: le niveau élevé se maintient, sans nouvelle hausse établie.

<div class="figure-lecture">
<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/etudiants-soins-m.svg" width="300" height="735">
    <img src="/img/etudiants-soins.svg" alt="Deux courbes de 2015 à 2024, part des 20-24 ans traités par antidépresseurs ou régulateurs de l'humeur, hors pathologie psychiatrique repérée, en pourcentage : femmes {{< etu-val "ad_f_2015" >}} en 2015, {{< etu-val "ad_f_2017" >}} en 2017, {{< etu-val "ad_f_2021" >}} en 2021, {{< etu-val "ad_f_2024" >}} en 2024 ; hommes {{< etu-val "ad_h_2015" >}} en 2015, {{< etu-val "ad_h_2017" >}} en 2017, {{< etu-val "ad_h_2021" >}} en 2021, {{< etu-val "ad_h_2024" >}} en 2024." width="720" height="389" loading="lazy">
  </picture>
  <figcaption>Traitements par antidépresseurs ou régulateurs de l'humeur, 20-24 ans, par sexe (Assurance maladie).</figcaption>
</figure>
<div class="figure-lecture__texte">

**Ces séries ne distinguent pas les étudiants des autres jeunes.** Elles indiquent qu'une dégradation réelle touche la tranche d'âge des étudiants&nbsp;; elles ne disent rien de leur situation propre.

</div>
</div>

Elles laissent aussi une part d'incertitude. Un traitement suppose l'accès à un médecin, et une hausse des prescriptions peut traduire un meilleur recours aux soins autant qu'une souffrance accrue. Une étude nationale des délivrances de psychotropes, qui trouve une hausse durable du nombre de jeunes de 19 à 25&nbsp;ans traités, plus forte chez les femmes, discute cette hypothèse et juge plus probable une hausse des symptômes (Lamer et coauteurs, 2024)&nbsp;; des données de délivrance ne permettent pas, à elles seules, de trancher entre les deux. Les trois indicateurs ne sont d'ailleurs pas indépendants&nbsp;: un même geste peut conduire à l'hôpital puis à un traitement. Leur accord montre que les changements ne se limitent pas aux réponses aux enquêtes&nbsp;; il ne mesure ni l'évolution de l'ensemble des troubles psychiques, ni la part de chaque cause.

Toutes les mesures ne montrent pas de hausse, enfin. Sur la même période, les enquêtes ne détectent pas de hausse significative, c'est-à-dire trop grande pour tenir au seul hasard de l'échantillon, des états anxieux chez les 18-75&nbsp;ans (Santé publique France, 2025). Le «&nbsp;malaise&nbsp;» n'est pas une grandeur unique&nbsp;: la dépression déclarée a augmenté, l'anxiété, mesurée par un autre instrument, n'a pas augmenté de façon significative.

## Qui connaît la plus forte dégradation&nbsp;? {#qui-se-degrade-le-plus}

Dans toutes les séries de cette page qui montrent une dégradation, les femmes se distinguent nettement des hommes. Un même modèle permet de situer l'écart de niveau entre femmes et hommes à côté de celui qui sépare les étudiants des jeunes en emploi&nbsp;: sur les Baromètres santé de 2005 à 2021 réunis, chez les 18-25&nbsp;ans, toutes choses égales dans le modèle (âge, vague d'enquête, situation, revenu, région, vie seule), le rapport de cotes (une mesure de l'écart entre deux groupes, qui vaut 1 quand ils ne diffèrent pas et ne se lit pas directement comme un pourcentage de plus) vaut {{< etu-val "hk_aor_f" >}} pour les femmes face aux hommes&nbsp;; à sexe égal, il vaut {{< etu-val "hk_aor_etu" >}} pour les étudiants face aux jeunes en emploi (Husky et coauteurs).

Chez les 18-24 ans, l'épisode dépressif déclaré passe de {{< etu-val "f1824_2017" >}}&nbsp;% à {{< etu-val "f1824_2021" >}}&nbsp;% chez les femmes entre 2017 et 2021 ({{< etu-val "f1824_hausse" >}}), de {{< etu-val "h1824_2017" >}}&nbsp;% à {{< etu-val "h1824_2021" >}}&nbsp;% chez les hommes ({{< etu-val "h1824_hausse" >}}). Le taux de jeunes femmes hospitalisées pour un geste auto-infligé a augmenté de {{< etu-val "hosp_f_var" >}}&nbsp;% de 2019 à {{< etu-val "hosp_der" >}}, celui des jeunes hommes de {{< etu-val "hosp_h_var" >}}&nbsp;% (de {{< etu-val "hosp_h_2019" >}} à {{< etu-val "hosp_h_der" >}} pour 100&nbsp;000). Même contraste sur les suicides et sur les traitements&nbsp;: chez les 20-24&nbsp;ans, la part des jeunes femmes sous antidépresseurs ou régulateurs de l'humeur passe de {{< etu-val "ad_f_2017" >}}&nbsp;% à {{< etu-val "ad_f_2024" >}}&nbsp;% de 2017 à 2024, celle des jeunes hommes de {{< etu-val "ad_h_2017" >}}&nbsp;% à {{< etu-val "ad_h_2024" >}}&nbsp;%.

Le calendrier diffère, lui aussi, selon l'âge et le sexe&nbsp;:

- le taux de **femmes de 18 à 24 ans** hospitalisées pour un geste auto-infligé baisse jusqu'en 2014, reste à peu près stable jusqu'en 2017, puis monte&nbsp;;
- celui des **filles de 15 à 17 ans** monte du milieu des années 2010 jusqu'en 2018, recule en 2019 et en 2020, puis bondit en 2021&nbsp;;
- celui des **jeunes hommes** remonte après 2017, mais beaucoup moins&nbsp;;
- celui des **femmes de 25 à 44 ans** baisse jusqu'en 2022 et ne remonte qu'à partir de 2023.

Le récit public réunit «&nbsp;les jeunes&nbsp;» dans une même crise, datée du covid. Les séries montrent des trajectoires distinctes, dont la plus marquée est celle des adolescentes et des jeunes femmes. Ce constat n'est pas propre à cette page&nbsp;: dans son rapport de 2025, l'Observatoire national du suicide observe la hausse des hospitalisations des adolescentes et des femmes de moins de 25&nbsp;ans «&nbsp;dès 2016&nbsp;»&nbsp;; la DREES, dans sa publication du 11&nbsp;mai 2026, qui s'appuie sur la même série hospitalière que nous, la rapproche des travaux sur la dégradation de la santé mentale des filles de 10 à 19&nbsp;ans «&nbsp;depuis le milieu des années 2010&nbsp;». Nos calculs vont dans le même sens.

## Le phénomène existe-t-il avant l'université&nbsp;? {#avant-l-universite}

La dégradation est visible avant l'entrée dans le supérieur&nbsp;: elle ne peut donc pas être attribuée aux seules études.

Chez les 15-17 ans, tous sexes confondus, le taux de patients hospitalisés pour un geste auto-infligé passe de {{< etu-val "hosp_t1517_2019" >}} à {{< etu-val "hosp_t1517_der" >}} pour 100&nbsp;000 entre 2019 et {{< etu-val "hosp_der" >}}. En 2025, la DREES compte {{< etu-val "hosp_f1019_2025" >}} patientes hospitalisées pour 100&nbsp;000 filles de 10 à 19 ans, davantage que chez les jeunes femmes de 18 à 24 ans la même année.

Les enquêtes auprès des lycéens disent la même chose sous une autre forme. La part des lycéens qui présentent un risque important de dépression (au moins sept symptômes sur les dix d'une échelle de repérage) passe de {{< etu-val "lyc_2022" >}}&nbsp;% en 2022 à {{< etu-val "lyc_2024" >}}&nbsp;% en 2024, après une première hausse d'environ deux points entre 2018 et 2022&nbsp;; chez les lycéennes, de {{< etu-val "lyc_f_2018" >}}&nbsp;% en 2018 à {{< etu-val "lyc_f_2024" >}}&nbsp;% en 2024, contre {{< etu-val "lyc_g_2024" >}}&nbsp;% chez les garçons en 2024 (Santé publique France, EnCLASS). Ce risque continue de croître alors que le bien-être déclaré remonte par rapport à 2022 ({{< etu-val "be_lycee" >}} au lycée)&nbsp;: là encore, le «&nbsp;malaise&nbsp;» n'est pas une grandeur unique.

<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/etudiants-lycee-m.svg" width="300" height="682">
    <img src="/img/etudiants-lycee.svg" alt="Deux séries reliées en tirets, enquêtes de 2018, 2022 et 2024, part des lycéens présentant un risque important de dépression, en pourcentage : lycéennes {{< etu-val "lyc_f_2018" >}} en 2018, {{< etu-val "lyc_f_2022" >}} en 2022, {{< etu-val "lyc_f_2024" >}} en 2024 ; lycéens (garçons) {{< etu-val "lyc_g_2018" >}} en 2018, {{< etu-val "lyc_g_2022" >}} en 2022, {{< etu-val "lyc_g_2024" >}} en 2024." width="720" height="375" loading="lazy">
  </picture>
  <figcaption>Risque important de dépression des lycéens, par sexe (Santé publique France, EnCLASS).</figcaption>
</figure>

Une détresse qui précède l'université ne disculpe pas l'université. Les études peuvent l'aggraver, la révéler ou l'atténuer, et ce que l'on observe chez les étudiants mêle ce qu'ils apportent de leur adolescence à ce que les études y ajoutent. Mais l'origine d'un trouble ne désigne pas le lieu du remède&nbsp;: un service de santé universitaire peut être utile pour une souffrance née au lycée.

## Les conditions sociales et d'études modifient-elles le risque&nbsp;? {#conditions-sociales-et-d-etudes}

La dépense par étudiant, mesure des moyens consacrés aux études, a reculé depuis 2009&nbsp;; deux conditions de vie, les difficultés financières et l'isolement, vont de pair avec la détresse. Ni le recul de la dépense ni ces associations ne suffisent à établir un effet causal de ces conditions sur la détresse.

- **Les moyens par étudiant.** En euros constants (corrigés de la hausse des prix), la dépense moyenne par étudiant culmine en 2009 ({{< etu-val "dep_2009" >}}&nbsp;€) et n'a plus retrouvé ce niveau depuis&nbsp;: {{< etu-val "dep_2024" >}}&nbsp;€ en 2024. Elle varie fortement selon les filières&nbsp;: {{< etu-val "dep_univ" >}}&nbsp;€ par étudiant à l'université contre {{< etu-val "dep_cpge" >}}&nbsp;€ en classe préparatoire en 2024 (Insee, d'après le compte de l'éducation de la Depp).
- **L'argent.** Dans les enquêtes de l'Observatoire de la vie étudiante, les difficultés financières vont de pair avec une détresse plus fréquente.
- **L'isolement.** Pendant le premier confinement, dans l'étude CONFINS, menée en ligne au printemps 2020 auprès de volontaires, les étudiants présentaient plus souvent des symptômes dépressifs que les non-étudiants, plus âgés, après ajustement (rapport de cotes {{< etu-val "confins_or" >}}).

Ces associations ne font pas une cause. La précarité peut entraîner la détresse&nbsp;; la détresse peut aussi faire échouer ou abandonner les études, et ceux qui vont le plus mal sortent alors de la population observée. CONFINS ne représente pas l'ensemble des jeunes, et cette analyse ne couvre qu'un moment, le premier confinement. Une autre analyse de la même enquête, sur trois vagues de mars 2020 à janvier 2021, trouve les étudiants plus souvent atteints de symptômes dépressifs que les non-étudiants, surtout pendant les deux confinements (rapports de cotes {{< etu-val "mac_c1" >}} puis {{< etu-val "mac_c2" >}})&nbsp;; ses auteurs y voient un effet plus fort des restrictions sur les étudiants, lecture qu'un échantillon en ligne non représentatif ne permet ni d'étendre à l'ensemble des jeunes, ni de traduire en part de la dégradation nationale.

Enfin, la dépense par étudiant recule depuis 2009, et l'estimation de la dépression déclarée des étudiants passe déjà de {{< etu-val "etu_2010" >}}&nbsp;% en 2010 à {{< etu-val "etu_2017" >}}&nbsp;% en 2017, hausse que le bulletin ne teste pas&nbsp;: les deux calendriers se recouvrent. Le taux de jeunes femmes hospitalisées, qui compte toutes les jeunes femmes, étudiantes ou non, ne remonte en revanche qu'à partir de 2018. Le calendrier ne permet donc ni d'établir ni d'écarter un lien.

## Que reste-t-il de spécifiquement étudiant&nbsp;? {#specifiquement-etudiant}

**C'est la question du titre, et elle en contient deux**&nbsp;: un niveau (les étudiants souffrent-ils davantage que les autres jeunes&nbsp;?) et une évolution (leur situation s'est-elle davantage dégradée&nbsp;?). Des comparaisons nationales existent, mais elles ne répondent pas toutes à la même question.

**Sur le niveau, les comparaisons nationales placent les étudiants au-dessus des jeunes en emploi&nbsp;; dans les Baromètres santé, les jeunes sans emploi ni formation sont plus haut encore.** Sur les Baromètres santé de 2005 à 2021 réunis, chez les 18-25&nbsp;ans, l'épisode dépressif caractérisé (questionnaire CIDI-SF) est plus fréquent chez les étudiants que chez les jeunes en emploi, à âge, sexe, vague, revenu et région égaux, en tenant compte aussi du fait de vivre seul (rapport de cotes {{< etu-val "hk_aor_etu" >}}, intervalle de confiance, la marge d'incertitude de l'estimation, de {{< etu-val "hk_aor_etu_bas" >}} à {{< etu-val "hk_aor_etu_haut" >}}), et plus encore chez les jeunes sans emploi ni formation ({{< etu-val "hk_aor_neet" >}})&nbsp;; ces «&nbsp;étudiants&nbsp;» comprennent les élèves du secondaire. Dans l'analyse de la cohorte EPICOV limitée aux 18-30&nbsp;ans (2020-2021, échantillon représentatif), les étudiants présentent plus souvent des symptômes dépressifs (questionnaire PHQ-9) que les jeunes en emploi après ajustement (rapport de cotes {{< etu-val "mel_or" >}}, de {{< etu-val "mel_ic_bas" >}} à {{< etu-val "mel_ic_haut" >}})&nbsp;; l'association est significative chez les hommes ({{< etu-val "mel_or_h" >}}), pas chez les femmes ({{< etu-val "mel_or_f" >}}), sans que les auteurs établissent une différence entre les deux. CONFINS, en ligne au printemps 2020, va dans le même sens. En 2005, une enquête menée dans quatre régions ne trouvait pas de différence significative de dépression majeure entre étudiants du supérieur, élèves et apprentis, jeunes actifs et jeunes sans emploi ni formation de 18 à 24&nbsp;ans.

**Sur l'évolution, la comparaison publiée ne confirme pas le récit courant.** De 2017 à 2021, chez les 18-25&nbsp;ans, la hausse estimée est plus faible chez les étudiants ({{< etu-val "hk_etu_h" >}}) que chez les jeunes en emploi ({{< etu-val "hk_emp_h" >}}) et ceux sans emploi ni formation ({{< etu-val "hk_neet_h" >}}). L'écart entre ces hausses n'est pas testé, et les groupes ne sont comparés ni à âge détaillé ni à sexe égal.

Ce qui reste à établir est donc plus précis&nbsp;: à âge et sexe égaux, le fait d'étudier va-t-il de pair avec une dégradation plus forte, ou plus faible&nbsp;? Pour la dépression, nous n'avons trouvé aucune analyse nationale publiée de l'évolution qui compare étudiants et non-étudiants à âge et sexe égaux (recherche bibliographique du 18&nbsp;novembre 2026). Pour les idées suicidaires et les tentatives de suicide, Husky et coauteurs (2024) l'ont fait sur les Baromètres santé de 2000 à 2021&nbsp;: l'évolution des idées suicidaires y diffère significativement selon la situation d'activité, avec une forte hausse chez les jeunes sans emploi ni formation, aucune évolution significative chez les jeunes en emploi et, chez les étudiants, une courbe en U, avec une estimation plus basse en 2021 qu'en 2000, sans que la baisse soit significative&nbsp;; pour les tentatives, l'écart entre situations n'est pas significatif. Nous avons demandé cette analyse, pour la dépression, à Santé publique France (demande en cours au 18&nbsp;novembre 2026).

### Ce que change la composition des populations {#composition-des-populations}

On peut au moins estimer ce que produirait le seul écart de composition par sexe.

Parmi les 18-24 ans, la part des femmes est plus élevée chez les étudiants que chez les non-étudiants&nbsp;: de {{< etu-val "comp_ecart_2017" >}} en 2017, de {{< etu-val "comp_ecart_2021" >}} en 2021 (Eurostat). Or la dépression déclarée a progressé davantage, en points, chez les jeunes femmes. Supposons qu'à chaque date, étudiants et non-étudiants du même sexe déclarent un épisode dépressif dans la même proportion&nbsp;: la seule différence de composition rendrait alors, de 2017 à 2021, la hausse des étudiants supérieure d'environ **{{< etu-val "comp_sim" >}}** à celle des non-étudiants.

C'est une simulation, pas une mesure&nbsp;: elle décrit l'effet de la composition dans ce scénario et ne dit pas quelle part de l'écart réel tient au sexe.

La comparaison publiée ne se lit pas directement avec cet étalon, qui porte sur l'ensemble des non-étudiants. Les étudiants de cette comparaison sont plus souvent des femmes que les jeunes en emploi, et moins que les jeunes sans emploi ni formation ({{< etu-val "hk_pf_etu" >}}&nbsp;%, {{< etu-val "hk_pf_emp" >}}&nbsp;% et {{< etu-val "hk_pf_neet" >}}&nbsp;%, toutes vagues de 2005 à 2021 réunies). Si ces proportions étaient restées stables, la composition par sexe aurait joué dans le sens d'une hausse plus forte des étudiants face aux jeunes en emploi, alors que l'estimation publiée place leur hausse au-dessous de celle de ces jeunes, et dans le sens de l'écart observé face aux jeunes sans emploi ni formation. Ces proportions portent sur toutes les vagues&nbsp;: elles ne permettent pas d'estimer cet effet pour la seule période 2017-2021, et l'écart entre les hausses n'est pas testé.

<details class="repli"><summary>Comment lire une comparaison des étudiants et des non-étudiants&nbsp;: les deux étalons</summary>

La simulation sert d'étalon à une seule comparaison, celle des étudiants et des non-étudiants **de 18 à 24 ans, sexes confondus**&nbsp;:

| Si, chez les 18-24 ans et sexes confondus, l'écart de hausse 2017-2021 entre étudiants et non-étudiants est… | … on pourra dire |
|---|---|
| proche de {{< etu-val "comp_sim" >}} | il est compatible avec le seul effet de la composition par sexe, sans prouver qu'il n'y ait rien d'autre |
| nettement supérieur, au-delà de son incertitude | la composition par sexe ne suffit pas&nbsp;; d'autres différences sont à chercher (âge détaillé, origine sociale, argent, logement, conditions d'études) |
| nettement inférieur ou négatif, au-delà de son incertitude | d'autres différences pourraient jouer en sens inverse |

À âge **et** sexe égaux, la composition par sexe est neutralisée par construction&nbsp;: l'étalon devient zéro. Un écart positif ou négatif y serait une association avec le fait d'étudier, qui ne prouverait pas que l'université en soit la cause&nbsp;; un écart proche de zéro signifierait seulement qu'aucune différence nette n'apparaît. Dans l'une et l'autre comparaison, l'écart observé se lira avec son intervalle de confiance&nbsp;: sur des sous-échantillons d'enquête, l'incertitude d'une différence de hausses peut dépasser largement ces étalons&nbsp;: dans la comparaison publiée, chaque hausse n'est connue qu'à plusieurs points près. Même ajustée, une comparaison entre étudiants et non-étudiants reste descriptive&nbsp;: les deux groupes ne sont pas tirés au hasard, et une absence d'écart ne disculperait pas l'université, puisque ses effets protecteurs et ses effets néfastes peuvent se compenser.

</details>

## Les six causes du récit courant, à l'épreuve {#six-causes-a-l-epreuve}

Six explications reviennent souvent dans le débat, empilées en un même récit&nbsp;: la massification de l'université depuis 1985 sans moyens à la hauteur&nbsp;; des réformes qui fragmentent les études&nbsp;; le smartphone&nbsp;; le covid&nbsp;; l'inflation et le coût du logement&nbsp;; l'absence de perspectives. Son contre-récit en fait un malaise de génération, sans rapport avec l'université. Une dégradation commune à toute une génération n'exclut pourtant pas un effet propre aux études. Chaque explication passe par la même grille, et aucune n'y trouve de preuve causale.

| Cause invoquée | Ce qui concorde | Ce qui l'affaiblit ou l'affaiblirait | Ce que l'on peut dire |
|---|---|---|---|
| Massification sans moyens | dépense par étudiant en recul depuis 2009 | chez les 18-25&nbsp;ans, les hausses estimées de 2017 à 2021 sont plus fortes, chacune, chez les jeunes en emploi et chez les jeunes sans emploi ni formation que chez les étudiants (écarts non testés)&nbsp;: ce résultat n'appuie pas une explication exclusivement universitaire, sans exclure une contribution des conditions d'études | une transformation documentée, dont la contribution au malaise n'est pas mesurée |
| Réformes des études | non examiné ici | non examiné ici | les indicateurs retenus ici ne permettent pas d'évaluer leur contribution |
| Smartphone et réseaux sociaux | dégradation visible au lycée, plus forte chez les filles | dans une étude observationnelle anglaise, les établissements qui restreignent le téléphone n'ont pas un meilleur bien-être moyen (SMART Schools, 2025)&nbsp;: une politique évaluée, pas les usages | un effet possible de certaines pratiques, non un facteur établi |
| Covid et confinement | accélération après 2020&nbsp;; en 2020-2021, symptômes dépressifs plus fréquents chez les étudiants que chez les jeunes en emploi (EPICOV, 18-30&nbsp;ans) et que chez les non-étudiants, plus âgés, surtout pendant les confinements (CONFINS, enquête en ligne auprès de volontaires) | la hausse commence avant le covid, dans les séries d'hospitalisation des jeunes femmes et des adolescentes | pas l'origine&nbsp;; un rôle d'accélérateur plausible, non mesuré |
| Inflation et logement | précarité associée à la détresse | la forte inflation date de 2022, après la hausse de 2017-2021 | la forte inflation de 2022 ne peut pas expliquer la hausse mesurée jusqu'en 2021&nbsp;; le logement et les difficultés financières antérieures ne sont pas mesurés ici |
| Absence de perspectives | non examiné ici | non examiné ici | non mesuré par ces sources |
| Malaise de génération (contre-récit) | dégradation aussi chez les autres jeunes, lycéens compris&nbsp;; dans la comparaison publiée par situation d'activité, hausse estimée des étudiants de 18 à 25&nbsp;ans inférieure à celles des jeunes en emploi et des jeunes sans emploi ni formation (2017-2021, écarts non testés) | un écart propre aux étudiants à âge et sexe égaux | plausible, non démontré&nbsp;; une comparaison à âge et sexe égaux éclairerait le récit et le contre-récit, sans les départager à elle seule |

## Juger les politiques sur leurs effets {#juger-les-politiques}

Une souffrance qui touche toute une génération n'interdit pas d'agir à l'université, où se trouvent une partie de ces jeunes et des services capables de les recevoir. Mais l'utilité d'une mesure ne se déduit pas de l'origine du trouble&nbsp;: repas à 1&nbsp;€, aide psychologique, restrictions du téléphone se jugent sur leurs effets mesurés, question distincte de celle que traite cette page.

## Ce que ces données ne disent pas {#limites}

- **Pour la dépression, nous n'avons trouvé aucune comparaison nationale publiée de l'évolution qui ajuste à la fois l'âge et le sexe et teste l'écart entre étudiants et non-étudiants** (recherche du 18&nbsp;novembre 2026). Celle qui existe, par situation d'activité chez les 18-25&nbsp;ans, est descriptive. Pour les idées et les tentatives de suicide, cette comparaison a été publiée (Husky et coauteurs, 2024)&nbsp;: elle ne montre pas que l'évolution des étudiants soit plus défavorable que celle des autres jeunes.
- **Les séries de soins et d'hospitalisation ignorent le statut d'étudiant.** Le [programme de travail 2025](https://www.cnis.fr/wp-content/uploads/2025/02/programme-de-la-statistique-publique-2025-commission-services-publics-et-services-aux-publics-3.pdf#page=18) publié par le Cnis mentionne un projet d'appariement destiné à mieux connaître la santé des étudiants à partir du Système national des données de santé (p.&nbsp;18). Une question reste ouverte&nbsp;: à âge et sexe égaux, les étudiants et les autres jeunes recourent-ils différemment aux soins&nbsp;? Par ailleurs, les suicides comptés à partir de 2018 ne se comparent pas à ceux d'avant&nbsp;: deux changements du recueil intervenus cette année-là, dont un nouveau certificat de décès, l'ont amélioré.
- **Le Baromètre santé de 2024 a changé de méthode** (nouvel échantillon, collecte en partie par internet)&nbsp;: Santé publique France invite à en interpréter les évolutions avec précaution et n'a pas encore publié celle de la dépression depuis 2021, où s'arrête ici la série déclarative. Son niveau de 2024 ne se compare pas directement à celui de 2021, la méthode ayant changé&nbsp;: {{< etu-val "bs24_etu" >}}&nbsp;% des personnes en études déclarent avoir vécu un épisode dépressif caractérisé au cours des douze derniers mois (intervalle de confiance à 95&nbsp;%&nbsp;: {{< etu-val "bs24_ic_bas" >}} à {{< etu-val "bs24_ic_haut" >}}&nbsp;%), parmi les 18-79&nbsp;ans de France hexagonale et de quatre départements d'outre-mer.
- **Les enquêtes de l'Observatoire de la vie étudiante ne forment pas une série homogène**&nbsp;: aucune évolution n'est calculée à partir d'elles.
- **Ce que l'on déclare, ce que l'on soigne et ce qui conduit à l'hôpital** mesurent trois réalités distinctes&nbsp;: leur accord indique que la dégradation ne tient pas seulement à un changement des réponses aux enquêtes, sans en mesurer l'ampleur.

<aside class="encadre">

**Une hypothèse de l'auteur, non testée sur ces données.** Dans le working paper [AWP-08](/awp/awp-08/), l'économiste Stéphane Lalut propose de lire aussi les inégalités à travers ce qu'il appelle la [réversibilité sociale](/reversibilite-sociale/)&nbsp;: ce qu'une personne peut se permettre de rater sans fermer durablement son avenir. L'auteur en tire une hypothèse&nbsp;: si l'échec devient moins réversible, l'enjeu de chaque épreuve monte, et avec lui l'angoisse de la performance. C'est une hypothèse réfutable.

</aside>

## Questions fréquentes {#questions}

{{< faq-visible colonnes="2" >}}

{{< appel-livre slug="la-societe-du-premier-coup" sur="Ce qu'une année ratée coûte dépend de qui la rate" avis="non" >}}
Cette page mesure une souffrance&nbsp;; elle ne dit pas ce que coûte, pour un étudiant, un échec d'études. Un échec n'a pas le même coût selon qu'on peut recommencer ou non&nbsp;: pourquoi certains disposent-ils de plusieurs chances quand d'autres jouent leur avenir dès la première tentative&nbsp;? C'est cette inégalité qu'explore le livre.
{{< /appel-livre >}}

## D'où viennent ces chiffres {#sources}

Santé publique France (Baromètre santé, EnCLASS), DREES, Assurance maladie, Eurostat (CépiDc-Inserm) et Insee (compte de l'éducation de la Depp)&nbsp;: chaque série, son champ, ses ruptures et la manière dont la page la reprend sont détaillés ci-dessous.

<details class="repli"><summary>Le détail des sources et de la méthode</summary>

**Dépression et anxiété déclarées.** Santé publique France, Baromètre santé&nbsp;: [BEH 2023 n°&nbsp;2](https://beh.santepubliquefrance.fr/beh/2023/2/pdf/2023_2_1.pdf) (Léon, du Roscoät, Beck), épisode dépressif caractérisé au cours des douze derniers mois (questionnaire CIDI-SF), 18-75&nbsp;ans, France métropolitaine, 2017 et 2021, par situation professionnelle et par sexe et âge&nbsp;; le niveau des étudiants en 2017 est lu sur la figure&nbsp;3 et contrôlé, à l'arrondi près, par l'écart que publie le texte («&nbsp;+7&nbsp;points&nbsp;»)&nbsp;; ceux de 2010 et de 2021 sont dans le texte. États anxieux&nbsp;: [BEH 2025 n°&nbsp;14](https://beh.santepubliquefrance.fr/beh/2025/14/pdf/2025_14.pdf) (échelle HAD&nbsp;; France hexagonale). Le Baromètre de 2024 ([«&nbsp;Épisodes dépressifs&nbsp;: prévalence et recours aux soins&nbsp;»](https://www.santepubliquefrance.fr/sites/default/files/cadic_files/documents/spf00006265.pdf), décembre 2025, tableau&nbsp;1&nbsp;; 18-79&nbsp;ans, France hexagonale, Guadeloupe, Martinique, Guyane et La Réunion), dont la méthode a changé, n'est pas comparé à celui de 2021.

**Lycéens.** Santé publique France, [EnCLASS 2024](https://www.santepubliquefrance.fr/sites/default/files/cadic_files/documents/spf00006678.pdf) (*Le point sur*, 2&nbsp;juin 2026)&nbsp;: risque important de dépression des lycéens de France hexagonale, 2018, 2022 et 2024, par sexe, et bien-être déclaré.

**Patients hospitalisés.** DREES, patients hospitalisés pour geste auto-infligé depuis 2012, France entière (PMSI, médecine, chirurgie, obstétrique, donc ni les passages aux urgences sans hospitalisation, ni les séjours en psychiatrie)&nbsp;: taux recalculés pour chaque classe d'âge à partir des effectifs et des populations par âge détaillé. Témoin&nbsp;: les trois chiffres de la publication de la DREES du 11&nbsp;mai 2026 (filles de 10 à 19&nbsp;ans en 2025, femmes de 10 à 29&nbsp;ans en 2012 et en 2025), retrouvés à l'unité (la note de la DREES date de 2024 la troisième valeur, que son propre jeu de données donne pour 2025).

**Traitements.** Assurance maladie, cartographie des pathologies et des dépenses (effectifs)&nbsp;: traitements antidépresseurs et régulateurs de l'humeur dits «&nbsp;hors pathologies&nbsp;» (au moins trois délivrances&nbsp;; sont exclues les personnes ayant un diagnostic psychiatrique repéré par une hospitalisation ou une affection de longue durée récente, selon la méthode de l'Assurance maladie), 20-24&nbsp;ans, par sexe, France entière.

**Suicides.** Eurostat, causes de décès (CépiDc-Inserm)&nbsp;: taux de décès par suicide des 20-24&nbsp;ans résidant en France, par sexe, moyennes 2018-2019 et 2021-2023 (2018&nbsp;: changements du recueil, dont un nouveau certificat de décès)&nbsp;; décès de jeunes femmes de 20 à 24&nbsp;ans survenus en France, 2023 et 2024, un décompte distinct qui ne prolonge pas les taux. «&nbsp;Sans nouvelle hausse établie&nbsp;»&nbsp;: l'écart entre 2023 et 2024 reste inférieur à deux fois l'écart type d'une différence de deux comptages.

**Dépense par étudiant.** Insee, [«&nbsp;Dépenses d'éducation&nbsp;»](https://www.insee.fr/fr/statistiques/8612572), d'après le compte de l'éducation de la Depp&nbsp;: dépense moyenne par étudiant du supérieur en euros constants de 2024, et par filière en 2024 (données 2024 provisoires&nbsp;; champ&nbsp;: France). La Depp a publié en septembre 2026 le millésime suivant ([*Note d'information* n°&nbsp;26.42](https://www.education.gouv.fr/sites/default/files/document/educationnationaledepp-ni-2026-42pdf-520993.pdf), données 2025 provisoires)&nbsp;: {{< etu-val "dep25_ens" >}}&nbsp;€ par étudiant en 2025, apprentis compris, en recul de {{< etu-val "dep25_evol" >}}&nbsp;% en prix constants sur un an&nbsp;; la page n'en reprend pas encore la série, exprimée en euros de 2025. Le site du SIES, qui publie la même série, était indisponible lors de la relecture.

**Composition.** Eurostat, effectifs inscrits dans l'enseignement supérieur et population, 18-24&nbsp;ans, par sexe&nbsp;: part des femmes parmi les étudiants et parmi les non-étudiants. Simulation&nbsp;: l'écart de hausse qu'aurait produit la seule composition par sexe si, à chaque date, étudiants et non-étudiants du même sexe déclaraient un épisode dépressif dans la même proportion. Il se calcule comme la différence, entre 2021 et 2017, de (f<sub>E</sub>&nbsp;−&nbsp;f<sub>N</sub>)&nbsp;×&nbsp;(p<sub>F</sub>&nbsp;−&nbsp;p<sub>H</sub>), où f est la part des femmes parmi les étudiants (E) et les non-étudiants (N), et p la part des femmes (F) et des hommes (H) de 18 à 24&nbsp;ans déclarant un épisode dépressif&nbsp;; l'élargissement de l'écart de composition entre donc dans le calcul. Selon le champ et l'alignement des années, le résultat va de {{< etu-val "comp_min" >}} à {{< etu-val "comp_max" >}}&nbsp;point.

**Comparaisons par situation d'activité.** Husky, Léon, du&nbsp;Roscoät et Vasiliadis (*Journal of Affective Disorders*, 2023, [texte intégral](https://hal.science/hal-04583212))&nbsp;: Baromètres santé 2005, 2010, 2017 et 2021 réunis, 18-25&nbsp;ans (7&nbsp;556 répondants), épisode dépressif caractérisé (CIDI-SF), étudiants (élèves du secondaire compris), jeunes en emploi et jeunes sans emploi, ni études, ni formation&nbsp;; les valeurs de 2017 et 2021 sont lues dans le texte, les rapports de cotes ajustés dans son tableau&nbsp;3 (vagues réunies), les hausses en sont calculées, et l'article ne teste pas l'écart entre elles. Melchior et coauteurs (*Frontiers in Public Health*, 2022)&nbsp;: cohorte EPICOV, échantillon national représentatif, 18-30&nbsp;ans, 2020-2021 (questionnaire PHQ-9), modèles ajustés et pondérés, référence&nbsp;: jeunes en emploi, participants ayant un trouble psychique antérieur exclus. Kovess-Masfety et coauteurs (*BMC Psychology*, 2016)&nbsp;: enquête téléphonique de 2005 dans quatre régions, 18-24&nbsp;ans, quatre groupes (étudiants du supérieur, élèves et apprentis, actifs, ni en emploi ni en formation), analyses par sexe.

**Études citées.** CONFINS (*BMJ Open*, 2021), enquête en ligne pendant le premier confinement (questionnaire PHQ-9), sans représentativité nationale, et Macalli et coauteurs (*Scientific Reports*, 2021), même enquête, trois vagues de mars 2020 à janvier 2021&nbsp;; Lamer et coauteurs (*BMC Medicine*, 2024), délivrances de psychotropes en pharmacie de 2015 à 2022 par âge et par sexe&nbsp;; Observatoire national du suicide, 6<sup>e</sup>&nbsp;rapport (février 2025)&nbsp;; étude SMART Schools (2025), sur les politiques scolaires de restriction du téléphone&nbsp;; Observatoire de la vie étudiante, *OVE Infos* n°&nbsp;42 (2020), sur les difficultés financières et la détresse psychologique.

Les chiffres de cette page sont de trois sortes. Près de la moitié sont **lus par un script** dans les données publiées (DREES, Assurance maladie, Eurostat, Insee), dont les extractions sont archivées avec leurs empreintes&nbsp;; les taux de la DREES sont recalculés par le script qui produit les données de la page. Ceux de Santé publique France sont **transcrits** des bulletins et vérifiés, lors de l'extraction, par la présence de leur phrase dans le document archivé, sauf le niveau des étudiants en 2017, lu sur une figure du bulletin et contrôlé, à l'arrondi près, par l'écart que le bulletin publie, et trois valeurs d'EnCLASS (lycéennes en 2018 et en 2022, lycéens en 2018), lues sur une figure de la publication&nbsp;; ceux de Husky et coauteurs le sont de même dans l'article archivé. Les rapports de cotes de CONFINS et d'EPICOV sont **cités**. Le script qui produit les données de la page s'arrête si une donnée ne remplit plus les conditions dont dépendent les principales phrases.

</details>

{{< reutiliser figures="figures_etudiants" jeu="malaise_etudiant" sources="Santé publique France, DREES, Assurance maladie, Eurostat et CépiDc-Inserm, Insee et Depp" donnees="Épisode dépressif déclaré par situation professionnelle, chez les 18-24 ans par sexe et chez les 18-25 ans par situation d'activité (Husky et al., 2023), patients hospitalisés pour geste auto-infligé par âge et par sexe depuis 2012, traitements antidépresseurs ou régulateurs de l'humeur des 20-24 ans, suicides des 20-24 ans, risque de dépression des lycéens, dépense par étudiant, composition par sexe des 18-24 ans ; les séries principales existent aussi en CSV, au format long." >}}
De 2017 à 2021, la hausse estimée de la dépression déclarée a été plus forte chez les étudiants que dans les autres situations professionnelles analysées par Santé publique France (18-75&nbsp;ans, écarts non testés)&nbsp;; chez les 18-25 ans, la hausse estimée est toutefois plus faible chez eux que chez les jeunes en emploi ou sans emploi ni formation (écart non testé). Des indicateurs non déclaratifs indiquent aussi une dégradation chez les jeunes, qui touche d'abord les jeunes femmes, commence avant le covid et apparaît dès le lycée. La dégradation observée chez les étudiants touche aussi d'autres jeunes&nbsp;; l'existence et l'ampleur d'une dégradation propre aux études restent à établir, à âge et sexe égaux, et pour la dépression nous n'avons trouvé aucune analyse nationale publiée qui le fasse.
{{< /reutiliser >}}
