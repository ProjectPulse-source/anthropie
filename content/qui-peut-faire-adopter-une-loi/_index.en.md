---
title: "Who can get a law passed in France?"
url: /en/who-can-get-a-law-passed-in-france/
description: "Tabling a bill, bringing it to the floor, having the final say: the French Constitution shares these keys between the Government, members of Parliament and the two Houses. It entrusts the passing of statutes to Parliament, and three situations must be distinguished (article 49.3, budget ordinances, referendum). The origin of the laws promulgated since 2012, matched law by law between the National Assembly, the Senate and the Journal officiel, the fate of private members' bills, and the uses of article 49, paragraph 3. Open data."
chapo: "Parliament passes statutes (article 24). The Prime Minister, deputies and senators can initiate them. If the two Houses pass a private member's bill in identical terms, the Government has no general right of veto. If they remain in disagreement, only the Government can ask the National Assembly to reach a final decision (article 45), except notably for an amendment to the Constitution. In the 16th legislature (2022-2024), {ado.P16} of the {ado.N16} ordinary laws promulgated, excluding treaties, arose from a bill tabled by a deputy or a senator; yet, when the Assembly was dissolved in June 2024, {ado.Zpct16}% of the ordinary private members' bills tabled first in the National Assembly had never been debated there in plenary, according to its data. How can this gap be explained?"
date: 2026-10-06
lastmod: 2026-12-13
# English version of tab 2 of the "Presidential promises" dossier (FR: content/qui-peut-faire-adopter-une-loi/_index.md).
# Same tokens, same keys: values come from the affichage_en block of data/promesses_adopter.json
# (scripts/update_promesses_adopter.py), whose guards cover both languages. The Constitution is quoted in the English
# translation published by the Conseil constitutionnel, checked word for word; other French texts are quoted in French,
# followed by our translation.
journal:  # révisions qui changent la lecture de la page
  - {date: 2026-12-13, texte: "Data read on 12 December 2026: the laws promulgated and the uses of article 49.3 since 6 October, including those of December 2026 on the budget bills for 2027; an opening that first answers the question in the title; a confrontation with the research literature; amendments to the Constitution excluded from the National Assembly's final say. The same day, after publication: the 2025-2026 session added to the table by session (39 laws out of 55 arising from a private member's bill), the laws matched one by one with the Assembly's barometer; the 2008 rule on article 49.3 tested against the research."}
  - {date: 2026-11-19, texte: "Clarification: every law promulgated since 2012 went through Parliament, the last referendum having been held on 29 May 2005; the summary says that private members' bills outnumber government bills in the National Assembly."}
  - {date: 2026-11-18, texte: "Corrections after a review of the sources: at the final reading, the Government's engagement of its responsibility amounts to the final adoption of the bill; the special acts of December 2024 and December 2025 are counted among finance acts, as the organic law on finance acts provides; counts of private members' bills cover bills first tabled in the National Assembly."}
  - {date: 2026-11-06, texte: "Correction: the page said the National Assembly allows no offset for expenditure; according to its sheet no. 52, its Bureau accepts one when a private member's bill is tabled, article 40 remaining applicable afterwards."}
donnees: [promesses_adopter]
date_suit: [promesses_referendum]  # date of the last referendum (ref-val dernier, 19/11/2026)
og_title: "Who can get a law passed in France? The origin of laws, bills never debated in plenary, the agenda and article 49.3 — S. Lalut"
og_image: "images/og-adopter-promesse-en.jpg"
og_image_alt: "Share card: who initiated the laws promulgated in France? Ordinary laws, by legislature, from the 14th to the 17th (ongoing on 12 December 2026): government bills, private members' bills tabled in the National Assembly and in the Senate."
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html)
  jeu: "promesses_adopter"
  nom: "Origin of the laws promulgated in France from 2012 to 2026, private members' bills tabled in the National Assembly, and uses of article 49, paragraph 3"
  description: "Formal origin at the initial tabling (government bill, private member's bill tabled in the National Assembly or in the Senate) of the laws promulgated from the 14th to the 17th legislature, matched law by law between National Assembly data, the Senate's Dosleg database and the Journal officiel: ordinary laws (excluding treaties, finance acts, social security financing acts, institutional and constitutional acts), all kinds except treaties, and laws promulgated between two legislatures; ordinary private members' bills tabled in the National Assembly with no plenary debate before the end of the legislature, including after removing the net difference with the statistical bulletins; uses of article 49, paragraph 3 by legislature, and the finance acts promulgated after at least one use."
  couverture_temporelle: "2012/2026"
  couverture_spatiale: "France"
  variables:
    - {nom: "Laws promulgated by origin", unite: "laws"}
    - {nom: "Private members' bills tabled and not debated in the chamber", unite: "bills"}
    - {nom: "Uses of article 49, paragraph 3", unite: "uses"}
  sources:
    - "https://data.assemblee-nationale.fr/"
    - "https://data.senat.fr/dosleg/"
    - "https://www.conseil-constitutionnel.fr/en/constitution-of-4-october-1958"
  mots: ["French Parliament", "private member's bill", "government bill", "parliamentary agenda", "article 49.3", "article 45", "National Assembly", "Senate", "France", "political promises"]
  fichiers: ["promesses_adopter.csv", "promesses_adopter.json"]
  doi: "10.5281/zenodo.23212664"
  apropos: "electoral promises and French political institutions"
