---
title: "Data centers : les gigawatts réservés annoncent-ils la consommation ?"
description: "En novembre 2025, les data centers avaient réservé {dtc.res_nov2025} GW de raccordement auprès de RTE, dont {dtc.st_2030} GW pour une mise en service à partir de 2030 ; ceux raccordés au réseau de RTE ont consommé près de {dtc.rpt_2025} TWh en 2025. Puissance réservée, calendrier, abandons et consommation, d'après les publications de RTE."
chapo: "En France, le chiffre qui circule est celui des réservations : {dtc.res_der} gigawatts sur le réseau de transport d'électricité de RTE en {dtc.mois_der}, contre environ {dtc.res_fin2024} à la fin de 2024. Mais une puissance réservée n'est pas une consommation. En novembre 2025, plus de la moitié des {dtc.res_nov2025} gigawatts alors réservés visaient une mise en service à partir de 2030 ; d'autres réservations ont déjà été abandonnées, et les data centers sur sites dédiés raccordés au réseau de transport ont consommé près de {dtc.rpt_2025} térawattheure en 2025."
date: 2026-10-27
lastmod: 2026-12-17
journal:  # révisions qui changent la lecture de la page
  - {date: 2026-12-17, texte: "Nouveau relevé de RTE : 21 GW réservés par les data centers en octobre 2026, soit 57 % des 37 GW réservés pour la consommation, au lieu de près de 18 GW en mai ; le relevé de mai reste dans la série, lu dans la version archivée de la page. La puissance réservée a environ quadruplé depuis la fin de 2024 (plus que triplé, au relevé de mai)."}
  - {date: 2026-11-13, texte: "Correction : la puissance des data centers déjà raccordés (800 MW) n'est plus datée de juin 2026, mois de mise à jour de la page de RTE, cette page ne disant pas quand la puissance a été mesurée (figure et texte alternatif) ; le chapô rapporte la part visant une mise en service à partir de 2030 aux gigawatts réservés en novembre 2025."}
  - {date: 2026-11-05, texte: "Précision : face aux 10 TWh de la page web de RTE, le Bilan prévisionnel donne aussi 5 à 10 TWh en 2024 en incluant les centres de données internes ; la page web ne précise pas son périmètre."}
  - {date: 2026-11-12, texte: "Reprise : les 18 GW rapportés au réseau de transport de RTE ; le recensement du SDES présenté comme un recoupement, non comme un contrôle indépendant ; les réservations multiples relevées par RTE pour l'ensemble des demandeurs ; les deux emplois de 20 % distingués (observation, hypothèse) ; condition et effets d'une suspension, selon RTE ; la lecture de RTE rattachée à ses textes ; une réservation garantit un accès dans les conditions de son contrat."}
