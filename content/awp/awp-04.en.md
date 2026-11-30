---
title: "Energy transition or entropic transfer?"
awp_number: "AWP-04"
date: 2026-04-06
lastmod: 2026-11-30
draft: false
date_suit: ["empreinte_carbone", "empreinte_matieres"]  # valeurs affichees (raccourcis empreinte-val, matieres-val)
journal:  # revisions qui changent la lecture de la page
  - {date: 2026-11-30, texte: "France's material footprint added (Eurostat, 2010-2023): two material accounts, with no growing displacement of extraction abroad in tonnes, and metal ores extracted almost entirely outside the territory."}
  - {date: 2026-11-29, texte: "Page expanded after two rounds of adversarial checking: INSEE footprint data (1990-2025 series) and Insee Analyses No. 126; mining shares dated (IEA, 2023); Cigéo cost per the order of 30 March 2026; gap between two accounting measures not presented as proof of displacement; rebound effect distinguished from the return of disorder (AWP-07 v2); three assessment criteria."}
outputs:
  - HTML
  - BibTeX
  - RIS
  - EndNote
description: "Can the energy transition reduce some environmental harm while shifting other burdens elsewhere? This working paper brings together carbon accounting, mineral extraction, technological debt and the rebound effect to examine where and when the costs of the transition arise and who bears them, and proposes three criteria for assessing its results."
doi_zenodo: "10.5281/zenodo.19439921"
wikidata_qid: "Q139771992"  # same work item as the FR paper — feeds ScholarlyArticle sameAs
url_zenodo: "https://zenodo.org/records/19439921"
ssrn_url: "https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6615305"
jel_codes: ["Q42", "Q56", "O33"]
keywords: ["energy transition", "anthropy", "entropic transfer", "mining", "rebound effect", "Jevons paradox"]
faq:
  - question: "Does the energy transition reduce social entropy?"
    answer: "The framework of anthropy does not deny the reductions achieved. It also asks what the transition shifts in space (extraction, refining), defers in time (waste, end of life) and generates (new uses), and what makes these costs more or less visible."
  - question: "What is the Jevons effect in this context?"
    answer: "It is the extreme case of the rebound effect: when increased use raises consumption above the level that would have prevailed without the efficiency gain. The working paper, in its March 2026 version, read it as a manifestation of returning disorder; version 2 of AWP-07 (November 2026) specifies that the rebound can add a new burden without being, on its own, the return of previously displaced disorder."
pdf_url: "https://zenodo.org/records/19439921/files/AWP-04_Energy_Transition_or_Anthtopic_Transfer_EN.pdf"
language: "en"
publication_date: "2026-04-06"
translation:
  doi: "10.5281/zenodo.19269244"
  url: "/awp/awp-04/"
  title: "Transition énergétique ou transfert entropique ?"
  is_canonical: true
related:
  - awp-02
  - awp-03
  - awp-06
related_book: "anthropie-ordre-ici-dette-ailleurs"
---

Can the energy transition reduce environmental harm while shifting other burdens elsewhere? Decarbonising electricity generation, electrifying transport and improving energy efficiency can bring substantial benefits. Yet benefits and costs do not necessarily arise in the same places or at the same time. Nor are those who benefit always those who bear the costs.

Published in March 2026, this working paper applies [anthropy](/en/quest-ce-que-lanthropie/) — the hypothesis that social systems displace disorder rather than resolve it — to the energy transition. Mineral extraction, technological debt, the limitations of carbon accounting and the rebound effect have long been studied, often from different perspectives. The paper's contribution lies in bringing them together in a common analytical framework: where and when costs arise, who bears them, and what makes them more or less visible.

## Reducing harm or shifting it elsewhere? {#reduire-ou-deplacer}

The paper does not dispute the benefits of the energy transition. Rather, it asks under what conditions these benefits are achieved. A transition can reduce existing harm, shift other burdens elsewhere and generate additional costs, and these three processes can coexist. The paper acknowledges genuine technological advances, including the rapid expansion of solar power and falling battery costs, while leaving their overall balance of benefits and costs unresolved.