faq:
  - question: "Who can propose a law in France?"
    answer: "Under article 39 of the Constitution (English translation published by the Constitutional Council), \"{ado.cit_art39}\" A text from the Government is a government bill (projet de loi); one from a deputy or a senator is a private member's bill (proposition de loi). In the scope studied ({ado.champ}), {ado.P16} of the {ado.N16} laws promulgated during the 16th legislature arose from a private member's bill, {ado.G16} from a government bill. A private member's bill is, however, not admissible if it creates or increases public expenditure, or if it reduces public revenue without offsetting the loss by another source of revenue (article 40, as the National Assembly applies it); when the bill is tabled, the National Assembly accepts that expenditure be offset, article 40 remaining applicable afterwards."
  - question: "Can a law be passed in France without Parliament voting on its text?"
    answer: "Three situations must be distinguished: making the passing of a bill an issue of a vote of confidence, under which the bill is considered passed at one stage without the deputies voting on it, unless a motion of no confidence is carried (articles 49, paragraph 3, and 50); bringing a budget into force, or implementing it, by ordinance if Parliament has not reached a decision within the time limits, without a statute passed by vote (articles 47 and 47-1); passing a law by referendum (article 11)."
ressource:  # index /en/resources/ (layouts/ressources/list.html)
  type: ["juridique-institutionnel"]  # protocole de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/qui-peut-faire-adopter-une-loi.md"  # fiche de conception (règle 12 du site)
  bloc: "promesses"
  livres: ["un-president-peut-il-tenir-ses-promesses"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 20
  refonte: "2026-12-13"
  nature: "National Assembly, Senate and Journal officiel data, matched law by law; open data"
onglet:  # bar of its block (partials/barre-bloc.html, set by the template)
  long: "Who can get a law passed in France?"
  court: "Pass"
  role: "tabling, floor, final say, 49.3"
---

<div class="carte-point carte-point--lecture">

<p class="carte-point__titre">In the 16th legislature, how could most laws arise from private members' bills when most deputies' bills did not reach the floor?</p>

The two findings do not start from the same texts. The first starts from the laws and goes back to their origin: of the {{< ado-val "N16" >}} ordinary laws promulgated in the 16th legislature, excluding treaties, {{< ado-val "AN16" >}} arose from a private member's bill tabled in the Assembly, {{< ado-val "SEN16" >}} from one tabled in the Senate, {{< ado-val "G16" >}} from a government bill. The second starts from the private members' bills and follows what became of them: of the {{< ado-val "NZ16" >}} ordinary private members' bills tabled first in the Assembly, {{< ado-val "Z16" >}} had not been debated there in plenary before the dissolution, according to its data. Private members' bills far outnumber government bills: a small share of them, once passed, can supply most of the ordinary laws promulgated, excluding treaties, even though the majority of deputies' bills did not reach the floor.

<div class="carte-point__acces">

Direct access: [who tables laws](#origine-des-lois) · [the bills that reach the floor](#propositions-en-seance) · [article 49, paragraph 3, and the budget](#article-49-3) · [judging a promise that needs a law](#trois-questions)

</div>

</div>

{{< reutiliser-ancre >}}

The Constitution entrusts the passing of statutes to Parliament (art. 24): "{{< ado-val "cit_art24" >}}" Three situations depart from this rule. When the Prime Minister makes a bill an issue of a vote of confidence, the bill is considered passed at the stage it has reached, unless a motion of no confidence is carried (art. 49, para. 3). If Parliament has not reached a decision within the time limits, the provisions of a Finance Bill or Social Security Financing Bill (the State budget or the social security budget) may be brought into force (art. 47) or implemented (art. 47-1) by ordinance, without becoming a statute passed by vote. Lastly, a law may be passed by referendum (art. 11); none has been passed that way since 2012, the last referendum having been held on {{< ref-val "dernier" >}}. This page therefore follows the route that all laws promulgated since 2012 have taken, that of Parliament, article 49.3 included: who tabled each of them, whether the private members' bills tabled in the National Assembly were debated in plenary, and how many times article 49, paragraph 3, was used. The Constitution is quoted in the English translation published by the Constitutional Council (Conseil constitutionnel).

## Who initiated the laws promulgated? {#origine-des-lois}

Do laws mostly come from the Government? The formal origin of each promulgated law, that is, who tabled the text, makes it possible to check. A text from the Government is a government bill; one from a deputy or a senator, a private member's bill. A promulgated law is one that has been passed and that the President of the Republic has made enforceable; a legislature (législature) is the term of a National Assembly, from one election to the next. The count covers ordinary laws, those that follow the standard legislative procedure. It leaves aside the laws with a procedure or an origin of their own: {{< ado-val "champ_def" >}}.

<div class="figure-lecture">
{{< figure-svg fichier="adopter-origine-en" alt="100% stacked bars by legislature, from the 14th to the ongoing 17th: share of the laws arising from a private member’s bill tabled in the National Assembly, from one tabled in the Senate, from a government bill; a dotted line marks half, a triangle the lower bound where the origin of some laws rests on a single source. The share of parliamentary origin is below half for the 14th and above for the following ones; on the right, the share for all kinds except treaties. The values are in the table below the figure." >}}Laws promulgated, assigned to the legislature of their promulgation, by the origin of the text at its initial tabling. Scope studied: laws promulgated, {{< ado-val "champ" >}}.{{< /figure-svg >}}
<div class="figure-lecture__texte">
<div class="resultat-phrase">

In the scope studied, the share of the laws promulgated that arose from a private member's bill is {{< ado-val "Ppct14" >}}% during the 14th legislature (2012-2017), then rises above half: {{< ado-val "Ppct15" >}}% during the 15th (at least {{< ado-val "Pminpct15" >}}% if only parliamentary origins confirmed by both National Assembly and Senate data are counted), {{< ado-val "Ppct16" >}}% during the 16th and {{< ado-val "Ppct17" >}}% during the 17th, still ongoing as at {{< ado-val "releve" >}}.

</div>

**What origin does not tell us.** It says who tabled the text, not who wanted it or what became of it. A private member's bill may have been prepared with a ministry or supported by the Government; a government bill may be substantially amended by Parliament. The rising share of private members' bills therefore does not measure growing autonomy of members of Parliament: none of these series observes such influences.

</div>
</div>

{{< fig-actions id="origine" >}}

{{< ado-tableau "lois" "The figure's values in a table" >}}

**What takes the share past half during the 15th.** From the 14th to the 15th legislature, the laws in scope arising from a private member's bill rise from {{< ado-val "P14" >}} to {{< ado-val "P15" >}}, while those arising from a government bill fall from {{< ado-val "G14" >}} to {{< ado-val "G15" >}}. Had laws arising from government bills stayed at {{< ado-val "G14" >}}, the {{< ado-val "P15" >}} laws of parliamentary origin of the 15th would have accounted for only {{< ado-val "cf_g" >}}% of the laws in scope: a minority. Against {{< ado-val "G15" >}} laws arising from government bills, the {{< ado-val "P14" >}} laws of parliamentary origin of the 14th would have accounted for {{< ado-val "cf_p" >}}%. On the full count, without the lower bound, the fall in government bills would thus have sufficed to take the share past half; the rise in private members' bills would not. If only the {{< ado-val "Pmin14" >}} laws of parliamentary origin confirmed by both sources (National Assembly data and the Senate's Dosleg database) in the 14th are kept, against the {{< ado-val "G15" >}} laws arising from government bills in the 15th, the share falls to {{< ado-val "cf_pm" >}}%; it falls further if the laws of the 15th whose origin rests on the Senate alone are also counted as not of parliamentary origin. In these cases, both movements are needed to exceed half. This calculation breaks a result down; it does not say why fewer government bills became law.

**Does the scope change the answer?** For the 15th legislature, yes. During the 15th, {{< ado-val "Ppct15" >}}% of the laws in the scope studied are of parliamentary origin, but only {{< ado-val "Ptotpct15" >}}% counting all kinds except treaties ({{< ado-val "Ptot15" >}} laws out of {{< ado-val "Ntot15" >}}). This second count puts finance, institutional and constitutional acts back in; it also gives {{< ado-val "Ptotpct14" >}}% during the 14th, {{< ado-val "Ptotpct16" >}}% during the 16th and {{< ado-val "Ptotpct17" >}}% during the 17th. **Whether laws of parliamentary origin are a majority during the 15th therefore depends on the scope chosen.** During the 16th and 17th, they are a majority in both counts.

Finance, institutional and constitutional acts are left out of the main count because specific rules govern their origin or procedure. Articles 47 and 47-1 of the Constitution refer only to Finance Bills and Social Security Financing Bills, and all finance and social security financing acts come here from a government bill. The special acts of December 2024 and December 2025, which allowed taxes to keep being collected when no finance act had been passed in time, are counted among them: the Institutional Act on Finance Laws gives them the status of finance acts (article 1), although the National Assembly and the Senate class them as ordinary laws. Institutional acts follow their own rules (art. 46): failing agreement between the two Houses, the National Assembly may pass them on a final reading only by an absolute majority of its members, and those relating to the Senate must be passed in identical terms by the two Houses. Laws authorising a treaty, all from a government bill, are not included in any share: the table below only gives their number.

<details class="repli"><summary>The wording of article 46</summary>

Article 46: "{{< ado-val "cit_art46c" >}}" And: "{{< ado-val "cit_art46d" >}}"

</details>

{{< ado-tableau "natures" "All kinds except treaties, by legislature" >}}

Lastly, {{< ado-val "HLn" >}} laws promulgated in {{< ado-val "HLmois" >}}, after the dissolution of the Assembly and before the 17th legislature, belong to no legislature: they have their own row in the first table, that of the figure's values, and all of them originated as private members' bills.

<details class="repli"><summary>What was checked, and how</summary>

Each law promulgated since June 2012 is matched, by its number in the Journal officiel, between the National Assembly's open data and the Senate's Dosleg database. Every law that appears in both sources is given the same origin by each. Some laws of the 14th and 15th legislatures are missing from the Assembly's data files, because their legislative files were opened under the previous legislature: their origin rests on the Senate alone, hence the "at least" bound in the table and the triangle in the figure.

Two checks are added. Session by session, from 2017-2018 to 2025-2026, the laws promulgated excluding treaties are, one by one, those counted by the barometer of the application of laws, published by the National Assembly from data of the DILA (Direction de l'information légale et administrative, publisher of the Journal officiel), and the treaties set aside are its conventions; coming from the same producer as the Assembly's data, this check confirms the scope, not the origin. And the Senate writes, for 2024-2025: «&nbsp;<span lang="fr">{{< ado-val "cit_senat_origine" >}}</span>&nbsp;» [our translation: "{{< ado-val "cit_senat_origine_tr" >}}"]; the law-by-law count gives {{< ado-val "s2425_P" >}} laws of parliamentary origin out of {{< ado-val "s2425_N" >}}. For 2023-2024, it gives {{< ado-val "s2324_P" >}} out of {{< ado-val "s2324_N" >}}, or {{< ado-val "s2324_pct" >}}%, which the table rounds to {{< ado-val "s2324_arr" >}}%; the Senate, quoted above, rounds it down to the nearest whole number. The Senate counts laws adopted, while this count covers laws promulgated: the two counts coincide for 2024-2025. For the 2025-2026 session, which closed on 30 September 2026, the Senate's report on the application of laws, which gives the Senate's count, has not yet been published: the origin of each of the {{< ado-val "s2526_N" >}}&nbsp;laws rests on the Assembly's data and the Senate's Dosleg database, which agree. Within the same scope, the share of laws arising from a private member's bill goes from {{< ado-val "s2425_arr" >}}% ({{< ado-val "s2425_P" >}} out of {{< ado-val "s2425_N" >}}) in 2024-2025 to {{< ado-val "s2526_arr" >}}% ({{< ado-val "s2526_P" >}} out of {{< ado-val "s2526_N" >}}) in 2025-2026: {{< ado-val "s_moinsP" >}} fewer laws arising from a private member's bill, {{< ado-val "s_plusG" >}} more arising from a government bill. A change from one session to the next does not make a trend: the table shows neither a lasting reversal nor a decline in the power of members of Parliament. Its scope (all kinds, excluding treaties, by date of promulgation) is not that of the figure by legislature: its rows are not to be added to that figure's, nor set against them.

{{< ado-tableau "sessions" "By session (1 October to 30 September, by date of promulgation), laws of all kinds except treaties" >}}

</details>

## How many private members' bills are debated in plenary? {#propositions-en-seance}

<div class="paire">
<div>

Few. In each of the three completed legislatures, about {{< ado-val "Zdix" >}} in ten ordinary private members' bills tabled first in the National Assembly had not been debated in plenary by the end of the legislature, according to the Assembly's data: {{< ado-val "Z14" >}} out of {{< ado-val "NZ14" >}} during the 14th ({{< ado-val "Zpct14" >}}%), {{< ado-val "Z15" >}} out of {{< ado-val "NZ15" >}} during the 15th ({{< ado-val "Zpct15" >}}%), {{< ado-val "Z16" >}} out of {{< ado-val "NZ16" >}} during the 16th ({{< ado-val "Zpct16" >}}%). The ongoing 17th is not counted.

</div>
<div>

Not being debated in plenary amounts neither to rejection nor to a ban, and the content of such a bill has not necessarily disappeared: it may be taken up in another text, or in an amendment. Nor can these fractions be compared from one legislature to the next as rates: the 16th, cut short by the dissolution, left texts less than half as much time to be considered (median time from tabling to the end of the legislature, calculated over all private members' bills tabled in the Assembly: {{< ado-val "med16" >}} days, compared with {{< ado-val "med14" >}} during the 14th).

</div>
</div>

<details class="repli"><summary>Sensitivity test: removing the net difference between the bills in the Assembly's data and those in its bulletins</summary>

These figures count the bills tabled as recorded in the Assembly's open data. Its statistical bulletins count slightly fewer private members' bills (by {{< ado-val "exces14" >}}, {{< ado-val "exces15" >}} and {{< ado-val "exces16" >}}, depending on the legislature), with no list that would identify the texts concerned. Removing this whole excess both from the total and from the bills not debated leaves {{< ado-val "Zw14" >}} out of {{< ado-val "Nw14" >}}, {{< ado-val "Zw15" >}} out of {{< ado-val "Nw15" >}} and {{< ado-val "Zw16" >}} out of {{< ado-val "Nw16" >}}: still about {{< ado-val "Zdix" >}} in ten. The difference removed is a net one: texts counted on one side only, in either direction, may offset each other, so the balance may hide text-by-text differences that, with no list, cannot be checked.

{{< ado-tableau "e1" "The values in a table, with the sensitivity test removing the net difference" >}}

</details>

**How do the two findings fit together?** They do not contradict each other, because they do not start from the same texts. The first starts from the laws promulgated, assigned to the legislature of their promulgation, including those arising from private members' bills tabled in the Senate; the second from the private members' bills tabled in the Assembly, assigned to the legislature of their tabling. A small share of private members' bills, once passed, can supply most of the laws promulgated, because private members' bills far outnumber government bills: according to the Assembly's bulletins, {{< ado-val "bul14" >}} private members' bills were tabled there first during the 14th legislature, compared with {{< ado-val "pjl14" >}} government bills; among the texts tabled first in the Assembly, the ratio exceeds five to one in each of the three completed legislatures.

| What these measures establish | What they do not establish |
|---|---|
| Who tabled each promulgated law, at the initial tabling | Who wanted or drafted the text, or what amendments made of it |
| That most private members' bills tabled in the Assembly were not debated in plenary before their legislature ended | Why: none of the data read links this fate to an agenda decision, or to the financial admissibility rule of article 40 |
| The number of uses of article 49.3 and the bills concerned | The content of the resulting laws, or what a vote would have produced |

## Who decides what reaches the floor? {#ordre-du-jour}

<div class="paire">
<div>

Each House, first: under article 48, "{{< ado-val "cit_art48a" >}}" The same article reserves two sitting weeks out of four for the Government, for the texts and debates it asks to have placed on the agenda, in the order it sets. The article also gives the Government priority, at its request, for certain texts, including the State and social security budget bills. And it guarantees one sitting day a month to opposition and minority groups.

The agenda is therefore shared, and priority on the agenda does not guarantee that a text will be passed.

</div>
<div>

Another rule limits what members of Parliament can propose: their bills and amendments are not admissible where their enactment would reduce public revenue, or create or increase public expenditure (art. 40). According to the National Assembly, article 40 does not allow new or increased expenditure to be offset, but allows a loss of revenue to be offset by another source of revenue (the "gage"). When a private member's bill is tabled, however, the Assembly's Bureau (its governing body) accepts that expenditure be offset; article 40 can then be raised against the text at any point in the debate. The data on this page do not say which of these filters set aside a given bill: they contain neither the decisions to place bills on the agenda nor the rulings of inadmissibility.

</div>
</div>

<details class="repli"><summary>The wording of articles 48 and 40</summary>

Article 48, paragraph 2: "{{< ado-val "cit_art48" >}}" Paragraph 3: "{{< ado-val "cit_art48c" >}}" Paragraph 5: "{{< ado-val "cit_art48e" >}}"

Article 40: "{{< ado-val "cit_art40" >}}"

According to the National Assembly's summary sheet no. 52 (September 2023), on "public revenue" ("ressources publiques", in the plural in the French text): «&nbsp;{{< ado-val "cit_fiche52" >}}&nbsp;» [our translation: "{{< ado-val "cit_fiche52_tr" >}}"] On "public expenditure", in the singular ("une charge publique" in the French text): «&nbsp;{{< ado-val "cit_fiche52b" >}}&nbsp;» [our translation: "{{< ado-val "cit_fiche52b_tr" >}}"]. On the tabling of private members' bills, it adds: «&nbsp;{{< ado-val "cit_fiche52c" >}}&nbsp;» [our translation: "{{< ado-val "cit_fiche52c_tr" >}}"] According to the same sheet, the Government or any deputy can then raise article 40 at any time (article 89 of the Assembly's Rules of Procedure).

</details>

## Who has the final say between the two Houses? {#voie-ordinaire}

The principle is agreement (Constitution, art. 45): "{{< ado-val "cit_art45a" >}}" When agreement is not reached, article 45 sets out a sequence in which each step belongs to a particular actor.

1. A joint committee, with equal numbers of deputies and senators, may be convened to propose a text on the provisions still under debate. It may be convened after two readings in each House, or after a single one if the Government has applied the accelerated procedure without the Conferences of Presidents of the two Houses being jointly opposed. Convening it falls to the Prime Minister or, for a private member's bill, to the Presidents of the two Houses acting jointly.
2. The committee's text goes through the Government: it is the Government that may submit it to both Houses, and no amendment to it is admissible without the Government's consent.
3. If that route fails, only the Government can give the National Assembly the final say: if the committee does not agree on a common text, or if that text is not passed, the Government may, after a further reading in each House, ask the National Assembly to reach a final decision. This holds for a private member's bill too. The Government can open this procedure; it cannot guarantee that the Assembly will pass the text. It cannot open it for every text: an amendment to the Constitution must "{{< ado-val "cit_art89" >}}" (art. 89), and article 46 states: "{{< ado-val "cit_art46d" >}}"

Lastly, the Government has a floor tool, the single vote (art. 44): at its request, the House proceeds to a single vote on all or part of the text, on the sole basis of the amendments the Government has proposed or accepted. The House still votes, but on the text as the Government accepts it.

<details class="repli"><summary>The wording of articles 45 and 44</summary>

Article 45, paragraph 2: "{{< ado-val "cit_art45d" >}}" Paragraph 3: "{{< ado-val "cit_art45e" >}}" Paragraph 4: "{{< ado-val "cit_art45f" >}}"

Article 44, paragraph 3: "{{< ado-val "cit_art44c" >}}"

</details>

## What does article 49, paragraph 3 change? {#article-49-3}

It allows the Prime Minister, after deliberation by the Council of Ministers, to make the passing of a bill an issue of a vote of confidence before the National Assembly: the bill is then considered passed at the stage its consideration has reached, without the deputies voting on it, unless a motion of no confidence, tabled within the following twenty-four hours, is carried. The paragraph covers Finance Bills and Social Security Financing Bills; beyond those texts, the Prime Minister may use the procedure for only one other government or private member's bill per session. Each use applies to the current stage: the bill is finally passed only if that stage is the last one (final reading, or a joint committee text already passed by the Senate); otherwise, consideration goes on. The same bill may be subject to several uses, including during the same reading; each is counted once.

The motion of no confidence targets the Government, and paragraph 2 of the article allows it to be carried only by a majority of the members of the Assembly, counting solely the votes cast in favour. If it is carried, the bill is not considered passed at that stage, and the Prime Minister must tender the resignation of the Government to the President of the Republic (art. 50).

<details class="repli"><summary>The wording of articles 49 and 50</summary>

Article 49, paragraph 3: "{{< ado-val "cit_art49a" >}}" And: "{{< ado-val "cit_art49b" >}}" Paragraph 2: "{{< ado-val "cit_art49c" >}}"

Article 50: "{{< ado-val "cit_art50" >}}"

</details>

{{< figure-svg fichier="adopter-493-en" alt="Horizontal bars by legislature: uses of article 49.3 on a Finance Bill or Social Security Financing Bill, and on another bill, with, under each bar, the number of distinct bills and the motions of no confidence carried. Those of the 14th and 15th concern other bills; those of the 16th mostly, and those of the ongoing 17th entirely, concern Finance Bills or Social Security Financing Bills. The values are in the table below the figure." >}}Uses of article 49, paragraph 3, each counted once, according to the categories of that paragraph: the public finance programming bill counts as an "other bill". This count covers all bills, finance bills included.{{< /figure-svg >}}

{{< fig-actions id="493" >}}

{{< ado-tableau "engagements" "The figure's values in a table" >}}

During the 14th legislature, article 49, paragraph 3, was used {{< ado-val "E14" >}} times, on {{< ado-val "Etextes14" >}} bills that were neither Finance Bills nor Social Security Financing Bills; during the 15th, {{< ado-val "Efois15" >}}; during the 16th, {{< ado-val "E16" >}} times on {{< ado-val "Etextes16" >}} bills, {{< ado-val "Efin16" >}} of these uses on Finance Bills or Social Security Financing Bills and {{< ado-val "Eautre16" >}} on the public finance programming bill; during the ongoing 17th, as at {{< ado-val "releve" >}}, {{< ado-val "E17" >}} times on {{< ado-val "Etextes17" >}} bills, all of them Finance Bills or Social Security Financing Bills. The National Assembly's summary sheet on this procedure gives the same totals up to the 16th: «&nbsp;{{< ado-val "cit_fiche64" >}}&nbsp;» [our translation: "{{< ado-val "cit_fiche64_tr" >}}"]

Counting laws rather than uses changes the picture. During the 16th legislature, {{< ado-val "Lfineng16" >}} of the {{< ado-val "Lfin16" >}} finance or social security financing acts promulgated were subject to at least one use, at one stage or more of their consideration; the others to none. During the ongoing 17th, it is {{< ado-val "Lfineng17" >}} out of {{< ado-val "Lfin17" >}} as at {{< ado-val "releve" >}}. These numbers describe the procedure followed, not the content of the bills or what a vote would have produced, and they do not explain why use differs from one legislature to another.

No motion of no confidence was carried following these uses, from the 14th to the 16th legislature. On {{< ado-val "censure_date" >}}, article 49, paragraph 3, was used on the {{< ado-val "censure_etape" >}} of {{< ado-val "censure_texte" >}}; according to the same sheet, «&nbsp;{{< ado-val "cit_censure" >}}&nbsp;» [our translation: "{{< ado-val "cit_censure_tr" >}}"]. The bill was not considered passed at that stage, and the Prime Minister had to tender the resignation of the Government.

**The budget for {{< ado-val "bud_annee" >}}, under consideration: {{< ado-val "bud_n_eng" >}} uses of article 49.3 for two bills.** The National Assembly rejected at first reading {{< ado-val "bud_rejets" >}}; after the joint committee failed on each, the Prime Minister made the bills an issue of confidence at the further reading {{< ado-val "bud_eng" >}}. {{< ado-val "censure_attente" >}} The sequence illustrates three rules set out on this page: a priority on the agenda does not guarantee passage; a use applies to one stage, and consideration continues; the same bill may receive several uses during the same reading.

**The two other situations.** If Parliament has not reached a decision within the time limit set by the Constitution, the provisions of the State budget bill or of the social security budget bill may be brought into force (art. 47) or implemented (art. 47-1) by ordinance. These ordinances do not amount to a statute passed by vote: they apply the provisions of a bill. A referendum, by contrast, passes a law without Parliament voting on its text: where the outcome is favourable to the bill, the President of the Republic promulgates the resulting statute (art. 11). When it is held on the Government's recommendation, article 11 provides for no vote by Parliament: the Government makes a statement before each House, followed by a debate. The page [Can the French president call a referendum?](/en/can-the-french-president-call-a-referendum/) counts the referendums held.

<details class="repli"><summary>The wording of articles 47, 47-1 and 11</summary>

Article 47: "{{< ado-val "cit_art47c" >}}" Article 47-1: "{{< ado-val "cit_art471c" >}}"

Article 11: "{{< ado-val "cit_art11a" >}}" And: "{{< ado-val "cit_art11b" >}}"

</details>

<details class="repli"><summary>What was checked, and how</summary>

The uses are read in the National Assembly's legislative files, and counted through two different channels from the same producer, which give the same dates. They are compared, session by session, with the Assembly's statistical bulletins: same numbers of uses and of motions. A single date differs, by one day, for a use in November 2022; the official record of the sitting confirms the date in the data. For a few motions, the data do not contain the vote; the bulletins give the results of these votes, all below the required majority. The finance acts concerned are found through the Assembly's legislative-file identifier, common to both data files; the script that produces this page checks that each use classed as being on a Finance Bill or Social Security Financing Bill bears on an act of that kind, and that no other use does.

</details>

{{< confrontation-recherche verifie="2026-12-12" publie="oui" resume="how much weight the origin of a law carries" >}}
**What we observe.** The formal origin, at tabling, of each law promulgated since 2012; what became of the private members' bills tabled in the Assembly; the uses of article 49.3. Not measured: who wrote the texts, and how much weight they carry.

**What other studies add.** The rise continues a longer series. According to the Senate's annual counts, which also include finance acts and institutional acts, but not international conventions, the share of laws arising from a private member's bill stayed between 7 and 25% from one legislature to the next from 1959 to 2007, except from 1997 to 2002 (35%); it exceeded a third after the 2008 revision, which shared the agenda between the Government and the Houses, and has exceeded half since 2022 (counts grouped here by legislature, to the nearest year, and recomputed from each row's counts: the Senate's table prints a total of "435" laws instead of 45 for 2008-2009, and a share of government bills of "33%" when they number 11 out of 56 for 2024-2025).

**What weakens this reading.** A law's origin neither measures its weight nor identifies its author. In 2014-2015 and 2015-2016, private members' bills made up 29% and 54% of the laws passed, respectively, but under 11% and then 17.4% of the articles and 5 to 10% of the volume of the texts, according to two members of the Assembly's staff (Schenberg and Thiers, 2017). In 2021-2022, the accelerated procedure, which only the Government can trigger, was used on 22 of the 30 Assembly private members' bills considered by the Senate (computed from the Senate annual report): the Government sped up the consideration of these 22 bills, which says nothing about who wrote them. Nor is the rise the effect of the lack of a majority alone: from 1988 to 1992, under minority governments but before the agenda was shared, the share stayed at 14% (Senate counts). And if all recent uses of article 49.3 concern finance bills, the 2008 rule, which limits the procedure to one other text per session while it remains unlimited for budgets, does not suffice to explain it: according to de Saint-Sernin, it brought neither a significant fall in its use nor a "refocusing on finance or social security financing bills" (our translation), and only in 2022 was it used again on budget bills; from 1988 to 1991, Prime Minister Michel Rocard had used it most often on non-financial bills, 16 times out of 28 (after de Saint-Sernin, 2023).

**What remains open.** None of the studies consulted quantifies the share of the laws passed that were drafted in a ministry; no measure of the content of the laws of the 16th and 17th legislatures was read; the sources read do not separate the effect of the 2008 rules, that of the relative majority and that of the dwindling number of government bills tabled.

**References read**

- Sénat, Direction de la Séance, *Rapport statistique annuel*, "Comparaisons statistiques pluriannuelles", table E, "Origine des lois promulguées depuis 1959", 2024-2025 session.
- Schenberg, R. and Thiers, É., "Le temps législatif à l'Assemblée nationale. Regard sur la révision constitutionnelle de 2008 et ses effets", *Débats du LIEPP*, no.&nbsp;3, Sciences Po, 2017.
- Sénat, Direction de la Séance, *La séance plénière et l'activité du Sénat (1er octobre 2021 - 30 septembre 2022)*, volume&nbsp;I, 2023.
- de Saint-Sernin, J., "‘49.3 budgétaire’ et ‘49.3 social’", 11th French Congress of Constitutional Law, Toulon, 2023.
{{< /confrontation-recherche >}}

## How to judge a promise that requires a law? {#trois-questions}

Three questions situate a promise to pass a law, without assuming anything about its content.

1. **Who will table the text?** The Government or a member of Parliament. A bill or an amendment from a member of Parliament cannot create or increase public expenditure, and a loss of revenue must be offset by another source of revenue (art. 40, as read by the National Assembly). When a private member's bill is tabled, the National Assembly nevertheless accepts that expenditure be offset, article 40 remaining applicable afterwards. Article 40 does not cover the Government's texts.
2. **Who will put it on the agenda?** The Government in its priority weeks, a House in its own, an opposition or minority group on its monthly day (art. 48).
3. **Who will have the final say?** The two Houses must agree on the same text. Under the conditions of article 45, the Government may nevertheless ask the National Assembly to reach a final decision, except, notably, for an amendment to the Constitution or an institutional act relating to the Senate. If a referral is made before promulgation, the Constitutional Council may still strike down all or part of the text (art. 61).

A law passed is not yet a law applied: the page [Does a law apply as soon as it is passed?](/en/does-a-law-apply-as-soon-as-it-is-passed/) takes it from there. And the page [What can the French president decide alone?](/en/what-can-the-french-president-decide-alone/) deals with what he decides without going through a law.

## What this page does not say {#limites}

It does not measure the Government's influence on private members' bills, or Parliament's on government bills: the origin of a law is not its content, and amendments are not counted. It does not link the number of uses of article 49.3 to the composition of the Assembly: a coincidence in time does not establish a link. It does not say what becomes of the bills that are not debated, or why they did not reach the floor. The counts of bills tabled differ from those of the Assembly's bulletins, with no possible text-by-text reconciliation: the finding on the private members' bills not debated in plenary holds even after removing the net difference between the two counts. It counts neither budget ordinances nor laws passed by referendum.

{{< appel-livre slug="un-president-peut-il-tenir-ses-promesses" sur="What has to be passed" avis="non" >}}
This page shows who tables laws, who brings them to the floor, who has the final say and what article 49.3 allows. The book follows nine written, dated and signed promises along the chain that runs from the decision to its outcome: what a president decides within his own chain of power, what he has to get voted, what he has to negotiate, and what will never depend on him. It gives no voting advice. The book exists in French only.
{{< /appel-livre >}}

## Frequently asked questions {#questions-frequentes}

{{< faq-visible >}}

## Sources {#sources}

<div class="paire">
<div>

**National Assembly**, open data on the legislative files of the 14th to 17th legislatures (version of {{< ado-val "releve" >}}); annual statistical bulletins; summary sheets no. 64 "La mise en cause de la responsabilité du Gouvernement" and no. 52 on the financial admissibility of parliamentary initiatives (in French).

</div>
<div>

**Senate**, Dosleg database (version of {{< ado-val "releve" >}}); information report no. 802 (2025-2026) on the application of laws, p. 44 (in French).

**Journal officiel**, DILA data; **Constitution**, arts. 11, 24, 39, 40, 44, 45, 46, 47, 47-1, 48, 49, 50, 61 and 89, read on Légifrance (API) in French and quoted in the English translation published by the Constitutional Council.

</div>
</div>

The figures, quotations, checks and charts are produced by a single script. It reads the origin of laws, the private members' bills and the uses of article 49.3 in the data of the National Assembly, the Senate and the Journal officiel, and finds each quotation word for word in its archived document. The bills counted by the Assembly's statistical bulletins, mostly published as images, are transcribed by hand (one bulletin, being machine-readable, was read by text extraction, then checked) and are used for the sensitivity test removing the net difference and for the ratio of private members' bills to government bills; the bulletins' uses of article 49.3, read in their text, serve as a cross-check. The script stops if a value no longer meets the conditions on which the main sentences rest. **Download the data** (CC BY 4.0 licence): [CSV](/promesses_adopter.csv), long format; [JSON](/promesses_adopter.json), with definitions and the record of the checks (field names and some labels in French). This dataset is also archived on Zenodo, with the six others of the same series and their methods note, under a permanent identifier for citation: [doi:10.5281/zenodo.23212664](https://doi.org/10.5281/zenodo.23212664), shared by all versions, which leads to the most recent, that of 12 October 2026; the corrections made since are not yet included.

{{< reutiliser figures="figures_adopter" jeu="promesses_adopter" sources="National Assembly, Senate (Dosleg), Journal officiel, Légifrance" donnees="The origin of the laws promulgated, by legislature, by kind and by session; the private members' bills tabled in the National Assembly and not debated in the chamber; and the uses of article 49, paragraph 3. The same content exists as CSV, in long format, readable in a spreadsheet." >}}
In the scope studied ({{< ado-val "champ" >}}), the share of the laws promulgated in France that arose from a private member's bill is {{< ado-val "Ppct14" >}}% during the 14th legislature, {{< ado-val "Ppct15" >}}% during the 15th (at least {{< ado-val "Pminpct15" >}}% if only parliamentary origins confirmed by both National Assembly and Senate data are counted), {{< ado-val "Ppct16" >}}% during the 16th and {{< ado-val "Ppct17" >}}% during the ongoing 17th; counting all kinds except treaties, the 15th falls below half ({{< ado-val "Ptotpct15" >}}%). About {{< ado-val "Zdix" >}} in ten ordinary private members' bills tabled first in the National Assembly were not debated in plenary before their legislature ended, according to the Assembly's data, from the 14th to the 16th, even after removing the net difference between these data and the Assembly's statistical bulletins. Article 49, paragraph 3, was used {{< ado-val "E16" >}} times during the 16th legislature, {{< ado-val "Efin16" >}} of them on Finance Bills or Social Security Financing Bills.
{{< /reutiliser >}}