og_title: "Data centers : les gigawatts réservés annoncent-ils la consommation ? — S. Lalut"
og_image: "images/og-data-centers.jpg"
og_image_alt: "Carte de partage : « Réservé n'est pas consommé » — puissance réservée par les data centers auprès de RTE et consommation des centres raccordés à son réseau (RTE)."
# Page née de l'arbitrage PRO-20261026-033434 (graphe G4, page de faits distincte de la notion de dette technologique).
# Fiche : docs/conception/data-centers-puissance-reservee.md. Aucun chiffre saisi : jetons {dtc.*} et shortcode dtc-val
# (scripts/update_data_centers.py : valeurs lues dans le texte de trois publications de RTE et du recensement du SDES, répartition mesurée sur une figure).
donnees: [data_centers]
dataset:  # JSON-LD Dataset (partials/schema-dataset-page.html) ; jetons résolus au build
  jeu: "data_centers"
  apropos: "puissance électrique réservée par les centres de données en France"
  nom: "Data centers en France : puissance de raccordement réservée auprès de RTE, répartition par statut et consommation d'électricité (publications de RTE, recensement du SDES)"
  description: "Puissance de raccordement réservée par les data centers auprès de RTE (quatre relevés depuis la fin de 2024), répartition de novembre 2025 par statut (raccordé, en travaux, mise en service 2025-2029 ou à partir de 2030, suspendu, abandonné) mesurée sur la figure 2.3 du Bilan prévisionnel 2025-2035, consommation mesurée et estimée, trajectoires de RTE pour 2030 et 2035 ; chaque valeur porte sa nature (lue dans le texte ou mesurée sur la figure) et sa source."
  couverture_temporelle: "2024/2035"
  couverture_spatiale: "France"
  variables:
    - {nom: "Puissance de raccordement réservée", unite: "GW", description: "centres de données, réseau public de transport"}
    - {nom: "Puissance réservée par statut", unite: "GW", description: "novembre 2025, mesurée sur la figure 2.3"}
    - {nom: "Consommation d'électricité", unite: "TWh par an", description: "mesurée, estimée, ou projetée dans les trajectoires de RTE"}
  sources:
    - "https://assets.rte-france.com/prod/public/2025-12/2025-12-23-bilan-previsionnel-2025-consommation.pdf"
    - "https://assets.rte-france.com/prod/public/2026-02/Bilan-electrique-2025-principaux-resultats.pdf"
    - "https://www.rte-france.com/bases-electricite/consommation-electricite/essor-data-centers-france"
    - "https://www.statistiques.developpement-durable.gouv.fr/la-consommation-delectricite-des-data-centers-en-2024"
  mots: ["data centers", "centres de données", "RTE", "raccordement", "puissance réservée", "consommation d'électricité", "intelligence artificielle", "Bilan prévisionnel", "file d'attente", "réseau électrique"]
  fichiers: ["data_centers.csv", "data_centers.json"]
faq:
  - question: "Quelle puissance les data centers ont-ils réservée sur le réseau de transport d'électricité ?"
    answer: "Selon RTE, les data centers avaient réservé {dtc.res_der} gigawatts sur son réseau de transport en {dtc.mois_der}, soit {dtc.part_der} % de la puissance réservée pour la consommation, contre près de {dtc.res_mai2026} GW en mai 2026 et environ {dtc.res_fin2024} GW à la fin de 2024. En novembre 2025, sur {dtc.res_nov2025} GW réservés, {dtc.st_2030} GW visaient une mise en service à partir de 2030 ; des réservations totalisant environ {dtc.st_abandon} GW avaient été abandonnées depuis 2023 (répartition et abandons mesurés sur une figure de RTE, au dixième de gigawatt près)."
  - question: "Combien d'électricité consomment les data centers en France ?"
    answer: "Les data centers sur sites dédiés raccordés au réseau de transport de RTE ont consommé près de {dtc.rpt_2025} TWh en 2025, contre {dtc.rpt_2024} TWh en 2024 ; ceux du réseau de distribution d'Enedis, {dtc.enedis_2024} TWh en 2024. RTE estime la consommation de l'ensemble des sites dédiés entre {dtc.sd_bas} et {dtc.sd_haut} TWh en 2024, et entre {dtc.int_bas} et {dtc.int_haut} TWh avec les centres de données internes des entreprises et des administrations ; ses deux trajectoires, qui sont des hypothèses, donnent {dtc.l2030} à {dtc.r2030} TWh en 2030 pour les sites dédiés."
  - question: "D'où viennent ces chiffres ?"
    answer: "De trois publications de RTE (Bilan prévisionnel 2025-2035, Bilan électrique 2025, page « Les data centers en chiffres clés ») et, comme recoupement, du recensement du SDES (juillet 2026), qui suit sa propre méthode mais tire en priorité ses données de consommation des bases d'Enedis et de RTE. Un script télécharge ces publications. Deux lectures se font dans une copie archivée : le relevé de mai 2026, que RTE a remplacé sur sa page par celui d'octobre, et le recensement du SDES quand son site est indisponible. Le script lit chaque valeur du jeu de données dans la phrase ou sur l'étiquette de figure qui la porte, mesure la répartition par statut sur une figure du Bilan prévisionnel, et s'arrête si une donnée ne remplit plus les conditions dont dépendent les principales phrases de la page. Les données sont téléchargeables en CSV et en JSON, sous licence CC BY 4.0."
