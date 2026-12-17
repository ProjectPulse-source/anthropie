---
title: "What can the French president decide alone?"
url: /en/what-can-the-french-president-decide-alone/
description: "What the French Constitution allows the president to do without countersignature, under what conditions, and who else steps in: the {pv.n_renvois} provisions referred to in article 19, read act by act, each element backed by an exact quotation. Open data."
chapo: "The president appoints the Prime Minister. Can he dismiss him? In law, no: the 1958 Constitution provides that he terminates the Prime Minister's appointment only when the latter tenders the resignation of the Government. As a general rule, an instrument of the president also bears the signature of the Prime Minister and, where required, of the ministers concerned: this is countersignature. Article 19 exempts from it the instruments provided for under {pv.n_renvois} provisions. Of the {pv.n_actes} acts this page distinguishes within these provisions, {pv.n_encadres_acte} bring in someone else, before or after the president, in the very text of their provision; only {pv.n_seuls_acte} do not: {pv.seuls_acte_liste}. His most visible powers (the armed forces, pardon, treaties, appointments to civil and military posts) are not in the list of article 19: they are countersigned."
date: 2026-10-06
lastmod: 2026-12-13
journal:  # révisions qui changent la lecture de la page (partials/page-date-visible.html affiche la plus récente)
  - {date: 2026-12-13, texte: "Second review: texts reread on Légifrance on 12 December 2026; the answer on the first screen (the acts that bring in no one else in their provision); what the Constitution requires of a Government without a majority, with the resolutions of no confidence by legislature since 2012; promulgation is countersigned; a confrontation with the research literature; clarifications after a review of the sources. The same day, after publication: a quotation from Pierre Avril restored to his own thesis (the words quoted described the reading he rejects); the question on the Prime Minister's departure, without any majority condition; the article 13 procedure for appointments to the Constitutional Council, according to the appointing authority."}
  - {date: 2026-11-29, texte: "Method: the cell-by-cell reading is made by a language model under the author's responsibility, not by an “editorial team”; with no review by a lawyer, the classification remains exploratory; what the counter-analyses led to complete is stated (limits in articles 54, 56 and 61, criterion of the count by act)."}
  - {date: 2026-11-18, texte: "Corrections after a review of the sources: the page cites three decisions of the Conseil d'État, not two; it adds that a declaration of war is authorised by Parliament (Article 35); the binding opinion of the High Council of the Judiciary binds the President; the Article 19 chart carries the date it was read."}
# English version of tab 1 of the "Presidential promises" dossier (FR: content/pouvoirs-du-president-de-la-republique/_index.md).
# Values come from the affichage_en block of data/pouvoirs_president_donnees.json and texts from
# data/pouvoirs_president_en.yaml (scripts/update_pouvoirs_president.py, guard G2-EN). The Constitution is quoted in the
# English translation published by the Conseil constitutionnel, checked word for word.
donnees: [pouvoirs_president_donnees]
textes_lus: pouvoirs_president  # dates de lecture sur Légifrance (lu_le) affichées sous le chapô : partials/page-date-visible.html
og_title: "What can the French president decide alone? The text, quotation by quotation — S. Lalut"
og_image: "images/og-pouvoirs-president-en.jpg"
og_image_alt: "Share card: “Deciding alone: what the text says” — a table of twelve rows, one per act this page distinguishes within the eight provisions referred to in article 19 of the French Constitution, which exempts these acts from countersignature, and four columns: required before the act, another actor afterwards, power of the same kind held by others, other written limit; filled cell when the article states the element, quoted word for word."
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html)
  jeu: "pouvoirs_president_donnees"
  nom: "Acts of the French president exempt from countersignature: an inventory of article 19, act by act, in quotations"
  description: "For each of the acts this page distinguishes within the eight provisions that article 19 of the French Constitution exempts from countersignature (art. 8 para. 1, 11, 12, 16, 18, 54, 56, 61): the act, what the text requires before it (recommendation, consultation or act of another actor), the other actor called on to intervene afterwards, the other authorities holding a power of the same kind and the other written limit, each backed by an exact quotation of the article, checked against the text in force read on Légifrance and against the English translation published by the Conseil constitutionnel, with its timing, its optional character and the reason for its classification (in French); and the articles that allocate legislative and regulatory power (arts. 13, 19, 21, 34, 37, 38, 47, 49)."
  couverture_temporelle: "2026"
  couverture_spatiale: "France"
  variables:
    - {nom: "Attribute of the act (act, condition, other actor, sharing, limit)", unite: "present or absent in the text of the article"}
    - {nom: "Exact quotation of the article", unite: "text (French; English in the published translation)"}
    - {nom: "Timing, optional character and reason for the classification", unite: "text (French)"}
  sources:
    - "https://www.legifrance.gouv.fr/loda/id/JORFTEXT000000571356/"
    - "https://www.conseil-constitutionnel.fr/en/constitution-of-4-october-1958"
  mots: ["French president", "countersignature", "article 19", "French Constitution", "presidential powers", "statute law", "political promises"]
  fichiers: ["pouvoirs_president_donnees.csv", "pouvoirs_president_donnees.json"]
  doi: "10.5281/zenodo.23212664"
  apropos: "electoral promises and French political institutions"
