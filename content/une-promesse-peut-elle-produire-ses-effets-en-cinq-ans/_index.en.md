---
title: "Can a campaign promise have an effect within five years?"
url: /en/can-a-campaign-promise-produce-results-within-five-years/
description: "How long does it take to train a general practitioner in France, who decides how many students are admitted, and what changes before graduation? The length of the curriculum set by the rules, compared with the presidential term; students admitted to the second year of the French medical curriculum since 1972. Open data."
chapo: "Can a president who wants more doctors trained in France improve access to care before the end of the term? For students who begin their general practice residency from the {del.an_reforme} academic year onwards, training takes at least {del.duree} years from the first year of medical studies, {del.nfois} the length of a presidential term: an increase in admissions at the start of medical studies therefore cannot produce new qualified general practitioners within the same term. Effects on care remain possible before graduation, because from the second cycle onwards (the three years just before residency), students take part in care, in hospital as well as in private practices, under the responsibility of doctors; this participation does not by itself establish better access to care. And the number of students admitted does not depend on a single signature: the State sets national training targets, and universities their intake capacities. The State also has a faster lever: the number of residency posts in each specialty, which ministers set each year for students already engaged in their training."
date: 2026-10-06
lastmod: 2026-12-14
journal:  # revisions that change how the page reads
  - {date: 2026-12-14, texte: "Revision: general-practice residency posts opened and filled (Court of Audit); practising general practitioners from 2012 to 2026 (DREES); the 2026-2030 target set against 2025 admissions; awaited decree on intake capacities; comparison with the research literature."}
  - {date: 2026-11-26, texte: "Additions: the summary and the synthesis state the State's other lever during the term, residency posts, whose number ministers set each year by specialty for students already engaged in their training, and that an open post is not necessarily a filled one; the synthesis ends on what the case teaches: a promise can produce effects before the measure that implements it has run its course, but observing that it has been implemented is not enough to show that it was kept."}
  - {date: 2026-11-25, texte: "Correction: the summary no longer says that the effects of higher admissions must wait for residency; from the second cycle onwards, students take part in hospital and outpatient activity, under the responsibility of doctors (Public Health Code, art. R. 6153-46 and R. 6153-51), without this participation guaranteeing better access to care. The ten-year duration applies to students who entered residency from the 2023 academic year onwards (Law no. 2022-1616, art. 37, II): the summary, the finding in one sentence, the synthesis, the sentence on residency posts and the share card now say so. Intake capacities are described as determined by the universities, within the State's national targets; residency posts, set by ministerial order, are distinguished from them. The synthesis says which effects can emerge before the diploma and what the data do not measure."}
  - {date: 2026-11-18, texte: "Corrections after a review of the sources: close supervision is reserved for the core phase of residency (instruction of 21 May 2026); the start of the fourth year is recorded by the Provence-Alpes-Côte d'Azur regional health agency (193 junior doctors, press release of 4 November 2026); what followed the introduction of the national multi-year targets is described without being attributed to them."}
  - {date: 2026-11-07, texte: "Addition: residency posts for 2023-2024 (order of 31 July 2023 and its two amending orders, read in the Journal officiel), the last year before the reform of access to residency: 2024 appears as a low year, and the rise in general practice posts is given from both starting points."}
  - {date: 2026-11-06, texte: "Addition: residency posts opened by specialty (orders of 2024 to 2026), a second lever of the State; open posts, not filled ones."}
  - {date: 2026-11-05, texte: "Update: the 2026-2030 targets are no longer \"being prepared\": the order of 16 October 2026 sets for medicine a minimum of 61,230 professionals to be trained. The 2021-2025 target (51,505) is now given with its bounds, read in the 2021 order."}
# English version of tab 4 of the "Presidential promises" dossier (FR: content/une-promesse-peut-elle-produire-ses-effets-en-cinq-ans/_index.md).
# Same tokens, same keys: values come from the affichage_en block of data/promesses_delais.json
# (scripts/update_promesses_delais.py), whose guards cover both languages. The Constitution is quoted in the English
# translation published by the Conseil constitutionnel; other French texts in French, followed by our translation.
donnees: [promesses_delais]
og_title: "Can a campaign promise have an effect within five years? The test case of training doctors in France — S. Lalut"
og_image: "images/og-delais-promesse-en.jpg"
og_image_alt: "Share card: \"At least 10 years to train a GP in France. Twice a presidential term, for residents starting in 2023 or later.\" Two bars on the same scale: the general practice curriculum, residency included, and a presidential term; comparison of scale only."
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html)
  jeu: "promesses_delais"
  nom: "Length of the general practice curriculum and students admitted to the second year of medical studies in France, 1972-2025"
  description: "Minimum durations of the general practice curriculum read in the texts in force (order of 8 April 2013, art. 1; Education Code, art. L632-2; Law no. 2022-1616, art. 37) and length of the presidential term (Constitution, art. 6); students admitted to the second year of the first cycle of medical studies (the third through an alternative-entry route): places filled under the numerus clausus from 1972 to 2020 (DREES, Dossier no. 76, source ONDPS) and admissions from 2021 to 2025 (ONDPS); share of practising doctors who qualified abroad in 2012 and 2026 (DREES, RPPS)."
  couverture_temporelle: "1972/2026"
  couverture_spatiale: "France"
  variables:
    - {nom: "Places filled, then students admitted, in the second year of the first cycle of medical studies", unite: "students per year"}
    - {nom: "Minimum durations of the curriculum and of the term", unite: "semesters or years"}
    - {nom: "Practising doctors who qualified abroad", unite: "doctors on 1 January"}
  sources:
    - "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000046812307"
    - "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051820015"
    - "https://drees.solidarites-sante.gouv.fr/sites/default/files/2021-03/DD76_0.pdf"
  mots: ["doctors", "medical studies", "numerus clausus", "general practice", "presidential term", "France", "political promises"]
  fichiers: ["promesses_delais.csv", "promesses_delais.json"]
  doi: "10.5281/zenodo.23212664"
  apropos: "electoral promises and French political institutions"