ressource:  # index /ressources/ (layouts/ressources/list.html)
  accueil: 5  # ordre sur l'accueil (maquette du 04/11/2026, arbitrage PRO-20261104-181823)
  type: ["quantitatif"]  # protocole de la page (CLAUDE.md du site, « Production des ressources »)
  conception: "docs/conception/data-centers-puissance-reservee.md"  # fiche de conception (regle 12)
  refonte: "2026-11-12"  # page de données nouvelle : née refondue (relecture attestée du jour)
  bloc: "guides"
  livres: ["anthropie-ordre-ici-dette-ailleurs"]  # livre que la page prolonge (fiche du livre, « Ressources et données du livre »)
  rang: 47
  nature: "Publications de RTE relues et mesurées"
reperes:  # trois repères sous le chapô, à partir de 600 px de large (partials/reperes-page.html ; règle 17 du site,
  # reprise du style du 13/11/2026, test du premier écran, deux tours). Chacun reprend un résultat écrit dans sa section, avec sa
  # période. Nombres : jetons {dtc.*} ; périodes écrites en clair, comme dans le chapô (jeu transcrit : la période fait
  # partie du motif de lecture du générateur, qui s'arrête si RTE la change). La base de la part (13,9 GW au 1er novembre
  # 2025) est en gras : deux lecteurs sur trois appliquaient « plus de la moitié » au dernier total publié. Aucun repère
  # en TWh : posés côte à côte, GW et TWh invitaient la comparaison que la page interdit (la consommation est au chapô).
  - ancre: "reserve-consomme"
    fort: "{dtc.res_der} GW"
    texte: "de puissance de raccordement réservée par les data centers sur le réseau de transport d'électricité de RTE en {dtc.mois_der}, contre environ {dtc.res_fin2024} GW à la fin de 2024"
  - ancre: "calendrier"
    fort: "{dtc.st_2030} GW sur {dtc.actif_dc} GW"
    texte: "réservés par les data centers au {dtc.date_fig23} visaient une mise en service en 2030 ou après, soit plus de la moitié (mesure sur une figure de RTE)"
  - ancre: "calendrier"
    fort: "Environ {dtc.st_abandon} GW"
    texte: "de réservations de data centers abandonnées entre 2023 et le {dtc.date_fig23}, contre {dtc.st_raccorde} GW de projets effectivement raccordés sur la même période (mesure sur une figure de RTE)"
---

{{< reutiliser-ancre >}}

<p class="donnees-ligne"><span class="badge-donnees">Données mises à jour le {{< dtc-val "date_donnees" >}}</span> RTE, Bilan prévisionnel 2025-2035 (décembre 2025), Bilan électrique 2025 (février 2026) et page «&nbsp;Les data centers en chiffres clés&nbsp;» (chiffres {{< dtc-val "de_mois_der" >}})&nbsp;; SDES, recensement des data centers ({{< dtc-val "date_sdes" >}}). Valeurs lues dans le texte, répartition par statut mesurée sur une figure. Télécharger&nbsp;: <a href="/data_centers.csv">CSV</a> · <a href="/data_centers.json">JSON</a></p>

## Ce qui est réservé, ce qui est consommé {#reserve-consomme}

