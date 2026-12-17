---
title: "Can the French president call a referendum?"
url: /en/can-the-french-president-call-a-referendum/
description: "Who can put a text to a referendum in France, by which route (articles 11, 89 and 88-5 of the Constitution) and on which subjects; what the {ref.N} national referendums of the Fifth Republic decided, as at {ref.arrete}, and what became of the {ref.S} shared-initiative bills reviewed by the Conseil constitutionnel, with their grounds quoted. Conseil constitutionnel register, checked against the Journal officiel; open data."
chapo: "Yes, through three routes, but none depends on him alone: for a Government Bill, it takes a recommendation from the Government while Parliament is in session or a joint motion of the two Houses, and a subject defined by article 11; for an amendment to the Constitution, it takes a vote of the two Houses in identical terms; for the accession of a State to the European Union, a referendum is the rule unless Parliament authorises the Congress route and the president chooses it. From 4 October 1958 to {ref.arrete}, {ref.N} national referendums were held, the last one on {ref.dernier}. Since {ref.rip_depuis}, members of Parliament backed by voters have also been able to initiate a procedure, the shared initiative, that may lead to a referendum: as of {ref.arrete}, of {ref.S} bills examined by the Conseil constitutionnel (Constitutional Council), {ref.C} met the conditions and could gather support; none has led to a vote."
date: 2026-10-06
lastmod: 2026-12-13
journal:  # révisions qui changent la lecture de la page (partials/page-date-visible.html affiche la plus récente)
  - {date: 2026-12-13, texte: "Register checked as at 11 December 2026, with no new referendum or decision; the answer on the first screen; the practice of article 89 and the subjects of the votes; the interpretative reservation on dissolution, with its limits, and what the consideration that avoids a referendum is; a confrontation with the research literature. The same day, after publication: the sentence on the choice of a referendum in 2005 restored to its author, Pierre Martin, with his reservation, and Laurence Morel's reading added."}
  - {date: 2026-11-19, texte: "Clarification: checking the one-fifth threshold of signatories falls to the Constitutional Council; the page no longer suggests a role for the number of signatories; decision No. 62-20 DC is added to the sources; Article 88-5 appears in the “With whom?” grid."}
  - {date: 2026-11-18, texte: "Corrections after a review of the sources and adversarial checking of the legal reading: the quotation of Article 89 includes the time condition of Article 42; the motion provided for by Article 88-5 is described as the text describes it; the page quotes the Constitutional Council on the shared-initiative bill (decision no. 2013-681 DC, recital 30); the acronym RIP and the two meanings of “proposition” are defined."}
# English version of the "Referendum" further topic of the "Presidential promises" dossier (FR:
# content/un-president-peut-il-recourir-au-referendum/_index.md). Same tokens, same keys: values come from the
# affichage_en block of data/promesses_referendum.json (scripts/update_promesses_referendum.py). The Constitution is quoted
# in the English translation published by the Conseil constitutionnel; other French texts in French, with our translation
# (keys *_tr).
donnees: [promesses_referendum]
og_title: "Can the French president call a referendum? The register of referendums of the Fifth Republic and the shared initiative — S. Lalut"
og_image: "images/og-referendum-promesse-en.jpg"
og_image_alt: "Share card: \"Nine national referendums since 4 October 1958\" — timeline of France's national referendums, with the share of 'yes' among valid votes; seven adopted, two rejected (1969 and 2005); none since 29 May 2005, as at 11 December 2026."
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html)
  jeu: "promesses_referendum"
  nom: "National referendums of the French Fifth Republic and the shared-initiative referendum: register as at 11 December 2026"
  description: "Register of the national referendums whose results were proclaimed by the Conseil constitutionnel since 1958 (registered voters, voters, valid votes, yes, no, outcome, article of the Constitution), matched vote by vote against the Journal officiel (decree putting the text to the vote, promulgated act); decisions of the Conseil constitutionnel on bills introduced under article 11, paragraph 3 (outcome, condition not met, grounds quoted with their paragraph number, signatures collected). Source: DILA CONSTIT database, as at {ref.arrete}."
  couverture_temporelle: "1958/2026"
  couverture_spatiale: "France"
  variables:
    - {nom: "National referendums: registered voters, voters, valid votes, yes, no", unite: "voters"}
    - {nom: "Bills under article 11: outcome of the Conseil constitutionnel's review, condition of article 45-2, grounds quoted, signatures collected", unite: "decisions; voters"}
  sources:
    - "https://echanges.dila.gouv.fr/OPENDATA/CONSTIT/"
    - "https://www.conseil-constitutionnel.fr/en/constitution-of-4-october-1958"
    - "https://www.legifrance.gouv.fr/loda/id/LEGITEXT000006071194"
  mots: ["referendum", "France", "article 11", "article 89", "article 88-5", "shared-initiative referendum", "Conseil constitutionnel", "Fifth Republic", "promises"]
  fichiers: ["promesses_referendum.csv", "promesses_referendum.json"]
  doi: "10.5281/zenodo.23212664"
  apropos: "electoral promises and French political institutions"
