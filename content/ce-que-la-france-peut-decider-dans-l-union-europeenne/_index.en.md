---
title: "What can France decide in the European Union?"
url: /en/what-can-france-decide-in-the-european-union/
description: "Together, France, Germany and Italy account for {ue.pop_frdeit}% of the Union's population as used by the Council for {ue.pop_annee}, yet they cannot block a text on their own under ordinary qualified majority when all twenty-seven vote. What France decides alone, what it decides with the other Member States and what it can prevent: the Treaty on European Union and the TFEU quoted word for word, the voting rule in the Council, France's public votes on legislative acts from {ue.debut} to {ue.fin}, including the {ue.n_actes} on which it did not vote in favour ({ue.fr_c} against, {ue.fr_a} abstentions), each linked to the result published by the Council and to the act in the Official Journal, and the transposition of directives as at {ue.tr_date}. Open data."
chapo: "France sets its own school curricula: the Treaties leave the content of teaching to the Member States. In the Council of the Union, it can block VAT harmonisation on its own, since that requires unanimity; under ordinary qualified majority, when all twenty-seven vote, it needs at least three allies to block a text. In the public legislative votes of the Council, from {ue.debut} to {ue.fin}, it voted against {ue.fr_contre}, and the {ue.fr_c_l} texts were adopted; it abstained {ue.fr_abst} and voted in favour in every other case."
date: 2026-10-06
lastmod: 2026-12-15
journal:  # révisions qui changent la lecture de la page
  - {date: 2026-12-15, texte: "Addition: the Council's public information service confirms that no vote is recorded in its database for 17 May 2021 (reply of 14/12/2026, not an official position of the Council); the two entries remain outside the count."}
  - {date: 2026-12-13, texte: "Addition: the primacy of Union law over French law, its conditions and its limits before the Constitution, based on the founding judgments and five cases decided from 2020 to 2025; what a contrary law exposes France to, and the routes for changing a European obligation or ceasing to be bound by it; a new question in « Before assessing a European promise »."}
  - {date: 2026-12-12, texte: "Overhaul on the model of the page on pupils' attainment: Council votes extended to 11 December 2026 (no new vote against or abstention by France); what France needs to form a blocking minority, calculated on the population the Council uses for 2026; the readings of the final vote set against research; summary and frequently asked questions."}
  - {date: 2026-12-12, texte: "Removal of a provenance detail that rested only on private correspondence; the two entries remain excluded from the count, on the basis of public documents."}
  - {date: 2026-11-27, texte: "Methodological clarification: the two entries of 17 May 2021 are in the Council's historical open data (procedures 4637 and 4782, provenance set out by the SWP dataset's co-author); that they are two distinct votes is not established, the second possibly being a duplicate of the first."}
  - {date: 2026-11-19, texte: "Correction: according to the Commission, the increase in France's average delay is moderate; only Hungary's is not. The 120% and +3.2 months values are read by the generator."}
  - {date: 2026-11-18, texte: "Corrections after a review of the sources: the page counts 49 legal bases requiring unanimity in 46 articles, without the two procedural rules it sets aside; the transposition scoreboard is published once a year; it states that, except in certain cases, the Council can amend a Commission proposal only by unanimity (Article 293 of the Treaty on the Functioning of the European Union)."}
  - {date: 2026-11-05, texte: "Addition: according to the same edition of the scoreboard, France's transposition deficit rose by 120% and its average delay by 3.2 months. Clarification: the Council cannot amend a proposal on its own against France, but the text can change without its agreement."}
# English version of the "Europe" further topic of the "Presidential promises" dossier (FR:
# content/ce-que-la-france-peut-decider-dans-l-union-europeenne/_index.md). Same tokens, same keys: values come from the
# affichage_en block of data/promesses_europe.json (scripts/update_promesses_europe.py). The Treaties are quoted in their
# official English version (same Official Journal, read from Cellar and checked by the script).
donnees: [promesses_europe]
og_title: "What can France decide in the European Union? Competences, voting rules and France's votes in the Council — S. Lalut"
og_image: "images/og-europe-promesse-en.jpg"
og_image_alt: "Share card: \"France in the EU Council\" — number of votes against and abstentions of the Member States in public votes of the Council on legislative acts; France, in blue, is at the bottom of the list."
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html)
  jeu: "promesses_europe"
  nom: "Competences and voting rules of the European Union, public votes of the Member States in the Council (2009-2026) and transposition of directives by France"
  description: "Typology of competences in the TFEU (art. 2 to 6, 2016 consolidated version); inventory of the legal bases of the ordinary legislative procedure, checked against the list of the General Secretariat of the Council, and of the bases on which the Council acts unanimously; votes against, abstentions and non-participation of each Member State in the public votes of the Council on legislative acts, from {ue.debut} to {ue.fin}, checked against the SWP / GESIS dataset (doi 10.7802/2560) up to {ue.fin_temoin}; count, Council note and published act for the five acts on which France did not vote in favour; transposition indicators for France as at {ue.tr_date} (European Commission)."
  couverture_temporelle: "2009/2026"
  couverture_spatiale: "European Union"
  variables:
    - {nom: "Member States' votes in the Council: against, abstention, not taking part", unite: "public votes"}
    - {nom: "Council count for the acts on which France did not vote in favour: in favour, against, abstention, not taking part", unite: "Member States"}
    - {nom: "TFEU legal bases by decision rule", unite: "paragraphs of the Treaty"}
    - {nom: "Transposition and conformity deficits", unite: "% of Single Market directives"}
    - {nom: "Population of each Member State used for qualified majority (2026)", unite: "inhabitants and % of the Union's population"}
  sources:
    - "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:12016E/TXT"
    - "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:12016M/TXT"
    - "https://www.consilium.europa.eu/en/general-secretariat/corporate-policies/transparency/voting-results/"
    - "https://doi.org/10.7802/2560"
    - "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32025D2427"
    - "https://single-market-scoreboard.ec.europa.eu/enforcement-tools/transposition_en"
  mots: ["European Union", "Council of the European Union", "qualified majority", "unanimity", "EU competences", "principle of conferral", "TFEU", "transposition", "France", "promises"]
  fichiers: ["promesses_europe.csv", "promesses_europe.json"]
  doi: "10.5281/zenodo.23212664"
  apropos: "electoral promises and French political institutions"
faq:
  - question: "Can France block a European law?"
    answer: "That depends on the voting rule the Treaty sets for the area. Under qualified majority, the most frequent rule, no Member State can block alone: in principle, a blocking minority must include at least four Council members, and where, under the Treaties, some Member States do not take part in the vote, it is calculated on the participating Member States alone (Article 238(3) TFEU). Where the Treaty requires unanimity, for example for indirect taxation (Article 113 TFEU) or the multiannual financial framework (Article 312), a single vote against is enough to prevent adoption; an abstention is not."
  - question: "What can France decide without the European Union?"
    answer: "Everything the Treaties have not conferred on the Union remains with the Member States (Treaty on European Union, art. 4 and 5): the Treaty itself names national security, which remains the sole responsibility of each Member State. In health, industry, culture, tourism, education, civil protection and administrative cooperation, the law stays national and the Union only supports, coordinates or supplements the action of the Member States (TFEU, art. 6), without excluding other Union competences in the same sector, such as quality and safety standards for medicinal products (art. 168(4)). In every case, France decides in compliance with Union law: it may not, for instance, within the scope of application of the Treaties, discriminate on grounds of nationality."
  - question: "Does European law take precedence over the French Constitution?"
    answer: "For the Court of Justice of the European Union, yes: primacy also applies against national constitutions. For the French courts, the Constitution remains at the top of the domestic legal order, and France's participation in the Union is itself written into it (art. 88-1). The Constitutional Council reserves the principles inherent in France's constitutional identity; the Conseil d'État, the constitutional requirements that Union law does not protect in an equivalent manner. Below the Constitution, where a law is incompatible with a rule of Union law that has direct effect in the case at hand, the court must disapply it if no consistent interpretation is possible. Neither the president nor Parliament therefore has the power to release France alone from a European obligation."
  - question: "How many times has France voted against a European law?"
    answer: "In the public votes of the Council of the European Union on legislative acts, from {ue.debut} to {ue.fin}, France voted against {ue.fr_contre} and abstained {ue.fr_abst}. The texts it voted against were adopted by qualified majority. In the same record, Germany voted against {ue.de_c} times and the Netherlands {ue.nl_c} times; these raw counts do not measure a Member State's influence."
  - question: "Does a vote in favour by France mean it got what it wanted?"
    answer: "Not necessarily. The final vote records France's position at the last moment, after a negotiation that the vote does not show: a vote in favour is compatible with a text that gives France most of what it asked for, with a compromise in which it gave ground on some points, or with rallying to a text it would have preferred to see drafted differently. The count of votes cannot tell these readings apart; that would require sources on the negotiation, act by act."
  - question: "Does France transpose EU directives on time?"
    answer: "According to the European Commission's Single Market Scoreboard, as at {ue.tr_date}, {ue.tr_def}% of Single Market directives whose deadline had passed had not been notified by France as fully transposed, the same as the EU average. The target set by the European Council in 2007 is 1%; the Commission has proposed lowering it to 0.5%. The directives it considered incorrectly transposed, on the basis of its infringement proceedings, amounted to {ue.tr_conf}% for France. The EU average was {ue.tr_conf_ue}%. According to the same edition, France's deficit rose by {ue.tr_hausse}% compared with the previous edition."