En {{< dtc-val "mois_der" >}}, selon RTE, gestionnaire du réseau de transport d'électricité, les data centers avaient réservé {{< dtc-val "res_der" >}}&nbsp;gigawatts (GW) de puissance de raccordement à son réseau, soit {{< dtc-val "part_der" >}}&nbsp;% des {{< dtc-val "tot_der" >}}&nbsp;GW réservés pour la consommation. Ils détenaient près de {{< dtc-val "res_mai2026" >}}&nbsp;GW en mai 2026, pour environ {{< dtc-val "projets_2026" >}}&nbsp;projets, et environ {{< dtc-val "res_fin2024" >}}&nbsp;GW fin 2024, pour une quarantaine&nbsp;: en moins de deux ans, la puissance réservée a environ quadruplé. Fin novembre 2025, les grands projets détenaient quelque {{< dtc-val "tot_nov2025" >}}&nbsp;GW de droits d'accès au réseau attribués par RTE, c'est-à-dire de puissance de raccordement réservée&nbsp;; les data centers en détenaient {{< dtc-val "res_nov2025" >}}&nbsp;GW, devant l'hydrogène ({{< dtc-val "tot_h2" >}}&nbsp;GW) et l'industrie ({{< dtc-val "tot_ind" >}}&nbsp;GW).

<div class="paire">
<div>

La consommation, elle, se compte en térawattheures (TWh). Les data centers sur sites dédiés raccordés au réseau de transport de RTE ont consommé {{< dtc-val "rpt_2024" >}}&nbsp;TWh en 2024 et près de {{< dtc-val "rpt_2025" >}}&nbsp;TWh en 2025&nbsp;; ceux du réseau de distribution d'Enedis, {{< dtc-val "enedis_2024" >}}&nbsp;TWh en 2024. RTE estime la consommation de l'ensemble des sites dédiés entre {{< dtc-val "sd_bas" >}} et {{< dtc-val "sd_haut" >}}&nbsp;TWh en 2024, et entre {{< dtc-val "int_bas" >}} et {{< dtc-val "int_haut" >}}&nbsp;TWh avec les centres de données internes des entreprises et des administrations.

</div>
<div>

Le service statistique du ministère de la Transition écologique (SDES) recense les centres eux-mêmes, mais tire en priorité leurs données de consommation des bases d'Enedis et de RTE. Il aboutit au même ordre de grandeur&nbsp;: {{< dtc-val "sdes_n" >}}&nbsp;centres de plus de 1&nbsp;GWh par an ont consommé près de {{< dtc-val "sdes_twh" >}}&nbsp;TWh en 2024, et l'ensemble est estimé entre {{< dtc-val "sdes_bas" >}} et {{< dtc-val "sdes_haut" >}}&nbsp;TWh. Les deux estimations ne portent pas exactement sur le même périmètre&nbsp;: elles se recoupent, sans se remplacer.

</div>
</div>

**Une puissance réservée n'est pas une consommation.** Une réservation garantit un accès au réseau, dans les conditions de son contrat et des règles de raccordement&nbsp;; elle ne garantit ni que le site sera construit, ni la date de sa mise en service, ni la puissance à laquelle il fonctionnera. La figure place les deux grandeurs l'une sous l'autre, chacune sur son échelle, sans calculer de rapport entre elles.