| Intended benefit | Burden to examine | What may obscure it |
|---|---|---|
| Electric mobility | Mineral extraction and processing | Geographical distance and complex supply chains |
| Low-carbon nuclear power | Long-term radioactive waste management | The time lag between benefits and costs |
| Renewable energy generation | End-of-life management of equipment | A focus on the operational phase |
| Greater energy efficiency | Increased demand | A focus on efficiency per unit alone |

This table provides an analytical framework rather than an overall assessment of these technologies.

## Two ways of accounting for emissions {#deux-comptabilites}

The first measures the emissions of French resident units, the economic agents resident in France. The second, France's carbon footprint, estimates the emissions associated with domestic final demand, including investment, regardless of where goods and services are produced. According to INSEE, between {{< empreinte-val "annee_depart" >}} and {{< empreinte-val "annee" >}}, emissions from resident units fell by {{< empreinte-val "evol_emissions" >}}% and the carbon footprint by {{< empreinte-val "evol_empreinte" >}}%; emissions embodied in imports went from {{< empreinte-val "importee_depart" >}} to {{< empreinte-val "importee" >}} Mt, and their share of the footprint from {{< empreinte-val "part_importee_depart" >}}% to {{< empreinte-val "part_importee" >}}%.

The reduction in emissions is real, but the composition of the footprint has changed. Trends also vary over time: according to the series published in October 2026, the footprint increased between 1990 and 2010, before declining at a rate close to that of emissions from resident units. Another INSEE study finds that, between 2010 and 2025, the footprint excluding households' direct emissions fell by 23% while domestic final demand rose by 18% in volume, mainly because products were decarbonised ([Insee Analyses No. 126](https://www.insee.fr/en/statistiques/9089562)). Not every improvement is a mere displacement.

Material use can also be measured in two ways. Domestic material consumption adds domestic extraction and imports, then subtracts exports, with trade counted at the weight of the products. The material footprint counts these flows in raw material equivalents, that is, including the materials extracted upstream to produce them: it thus estimates the worldwide extraction required by French final demand. According to [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/env_ac_rme/default/table?lang=en), between {{< matieres-val "annee_depart" >}} and {{< matieres-val "annee" >}}, France's material footprint went from {{< matieres-val "rmc_depart" >}} to {{< matieres-val "rmc" >}} million tonnes and its domestic material consumption from {{< matieres-val "dmc_depart" >}} to {{< matieres-val "dmc" >}} million. Net imports, in raw material equivalents, accounted for between {{< matieres-val "part_min" >}}% and {{< matieres-val "part_max" >}}% of the footprint through {{< matieres-val "annee_avant" >}}, then {{< matieres-val "part" >}}% in {{< matieres-val "annee" >}}, a single year that is not enough to establish a trend; in accounting terms, this last fall is mostly due to fossil fuels. Across all materials combined, these figures therefore show no sustained increase in the weight of net imports in the footprint; they rule out neither shifts specific to one material nor changes in supply dependencies. Tonnages add up very different materials: they measure neither the severity of damage nor the vulnerability of supply.

The original working paper treated the gap between the two measures as evidence of displacement. Differences between accounting measures do not, in themselves, establish that emissions have been displaced, or that the energy transition caused such displacement. An indicator can be accurate within its defined scope without capturing the phenomenon in its entirety: this is what the paper calls invisibilisation — not necessarily concealment, but the selection of what measuring instruments make visible. At the corporate level, the GHG Protocol's Scope 3 emissions illustrate the difficulty of measuring indirect emissions beyond the activities a company directly controls; the European Union's Carbon Border Adjustment Mechanism seeks, among other objectives, to address the risk of carbon leakage.

## Where are the costs of the transition borne? {#ou-sont-supportes-les-couts}

