---
title: "How can we tell whether a promise was kept?"
url: /en/how-can-we-tell-whether-a-promise-was-kept/
description: "Judging \"bringing unemployment down\" in France: ILO unemployment and category A registrants at France Travail count only partly the same people, and the rule for counting registrants changed in 2022, late 2024 and 2025. Insee estimate, Dares series, open data."
chapo: "Two accurate figures can tell two different stories. In 2024, according to Insee, the French statistics institute, only {mes.p_a}% of registrants at France Travail, the public employment service, in category A (no work during the month and required to look for work) are unemployed in the sense of the International Labour Organization (ILO). Most of the others are without a job too. And the rule for counting registrants changed in 2022, at the end of 2024 and in 2025, pushing the count sometimes down, sometimes up: no registrant series consistent over the whole five-year term is announced for the 2027 election. The National Council for Statistical Information (Cnis) proposed as early as 2008 to make ILO unemployment, which Insee measures through a survey, the reference indicator of cyclical changes in unemployment; even so, what is observed must be distinguished from what public action has produced."
date: 2026-10-06
lastmod: 2026-12-14
# English version of tab 5 of the "Presidential promises" dossier (FR: content/comment-savoir-si-une-promesse-est-tenue/_index.md).
# Same tokens, same keys: values come from the affichage_en block of data/promesses_mesurer.json
# (scripts/update_promesses_mesurer.py), whose guards cover both languages. French texts are quoted in our translation
# (the French originals are in the French page and in the JSON); the numbers of each translation are checked against
# the original (guard M7).
journal:  # révisions qui changent la lecture de la page
  - {date: 2026-12-14, texte: "Revision: category A series adjusted for the sanctions decree; decision of the French Official Statistics Authority of 2 July 2026 and the back-calculation timetable; \"hybrid\" updating and removals; the Cnis reference (2008); comparison with Germany and the United Kingdom."}
  - {date: 2026-11-24, texte: "Clarification: the Dares series is named in full, 'excluding RSA recipients and young people in programmes', in the text and in the description of the dataset, which wrongly referred to 'groups registered automatically' (people followed by Cap emploi, also registered automatically, remain in this series)."}
  - {date: 2026-11-18, texte: "Corrections after a review of the sources: the page cites INSEE's estimate of 10 November 2026 (Informations rapides No. 270: the full-employment act explains less than half of the rise), which replaces August's; the 2021 overhaul of the Labour Force Survey is no longer given as a cause of the gap's movements, INSEE having corrected its effect; the retrieval dates are corrected."}
  - {date: 2026-11-06, texte: "Clarification: the Labour Code leaves the arrangements for the monthly renewal of registration to a ministerial order (art. L5411-2)."}
donnees: [promesses_mesurer]
og_title: "How can we tell whether a promise was kept? Two measures of unemployment in France, two populations — S. Lalut"
og_image: "images/og-mesurer-promesse-en.jpg"
og_image_alt: "Share card: \"Two measures, two populations\" — a bar in three segments, in thousands of people, 2024 average: the people unemployed under the ILO definition not registered in category A, those counted in both measures, and the category A registrants who are not unemployed under the ILO definition (Insee estimate)."
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html)
  jeu: "promesses_mesurer"
  nom: "Unemployment in the ILO sense and category A registration in France: 2024 cross-tabulation, registrant series with and without RSA recipients and young people in programmes, long series 2012-2025"
  description: "Restitution, checked against the published PDF, of Insee's estimated cross-tabulation of ILO activity status and France Travail registration category (2024 average, France excluding Mayotte, aged 15-64, ordinary households; Insee Références 2026, dossier 1 (in-depth study), figure 2); quarterly seasonally and working-day adjusted series of category A registrants and of category A registrants excluding RSA recipients and young people in programmes (quarterly average of end-of-month registrants, Dares-France Travail, France excluding Mayotte, category A since 1996, series excluding RSA recipients and young people in programmes since 2018, up to the third quarter of 2026); 2012-2025 annual averages of both measures published by Insee (same dossier, figure 1); dated rule changes."
  couverture_temporelle: "1996/2026"
  couverture_spatiale: "France excluding Mayotte"
  variables:
    - {nom: "People by ILO status and registration category", unite: "thousands of people (2024 average, estimate)"}
    - {nom: "Category A registrants, with and without RSA recipients and young people in programmes (since 2018)", unite: "people, quarterly average of end-of-month registrants, seasonally and working-day adjusted"}
    - {nom: "ILO unemployed and category A registrants, 2012-2025", unite: "millions of people, annual average"}
  sources:
    - "https://www.insee.fr/fr/statistiques/8733119?sommaire=8733125"
    - "https://data.dares.travail-emploi.gouv.fr/explore/dataset/dares_defm_stock_france_cvs_trim/"
  mots: ["unemployment", "ILO", "France Travail", "category A", "election promise", "indicator", "full employment act", "France"]
  fichiers: ["promesses_mesurer.csv", "promesses_mesurer.json"]
  doi: "10.5281/zenodo.23212664"
  apropos: "electoral promises and French political institutions"