<div class="figure-lecture">
<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/data-centers-reserve-consomme-m.svg" width="300" height="1332">
    <img src="/img/data-centers-reserve-consomme.svg" alt="Deux panneaux. En haut, la puissance de raccordement réservée par les data centers auprès de RTE : environ {{< dtc-val "res_fin2024" >}} GW fin 2024, {{< dtc-val "res_nov2025" >}} GW en novembre 2025, dont {{< dtc-val "st_avant2030" >}} GW pour une mise en service avant 2030, {{< dtc-val "st_2030" >}} GW à partir de 2030 et {{< dtc-val "st_suspendu" >}} GW suspendu, près de {{< dtc-val "res_mai2026" >}} GW en mai 2026, {{< dtc-val "res_der" >}} GW en {{< dtc-val "mois_der" >}} ; {{< dtc-val "rac_gw" >}} GW de puissance cumulée déjà raccordée au réseau de RTE ({{< dtc-val "sites_rte" >}} sites), selon la page web de RTE, qui ne précise pas la date de mesure ; environ {{< dtc-val "st_abandon" >}} GW abandonné depuis 2023. En bas, la consommation : {{< dtc-val "rpt_2024" >}} TWh en 2024 et près de {{< dtc-val "rpt_2025" >}} TWh en 2025 sur le réseau de RTE, {{< dtc-val "sd_bas" >}} à {{< dtc-val "sd_haut" >}} TWh estimés pour l'ensemble des sites dédiés en 2024, {{< dtc-val "l2030" >}} à {{< dtc-val "r2030" >}} TWh en 2030 et {{< dtc-val "l2035" >}} à {{< dtc-val "r2035" >}} TWh en 2035 dans les trajectoires de décarbonation lente et rapide de RTE." width="720" height="676" loading="lazy">
  </picture>
  <figcaption>Puissance de raccordement réservée (GW) et consommation d'électricité (TWh par an) des data centers, d'après RTE&nbsp;; répartition de novembre 2025 mesurée sur la figure 2.3 du Bilan prévisionnel 2025-2035.</figcaption>
</figure>
<div class="figure-lecture__texte">
<div class="resultat-phrase">

**Le résultat en une phrase.** En novembre 2025, les data centers avaient réservé {{< dtc-val "res_nov2025" >}}&nbsp;GW de raccordement auprès de RTE, dont {{< dtc-val "st_2030" >}}&nbsp;GW pour une mise en service à partir de 2030&nbsp;; ceux raccordés au réseau de RTE ont consommé près de {{< dtc-val "rpt_2025" >}}&nbsp;TWh en 2025.

</div>
</div>
</div>

## Une réservation annonce-t-elle une consommation&nbsp;? {#calendrier}

Entre une réservation et une consommation, chaque étape a son incertitude&nbsp;: le projet doit être construit et raccordé&nbsp;; une fois raccordé, il n'appelle qu'une partie de la puissance réservée, et seulement après une montée en charge&nbsp;; c'est enfin la durée pendant laquelle cette puissance est appelée qui la convertit en térawattheures consommés.

Le chiffre des réservations se prête à deux lectures. La première y voit une consommation annoncée, et prochaine. La seconde y voit une option sur le réseau, dont une part se réalisera lentement et une autre jamais, sans que l'on sache dans quelle proportion&nbsp;: c'est celle de RTE, qui attribue ces réservations et prévient que les demandes de raccordement ne se concrétiseront pas toutes. Elle n'est pas neutre pour autant&nbsp;: RTE en tire argument pour réformer la file d'attente des raccordements.

<div class="paire">
<div>

Les réservations elles-mêmes permettent de départager les deux lectures sur un point&nbsp;: le calendrier. Au {{< dtc-val "date_fig23" >}}, les gigawatts réservés par les data centers se répartissaient ainsi (mesure sur une figure de RTE, au dixième de gigawatt près)&nbsp;: en travaux, {{< dtc-val "st_travaux" >}}&nbsp;GW&nbsp;; signés pour une mise en service entre 2025 et 2029, {{< dtc-val "st_2529" >}}&nbsp;GW&nbsp;; pour une mise en service à partir de 2030, {{< dtc-val "st_2030" >}}&nbsp;GW&nbsp;; suspendus, {{< dtc-val "st_suspendu" >}}&nbsp;GW.

</div>
<div>

Plus de la moitié de la puissance réservée visait donc 2030 ou après. Et depuis 2023, des réservations totalisant environ {{< dtc-val "st_abandon" >}}&nbsp;GW avaient été abandonnées, contre {{< dtc-val "st_raccorde" >}}&nbsp;GW de projets effectivement raccordés. D'après la page web de RTE, qui ne dit pas quand la mesure a été faite, les {{< dtc-val "sites_rte" >}}&nbsp;data centers directement raccordés à son réseau, quelle que soit la date de leur raccordement, totalisent {{< dtc-val "rac_mw" >}}&nbsp;mégawatts.