faq:
  - question: "How long does it take to train a general practitioner in France?"
    answer: "Under the rules applying to students who enter residency (the third cycle) from the {del.an_reforme} academic year onwards, at least {del.duree} years from the first year: {del.cycle1} semesters of first cycle, {del.cycle2} semesters of second cycle (order of 8 April 2013), then a general practice residency of {del.mg} years (Education Code, art. L632-2). From admission to the second year, at least {del.duree_adm} years remain. These are minimum durations, with no repeated year, interruption or alternative-entry route; students take part in care from the second cycle onwards, then as residents, under supervision."
  - question: "Who decides how many students study medicine in France?"
    answer: "Since {del.d631_2020}, three tiers (Education Code, art. L631-1): the State sets national multi-year targets for the number of professionals to be trained; each university sets its targets for admission to the second cycle, on the binding opinion of the regional health agency and, since {del.d631_2025}, of the territorial health councils; each university also sets, every year, its intake capacities in the second and third years of the first cycle. Before that, the ministers for health and higher education set this number themselves every year: this was the numerus clausus."
  - question: "How many students are admitted into the French medical curriculum?"
    answer: "{del.admis_2025} in 2025, admitted to the second year of the first cycle (or the third, through an alternative-entry route) for an intake capacity of {del.capacites_2025} places, according to the ONDPS; {del.admis_2021_2025} from 2021 to 2025. The first year of study is not counted. Places filled under the numerus clausus had been divided by {del.rapport_baisse} between 1972 ({del.places_1972}) and {del.an_min} ({del.places_min}), before rising again; the scope widened from 2011 (partly from 2010) to the supplementary numerus clausus (places reserved for holders of nursing, other allied-health or midwifery diplomas), alternative-entry routes (passerelles) and reorientation entries (droit au remords), and the numerus clausus set all admissions to the second year for the last time in 2020; in 2021, the first year of the reform still admitted the last cohort of students who had stayed in the former common first year of health studies (PACES), alongside those who entered the first year in 2020 under the new regime, according to the Court of Audit."