faq:
  - question: "Can the French president hold a referendum whenever he wants?"
    answer: "No, not alone and not on just any subject. Under article 11 of the Constitution, he may submit to a referendum a Government Bill \"{ref.cit_art11_1}\", and only on the subjects the article lists. An amendment to the Constitution (article 89) must first be passed by the two Houses in identical terms. For the Government Bill authorising the ratification of a treaty on the accession of a State to the European Union (article 88-5), a referendum is the rule. Parliament may authorise its adoption by Congress, by a motion passed in identical terms by a three-fifths majority in each House, and the president then chooses it or not; in Congress, the Bill must obtain three fifths of the votes cast."
  - question: "Must the president call a referendum when he receives a recommendation or a bill?"
    answer: "For article 11, the French text says that he \"peut soumettre\" (may submit) on a recommendation from the Government or a joint motion of the two Houses: the recommendation is required, but the article does not oblige him to act on it. For the shared initiative, once the bill has gathered the support of one tenth of voters and at least one of the two Houses has not considered it within the time limit set by the institutional act, the French text of article 11 reads \"la soumet\" (submits it), whereas the published English translation reads \"may submit it\"; this page reads this step as an obligation. For a Government Bill to amend the Constitution passed by the two Houses, article 89 leaves him the choice of Congress instead of a referendum."
  - question: "Does the shared-initiative referendum allow citizens to trigger a referendum?"
    answer: "Not on their own. The initiative belongs to one fifth of the members of Parliament; registered voters support it, and one tenth of them is required. The Conseil constitutionnel first reviews the bill. From {ref.rip_depuis} to {ref.arrete}, it reviewed {ref.S}; {ref.C} was found to meet the statutory conditions and collected {ref.soutiens} signatures of support, against {ref.seuil} required. None was put to a referendum."