</div>
</div>

Trois mécanismes, relevés dans le Bilan prévisionnel et sur la page web de RTE, séparent la réservation de la consommation.

<div class="liste-cartes">

1. **Sur l'ensemble des demandes de raccordement, et pas seulement celles des data centers**, RTE observe que certains développeurs se sont parfois assuré un accès au réseau en plusieurs points pour des projets en réalité similaires.
2. **Les sites montent en charge lentement**&nbsp;: selon les principaux opérateurs, cités par RTE, il faut {{< dtc-val "montee" >}} pour atteindre environ {{< dtc-val "montee_pct" >}}&nbsp;% de la puissance demandée, car les serveurs, très coûteux, ne sont installés qu'au rythme des usages.
3. **La puissance appelée reste inférieure à la puissance de raccordement**&nbsp;: RTE constate que les data centers raccordés à son réseau depuis deux à trois ans n'utilisent pour l'instant, en moyenne, que {{< dtc-val "util_obs" >}}&nbsp;% de la puissance qu'ils ont demandée.

</div>

**La figure ci-dessus précise un calendrier, pas un volume.** Elle montre que la puissance réservée ne se traduit ni immédiatement ni intégralement en consommation&nbsp;; elle ne dit pas quelle part se réalisera d'ici 2035.

## Ce que RTE projette {#trajectoires}

<div class="paire">
<div>

Dans son Bilan prévisionnel 2025-2035, RTE retient deux trajectoires pour la consommation des data centers sur sites dédiés&nbsp;: {{< dtc-val "l2030" >}} à {{< dtc-val "r2030" >}}&nbsp;TWh en 2030, {{< dtc-val "l2035" >}} à {{< dtc-val "r2035" >}}&nbsp;TWh en 2035. La plus haute suppose qu'environ {{< dtc-val "concret_r" >}}&nbsp;% des projets ayant demandé un raccordement au réseau de transport pour une mise en service avant 2030 se concrétisent ({{< dtc-val "concret_r_gw" >}}&nbsp;GW), et que ces sites utilisent en moyenne {{< dtc-val "util_2030" >}}&nbsp;% de leur puissance de raccordement à cet horizon&nbsp;; la plus basse, une concrétisation d'environ {{< dtc-val "concret_l" >}}&nbsp;%. Ce sont des hypothèses, non des mesures.

</div>
<div>

RTE donne lui-même l'ordre de grandeur de ce que ces hypothèses écartent&nbsp;: si l'ensemble des quelque {{< dtc-val "tot_nov2025" >}}&nbsp;GW réservés par les grands projets, data centers, hydrogène et industrie confondus, fonctionnait à pleine puissance toute l'année, la consommation atteindrait théoriquement environ {{< dtc-val "theo_twh" >}}&nbsp;TWh, «&nbsp;un niveau sans commune mesure&nbsp;» avec ses hypothèses.

</div>
</div>

<div class="paire">
<div>

Les publications de RTE ne donnent pas toutes les mêmes chiffres. Sa page «&nbsp;Les data centers en chiffres clés&nbsp;» attribue au même Bilan prévisionnel une consommation de {{< dtc-val "w30_bas" >}} à {{< dtc-val "w30_haut" >}}&nbsp;TWh en 2030 et de {{< dtc-val "w35_bas" >}} à {{< dtc-val "w35_haut" >}}&nbsp;TWh en 2035 «&nbsp;dans une trajectoire de décarbonation rapide&nbsp;»&nbsp;; elle estime ailleurs, sans renvoyer au Bilan prévisionnel, la consommation actuelle des data centers à environ {{< dtc-val "web_conso" >}}&nbsp;TWh.

</div>
<div>