faq:
  - question: "What is the difference between ILO unemployment and category A registrants in France?"
    answer: "They are two definitions. According to Insee, an unemployed person in the ILO sense is \"{mes.chomeur_bit}\" (our translation); this is measured by the Labour Force Survey. Category A at France Travail covers, according to Insee, \"{mes.categorie_a}\" (our translation); it is an administrative register. For 2024, Insee estimates that {mes.p_a}% of category A registrants are unemployed in the ILO sense and that {mes.p_b}% of the people unemployed under the ILO definition are registered in category A."
  - question: "Why did the number of category A registrants change in 2025?"
    answer: "For several reasons, including rule changes described by the Dares. Since January 2025, under the full employment act of 18 December 2023, several groups have been registered automatically with France Travail; the Dares lists applicants for and recipients of the RSA (minimum income), young people followed by local youth employment services (missions locales) and disabled people followed by Cap emploi (the specialised employment service for disabled people); from January to March 2025, new registrants without entitlement to a France Travail allowance were updated automatically, and therefore counted in category A; in June 2025, the sanctions regime changed. The rule had already changed in 2022 and at the end of 2024, with two versions of the monthly updating form. The French Official Statistics Authority suspended the statistical quality label of these series from 1 January 2025."
  - question: "How should a promise to reduce unemployment be judged?"
    answer: "By setting in advance the indicator (ILO unemployment or category A registrants) and the point of comparison (the starting date and value), by checking that the measurement rule has not changed between the two dates, and then by asking what share of the change can honestly be attributed to the decisions of whoever made the promise. An observed change is not enough either to establish its cause or to rule it out."