faq:
  - question: "What can the French president decide alone?"
    answer: "The Constitution does not speak of deciding alone. Article 19 exempts from countersignature (that of the Prime Minister and, where required, of the ministers concerned) the instruments provided for under {pv.n_renvois} provisions: appointing the Prime Minister and terminating his appointment, submitting a text to a referendum, dissolving the National Assembly, exercising emergency powers, addressing Parliament, referring a treaty to the Constitutional Council, referring a statute to it, appointing to the Constitutional Council. Of the {pv.n_actes} acts they contain as this page divides them, {pv.n_encadres_acte} bring in, in their own article, another actor before or after the president, for instance through a recommendation for the referendum, through a consultation and then an election for dissolution. Stepping in does not always mean blocking. The president's other instruments are countersigned."
  - question: "Can the French president dismiss the Prime Minister?"
    answer: "Not in law. Article 8 describes a single route: the president terminates the Prime Minister's appointment \"when the latter tenders the resignation of the Government\" (English translation published by the Conseil constitutionnel). The president may ask the Prime Minister to leave, but such a request does not end the appointment: the Prime Minister must still tender the Government's resignation. Article 50 describes the case in which this resignation becomes compulsory: when the National Assembly passes a resolution of no-confidence or fails to endorse the Government programme or a general policy statement. This obligation arises from a vote of the Assembly; the text does not give the president the power to trigger it."
  - question: "Who sets taxes in France: the president, the Government or Parliament?"
    answer: "Article 34 reserves to statute law \"the base, rates and methods of collection of all types of taxes\" (English translation published by the Conseil constitutionnel). A tax promise is therefore a matter for statute law, but not always for a vote on the text: on a finance bill, the Prime Minister may, after deliberation by the Council of Ministers, make its passing an issue of a vote of confidence, and the bill is considered passed unless a resolution of no-confidence is carried (article 49, paragraph 3). And if Parliament fails to reach a decision within the time limit set by article 47, the provisions of the bill may be brought into force by ordinance. Finally, if the finance act is not promulgated before the start of the year, it is again a statute passed by Parliament, the special act, that authorises the levying of taxes: this happened in December 2024 and December 2025. In none of these cases is the president's signature enough."
  - question: "Can the Government appointed by the French president stay in office without a majority in the Assembly?"
    answer: "Yes, as long as no absolute majority votes to censure it and it is not rejected by the Assembly after making its programme or a general policy statement an issue of confidence: a resolution of no-confidence is carried only by a majority of the members of the National Assembly (article 49). During the 16th legislature (2022-2024), none of the {pv.cens16_n} resolutions put to the vote was carried. During the 17th, as at {pv.cens_releve}, one resolution was carried, on {pv.cens17_adopt_date}, and a general policy statement was rejected, on {pv.dpg_ko_date}: each time, article 50 required the Prime Minister to tender the resignation of the Government."
