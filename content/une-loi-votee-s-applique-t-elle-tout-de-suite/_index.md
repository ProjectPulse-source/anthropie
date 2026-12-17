---
title: "Une loi votée s'applique-t-elle tout de suite ?"
description: "Du vote à la dernière mesure : les étapes qui séparent une loi votée de son application, combien des lois promulguées d'octobre 2017 à septembre 2025 attendent encore un décret ou un arrêté, ce que le Conseil d'État exige du Gouvernement, et pourquoi le Sénat et le Gouvernement publient des taux d'application différents. Données ouvertes."
chapo: "Pas du seul fait du vote. Une fois la loi promulguée et publiée, celles de ses dispositions dont l'exécution nécessite des décrets ou des arrêtés attendent ces mesures. Au {app.releve}, selon le baromètre de l'application des lois, publié par l'Assemblée nationale, {app.L_att} des {app.nlois} lois promulguées d'octobre 2017 à septembre 2025, hors conventions (lois qui autorisent la ratification ou l'approbation d'un accord international, ou l'adhésion à un tel accord), attendaient encore au moins une mesure ; et sur les {app.e4_den} mesures que les 399 lois appelaient, {app.e4_d6}, soit {app.e4_pct6}, avaient paru dans les six mois que le Gouvernement se fixe. Une mesure en attente n'est pas forcément en retard, mais le Gouvernement n'est pas libre d'attendre indéfiniment : le Conseil d'État exige qu'il agisse « dans un délai raisonnable », et le refus de prendre une mesure due peut être porté devant le juge administratif, qui peut annuler ce refus et ordonner de prendre la mesure."
date: 2026-10-06
lastmod: 2026-12-14
journal:  # révisions qui changent la lecture de la page
  - {date: 2026-12-14, texte: "Reprise : baromètre relu au 13 décembre 2026 ; délai de parution des mesures, dont la part parue dans les six mois que la circulaire du 27 décembre 2022 fixe au Gouvernement ; série du Sénat redécoupée (taux ajustés de 2012-2013 à 2014-2015) ; suites des injonctions au Journal officiel ; comparaison avec l'Italie, le Royaume-Uni et les États-Unis."}
  - {date: 2026-11-18, texte: "Corrections après relecture des sources : les années de deux rapports du Sénat sont rectifiées ; la page ne dit plus qu'on ne peut calculer les délais et les taux à six mois, que le baromètre publie ; pour la loi n° 2025-138, c'est le classement de la même mesure qui a changé entre le 30 juin et le 5 octobre 2026."}
  - {date: 2026-11-06, texte: "Ajout : répartition des lois en attente selon la commission de l'Assemblée saisie au fond ; injonction assortie d'une astreinte (Conseil d'État, 27 septembre 2023)."}
  - {date: 2026-11-05, texte: "Mise à jour : bilan semestriel du Gouvernement au 30 juin 2026 (XVIe législature : 91 % sur 1 086 mesures ; XVIIe : 67 % sur 518 mesures, lois promulguées jusqu'au 31 décembre 2025). Pour la XVIe, le texte de ce bilan reprend la date du précédent, ce que la page signale."}
  - {date: 2026-11-05, texte: "Correction : la phrase « Toutefois… » appartient au premier alinéa de l'article 1er du code civil ; la voie d'urgence forme le second."}
donnees: [promesses_appliquer]
og_title: "Une loi votée s'applique-t-elle tout de suite ? — les mesures d'application en attente — S. Lalut"
og_image: "images/og-appliquer-promesse.jpg"
og_image_alt: "Carte de partage : le nombre de mesures d'application encore attendues pour les lois promulguées d'octobre 2017 à septembre 2025, et des barres par session de la loi : mesures avec un acte publié, en attente, indiquées sans objet, à la date du relevé du baromètre de l'application des lois."
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html)
  jeu: "promesses_appliquer"
  nom: "Mesures d'application des lois promulguées de 2017 à 2025, statut des lois, lois d'application directe et taux publiés par le Sénat et le Gouvernement"
  description: "Statut, loi par loi, des lois promulguées du 1er octobre 2017 au 30 septembre 2025, hors conventions, et état de leurs mesures d'application au 13 décembre 2026, avec le délai de parution de chaque mesure prise (baromètre de l'application des lois, Assemblée nationale et LexImpact, d'après les échéanciers du Gouvernement publiés par la DILA) ; tri des observations « sans objet » par règles écrites ; lois d'application directe par session selon le baromètre et selon le Sénat, rapprochées loi par loi ; taux d'application publiés par le Sénat de 2002-2003 à 2024-2025, par segment de définition, et par le Secrétariat général du Gouvernement dans son bilan au 30 juin 2026."
  couverture_temporelle: "2002/2026"
  couverture_spatiale: "France"
  variables:
    - {nom: "Lois par statut d'application", unite: "lois"}
    - {nom: "Mesures d'application par état", unite: "mesures"}
    - {nom: "Lois promulguées et lois d'application directe", unite: "lois"}
    - {nom: "Taux d'application publiés par le Sénat et par le Gouvernement", unite: "%"}
  sources:
    - "https://barometre.assemblee-nationale.fr/"
    - "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006419280"
    - "https://www.legifrance.gouv.fr/contenu/menu/bilan-semestriel-au-30-juin-2026"
  mots: ["application des lois", "décrets d'application", "mesures réglementaires", "délai raisonnable", "Conseil d'État", "Sénat", "Secrétariat général du Gouvernement", "promesses"]
  fichiers: ["promesses_appliquer.csv", "promesses_appliquer.json"]
  doi: "10.5281/zenodo.23212664"
  apropos: "promesses électorales et institutions politiques françaises"
faq:
  - question: "Une loi s'applique-t-elle dès sa publication au Journal officiel ?"
    answer: "En principe, elle entre en vigueur à la date qu'elle fixe ou, à défaut, le lendemain de sa publication ; en cas d'urgence, dès sa publication si le décret de promulgation le prescrit (code civil, art. 1er). Le même article ajoute : « {app.cit_cciv} » Une loi peut donc être en vigueur pour une part et attendre ses décrets ou ses arrêtés pour une autre."
  - question: "Combien de lois attendent encore une mesure d'application ?"
    answer: "Au {app.releve}, selon le baromètre de l'application des lois, {app.L_att} des {app.nlois} lois promulguées d'octobre 2017 à septembre 2025, hors conventions, comportaient encore au moins une mesure classée « en attente » ; {app.L_tout} avaient reçu toutes leurs mesures, {app.L_dir} étaient classées sans mesure à prendre et une n'avait pas d'échéancier. Sur les {app.nmes} mesures recensées pour ces lois, {app.A} étaient en attente. Une mesure en attente n'est pas forcément en retard."
  - question: "Combien de temps faut-il pour que les décrets d'application paraissent ?"
    answer: "Le Gouvernement s'est fixé un délai de six mois après la publication de la loi, sauf entrée en vigueur différée (circulaire du 27 décembre 2022). Au {app.releve}, sur les mesures que les lois promulguées d'octobre 2017 à septembre 2025, hors conventions, appelaient, {app.e4_pct6} avaient paru dans ce délai et {app.e4_pct12} dans l'année, selon le délai publié par le baromètre de l'application des lois, mesuré jusqu'au référencement de l'acte dans l'échéancier, environ une semaine après sa parution ; la moitié des mesures prises avaient attendu plus de {app.e4_med_mois} mois. Les mesures à entrée en vigueur différée ne sont pas mises à part : {app.differ_A} des {app.A} mesures encore en attente portent la mention « différé » ou « différée » et comptent comme non parues ; la part à six mois n'est donc pas le taux de respect de la circulaire."
  - question: "Quel est le taux d'application des lois ?"
    answer: "Il dépend des conventions de calcul, et de la façon d'apprécier si une loi est effectivement appliquée, qui diffère parfois entre le Sénat et le Gouvernement. Dans son bilan au 30 juin 2026, le Secrétariat général du Gouvernement publie {app.sgg16_taux} pour les lois de la XVIe législature, décrets seuls (un taux que son texte date encore du 31 décembre 2025), et {app.sgg17_taux} pour celles de la XVIIe, décrets ou arrêtés ; le Sénat publie {app.s2425} pour la session 2024-2025, au 31 mars 2026. Ces taux ne portent ni sur les mêmes lois, ni sur les mêmes mesures, ni à la même date : ils ne se classent pas."
  - question: "Une loi sur deux n'est-elle pas appliquée ?"
    answer: "Au {app.releve}, selon le baromètre, {app.L_att} des {app.nlois} lois promulguées d'octobre 2017 à septembre 2025, hors conventions, comportaient encore au moins une mesure classée « en attente ». Rapportées aux {app.L_mes} lois dont l'échéancier comportait au moins une mesure à prendre, en attente ou prise, elles en forment {app.L_att_pct_mes}, environ une sur deux : c'est un rapport entre deux catégories du baromètre à la date du relevé, non la part des lois en attente parmi celles qui prévoyaient une mesure. Cela ne signifie ni que ces lois étaient entièrement inapplicables, ni que chacune de leurs mesures en attente était en retard. Une formule comme « une loi sur deux » peut venir de ce second compte, d'un taux par mesure, d'une seule session ou d'une autre date : avant de la reprendre, il faut savoir ce qu'elle compte, à quelle date et sur quelles lois."