ressource:  # index /en/resources/ (layouts/ressources/list.html)
  type: ["juridique-institutionnel", "quantitatif"]  # protocole de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/une-promesse-peut-elle-produire-ses-effets-en-cinq-ans.md"  # fiche de conception (règle 12 du site)
  bloc: "promesses"
  livres: ["un-president-peut-il-tenir-ses-promesses"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 40
  refonte: "2026-10-12"
  nature: "Texts in force and DREES and ONDPS series, checked; open data"
onglet:  # bar of its block (partials/barre-bloc.html, set by the template)
  long: "Can a campaign promise have an effect within five years?"
  court: "Time"
  role: "clocks and capacities"
---

{{< reutiliser-ancre >}}

<div class="carte-point carte-point--lecture">

<p class="carte-point__titre">What can a decision to train more doctors change before the end of a term?</p>

Suppose a decision is taken today to train more doctors. When will patients see the effects? French general practice clearly separates what the texts date from what the data do not yet measure. Three clocks can be read there. The clock of the texts sets the length of the curriculum; the clock of capacity, how many students follow it; the clock of the effect says when patients see the difference, and no series here measures it. The Constitution is quoted in the English translation published by the Constitutional Council (Conseil constitutionnel); other French texts are quoted in French, followed by our translation.

One lever can act within the term: the residency post. In general practice, these posts were almost all filled in 2025: {{< del-val "cc_pourv_2025" >}} of the {{< del-val "cc_ouv_2025" >}} posts opened, according to the Court of Audit (Cour des comptes). The number of practising general practitioners moves slowly: **{{< del-val "mg_2026" >}}** on 1 January 2026, against {{< del-val "mg_2012" >}} in 2012, while the number of practising doctors as a whole rose by {{< del-val "med_hausse_pct" >}}%.

<div class="carte-point__acces">

Direct links: [the length of the curriculum](#duree-du-cursus) · [who decides the number of students](#qui-decide) · [admissions](#admissions) · [when patients will see the difference](#limites)

</div>

</div>

## How long does it take to train a general practitioner? {#duree-du-cursus}

The curriculum has three cycles: {{< del-val "cycle1" >}} semesters of first cycle, {{< del-val "cycle2" >}} of second cycle, then residency. In general practice, residency lasts {{< del-val "mg" >}} years for students who started it from the {{< del-val "an_reforme" >}} academic year; the fourth year was added by a law of {{< del-val "loi_date" >}}. The presidential term lasts {{< del-val "mandat" >}} years.

<div class="figure-lecture">
{{< figure-svg fichier="delais-cursus-en" alt="Two bars on the same scale, in years. Above, the general practice curriculum: first cycle, second cycle, then a single block of general practice residency whose last year, darker, is spent under supervised autonomy; a bracket marks the duration counted from admission to the second year. Below, a presidential term, on the same scale. The values are in the text that follows." >}}Minimum durations set by the rules in force, with no repeated year, interruption or alternative-entry route (a route of admission for candidates coming from other courses). Comparison of scale only: it measures neither the effect of a policy nor the date on which its first effects can appear.{{< /figure-svg >}}
<div class="figure-lecture__texte">
<div class="resultat-phrase">

**The finding in one sentence.** For students who entered residency from the {{< del-val "an_reforme" >}} academic year onwards, the standard training pathway to become a general practitioner in France takes at least {{< del-val "duree" >}} years from the first year, {{< del-val "nfois" >}} the length of a presidential term.

</div>
</div>
</div>

{{< fig-actions id="cursus" >}}

**This is the length of a training programme, not the time a public policy takes to produce its effects.** For the ordinary route, from admission to the second year of the first cycle, at least {{< del-val "duree_adm" >}} years of training remain. Some alternative-entry routes allow direct admission to the third year; the aggregated series presented here do not allow their number to be isolated. For the national observatory of the demography of the health professions (ONDPS), the targets set in 2021 likewise concern «&nbsp;{{< del-val "cit_ondps_9_11" >}}&nbsp;» [our translation: "{{< del-val "cit_ondps_9_11_tr" >}}"]. Residents, for their part, provide care well before the end of the curriculum ([see below](#avant-la-fin)).

<details class="repli"><summary>The texts that set these durations, quoted word for word</summary>

- **First cycle** (order of 8 April 2013, art. 1): «&nbsp;{{< del-val "cit_cycle1" >}}&nbsp;» [our translation: "{{< del-val "cit_cycle1_tr" >}}"].
- **Second cycle** (same article): «&nbsp;{{< del-val "cit_cycle2" >}}&nbsp;» [our translation: "{{< del-val "cit_cycle2_tr" >}}"].
- **General practice residency** (Education Code, art. L632-2): a third cycle «&nbsp;{{< del-val "cit_mg" >}}&nbsp;» [our translation: "{{< del-val "cit_mg_tr" >}}"].
- **Application** (Law no. 2022-1616 of 23 December 2022 on the financing of social security for 2023, art. 37, II): «&nbsp;{{< del-val "cit_37" >}}&nbsp;» [our translation: "{{< del-val "cit_37_tr" >}}"]
- **Term** (Constitution, art. 6, English translation published by the Constitutional Council): "{{< del-val "cit_art6a_en" >}}"

</details>

## Who decides how many students are admitted? {#qui-decide}

No single signature sets this number. The Education Code (art. L631-1) divides the decision between three tiers, each acting on a different count; two of these numbers are set for several years, the third every year.

- **The State** sets national multi-year targets: a number of professionals to be trained, for five years (2021-2025, then 2026-2030), broken down university by university in the annex to the ministerial order that sets them.
- **Each university** sets its multi-year admission targets: a number of students to admit to the first year of the second cycle. It does so on the binding opinion of the regional health agency and, since {{< del-val "d631_2025" >}}, of the territorial health councils.
- **Each university**, again, votes on its intake capacities every year: places in the second and third years of the first cycle.

<div class="paire">
<div>

**Three numbers not to be confused.** The State's national target counts professionals to be trained; the intake capacity voted on by the university counts places; admissions, an observation rather than a decision, recorded by the ONDPS, count the students who took those places. None of them counts qualified doctors, let alone consultations.

</div>
<div>

This division dates from {{< del-val "d631_2020" >}}. Before that, the ministers for health and higher education themselves set, every year, the number of students allowed to continue after the first year: this was the numerus clausus.

</div>
</div>

<details class="repli"><summary>Article L631-1 in its own words, and its versions since 2004</summary>

The text in force leaves the places to the universities to determine: «&nbsp;{{< del-val "cit_631_cap" >}}&nbsp;» [our translation: "{{< del-val "cit_631_cap_tr" >}}"] The State's targets frame those of the universities: «&nbsp;{{< del-val "cit_631_onp" >}}&nbsp;» [our translation: "{{< del-val "cit_631_onp_tr" >}}"]. Candidates sit examinations for these places.

The numerus clausus mechanism (the expression is not in the text) appeared in the versions of Article L631-1 in force from 2004 to 2020. The version that entered into force on {{< del-val "d631_2020" >}} ({{< del-val "loi631_2020" >}}) makes the universities responsible for capacities, within the State's targets; common usage calls this regime "numerus apertus", a term the law does not use. Since {{< del-val "d631_2023" >}} ({{< del-val "loi631_2023" >}}), the universities' targets are those «&nbsp;{{< del-val "cit_631_2023" >}}&nbsp;» [our translation: "{{< del-val "cit_631_2023_tr" >}}"], whereas the 2020 version listed both without an order of priority. Since {{< del-val "d631_2025" >}} ({{< del-val "loi631_2025" >}}), the binding opinion of the territorial health councils is added to that of the regional health agency.

- **From 2004 to 2010**: «&nbsp;{{< del-val "cit_631_2004" >}}&nbsp;» [our translation: "{{< del-val "cit_631_2004_tr" >}}"], by the two ministers.
- **From 2010 to 2020**: «&nbsp;{{< del-val "cit_631_2010" >}}&nbsp;» [our translation: "{{< del-val "cit_631_2010_tr" >}}"], among other things «&nbsp;{{< del-val "cit_631_2010b" >}}&nbsp;» [our translation: "{{< del-val "cit_631_2010b_tr" >}}"].
- **From {{< del-val "d631_2020" >}} to {{< del-val "d631_2023" >}}**: «&nbsp;{{< del-val "cit_631_2020" >}}&nbsp;» [our translation: "{{< del-val "cit_631_2020_tr" >}}"]
- **Since {{< del-val "d631_2025" >}}**: «&nbsp;{{< del-val "cit_631_obj" >}}&nbsp;» [our translation: "{{< del-val "cit_631_obj_tr" >}}"]

</details>

The ONDPS measures what followed this division. For 2021-2025, the national target set by the State was {{< del-val "onp" >}} doctors to be trained, between a minimum of {{< del-val "onp_min" >}} and a maximum of {{< del-val "onp_max" >}} (order of 13 September 2021). Universities admitted {{< del-val "admis_2021_2025" >}} students over these five years, to the second year of the first cycle or, through an alternative-entry route, to the third. In 2025, they admitted {{< del-val "admis_2025" >}} for an intake capacity of {{< del-val "capacites_2025" >}} places. The ONDPS concludes: «&nbsp;{{< del-val "cit_ondps_sat" >}}&nbsp;» [our translation: "{{< del-val "cit_ondps_sat_tr" >}}"] It also reports a forecast by the medical schools, not an observation of the new academic year: «&nbsp;{{< del-val "cit_ondps_2026" >}}&nbsp;» [our translation: "{{< del-val "cit_ondps_2026_tr" >}}"] For 2026-2030, the order of 16 October 2026, published in the *Journal officiel* (France's official gazette) of 20 October, sets for medicine a minimum threshold of {{< del-val "onp_2630_min" >}} professionals to be trained, with no maximum, that is {{< del-val "obj_an" >}} a year on average, about {{< del-val "obj_vs_admis_pct" >}}% more than the {{< del-val "admis_2025" >}} students admitted in 2025, whereas the medical schools expected no increase in their capacity for the 2026 academic year; this threshold applies over five years, not to each year. On 3 July 2025 the ministers had launched the «&nbsp;{{< del-val "cit_ondps_2630" >}}&nbsp;» [our translation: "{{< del-val "cit_ondps_2630_tr" >}}"] (ONDPS).

**Raising the national target is one of the State's levers.** The ministers set it by order on the proposal of a national conference (on its mere opinion from 1 September 2027, under a decree of 23 October 2026). But actually increasing admissions also requires suitable university capacities, possibly additional resources and, depending on the decisions envisaged, a change in the legal framework. Places, for their part, are voted on university by university; at the national level, admissions almost filled them from 2021 to 2025.

**A second lever can act within the term: residency posts.** Each year, an order of the ministers responsible for health and higher education sets, specialty by specialty, the number of posts open to students entering residency. In general practice, the order for {{< del-val "pg_an_23" >}}, the last year of the national ranking examinations (the national competition that allocated students to residency posts), opened {{< del-val "pg_mg_23" >}} posts; the order for the first year of the reform of access to residency opened {{< del-val "pg_mg_24" >}} ({{< del-val "pg_an_24" >}}), a low year; the next two opened {{< del-val "pg_mg_25" >}} ({{< del-val "pg_an_25" >}}) and {{< del-val "pg_mg_26" >}} ({{< del-val "pg_an_26" >}}). These numbers include the posts reserved for students who signed a public service commitment contract (contrat d'engagement de service public), which pays a monthly allowance during studies in return for a commitment to practise later in an area short of doctors: {{< del-val "postes_cesp_mg_2627" >}} in general practice in {{< del-val "pg_an_26" >}}. The rise therefore depends on the starting point: {{< del-val "pg_hausse_mg" >}} more open posts (+{{< del-val "pg_hausse_mg_pct" >}}%) since the low of {{< del-val "pg_an_24" >}} (counted without the posts opened that year under the former examinations, which the Court of Audit does not break down by specialty), {{< del-val "pg_hausse_mg_23" >}} (+{{< del-val "pg_hausse_mg_23_pct" >}}%) since {{< del-val "pg_an_23" >}}, and the two access regimes do not compare like for like. Across all specialties, the number of open posts went from {{< del-val "pg_tot_23" >}} in {{< del-val "pg_an_23" >}} to {{< del-val "pg_tot_24" >}} in {{< del-val "pg_an_24" >}} (plus {{< del-val "cc_ouv_anc_2024" >}} posts opened the same year under the former national ranking examinations, according to the Court of Audit), {{< del-val "postes_tot_2526" >}} in {{< del-val "pg_an_25" >}}, then {{< del-val "pg_tot_26" >}} in {{< del-val "pg_an_26" >}}: the share of general practice went from {{< del-val "mg_part_2324" >}}% to {{< del-val "mg_part_2425" >}}% (in {{< del-val "pg_an_24" >}}, without the posts of the former examinations), {{< del-val "mg_part_2526" >}}% then {{< del-val "mg_part_2627" >}}%. This lever can act sooner than an increase in admissions: for students who entered residency from the {{< del-val "an_reforme" >}} academic year onwards, a general-practice resident can qualify no earlier than {{< del-val "pg_internat" >}} years after entering residency. A student admitted to the second year and subject to the same rules can qualify no earlier than {{< del-val "duree_adm" >}} years after admission. These orders count open posts. The Court of Audit gives the number filled in general practice: {{< del-val "cc_pourv_2025" >}} of the {{< del-val "cc_ouv_2025" >}} posts opened in 2025, {{< del-val "cc_pourv_2017" >}} of the {{< del-val "cc_ouv_2017" >}} in 2017; {{< del-val "cc_vac_2025" >}} remained vacant in 2025, that is {{< del-val "cc_vac_pct_2025" >}}% of the specialty's posts, against {{< del-val "cc_vac_2017" >}} in 2017 ({{< del-val "cc_vac_pct_2017" >}}%). The procedure deliberately opens more posts than there are candidates, as the Court of Audit writes: «&nbsp;{{< del-val "cit_cc_surnombre" >}}&nbsp;» [our translation: "{{< del-val "cit_cc_surnombre_tr" >}}"] A filled post is a post chosen at allocation; later withdrawals are not counted, and these numbers say nothing about 2026.

**Can the State impose more places?** Within the legal framework currently in force, it sets the target, not the places. This concerns admissions at the start of medical studies, whose intake capacities the universities determine; residency posts, by contrast, are set each year by ministerial order. Since {{< del-val "d631_2025" >}}, if the regional health agency and the territorial health councils consider that a university's capacities do not match the targets it set itself, «&nbsp;{{< del-val "cit_631_hausse" >}}&nbsp;» [our translation: "{{< del-val "cit_631_hausse_tr" >}}"]: the law says "may", not "must". It leaves to a decree the terms of such an increase and of informing the territorial councils and the agency of the measures taken or planned, «&nbsp;{{< del-val "cit_631_moyens" >}}&nbsp;» [our translation: "{{< del-val "cit_631_moyens_tr" >}}"]; as of 13 December 2026, that decree has not been published, and the Government's schedule (its list of the implementing texts a law requires, with their planned publication dates) describes its publication as "possible" (éventuelle). The word "may" alone does not establish the absence of any obligation: one could arise from other texts or from these implementing arrangements.

**What limits the number of places?** The ONDPS does not say, and the sources read here do not establish whether this limit lies in training placements, in supervising staff or in university budgets. National saturation says nothing about each university's margins, nor about the resources that would allow its capacities to grow.

## How many students are admitted into the medical curriculum? {#admissions}

**Being admitted into the medical curriculum, in the sense of every series on this page, means obtaining a place in the second year of the first cycle, after a first year of study or through an alternative-entry route, or in the third year through an alternative-entry route.** The ONDPS does not say how many of those admitted enter the third year directly. The first year is not counted.

{{< figure-svg fichier="delais-admissions-en" alt="Annual bars of students admitted to the second year of the French medical curriculum, from 1972 to 2025: a fall to a minimum in the early 1990s, then a rise; two dotted lines mark the widening of scope in 2010 and 2011 and the end of the numerus clausus in 2021; the bars for places filled, up to 2020, are darker than those for students admitted. The values are in the text that follows." >}}Places filled under the numerus clausus from 1972 to 2020 (DREES, the health ministry's statistical service; source ONDPS), then students admitted from 2021 to 2025 (ONDPS), to the second year of the first cycle (the third for some alternative-entry routes), each at the year published by the source. No value is shifted to an assumed year of practice.{{< /figure-svg >}}

{{< fig-actions id="admissions" >}}

<div class="paire">
<div>

**Do not mechanically shift these bars to infer a year of practice**: the rules on duration have changed, students provide care before the end of the curriculum, and this series does not follow students individually until they practise.

</div>
<div>

Places filled under the numerus clausus fell by a factor of {{< del-val "rapport_baisse" >}} between 1972 and {{< del-val "an_min" >}}, then rose again. There were {{< del-val "places_1972" >}} places filled in 1972, {{< del-val "places_min" >}} in {{< del-val "an_min" >}}. According to the ONDPS, admissions in 2021-2025 exceed by {{< del-val "hausse_quinquennale" >}}% the total numerus clausus of 2016-2020, alternative-entry routes included.

</div>
</div>

Two breaks can be seen in the figure. From 2011 (partly from 2010), the DREES series adds to the main numerus clausus the supplementary numerus clausus (extra places reserved for holders of nursing and other allied-health diplomas, or of a midwifery diploma, with work experience), the alternative-entry routes (passerelles) and reorientation entries (droit au remords). In 2021, the numerus clausus disappears and the numbers come from the ONDPS, which collects admissions data from the universities: this step is not a jump in one and the same measure.

## Do students provide care before the end of the curriculum? {#avant-la-fin}

Yes, from the second cycle onwards (the stage of medical studies that precedes residency): from the first year of the second cycle until their appointment as residents, hospital medical students take part in hospital and outpatient activity, and their hospital placements are carried out under the responsibility of doctors (Public Health Code, art. R6153-46 and R6153-51). Residency goes further: in the first year, residents do their placements in hospital and in ambulatory care, «&nbsp;{{< del-val "cit_instr_sup" >}}&nbsp;» [our translation: "{{< del-val "cit_instr_sup_tr" >}}"] (interministerial instruction of 21 May 2026); in the third year, they already do an ambulatory primary-care placement under supervised autonomy (same instruction).

<div class="paire">
<div>

The last year of general practice goes further still. «&nbsp;{{< del-val "cit_supervision" >}}&nbsp;» [our translation: "{{< del-val "cit_supervision_tr" >}}"], in ambulatory practice alongside general practitioners, and as a priority in areas where the supply of care is insufficient or access to care difficult (Education Code, art. L632-2); a placement outside ambulatory practice, in hospital or elsewhere, is possible in that year only exceptionally.

</div>
<div>

During this last year, the general practice resident works as a *docteur junior*, a resident in the final, supervised phase of training. «&nbsp;{{< del-val "cit_dj1" >}}&nbsp;» [our translation: "{{< del-val "cit_dj1_tr" >}}"] A practitioner can be called on at any time, and the *docteur junior* works by delegation and under the responsibility of the practitioner to whom they report: alone for the act, then, but never without recourse. The texts organise this care; they do not measure its share of all care. Supervised participation does not by itself prove a net increase in the capacity to provide care, nor better access to care.

</div>
</div>

<details class="repli"><summary>The texts on residency and the docteur junior, quoted word for word</summary>

- **The first year of residency** (instruction of 21 May 2026): «&nbsp;{{< del-val "cit_instr_interne" >}}&nbsp;» [our translation: "{{< del-val "cit_instr_interne_tr" >}}"]
- **The last year** (Education Code, art. L632-2): «&nbsp;{{< del-val "cit_supervision" >}}&nbsp;» [translated above], by approved practitioners, «&nbsp;{{< del-val "cit_ambu" >}}&nbsp;» [our translation: "{{< del-val "cit_ambu_tr" >}}"]. The exception: «&nbsp;{{< del-val "cit_derog" >}}&nbsp;» [our translation: "{{< del-val "cit_derog_tr" >}}"]
- **The areas** (Public Health Code, art. L1434-4): «&nbsp;{{< del-val "cit_zones" >}}&nbsp;» [our translation: "{{< del-val "cit_zones_tr" >}}"].
- **The docteur junior** (Public Health Code, art. R6153-1-2): «&nbsp;{{< del-val "cit_dj1" >}}&nbsp;» [translated above] «&nbsp;{{< del-val "cit_dj3" >}}&nbsp;» [our translation: "{{< del-val "cit_dj3_tr" >}}"] «&nbsp;{{< del-val "cit_dj2" >}}&nbsp;» [our translation: "{{< del-val "cit_dj2_tr" >}}"]

</details>

## How long does a reform of the curriculum take to apply? {#epreuve-des-dates}

The fourth year of general practice makes it possible to answer this with exact dates, without projection.

- **{{< del-val "loi_date" >}}**: the law on the financing of social security for 2023 creates this year (art. 37), for students who enter residency at the start of the {{< del-val "an_reforme" >}} academic year.
- **{{< del-val "debut_conso" >}}**: the date planned by the instruction of 21 May 2026 for these residents to enter their fourth year, as *docteurs juniors*, «&nbsp;{{< del-val "cit_instr_amb" >}}&nbsp;» [our translation: "{{< del-val "cit_instr_amb_tr" >}}"].
- **In {{< del-val "fin_min" >}} at the earliest**: end of that year, since «&nbsp;{{< del-val "cit_instr_diplome" >}}&nbsp;» [our translation: "{{< del-val "cit_instr_diplome_tr" >}}"]

**The fourth year created by the law of {{< del-val "loi_date" >}} was scheduled to open for the first cohort concerned on {{< del-val "debut_conso" >}}, the date planned by the instruction of 21 May 2026, with these residents entering their last year with the status of *docteur junior*.** This cohort's diploma can be obtained in {{< del-val "fin_min" >}} at the earliest. This timetable establishes when the reform applies and when the new curriculum can be completed. It demonstrates neither additional consultations nor improved access to care. This reform must be distinguished from the decision to increase admissions, whose effects on the number of qualified doctors follow another chronology. Nor is the time a reform takes to apply the same thing as its effect on training times: the fourth year it creates opens {{< del-val "moins_quatre" >}} after the law, and it lengthens by one year the time needed to train a general practitioner. The opening date of this fourth year is the one planned by an implementing text. On 4 November 2026, the regional health agency of Provence-Alpes-Côte d'Azur recorded the arrival of its first *docteurs juniors* in general practice at their placements; as of 13 December 2026, no official national statistic gives their actual number. According to the president of the National College of General Practice Teachers (CNGE), quoted by Egora on 16 October, {{< del-val "dj_affectes" >}} docteurs juniors in general practice had been assigned at the end of the third round of the matching procedure, in mid-September, out of {{< del-val "dj_participants" >}} participants; the Conference of Deans of Medicine gave the same number on 4 November, according to APMnews. These are assignments as declared, not a count of doctors in practice.

## When will patients see the difference? {#limites}

No series on this page answers that. The statistical service of the French health ministry (DREES) wrote in 2021, about training capacities, that «&nbsp;{{< del-val "cit_dd76_objet" >}}&nbsp;»: «&nbsp;{{< del-val "cit_dd76" >}}&nbsp;» [our translation: "{{< del-val "cit_dd76_objet_tr" >}}: {{< del-val "cit_dd76_tr" >}}"] (*Les Dossiers de la DREES* no. 76). This delay concerns the number of doctors, the "demographic situation", not care: it therefore does not contradict what has been said about the care residents provide.

The number of practising doctors also depends on departures, choices of specialty and doctors who qualified abroad, who are counted as a stock present at a given date, not as a flow of arrivals: on 1 January 2026, according to the DREES, {{< del-val "etr_p26" >}}% of practising doctors had obtained their diploma abroad, against {{< del-val "etr_p12" >}}% in 2012. That is {{< del-val "etr_26" >}} doctors out of {{< del-val "tot_26" >}}. The place of the diploma does not indicate nationality, and this figure does not measure any offsetting of French training capacity. The number of doctors a patient finds nearby also depends on where doctors set up practice.

{{< figure-svg fichier="delais-generalistes-en" alt="Two index lines, base 100 on 1 January 2012: the one for all practising doctors rises until 2026; the one for practising general practitioners stays close to its starting level and ends slightly below it; 2024, a year reconstructed by the DREES, is marked with an open circle on both lines. The values are in the text that follows." >}}Practising doctors registered in the shared directory of health professionals (RPPS), all doctors and general practice, on 1 January of each year, index 100 in 2012 (DREES, published 2 July 2026). A stock, not a flow.{{< /figure-svg >}}

{{< fig-actions id="generalistes" >}}

The same DREES publication shows that the number of practising general practitioners has not increased: {{< del-val "mg_2026" >}} on 1 January 2026, against {{< del-val "mg_2012" >}} in 2012 ({{< del-val "mg_var_pct" >}}%), while the number of practising doctors as a whole rose by {{< del-val "med_hausse_pct" >}}% ({{< del-val "med_2012" >}}, then {{< del-val "med_2026" >}}). This stock depends on entries, departures and choices of specialty: it does not by itself identify the causes of its change.

This page does not describe the other clocks a promise meets, such as training law enforcement officers or the length of schooling, since their texts have not been read. One case shows that a clock can outlast the term of office; it does not say how many do.

According to DREES projections, a decision on admissions changes the number of doctors over decades; but residents provide care before graduating: in Spanish hospitals, a resident produced, net of the supervision required, about 37% of what a consultant produced.

{{< confrontation-recherche verifie="2026-12-13" publie="oui" resume="how long a decision on admissions takes, and what limits it" >}}
**What we observe.** The lengths of the curriculum written in the texts, admissions, residency posts opened and filled, and the number of practising doctors. The page does not measure access to care.

**What other studies add.** For the number of doctors, the horizon is counted in decades: in the DREES projections, admitting 20% fewer students each year from 2021 would remove 1,900 practising doctors in 2030, then 16,600 in 2040, assuming unchanged behaviour (Anguis et al., 2021). Training more does not decide where doctors will practise. In the residency cohorts of 2004 to 2007, a one-point rise in the share of residents allocated to a university is associated, on average, with a 0.4-point rise in the share of self-employed general practitioners from these cohorts practising in that university's area twelve years later (Silhol, 2024). What limits places is tracked by no national indicator, but constraints are named: training placements, a number of tenured medical teachers that stayed at about 5,500 from 2017 to 2023, supervisors for the fourth year hard to recruit (Court of Audit, 2024 and 2026).

**What weakens this reading.** Students and residents provide care before graduating, and it counts: in Spanish hospitals from 1997 to 2009, a resident produced, net of the supervision they required, about 37% of what a consultant produced (Pérez-Villadóniga et al., 2022). The length of the curriculum alone therefore does not measure the delay before any effect on care.

**What remains open.** No French study read, as of 13 December 2026, measures what one more resident or *docteur junior* adds to access to care, nor which of the named constraints limits places most.

**References read**

- Anguis, M., Bergeat, M., Pisarik, J., Vergier, N. and Chaput, H., *Quelle démographie récente et à venir pour les professions médicales et pharmaceutique ?*, Les Dossiers de la DREES no. 76, March 2021 (in French).
- Silhol, J., "La répartition géographique des internes en médecine générale : un outil de régulation des lieux d'installation ?", *Economie et Statistique / Economics and Statistics*, no. 542, 2024, pp. 17-36.
- Cour des comptes, *L'accès aux études de santé. Quatre ans après la réforme, une simplification indispensable*, December 2024; *Le troisième cycle des études de médecine*, 2026 (reports to the Senate social affairs committee, in French).
- Pérez-Villadóniga, M. J., Rodríguez-Álvarez, A. and Roibás, D., "The contribution of resident physicians to hospital productivity", *The European Journal of Health Economics*, 23, 2022, pp. 301-312.
{{< /confrontation-recherche >}}

## How should a promise that depends on training be judged? {#juger-une-promesse}

Three questions separate what such a promise can change during the term from what it can only set in motion.

1. **The clock of the texts**: what length of training does the law impose, and since when? Here, at least {{< del-val "duree" >}} years from the first year (for students who entered residency from the {{< del-val "an_reforme" >}} academic year onwards).
2. **The clock of capacity**: who decides the number of places, and are they already filled? Here, each university, every year, within a State target; according to the ONDPS, intake capacities were almost saturated from 2021 to 2025. Residency posts follow a different mechanism: their number is set each year by ministerial order, and in general practice they were almost all filled in 2025 ({{< del-val "cc_pourv_2025" >}} of the {{< del-val "cc_ouv_2025" >}} posts opened, according to the Court of Audit). Since an open post is not necessarily a filled one, it is the number of filled posts that a promise should be asked about.
3. **The clock of the effect**: what effects can emerge before graduation, and which of them can the data measure? Here, students take part in hospital and outpatient activity from the second cycle onwards, then during residency: an increase in admissions can therefore translate into additional participation in care before graduation, as the additional students admitted reach these stages of training. The data presented here establish neither a net increase in the capacity to provide care nor its effect on access to care, which depends on factors that none of these series measures.

The same grid applies to any promise whose result depends on people to be trained, provided the texts of each profession are read. A promise can begin to produce effects before the measure that implements it has run its course. But observing that it has been implemented is not enough to show that the promise was kept.

{{< appel-livre slug="un-president-peut-il-tenir-ses-promesses" sur="The clock of a promise" avis="non" >}}
This page measures one clock: the time it takes to train a doctor. The book follows a promise on access to care from its campaign statement to the point where its outcome escapes the elected official, and meets other clocks along the way: a cohort of pupils, a carbon budget, the time of a law and its decrees. It gives no voting advice. The book exists in French only.
{{< /appel-livre >}}

## Frequently asked questions {#questions-frequentes}

{{< faq-visible >}}

## Sources {#sources}

**Texts**, read on Légifrance, the official legal database (API), and in the Journal officiel data published by DILA, the legal and administrative information directorate (in French): order of 8 April 2013 on the regime of studies for the first and second cycles of medical studies, art. 1; Education Code, art. L631-1 (version in force and versions that entered into force in 2004, 2010, 2020 and 2023) and L632-2; Law no. 2022-1616 of 23 December 2022 on the financing of social security for 2023, art. 37; Public Health Code, art. R6153-1-2, R6153-46, R6153-51 and L1434-4; Constitution, art. 6, quoted in the English translation published by the Constitutional Council; orders of 13 September 2021 and 16 October 2026 setting the national multi-year targets; decree of 23 October 2026 (opinion of the national conference). Regional health agency of Provence-Alpes-Côte d'Azur, press release of 4 November 2026. Interministerial instruction no. DGOS/RH2/DGESIP/2026/44 of 21 May 2026 on the implementation of the fourth year of the diploma of specialised studies in general practice (*Bulletin officiel* of the health ministry), an implementing text without binding force (in French).

**DREES**, *Quelle démographie récente et à venir pour les professions médicales et pharmaceutique ?* [What recent and future demography for the medical and pharmaceutical professions?], Les Dossiers de la DREES no. 76, March 2021, chart 8 (source ONDPS); demography of health professionals, RPPS, published 2 July 2026 (in French).

<div class="paire">
<div>

**Orders setting the number of third-cycle medical students who may be assigned, by specialty and by territorial subdivision**, extracts of the authenticated electronic *Journal officiel* (Légifrance, in French): orders of 31 July 2023 (with its amending orders of 23 August and 14 September 2023; academic year 2023-2024), 7 July 2024 (2024-2025), 30 July 2025 (2025-2026) and 4 August 2026 (2026-2027), annexes I and II.

</div>
<div>

**Court of Audit** (Cour des comptes), *Le troisième cycle des études de médecine*, report to the Senate social affairs committee, 2026, pp. 62 (table no. 7) and 65 (table no. 10); *L'accès aux études de santé. Quatre ans après la réforme, une simplification indispensable*, report to the Senate social affairs committee, December 2024 (in French).

</div>
</div>

**ONDPS**, review of the national multi-year targets 2021-2025 for the training of doctors, midwives, dentists and pharmacists, note of 19 December 2025 (in French).

**Supplementary numerus clausus**: order of 26 July 2010 on the number of students admitted at the end of the common first year of health studies to continue medical, dental, pharmaceutical or midwifery studies (NOR ESRS1016559A), arts. 1 and 2, repealed in 2019; answer of the Ministry of Social Affairs to written question no. 51269, *Journal officiel* of the National Assembly, 29 September 2015 (in French).

**Assignments of docteurs juniors**, statements reported by the press: Egora, “3 000 docteurs juniors de médecine générale en novembre ? Ce que disent vraiment les chiffres”, 16 October 2026 (data of the National College of General Practice Teachers); Vidal, 5 November 2026, after an APMnews dispatch of 4 November 2026 (Conference of Deans of Medicine) (in French).

**Download the data** (CC BY 4.0 licence): [CSV](/promesses_delais.csv), long format; [JSON](/promesses_delais.json), with definitions and the record of the checks (field names and some labels in French). The 12 October 2026 version of this dataset, which includes the page's revision, is archived on Zenodo, with the six others of the same series and their methods note, under a permanent identifier for citation: [doi:10.5281/zenodo.23307900](https://doi.org/10.5281/zenodo.23307900) (all versions: [doi:10.5281/zenodo.23212664](https://doi.org/10.5281/zenodo.23212664)); the additions and corrections made since (2026-2030 national targets and bounds of the 2021-2025 ones, residency posts, posts filled according to the Court of Audit, practising doctors from 2012 to 2026) are not yet included.

<details class="repli"><summary>How these figures were checked, and the gap that remains</summary>

The figures drawn from the texts and series, the quotations, checks and charts are produced by a single script; those cited in the "Tested against the research literature" block come from the literature. Durations and quotations are read in the archived texts, the DREES series in its file, and the dates of the fourth-year timetable in the law and in the instruction. The admissions from 2021 to 2025 and the five-year totals, published as an image by the ONDPS, are transcribed: the script checks the sum of the annual admissions against the printed total (an error in one year offset by another would go unnoticed), finds that total, the 2025 admissions and capacity and the national target in the text of the document, compares the totals from 2001 to 2015 with the DREES series, and checks that the 2016-2020 total, read twice on the image, reproduces the increase and the annual average that the text prints. Residency posts for 2024 to 2026 are read in the orders from the position of the cells; those for 2023, published as images, were read by eye; for each annex, the script checks that the sum of the posts of the twenty-eight university hospitals equals the published total. It stops if a piece of data no longer meets the conditions on which the main sentences depend.

**The year of the curriculum that those admitted in 2021-2025 enter.** The law provides that candidates «&nbsp;{{< del-val "cit_631_pass" >}}&nbsp;» [our translation: "{{< del-val "cit_631_pass_tr" >}}"] (Education Code, art. L631-1). The ONDPS counts intake capacities as places offered «&nbsp;{{< del-val "cit_ondps_cae1" >}}&nbsp;» [our translation: "{{< del-val "cit_ondps_cae1_tr" >}}"] and specifies that «&nbsp;{{< del-val "cit_ondps_onp_pass" >}}&nbsp;» [our translation: "{{< del-val "cit_ondps_onp_pass_tr" >}}"]. It compares those admitted with the total numerus clausus of 2016-2020, which includes alternative-entry routes. It does not publish the share of those admitted to the third year.

**The {{< del-val "hausse_quinquennale" >}}% increase.** According to the ONDPS, {{< del-val "admis_2021_2025" >}} students were admitted to the second year or, through an alternative-entry route, to the third, from 2021 to 2025. The total numerus clausus of 2016-2020, alternative-entry routes included, was {{< del-val "admis_2016_2020" >}} places. The ONDPS thus compares students admitted with places, treating the numerus clausus as a number of admissions, an assumption it considers sound for medicine.

**The gap between the two sources.** The DREES series matches exactly the five-year totals published by the ONDPS for 2001-2005, 2006-2010 and 2011-2015. For 2016-2020, the sum of the DREES values exceeds the ONDPS total by {{< del-val "ecart_2016_2020" >}} places, about {{< del-val "ecart_pct" >}}% of that total. That total, read twice on the image, is the only one of the two that reproduces the {{< del-val "hausse_quinquennale" >}}% increase printed by the ONDPS (the DREES sum would give {{< del-val "hausse_drees" >}}%): the gap is not a reading error. The DREES value for 2020 carries an asterisk whose legend was not found. The gap is published, not corrected.

</details>

{{< reutiliser figures="figures_delais" jeu="promesses_delais" sources="Légifrance, Constitutional Council, Bulletin officiel, DREES, ONDPS and Court of Audit" donnees="The lengths of the general practice curriculum and of the term read in the texts, the places filled under the numerus clausus from 1972 to 2020, the students admitted to the second year (or the third, through an alternative-entry route) from 2021 to 2025, the residency posts opened from 2023-2024 to 2026-2027, in general practice (including those of public service commitment contract signatories) and across all specialties, the general-practice residency posts opened and filled in 2017 and 2025 according to the Court of Audit, the 2026-2030 national target (minimum and value per year), all practising doctors and practising general practitioners from 2012 to 2026, and the practising doctors who qualified abroad in 2012 and 2026; these series also exist as CSV, in long format, readable in a spreadsheet, and the JSON adds the definitions and the record of the checks." >}}
Under the rules applying to students who entered residency from the {{< del-val "an_reforme" >}} academic year, training a general practitioner in France takes at least {{< del-val "duree" >}} years from the first year, {{< del-val "nfois" >}} the length of a presidential term; comparison of scale only. The number of medical students is decided at three tiers: the State's target, then the targets that each university sets on the binding opinion of the regional health agency and, since {{< del-val "d631_2025" >}}, of the territorial health councils, and the capacities it votes on. Places filled fell by a factor of {{< del-val "rapport_baisse" >}} between 1972 and {{< del-val "an_min" >}}, before rising again; {{< del-val "admis_2021_2025" >}} students were admitted to the second year (or the third, through an alternative-entry route) from 2021 to 2025.
{{< /reutiliser >}}