Le document publié donne {{< dtc-val "r2030" >}}&nbsp;TWh en 2030 et {{< dtc-val "r2035" >}}&nbsp;TWh en 2035 pour cette trajectoire&nbsp;; pour 2024, il donne {{< dtc-val "sd_bas" >}} à {{< dtc-val "sd_haut" >}}&nbsp;TWh pour les sites dédiés, et {{< dtc-val "int_bas" >}} à {{< dtc-val "int_haut" >}}&nbsp;TWh en y ajoutant les centres de données internes. La page web ne dit pas si ses {{< dtc-val "web_conso" >}}&nbsp;TWh couvrent les seuls sites dédiés ou aussi les centres internes, et n'explique pas l'écart entre ses chiffres de trajectoire et ceux du document publié. La présente page suit le document publié.

</div>
</div>

## Une réservation engage-t-elle déjà la collectivité&nbsp;? {#engagement}

<div class="paire">
<div>

Pas encore de façon irréversible. À la demande de son titulaire, typiquement quand l'obtention des autorisations réglementaires du projet pose difficulté, une réservation peut faire l'objet d'une suspension d'un an, reconductible une fois&nbsp;: la puissance reste garantie, mais, selon RTE, les conditions financières et de délai ne sont plus valables et peuvent être revues si le projet est relancé. Une réservation peut aussi être abandonnée&nbsp;: entre 2023 et le {{< dtc-val "date_fig23" >}}, des réservations de data centers totalisant environ {{< dtc-val "st_abandon" >}}&nbsp;GW l'ont été.

</div>
<div>

Ce qui pourrait engager durablement la collectivité se trouve ailleurs&nbsp;: dans les ouvrages de réseau construits pour accueillir ces sites, et dans la façon dont ces ouvrages sont financés. Cette page ne les mesure pas. RTE juge d'ailleurs le système actuel de réservation «&nbsp;peu engageant&nbsp;» pour les porteurs de projet&nbsp;: fondé sur le principe du «&nbsp;premier arrivé, premier servi&nbsp;», il peut, dans certaines zones, retarder ou bloquer le raccordement d'autres projets&nbsp;; RTE a annoncé une réforme fondée plutôt sur celui du «&nbsp;premier prêt, premier servi&nbsp;».

</div>
</div>

## Ce que ces données ne disent pas {#limites}

- **Un producteur principal, partie prenante.** Toutes les valeurs viennent de RTE, sauf celles du recensement du SDES, cité comme recoupement&nbsp;; RTE attribue les réservations et en réforme la file d'attente&nbsp;; la consommation des data centers raccordés au réseau de distribution est reprise de RTE, non lue chez Enedis.
- **Deux grandeurs qui ne se comparent pas.** Une puissance réservée (GW) n'est ni une puissance appelée ni une consommation (TWh)&nbsp;; aucun rapport n'est calculé entre elles. De même, le taux de {{< dtc-val "util_obs" >}}&nbsp;% observé par RTE porte sur les sites raccordés depuis deux à trois ans&nbsp;; celui de {{< dtc-val "util_2030" >}}&nbsp;% de la trajectoire haute pour 2030 est une hypothèse.
- **Une répartition mesurée sur une figure.** La répartition par statut au {{< dtc-val "date_fig23" >}} est lue sur la figure 2.3 du Bilan prévisionnel, à 0,1&nbsp;GW près&nbsp;; le total de {{< dtc-val "res_nov2025" >}}&nbsp;GW est daté de fin novembre. La somme mesurée, {{< dtc-val "actif_dc" >}}&nbsp;GW, le retrouve à 0,1&nbsp;GW près.
- **Des trajectoires, pas des prévisions.** Elles reposent sur des taux de concrétisation et d'utilisation supposés.
- **Ni l'eau, ni le foncier, ni les coûts de réseau** ne sont mesurés ici.

<aside class="encadre">

**Une lecture de l'auteur, non testée ici.** L'économiste Stéphane Lalut appelle [dette technologique](/dette-technologique/) le coût des infrastructures numériques converti en engagements que d'autres porteront (*working paper* [AWP-06](/awp/awp-06/)). Les chiffres de cette page montrent qu'une réservation reste révocable par son titulaire&nbsp;; ils ne mesurent ni ce qu'elle peut déjà faire porter à d'autres projets, en retardant leur raccordement, ni les engagements qui en feraient une telle dette.