ressource:  # index /en/resources/ (layouts/ressources/list.html)
  type: ["juridique-institutionnel", "quantitatif"]  # protocole de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/comment-savoir-si-une-promesse-est-tenue.md"  # fiche de conception (règle 12 du site)
  bloc: "promesses"
  livres: ["un-president-peut-il-tenir-ses-promesses"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 50
  nature: "Insee estimate and Dares series, checked and restated; open data"
  refonte: "2026-10-12"
onglet:  # bar of its block (partials/barre-bloc.html, set by the template)
  long: "How can we tell whether a promise was kept?"
  court: "Measure"
  role: "indicators and breaks"
---

{{< reutiliser-ancre >}}

<div class="carte-point carte-point--lecture">

<p class="carte-point__titre">Which figure will say, in 2027, whether unemployment has fallen?</p>

When a candidate promises to "bring unemployment down", we think we know what we will look at five years later: the unemployment figure. In France there are at least two, published by different institutions under two definitions, and they count only partly the same people. This page puts to them the four questions that the book asks of any promise of results, and answers each one with the data published by Insee, the French statistics institute, and by the Dares, the labour ministry's statistical service. French texts are quoted in our translation.

The French Official Statistics Authority, which certifies the quality of public statistics, noted that the back-calculation of the registrant series (rebuilding them for past years on the scope widened by the full employment act) could be undertaken from {{< mes-val "asp24_retro_an" >}}, once the permanent regime has been reached, at the end of that act's build-up period, that is, after the 2027 election.

<div class="carte-point__acces">

Direct links: [two measures, two populations](#deux-chiffres) · [the rules that changed](#regle-de-mesure) · [contribution and effect](#quelle-part) · [the four questions](#juger-une-promesse)

</div>

</div>

## By which indicator? Two measures, two populations {#deux-chiffres}

The first indicator is **unemployment in the sense of the International Labour Organization (ILO)**, measured each quarter by Insee from the Labour Force Survey. According to Insee, an unemployed person is "{{< mes-val "chomeur_bit" >}}". The second is the number of **registrants in category A at France Travail**, the public employment service, taken from its register: category A covers, according to Insee, "{{< mes-val "categorie_a" >}}".

A survey measures a situation; a register records a step taken (or, since 2025, an automatic registration) and an administrative category, which depend on the registration rules. One can actively look for a job without being registered, and be registered without meeting the ILO criteria. To measure this gap, Insee, the Dares and France Travail matched the two sources from 2016 to 2024; the figure gives the 2024 average:

<div class="figure-lecture">
{{< figure-svg fichier="mesurer-recoupement-en" alt="Bar in three segments, in thousands of people, 2024 average: on the left the people unemployed under the ILO definition not registered in category A, in the centre the people counted in both measures, on the right the category A registrants who are not unemployed under the ILO definition. A bracket above groups the people unemployed under the ILO definition, 62% of whom are registered in category A; a bracket below groups the category A registrants, 49% of whom are unemployed under the ILO definition." >}}Cross-tabulation of ILO status and registration with France Travail, 2024 average, France excluding Mayotte, people aged 15 to 64 living in ordinary households. Insee estimate (Dares-Insee-France Travail matching).{{< /figure-svg >}}
<div class="figure-lecture__texte">
<div class="resultat-phrase">

**The finding in one sentence.** In 2024, according to the Insee estimate, only {{< mes-val "p_a" >}}% of category A registrants are unemployed in the ILO sense, and {{< mes-val "p_b" >}}% of the people unemployed under the ILO definition are registered in category A.

</div>
</div>
</div>

{{< fig-actions id="recoupement" >}}

The two measures have {{< mes-val "commun_env" >}} people in common. The category A registrants who are not unemployed in the ILO sense, {{< mes-val "a_seul_env" >}}, are, for the most part, not people in work: {{< mes-val "a_emploi" >}} of them have a job in the ILO sense (they worked at least one hour in the survey's reference week, or were temporarily absent from their job). The other {{< mes-val "a_sans_emploi" >}} are without a job. Among them, {{< mes-val "a_halo" >}} are in the "halo around unemployment": they want to work, but are not available within two weeks or have not searched actively in the month. The remaining {{< mes-val "a_hors_halo" >}} are inactive, outside that halo.

<details class="repli"><summary>These counts are a survey estimate, whose margin is not published</summary>

The matching rests on the respondents of the Labour Force Survey, and Insee attributes the difference between the number of registrants it finds this way and the published number to "{{< mes-val "cit_alea" >}}" and, "{{< mes-val "cit_alea_recul" >}}", depending on whether these data take into account information on a given month that becomes known late. The thousands shown restate the estimate; they do not give its precision.

</details>

<details class="repli"><summary>And the people unemployed in the ILO sense who are not registered in category A?</summary>

There are {{< mes-val "bit_seul" >}} of them. Among them, {{< mes-val "bit_non_inscrits" >}} are not registered at all with France Travail, {{< mes-val "bit_bc" >}} are registered in category B or C (they did some work in the month, less in category B than in category C, which takes them out of category A) and {{< mes-val "bit_de" >}} in category D or E (registrants who are not required to look for work, for instance because they are in training or in a subsidised job).

</details>

## Since when? The starting point changes the reading {#depuis-quand}

Judging a promise means comparing two dates. Over the long run, the two measures published by Insee, as annual averages, do not follow the same path:

{{< figure-svg fichier="mesurer-serie-longue-en" alt="Two lines from 2012 to 2025, in millions of people: category A registrants, above, and the ILO unemployed, below. The gap between them widens until 2020, narrows until 2024 and widens again in 2025. Four numbered markers show rule changes: unemployment insurance reform from 2019 to 2021, Labour Force Survey redesigned in 2021, monthly updating form in 2022, form of late 2024 and full employment act in 2025." >}}ILO unemployed and category A registrants at France Travail, annual averages published by Insee, 2012-2025, France excluding Mayotte, aged 15-64 (living in ordinary households, for the Labour Force Survey). Markers: rule changes documented by Insee and the Dares.{{< /figure-svg >}}

{{< fig-actions id="serie-longue" >}}

The gap between category A registrants and the ILO unemployed went from {{< mes-val "ecart_2012" >}} in 2012 to {{< mes-val "ecart_2020" >}} in 2020. It came back down to {{< mes-val "ecart_2024" >}} in 2024, before rising again to {{< mes-val "ecart_2025" >}} in 2025. Insee sums up the period in the title of its study, "{{< mes-val "cit_insee_titre" >}}", and notes for 2025 that "{{< mes-val "cit_divergent" >}}". The same period can therefore show two different trends depending on the indicator chosen.

<details class="repli"><summary>The gap year by year</summary>

| Year | Gap between category A registrants and the ILO unemployed (annual average) |
|---|---|
| 2012 | {{< mes-val "ecart_2012" >}} |
| 2019 | {{< mes-val "ecart_2019" >}} |
| 2020 | {{< mes-val "ecart_2020" >}} |
| 2021 | {{< mes-val "ecart_2021" >}} |
| 2024 | {{< mes-val "ecart_2024" >}} |
| 2025 | {{< mes-val "ecart_2025" >}} |

Annual averages published by Insee (*Emploi, chômage, revenus du travail*, 2026 edition, dossier 1, figure 1).

</details>

These movements do not stem from the labour market alone: Insee links part of them to registration rules, marked on the figure. The 2021 redesign of the survey, also marked, is a separate case: Insee corrected its effect on the series as far as possible with back-cast weights. To judge a promise, one sets the starting date before looking at the data, never afterwards; that is why the figure marks no presidential term.

## Has the rule stayed the same? Changes in opposite directions {#regle-de-mesure}

No, and not only in 2025. For registrants, the counting rule has changed several times since 2022. The register is kept by France Travail; the series are produced with the Dares, "{{< mes-val "cit_dares_ssm" >}}" according to Insee (that of the labour ministry); the Dares itself dates these breaks, and quantifies several of them, in its publications. Here are the main ones, with their effect on category A as the source describes it:

| Date | What changes | Effect on category A, according to the source |
|---|---|---|
| 2022 | New monthly updating form (the declaration in which registrants report their activity each month), which records hours worked better | **Down**: about {{< mes-val "rupture_2022" >}} registrants, mostly reclassified into categories B and C (Dares) |
| October-November 2024 | Form changed again, allowing new registrants to be classified in category A even if they worked at the start of the month before registering (Insee) | **Up**: about {{< mes-val "formulaire_2024" >}} registrants (Dares and France Travail) |
| January 2025 | Automatic registration of the groups covered by the full employment act (applicants for and recipients of the RSA minimum income, young people followed by the missions locales (local youth employment services), disabled people) | **Up**: the 2025 rise partly results from it (Insee) |
| January-March 2025 | Automatic updating of new registrants without entitlement to a France Travail allowance | **Up** in the first quarter (Dares) |
| April 2025 | Automatic updating restricted to first-time registrations | **Down** in the second quarter (Dares) |
| June 2025 | New sanctions regime | **Fewer removals** (removals from the list of registrants): {{< mes-val "di47_radiations_apres" >}} exits for removal (categories A, B, C) on average in the third quarter of 2026, against {{< mes-val "di47_radiations_avant" >}} on average in the first quarter of 2025 (Dares) |
| Since 2025 | "Hybrid" updating: the groups covered by the law without a right to benefits, followed by a body other than France Travail, remain registered without updating | Not counted at the end of the month in categories A to E when they do not update: about {{< mes-val "di47_hybride" >}} people on average in the third quarter of 2026, mostly falling within categories A, B, C (Dares) |

The updating form, by which registrants declare their activity each month, is France Travail's, according to Insee. The Labour Code now leaves the arrangements for this periodic renewal (the updating) to a joint order of the ministers responsible for employment and solidarity (art. L5411-2; in 2022 and 2024, to an order of the minister responsible for employment alone); the documents read do not say who decided the changes to the form in 2022 and 2024. Automatic registration comes from the full employment act of 18 December 2023, passed by Parliament. On the survey side, the ILO unemployment series was rebuilt after the redesign of the Labour Force Survey in 2021.

<details class="repli"><summary>What the sources say, date by date</summary>

- **2019-2021.** The unemployment insurance reform, implemented between November 2019 and December 2021, includes, according to Insee, "{{< mes-val "cit_2019" >}}".
- **2021.** The Labour Force Survey is redesigned; for ILO status, "{{< mes-val "cit_2021" >}}" (Insee).
- **2022.** A new monthly updating form, which records hours worked better, has, according to the Dares, "{{< mes-val "cit_2022" >}}": the Dares puts it at about {{< mes-val "rupture_2022" >}} fewer registrants in category A between January and November 2022, mostly reclassified into categories B and C.
- **October-November 2024.** The form changes again, this time with an upward effect: "{{< mes-val "cit_2024" >}}", by about {{< mes-val "formulaire_2024" >}} people at national level in the fourth quarter of 2024 (Dares and France Travail, quarterly publication reproduced by the regional labour directorate of Normandy, the Dreets).
- **January 2025.** The full employment act of 18 December 2023 provides for automatic registration. According to the Dares, applicants for and recipients of the RSA (minimum income), young people followed by local youth employment services (missions locales) in a youth commitment contract (CEJ) or a contractual support pathway towards employment and autonomy (Pacea), and disabled people followed by Cap emploi, the specialised support network, are now registered systematically; for people already on the RSA, their referral to one of the support tracks, according to their situation, is gradual. Two new categories, F and G, take in respectively people referred to a social pathway (rather than to vocational or socio-vocational support) and RSA applicants and recipients awaiting referral.
- **January to April 2025.** From January to March, new registrants without benefit entitlement are updated automatically, and therefore counted in category A until they sign their commitment contract with the body responsible for their support; the rule is restricted in April to first-time registrations. In March, an incident wrongly counts {{< mes-val "incident_2025" >}} people in category A, reclassified into category G in April (Dares).
- **Since June 2025.** A decree changes the sanctions regime: a "suspension-remobilisation" now precedes any removal from the register, which reduces the number of removals (Dares, Insee).

</details>

The Dares also publishes a series, going back to 2018, of category A registrants **excluding RSA recipients and young people in programmes** (as it defines them, young people on a youth commitment contract, a contractual support pathway towards employment and autonomy known as Pacea, or France Travail's individualised support for young people known as AIJ). It thus neutralises part of the population changes linked to the law, but neither all the groups concerned (people followed by Cap emploi, for instance, remain in it) nor the changes to the updating rules, nor the new sanctions regime.

{{< figure-svg fichier="mesurer-regle-en" alt="Two panels on the same scale, from 2018 to 2026: one for published category A, the other for the series excluding RSA recipients and young people in programmes. A grey band marks 2022, the year of the new monthly updating form, and a narrow band the fourth quarter of 2024, which carries the form changed in October-November 2024; a dotted line marks 1 January 2025. Both series rise in the first quarter of 2025 and fall back in the second." >}}Category A registrants at France Travail, quarterly average of end-of-month registrants, France excluding Mayotte, seasonally and working-day adjusted, with and without RSA recipients and young people in programmes. Latest point: {{< mes-val "dares_fin" >}}. These levels cannot be compared directly with those of the 2024 cross-tabulation, which covers a different scope.{{< /figure-svg >}}

{{< fig-actions id="regle" >}}

**The series excluding RSA recipients and young people in programmes also carries the 2025 break.** In the first quarter of 2025, it jumps ({{< mes-val "dares_hors_t1_2025" >}}, against {{< mes-val "dares_a_t1_2025" >}} for the published series). In the second, it falls back ({{< mes-val "dares_hors_t2_2025" >}}, against {{< mes-val "dares_a_t2_2025" >}}). These movements are affected by the automatic updating from January to March 2025, which applied to all new registrants without entitlement to a France Travail allowance and whose effect on category A the Dares documents. They show that the series excluding RSA recipients and young people in programmes does not escape this break, without allowing its whole movement to be attributed to that mechanism alone. And the starting point of the comparison that follows, the fourth quarter of 2024, already carries the form changed in October-November 2024. What share of the rise observed in 2025 comes from that late-2024 form? The sources used do not allow it to be isolated: Insee does not provide a breakdown of the gap between the two measures for 2025, and the detailed matching covers 2024.

Over the whole period, between the fourth quarter of 2024 and the {{< mes-val "dares_fin" >}}, published category A has {{< mes-val "dares_a_var" >}} more registrants. The series excluding RSA recipients and young people in programmes has {{< mes-val "dares_a_hors_var" >}} more. The Dares warns that its complementary series (those that exclude the main new groups, such as the series excluding RSA recipients and young people in programmes) underestimate the trend: "{{< mes-val "cit_di47_sousestime_tr" >}}".

**Series adjusted for the effects of the sanctions decree alone, on a narrower scope.** Insee cites "{{< mes-val "cit_ve_sanctions_tr" >}}", compiled by the Dares and France Travail. Excluding the new groups and adjusted for the effects of that decree alone, category A would change by {{< mes-val "ve_a_corr_2025" >}} on average in 2025, against {{< mes-val "ve_a_pub_2025" >}} for the published series, according to Insee. According to the Dares, the series excluding RSA recipients adjusted for the same decree changes, in the third quarter of 2026, by {{< mes-val "di47_corr_1an" >}} over one year (+{{< mes-val "di47_corr_1an_n" >}} registrants), against {{< mes-val "di47_pub_1an" >}} for published category A.

**{{< mes-val "tab_sanctions_titre" >}}**

| | {{< mes-val "tab_sanctions_col_pub" >}} | {{< mes-val "tab_sanctions_col_corr" >}} | {{< mes-val "tab_sanctions_col_src" >}} |
|---|---|---|---|
| {{< mes-val "tab_sanctions_l1" >}} | {{< mes-val "ve_a_pub_2025" >}} | {{< mes-val "ve_a_corr_2025" >}} | {{< mes-val "tab_sanctions_src1" >}} |
| {{< mes-val "tab_sanctions_l2" >}} | {{< mes-val "di47_pub_1an" >}} | {{< mes-val "di47_corr_1an" >}} | {{< mes-val "tab_sanctions_src2" >}} |

{{< mes-val "tab_sanctions_reserve" >}} The French Official Statistics Authority, for its part, describes series "{{< mes-val "cit_asp26_series_corrigees_tr" >}}": the publications read do not say which of the two descriptions applies to the figures above.

<details class="repli"><summary>The levels of the two series</summary>

| | Fourth quarter of 2024 | Latest point ({{< mes-val "dares_fin" >}}) | Change |
|---|---|---|---|
| Published category A | {{< mes-val "dares_a_2024t4" >}} | {{< mes-val "dares_a_fin" >}} | {{< mes-val "dares_a_var" >}} more |
| Excluding RSA recipients and young people in programmes | {{< mes-val "dares_a_hors_2024t4" >}} | {{< mes-val "dares_a_hors_fin" >}} | {{< mes-val "dares_a_hors_var" >}} more |

The cross-tabulation is a 2024 annual average for people aged 15-64 living in ordinary households; the Dares series are averages, over each quarter, of the registrants counted at the end of each month, on a different scope.

</details>

The two series describe **two different populations**: their gap is not the effect of the full employment act, and a small gap would not prove a small effect. Neither is an uncontaminated benchmark of what would have happened without the law.

These series have not carried a statistical quality label since 1 January 2025. On 14 November 2024, the [French Official Statistics Authority](https://www.autorite-statistique-publique.fr/wp-content/uploads/2024/11/Delibere-ASP-statistiques-marche-du-travail_14nov2024_VF.pdf) (Autorité de la statistique publique), which certifies the quality of public statistics, suspended their label for the time it still had to run. Its reason: the 2025 changes affect both the number of registrants and their categories, "{{< mes-val "cit_asp" >}}". It asks the Dares and France Travail for clear and educational communication to avoid misinterpretations, and wishes the relevance of the distinction between categories B and C to be examined; its decision does not call the published figures into question. On 2 July 2026, halfway through a transition period planned to run until {{< mes-val "asp26_fin_transition" >}}, the Authority found that "{{< mes-val "cit_asp26_complexite_tr" >}}", with category G still counting more than {{< mes-val "asp26_cat_g" >}} people at the end of the second quarter of 2026.

<details class="repli"><summary>The Authority’s decision, in quotations</summary>

The label of the registrant series "{{< mes-val "cit_asp_2021" >}}". The decision of 14 November 2024 is to suspend "{{< mes-val "cit_asp_suspend" >}}". The Authority also asks for reclassifications between categories to be published regularly, and monitors the system regularly, together with the National Council for Statistical Information (Cnis), "{{< mes-val "cit_asp_attente" >}}"; that labelling process also requires the prior opinion of the Label Committee. It distinguishes the build-up period, until the end of 2027, from "{{< mes-val "cit_asp24_retropolation_tr" >}}". On 2 July 2026, it was continuing this monitoring "{{< mes-val "cit_asp26_labellisation_tr" >}}". As of 28 October 2026, the Dares metadata still state that the Authority "{{< mes-val "cit_dares_label" >}}". The stated reason concerns the stability and interpretation of the series while the law is being phased in.

</details>

## What share can be attributed? Contribution, effect, and what the sources say {#quelle-part}

On the ILO measure, Insee quantifies the share of the groups targeted by the law in the rise in unemployment, as far as the survey can identify them (people living in a household where someone receives the RSA, young people aged 15 to 29 registered with France Travail): "{{< mes-val "cit_ir270" >}}" (*Informations rapides* No. 270, 10 November 2026). Insee attaches two caveats to this figure: "{{< mes-val "cit_ir270_prudence" >}}", and "{{< mes-val "cit_ir270_reserve" >}}". Three months earlier, it wrote that "{{< mes-val "cit_ir192" >}}" (No. 192, 7 August 2026). These figures cover France including Mayotte, whereas the cross-tabulation and the Dares series exclude Mayotte.

<div class="paire">
<div>

**An accounting contribution is neither an effect of the law nor proof that there was no effect.** It says what share of the rise is found among these groups; it does not say what caused it, nor what unemployment would have been without the law.

</div>
<div>

In its review of 2025, Insee devotes a box to the law, headed "{{< mes-val "cit_ve_titre" >}}". The heading speaks of effects; the figures presented are accounting contributions and changes in rates, not effects estimated against a scenario without the law.

</div>
</div>

<details class="repli"><summary>What the Insee box says</summary>

In this box (*Emploi, chômage, revenus du travail*, 2026 edition, overview, box 5), Insee describes a mechanism: "{{< mes-val "cit_ve_recherche" >}}"; this more frequent search is, according to Insee, an essential component of the rise in their activity rate (the share of people in work or unemployed), and that rise, together with the fall in their employment rate (the share of people in work), has as its corollary the rise in their unemployment rate. It reports "{{< mes-val "cit_ve_contrib" >}}", and recalls the limits of any survey-based measure: "{{< mes-val "cit_ve_limites" >}}".

</details>

Unédic, the joint body that runs unemployment insurance, repeats Insee's August figure, writing that "{{< mes-val "cit_unedic" >}}", while quoting Insee's caveats: the verb "explain" lends the contribution an explanatory power that the measurement does not establish. Neither Insee nor Unédic measures what unemployment would have been without the law; saying so either way requires an evaluation that these publications do not yet contain.

The gap between register and survey is not peculiar to France, and a registration rule can shift a register: in Germany, according to the Federal Employment Agency's research institute, registering social assistance recipients was behind about half of the rise in registrants in 2005; in the United Kingdom, a new benefit pushed up the number of claimants independently of the economy, and a series was rebuilt on a constant rule.

{{< confrontation-recherche verifie="2026-12-13" publie="oui" resume="the same gap elsewhere, and what pledge studies count" >}}
**What we observe.** Two measures of unemployment in France, their overlap in 2024 and the rule changes to the register since 2022. The page does not measure the effect of any policy.

**What other studies add.** The gap between register and survey is not peculiar to France. In Germany, in 2003-2004, the statistical office and the employment agency found, in a pilot survey in which registration was reported by the respondents, with no matching against the register, 2.5 million people in both measures, 1.3 million ILO unemployed who did not report being registered and 1.9 million registrants who were not ILO unemployed, and they warned against the idea that the latter were "false" unemployed (Hartmann and Riede, 2005). A rule can shift a register: in 2005, registering recipients of social assistance there accounted for about 250,000 of the 500,000 additional registrants, according to the employment agency's research institute (Bach et al., 2005). In the United Kingdom, Universal Credit, a benefit that extended the obligation to look for work to more claimants, raised the number of claimants independently of the economy; the statistics office withdrew the series' accreditation in 2015, and the Department for Work and Pensions rebuilt a series on a constant rule (DWP, 2020). In France, the 2008 report of the National Council for Statistical Information (Cnis), which gave rise to categories A to E, already foresaw that registering RSA recipients would raise the number of registrants far more than ILO unemployment. On promises of results, the Irish study cited finds very few: less than 2% of the pledges coded in Ireland from 1977 to 2011 (Thomson and Costello, 2016).

**What weakens this reading.** Only one causal evaluation was found, as of 13 December 2026, of the scheme from which the full employment act derives. In the eighteen pilot areas, recipients who received support found work more often, but the evaluation does not detect a statistically significant net effect on employment: according to its authors, these gains are offset by displacement effects, that is, adverse effects on the employment of other RSA recipients in the same employment zone. The authors warn that the effects measured in the pilot cannot be mechanically transposed to the act once extended (Dares and Institut des politiques publiques, 2026). The page therefore cannot set any measured effect of the act against the movements of the series.

**What remains open.** The sources read do not isolate the share of the 2025 rise due to the late-2024 form, and none publishes a registrant series adjusted for all the rule changes.

**References read**

- Hartmann, M. and Riede, T., "Erwerbslosigkeit nach dem Labour-Force-Konzept – Arbeitslosigkeit nach dem Sozialgesetzbuch: Gemeinsamkeiten und Unterschiede", *Wirtschaft und Statistik*, 4/2005, pp. 303-310 (in German).
- Bach, H.-U., et al., "Der Arbeitsmarkt in den Jahren 2005 und 2006", *IAB-Kurzbericht*, No. 23, 2005 (in German).
- Department for Work and Pensions, "New Alternative Claimant Count statistics: background information and methodology", 2020.
- Conseil national de l'information statistique, *Emploi, chômage, précarité. Mieux mesurer pour mieux débattre et mieux agir*, report No. 108, June 2008 (in French).
- Thomson, R. and Costello, R., "Governing together in good and bad economic times: the fulfilment of election pledges in Ireland", *Irish Political Studies*, 31(2), 2016 (accepted manuscript).
- Dares and Institut des politiques publiques, *Évaluation quantitative de l'accompagnement rénové des bénéficiaires du RSA*, IPP report No. 68, June 2026 (summary, in French).
{{< /confrontation-recherche >}}

## Judging a promise: the four questions {#juger-une-promesse}

A promise to reduce unemployment, taken as an example and aimed at no one, is judged with four questions, which are the last four of the book's grid:

1. **By which indicator?** ILO unemployment or category A registrants: in 2024, only {{< mes-val "p_a" >}}% of the latter are counted in the former, and one cannot be swapped for the other along the way. To track cyclical changes in unemployment, the National Council for Statistical Information (Cnis) proposed in {{< mes-val "cnis_date" >}} to "{{< mes-val "cit_cnis_reference_tr" >}}".
2. **Against which point of comparison?** A date and a value stated in advance: the gap between the two measures went from {{< mes-val "ecart_2020" >}} in 2020 to {{< mes-val "ecart_2024" >}} in 2024, so the choice of starting year can change the diagnosis.
3. **Has the rule that will say whether it was kept stayed the same?** For registrants, no: the 2022 form (about {{< mes-val "rupture_2022" >}} fewer registrants in category A), the late-2024 form (about {{< mes-val "formulaire_2024" >}} more), automatic registration and automatic updating in 2025; for ILO unemployment, the survey redesigned in 2021. A before-and-after comparison names these breaks, or changes indicator. The French Official Statistics Authority noted that the back-calculation of the registrant series could be undertaken from {{< mes-val "asp24_retro_an" >}}, once the permanent regime has been reached: no series consistent over the five-year term is announced for judging a promise in 2027.
4. **What share of the result can honestly be attributed to whoever made the promise?** A contribution is not an effect; an observed change is not enough either to establish its cause or to rule it out.

## What this page does not say {#limites}

It does not rank the two measures in the abstract: one describes people's situation, the other their registration; to track cyclical changes in unemployment, it is the survey that the National Council for Statistical Information proposed to take as the reference. It does not measure the effect of any policy, not even that of the full employment act. The cross-tabulation is an Insee estimate for the 2024 average: it describes neither 2025 nor 2026, which the matching does not cover.

{{< appel-livre slug="un-president-peut-il-tenir-ses-promesses" sur="Judging a promise to the end" avis="non" >}}
This page shows that a promise cannot be judged without choosing its indicator and checking its rule. The book applies these questions, and the four that precede them — what exactly is promised, who can decide it, with whose consent, within what time — to nine written, dated and signed promises, one of them on employment. It gives no voting advice. The book exists in French only.
{{< /appel-livre >}}

## Frequently asked questions {#questions-frequentes}

{{< faq-visible >}}

## Sources {#sources}

**Labour Code**, art. L5411-2 (renewal of registration on the list of jobseekers), version in force since 1 January 2025, read on Légifrance (API) on 6 November 2026, and versions in force from 2019 to 2024, read on 17 November 2026 (in French).

<div class="paire">
<div>

**Insee**, *Emploi, chômage, revenus du travail* [Employment, unemployment, labour income], Insee Références, 2026 edition (published 2 July 2026): dossier 1, figures 1, 2 and 8, definitions, boxes and sources (Dares-Insee-France Travail matching of the Historical Statistical File and the Labour Force Survey); overview, box 5. *Informations rapides* No. 192, 7 August 2026, and No. 270, 10 November 2026 (in French).

</div>
<div>

**Dares and France Travail**, registrants at France Travail, quarterly stock, France, seasonally and working-day adjusted data, and the dataset's metadata (updated 28 October 2026): procedural changes of 2022 and 2025, categories F and G, series excluding RSA recipients and young people in programmes. October-November 2024 updating form: warning of the fourth-quarter 2024 quarterly publication (regional labour directorate of Normandy, source France Travail-Dares) (in French).

</div>
</div>

**Autorité de la statistique publique** (French Official Statistics Authority), decision of 14 November 2024 on labour market statistics. **Law** No. 2023-1196 of 18 December 2023 on full employment. **Unédic**, "Comprendre le chômage au sens du BIT" (in French), 4 September 2026. **Autorité de la statistique publique**, decision of 2 July 2026 on labour market statistics. **Dares**, *Dares Indicateurs* No. 47, October 2026. **Conseil national de l'information statistique**, report No. 108, June 2008.

**Download the data** (CC BY 4.0 licence): [CSV](/promesses_mesurer.csv), a long-format table readable in a spreadsheet; [JSON](/promesses_mesurer.json), a structured file for programs, with definitions, dated breaks and the record of the checks (field names and some labels in French). The 12 October 2026 version of this dataset, long series included, is archived on Zenodo, an open repository for research data, with the six others of the same series and their methods note, under a permanent identifier: [doi:10.5281/zenodo.23307900](https://doi.org/10.5281/zenodo.23307900) (all versions: [doi:10.5281/zenodo.23212664](https://doi.org/10.5281/zenodo.23212664)); it stops at the second quarter of 2026 for the Dares series, and later readings and corrections are not yet included.

<details class="repli"><summary>How these figures were checked</summary>

The counts of the cross-tabulation come from the spreadsheet published by Insee; a second extraction, written separately from the published PDF document, finds the same 35 values (24 cells and 11 totals), the same year and the same scope, and the three sets restated by subtraction equal those Insee prints in another table of the same dossier. The gaps of the long series that Insee writes in the text of the dossier (2012, 2019, 2020, 2021, 2024, and the 2025 changes) are those of the page; those of the other years are differences between rounded published values. These checks verify that the page restates exactly what is published; they do not redo the matching, whose individual data are not public.

The figures of the series and tables, quoted passages, checks and charts are produced by a single script, which rereads the files published by Insee, the Dares, the French Official Statistics Authority, the National Council for Statistical Information, Unédic and the regional labour directorate of Normandy, archived between 5 October and 13 December 2026 (Dares series and metadata, and the Insee spreadsheet, reread on 5 November 2026), and stops if a reread figure no longer meets the conditions on which the main sentences rest; the French original of each quoted passage and each number in the timeline is found word for word in these files, and, in the timeline, only the dates are typed by hand. The numbers in the "Tested against the research literature" block come from the works it lists, read on the date it gives. The English translations of the quotations are editorial renderings, not verbatim extracts from those documents. The Dares data are those of the 28 October 2026 update; a later release enters only after a new reading.

</details>

{{< reutiliser figures="figures_mesurer" jeu="promesses_mesurer" sources="Insee and Dares" donnees="The 2024 cross-tabulation of ILO status and registration category (24 cells and totals, in thousands), the quarterly series of category A registrants with and without RSA recipients and young people in programmes, and the 2012-2025 annual averages of both measures; the same content exists as CSV, in long format, readable in a spreadsheet." >}}
To judge a promise on unemployment in France, one must first choose its figure: in 2024, according to the Insee estimate, only {{< mes-val "p_a" >}}% of category A registrants are unemployed in the ILO sense, and most of the others are without a job. One must then check the rule: the counting of registrants changed in 2022 (about {{< mes-val "rupture_2022" >}} fewer registrants in category A), at the end of 2024 (about {{< mes-val "formulaire_2024" >}} more) and in 2025 (automatic registration, automatic updating), and these series have not carried the statistical quality label since 1 January 2025. A contribution is not an effect, and an observed change does not tell its cause.
{{< /reutiliser >}}