ressource:  # index /en/resources/ (layouts/ressources/list.html)
  type: ["juridique-institutionnel"]  # protocole de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/un-president-peut-il-recourir-au-referendum.md"  # fiche de conception (règle 12 du site)
  bloc: "promesses"
  livres: ["un-president-peut-il-tenir-ses-promesses"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 60
  prolongement: true
  nature: "Conseil constitutionnel register, checked against the Journal officiel; open data"
  refonte: "2026-12-13"
onglet:  # "Further topics" panel of the dossier bar (partials/barre-bloc.html)
  long: "Can the French president call a referendum?"
  court: "Referendum"
  role: "register and shared initiative"
---

<div class="carte-point carte-point--lecture">

<p class="carte-point__titre">Whom does the president need in order to put a text to a referendum?</p>

To put a text to a referendum, the president **never acts on his initiative alone**: he needs a recommendation from the Government or from both Houses (article 11), or a vote of the two Houses in identical terms (article 89). In the two other cases, the French text is worded in the indicative: the president puts to a referendum a shared-initiative bill, tabled by members of Parliament and backed by voters, that at least one of the two Houses has not considered within the time limit (article 11; see [below](#initiative-partagee)), which this page reads as an obligation; for the accession of a State to the European Union, the referendum is the rule, unless Parliament authorises the Congress route and the president chooses it (article 88-5). Nor does he freely choose the subject, which article 11 defines. And the referendum is not the only route for an amendment to the Constitution: a Government Bill may instead be submitted by the president to Congress, the route taken by every amendment made under article 89 but one.

<div class="carte-point__acces">

Direct access: [the three routes](#qui-peut) · [the nine votes](#registre) · [the shared initiative](#initiative-partagee) · [judging a referendum promise](#grille)

</div>

</div>

{{< reutiliser-ancre >}}

Promising to put a reform to the voters means promising to use a route other than a parliamentary vote alone. The French Constitution provides for it: "{{< ref-val "cit_art3" >}}" (art. 3). This page sets out who can put a text to a referendum, by which route and on which subjects, then, from the register of the Conseil constitutionnel, matched vote by vote against the Journal officiel (the French official gazette), what the votes held so far decided and what became of the shared-initiative bills. It rests on the letter of the texts, the decisions cited and the official documents we read, and keeps apart what the texts say, what has been applied and what the Conseil constitutionnel has inferred from them; it is not legal advice. The Constitution is quoted in the English translation published by the Conseil constitutionnel; other French texts are quoted in French, followed by our translation.

## Who can put a text to a referendum? {#qui-peut}

Three articles of the Constitution allow a text to be put to a national referendum: article 11 for a Government or Private Member's Bill, article 89 for an amendment to the Constitution, article 88-5 for the accession of a State to the European Union. They do not leave the president the same latitude: depending on the route, he decides on a recommendation he does not make himself, he decides after a vote of the two Houses (the National Assembly and the Senate), or he submits the ratification Bill because the article provides that it "shall be submitted" to a referendum. Three articles, but four procedures: article 11 also opens the shared initiative, in which members of Parliament backed by voters initiate the procedure ([below](#initiative-partagee)).

**Article 11, for a Government Bill.** The recommendation comes from the Government, when Parliament is in session, or from the two Houses jointly, by a motion; it is published in the Journal officiel. The president then decides: he may "{{< ref-val "cit_art11_peut" >}}", on one of the subjects the article lists (the organisation of the public authorities, reforms of economic, social or environmental policy and the public services contributing to it, the ratification of certain treaties). Where it is the Government that recommends, it makes a statement before each House, followed by a debate. The article says "may": the recommendation is required, but the text does not oblige the president to act on it. He signs the instrument of submission alone: article 19 lists it among the exceptions to countersignature, that is, to the signature of the Prime Minister (and, where required, of the ministers responsible) added to that of the president (see [what the president can decide alone](/en/what-can-the-french-president-decide-alone/)). If the text is adopted, the president promulgates the act within fifteen days.

<details class="repli"><summary>Article 11, word for word</summary>

The president may "{{< ref-val "cit_art11_peut" >}}", but only "{{< ref-val "cit_art11_1" >}}", and on a subject the article defines: "{{< ref-val "cit_art11_objet" >}}". Where the referendum is held on the recommendation of the Government, "{{< ref-val "cit_art11_decl" >}}". If the text is adopted, "{{< ref-val "cit_art11_promulgue" >}}".

</details>

**Article 89, for an amendment to the Constitution.** The text may come from the Government: the president presents it on the recommendation of the Prime Minister, and it is then called a Government Bill. It may also come from deputies or senators: it is then a Private Member's Bill. Either way, it must "{{< ref-val "cit_art89_identiques" >}}", then be approved by referendum. The Government Bill, and it alone, has a second route: the president may submit it to Parliament convened in Congress, where it must obtain three fifths of the votes cast. A Private Member's Bill to amend the Constitution can therefore only be finally adopted by referendum. In practice, according to the National Assembly, every amendment made under article 89 since 1958 came from a Government Bill, and only one, that of 2000 on the five-year term, was approved by referendum; the others were approved by Congress (summary sheet No. 55, March 2024). The decision to convene Congress is not among the exceptions listed in article 19; going by the letter of that article, it is countersigned.

<details class="repli"><summary>Article 89, word for word</summary>

"{{< ref-val "cit_art89_init" >}}" A Government Bill or a Private Member's Bill must "{{< ref-val "cit_art89_identiques" >}}". Once the text is passed: "{{< ref-val "cit_art89_ref" >}}" However, "{{< ref-val "cit_art89_voies" >}}", where it must obtain three fifths of the votes cast. The article also sets limits to any amendment: "{{< ref-val "cit_art89_limites" >}}"

</details>

**Article 88-5, for the accession of a State to the European Union.** Here the referendum is the rule: the Government Bill authorising the ratification of an accession treaty is submitted to a referendum by the president. Parliament can open another route: by a single motion, passed by a three-fifths majority in each House, it may authorise the adoption of the Bill under the Congress procedure; the president may then submit the Bill to Parliament convened in Congress, where it must obtain three fifths of the votes cast. The article does not cover all accessions: the constitutional act of 23 July 2008 (art. 47) excludes some of them, depending on the date on which the European Council decided to convene the conference that prepared them. The instrument of submission is not in the list of article 19 either: it is countersigned. None of the {{< ref-val "N" >}} votes in the register was held under this article. What France decides alone or with the other Member States is the subject of [another page of this dossier](/en/what-can-france-decide-in-the-european-union/).

<details class="repli"><summary>Article 88-5 and its exception (constitutional act of 2008), word for word</summary>

"{{< ref-val "cit_art88_5_1" >}}" However, "{{< ref-val "cit_art88_5_2" >}}", that is, by Congress, with three fifths of the votes cast. Under the constitutional act of 23 July 2008 (art. 47), quoted here in the Conseil constitutionnel's translation, "{{< ref-val "cit_art88_5_2004" >}}"

</details>

While the presidency is vacant, the President of the Senate, who exercises it provisionally, cannot use the article 11 referendum, and article 89 cannot be applied (article 7).

**The Conseil constitutionnel oversees; it submits nothing.** "{{< ref-val "cit_art60" >}}" (art. 60). Article 61 also has it review "{{< ref-val "cit_art61" >}}": this is the shared-initiative route, below.

## How many referendums have been held, and what did they decide? {#registre}

<div class="figure-lecture">
{{< figure-svg fichier="referendum-registre-en" alt="Timeline from 1958 to 2026: one stem per national referendum, filled for an adopted text, hollow for a rejected one, its height giving the share of yes votes among valid votes; a line marks half of the valid votes; a shaded area covers the years since the last vote, in 2005. The values are in the table below the figure." >}}National referendums whose results were proclaimed by the Conseil constitutionnel, from 4 October 1958 to {{< ref-val "arrete" >}}. Excludes the referendum of 28 September 1958 (adoption of the Constitution, before the Conseil was created) and local consultations. Yes is shown as a share of valid votes and turnout as a share of registered voters: in 2000, {{< ref-val "oui_2000" >}}% yes among valid votes, with a turnout of {{< ref-val "part_2000" >}}% of registered voters.{{< /figure-svg >}}
<div class="figure-lecture__texte">
<div class="resultat-phrase">

From 4 October 1958 to {{< ref-val "arrete" >}}, {{< ref-val "N" >}} national referendums were held in France; the proposed text was approved in {{< ref-val "A" >}} and rejected in {{< ref-val "R" >}}, and the last one took place on {{< ref-val "dernier" >}}.

</div>
</div>
</div>

{{< fig-actions id="registre" >}}

{{< ref-tableau "registre" "The votes in a table" >}}

{{< ref-val "n_loi" >}} votes were held under article 11, {{< ref-val "n_rev" >}} under article 89: the five-year presidential term, in 2000. Two Bills put to the vote under article 11 nevertheless concerned the Constitution itself: the 1962 Bill, adopted, which amended its articles 6 and 7 so that the president would be elected by direct universal suffrage (Act No. 62-1292 of 6 November 1962), and the 1969 Bill, rejected. This use of article 11 to amend the Constitution was contested: when the President of the Senate referred the 1962 Act to it, the Conseil constitutionnel held that it had no jurisdiction (decision No. 62-20 DC of 6 November 1962); according to the National Assembly, the practice has not been used since the failure of 1969. None of the {{< ref-val "N" >}} votes concerned a reform of economic, social or environmental policy: that subject entered article 11 only in two stages, in 1995 and then in 2008, and it is the one the shared-initiative bills invoked.

Turnout ranged from {{< ref-val "part_min" >}}% ({{< ref-val "part_min_an" >}}) to {{< ref-val "part_max" >}}% ({{< ref-val "part_max_an" >}}). The two texts were rejected in 1969 (regions and Senate), with {{< ref-val "non_1969" >}}% of valid votes cast for No, and in 2005 (Treaty establishing a Constitution for Europe), with {{< ref-val "non_2005" >}}%.

## Has the shared-initiative referendum ever succeeded? {#initiative-partagee}

<div class="paire">
<div>

The shared-initiative referendum (*référendum d'initiative partagée*, RIP), another procedure created by the 2008 constitutional amendment, has applied since 1 January {{< ref-val "rip_depuis" >}}: a referendum may be held "{{< ref-val "cit_art11_rip" >}}". It is not a citizens' initiative: the text comes from members of Parliament, and voters support it.

</div>
<div>

The process has always stopped short of a vote: from {{< ref-val "rip_depuis" >}} to {{< ref-val "arrete" >}}, {{< ref-val "S" >}} bills were referred to the Conseil constitutionnel, {{< ref-val "C" >}} was found to meet the statutory conditions, none gathered the support of one tenth of registered voters, and none was therefore put to a referendum. Even past that threshold, a last filter would remain: a single consideration by each House, even without passing the bill, rules out a referendum.

</div>
</div>

The procedure has four steps.

1. At least one fifth of the members of Parliament table a bill: «&nbsp;{{< ref-val "cit_lo1" >}}&nbsp;» (institutional act of 6 December 2013, art. 1; our translation: "{{< ref-val "cit_lo1_tr" >}}").
2. The Conseil constitutionnel checks, «&nbsp;{{< ref-val "cit_o45_2_delai" >}}&nbsp;» (our translation: "{{< ref-val "cit_o45_2_delai_tr" >}}"), that the one-fifth threshold is met, that the subject falls under article 11, that the bill respects two time limits, and that no provision is contrary to the Constitution (ordinance of 7 November 1958, art. 45-2). The two time limits are those of article 11: the bill "{{< ref-val "cit_art11_abrog" >}}", and, after a rejection by the people, "{{< ref-val "cit_art11_deux_ans" >}}".
3. If it meets the conditions, registered voters can support it: «&nbsp;{{< ref-val "cit_lo4" >}}&nbsp;» (institutional act, art. 4; our translation: "{{< ref-val "cit_lo4_tr" >}}").
4. If one tenth of registered voters has supported it, the Conseil constitutionnel so declares, and each of the two Houses has six months from the publication of that decision in the Journal officiel to consider the bill: «&nbsp;{{< ref-val "cit_lo9_susp" >}}&nbsp;» (institutional act, art. 9; our translation: "{{< ref-val "cit_lo9_susp_tr" >}}"). The Conseil constitutionnel added, by an interpretative reservation (a reading on which it makes the statute's constitutionality depend), that this period is also suspended if the National Assembly is dissolved, from the day of the dissolution decree until the new Assembly sits as of right (decision No. 2013-681 DC of 5 December 2013, recitals 31 and 35, two of the numbered paragraphs of the decision). If either House has not considered the bill within that period, the president submits it to a referendum. For there to be no referendum, it is therefore enough for each House to consider the bill at least once, even without passing it. That consideration follows the ordinary rules for Private Members' Bills, but the bill may not be withdrawn from the House's table (same decision, recital 33, another reservation). For this step, the published translation of article 11 reads "{{< ref-val "cit_art11_soumet" >}}", whereas the French text has "la soumet" (literally, "submits it"), in the indicative, while its first paragraph says "peut soumettre" (may submit). The Conseil constitutionnel also uses the indicative in the same decision: failing consideration within that period, «&nbsp;le Président de la République soumet la proposition de loi au référendum&nbsp;» (our translation: "the President of the Republic submits the bill to a referendum"; recital 30). The page reads this step as an obligation.

<details class="repli"><summary>Article 9 of the institutional act, word for word</summary>

The president submits the bill to a referendum if it «&nbsp;{{< ref-val "cit_lo9" >}}&nbsp;» (our translation: "{{< ref-val "cit_lo9_tr" >}}"). «&nbsp;{{< ref-val "cit_lo9_susp" >}}&nbsp;» (our translation: "{{< ref-val "cit_lo9_susp_tr" >}}")

</details>

<div class="figure-lecture">
{{< figure-svg fichier="referendum-rip-en" alt="Four bars in a funnel, each with its number: bills referred to the Conseil constitutionnel, meeting the statutory conditions, having gathered the support of one tenth of registered voters, put to a referendum; below, a gauge shows the signatures collected for the bill on the Paris airports, against the required threshold." >}}Bills introduced under article 11, paragraph 3, referred to the Conseil constitutionnel, from {{< ref-val "rip_depuis" >}} to {{< ref-val "arrete" >}}, and what became of them.{{< /figure-svg >}}
<div class="figure-lecture__texte">
<div class="resultat-phrase">

From {{< ref-val "rip_depuis" >}} to {{< ref-val "arrete" >}}, the Conseil constitutionnel received {{< ref-val "S" >}} bills under article 11; {{< ref-val "C" >}} was found to meet the statutory conditions and collected {{< ref-val "soutiens" >}} signatures against {{< ref-val "seuil" >}} required, {{< ref-val "part_seuil" >}}% of the threshold; none was put to a referendum.

</div>
</div>
</div>

{{< fig-actions id="rip" >}}

{{< ref-tableau "rip" "The decisions in a table, with their grounds" >}}

The other {{< ref-val "non_conformes" >}} bills did not meet the statutory conditions. {{< ref-val "cond3_maj" >}} contained a provision contrary to the Constitution (2021-2 and 2024-6 RIP). {{< ref-val "cond2_maj" >}} did not meet the condition relating to their subject. The Conseil states why, and this page quotes its reasons without assessing them; the table above gives, decision by decision, the grounds and their paragraph numbers.

**The bills on retirement at 62.** At the date of referral, the Conseil notes, «&nbsp;{{< ref-val "m23_7" >}}&nbsp;» (decision 2023-4 RIP, para. {{< ref-val "m23_7_n" >}}; our translation: "{{< ref-val "m23_7_tr" >}}"). The bill, which would have prohibited setting that age any higher, «&nbsp;{{< ref-val "m23_8" >}}&nbsp;» ("{{< ref-val "m23_8_tr" >}}", para. {{< ref-val "m23_8_n" >}}), and its adoption by referendum would not alter this, because «&nbsp;{{< ref-val "m23_9" >}}&nbsp;» ("{{< ref-val "m23_9_tr" >}}", para. {{< ref-val "m23_9_n" >}}). The Conseil concludes that «&nbsp;{{< ref-val "m23_10" >}}&nbsp;» ("{{< ref-val "m23_10_tr" >}}", para. {{< ref-val "m23_10_n" >}}). The second bill, tabled in the Senate (2023-5 RIP), was rejected for the same reason; as for the increase in a levy on income from assets and investment products that it added, the Conseil notes: «&nbsp;{{< ref-val "m235_10" >}}&nbsp;» ("{{< ref-val "m235_10_tr" >}}", para. {{< ref-val "m235_10_n" >}}).

**The bill on the end of life.** Decision 2026-7 RIP rests first on another ground, drawn from the drafting history of the 1995 constitutional amendment: «&nbsp;{{< ref-val "m26_7" >}}. {{< ref-val "m26_7b" >}}&nbsp;» (para. {{< ref-val "m26_7_n" >}}; our translation: "{{< ref-val "m26_7_tr" >}}. {{< ref-val "m26_7b_tr" >}}"). This is the Conseil's interpretation of that preparatory work; the text of article 11 itself does not mention «&nbsp;questions de société&nbsp;» (societal issues). The decision concerns the subjects that the first paragraph of article 11 opens to a referendum; it does not rule on an amendment to the Constitution (article 89). As the bill concerned the end of life, the Conseil concludes that «&nbsp;{{< ref-val "m26_9" >}}&nbsp;» ("{{< ref-val "m26_9_tr" >}}", para. {{< ref-val "m26_9_n" >}}). The decision then adds the ground used for the retirement bills: the bill «&nbsp;{{< ref-val "m26_11" >}}&nbsp;» ("{{< ref-val "m26_11_tr" >}}", para. {{< ref-val "m26_11_n" >}}), so «&nbsp;{{< ref-val "m26_13" >}}&nbsp;» ("{{< ref-val "m26_13_tr" >}}", para. {{< ref-val "m26_13_n" >}}).

**{{< ref-val "depots_sans_saisine_maj" >}} other bills** were tabled «&nbsp;en application de l'article 11&nbsp;» (under article 11) without any decision of the Conseil constitutionnel concerning them in the register consulted: in the Senate, No. 459 (20 April 2018, immigration control); in the National Assembly, No. 1749 (6 March 2019, measures against French jihadists who fought in Iraq and Syria) and No. 5203 (5 April 2022, mistreatment of animals). They are not counted among the {{< ref-val "S" >}} referrals, which this page counts one per decision of the Conseil. Their signatories numbered {{< ref-val "depots_auteurs" >}} respectively. The institutional act provides that the bill is forwarded to the Conseil constitutionnel by the president of the House in which it was tabled, and it is for the Conseil to check that the bill is presented by at least one fifth of the members of Parliament (ordinance of 7 November 1958, art. 45-2, 1°); the sources consulted establish neither what became of these texts nor whether the number of their signatories played a part.

## What a referendum decides, and what it does not {#ce-qu-il-decide}

A referendum settles the text put to the vote: once adopted, an article 11 Bill becomes an act, which the president promulgates within fifteen days, and an article 89 amendment changes the Constitution. On its own, the vote guarantees neither that the text will be implemented nor the result a promise attaches to it. An act adopted by referendum remains an act: the legislature may later amend or repeal it, as the Conseil constitutionnel points out in decision 2023-4 RIP, quoted above. Some of its provisions may have to wait for implementing measures, since the Civil Code provides that, for acts, «&nbsp;{{< ref-val "cit_cc1" >}}&nbsp;» (art. 1; our translation: "{{< ref-val "cit_cc1_tr" >}}"; see [does a law apply as soon as it is passed?](/en/does-a-law-apply-as-soon-as-it-is-passed/)). Nor does the vote shorten the time a measure takes to produce its effects ([can a campaign promise have an effect within five years?](/en/can-a-campaign-promise-produce-results-within-five-years/)), and it does not choose [the indicator](/en/how-can-we-tell-whether-a-promise-was-kept/) that will tell whether the promise was kept. The proclamation says how many ballots read yes and how many read no; it does not say why.

## What happened after the 2005 rejection? {#apres-2005}

On 29 May 2005, the Bill authorising the ratification of the Treaty establishing a Constitution for Europe was rejected. In 2008, the ratification of another treaty, the Treaty of Lisbon, was authorised by an act, after an amendment to the Constitution approved by Congress; no referendum was held.

<div class="paire">
<div>

The Treaty of Lisbon, signed after the 2005 rejection, is distinct from the rejected text; its title ("Treaty of Lisbon amending the Treaty on European Union and the Treaty establishing the European Community") says that it amends the existing treaties. The Conseil constitutionnel held that the authorisation to ratify it «&nbsp;{{< ref-val "cit_2007_560" >}}&nbsp;» (decision No. 2007-560 DC of 20 December 2007; our translation: "can take place only after the Constitution has been amended"). On 4 February 2008, Parliament convened in Congress approved the Bill amending Title XV of the Constitution «&nbsp;{{< ref-val "cit_congres_2008" >}}&nbsp;» (our translation: "under the conditions laid down in article 89, paragraph 3, of the Constitution"; [Congress vote](https://www.assemblee-nationale.fr/13/scrutins/jo9000.asp)); this is Constitutional Act No. 2008-103 of the same day. The ratification of the Treaty of Lisbon was then authorised by Act No. 2008-125 of 13 February 2008.

</div>
<div>

Three levels need to be kept apart here. **In law**, article 53 provides that the treaties it lists "{{< ref-val "cit_art53" >}}" (French text: «&nbsp;en vertu d'une loi&nbsp;», by an act); article 11 allows a Bill authorising the ratification of certain treaties to be put to a referendum, but the article says that the president "may" do so, without obliging him to. **On content**, the title establishes the form of the Treaty of Lisbon, not how its content relates to that of the rejected text; this page does not compare the two. **In politics**, the page keeps to two published votes. On {{< ref-val "congres_date" >}}, Congress approved the amendment by {{< ref-val "congres_pour" >}} votes to {{< ref-val "congres_contre" >}}, with a required majority of {{< ref-val "congres_majorite" >}}, three fifths of the votes cast. On {{< ref-val "motion_date" >}}, the National Assembly rejected, by {{< ref-val "motion_contre" >}} votes to {{< ref-val "motion_pour" >}}, a motion tabled by Jean-Marc Ayrault and several of his colleagues to put the Bill authorising ratification to a referendum ([vote No. 82](https://www.assemblee-nationale.fr/13/scrutins/jo0082.asp)).

</div>
</div>

**An amendment and a contemplated referendum, in 2020 and 2021.** On {{< ref-val "declaration_2020" >}}, before the Citizens' Convention for Climate, the President of the Republic said he was in favour of the rewriting of article 1 of the Constitution that the Convention proposed, to introduce biodiversity, the environment and the fight against global warming, and declared: «&nbsp;{{< ref-val "cit_elysee" >}}&nbsp;» (text published by the Élysée; our translation: "I am ready to resort to a referendum if it were then constitutionally possible after the vote of the Houses, strictly within the framework of our Constitution"). The Government Bill to amend the Constitution supplementing article 1 and concerning the preservation of the environment was tabled in the National Assembly on {{< ref-val "e2021_depot" >}}. Passed by the Assembly on {{< ref-val "e2021_an1" >}}, amended by the Senate on {{< ref-val "e2021_se1" >}}, passed with amendments by the Assembly on {{< ref-val "e2021_an2" >}}, it was amended again by the Senate on {{< ref-val "e2021_se2" >}}: this is the last step in the Senate's legislative file. The two Houses therefore never passed it in identical terms, which article 89 requires before any referendum.

This case shows a condition of article 89 that was not met; it does not explain why no referendum has been held since 2005.

{{< confrontation-recherche verifie="2026-12-12" publie="oui" resume="why so few referendums" >}}
**What we observe.** The register of referendums proclaimed by the Conseil constitutionnel and its decisions on the shared initiative. Not measured: why no referendum has been held since 2005.

**What other studies add.** The risk that a referendum becomes a vote on whoever calls it: in 1992, the vote on the Maastricht Treaty closely tracked voters' judgement of François Mitterrand (Franklin, van&nbsp;der&nbsp;Eijk and Marsh, 1995, a simple association, without controlling for other factors). About the 2005 referendum, announced by Jacques Chirac on 14 July 2004, the political scientist Pierre Martin notes a paradox: "from the sole standpoint of ratification, choosing a referendum was the riskiest option, whereas the parliamentary route was unobstructed"; he explains it as a domestic political operation (restoring the president's legitimacy, dividing the left-wing opposition, among other aims). Laurence Morel, on the contrary, sees in it a new use, the "politically mandatory" referendum, which forces itself on whoever calls it "as a necessity that is hard to avoid" (our translations). For the shared initiative, the Senate's Law Committee called the label "popular-initiative referendum" "misleading" (report No.&nbsp;373, 2013, our translation), and the Conseil constitutionnel wrote in 2020 that the procedure remained "dissuasive and hard to follow" for the citizens asked to support a bill (decision No.&nbsp;2019-1-9 RIP, our translation).

**What weakens this reading.** A referendum does not always come down to a vote on whoever calls it: in 2005, the two surveys by CEVIPOF, the Sciences Po centre for political research, which cover voting intentions collected before the vote, put first "social fears and the rejection of the European project", the executive's unpopularity adding to them only "at the margin" (Brouard and Sauger, 2005, our translation). And the Congress alternative does not on its own explain the absence of referendums since 2005: it existed before, and only one amendment made under article 89 went through a referendum, in 2000 (National Assembly).

**What remains open.** No study we read examines why the presidents elected since 2007 have not called a referendum; no quantitative study we read covers the 1969 vote; how often France votes, compared with other European democracies, remains to be established from a reliable source.

**References read**

- Franklin, M.&nbsp;N., van&nbsp;der&nbsp;Eijk, C. and Marsh, M., "Referendum Outcomes and Trust in Government: Public Support for Europe in the Wake of Maastricht", *West European Politics*, 18(3), 1995 (read in the author's version).
- Morel, L., "Les usages du référendum sous la Cinquième République : un Président en perte d'initiative", Martin, P., "Le choix de Chirac ou Pourquoi Jacques Chirac a-t-il choisi la voie référendaire pour la ratification du Traité constitutionnel ?", and Brouard, S. and Sauger, N., "Comprendre la victoire du ‘Non’", in A.&nbsp;Laurent and N.&nbsp;Sauger (eds), *Le référendum de ratification du Traité constitutionnel européen du 29 mai 2005*, Cahiers du CEVIPOF, no.&nbsp;42, 2005.
- Sénat, report No.&nbsp;373 (2012-2013) by J.-P.&nbsp;Sueur on the institutional bill implementing article 11 of the Constitution, 2013.
- Conseil constitutionnel, decision No.&nbsp;2019-1-9 RIP of 18 June 2020, observations on the collection of signatures of support.
- Assemblée nationale, summary sheet No.&nbsp;55, "La révision de la Constitution", March 2024.
{{< /confrontation-recherche >}}

## What to ask of a referendum promise? {#grille}

1. **On what?** A Government Bill on a subject listed in article 11, an amendment to the Constitution, or the accession of a State to the European Union: each type of text has its route, and, for the shared initiative, the Conseil constitutionnel reviews the subject before any signatures are collected.
2. **By which route?** One of the three the Constitution opens to the president (article 11, article 89, article 88-5), or the shared initiative, which starts with members of Parliament.
3. **With whom?** The Government or the two Houses, which make a recommendation or pass a joint motion (art. 11); the two Houses, which pass the text in identical terms (art. 89); the two Houses, which may authorise, by a single motion passed by a three-fifths majority in each, adoption by Congress instead of by referendum (art. 88-5); one fifth of the members of Parliament and one tenth of voters (shared initiative).
4. **Which conditions remain to be met, and who checks them?** A published recommendation or motion, a statement followed by a debate, a vote of the two Houses in identical terms, or the review of the Conseil constitutionnel and the collection of signatures; the Conseil then ensures the proper conduct of the vote.
5. **To obtain what?** The vote settles a text: an act, which the president promulgates within fifteen days, or an amendment to the Constitution. Its implementing measures and its effects come afterwards, and are judged separately.

## What this page does not say {#limites}

It does not say whether the referendum is a good or a bad instrument, nor why none has been held since 2005: the sources consulted (register of the Conseil constitutionnel, Journal officiel, legislative files, the 2020 statement) do not establish why, and an intention cannot be read from an act. It counts neither the referendum of 28 September 1958, before the Conseil constitutionnel existed, nor local consultations. It reads the Constitution as currently in force and the decisions cited, without academic commentary (*doctrine* in French) or other case law, and is not legal advice. The register stands as at {{< ref-val "arrete" >}}; the 2020-2021 case rests on pages consulted on 12 October 2026.

{{< appel-livre slug="un-president-peut-il-tenir-ses-promesses" sur="What a vote decides" avis="non" >}}
This page shows that a referendum settles a text, not what follows from it. The book, in French, follows nine written, dated and signed promises to their last obstacle, and its closing chapter is devoted to the 2005 referendum and what became of it. It gives no voting advice.
{{< /appel-livre >}}

## Frequently asked questions {#questions-frequentes}

{{< faq-visible >}}

## Sources {#sources}

<div class="paire">
<div>

**Constitution** of 4 October 1958, art. 3, 7, 11, 19, 53, 60, 61, 88-5 and 89, text in force (Légifrance; English translation published by the Conseil constitutionnel). **Constitutional act** No. 2008-724 of 23 July 2008, art. 47 (text adopted by Congress on 21 July 2008, published by the Senate); **constitutional act** No. 2008-103 of 4 February 2008 (text adopted by Congress the same day, published by the Senate); **act** No. 2008-125 of 13 February 2008. **Ordinance** No. 58-1067 of 7 November 1958, art. 45-2; **institutional act** No. 2013-1114 of 6 December 2013 implementing article 11, art. 1, 4 and 9; **Civil Code**, art. 1.

</div>
<div>

**Conseil constitutionnel**, decision No. 2013-681 DC of 5 December 2013, recitals 30, 31, 33 and 35; proclamations of referendum results (decisions 61-4, 62-7, 62-9, 69-10, 72-11, 88-14, 92-19, 2000-29, 2005-38) and decisions on bills under article 11 (2019-1 and 2019-1-8, 2021-2, 2022-3, 2023-4, 2023-5, 2024-6, 2026-7 RIP), read in the CONSTIT database published by the DILA (the French official publications office), as at {{< ref-val "arrete" >}}; decisions Nos. 62-20 DC and 2007-560 DC.

</div>
</div>

**Journal officiel** (Légifrance), decrees putting texts to a referendum and acts adopted by referendum; **National Assembly**, open data of the 14th to 17th parliamentary terms (bills under article 11), summary sheet No. 55 "La révision de la Constitution" (March 2024), and analyses of the Congress vote of 4 February 2008 and of vote No. 82 of 6 February 2008 (13th parliamentary term), consulted on 12 October 2026; **Senate**, export of the Dosleg database (bills tabled under article 11), bill No. 459 (2017-2018) and legislative file of the Government Bill to amend the Constitution No. 449 (2020-2021), consulted on 12 October 2026; **EUR-Lex**, title of the Treaty of Lisbon (Official Journal of the European Union C 306 of 17 December 2007); **Presidency of the Republic**, speech of 29 June 2020 to the Citizens' Convention for Climate (elysee.fr), consulted on 12 October 2026.

<details class="repli"><summary>How the referendum register was checked</summary>

**The register.** The decisions of the Conseil constitutionnel are read in the database published by the DILA, the French official publications office (open files, as at {{< ref-val "arrete" >}}). Among the decisions classified "referendum", only the proclamations of results enter the register; the others are appointments of delegates, answers to complaints and observations. For each vote, the numbers of registered voters, voters, valid votes, yes and no are read in the proclamation, and their consistency is checked (yes and no add up to the valid votes; valid votes do not exceed voters, and voters do not exceed registered voters). The percentages on this page are recalculated from these numbers and rounded rather than truncated; the Conseil constitutionnel's summary table gives them truncated, hence differences of one hundredth of a point for some votes.

**The Journal officiel as a cross-check.** Each vote was matched against the Journal officiel: the decree by which the president puts the text to the vote, at the date given by the proclamation, and, for each adopted text, the promulgated act. The {{< ref-val "A" >}} acts exist; no act exists for the {{< ref-val "R" >}} rejected texts. Only one decree was not found in the Légifrance archive, that of 2 October 1962, whose act is published. A title search of the Journal officiel shows no vote missing from the register.

**The limits.** There is no second independent source for the vote counts for 1961-1988: they are checked for consistency, not against another source. The results published by the Ministry of the Interior for 1992, 2000 and 2005 precede the Conseil's corrections: same vote, different definition, so not a cross-check.

</details>

The figures, the checks and the charts are produced by a single script. It rereads the archived decisions and texts and stops if a figure no longer meets the conditions on which the main sentences rest. It finds word for word each quotation from the Constitution, the ordinance, the institutional act and the Civil Code, and each ground of a decision in the paragraph indicated; it checks the fingerprint of the archived Senate, Élysée and National Assembly pages, finds in them the passages quoted and the dates of the 2021 file, and reads the vote counts the page gives in the records of the two 2008 votes. The list of bills tabled without a decision is checked against National Assembly and Senate data; the number of their signatories, transcribed in the script, is reread in those data and in the bill tabled in the Senate. The subjects of the votes and bills are written by hand, and the English translations of French texts other than the Constitution are ours. **Download the data** (CC BY 4.0 licence): [CSV](/promesses_referendum.csv), long format; [JSON](/promesses_referendum.json), with the identifiers of the decisions, the grounds quoted and the report of the checks. This dataset is also archived on Zenodo, with the six others of the same series and their methods note, under a permanent identifier shared by all versions: [doi:10.5281/zenodo.23212664](https://doi.org/10.5281/zenodo.23212664). This identifier leads to the most recent, that of 12 October 2026, with the grounds quoted; the versions of 7 October, without them, remain available there. Updates made since, including the register as at {{< ref-val "arrete" >}} and a completed quotation of article 89, are not yet included there.

{{< reutiliser figures="figures_referendum" jeu="promesses_referendum" sources="Conseil constitutionnel and Journal officiel" donnees="The JSON file contains the register of national referendums (registered voters, voters, valid votes, yes, no, article, outcome), the decisions on the shared-initiative referendum with their grounds quoted, and the bills with no decision; the same content is available as a CSV file, in long format, readable in a spreadsheet." >}}
A French president may put a Government Bill to a referendum on a recommendation from the Government or a joint motion of the two Houses, and on the subjects set by article 11 of the Constitution; an amendment to the Constitution (article 89) and the accession of a State to the European Union (article 88-5) have their own routes. From 4 October 1958 to {{< ref-val "arrete" >}}, {{< ref-val "N" >}} national referendums were held; the proposed text was approved in {{< ref-val "A" >}} and rejected in {{< ref-val "R" >}}, and the last one took place on {{< ref-val "dernier" >}}. The shared-initiative referendum, open since {{< ref-val "rip_depuis" >}}, had not led to any vote as of {{< ref-val "arrete" >}}.
{{< /reutiliser >}}