Many clean energy technologies depend on minerals whose extraction and processing are geographically concentrated. In its *Energy Technology Perspectives 2023*, the International Energy Agency estimated that the Democratic Republic of the Congo accounted for 70% of global cobalt production, and China for 60% of rare earth extraction and 90% of refining. Eurostat's material accounts give an order of magnitude for France: in {{< matieres-val "annee" >}}, its metal ore footprint reached {{< matieres-val "metaux_rmc" >}} million tonnes, and almost none of this ore is extracted on its territory. It was {{< matieres-val "metaux_ratio" >}} times its domestic consumption of these ores, a gap that partly reflects the ore mobilised upstream of imported metals and products; it does not measure a displacement of extraction. A dependency can, moreover, become more strategic without becoming heavier in tonnes. Between an electric car driven in Europe and the cobalt mines of Kolwezi lie thousands of kilometres, refining operations, contracts and subcontracting chains. This distance does not cancel the benefits of electrification, but it makes some of its material and human costs harder to perceive. A meaningful comparison must consider the entire life cycle, including the costs of conventional internal combustion engine vehicles, and innovation can reshape these dependencies, as cobalt-free lithium iron phosphate (LFP) batteries show.

The paper compares this spatial dissociation with a historical precedent, the silver mines of Laurion, whose exploitation helped sustain Athenian democracy. The analogy illuminates a mechanism; it does not demonstrate it.

## When will the costs of the transition be borne? {#quand-les-couts-seront-supportes}

The paper identifies three areas of technological debt, understood here as costs and responsibilities extending into the future. The first concerns radioactive waste: under a French ministerial order of 30 March 2026, the reference industrial cost of the Cigéo deep geological repository was set at €33.36 billion at January 2025 prices, excluding the taxation applicable to the project, over a reference period of 151 years beginning in 2016. The second concerns renewable energy infrastructure: composite wind turbine blades, solar panels and batteries requiring end-of-life treatment. The third concerns digital technologies: electronic waste, equipment obsolescence and infrastructure replacement.

Deferred material costs do not necessarily entail deferred financing. Making financial provision today can reduce the burden passed on to future generations, without eliminating the responsibilities and risks that may persist over the long term.

## When greater efficiency increases demand {#gains-efficacite-usages}

Improvements in energy efficiency do not always translate into equivalent energy savings. If greater efficiency stimulates demand, some of the expected savings may be offset: this is the [rebound effect](/en/rebound-effect/). When the resulting increase in demand raises consumption above the level that would have prevailed without the efficiency improvement, the outcome is known as the Jevons paradox. Larger lit areas or heavier vehicles may offset efficiency gains, although neither observation alone establishes the Jevons paradox.

New uses of technology can also generate additional energy demand, independently of rebound effects: in its 2026 base case, the International Energy Agency projects that global data centre electricity consumption could rise from around 485 TWh in 2025 to 950 TWh in 2030. The working paper, in its March 2026 version, interpreted the rebound effect as a manifestation of returning disorder. Version 2 of [AWP-07](/en/awp/awp-07/), published in November 2026, refines this interpretation: a rebound effect can generate an additional burden without necessarily involving the return of previously displaced disorder.

## How can the displacement of costs be limited? {#limiter-les-transferts}

Rather than seeking to eliminate all displacement — an objective the anthropy hypothesis regards as unattainable — the paper proposes three complementary assessment criteria:

- **reduce spatial distance**: where possible and relevant, narrow the geographical gap between those who benefit and the places where costs are incurred. Where are the consequences borne?
- **limit deferral**: reduce the burdens left untreated or unfunded for future generations — a contemporary reading of the paper's criterion, which calls for shortening the lag between benefit and cost. What obligations are we passing on?
- **make transfers visible**: identify residual burdens and those who bear them, so that they can be assessed and subjected to public and political scrutiny. What do we know about the consequences of our choices?

These criteria complement conventional environmental assessments rather than replace them: local production is not necessarily less polluting, and deferred management is not necessarily less effective when appropriate funding and safeguards are in place. The paper acknowledges that the distribution of costs between social groups within consuming countries remains outside its scope.

## Rethinking what makes a transition successful {#criteres-de-reussite}

The framework of anthropy is not an argument for or against the energy transition. It raises a different question: what makes a transition successful? A transition should be assessed not only by what it improves, but also by what it displaces, what it defers and what it generates. The paper ultimately invites us to reverse the usual order of enquiry: first establish the levels of consumption and the constraints we regard as non-negotiable, then examine the transition pathways compatible with them. Set the thresholds first, then define the pathways.