ressource:  # index /en/resources/ (layouts/ressources/list.html)
  type: ["juridique-institutionnel", "quantitatif"]  # protocoles de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/ce-que-la-france-peut-decider-dans-l-union-europeenne.md"  # fiche de conception (règle 12 du site)
  refonte: "2026-12-12"
  bloc: "promesses"
  livres: ["un-president-peut-il-tenir-ses-promesses"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 70
  prolongement: true
  nature: "Treaties (EUR-Lex), EU Council votes checked against a second dataset, results and acts read at the source, European Commission; open data"
onglet:  # "Further topics" panel of the dossier bar (partials/barre-bloc.html)
  long: "What can France decide in the European Union?"
  court: "Europe"
  role: "alone, with others, despite itself"
---

<div class="carte-point carte-point--lecture">

<p class="carte-point__titre">What do France's votes in the Council show?</p>

Of the {{< ue-val "entrees" >}} entries in the record of the Council's public legislative votes, from {{< ue-val "debut" >}} to {{< ue-val "fin" >}}, **{{< ue-val "fr_pour" >}} show a vote in favour by France**, {{< ue-val "fr_a" >}} an abstention and {{< ue-val "fr_c" >}} a vote against: French governments therefore approved almost all the texts in this record. To find out what they obtained, one has to look beyond the vote, to the negotiation.

<div class="carte-point__acces">

Jump to: [the {{< ue-val "n_actes" >}} acts on which France did not vote in favour](#votes-au-conseil) · [what it needs to block](#regles-de-vote) · [assessing a European promise](#avant-d-evaluer)

</div>

</div>

{{< reutiliser-ancre >}}

<p class="donnees-ligne"><span class="badge-donnees">Data updated on {{< ue-val "releve" >}}</span> Treaties in force (TEU and TFEU, 2016 consolidated version); Council of the European Union: public votes from {{< ue-val "debut" >}} to {{< ue-val "fin" >}} and population used for qualified majority in {{< ue-val "pop_annee" >}}; Commission: transposition as at {{< ue-val "tr_date" >}}. Download: <a href="/promesses_europe.csv">CSV</a> · <a href="/promesses_europe.json">JSON</a> · <a href="#sources">method</a></p>

## What can France decide alone? {#decider-seule}

<div class="resultat-phrase">

France decides alone in the areas the Treaties have not conferred on the Union, such as national security, and in those where the Union only supports, coordinates or supplements the action of the Member States, such as education or culture, and it does so in compliance with Union law.

</div>

<div class="paire">
<div>

Whatever the Treaties have not entrusted to the Union remains with the Member States: this is the principle of conferral (Treaty on European Union, or TEU, art. 4 and 5). The Treaty itself names one matter that stays national: "{{< ue-val "cit_tue4_2" >}}" (TEU, art. 4(2)). In other areas, the law stays national and the Union only supports, coordinates or supplements the action of the Member States, without harmonising their laws: {{< ue-val "appui" >}} (Treaty on the Functioning of the European Union, or TFEU, art. 2(5) and art. 6).

</div>
<div>

Holding a competence does not exempt a Member State from the common rules when it exercises it. Each Member State must ensure fulfilment of the obligations arising from the Treaties (sincere cooperation, TEU, art. 4(3)) and may not, within the scope of application of the Treaties, discriminate on grounds of nationality (TFEU, art. 18); a French law that affects trade may also come up against the freedoms of movement of the internal market. The same sector may also fall under several competences: supporting competence does not, on that basis alone, allow national laws to be harmonised, but in health, for example, the Treaty also allows the Union to set standards of quality and safety for organs, blood, medicinal products and medical devices (TFEU, art. 168(4)).

</div>
</div>

<details class="repli"><summary>The articles quoted, word for word</summary>

The TEU sets the rule: "{{< ue-val "cit_tue4_1" >}}" (art. 4(1)). The principle of conferral: "{{< ue-val "cit_tue5_2" >}}" (art. 5(2)). In the areas of support, coordination and supplementation, the Union's legally binding acts "{{< ue-val "cit_2_5b" >}}" (TFEU, art. 2(5)). Sincere cooperation: "{{< ue-val "cit_tue4_3" >}}" (TEU, art. 4(3)). Non-discrimination: "{{< ue-val "cit_18" >}}" (TFEU, art. 18).

Both Treaties are quoted in their official English text, in the 2016 consolidated version published in the Official Journal of the European Union (that is, the texts in force with their successive amendments incorporated); the page does not survey the case law of the Court that interprets them, and primacy and its limits are examined specifically below.

</details>

**"France decides alone" does not mean "the president decides alone".** A national decision may require a law, a decree or the involvement of other French authorities: the page [What can the French president decide alone?](/en/what-can-the-french-president-decide-alone/#decider-seul) sets them apart.

### What if a French decision runs up against Union law? {#primaute}

**Where a French law is incompatible with a rule of Union law that has direct effect in the case at hand, the court must disapply it if no consistent interpretation is possible; it does not repeal it** (Court of Justice, *Popławski* judgment, 2019). The Cour de cassation set aside a law later than the Treaty as early as 1975 (*Cafés Jacques Vabre* judgment), and the Conseil d'État agreed in 1989 to review such a law against the Treaty (*Nicolo* decision), on the basis of Article 55 of the French Constitution; the Constitutional Council, for its part, grounds primacy in Article 88-1. Primacy is not stated in the articles of the Treaties: the Court of Justice laid it down in 1964 (*Costa* judgment), and Declaration No 17 annexed to the Treaty of Lisbon expressly recalls it.

**Above the laws, the Constitution: the Court of Justice and the French courts do not recognise the same ultimate authority.** For the Court of Justice, primacy also applies against a Member State's constitution (*Internationale Handelsgesellschaft* judgment, 1970). For the French courts, the Constitution remains at the top of the domestic legal order, and two reservations follow. Faced with a law that merely transposes a precise and unconditional directive, the Constitutional Council limits its substantive review to the principles inherent in France's constitutional identity, unless the constitution-maker has consented. The Conseil d'État would set aside the application of a directive or a regulation, strictly to the extent necessary, if applying it would deprive a constitutional requirement of effective safeguards and Union law did not protect that requirement in an equivalent manner. The Treaty does require the Union to respect the national identities of the Member States, "{{< ue-val "cit_tue4_2id" >}}" (TEU, art. 4(2)); but, according to the Court of Justice, a constitutional court that considers an act adopted by the Union contrary to that identity must refer the question to it, since the Court alone can declare the act invalid (*Commission v Poland* judgment, 2025). The disagreement is therefore also about which authority has the final word.

**The Constitution makes it possible to deal with a conflict with a treaty before ratification.** Where the Constitutional Council, seised under Article 54, finds an incompatibility, ratification may be authorised only after an amendment of the Constitution: this was the case for Maastricht, Amsterdam, the 2004 Treaty and Lisbon. This prior settlement covers neither the law the Union adopts afterwards nor the interpretation the Court of Justice gives of it.

**In that area, in three cases in 2021, the French courts restated their reservations without invoking them against Union law; in Germany and Poland, constitutional courts went as far as refusal.** The three French cases concerned the retention of connection data and the working time of gendarmes (Conseil d'État), and the return of foreign nationals refused entry (Constitutional Council). The German Federal Constitutional Court held in 2020 that a judgment of the Court of Justice on the ECB's purchases of public-sector securities had been delivered, as regards its review of proportionality, outside its mandate; the Commission's proceedings were closed in 2021 on formal commitments by Germany. The Polish Constitutional Tribunal declared in 2021 several articles of the Treaty contrary to the Polish Constitution, insofar as they would deprive it of its rank as supreme law; on an action brought by the Commission, the Court of Justice found in 2025 that Poland had failed to fulfil its obligations.

**A French law contrary to Union law is therefore not enough to escape it.** It may remain in force while being disapplied by the courts, and the State exposes itself to infringement proceedings. To change a European obligation or cease to be bound by it, France has other routes: obtaining the amendment of a Union act, or a derogation where Union law provides for one; challenging the legality of an act before the Court of Justice (TFEU, art. 263); having the Treaties revised, which, under the ordinary procedure, requires the agreement and ratification of all the Member States (TEU, art. 48); withdrawing from the Union (TEU, art. 50). But as long as France remains bound by a European obligation, neither the president nor Parliament has the power to release it from that obligation alone.

<details class="repli"><summary>The detail of the texts and cases</summary>

**Direct effect.** A rule of Union law without direct effect cannot be relied on to set aside a contrary law; a directive cannot of itself impose obligations on an individual (*Popławski*, paragraphs 62 to 68). The court must first seek an interpretation of the law consistent with Union law (paragraph 58).

**Primacy written into the 2004 Treaty, which was not ratified, and not taken up in the articles of the Treaty of Lisbon.** The 2004 Treaty establishing a Constitution for Europe expressly provided that that Constitution and the law adopted by the institutions of the Union have primacy over the law of the Member States (art. I-6). The Constitutional Council had held that this article did not alter the scope of primacy as it derives from Article 88-1, and that the name of the Treaty had no bearing on the place of the French Constitution at the top of the domestic legal order (decision No 2004-505 DC). The Treaty of Lisbon did not take it up; according to the opinion of the Council Legal Service annexed to Declaration No 17, this absence changes nothing in the existence of the principle or in the case law of the Court of Justice.

**The Constitution at the top, and the two reservations.** The Conseil d'État and the Cour de cassation hold that the precedence of treaties over laws does not apply against constitutional provisions (*Sarran*, 1998, and *Fraisse*, 2000). The Constitutional Council bases its identity reservation on Article 88-1 (decisions of 2006 and 2021). When ruling on a priority question of constitutionality, it reviews a law that merely transposes a precise and unconditional directive against the rights and freedoms guaranteed by the Constitution only if the law calls into question a rule or principle inherent in France's constitutional identity that has no equivalent protection in Union law (decision No 2021-940 QPC, paragraph 13). The Conseil d'État set out its own reservation in 2021 (*French Data Network* decision, paragraph 5). Under Article 54, the Constitutional Council required an amendment of the Constitution before ratification of the Treaties of Maastricht, Amsterdam, 2004 and Lisbon (decisions of 1992, 1997, 2004 and 2007).

**Connection data before the Conseil d'État (2021).** The Treaty leaves national security to each Member State (TEU, art. 4(2)). In 2020, however, the Court of Justice held that a national measure taken to protect it does not, for that reason alone, fall outside Union law, and that Union law allows operators to be required to carry out general and indiscriminate retention of traffic and location data only in the face of a serious threat to national security that is genuine and present or foreseeable (*La Quadrature du Net* judgment, paragraph 99 and operative part). Before the Conseil d'État, the government argued that the Court had exceeded its jurisdiction. The Conseil d'État rejected the argument: it is not for it to review whether the Court respects the division of competences between the Union and the Member States. It held that safeguarding the fundamental interests of the Nation, preventing breaches of public order, combating terrorism and seeking the perpetrators of criminal offences do not enjoy, in Union law, protection equivalent to that of the Constitution; but, for each provision examined, it concluded that applying Union law did not deprive them of effective safeguards. It accepted general retention of traffic and location data on the ground of a serious threat to national security, provided that the threat is reviewed at least once a year; data on civil identity, accounts and payments, and IP addresses were not covered by that review. It set aside the French law insofar as it imposed general retention for other purposes, and gave the government six months to limit those purposes and adapt its regulations (*French Data Network* decision, paragraphs 46, 58 and 59).

**The working time of gendarmes before the Conseil d'État (2021).** Ruling on the refusal to apply the 2003 working time directive to the military personnel of the gendarmerie, the Conseil d'État restated its reservation and held that the free disposal of the armed forces, a constitutional requirement, does not enjoy equivalent protection in Union law. It nevertheless decided the case by interpreting the directive and its scope, without ruling on that requirement, and dismissed the application (decision of 17 December 2021, No 437125).

**The return of foreign nationals before the Constitutional Council (2021).** Ruling on a question raised by Air France about the obligation of air carriers to return foreign nationals refused entry to France, the Constitutional Council recognised a principle inherent in France's constitutional identity: the prohibition, derived from Article 12 of the 1789 Declaration, on delegating to private persons general administrative police powers inherent in the exercise of the public force. It held that the law delegated nothing of the kind, since the decision to return a person remains with the border control authorities, and declared it constitutional (decision No 2021-940 QPC).

**Germany (2020-2021).** On 5 May 2020, the German Federal Constitutional Court held that the judgment in which the Court of Justice had upheld the ECB's public sector purchase programme had been delivered, as regards its review of proportionality, outside its mandate (*ultra vires*), and that the ECB's decisions were also *ultra vires*. The Commission had opened infringement proceedings; it closed them on 2 December 2021, after Germany formally declared that it recognises the principles of autonomy, primacy, effectiveness and uniform application of Union law, as well as the authority of the Court of Justice, whose decisions are final and binding.

**Poland (2021-2025).** On 7 October 2021, the Polish Constitutional Tribunal, on an application by the Prime Minister, held several provisions of the Treaty on European Union contrary to the Polish Constitution, insofar in particular as they would deprive it of its rank as supreme law or allow judges to disregard its provisions. On 18 December 2025, the Court of Justice held that Poland, in view of that judgment and of another of 14 July 2021, had failed to fulfil its obligations regarding effective judicial protection (TEU, art. 19(1)) and the principles of autonomy, primacy, effectiveness and uniform application of Union law; it also found that the Tribunal, because of irregularities in the appointment of three of its members in 2015 and of its president in 2016, did not meet the requirements of an independent and impartial tribunal previously established by law. Article 4(2) TEU, the Court held, does not authorise a constitutional or supreme court to disapply a rule of Union law on the ground that it disregards national identity as defined by that court; if such a court considers that an act of secondary law disregards it, it must make a reference for a preliminary ruling to the Court of Justice (TFEU, art. 267), the Court alone having jurisdiction to declare an act of the Union invalid (case C-448/23, paragraphs 229 and 230, and operative part).

**Routes for changing a European obligation.** Ordinary revision of the Treaties requires the governments to determine the amendments "{{< ue-val "cit_48_4a" >}}" and all the Member States to ratify them "{{< ue-val "cit_48_4b" >}}" (TEU, art. 48(4)). The simplified procedures have their own conditions: a European Council decision revising the Union's internal policies, taken unanimously, must be approved by each Member State and cannot increase the Union's competences (art. 48(6)); the "passerelle" that moves an area from unanimity to qualified majority requires the unanimity of the European Council and the consent of the European Parliament, does not apply to decisions with military or defence implications, and fails if a single national parliament objects within six months (art. 48(7)). Withdrawal, decided by a Member State "{{< ue-val "cit_50_1" >}}", does not change the rule for the others; the Treaties cease to apply to that State from the entry into force of the withdrawal agreement or, failing that, two years after notification, unless extended unanimously in agreement with it (TEU, art. 50(1) and (3)). Infringement proceedings are described below, in the section on transposition: they do not automatically lead to a financial penalty.

</details>

## In which areas does the Union decide? {#competences}

The TFEU classifies the competences conferred on the Union into three main categories (art. 2 to 6).

<div class="liste-cartes">

1. **Exclusive competence** (art. 3): only the Union legislates, the Member States being able to do so only if empowered by the Union or to implement its acts. It covers {{< ue-val "exclusives" >}}, as well as certain international agreements.
2. **Shared competence** (art. 4): the Union and the Member States may legislate, the Member States to the extent that the Union has not exercised its competence. It covers in particular the internal market, agriculture and fisheries, the environment, transport and energy.
3. **Support, coordination, supplementation** (art. 6): the Member States keep their laws; the Union supports, coordinates or supplements their action, and its acts, even legislative ones, cannot harmonise national laws (art. 2(5)). This covers human health, industry, culture, education and the other areas named in the previous section: France, for instance, sets its own school curricula (art. 165).

</div>

<details class="repli"><summary>What Articles 2 to 6 of the TFEU say</summary>

Article 2(1), on exclusive competence: "{{< ue-val "cit_2_1" >}}" Article 2(2), on shared competence: "{{< ue-val "cit_2_2" >}}" The list of shared competences is not closed: any competence conferred that is neither exclusive nor supporting is shared (art. 4(1)). In research, technological development, space, development cooperation and humanitarian aid, Union action cannot prevent the Member States from exercising their own competence (art. 4(3) and (4)). The Union also has exclusive competence for certain international agreements (art. 3(2)).

The Member States also coordinate their economic and employment policies under arrangements set by the Treaty, and the Union may take initiatives to coordinate their social policies (art. 5); the common foreign and security policy follows the TEU's own rules (art. 2(4)).

</details>

{{< ue-tableau "competences" "The areas, quoted from the Treaty" >}}

Where the Union has competence, the question becomes who writes the text, and who votes on it.

## Who puts a text on the agenda, who proposes it, who adopts it? {#initiative}

Three distinct powers are then at stake.

<div class="paire">
<div>

**Proposing** falls, as a rule, to the Commission (TEU, art. 17(2); TFEU, art. 294(2)). A government may ask for a European text; it does not table it.

**Putting a subject on the agenda** remains open to a government, acting with others. The Council may ask the Commission to submit proposals to it, and if the Commission does not, it must give the Council its reasons (TFEU, art. 241). In judicial cooperation in criminal matters and police cooperation, acts may also be adopted "{{< ue-val "cit_76" >}}" (art. 76).

</div>
<div>

**Adopting** falls, under the ordinary legislative procedure, to the European Parliament and the Council of the European Union. Two institutions have similar names: in the Council of the European Union sits one minister from each Member State, depending on the subject (agriculture, finance, environment…); in the European Council sit the Heads of State or Government, who set the general political directions and do not vote on laws (TEU, art. 15(1): "{{< ue-val "cit_tue15" >}}"). The votes on this page are those of the Council of the European Union.

</div>
</div>

**What the proposal changes for France.** Once the proposal has been tabled, the Council may amend it only unanimously, except in the cases the Treaty lists (conciliation with the European Parliament, budgetary and financial procedures); the Commission, for its part, may alter its proposal as long as the Council has not acted (TFEU, art. 293). Outside these exceptions, the Council cannot itself amend the proposal against France's vote, and a majority of Member States, France included, is not enough to amend it either. The text can still change without France's agreement: the Commission may alter its proposal and, under the ordinary legislative procedure, the Council may adopt by qualified majority the Parliament's amendments that the Commission has accepted, at first reading, or that have received its favourable opinion, at second reading (TEU, art. 16(3); TFEU, art. 293 and 294).

<details class="repli"><summary>The articles quoted, word for word</summary>

The Commission's initiative: "{{< ue-val "cit_17_2" >}}" (TEU, art. 17(2)); the article describing the ordinary legislative procedure opens thus: "{{< ue-val "cit_294_2" >}}" (TFEU, art. 294(2)). The Council's request, and what follows a refusal: "{{< ue-val "cit_241" >}}" (TFEU, art. 241). The Council of the European Union consists of a representative of each Member State at ministerial level (TEU, art. 16(2)).

Article 293 TFEU, first paragraph: where the Council acts on a proposal from the Commission, "{{< ue-val "cit_293_1" >}}". Second paragraph: "{{< ue-val "cit_293_2" >}}".

</details>

## What voting rules apply in the Council? {#regles-de-vote}

<div class="figure-lecture">
<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/europe-blocage-en-m.svg" width="300" height="1247">
    <img src="/img/europe-blocage-en.svg" alt="Five bars, as a percentage of the Union's population used by the Council for {{< ue-val "pop_annee" >}}, under ordinary qualified majority, all twenty-seven taking part and all other Member States voting in favour, with the {{< ue-val "pop_seuil_blocage" >}}% threshold: France alone, {{< ue-val "pop_fr" >}}%, does not block; with Germany, {{< ue-val "pop_frde" >}}%, does not block; with Italy, {{< ue-val "pop_frdeit" >}}%, does not block, for lack of a fourth Member State; with {{< ue-val "pop_plus_petit" >}}, {{< ue-val "pop_avec_plus_petit" >}}%, blocks; France with the three least populous Member States ({{< ue-val "pop_petits" >}}), {{< ue-val "pop_fr_petits" >}}%, does not block, for lack of population." width="720" height="523" loading="lazy">
  </picture>
  <figcaption>Blocking minority in the Council in {{< ue-val "pop_annee" >}}: share of population and number of Member States, theoretical examples ({{< ue-val "pop_decision" >}}; author's calculation).</figcaption>
</figure>
<div class="figure-lecture__texte">
<div class="resultat-phrase">

Under ordinary qualified majority, when all twenty-seven vote, France, which accounts for {{< ue-val "pop_fr" >}}% of the Union's population as used by the Council for {{< ue-val "pop_annee" >}}, cannot block a text alone: it needs either at least three other Member States that together account for more than {{< ue-val "pop_manque" >}}% of the population, or {{< ue-val "pop_n_etats_bloc_l" >}} Member States, France included, not voting in favour, whatever their population.

</div>

Under unanimity, by contrast, France's vote against is enough on its own to prevent adoption. The applicable rule depends on the legal basis, the article of the Treaty on which the act is founded.
</div>
</div>

The general case is **qualified majority**, defined as "{{< ue-val "cit_16_4" >}}" (TEU, art. 16(4)); where the Council does not act on a proposal from the Commission or from the High Representative of the Union for Foreign Affairs and Security Policy, the threshold is "{{< ue-val "cit_238_2" >}}" (TFEU, art. 238(2)). The same Article 16 adds: "{{< ue-val "cit_tue16" >}}". That is the general rule; where, under the Treaties, not all the members of the Council take part in the vote, the qualified majority and the blocking minority are calculated on the participating Member States alone (TFEU, art. 238(3)). No Member State therefore forms a blocking minority on its own, and France can be outvoted.

**What France needs to block.** By population, it needs at least three other Member States that together account for more than {{< ue-val "pop_manque" >}}% of the Union's population. With Germany and Italy, it reaches {{< ue-val "pop_frdeit" >}}%, but with only three Member States: a fourth one, whichever it is, is then enough. With the three least populous Member States, it remains far below the threshold. A blocking minority can also gather {{< ue-val "pop_n_etats_bloc_l" >}} Member States not voting in favour, whatever their population, since qualified majority requires fifteen. This calculation states what the rule requires, not which coalitions form; it holds for {{< ue-val "pop_annee" >}}: the Council sets the population of each Member State every year from Eurostat figures ({{< ue-val "pop_decision" >}}), and the record of votes, further down, also covers years when other population figures applied and, earlier still, other voting rules. It concerns ordinary qualified majority, that of texts proposed by the Commission or by the High Representative: when the Council acts on a proposal from neither (so-called reinforced majority, 72% of the members), the four-State rule does not apply, and France, Germany and Italy ({{< ue-val "pop_frdeit" >}}%) can block such a text on their own.

Qualified majority does not, however, cover every change to the text: as seen above, when the Council acts on a proposal from the Commission, it can amend that proposal only by unanimity, except at the conciliation stages of the legislative procedure and for certain budgetary decisions (TFEU, art. 293(1)). A Member State can therefore single-handedly block an amendment that the Commission does not accept; under qualified majority, it cannot single-handedly block the adoption of a proposal that the Commission supports.

The record of votes, further down, spans three regimes of qualified majority: weighted votes, then the double majority with the option of requesting the former calculation, then the double majority alone. The Member States' votes were weighted until {{< ue-val "dm_fin_ancien" >}}. The double majority has applied since {{< ue-val "dm_debut" >}}; until {{< ue-val "dm_option_fin" >}}, a member of the Council could still request the former calculation (Protocol No 36 on transitional provisions).

In other areas, the Council acts **unanimously**: indirect taxation, the Union's own resources or the multiannual financial framework, for example (table below).

**Voting against or abstaining.** Under qualified majority, voting against and abstaining both prevent the Member State's vote from counting towards the favourable majority. But the two positions do not say the same thing politically. Under unanimity, an abstention does not block: a vote against is enough to block. The Treaty puts it this way: "{{< ue-val "cit_238_4" >}}" (TFEU, art. 238(4)).

{{< ue-tableau "instruments" "The voting rule, area by area, for a selection of legal bases" >}}

<details class="repli"><summary>How many legal bases, and how they were counted</summary>

The inventory drawn up from the TFEU counts {{< ue-val "n_plo" >}} legal bases for the ordinary legislative procedure, in {{< ue-val "n_plo_art" >}} articles, and {{< ue-val "n_una" >}} legal bases on which the Council acts unanimously, in {{< ue-val "n_una_art" >}} articles; the latter serve as the basis for both legislative and non-legislative acts. References to unanimity that govern the procedure without serving as the basis for an act (amendment by the Council of the Commission's proposal, art. 293(1); amendments of Parliament on which the Commission has delivered a negative opinion, art. 294(9)) are excluded, like the other articles that describe the procedure. These numbers measure neither the weight of the areas nor how often acts are adopted on each basis.

The text is the consolidated version of the TFEU published in the Official Journal of the European Union on 7 June 2016, read in French and in English. Each area of Articles 3, 4 and 6 is quoted word for word, each list has been checked for completeness against the text, and the English lists have the same number of areas as the French ones. {{< ue-val "n_cond" >}} other bases follow a procedure that depends on the measure (Articles 83(2) and 136(1)). The {{< ue-val "n_plo" >}} legal bases for the ordinary legislative procedure and these {{< ue-val "n_cond_min" >}} conditional ones were compared with the list that the General Secretariat of the Council published in 2010 in its guide to that procedure (Annex III, {{< ue-val "n_temoin" >}} distinct bases). The comparison brought out bases that refer to the procedure without naming it (Articles 42, 62 and 177); once these had been read and added, the two lists matched exactly. Provisions that do not serve as the basis for an act (emergency brakes, bridging clauses, articles describing the procedure) are excluded, each with its reason recorded in the data file.

The list of bases requiring unanimity relies on the presence of the word "<span lang="fr">unanimité</span>" in the French text: a basis that required unanimity without using the word would escape the inventory, and no other list covering the same scope exists to check it against. A 2014 academic inventory (S. Polidori, *Eurostudium3w*) counts {{< ue-val "polidori_tfue" >}} TFEU provisions requiring unanimity, including unanimity in the European Council; since its unit differs, it cannot serve as a check on this inventory.

</details>

## How does France vote in the Council? {#votes-au-conseil}

<div class="figure-lecture">
{{< figure-svg fichier="europe-votes-en" alt="Horizontal bars, one per Member State, sorted by total: votes against in a dark shade, abstentions in a light shade, with both numbers after each bar; France, in blue, is at the bottom of the list. The values are in the table below the figure." >}}Votes against and abstentions of each Member State in the public votes of the Council of the European Union on legislative acts, from {{< ue-val "debut" >}} to {{< ue-val "fin" >}}. The United Kingdom appears only until its withdrawal, Croatia since its accession in 2013, and Denmark and Ireland do not take part in some acts: these raw counts are not a ranking of influence.{{< /figure-svg >}}
<div class="figure-lecture__texte">
<div class="resultat-phrase">

In the public votes of the Council of the European Union on legislative acts, from {{< ue-val "debut" >}} to {{< ue-val "fin" >}}, France voted against {{< ue-val "fr_contre" >}} and abstained {{< ue-val "fr_abst" >}}; it voted in favour in every other case.

</div>

A country that rarely votes against is not necessarily a country that obtains more. These bars show votes, not balances of power.
</div>
</div>

{{< fig-actions id="votes" >}}

All {{< ue-val "n_actes" >}} texts were adopted. On the {{< ue-val "fr_c_l" >}} it voted against, France was outvoted: qualified majority at work. Under qualified majority, its {{< ue-val "fr_a_l" >}} abstentions do not help to reach the favourable majority, any more than a vote against does. Each row of the table links to the result published by the Council and to the act published in the Official Journal, whose date, later than the vote, is that of its signature. The "Second dataset" column compares each count with that of the dataset compiled by the German Institute for International and Security Affairs (SWP), which ends on {{< ue-val "fin_temoin" >}}.

{{< ue-tableau "france" "The acts on which France did not vote in favour" "ouvert" >}}

**Two votes against that the Council's records do not confirm.** The second dataset, drawn from the Council's files by SWP, counts two additional votes against by France, dated {{< ue-val "ecart_date" >}}, with no title or subject. The author looked for them in the Council's publications: its summary of the month's acts mentions neither a meeting nor a legislative act on that day, and its voting-results search returns none between {{< ue-val "ecart_avant" >}} and {{< ue-val "ecart_apres" >}}. These two entries are therefore not counted. Not having found them does not prove that no vote took place: what they referred to remains unknown, and the details of the search are given further down, in the section "How the record was compiled and checked".

{{< ue-tableau "etats" "Each Member State's votes in a table" >}}

In the same record, Germany voted against {{< ue-val "de_c" >}} times and abstained {{< ue-val "de_a" >}} times. The Netherlands voted against {{< ue-val "nl_c" >}} times, Poland {{< ue-val "pl_c" >}} times. Hungary did so {{< ue-val "hu_c" >}} times.

**What these figures do not say.** They describe the formal position of the Member States at the final vote. They measure neither their influence in the negotiation, nor what they obtained or gave up, nor their general capacity to block a decision. The record covers only **public** votes on **legislative** acts: not non-legislative acts, not foreign policy, not the discussions that precede the vote.

<details class="repli"><summary>How the record was compiled and checked</summary>

**The record.** The Council has discontinued its open datasets (notice last reviewed on 10 March 2025); its voting results can now be read only on its search page, which refuses automated requests, and, act by act, in the "voting result" notes of its register. The record was therefore compiled in a browser, on {{< ue-val "releve" >}}, page by page: {{< ue-val "entrees" >}} entries, exactly the total displayed by that search; filtered first on France and then on Germany, it returns the same entries. Among them, {{< ue-val "qmv" >}} fell under qualified majority and {{< ue-val "una" >}} under unanimity; qualified majority without a proposal from the Commission accounts for {{< ue-val "qmv_sp" >}}. The Council displays {{< ue-val "doublons_l" >}} duplicate entries, identical in every field: the number of acts lies between {{< ue-val "entrees_min" >}} and {{< ue-val "entrees" >}}. These duplicates carry no vote against and no abstention (Denmark does not take part in one of them) and change no count of votes against or abstentions; without them, the share of entries in which France votes in favour remains {{< ue-val "fr_pour_pct_sd" >}}%, as with them ({{< ue-val "fr_pour_pct" >}}%).

**The second dataset.** The dataset compiled by the German Institute for International and Security Affairs (SWP) from the Council's data, from {{< ue-val "debut" >}} to {{< ue-val "fin_temoin" >}}, was matched against the record act by act, then Member State by Member State: the counts of votes against and abstentions of {{< ue-val "etats_identiques" >}} Member States out of {{< ue-val "etats_total" >}} are identical in both sources, and the discrepancies for the other Member States are explained by the differences described below, which the data file details. One act voted on 28 March 2023 is missing from the SWP dataset, even though the dataset was frozen two weeks later. Two other untitled entries in the SWP dataset, adopted unanimously, could not be corroborated; they change no count of votes against or abstentions.

**The two entries of {{< ue-val "ecart_date" >}}.** Among the sources that can be consulted today, they appear only in the SWP dataset, with no title or subject, each with France alone voting against. They carry voting-procedure identifiers from the Council's open files, 4637 and 4782, which the Council no longer publishes. That they represent two distinct votes is not established: they bear the same date and the same pattern of votes, and the second has no metadata, so it may be a duplicate of the first. The Council's monthly summary of acts for May 2021 (document ST 8962/21, published on 28 June 2021) mentions no Council meeting on that day; for that day it lists only one act, a common foreign and security policy decision adopted by written procedure, outside the scope of legislative acts, and it reports no legislative written procedure in the month. The Council's voting-results search, consulted on 12 October 2026, returns votes on {{< ue-val "ecart_avant" >}} and then on {{< ue-val "ecart_apres" >}}, and none in between; the Council's document register contains no voting result in the week of {{< ue-val "ecart_date" >}}, while it does contain those of the previous week. As they could not be corroborated, the published count does not include them. Asked on 26 November 2026, the public information service of the Council's General Secretariat replied on 14 December that no vote is recorded in its database for that date; it could not look up the two procedures, whose identifiers no longer lead to any page, and states that its reply is not an official position of the Council. None of the documents read makes it possible to say which act they concerned, or whether they reflect a data-entry error, a duplicate or a vote that was never published.

**The five acts.** For each, the Council's "voting result" note and the act published in the Official Journal, in French and in English, were archived on 12 October 2026. The count is taken from the annex to the note and from the Council's search page; the script that produces the page's figures and checks (see "Sources") verifies, in the archived documents, the procedure, the date of the vote and, in the act, its number, its date and the statement that the Council adopted it on that date. The {{< ue-val "n_actes_temoin" >}} votes covered by the SWP dataset, up to {{< ue-val "fin_temoin" >}}, have the same count there, which the script recalculates from that dataset; the {{< ue-val "n_actes_source" >}} later ones are documented at the source, with no second dataset: the script reads each Member State's vote on each of them in the archived annex to the Council note. {{< ue-val "n_ponderes_maj" >}} of these votes, held before {{< ue-val "dm_debut" >}}, were counted in weighted votes.

**What the producer of the second dataset already wrote.** Two SWP researchers, one of them a co-author of the dataset, wrote in December 2021, in a working paper: "{{< ue-val "swp21_cit" >}}". This page's record counts, from 2010 to 2021, {{< ue-val "swp21_contre" >}} vote against and {{< ue-val "swp21_abst" >}} abstentions by France: the same count, which therefore does not include the {{< ue-val "swp24_ecart" >}} votes against of {{< ue-val "ecart_date" >}} that the dataset carries. In April 2024, the same institute wrote, for the period from 2010 to September 2023: "{{< ue-val "swp24_cit" >}}". This page's record counts {{< ue-val "swp24_nonpour" >}} votes against or abstentions over that period. If “outvoted” also covers abstentions in 2024, which the 2021 sentence did not, the numerical difference is {{< ue-val "swp24_ecart" >}} occurrences, as many as the {{< ue-val "swp24_ecart" >}} disputed entries of {{< ue-val "ecart_date" >}}. In the absence of a list naming the {{< ue-val "swp24_annonce" >}} votes retained in the 2024 analysis, this match does not establish that they are the same acts.

</details>

## France has almost always voted in favour in the Council: did it get what it wanted? {#voter-oui}

The final vote records only the last step of a sequence. **First**, each government arrives with a position: what it asks for, what it refuses. **Next**, the text is negotiated. The Commission may alter its proposal as long as the Council has not acted, the European Parliament adopts its own positions and, on the governments' side, "{{< ue-val "cit_16_7" >}}" (TEU, art. 16(7)). **Then** a final text, which may depart from what each Member State asked for at the outset, is put to the vote. **Finally**, each Member State votes in favour or against, abstains, or does not take part.

A "yes" at this last step is compatible with three stories: the Member State obtained most of what it asked for, it contributed to a compromise without obtaining everything, or it rallied to a text it would have preferred to see drafted differently. The count does not allow them to be told apart. That would require sources on the negotiation itself, act by act, which the record of votes does not contain. The final vote is an observation, not a history of preferences and concessions.

**What research adds.** The final vote shows that the French government accepted the text put to the Council; it reveals neither what that government asked for at the outset nor what it had to give up along the way. In this page's record, Germany voted against {{< ue-val "de_c" >}} times and France {{< ue-val "fr_contre" >}}. In another field, the reforms of the euro area from 2010 to 2015, Degner and Leuffen find, for France and Germany, similar average distances between initial positions and the agreements reached, and the study by Lundgren and co-authors ranks them among the five Member States least favoured by the outcome of these reforms. A final vote and the distance between an initial position and an agreement do not measure the same thing, even when they concern the same reform. **To judge a government's success in a negotiation, one must compare what it asked for with what it obtained: counting its refusals is not enough.** The rallying of a government to a text it disapproved of is documented in the Council; none of the studies read measures its frequency among France's votes.

{{< confrontation-recherche verifie="2026-12-12" publie="oui" resume="votes and negotiations" >}}
**What we observe.** The public votes of the Council on legislative acts, from {{< ue-val "debut" >}} to {{< ue-val "fin" >}}: France voted against {{< ue-val "fr_contre" >}} and abstained {{< ue-val "fr_abst" >}}. Not measured: its initial positions and what it obtained.

**What other studies add.** From 2010 to 2021, out of 1,154 votes, France voted against once and abstained twice: the lowest contestation rate of the twenty-eight Member States; Germany's is 4.85% (Pourebrahimi, Table 3.10, whose numbers match those of this page). On the votes of 1998 to 2004, Hayes-Renshaw, van Aken and Wallace already saw two possible explanations: either France gets its interests accommodated, or its political culture leads it "to prefer to appear at the final stage of decision on the side of the majority".

**What weakens this reading.** The following studies, which challenge the first explanation if it is taken as a general one. In the reform of the euro area, from 2010 to 2015, France, Germany and Italy are among the five Member States for which the outcome departs most from the initial position (Lundgren and co-authors); on these reforms, France's average distance to the outcome is close to Germany's, 43.6 versus 47 on a 100-point scale (Degner and Leuffen); these studies of the euro-area reforms do not amount to two independent confirmations on legislative votes, and close averages demonstrate no equivalence. The final vote also hides part of the disagreements: on the texts debated in public by finance ministers from 2010 to 2015, among the governments that had mostly expressed disapproval, only 18% then voted against or abstained (Wratil and Hobolt); from 2004 to 2016, at least one Member State attached a formal statement to 26.89% of legislative acts, and at least one voted against 12.72% of them (Hagemann, Bailer and Herzog). Stéphanie Novak, who interviewed national delegations, describes an "old and well-established norm of losers rallying" (author's translation). Rallying is therefore documented in the Council.

**What remains open.** What France obtained after 2015: none of the studies read measures it. Which of the readings holds for each text of the record, and whether France attaches statements to its votes in favour.

**References read**

- Pourebrahimi Andouhjerdi, A., *Essays on legislative decision-making in the European Union*, doctoral thesis, Leiden University, 2025, hdl 1887/4175838.
- Hayes-Renshaw, F., van Aken, W. and Wallace, H., "When and Why the Council of Ministers of the EU Votes Explicitly", European University Institute, RSCAS working paper 2005/25 (published in the *Journal of Common Market Studies*, 44(1), 2006).
- Lundgren, M., Bailer, S., Dellmuth, L., Tallberg, J. and Târlea, S., "Bargaining success in the reform of the Eurozone", *European Union Politics*, 20(1), 2019, accepted manuscript.
- Degner, H. and Leuffen, D., "Franco-German cooperation and the rescuing of the Eurozone", *European Union Politics*, 20(1), 2019.
- Wratil, C. and Hobolt, S., "Public deliberations in the Council of the European Union: Introducing and validating DICEU", *European Union Politics*, 20(3), 2019.
- Hagemann, S., Bailer, S. and Herzog, A., "Signals to Their Parliaments? Governments' Use of Votes and Policy Statements in the EU Council", *Journal of Common Market Studies*, 57(3), 2019, accepted manuscript.
- Novak, S., "L'opacité du consensus. La prise de décision au Conseil de l'Union européenne", *La Vie des idées*, 26 June 2009.
{{< /confrontation-recherche >}}

## Does France transpose directives on time? {#transposition}

<div class="figure-lecture">
<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/europe-transposition-en-m.svg" width="300" height="782">
    <img src="/img/europe-transposition-en.svg" alt="Two lines, share of Single Market directives not transposed on time, by edition of the Commission's scoreboard, from {{< ue-val "tr_s_debut" >}} to {{< ue-val "tr_s_fin" >}}: France in blue, EU average in grey, 1% target dashed. France is below the average in {{< ue-val "tr_s_sous" >}} of the {{< ue-val "tr_s_comp" >}} editions compared; its deficit ranges from {{< ue-val "tr_s_min" >}}% ({{< ue-val "tr_s_min_an" >}}) to {{< ue-val "tr_s_max" >}}% ({{< ue-val "tr_s_max_an" >}}); in the latest edition, France and the average stand at {{< ue-val "tr_def" >}}%. No data for France in November 2011." width="720" height="463" loading="lazy">
  </picture>
  <figcaption>Transposition deficit of Single Market directives, France and EU average, edition by edition (European Commission, scoreboards; series reconstructed by the author).</figcaption>
</figure>
<div class="figure-lecture__texte">
<div class="resultat-phrase">

According to the Commission's scoreboard, as at {{< ue-val "tr_date" >}}, {{< ue-val "tr_def" >}}% of the Single Market directives past their deadline had not been notified by France as fully transposed, the same as the EU average and above the 1% target set by the European Council; in the series the author reconstructed from {{< ue-val "tr_s_n" >}} editions, France's deficit had not reached or exceeded that average since the {{< ue-val "tr_s_dern_egal" >}} edition, and was below it in {{< ue-val "tr_s_sous" >}} of the {{< ue-val "tr_s_comp" >}} editions compared since {{< ue-val "tr_s_debut" >}}.

</div>

After the vote, France must apply the acts that bind it, even if it voted against them.
</div>
</div>

For a directive, the Treaty states: "{{< ue-val "cit_288" >}}" (TFEU, art. 288); each directive sets the date by which it must be transposed. Every year, in its Single Market Scoreboard, the European Commission measures the share of Single Market directives that are not transposed on time: this is the transposition deficit.

As at {{< ue-val "tr_date" >}}, this deficit stood at {{< ue-val "tr_def" >}}% in France, the same value as the EU average. That amounts to {{< ue-val "tr_retard" >}} directives out of {{< ue-val "tr_dues" >}}: those for which the Commission had not received complete notification by {{< ue-val "tr_notif" >}}, for directives whose deadline fell on or before {{< ue-val "tr_date" >}}; it is an indicator of notification, distinct from the conformity deficit, discussed below. This indicator says neither how many directives were late and have since been transposed, nor whether their transposition is legally correct. The Commission also counts the directives it considers incorrectly transposed, on the basis of its infringement proceedings: this is the conformity deficit, at {{< ue-val "tr_conf" >}}% for France. The EU average is {{< ue-val "tr_conf_ue" >}}%. The opening of infringement proceedings does not itself establish a breach found by the Court. The Commission places France among the {{< ue-val "tr_double" >}} Member States that combine a high transposition deficit and a high conformity deficit.

**France loses its lead over the EU average.** Between the previous edition and the latest one, its deficit went from {{< ue-val "tr_prec" >}}% to {{< ue-val "tr_def" >}}%, and the EU's from {{< ue-val "tr_prec_ue" >}}% to {{< ue-val "tr_def_ue" >}}%. France's favourable gap of {{< ue-val "tr_ecart_prec" >}} percentage {{< ue-val "tr_ecart_prec_pt" >}} has disappeared: France has thus drawn level with an average that itself deteriorated by {{< ue-val "tr_hausse_pts_ue" >}} percentage points, while its own deficit rose by {{< ue-val "tr_hausse_pts" >}} percentage points. The same edition of the scoreboard names France among the Member States whose deficit shows a "worrying rise" compared with the previous edition ("France and Hungary ({{< ue-val "tr_hausse" >}}%)"). It also counts France among those whose average transposition delay lengthens the most (+{{< ue-val "tr_mois_hausse" >}} months: the largest of the increases the Commission calls moderate; only Hungary's is sharper).

The long series puts this movement in context: over {{< ue-val "tr_s_comp" >}} editions compared, France was below the EU average in {{< ue-val "tr_s_sous" >}}, level with it in {{< ue-val "tr_s_egal" >}} and above it in {{< ue-val "tr_s_dessus" >}}; its deficit ranged from {{< ue-val "tr_s_min" >}}% ({{< ue-val "tr_s_min_an" >}}) to {{< ue-val "tr_s_max" >}}% ({{< ue-val "tr_s_max_an" >}}), and exceeded the 1% target in only {{< ue-val "tr_s_sup1" >}} editions. **This series places France relative to the average at each date; it does not measure a change on a constant basis**: the author reconstructed it from {{< ue-val "tr_s_n" >}} editions of the scoreboard, between which the number of directives tracked, the publication frequency and EU membership changed.

<details class="repli"><summary>How these values were recorded, and what target was set</summary>

The Commission publishes the latest edition only in an interactive table, with no file: its values were recorded from an archived screenshot, and the EU averages checked against the Commission's text. The series in the chart was recorded edition by edition from the Commission's scoreboards (documents from 2009 to 2020, pages kept by the EU web archive for 2021 to 2025); each value was checked against the figure restated in the following edition, where there is one; the November 2011 value for France is missing, as no edition was found for that date. The European Council set a transposition deficit target of 1% in 2007. The Commission has proposed lowering it to 0.5% (Single Market Act of 2011, Communication of March 2023), but its scoreboards still measure Member States against the 1% target.

</details>

{{< ue-tableau "transposition" "France's transposition indicators" >}}

A delay can lead to infringement proceedings: the Commission, after giving the Member State the opportunity to submit its observations, delivers a reasoned opinion, then, if the State does not comply within the period laid down, may bring the matter before the Court of Justice (TFEU, art. 258); another Member State may also do so, after bringing the matter before the Commission (art. 259). Where a Member State has failed to notify measures transposing a directive adopted under a legislative procedure, the Court may, as soon as it finds the infringement, impose a lump sum or a penalty payment, not exceeding the amount specified by the Commission (art. 260(3)).

## Before assessing a European promise, what should be checked? {#avant-d-evaluer}

A campaign promise that touches on Europe can be tested against six questions, in this order.

1. **Has the area been conferred on the Union?** If not, or if the Union may only support, coordinate or supplement the action of the Member States in that area, France decides alone, while respecting the common rules; if the competence is shared, the room for manoeuvre depends on what the Union has already adopted.
2. **Does the promise involve overriding a European obligation?** If so, by what legal mechanism does France intend to change it or cease to be bound by it? A contrary national law is not enough ([see above](#primaute)).
3. **Who must propose?** As a rule, the Commission: France can ask for a proposal, through the Council or with other Member States, but cannot table one alone.
4. **Which voting rule does the legal basis set?** Under qualified majority, France can be outvoted; under unanimity, its vote against is enough to block, its abstention is not.
5. **What will France have to do after adoption?** Apply a regulation, transpose a directive by the set date, under the supervision of the Commission and the Court.
6. **What will the final vote show?** France's position at the last moment, not what it obtained along the way.

<div class="retenir">

<p class="retenir__surtitre">Summary</p>

## What to remember {#retenir}

Saying "I will change the European rule" leaves a question open: who will have to say yes? In the areas the Treaties have not conferred on the Union, and in those where the Union only supports the action of the Member States, such as education, France decides alone, in compliance with Union law. Elsewhere, the Commission generally proposes; the Council, in which France sits alongside the other governments, acts and, in the ordinary legislative procedure, adopts the text with the European Parliament. In the Council's public legislative votes, from {{< ue-val "debut" >}} to {{< ue-val "fin" >}}, France voted against {{< ue-val "fr_contre" >}}, abstained {{< ue-val "fr_abst" >}} and voted in favour in every other case: its governments approved almost all the texts, and what they obtained shows in the negotiation, not in the vote. Whoever promises to block a European text should be asked whether France's refusal is enough and, if not, which allies they count on. Whoever promises to replace it should be asked who will propose the new text and which majority will adopt it. Whoever promises to override a European rule should be asked by which route France will change it or cease to be bound by it: a contrary law is not enough. **Preventing a decision and having another one adopted are two distinct promises.**

</div>

{{< appel-livre slug="un-president-peut-il-tenir-ses-promesses" sur="Changing the European rules" avis="non" >}}
This page draws the boundary between what France decides alone, what it decides with the other Member States and what it can prevent. The book, in French, follows two French preferences all the way to the European rule, one adopted, the other blocked, and compares promises to "change Europe" with what the Treaty allows. It gives no voting advice.
{{< /appel-livre >}}

## What this page does not say {#limites}

- **Whether the Union decides too much or too little, and whether France carries much or little weight in it**: none of the indicators presented makes it possible to judge that.
- **The influence of each Member State**: the page does not relate votes against and abstentions to the number of votes in which each Member State could take part; such a normalisation would require building those denominators, and would still say nothing about influence.
- **Coalitions**: the blocking-minority calculation states what the rule requires, not which coalitions form.
- **The Union's other decisions**: the page counts neither acts of the Commission, nor decisions of the European Central Bank, nor judgments of the Court of Justice, nor Council votes on non-legislative acts, such as those on signing a trade agreement. Thus the January 2026 decisions on signing the agreement between the Union and Mercosur, adopted by written procedure, fall outside the record, whatever each Member State's vote.
- **Case law**: the page does not survey exhaustively the case law of the Court that interprets the Treaties; primacy and its limits are examined specifically, on the basis of the founding judgments and of five cases decided from 2020 to 2025.
- **Dates**: votes run to {{< ue-val "fin" >}} and transposition to {{< ue-val "tr_date" >}}; the population is the one the Council uses for {{< ue-val "pop_annee" >}}.

## Frequently asked questions {#questions-frequentes}

{{< faq-visible colonnes="2" >}}

## Sources {#sources}

<div class="paire">
<div>

**Treaty on European Union**, consolidated version, Official Journal of the European Union C 202 of 7 June 2016 (EUR-Lex), art. 4, 5, 15, 16, 17, 19, 48 and 50; Declaration No 17 concerning primacy, annexed to the Final Act of the Intergovernmental Conference which adopted the Treaty of Lisbon, with the opinion of the Council Legal Service of 22 June 2007.

</div>
<div>

**Treaty on the Functioning of the European Union**, same Official Journal, art. 2 to 6, 18, 76, 238, 241, 258 to 260, 263, 267, 288, 293 and 294, and the whole Treaty for the legal bases; Protocol No 36 on transitional provisions.

</div>
</div>

**Primacy and the Constitution.** Court of Justice of the European Union, judgments of 15 July 1964, *Costa v E.N.E.L.*, case 6/64; of 17 December 1970, *Internationale Handelsgesellschaft*, case 11/70; of 24 June 2019, *Popławski*, case C-573/17, paragraphs 58 to 68; of 6 October 2020, *La Quadrature du Net and Others*, joined cases C-511/18, C-512/18 and C-520/18, paragraph 99 and operative part; of 18 December 2025, *Commission v Poland*, case C-448/23, paragraphs 229 and 230, and operative part (EUR-Lex). French Constitution of 4 October 1958, art. 54, 55 and 88-1. Constitutional Council, decisions No 92-308 DC of 9 April 1992, No 97-394 DC of 31 December 1997, No 2004-505 DC of 19 November 2004, No 2006-540 DC of 27 July 2006, No 2007-560 DC of 20 December 2007 and No 2021-940 QPC of 15 October 2021. Conseil d'État, Assembly, 20 October 1989, *Nicolo*, No 108243; 30 October 1998, *Sarran and Others*, No 200286; 21 April 2021, *French Data Network and Others*, No 393099; 17 December 2021, No 437125. Cour de cassation, mixed chamber, 24 May 1975, *Société des cafés Jacques Vabre*, No 73-13.556; plenary assembly, 2 June 2000, *Fraisse*, No 99-60.274. European Commission, December 2021 infringements package, 2 December 2021 (closure of the proceedings against Germany). German Federal Constitutional Court, judgment of 5 May 2020, 2 BvR 859/15 and others. Polish Constitutional Tribunal, judgment of 7 October 2021, K 3/21.

<div class="paire">
<div>

**Council of the European Union**, search of voting results on legislative acts (recorded on {{< ue-val "releve" >}}); "voting result" notes of the public register of documents, linked to the five acts of the table; monthly summary of Council acts, May 2021 (ST 8962/21, 28 June 2021); General Secretariat of the Council, *Guide to the ordinary legislative procedure*, 2010, Annex III (doi 10.2860/74684).

</div>
<div>

**Council of the European Union**, Council Decision (EU, Euratom) 2025/2427 of 17 November 2025 amending its Rules of Procedure, Annex III (population of each Member State for qualified majority, applicable in 2026), Official Journal of the European Union, L series, 27 November 2025 (EUR-Lex, CELEX 32025D2427).

</div>
</div>

<div class="paire">
<div>

**Official Journal of the European Union** (EUR-Lex), the five acts of the table, linked row by row.

</div>
<div>

**Ondarza, Nicolai von and Bochtler, Paul**, *Public Voting Data of the Council of the EU*, version 2.0.0, SWP, 2023, doi [10.7802/2560](https://doi.org/10.7802/2560), CC BY 4.0 licence.

</div>
</div>

**European Commission**, Single Market and Competitiveness Scoreboard, transposition, edition as at {{< ue-val "tr_date" >}}.

The figures, the checks and the charts are produced by a single script. It reads the archived Treaties, in which it finds each quotation word for word, as well as the SWP dataset and the archived documents of the five acts. The counts of votes by Member State, recorded in a browser, and the count of each act, read in the annex to the Council's note, are transcribed in the script, which stops if the recalculation from the SWP dataset contradicts them over the common period, apart from the discrepancies explained in the data file; for votes after March 2023 there is no second dataset. For the two votes against in the SWP dataset that the count sets aside, the script reads the archived summary of the Council's acts for May 2021 and checks that, between the two votes that frame them in the Council's search (votes transcribed in the script), the SWP dataset contains no other entry. The population of each Member State is read by the script from the archived Council decision, and the script stops if the shares it calculates do not match, after rounding, those stated in the decision; the blocking-minority calculation is the author's. The transposition indicators are transcribed from a screenshot, and their EU averages checked against the Commission's text. **Download the data** (CC BY 4.0 licence): [CSV](/promesses_europe.csv), long format; [JSON](/promesses_europe.json), with the legal bases, the explained gaps, the five acts and the report of the checks. This dataset is also archived on Zenodo, with the six other datasets in the same series and their methods note, under a permanent identifier: [doi:10.5281/zenodo.23212664](https://doi.org/10.5281/zenodo.23212664), the identifier shared by all versions, which leads to the most recent, that of 12 October 2026; the corrections made since are not yet included.

{{< reutiliser figures="figures_europe" jeu="promesses_europe" sources="TEU and TFEU, Council of the EU, Official Journal, SWP / GESIS and European Commission" donnees="The votes against, abstentions and non-participation of each Member State in the Council, the five acts on which France did not vote in favour, with their count and references, the TFEU legal bases by decision rule and France's transposition indicators; the same content is available in CSV (long format), readable in a spreadsheet." >}}
In the areas the Treaties have not conferred on the Union, and in those where the Union only supports the action of the Member States, such as education, France decides alone, while respecting the common rules. Elsewhere, the Commission generally proposes and the Council votes, sometimes unanimously but most often by qualified majority, under which France can block a text only with at least three other Member States. In the public votes of the Council on legislative acts, from {{< ue-val "debut" >}} to {{< ue-val "fin" >}}, France voted against {{< ue-val "fr_contre" >}}, and the {{< ue-val "fr_c_l" >}} texts were adopted; it abstained {{< ue-val "fr_abst" >}} and voted in favour in every other case: these votes do not say what it obtained or gave up in the negotiation.
{{< /reutiliser >}}