ressource:  # index /en/resources/ (layouts/ressources/list.html)
  accueil: 3  # ordre sur l'accueil (maquette du 04/11/2026, arbitrage PRO-20261104-181823)
  type: ["juridique-institutionnel"]  # protocole de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/pouvoirs-du-president-de-la-republique.md"  # fiche de conception (règle 12 du site)
  refonte: "2026-12-13"
  bloc: "promesses"
  livres: ["un-president-peut-il-tenir-ses-promesses"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 10
  nature: "The text of the French Constitution, quotation by quotation; open data"
onglet:  # bar of its block (partials/barre-bloc.html, set by the template)
  long: "What can the French president decide alone?"
  court: "Decide"
  role: "signatures and conditions"
---

<div class="carte-point carte-point--lecture">

<p class="carte-point__titre">When another actor steps in, can it block the president's act?</p>

This page's count reads the letter of each provision, not practice. **Stepping in does not always mean blocking**: before dissolving, the president must consult the Prime Minister and the Presidents of the two Houses, without having to obtain their agreement. Conversely, he cannot put a bill to a referendum without a recommendation from the Government or from both Houses, and the parliamentary committees may oppose his appointments of members of the Constitutional Council. What he does with his powers depends, finally, on the majority in the National Assembly, which the text does not give him.

<div class="carte-point__acces">

Direct access: [the acts without countersignature](#sans-contreseing) · [the countersigned powers](#pouvoirs-contresignes) · [the role of the majority](#politique-de-la-nation) · [assessing a promise](#avant-d-evaluer)

</div>

</div>

{{< reutiliser-ancre >}}

"{{< pv-val "cit8a" >}} {{< pv-val "cit8b" >}}" (article 8). The appointment rests on the president's signature alone; the end of the appointment requires an act of the Prime Minister, the resignation he tenders.

To set what the text says against the image of a president who decides alone, the page starts from the list the Constitution draws up of the instruments the president signs **without countersignature**, that is, without the signature of the Prime Minister or of a minister next to his own. It reads them one by one, and records an element only if it is written, word for word, in the article that provides for the act. The Constitution is quoted in the English translation published by the Conseil constitutionnel (the Constitutional Council), each quotation being checked word for word against it; the French text, read on Légifrance, remains the reference.

*Status: a documentary reading of the French Constitution, without legal certification. Each quotation is checked word for word; its classification is a reading, justified cell by cell in the dataset, in French (see [further down](#methode)).*

<div class="figure-lecture">
{{< figure-svg fichier="pouvoirs-article19-en" alt="Table of twelve rows grouped by article, one per act this page distinguishes within the eight provisions referred to in article 19, which exempts these acts from countersignature, and four columns: required before the act (recommendation, consultation or act of another actor), another actor afterwards, power of the same kind held by others, other written limit. Only three acts have neither an element required before the act nor another actor afterwards: appointing the Prime Minister, addressing Parliament by message and appointing the President of the Constitutional Council; the other nine bring in someone else. The filled cells are listed, quotation by quotation, in the section on method." >}}The table: one row per act, grouped by provision referred to in article 19; one column per element. Filled cell: the article itself states the element, quoted word for word; empty cell: that article does not contain it, which says nothing of other articles or of practice. Another actor afterwards: an institution, authority or electorate to which the article assigns a distinct intervention, after the president's act, including an optional one; mere practical arrangements for carrying out the act are not counted.{{< /figure-svg >}}
<div class="figure-lecture__texte">
<div class="resultat-phrase">

Within the {{< pv-val "n_renvois" >}} provisions whose acts article 19 of the Constitution exempts from countersignature, this page distinguishes {{< pv-val "n_actes" >}} acts: {{< pv-val "n_encadres_acte" >}} bring in someone else, before or after the president, in the very text of their article.

**This count reads the text of each article, not practice or the rest of the Constitution.**

Stepping in does not always mean blocking: before dissolving, the president must consult the Prime Minister and the Presidents of the two Houses, without having to obtain their agreement. That leaves {{< pv-val "n_seuls_acte" >}} acts: {{< pv-val "seuls_acte_liste" >}}. For these, the article provides for neither a recommendation, consultation or act of another actor beforehand, nor the intervention of another actor afterwards. These {{< pv-val "n_actes" >}} acts result from the way this page divides the provisions cited in article 19; their count measures neither the president's own powers nor his political autonomy.

</div>
</div>
</div>

{{< fig-actions id="article19" >}}

## What does "deciding alone" mean for a French president? {#decider-seul}

Article 19 sets the rule: "{{< pv-val "cit19" >}}" The exceptions are therefore the instruments no minister has to sign. In the text, this is what comes closest to "deciding alone", without being the same thing.

**Without countersignature does not mean without condition.** The text may require, before the act, a recommendation (for the referendum), a consultation (for dissolution) or an act of another actor (the resignation the Prime Minister tenders). It may bring in afterwards the voters, Parliament or the Constitutional Council, sometimes merely as a possibility: a statement before Congress, both Houses sitting together, may be followed by a debate, without a vote. It may also confer a power of the same kind on other authorities. Finally, the text may limit the act in time, in subject or in effect. These are the four columns of the table above; a single act may fill several.

<div class="paire">
<div>

**Three levels of reading.** The table and the counts read only the text of the article referred to in article 19. The entries below add what other articles, Institutional Acts (provided for by the Constitution to specify some of its rules) and three decisions of the Conseil d'État say. The section on the policy of the Nation then deals with practice. These last two levels change the scope of an act, never the content of a cell.

</div>
<div>

An example. To appoint the Prime Minister, article 8 brings in no one else. But the Government appointed falls under article 20: "{{< pv-val "cit20b" >}}". If the National Assembly censures it, the Prime Minister must tender the resignation of the Government (article 50).

</div>
</div>

## Which acts does the president sign without countersignature? {#sans-contreseing}

One entry per provision, {{< pv-val "n_renvois" >}} in all: the short answer first, then, when unfolded, the detail quotation by quotation (what the text requires before the act, who steps in afterwards, what the act produces, what other texts add). They are read in the light of article 5, which charges the president with ensuring due respect for the Constitution and ensuring, "{{< pv-val "cit5" >}}".

{{< pouvoirs-president vue="sans_contreseing" >}}

## Which powers are attributed to him personally although they are countersigned? {#pouvoirs-contresignes}

Commander-in-Chief, pardon, treaties, decrees deliberated upon in the Council of Ministers, appointments to civil and military posts: these are the most visible attributes of the office, and none appears in the list of article 19. When they give rise to an instrument of the president, that instrument is subject to the countersignature this article provides for. Some also bring in Parliament or another institution: some treaties may be ratified only by an Act of Parliament, and some appointments go through an opinion of the parliamentary committees or through the High Council of the Judiciary.

{{< pouvoirs-president vue="contresigne" >}}

## Who sets the rules citizens feel? {#qui-fixe-les-regles}

**Signing is not enough to govern.** A tax cut, a reform, a new rule: through which signatures other than his own must a president's promise go? The text sorts rules into two categories. **Statute law**, adopted by Parliament or by referendum (article 11), covers the matters of article 34, including taxation. **Regulation** covers the rest: "{{< pv-val "cit37" >}}" (article 37). The Prime Minister exercises the power to make regulations (article 21). The exception: decrees deliberated upon in the Council of Ministers, which the president signs (article 13) and which are countersigned (article 19). Finally, with Parliament's authorisation, the Government may take, by ordinance, measures that are normally the preserve of statute law (article 38).

{{< pouvoirs-president vue="regles" >}}

A tax promise is therefore a matter for statute law, but not always for a vote on the text. On a finance bill, the Prime Minister may, after deliberation by the Council of Ministers, which the president chairs (article 9), make its passing an issue of a vote of confidence (article 49, paragraph 3). In that event, "{{< pv-val "cit49" >}}" unless a resolution of no-confidence is carried. The same procedure applies to social security financing bills and, once per session, to one other text. And if Parliament fails to reach a decision within the time limit set by article 47, the provisions of the bill may be brought into force by ordinance. These procedures are set out on the page "[Who can get a law passed in France?](/en/who-can-get-a-law-passed-in-france/)" A promise implemented by decree also brings in signatures other than the president's: the Prime Minister's, or the countersignature if the decree is deliberated upon in the Council of Ministers.

## Who determines the policy of the Nation? {#politique-de-la-nation}

**Why, then, does the Élysée seem to decide everything?** The answer does not lie in the list of article 19; it starts from article 20: "{{< pv-val "cit20" >}}" It has at its disposal the civil service and the armed forces, and it answers to Parliament.

**More precisely, the Government answers to the National Assembly.** A resolution of no-confidence can be passed only by a majority of the members of the National Assembly (article 49); if it is, "{{< pv-val "cit50" >}}" (article 50). The Government therefore cannot remain in office against an absolute majority of deputies voting to censure it, nor when the Assembly fails to endorse its programme or a general policy statement (article 50). The Prime Minister may also tender his resignation without having been censured (article 8).

**When the Assembly's majority supports the president**, the Government he appointed conducts the policy on which the president was elected: this is a plausible explanation, not demonstrated here, of the image of a president who decides everything. That link belongs to political practice, which the text does not describe. When a Prime Minister leaves office at the president's request, which belongs to the same practice, the appointment ends, in law, only when the Prime Minister tenders the Government's resignation (article 8). The text makes that resignation compulsory only after a vote of the Assembly (article 50).

**When the Assembly's majority is opposed to the president**, that is, in cohabitation, the same text gives a different presidency: the Government, accountable to that majority, determines and conducts the policy of the Nation, and the president keeps the acts exempt from countersignature, with their conditions. Dissolution allows him to ask the voters again for a majority; they are the ones who grant it.

**Not being brought down is not the same as having a majority.** The text does not require the Government to have a majority that supports it: it falls if an absolute majority votes to censure it, or if, having made its programme or a general policy statement an issue of confidence, it is not endorsed by the National Assembly (articles 49 and 50). The register of votes of the National Assembly shows how this rule has played out. During the 14th and 15th legislatures (2012-2022), the strongest resolution of no-confidence gathered {{< pv-val "cens1415_max" >}}&nbsp;votes, where {{< pv-val "cens1415_max_req" >}} were required. During the 16th (2022-2024), {{< pv-val "cens16_n" >}}&nbsp;resolutions were put to the vote and none was carried, the strongest with {{< pv-val "cens16_max" >}}&nbsp;votes, where {{< pv-val "cens16_max_req" >}} were required ({{< pv-val "cens16_max_date" >}}). During the 17th, as at {{< pv-val "cens_releve" >}}, one resolution was carried on {{< pv-val "cens17_adopt_date" >}}, by {{< pv-val "cens17_adopt_voix" >}}&nbsp;votes, where {{< pv-val "cens17_adopt_req" >}} were required, and a general policy statement was rejected on {{< pv-val "dpg_ko_date" >}}, by {{< pv-val "dpg_ko_contre" >}}&nbsp;votes to {{< pv-val "dpg_ko_pour" >}}: each time, article 50 required the Prime Minister to tender the resignation of the Government. The other {{< pv-val "cens17_rejet" >}} resolutions stayed below the required majority, the strongest with {{< pv-val "cens17_max" >}}&nbsp;votes, where {{< pv-val "cens17_max_req" >}} were required ({{< pv-val "cens17_max_date" >}}).

| Legislature | Resolutions of no-confidence put to the vote | Carried | The strongest of the resolutions defeated | General policy statements put to the vote (art.&nbsp;49, para.&nbsp;1) |
|---|---|---|---|---|
| 14th (2012-2017) | {{< pv-val "cens14_n" >}} | {{< pv-val "cens14_adopt" >}} | {{< pv-val "cens14_max" >}}&nbsp;votes for {{< pv-val "cens14_max_req" >}} required ({{< pv-val "cens14_max_date" >}}) | {{< pv-val "conf14_ok" >}} endorsed, {{< pv-val "conf14_ko" >}} rejected |
| 15th (2017-2022) | {{< pv-val "cens15_n" >}} | {{< pv-val "cens15_adopt" >}} | {{< pv-val "cens15_max" >}}&nbsp;votes for {{< pv-val "cens15_max_req" >}} required ({{< pv-val "cens15_max_date" >}}) | {{< pv-val "conf15_ok" >}} endorsed, {{< pv-val "conf15_ko" >}} rejected |
| 16th (2022-2024) | {{< pv-val "cens16_n" >}} | {{< pv-val "cens16_adopt" >}} | {{< pv-val "cens16_max" >}}&nbsp;votes for {{< pv-val "cens16_max_req" >}} required ({{< pv-val "cens16_max_date" >}}) | none |
| 17th (since 2024, as at {{< pv-val "cens_releve" >}}) | {{< pv-val "cens17_n" >}} | {{< pv-val "cens17_adopt" >}} ({{< pv-val "cens17_adopt_voix" >}}&nbsp;votes for {{< pv-val "cens17_adopt_req" >}} required, {{< pv-val "cens17_adopt_date" >}}) | {{< pv-val "cens17_max" >}}&nbsp;votes for {{< pv-val "cens17_max_req" >}} required ({{< pv-val "cens17_max_date" >}}) | {{< pv-val "conf17_ko" >}} rejected ({{< pv-val "dpg_ko_date" >}}) |

*Source: National Assembly, registers of public votes (open data), read on {{< pv-val "cens_releve" >}}; for the end of the 14th legislature (December 2016 to February 2017), missing from the open-data file, the analyses of public votes published by the Assembly. A resolution of no-confidence is carried only by a majority of the members of the Assembly, counting only the votes in favour (art.&nbsp;49, para.&nbsp;2); a vote on a general policy statement is decided by a majority of the votes cast.*

These votes describe a Government's margin before the Assembly; they measure neither what the president decides nor the reasons for each vote. The law allocates the powers; the majority conditions their political exercise.

{{< confrontation-recherche verifie="2026-12-12" publie="oui" resume="what political science says about the majority" >}}
**What we observe.** The text of the Constitution: the president appoints the Prime Minister and cannot dismiss him; {{< pv-val "n_seuls_acte" >}} of the {{< pv-val "n_actes" >}}&nbsp;acts this page distinguishes bring in no one else in their provision. And the register of votes of the National Assembly, from 2012 to {{< pv-val "cens_releve" >}}. Not measured: what the president decides, depending on whether or not he has a majority.

**What other studies add.** Comparative political science classifies France among "premier-presidential" regimes, on a criterion this page checks in the text: the president appoints the Prime Minister but cannot dismiss him, and only the National Assembly can bring down the Government (Shugart, 2005; Elgie, 2009). For France, Robert Elgie finds "very clear" the difference between a president in cohabitation and a president who has appointed a Prime Minister backed by a loyal majority. Jean-Claude Colliard, deputy head and then head of the president's office from 1981 to 1988, described cohabitation as a move "from a permanent capacity to decide to a possible capacity to prevent" (1994, our translation); defence and foreign policy nonetheless remained essentially presidential (Carcassonne, 1997). Outside cohabitation, the resignation requested of the Prime Minister, "though not written in the texts, has been used by every president of the Fifth Republic", Colliard wrote in 1994 (our translation); in January 2024, Élisabeth Borne resigned at the president's request (Bendjaballah and Sauger, 2025).

**What weakens this reading.** The work that disputes that the majority explains everything. For Pierre Avril, General de Gaulle had imposed his practice "from the outset", and the 1962 amendment, which introduced the election of the president by universal suffrage, was "a consequence before being a cause" (1989, our translation). Presidential pre-eminence thus preceded the time when a stable majority, loyal to the president, held the National Assembly. How to classify the requested resignation divides lawyers: Marie-Anne Cohendet sees it as a violation of the Constitution (1999), while Pierre Avril counts presidential practice as a whole among the Constitution's "conventions" (1989, our translation). And what an Assembly without a majority does to the president remains disputed: Maurice Duverger saw a weakened president, Cindy Skach a president inclined to intervene more (as reported by Elgie). Since 2022, France has returned to minority governments; in 2024, the Government appointed after the parliamentary elections built its strategy on the expected goodwill of the Rassemblement national, before being censured (Bendjaballah and Sauger, 2023 and 2025).

**What remains open.** None of the studies reviewed measures the president's influence according to the majority configuration, nor covers 2025; none deals with the public image of a president who decides everything, at which this page's explanation is aimed.

**References read**

- Shugart, M.&nbsp;S., "Semi-Presidential Systems: Dual Executive and Mixed Authority Patterns", *French Politics*, 3(3), 2005, pp.&nbsp;323-351.
- Elgie, R., "Duverger, Semi-presidentialism and the Supposed French Archetype", *West European Politics*, 32(2), 2009, pp.&nbsp;248-267 (read in the author's manuscript, deposited in DORAS, Dublin City University's open repository).
- Colliard, J.-C., "Que peut le président&nbsp;?", *Pouvoirs*, no.&nbsp;68, 1994, pp.&nbsp;15-29.
- Carcassonne, G., "Le Premier ministre et le domaine dit réservé", *Pouvoirs*, no.&nbsp;83, 1997, pp.&nbsp;65-74.
- Avril, P., "Une revanche du droit constitutionnel&nbsp;?", *Pouvoirs*, no.&nbsp;49, 1989, pp.&nbsp;5-13.
- Cohendet, M.-A., "Cohabitation et constitution", *Pouvoirs*, no.&nbsp;91, 1999, pp.&nbsp;33-57.
- Bendjaballah, S. and Sauger, N., "France: Political Developments and Data for 2022" and "… for 2024", *European Journal of Political Research Political Data Yearbook*, 62(1), 2023, and 64(1), 2025.
{{< /confrontation-recherche >}}

{{< pouvoirs-president vue="gouvernement" >}}

## Before assessing a presidential promise, what should be checked? {#avant-d-evaluer}

A campaign promise is not judged by its wording, but by the path it will have to follow. Five checks, each based on a page of this series, apply to any promise, whichever candidate makes it:

1. **Who signs?** Does the act fall to the president without countersignature, and what does its article then require before it, and whom does it bring in afterwards? Or are other signatures needed? See [the acts without countersignature](#sans-contreseing), and [who sets the rules](#qui-fixe-les-regles).
2. **Is a law needed, and who can get it passed?** See [who can get a law passed](/en/who-can-get-a-law-passed-in-france/), and, for a reform put to the voters, [the referendum](/en/can-the-french-president-call-a-referendum/).
3. **Is the decision taken in Paris?** In some matters it is taken in the European Union, with other States: see [what France can decide in the European Union](/en/what-can-france-decide-in-the-european-union/).
4. **Once passed, does the measure apply, and how long does it take to produce its effects?** See [the implementation of laws](/en/does-a-law-apply-as-soon-as-it-is-passed/) and [how long it takes to train a doctor](/en/can-a-campaign-promise-produce-results-within-five-years/).
5. **Which observable criterion will say whether it was kept?** An indicator, an act, a threshold or a deadline, set in advance. See [how to tell whether a promise was kept](/en/how-can-we-tell-whether-a-promise-was-kept/).

These questions do not say whether a promise is good or bad: they say what its fulfilment depends on. That another actor intervenes does not always mean that it can block: it means at least that the outcome does not rest on a single signature. And they concern authorisations and procedures, not means: appropriations voted in the finance act, staff and departments to carry the measure out, local authorities and public bodies that apply it, courts to which a case may be brought. A promise may clear every step of this series and still lack those means.

## How is the table established? {#methode}

**A documentary reading of the French Constitution, without legal certification.** Two things must be told apart. That each quotation appears word for word in the text in force: a script checks it at each generation of the data, against the archived Légifrance response for each text (and the English quotations against the translation published by the Conseil constitutionnel), and refuses to write otherwise. That each quotation sits in the right column: this is a classification, carried out cell by cell by a language model under the author's responsibility; no lawyer has reviewed it to date, so the classification remains exploratory. Counter-analyses, also carried out by language models and arbitrated in writing, led to several cells being completed (notably the limits in articles 54, 56 and 61) and to writing down the criterion that gives the count by act. Each classification carries its reason, as does each decisive empty cell: these reasons are in the dataset, in French.

<div class="paire">
<div>

**The criterion.** An act is retained when the text of its provision (for article 8, its first paragraph, the only one article 19 refers to) requires before it no recommendation, no consultation and no act of another actor, and brings in no other actor afterwards, even optionally. Shared powers and other written limits are not part of the criterion. Applied act by act, it retains {{< pv-val "n_seuls_acte" >}} acts out of {{< pv-val "n_actes" >}}. The division into {{< pv-val "n_actes" >}} acts is the page's own: another, counting separately the message by which the president informs the Nation (article 16) or the promulgation of a statute adopted by referendum (article 11), would change the number of acts.

</div>
<div>

**Another actor afterwards**: an institution, authority or electorate to which the article assigns a distinct intervention, after the president's act, including an optional one. Mere practical arrangements for carrying out the act are not counted. The Constitutional Council, when a treaty or a statute is referred to it, rules: that is a distinct intervention. The reading aloud of the message the president addresses to the Houses is not counted: it is the way the message reaches them, not a distinct intervention. A retained act is therefore not an act in which no one else takes part; thus, appointing the Prime Minister produces a Government accountable to Parliament.

</div>
</div>

<details class="repli"><summary>Counted by provision: why an earlier version found a different number</summary>

An earlier version of this dataset, published on this site on 6 October 2026, then deposited on Zenodo on the 7th, counted by provision: each was represented by the first act its article gives the president. Applied provision by provision, the current criterion retains {{< pv-val "n_seuls_renvoi" >}} provisions out of {{< pv-val "n_renvois" >}}, as many as that version, whose criterion also set aside shared powers; applied act by act, it retains {{< pv-val "n_seuls_acte" >}} acts out of {{< pv-val "n_actes" >}}.

The act that escaped the first count is the designation of the President of the Constitutional Council, which article 56 mentions after the appointment of three members. Those appointments go through an opinion of the parliamentary committees; the designation of the Council's President requires none.

</details>

<details class="repli"><summary>The quotations that fill the table, act by act</summary>

{{< pouvoirs-president vue="citations" >}}

</details>

## What this page does not say {#limites}

As regards the law, it keeps to the texts in force, read on Légifrance (and article 17 in its 1958 version, for comparison), and to three decisions of the Conseil d'État read in full. It does not describe institutional practice beyond what the section on the policy of the Nation says of it, and it is not legal advice. Where the text is silent, for instance on whether the president may refuse to sign an ordinance, the page says so without deciding. The counts measure neither the president's autonomy nor the number of his own powers.

{{< appel-livre slug="un-president-peut-il-tenir-ses-promesses" sur="Following a promise beyond the signature" avis="non" >}}
This page says who signs. The book asks the next question: once the elected official is in office, through which chain does a campaign promise pass? It proposes a grid in four zones — what a president decides within his own chain of power, what he has to get voted, what he has to negotiate with those whose signature is missing, and what remains out of his hands — and tests it on nine written, dated and signed promises. It gives no voting advice. The book exists in French only.
{{< /appel-livre >}}

## Frequently asked questions {#questions-frequentes}

{{< faq-visible colonnes="2" >}}

## Sources {#sources}

Special acts no.&nbsp;2024-1188 of 20 December 2024 and no.&nbsp;2025-1316 of 26 December 2025 cited in the frequently asked questions (Légifrance, read on 12 December 2026). Registers of public votes of the National Assembly, 14th to 17th legislatures (open data, read on 12 December 2026), and, for votes nos.&nbsp;1355 to 1380 of the 14th, missing from those data, their analyses published by the Assembly.

All the legal texts cited here were read in their version in force, on Légifrance, on the date indicated; article 17 was also read in its 1958 version, for the comparison drawn in the entry on pardon. The Constitution is quoted in the English translation published by the Conseil constitutionnel ([Constitution of 4 October 1958](https://www.conseil-constitutionnel.fr/en/constitution-of-4-october-1958)); other French texts are quoted in French, with our translation. Each entry refers to the texts on which it rests.

{{< pouvoirs-president vue="sources" >}}

**Download the data** (CC BY 4.0 licence): [CSV](/pouvoirs_president_donnees.csv), long format, one row per quotation or empty cell, with its timing, its optional character and the reason for its classification (French quotations); [JSON](/pouvoirs_president_donnees.json), with definitions, counting criteria and the record of the checks (in French). This dataset is also archived on Zenodo, with the six others of the same series and their methods note: [doi:10.5281/zenodo.23212664](https://doi.org/10.5281/zenodo.23212664), the identifier shared by all versions, which leads to the most recent, that of 12 October 2026, already act by act. The versions of 7 October 2026, one row per provision, remain available there; the corrections made since, including two reasons for classification, are not yet included.

{{< reutiliser figures="figures_pouvoirs" jeu="pouvoirs_president_donnees" sources="Légifrance (Constitution of 4 October 1958) and the Conseil constitutionnel's English translation" donnees="The inventory of the eight provisions referred to in article 19, act by act: each element with its exact quotation, its article, its reading date, its timing and the reason for its classification, and the articles that allocate legislative and regulatory power; the same content exists as CSV, in long format, readable in a spreadsheet." >}}
This page reads, in the text of the French Constitution, the {{< pv-val "n_renvois" >}} provisions that article 19 exempts from countersignature. Act by act, as this page divides them, they contain {{< pv-val "n_actes" >}} acts; only for {{< pv-val "n_seuls_acte" >}} of them, {{< pv-val "seuls_acte_liste" >}}, does their article provide for neither a recommendation, consultation or act of another actor beforehand nor the intervention of another actor afterwards; this count describes the text of each article, not practice. Taxation is a matter for statute law (art. 34), passed by Parliament or adopted without a vote on the text (art. 49, para. 3); failing a vote within the time limit, the finance bill may be brought into force by ordinance (art. 47); the Prime Minister exercises the power to make regulations (art. 21), except for the decrees deliberated upon in the Council of Ministers, which the president signs and which are countersigned.
{{< /reutiliser >}}