</aside>

{{< aller-plus-loin pages="/intelligence-artificielle-et-societe" nature="cible" >}}

{{< appel-livre slug="anthropie-ordre-ici-dette-ailleurs" sur="Pour prolonger la question" avis="non" >}}
*ANTHROPIE — Ordre ici. Dette ailleurs* suit, sur la longue durée, ce qu'engage chaque ordre construit, et qui en porte la charge.
{{< /appel-livre >}}

## Questions fréquentes {#questions-frequentes}

{{< faq-visible >}}

## Sources {#sources}

- RTE, [*Bilan prévisionnel 2025-2035, La consommation d'électricité*](https://assets.rte-france.com/prod/public/2025-12/2025-12-23-bilan-previsionnel-2025-consommation.pdf) (décembre 2025)&nbsp;: sections 2.1.3 (réservations, abattements, consommation théorique, suspension des réservations, réforme du raccordement) et 2.5 (consommation des centres de données, trajectoires, hypothèses)&nbsp;; figure 2.3 (répartition des réservations par statut, mesurée par script) et figure 2.10 (trajectoires).
- RTE, [*Bilan électrique 2025, principaux résultats*](https://assets.rte-france.com/prod/public/2026-02/Bilan-electrique-2025-principaux-resultats.pdf) (février 2026)&nbsp;: droits d'accès par secteur fin novembre 2025, consommation des centres de données raccordés au réseau de transport et au réseau de distribution d'Enedis.
- RTE, [«&nbsp;Les data centers en chiffres clés&nbsp;»](https://www.rte-france.com/bases-electricite/consommation-electricite/essor-data-centers-france), page lue avec ses chiffres {{< dtc-val "de_mois_der" >}}, et [version archivée](https://web.archive.org/web/20261123094614/https://www.rte-france.com/bases-electricite/consommation-electricite/essor-data-centers-france) pour ceux de mai 2026&nbsp;: réservations de fin 2024, de mai 2026 et du dernier relevé, sites raccordés, taux d'utilisation observé, durée de montée en charge, projections citées.
- SDES, [«&nbsp;La consommation d'électricité des data centers en 2024&nbsp;»](https://www.statistiques.developpement-durable.gouv.fr/la-consommation-delectricite-des-data-centers-en-2024) ({{< dtc-val "date_sdes" >}})&nbsp;: recensement des centres de plus de 1&nbsp;GWh et estimation de l'ensemble, recoupement des chiffres de RTE (le SDES tire en priorité ses données de consommation des bases d'Enedis et de RTE).

{{< reutiliser figures="figures_data_centers" jeu="data_centers" sources="RTE et SDES" donnees="Puissance réservée par les data centers (quatre relevés depuis la fin de 2024), répartition de novembre 2025 par statut, consommation mesurée, estimée et projetée ; pour chaque valeur, sa nature (lue dans le texte ou mesurée sur la figure) et sa source, en CSV au format long." >}}
En novembre 2025, les data centers avaient réservé {{< dtc-val "res_nov2025" >}} GW de raccordement auprès de RTE, dont {{< dtc-val "st_2030" >}} GW pour une mise en service à partir de 2030, et des réservations totalisant environ {{< dtc-val "st_abandon" >}} GW avaient été abandonnées depuis 2023 (répartition et abandons mesurés sur une figure de RTE). Les data centers raccordés au réseau de RTE ont consommé près de {{< dtc-val "rpt_2025" >}} TWh en 2025. Les deux trajectoires de RTE, qui sont des hypothèses, donnent {{< dtc-val "l2030" >}} à {{< dtc-val "r2030" >}} TWh en 2030 pour l'ensemble des sites dédiés.
{{< /reutiliser >}}