ressource:  # index /ressources/ (layouts/ressources/list.html)
  type: ["juridique-institutionnel", "quantitatif"]  # protocoles de la page (CLAUDE.md du site, « Production des ressources »)
  refonte: "2026-10-12"
  conception: "docs/conception/une-loi-votee-s-applique-t-elle-tout-de-suite.md"  # fiche de conception (règle 12 du site)
  bloc: "promesses"
  livres: ["un-president-peut-il-tenir-ses-promesses"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 30
  nature: "Baromètre de l'application des lois, rapports du Sénat, bilan du Secrétariat général du Gouvernement et décisions du Conseil d'État, rapprochés loi par loi ; données ouvertes"
onglet:  # barre du dossier de son bloc (partials/barre-bloc.html, posée par le gabarit)
  long: "Une loi votée s'applique-t-elle tout de suite ?"
  court: "Appliquer"
  role: "décrets et mesures d'application"
---

{{< reutiliser-ancre >}}

<div class="carte-point carte-point--lecture">

<p class="carte-point__titre">Combien de temps une loi votée attend-elle ses décrets&nbsp;?</p>

Une promesse qui passe par la loi ne s'arrête pas au vote. Entre l'adoption et l'application, la loi franchit plusieurs étapes, et certaines de ses dispositions attendent ensuite des décrets ou des arrêtés. Cette page suit ces étapes, compte, pour les lois promulguées d'octobre 2017 à septembre 2025 (par session, selon le compte du Sénat&nbsp;: du 1er&nbsp;octobre au 30&nbsp;septembre), celles qui attendent encore et les mesures attendues, expose ce que le juge exige du Gouvernement, et explique pourquoi les taux d'application publiés ne disent pas tous la même chose. Les comptes de lois et de mesures sont recalculés loi par loi à partir des fichiers que publie le baromètre&nbsp;; les taux publiés par le Sénat et par le Gouvernement, transcrits de leurs rapports, sont relus, par le programme qui produit cette page, dans les documents archivés.

Les {{< app-val "e4_den" >}} mesures comptées ne comprennent pas les {{< app-val "S" >}} indiquées «&nbsp;sans objet&nbsp;» au {{< app-val "releve" >}}, que le producteur du baromètre met lui aussi à part. Le délai que publie le baromètre court de la loi au référencement de l'acte dans l'échéancier (la liste, tenue par le Gouvernement, des mesures qu'appelle la loi), qui suit d'environ une semaine la parution de l'acte&nbsp;: les mesures comptées dans les six mois, **{{< app-val "e4_pct6" >}}**, avaient donc toutes paru dans ce délai, et la moitié des mesures prises avaient attendu plus de {{< app-val "e4_med_mois" >}}&nbsp;mois.

<div class="carte-point__acces">

Accès directs&nbsp;: [les étapes du vote à l'application](#du-vote-a-l-application) · [le délai des mesures](#delai-des-mesures) · [ce que le juge exige](#delai-raisonnable) · [les taux publiés](#taux-publies)

</div>

</div>

## Du vote à l'application&nbsp;: par quelles étapes passe une loi&nbsp;? {#du-vote-a-l-application}

Du vote d'une loi à son application, cinq étapes se succèdent, vote compris, et chacune a son acteur.

1. **Le vote.** Le Parlement adopte définitivement le texte.
2. **La promulgation.** Le Président de la République promulgue la loi dans les quinze jours qui suivent sa transmission au Gouvernement, et peut, dans ce délai, demander au Parlement une nouvelle délibération (Constitution, art.&nbsp;10). Le Conseil constitutionnel s'intercale ici&nbsp;: il examine obligatoirement les lois organiques (celles que la Constitution prévoit pour en préciser certaines dispositions) avant leur promulgation&nbsp;; les autres lois peuvent lui être déférées, et sa saisine suspend le délai de promulgation (art.&nbsp;61).
3. **La publication et l'entrée en vigueur.** Publiée au Journal officiel, la loi entre en vigueur à la date qu'elle fixe ou, à défaut, le lendemain de sa publication (code civil, art.&nbsp;1er, al.&nbsp;1). Le même alinéa ajoute&nbsp;: «&nbsp;{{< app-val "cit_cciv" >}}&nbsp;» L'alinéa suivant ouvre une voie plus rapide&nbsp;: «&nbsp;{{< app-val "cit_cciv_urg" >}}&nbsp;».
4. **Les mesures d'exécution.** Le Premier ministre assure l'exécution des lois et, sous réserve de l'article&nbsp;13, exerce le pouvoir réglementaire (art.&nbsp;21). Le Président de la République signe les décrets délibérés en Conseil des ministres (art.&nbsp;13), et les actes du Premier ministre sont contresignés, le cas échéant, par les ministres chargés de leur exécution (art.&nbsp;22). La loi peut aussi prévoir des arrêtés, et un décret peut lui-même renvoyer à un arrêté d'un ministre.
5. **La mise en œuvre.** Restent les services et les collectivités qui appliquent la règle, et les budgets qui la financent. Elle échappe aux données de la page&nbsp;: un décret publié n'est pas un résultat obtenu. La page ne dit pas non plus si les crédits nécessaires ont été ouverts, ni ce que font les collectivités chargées d'appliquer certaines lois&nbsp;: aucune source n'a été lue sur ces deux points.

<details class="repli"><summary>Les articles de la Constitution, mot pour mot</summary>

**Article&nbsp;10.** «&nbsp;{{< app-val "cit_art10" >}}&nbsp;» «&nbsp;{{< app-val "cit_art10_al2" >}}&nbsp;»

**Article&nbsp;61.** Les lois organiques sont soumises au Conseil constitutionnel avant leur promulgation (al.&nbsp;1). Pour les autres, l'alinéa&nbsp;2 dispose&nbsp;: «&nbsp;{{< app-val "cit_art61_saisine" >}}&nbsp;» Dans tous ces cas (al.&nbsp;4), «&nbsp;{{< app-val "cit_art61" >}}&nbsp;»

**Article&nbsp;21**, sur le Premier ministre&nbsp;: «&nbsp;{{< app-val "cit_art21_exec" >}}&nbsp;» Sous réserve de l'article&nbsp;13, «&nbsp;{{< app-val "cit_art21_regl" >}}&nbsp;».

**Article&nbsp;13.** «&nbsp;{{< app-val "cit_art13" >}}&nbsp;»

**Article&nbsp;22.** «&nbsp;{{< app-val "cit_art22" >}}&nbsp;»

</details>

Le code civil ne vise pas toute disposition qui annonce un décret&nbsp;: il vise celles «&nbsp;dont l'exécution nécessite&nbsp;» des mesures. Qu'une loi annonce un décret ne suffit donc pas à en différer l'application&nbsp;: en cas de litige, c'est le juge qui dit, disposition par disposition, si cette application en dépend. En 2021, à propos des bâtiments d'élevage de poules pondeuses en cages, le Conseil d'État a ainsi jugé que «&nbsp;{{< app-val "cit_ce_precision" >}}&nbsp;» (CE, 27&nbsp;mai 2021, n°&nbsp;441660).

## Combien de lois attendent encore une mesure&nbsp;? {#lois-en-attente}

<div class="figure-lecture">
{{< figure-svg fichier="appliquer-statut" alt="Barres horizontales, une par session de 2017-2018 à 2024-2025 : lois qui attendent au moins une mesure, lois qui ont reçu toutes leurs mesures, lois classées sans mesure à prendre, une loi sans échéancier. Chaque session compte des lois qui attendent encore, y compris la plus ancienne. Les valeurs sont dans le tableau sous la figure." >}}Lois promulguées de chaque session (du 1er&nbsp;octobre au 30&nbsp;septembre), hors conventions, et leur statut administratif à la date du relevé ({{< app-val "releve" >}}), selon le baromètre de l'application des lois. Une mesure «&nbsp;en attente&nbsp;» n'est pas forcément en retard.{{< /figure-svg >}}
<div class="figure-lecture__texte">
<div class="resultat-phrase">

**Le résultat en une phrase.** Au {{< app-val "releve" >}}, selon le baromètre, {{< app-val "L_att" >}} des {{< app-val "nlois" >}} lois promulguées d'octobre 2017 à septembre 2025, hors conventions, comportaient encore au moins une mesure classée «&nbsp;en attente&nbsp;»&nbsp;; {{< app-val "L_tout" >}} avaient reçu toutes leurs mesures, {{< app-val "L_dir" >}} étaient classées «&nbsp;sans mesure à prendre&nbsp;», et une n'avait pas d'échéancier.

</div>
</div>
</div>

{{< fig-actions id="statut" >}}

{{< app-tableau "statut" "Les valeurs de la figure en tableau" >}}

**Rapporté aux lois classées avec des mesures à prendre.** À la date du relevé, le baromètre classe «&nbsp;sans mesure à prendre&nbsp;» {{< app-val "L_dir" >}} des {{< app-val "nlois" >}} lois promulguées. Parmi les autres, {{< app-val "L_mes" >}} ont un échéancier qui comporte au moins une mesure à prendre, encore en attente ou déjà prise, et une n'a pas d'échéancier. Les {{< app-val "L_att" >}} lois en attente forment {{< app-val "L_att_pct_mes" >}} de ces {{< app-val "L_mes" >}} lois, environ une sur deux. La loi sans échéancier n'est comptée ni d'un côté ni de l'autre. Les deux parts sont exactes&nbsp;: l'une rapporte les lois en attente à toutes les lois promulguées, l'autre aux seules lois que le baromètre classe avec au moins une mesure à prendre.

**Une catégorie du baromètre ne dit pas ce que la loi prévoyait.** Le baromètre classe «&nbsp;sans mesure à prendre&nbsp;» une loi dont l'échéancier n'inscrit aucune mesure ({{< app-val "L_dir_vide" >}} des {{< app-val "L_dir" >}} lois de ce statut), ou dont toutes les mesures sont indiquées «&nbsp;sans objet&nbsp;» à la date du relevé ({{< app-val "L_dir_so" >}})&nbsp;: c'est un statut actuel, pas la preuve que la loi ne prévoyait aucune mesure. La loi n°&nbsp;2025-138 sur la sclérose latérale amyotrophique le montre&nbsp;: classée «&nbsp;sans mesure à prendre&nbsp;», elle prévoyait un arrêté, dont l'«&nbsp;observation&nbsp;» du baromètre (le commentaire que porte l'échéancier pour chaque mesure) donne la référence («&nbsp;{{< app-val "cas_2025_138" >}}&nbsp;»&nbsp;; voir la section suivante)&nbsp;; le Sénat écrit de cet arrêté&nbsp;: «&nbsp;{{< app-val "cit_802_2025138" >}}&nbsp;» Le rapport de {{< app-val "L_att" >}} à {{< app-val "L_mes" >}} compare donc deux catégories du baromètre&nbsp;; il ne dit pas quelle part des lois qui prévoyaient une mesure en attend encore.

**Ce que ces deux parts ne disent pas.** Elles ne disent ni que ces {{< app-val "L_att" >}} lois étaient entièrement inapplicables, ni que chacune de leurs mesures en attente était en retard. Une loi peut s'appliquer pour l'essentiel en attendant un décret sur un point, et la loi elle-même peut différer une mesure. La date prévue manque pour {{< app-val "A_sans_date" >}} des {{< app-val "A" >}} mesures en attente&nbsp;: faute de date, la page ne dit pas si une mesure est en retard. L'ancienneté ne règle pas tout&nbsp;: pour la session 2017-2018, la plus ancienne, {{< app-val "L_att_1718" >}} lois sur {{< app-val "L_N_1718" >}} attendaient encore au moins une mesure.

**De quels textes s'agit-il&nbsp;?** Le baromètre indique, pour chaque loi, la commission de l'Assemblée nationale saisie au fond. Les {{< app-val "L_att" >}} lois en attente relèvent surtout de quatre commissions&nbsp;: celles {{< app-val "com1" >}} ({{< app-val "com1_n" >}} lois), {{< app-val "com2" >}} ({{< app-val "com2_n" >}}), {{< app-val "com3" >}} ({{< app-val "com3_n" >}}) et {{< app-val "com4" >}} ({{< app-val "com4_n" >}}). Avec {{< app-val "com_m_n" >}} des {{< app-val "A" >}} mesures en attente, les lois examinées par la commission {{< app-val "com_m" >}} en portent la plus grande part. La commission saisie indique le domaine du texte, non le ministère chargé de prendre les mesures.

**Le témoin du Sénat.** Le Sénat compte, lui, les lois «&nbsp;entièrement applicables&nbsp;»&nbsp;: celles d'application directe et celles qui ont reçu toutes les mesures prévues. Pour la session 2024-2025, il écrit&nbsp;: «&nbsp;{{< app-val "cit_802_36" >}}&nbsp;» Il ajoute&nbsp;: «&nbsp;{{< app-val "cit_802_detail" >}}&nbsp;» Le baromètre compte lui aussi {{< app-val "s25_N" >}} lois pour cette session. Au {{< app-val "releve" >}}, les deux catégories correspondantes y réunissent {{< app-val "s25_dirtout" >}} lois&nbsp;: {{< app-val "s25_dir" >}} sans mesure à prendre et {{< app-val "s25_tout" >}} dont toutes les mesures sont prises. Ce sont deux constats, à deux dates, par deux producteurs qui ne classent pas les lois de la même façon&nbsp;: ils ne s'additionnent ni ne se confirment. Les lois d'application directe des deux sources sont comparées loi par loi plus bas, à partir de la liste du Sénat&nbsp;; les lois dont toutes les mesures sont prises ne le sont pas ici, et rien n'établit que ce soient les mêmes de part et d'autre.

## Combien de mesures d'application attendent encore&nbsp;? {#mesures-en-attente}

Une loi attend des mesures&nbsp;; c'est en mesures que le baromètre suit l'application.

{{< figure-svg fichier="appliquer-mesures" alt="Barres horizontales, une par session de la loi, de 2017-2018 à 2024-2025 : mesures avec un acte publié identifié, en attente, indiquées sans objet, au statut incomplet. Une partie en attente subsiste dans chaque session, y compris la plus ancienne. Les valeurs sont dans le tableau sous la figure." >}}Mesures d'application recensées par le baromètre de l'application des lois pour les lois promulguées de chaque session, hors conventions, et leur état au {{< app-val "releve" >}}. C'est un état à une date&nbsp;: ni un taux historique, ni un indicateur d'efficacité.{{< /figure-svg >}}

{{< fig-actions id="mesures" >}}

{{< app-tableau "mesures" "Les valeurs de la figure en tableau" >}}

Au {{< app-val "releve" >}}, sur les {{< app-val "nmes" >}} mesures recensées pour ces lois, {{< app-val "P" >}} ont un acte publié identifié, {{< app-val "A" >}} sont en attente, {{< app-val "S" >}} sont indiquées «&nbsp;sans objet&nbsp;» et {{< app-val "U" >}} ont un statut incomplet («&nbsp;appliqué&nbsp;» sans acte identifié). Pour les lois de 2017-2018, {{< app-val "A_1718" >}} mesures sur {{< app-val "N_1718" >}} restent en attente&nbsp;; pour celles de 2024-2025, {{< app-val "A_2425" >}} sur {{< app-val "N_2425" >}}.

**«&nbsp;En attente&nbsp;» n'est pas «&nbsp;en retard&nbsp;».** Parmi les {{< app-val "A" >}} mesures en attente, {{< app-val "differ_A" >}} portent, dans leur objet ou leur observation, la mention «&nbsp;différé&nbsp;» ou «&nbsp;différée&nbsp;», dont {{< app-val "differ_1819" >}} pour les lois de 2018-2019 et {{< app-val "differ_1920" >}} pour celles de 2019-2020&nbsp;; la mention ne dit pas si la date différée est passée. La date prévue manque pour {{< app-val "A_sans_date" >}} des {{< app-val "A" >}} mesures en attente&nbsp;: le retard par rapport à la date prévue ne se calcule donc pas&nbsp;; le délai écoulé depuis la loi, lui, se mesure ([section suivante](#delai-des-mesures)).

**«&nbsp;Sans objet&nbsp;» est une étiquette, pas une preuve.** Le baromètre range {{< app-val "S" >}} mesures sous cette étiquette, qu'il déduit de l'observation que porte l'échéancier pour chaque mesure&nbsp;; c'est cette observation qui en donne le motif. Triées selon des règles écrites, ces observations disent le plus souvent que la mesure est déjà appliquée par un texte existant ({{< app-val "tri_deja" >}}), que sa base légale a été abrogée, réécrite ou privée de son renvoi à un décret ({{< app-val "tri_base" >}}), ou qu'aucune mesure n'est nécessaire ({{< app-val "tri_aucune" >}})&nbsp;; {{< app-val "tri_event" >}} portent sur des mesures éventuelles (que la loi permet de prendre sans l'imposer) non utilisées, {{< app-val "tri_nonprise" >}} disent qu'un décret n'a pas été pris, et {{< app-val "tri_indet" >}} restent indéterminées, faute de relever d'une règle et d'une seule. Ce tri reprend ce que disent les observations&nbsp;; il ne reclasse aucune mesure.

Restent, parmi les {{< app-val "S" >}} observations «&nbsp;sans objet&nbsp;», {{< app-val "tri_acte" >}} autres&nbsp;: celles qui commencent par la référence d'un arrêté ou d'un décret. Pour les lois de 2024-2025, elles sont {{< app-val "obs_acte_2425" >}}. Les {{< app-val "obs_ecartes" >}} observations qui commencent par «&nbsp;Décret non pris&nbsp;», sans référence d'acte, n'y sont pas comptées&nbsp;: elles figurent parmi les {{< app-val "tri_nonprise" >}} qui disent qu'un décret n'a pas été pris. Pour la loi n°&nbsp;2025-138, l'observation porte «&nbsp;{{< app-val "cas_2025_138" >}}&nbsp;», et le bilan du Gouvernement au 30&nbsp;juin 2026 compte encore sa mesure comme en attente, alors que cet arrêté lui est antérieur. Le Sénat tient cet arrêté pour une «&nbsp;première étape&nbsp;» (voir plus haut)&nbsp;: trois sources classent la même mesure de trois façons, à trois dates.

<details class="repli"><summary>Ce qui a été vérifié, et comment</summary>

Les mesures sont celles du baromètre de l'application des lois, dans sa version du {{< app-val "releve" >}}, publié par l'Assemblée nationale et sa cellule LexImpact à partir des échéanciers que tient le Secrétariat général du Gouvernement (SGG) et que publie la direction de l'information légale et administrative (DILA). Une mesure compte comme publiée si son état est «&nbsp;appliqué&nbsp;» et qu'un acte est identifié&nbsp;; «&nbsp;appliqué&nbsp;» sans acte identifié donne un statut incomplet. Le programme vérifie que chaque mesure entre dans une et une seule catégorie, session par session, et que le fichier des lois du même producteur donne, loi par loi, le même nombre de mesures appliquées et à appliquer que le fichier des mesures&nbsp;; il vérifie aussi que chaque loi relève d'un et d'un seul des quatre statuts. Un second programme, écrit séparément, a recompté les catégories de mesures à partir du fichier brut&nbsp;: les nombres concordent.

Les règles du tri des observations «&nbsp;sans objet&nbsp;» sont publiées dans le jeu de données&nbsp;; une observation qui ne relève d'aucune règle, ou de plusieurs, est indéterminée. Une observation compte comme portant la référence d'un acte si elle commence par «&nbsp;Arrêté du&nbsp;», «&nbsp;Décret du&nbsp;» ou «&nbsp;Décret n°&nbsp;»&nbsp;; celles qui commencent par «&nbsp;Arrêté&nbsp;» ou «&nbsp;Décret&nbsp;» sans référence sont listées dans le jeu de données, avec leur motif.

Le baromètre ne publie que l'état courant, et les données ouvertes de la DILA ne gardent pas l'historique des échéanciers&nbsp;: seuls le dernier export complet et ses mises à jour restent en ligne. Le délai de chaque mesure parue figure pourtant dans le fichier&nbsp;: la page en tire la part des mesures parues dans les six mois, sur l'état au {{< app-val "releve" >}}, avec les règles qui retrouvent les indicateurs que le producteur publie pour les lois promulguées depuis 2002. Ce qui ne se reconstitue pas, c'est l'état, six mois après la loi, d'une mesure aujourd'hui «&nbsp;sans objet&nbsp;»&nbsp;: ces mesures sont hors du compte, comme chez le producteur.

</details>

## Combien de temps les mesures mettent-elles à paraître&nbsp;? {#delai-des-mesures}

Le Gouvernement s'est fixé un délai&nbsp;: lorsque la loi ne prévoit pas une entrée en vigueur différée, les mesures réglementaires nécessaires à son application «&nbsp;{{< app-val "cit_circ_6mois" >}}&nbsp;» (circulaire de la Première ministre du 27&nbsp;décembre 2022 relative à l'application des lois). Le baromètre donne, pour chaque mesure prise, le délai qui la sépare de la loi.

{{< figure-svg fichier="appliquer-delai" alt="Barres horizontales empilées, une par session de 2017-2018 à 2024-2025 : part des mesures à prendre parues dans les six mois, de six mois à un an, d'un à deux ans, après plus de deux ans, sans délai publié, et encore en attente. Un trait marque la moitié. Seule la session 2017-2018 atteint la moitié dans les six mois. Les valeurs sont dans le tableau sous la figure." >}}Mesures que les lois promulguées de chaque session, hors conventions, appelaient, appliquées ou encore en attente au {{< app-val "releve" >}}, selon le délai que publie le baromètre de l'application des lois, de la loi au référencement de l'acte. Les mesures «&nbsp;sans objet&nbsp;» sont hors du compte, comme chez le producteur.{{< /figure-svg >}}

{{< fig-actions id="delai" >}}

{{< app-tableau "delai" "Les valeurs de la figure en tableau" >}}

Sur les {{< app-val "e4_den" >}} mesures que ces lois appelaient, appliquées ou encore en attente au {{< app-val "releve" >}}, {{< app-val "e4_d6" >}} ont paru dans les six mois, soit {{< app-val "e4_pct6" >}}&nbsp;: environ une sur trois. Dans {{< app-val "e4_sous_moitie" >}} sessions sur {{< app-val "e4_nsessions" >}}, moins de la moitié ont paru dans ce délai&nbsp;; seule exception, {{< app-val "e4_exc_session" >}} ({{< app-val "e4_exc_pct" >}}). Un an après la loi, {{< app-val "e4_pct12" >}} avaient paru&nbsp;; deux ans après, {{< app-val "e4_pct24" >}}. La moitié des mesures prises ont attendu plus de {{< app-val "e4_med_mois" >}}&nbsp;mois ({{< app-val "e4_med_j" >}}&nbsp;jours en médiane, sur les {{< app-val "e4_n_delais" >}} mesures prises dont le délai est publié).

<div class="paire">
<div>

**Ce que ce délai compte, et ce qu'il ne compte pas.** C'est le délai que publie le producteur, de la loi au référencement de l'acte dans l'échéancier, qui suit d'environ une semaine la publication de l'acte. Les mesures à entrée en vigueur différée, que la circulaire excepte, ne sont pas mises à part&nbsp;: {{< app-val "differ_A" >}} des {{< app-val "A" >}} mesures encore en attente portent cette mention et comptent comme non parues. Ces deux conventions, compter les mesures différées et arrêter le délai au référencement de l'acte, tirent la part vers le bas au regard de la règle que se fixe le Gouvernement&nbsp;; cette part n'est pas pour autant le taux de respect de la règle. Les mesures retirées de l'échéancier ou devenues «&nbsp;sans objet&nbsp;» en cours de route sortent du compte, dans un sens que le baromètre ne permet pas de connaître. Les sessions récentes ont moins de recul&nbsp;: une mesure de 2024-2025 qui paraîtra plus tard n'est pas encore comptée, et le délai médian n'y porte que sur les mesures déjà parues. Si l'on compte six mois et une semaine, pour tenir compte du délai de référencement, la part des mesures parues dans ce délai passe à {{< app-val "e4_pct6_189" >}}.

</div>
<div>

**Le Sénat publie un autre délai, plus court.** Il donne, pour chaque session, un délai moyen de publication des mesures, de {{< app-val "sen_delai_1718" >}} pour 2017-2018 à {{< app-val "sen_delai_2324" >}} pour 2023-2024&nbsp;; pour 2024-2025, «&nbsp;{{< app-val "cit_delai_2425" >}}&nbsp;». Calculée de même, la moyenne du baromètre est plus longue&nbsp;: {{< app-val "e4_moy_1718" >}}&nbsp;jours pour 2017-2018, {{< app-val "e4_moy_2425" >}}&nbsp;jours pour 2024-2025. Le Sénat arrête ses comptes au 31&nbsp;mars qui suit la session, quand le baromètre compte les mesures prises jusqu'au relevé, parfois des années plus tard&nbsp;: les mesures les plus tardives n'entrent que dans le second compte, ce qui allonge les délais du baromètre. Le Sénat compte aussi les arrêtés, que le Gouvernement ne suit que depuis 2024&nbsp;: les deux délais ne mesurent pas la même chose et ne se contredisent pas.

</div>
</div>

**La session 2025-2026 n'entre pas dans ces comptes.** Close le 30&nbsp;septembre 2026, elle compte {{< app-val "s2526_N" >}} lois hors conventions&nbsp;; au {{< app-val "releve" >}}, {{< app-val "s2526_att" >}} attendaient encore au moins une mesure, et {{< app-val "s2526_mes_att" >}} des {{< app-val "s2526_mes" >}} mesures de la session étaient en attente. Parmi les lois de la session, {{< app-val "s2526_moins6" >}} avaient moins de six mois&nbsp;: leur délai n'est pas encore mesurable.

**Les mêmes règles retrouvent les chiffres du producteur.** Appliquées à toutes les lois que le baromètre suit depuis 2002, elles donnent, sur {{< app-val "e4_prod_mesures" >}} mesures, {{< app-val "e4_prod_pct" >}} parues dans les six mois et un délai médian de {{< app-val "e4_prod_med" >}}, les deux valeurs que le baromètre publie.

## Une loi peut-elle s'appliquer sans aucun décret&nbsp;? {#lois-application-directe}

Oui. Le baromètre et le Sénat, dans ses rapports annuels, classent chacun des lois «&nbsp;d'application directe&nbsp;», mais pas toujours les mêmes. Le baromètre classe ainsi, sous son statut «&nbsp;sans mesure à prendre&nbsp;», une loi dont l'échéancier ne comporte aucune mesure autre que «&nbsp;sans objet&nbsp;»&nbsp;; le Sénat applique ses propres règles. Rapprochées loi par loi sur les {{< app-val "nlois" >}} lois promulguées de 2017-2018 à 2024-2025, hors {{< app-val "conventions" >}} conventions internationales, les deux sources retiennent exactement le même champ, mais classent différemment {{< app-val "ndesacc" >}} lois.

{{< figure-svg fichier="appliquer-lois" alt="Barres horizontales, une par session : lois d'application directe pour les deux sources, lois classées différemment, lois qu'aucune des deux sources ne classe d'application directe ; un trait marque la moitié des lois de chaque session. En 2018-2019, les lois d'application directe et celles au classement divergent dépassent ensemble la moitié. Les valeurs sont dans le tableau sous la figure." >}}Lois promulguées de chaque session, hors conventions. En gris clair, les lois d'application directe pour les deux sources, comme dans la figure du statut des lois&nbsp;; en gris, celles qu'elles classent différemment&nbsp;; en blanc cerné de gris, les autres&nbsp;; le trait noir marque la moitié des lois de la session. Pour 2024-2025, le Sénat compte {{< app-val "s25_senat" >}} lois d'application directe dans sa synthèse et {{< app-val "s25_publie" >}} ailleurs dans le même rapport&nbsp;: l'écart figure en gris.{{< /figure-svg >}}

{{< fig-actions id="lois" >}}

{{< app-tableau "lois" "Les valeurs de la figure en tableau" >}}

Dans {{< app-val "nautres" >}} sessions sur {{< app-val "nsessions" >}}, les lois d'application directe restent sous la moitié, quelle que soit la source. En {{< app-val "ct_session" >}}, le baromètre en compte {{< app-val "ct_baro" >}} sur {{< app-val "ct_N" >}}, plus de la moitié, quand le Sénat en compte {{< app-val "ct_senat" >}}.

L'écart de 2024-2025 se lit dans un même rapport du Sénat. Sa synthèse écrit&nbsp;: «&nbsp;{{< app-val "cit_802_22" >}}&nbsp;»&nbsp;; une autre page indique que «&nbsp;{{< app-val "cit_802_24" >}}&nbsp;». Le baromètre en compte {{< app-val "s25_baro" >}}. L'écart entre {{< app-val "s25_baro" >}} et {{< app-val "s25_senat" >}} s'explique, loi par loi, par la différence des règles de classement&nbsp;; celui entre {{< app-val "s25_senat" >}} et {{< app-val "s25_publie" >}} ne s'explique pas, faute de liste nominative.

<details class="repli"><summary>Pourquoi les deux sources divergent sur {{< app-val "ndesacc" >}} lois</summary>

Le Sénat classe les lois dans les annexes de ses rapports. Plusieurs règles expliquent une partie des écarts avec le baromètre&nbsp;: le Sénat écarte, certaines années, les mesures dont la loi laisse la prise facultative&nbsp;; le baromètre classe «&nbsp;directe&nbsp;» une loi dont toutes les mesures sont aujourd'hui indiquées sans objet&nbsp;; il classe «&nbsp;non directe&nbsp;» une loi sans échéancier. Appliquées ensemble, ces règles font disparaître une partie des écarts et en font apparaître d'autres&nbsp;: elles ne valent pas uniformément d'une année à l'autre. Toutes les lois en écart sont comptées comme incertaines, même quand une règle les explique&nbsp;; d'où les bornes du tableau.

Des défauts des annexes du Sénat, comme un numéro de loi erroné ou un effectif annoncé qui ne correspond pas à la liste qui le suit, ont été corrigés à l'aide du titre et de la date de la loi&nbsp;; le registre loi par loi du jeu de données les signale.

</details>

## Le Gouvernement a-t-il un délai pour prendre les décrets&nbsp;? {#delai-raisonnable}

Les articles&nbsp;13 et&nbsp;21 de la Constitution ne fixent aucun délai. Le Gouvernement s'en donne un&nbsp;: sauf entrée en vigueur différée, six mois après la publication de la loi (circulaire du 27&nbsp;décembre 2022 relative à l'application des lois)&nbsp;; une mesure sur trois a paru dans ce délai ([voir plus haut](#delai-des-mesures)). Le juge, lui, pose une obligation (Conseil d'État, 27&nbsp;mai 2021, n°&nbsp;441660&nbsp;; la même formule figure dans ses décisions du 29&nbsp;juin 2011 et du 21&nbsp;janvier 2021)&nbsp;: «&nbsp;{{< app-val "cit_ce_principe" >}}&nbsp;» Elle vaut aussi pour l'arrêté auquel un décret d'application renvoie certaines mesures (CE, 21&nbsp;janvier 2021, n°&nbsp;429956).

Le délai raisonnable ne se chiffre pas une fois pour toutes&nbsp;: il s'apprécie «&nbsp;{{< app-val "cit_ce_nature" >}}&nbsp;» (CE, 27&nbsp;juillet 2005, n°&nbsp;261694). Les durées jugées excessives dans une affaire ne font donc pas une règle.

Le refus de prendre une mesure due peut être porté devant le juge administratif, qui peut annuler ce refus et ordonner de prendre la mesure&nbsp;: en janvier 2021, le Conseil d'État a ordonné au garde des Sceaux de prendre un arrêté, et en mai 2021, il a enjoint au Premier ministre de prendre un décret, chaque fois dans un délai qu'il a fixé&nbsp;; il a assorti l'injonction de mai d'une astreinte&nbsp;: «&nbsp;{{< app-val "cit_ce_astreinte_2021" >}}&nbsp;». Le retard peut aussi engager la responsabilité de l'État et ouvrir droit à réparation (CE, 27&nbsp;juillet 2005).

Une mesure prévue n'est pas toujours due. En 2011, à propos d'un arrêté prévu par un décret et qui n'avait pas été pris, le Conseil d'État a jugé que le ministre n'était pas tenu de le prendre&nbsp;: l'article qui prévoyait cet arrêté fixait déjà de façon exhaustive le contenu du dossier en cause, et ne renvoyait à l'arrêté que le modèle de ce dossier (CE, 29&nbsp;juin 2011, n°&nbsp;343188).

<details class="repli"><summary>Les décisions du Conseil d’État, mot pour mot</summary>

**Arrêtés pris sur renvoi d'un décret** (CE, 21&nbsp;janvier 2021, n°&nbsp;429956)&nbsp;: «&nbsp;{{< app-val "cit_ce_arrete" >}}&nbsp;»

**Injonctions.** En mai 2021, le Conseil d'État a décidé «&nbsp;{{< app-val "cit_ce_injonction" >}}&nbsp;» (n°&nbsp;441660)&nbsp;; en janvier 2021, «&nbsp;{{< app-val "cit_ce_arrete_injonction" >}}&nbsp;» (n°&nbsp;429956).

**Réparation** (CE, 27&nbsp;juillet 2005, n°&nbsp;261694)&nbsp;: «&nbsp;{{< app-val "cit_ce_reparation" >}}&nbsp;».

**Une mesure prévue qui n'était pas due** (CE, 29&nbsp;juin 2011, n°&nbsp;343188). Le Conseil d'État relève que «&nbsp;{{< app-val "cit_ce_exhaustif" >}}&nbsp;», et en conclut que «&nbsp;{{< app-val "cit_ce_pas_tenu" >}}&nbsp;».

</details>

**Une autre injonction sous astreinte.** Le 27&nbsp;septembre 2023, le Conseil d'État a enjoint à la Première ministre de prendre le décret prévu par l'article&nbsp;477-1 du code civil, issu de la {{< app-val "cit_ce_loi2015" >}}, et a décidé&nbsp;: «&nbsp;{{< app-val "cit_ce_astreinte" >}}&nbsp;», si l'exécution n'est pas justifiée dans le délai fixé (n°&nbsp;471646).

**Ce que ces décisions ne disent pas.** Elles posent une règle et tranchent des cas&nbsp;; elles ne disent pas combien de refus sont portés devant le juge, et aucune donnée lue ici ne le mesure. Pour les deux décrets dont la page cite l'injonction, la suite se lit au Journal officiel&nbsp;: celui de mai 2021 a été pris le 14&nbsp;décembre 2021 (décret n°&nbsp;2021-1647), celui de septembre 2023 le 16&nbsp;novembre 2024 (décret n°&nbsp;2024-1032). Deux cas ne mesurent pas ce que deviennent les injonctions en général. Le statut «&nbsp;en attente&nbsp;» du baromètre ne dit pas non plus si une mesure est due, ni si le délai raisonnable est dépassé.

## Pourquoi le Sénat et le Gouvernement publient-ils des taux différents&nbsp;? {#taux-publies}

Parce que leurs conventions de calcul ont différé et diffèrent encore en partie, et que le Sénat et le Gouvernement n'apprécient pas toujours de la même façon si une loi est effectivement appliquée. L'écart a une histoire.

<div class="paire">
<div>

**En 2012-2013, des taux qui coïncident.** Le Sénat écrit que, «&nbsp;{{< app-val "cit_1213" >}}&nbsp;». Cette coïncidence suivait un ajustement&nbsp;: le même rapport donne un «&nbsp;{{< app-val "cit_1213_brut" >}}&nbsp;», puis précise&nbsp;: «&nbsp;{{< app-val "cit_1213_ajuste" >}}&nbsp;».

</div>
<div>

**En 2017-2019, un écart et ses raisons.** Pour 2017-2018, une fois les mesures différées écartées, les taux du Sénat et du Gouvernement se rapprochent, {{< app-val "s1718_hd" >}} pour le Sénat et {{< app-val "sgg1718" >}} pour le Gouvernement&nbsp;; les arrêtés, que seul le Sénat comptait, restent une différence de champ. Pour 2018-2019, le Sénat publie {{< app-val "senat_1819" >}} et rapporte que le Gouvernement parvient à {{< app-val "sgg_1819" >}}. En 2020, il donnait lui-même deux raisons techniques à l'écart, les arrêtés et les mesures différées, et un troisième motif, d'ordre politique, notamment quand il jugeait qu'un décret pris ne respectait pas la volonté du législateur&nbsp;: la mesure attendue comptait alors pour lui comme non prise. Un taux peut ainsi intégrer une appréciation, et non seulement un comptage.

</div>
</div>

Le Sénat signalait aussi les mesures éventuelles&nbsp;: «&nbsp;{{< app-val "cit_eventuelles_37" >}}&nbsp;»

<details class="repli"><summary>Ce qu’écrivaient le Sénat et le Gouvernement en 2019 et 2020, mot pour mot</summary>

Pour 2017-2018, le Sénat écrit&nbsp;: «&nbsp;{{< app-val "cit_senat_1718" >}}&nbsp;». Le Secrétariat général du Gouvernement, entendu par le Sénat, déclare&nbsp;: «&nbsp;{{< app-val "cit_sgg_1718" >}}&nbsp;».

Pour 2018-2019, le Sénat écrit&nbsp;: «&nbsp;{{< app-val "cit_senat_1819" >}}&nbsp;» et ajoute que «&nbsp;{{< app-val "cit_sgg_1819" >}}&nbsp;».

En 2020, il en donnait les raisons&nbsp;: «&nbsp;{{< app-val "cit_diverge" >}}&nbsp;» D'une part, «&nbsp;{{< app-val "cit_arretes" >}}&nbsp;» D'autre part, «&nbsp;{{< app-val "cit_differees" >}}&nbsp;» Il mentionnait aussi un troisième motif&nbsp;: «&nbsp;{{< app-val "cit_politique" >}}&nbsp;»

</details>

**Depuis 2024, des méthodes rapprochées.** Le rapport du Sénat de 2026 le constate&nbsp;: «&nbsp;{{< app-val "cit_802_arretes" >}}&nbsp;» Pour le Sénat lui-même, «&nbsp;{{< app-val "cit_802_differees" >}}&nbsp;». Il ajoute&nbsp;: «&nbsp;{{< app-val "cit_802_appreciation" >}}&nbsp;»

**Les taux publiés aujourd'hui.** Le bilan semestriel du Gouvernement au 30&nbsp;juin 2026 couvre deux législatures. Pour la XVI<sup>e</sup>, son texte «&nbsp;{{< app-val "cit_sgg16_def" >}}&nbsp;» Cette date est celle du bilan précédent, qui donnait 87&nbsp;% sur 1&nbsp;088&nbsp;mesures au 31&nbsp;décembre 2025&nbsp;; le bilan au 30&nbsp;juin 2026 donne {{< app-val "sgg16_taux" >}}, sur {{< app-val "sgg16_n" >}} mesures. Pour la XVII<sup>e</sup>, son texte «&nbsp;{{< app-val "cit_sgg17_def" >}}&nbsp;» Il donne {{< app-val "sgg17_taux" >}}, sur {{< app-val "sgg17_n" >}} mesures. Le Sénat publie {{< app-val "s2425" >}} pour la session 2024-2025. Ces trois taux ne portent ni sur les mêmes lois, ni sur les mêmes mesures, ni à la même date&nbsp;: le tableau ci-dessous les range par définition, il ne les hiérarchise pas. Un taux d'application n'est interprétable qu'avec son périmètre, sa date d'arrêt des comptes et ses règles de comptage.

{{< app-tableau "taux" "La définition de chaque taux" >}}

## Le taux d'application des lois a-t-il progressé depuis 2002&nbsp;? {#serie-senat}

La série du Sénat ne permet pas de le dire d'un bout à l'autre. Les rapports du Sénat font apparaître {{< app-val "nsegments" >}} définitions successives depuis 2002-2003, qui diffèrent par la date d'arrêt des comptes, le champ des lois et le traitement des arrêtés et des mesures différées et éventuelles&nbsp;: les segments ne se lisent pas comme une seule série. Le Sénat lit pourtant une tendance par-delà la rupture de 2024-2025&nbsp;: «&nbsp;{{< app-val "cit_802_baisse" >}}&nbsp;». Sa série ne permet de confronter cette lecture que segment par segment&nbsp;: 2024-2025 relève d'une autre définition que les sessions précédentes. Sur le segment de même définition, de {{< app-val "sen5_seg_debut" >}} à {{< app-val "sen5_seg_fin" >}}, la série monte de {{< app-val "sen5_seg_debut_val" >}} à {{< app-val "sen5_max" >}} en {{< app-val "sen5_max_session" >}}, puis baisse jusqu'à {{< app-val "sen5_fin" >}}, ce qui confirme la baisse que lit le Sénat&nbsp;: cette baisse, qu'il date de 2018, part du plus haut point de sa propre série. Elle n'est toutefois pas ininterrompue&nbsp;: le taux remonte de {{< app-val "sen5_de" >}} en {{< app-val "sen5_session_de" >}} à {{< app-val "sen5_a" >}} en {{< app-val "sen5_session" >}}.

{{< figure-svg fichier="appliquer-serie" alt="Points par session de 2002-2003 à 2024-2025, regroupés en segments séparés par des ruptures de définition. Le premier segment, de 2002-2003 à 2008-2009, se situe nettement plus bas que les suivants. Les valeurs, leur document et leur définition sont dans le tableau sous la figure." >}}Taux d'application des lois du Sénat, tels que publiés. Les segments correspondent à des définitions différentes&nbsp;: ne pas les relier. Le cercle vide marque la valeur de 2019-2020 donnée par le rapport suivant.{{< /figure-svg >}}

{{< fig-actions id="serie" >}}

{{< app-tableau "serie" "Les valeurs, leur document et leur définition" >}}

Le dernier point du premier segment et le premier point retenu du suivant sont séparés par une rupture de définition&nbsp;: pour ne compter les mesures prises qu'à l'expiration du délai que s'impose le Gouvernement, le Sénat décale alors la période retenue. Pour 2024-2025, il publie un seul taux («&nbsp;{{< app-val "cit_802_66" >}}&nbsp;»), sur un volume de mesures bien moindre («&nbsp;{{< app-val "cit_802_394" >}}&nbsp;», dans le même tableau)&nbsp;; il place lui-même cette hausse dans un contexte de chute drastique du nombre de mesures prévues. Il précise en note&nbsp;: «&nbsp;{{< app-val "cit_802_note" >}}&nbsp;»

Les «&nbsp;+&nbsp;{{< app-val "plus4" >}}&nbsp;points&nbsp;» ne se lisent pas dans le tableau, qui donne {{< app-val "s2324" >}} pour 2023-2024&nbsp;: le Sénat compare à son taux de 2023-2024 hors mesures différées. Le rapport précédent l'indiquait&nbsp;: «&nbsp;{{< app-val "cit_2324_62" >}}&nbsp;».

Pour 2019-2020, les rapports donnent deux valeurs, celle du rapport de 2021 et celle du rapport suivant, de 2022, marquée d'un cercle vide sur la figure. Révision du chiffre ou autre variante du taux&nbsp;: les documents ne permettent pas de trancher, et la série garde les deux valeurs. La session 2009-2010 n'est pas retenue sur la figure, faute de date d'arrêt des comptes établie dans la phrase qui donne son taux. Deux valeurs pour une même session et une rupture de définition sont deux faits distincts&nbsp;: la série les garde l'un et l'autre.

<details class="repli"><summary>La rupture de définition et les deux valeurs de 2019-2020, mot pour mot</summary>

La rupture entre les deux premiers segments, selon le Sénat&nbsp;: «&nbsp;{{< app-val "cit_six_mois" >}}&nbsp;»

Pour 2019-2020, le rapport de 2021 écrit&nbsp;: «&nbsp;{{< app-val "cit_2020_62" >}}&nbsp;». Le suivant, consacré à 2020-2021, écrit&nbsp;: «&nbsp;{{< app-val "cit_2021_60" >}}&nbsp;», puis&nbsp;: «&nbsp;{{< app-val "cit_2021_62" >}}&nbsp;».

</details>

La France n'est pas seule à voter des lois qui attendent les actes de l'exécutif (Italie, Royaume-Uni, États-Unis), mais leurs comptes, de périmètres et de définitions différents, ne permettent pas de classer les pays&nbsp;; et le recours au juge n'achève pas toujours l'attente.

{{< confrontation-recherche verifie="2026-12-13" publie="oui" resume="la France n'est pas seule, et le juge n'y suffit pas toujours" >}}
**Ce que nous observons.** Les lois et les mesures qui attendent, en France, au relevé, et le délai de celles qui ont paru. La page ne mesure ni les causes d'un retard, ni la mise en œuvre d'une mesure parue.

**Ce qu'apportent les autres travaux.** La France n'est pas seule à voter des lois qui attendent les actes de l'exécutif&nbsp;: en Italie, la Chambre des députés comptait, au 1er&nbsp;novembre 2026, 592 actes d'application à adopter pour les lois et les actes ayant force de loi adoptés depuis 2018, dont 243 au-delà du délai que fixait la loi&nbsp;; au Royaume-Uni, la bibliothèque de la Chambre des lords relevait en 2022 que 480 lois votées de 1960 à 2020 avaient au moins une disposition qui n'était pas entièrement en vigueur&nbsp;; aux États-Unis, une étude relève que les agences fédérales ont tenu, de 1995 à 2014, moins d'une sur deux des échéances de réglementation fixées par le Congrès (Camera dei deputati, 2026&nbsp;; Dods, 2022&nbsp;; Atherley, 2015). Ces comptes n'ont ni le même périmètre ni la même définition, et ne permettent pas de classer les pays. Le Sénat attribue une partie des retards français aux consultations obligatoires, aux notifications exigées par l'Union européenne, à des contraintes opérationnelles invoquées par le Gouvernement et à l'articulation avec le droit existant&nbsp;; il les illustre par des cas, sans en mesurer le poids (Sénat, 2026).

**Ce qui fragilise cette lecture.** Le recours au juge, voie de droit que la page présente, n'achève pas toujours l'attente&nbsp;: selon le délégué du Conseil d'État à l'exécution des décisions de justice, un décret dont l'adoption avait été enjointe en 2017 n'était toujours pas pris en 2021, après que l'astreinte eut été liquidée (chiffrée et mise en paiement) à trois reprises (Trouilly, 2021). Une loi peut aussi attendre parce que le gouvernement y renonce sans le dire&nbsp;: en Angleterre, une réforme du financement de la dépendance votée en 2014 puis en 2022 n'est jamais entrée en vigueur, ce que deux politistes analysent comme un abandon délibéré (Needham et Burn, 2025)&nbsp;; ce cas unique ne dit rien de la fréquence de tels abandons en France.

**Ce qui reste ouvert.** Aucune étude lue ne pèse, pour la France, les causes des retards, ni ne mesure ce que deviennent les injonctions en général.

**Références lues**

- Sénat, *Bilan annuel de l'application des lois au 31 mars 2026*, rapport d'information n°&nbsp;802 (2025-2026), partie I.B.1.
- Trouilly, P., «&nbsp;L'exécution des décisions du juge administratif&nbsp;: état des lieux et évolutions récentes&nbsp;», 2021.
- Camera dei deputati, *I provvedimenti attuativi delle leggi*, suivi au 1er&nbsp;novembre 2026.
- Dods, H., «&nbsp;“Law but not law”&nbsp;», *In Focus*, House of Lords Library, 2022.
- Needham, C. et Burn, E., «&nbsp;‘Law but not law’: explaining unenacted policy as a type of policy failure&nbsp;», *Policy & Politics*, 53(2), 2025, p.&nbsp;273-295.
- Atherley, S., *Federal Agency Compliance with Congressional Regulatory Deadlines*, R Street Policy Study n°&nbsp;39, 2015.
{{< /confrontation-recherche >}}

## Ce que cette page ne dit pas {#limites}

Elle ne dit pas si une loi produit l'effet que visait la promesse. Elle ne mesure pas la qualité des décrets, ni leur conformité à la volonté du législateur, que le Sénat apprécie lui-même. Elle ne dit pas si une mesure parue tard était en retard sur sa date prévue, que l'échéancier ne donne que pour {{< app-val "P_date" >}} des {{< app-val "P" >}} mesures parues, ni pourquoi une mesure tarde. Elle met côte à côte les taux du Sénat et du Gouvernement avec leurs définitions, sans les hiérarchiser, et ne relie pas deux segments de la série du Sénat.

{{< appel-livre slug="un-president-peut-il-tenir-ses-promesses" sur="Après le vote" avis="non" >}}
Cette page compte ce qu'une loi attend encore après son vote. Le livre suit neuf promesses écrites, datées et signées, le long de la chaîne qui va de la décision à son résultat&nbsp;: ce qu'un président décide dans sa propre chaîne de pouvoir, ce qu'il doit faire voter, ce qu'il doit négocier, et ce qui ne dépendra jamais de lui. Il ne donne aucun conseil de vote.
{{< /appel-livre >}}

## Questions fréquentes {#questions-frequentes}

{{< faq-visible colonnes="2" >}}

## Sources {#sources}

<div class="paire">
<div>

**Baromètre de l'application des lois**, Assemblée nationale et LexImpact, à partir des échéanciers que tient le Secrétariat général du Gouvernement et que publie la DILA&nbsp;: fichiers des lois et des mesures, version du {{< app-val "releve" >}}.

</div>
<div>

**Sénat**, rapports annuels sur l'application des lois de 2012 à 2026, synthèses et communiqués de 2003 à 2011&nbsp;; le document et la page de chaque valeur et de chaque citation sont donnés dans le jeu de données.

</div>
</div>

**Secrétariat général du Gouvernement**, bilan semestriel de l'application des lois au 30&nbsp;juin 2026, lu sur Légifrance par navigateur le 5&nbsp;novembre 2026.

<div class="paire">
<div>

**Conseil d'État**, décisions du 27&nbsp;juillet 2005 (n°&nbsp;261694), du 29&nbsp;juin 2011 (n°&nbsp;343188), du 21&nbsp;janvier 2021 (n°&nbsp;429956), du 27&nbsp;mai 2021 (n°&nbsp;441660) et du 27&nbsp;septembre 2023 (n°&nbsp;471646), lues sur ArianeWeb.

</div>
<div>

**Constitution**, art.&nbsp;10, 13, 21, 22 et 61, et **code civil**, art.&nbsp;1er, lus sur Légifrance (API).

</div>
</div>

Les chiffres des comptes, des séries et des tableaux, les citations, les contrôles et les figures sont produits par un script unique, qui s'arrête si une donnée ne remplit plus les conditions dont dépendent les principales phrases. Chaque citation est vérifiée mot pour mot dans le document archivé dont elle est tirée&nbsp;: pages des rapports du Sénat, articles de la Constitution et du code civil, décisions du Conseil d'État&nbsp;; pour le bilan du Secrétariat général du Gouvernement, que Légifrance refuse aux scripts, dans un relevé de la page lue par navigateur, dont l'empreinte numérique (un code qui change si un seul caractère du texte change) est celle que le navigateur a calculée. Les comptes de lois et de mesures sont recalculés à partir des fichiers du baromètre&nbsp;; les taux du Sénat, transcrits dans le script, sont relus dans les pages archivées de ses rapports&nbsp;; le tri des observations «&nbsp;sans objet&nbsp;» suit des règles écrites dans le script. **Télécharger les données** (licence CC BY 4.0)&nbsp;: [CSV](/promesses_appliquer.csv), en format long&nbsp;; [JSON](/promesses_appliquer.json), avec les définitions, les règles du tri et le compte rendu des contrôles. La version du 12&nbsp;octobre 2026 de ce jeu de données est archivée sur Zenodo, avec les six autres de la même série et leur note de méthode, sous un identifiant permanent à citer&nbsp;: [doi:10.5281/zenodo.23307900](https://doi.org/10.5281/zenodo.23307900) (toutes versions&nbsp;: [doi:10.5281/zenodo.23212664](https://doi.org/10.5281/zenodo.23212664))&nbsp;; elle porte le bilan du Gouvernement au 31&nbsp;décembre 2025, et les ajouts et corrections faits depuis (bilan au 30&nbsp;juin 2026, répartition par commission, astreinte) n'y figurent pas encore.

{{< reutiliser figures="figures_appliquer" jeu="promesses_appliquer" sources="Assemblée nationale et LexImpact (échéanciers du Gouvernement publiés par la DILA), Sénat, Secrétariat général du Gouvernement, Conseil d'État, Légifrance" donnees="Le statut des lois et l'état de leurs mesures d'application par session, le tri des observations « sans objet », les lois d'application directe selon les deux sources et les taux publiés par le Sénat depuis 2002-2003 et par le Gouvernement dans son bilan au 30 juin 2026 ; le même contenu existe en CSV, en format long, lisible dans un tableur." >}}
Au {{< app-val "releve" >}}, selon le baromètre de l'application des lois, publié par l'Assemblée nationale, {{< app-val "L_att" >}} des {{< app-val "nlois" >}} lois promulguées d'octobre 2017 à septembre 2025, hors conventions, attendaient encore au moins une mesure&nbsp;; {{< app-val "L_tout" >}} les avaient toutes reçues, {{< app-val "L_dir" >}} étaient classées «&nbsp;sans mesure à prendre&nbsp;» et {{< app-val "L_se" >}} n'avait pas d'échéancier. Une mesure en attente n'est pas forcément en retard, mais le Conseil d'État exige que les mesures qu'implique nécessairement l'application de la loi soient prises dans un délai raisonnable, hors le cas où des engagements internationaux de la France s'y opposent. Les taux d'application du Sénat et du Gouvernement reposent sur des conventions de calcul différentes, et la série du Sénat sur {{< app-val "nsegments" >}} définitions successives depuis 2002-2003.
{{< /reutiliser >}}
