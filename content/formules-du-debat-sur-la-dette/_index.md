---
title: "Dette publique : que prouvent les chiffres du débat politique ?"
description: "Onze cas chiffrés de la séance de l'Assemblée nationale du 8 septembre 2025, confrontés aux données disponibles ce jour-là. Beaucoup de montants résistent à la vérification, mais changer la date, le périmètre ou l'unité revient souvent à poser une autre question. Un chiffre peut être exact sans que la conclusion qu'on en tire soit démontrée."
chapo: "Les intérêts de la dette dépassent-ils les dépenses d'éducation ? Un déficit de 3 % suffit-il à stabiliser la dette ? Les baisses d'impôt expliquent-elles sa hausse ? Le 8 septembre 2025, à l'Assemblée nationale, le Premier ministre et la plupart des groupes invoquent les chiffres de la dette. Onze cas sont confrontés aux données disponibles ce jour-là, puis aux comptes révisés. Beaucoup de montants résistent à la vérification. Mais changer la date, le périmètre ou l'unité revient souvent à poser une autre question, qui appelle une autre réponse. Un chiffre peut être exact sans que la conclusion qu'on en tire soit démontrée. Dans les textes de campagne des candidats à l'élection présidentielle de 2027, passés aux mêmes tests, les mêmes difficultés de mesure réapparaissent."
date: 2026-11-02
lastmod: 2026-11-27
journal:  # révisions qui changent la lecture de la page (partials/page-date-visible.html affiche la plus récente)
  - {date: 2026-11-27, texte: "Section du livre : ce que l'édition du 27 novembre 2026 a repris des affirmations testées (L1, L3, L5, L11) ; les verdicts restent ceux de l'édition du 17 octobre. Nouveau titre et chapô ouvert sur trois questions ; deux repères ; les six questions suivent désormais les onze cas ; règles de classement publiées ; le ratio de dette de 2024 du cas des 3 % est désormais celui publié en mai 2025, connu le jour de la séance (113,2 %, seuil d'environ 2,72 %). Après comparaison à l'aveugle : la phrase de Paul Christophe parle de « charge », non de dette ; à ce seuil, 3 % stabilisent le ratio et le font baisser au-delà, et la croissance de 2024 ne dit rien de celle de 2029 ; les intérêts cités par le Premier ministre sont des projections de la Cour des comptes, fidèlement reprises."}
  - {date: 2026-11-17, texte: "Reprise : sources relues, comparaison à l'aveugle des versions et vérification contradictoire. Les onze cas forment une étude de cas, non un échantillon ; le codage automatique ne dit ni l'absence d'un biais commun ni la validité des catégories ; le livre analyse des formules de ce type, non ces citations-là ; corrections d'exactitude des deux relectures (P0 et P1)."}
og_title: "Dette publique : que prouvent les chiffres du débat politique ? — S. Lalut"
og_image: "images/og-dette-formules.jpg"
og_image_alt: "Carte de partage : « Onze formules du débat sur la dette, à l'épreuve » — écart mensuel entre les taux à dix ans de la France et de la Grèce, de janvier 2024 à 2026, négatif jusqu'en juin 2025, positif le mois de la séance du 8 septembre 2025."
# Prolongement du dossier dette, créé le 02/11/2026 (fiche : docs/conception/formules-du-debat-sur-la-dette.md).
# Recherche : D:\PRO\06_PROMOTION\PLAN_SUJETS_LIVRES_2026-11\FORMULES_DETTE\ (inventaire de 387 énoncés codé deux fois et
# arbitré par un tiers ; fiches de test ; grille de tolérances ; millésime de septembre 2025 ; trois contre-expertises
# arbitrées). Architecture : trois niveaux (mesurer, expliquer, conclure), ouverture sur F4 (arbitrage de phase B, 02/11).
# Aucun chiffre saisi : jetons {form.*} et shortcode form-val (scripts/update_dette_formules.py) ; les nombres entre
# guillemets sont ceux des orateurs, cités au compte rendu.
donnees: [dette_formules]
dataset:
  jeu: "dette_formules"
  nom: "Onze formules du débat sur la dette (Assemblée nationale, 8 septembre 2025) confrontées aux séries officielles"
  description: "Pour onze formules chiffrées de la séance du 8 septembre 2025 : la question qu'elles posent, le verdict sur cette question, la question voisine qui change le verdict et la qualification de la conclusion tirée. Séries jointes : solde des administrations publiques depuis 1949 (Insee), déficit et variation de la dette 1996-2025, fenêtres des dépenses et des recettes (comptes de mai 2025 et comptes révisés), hausse de la dette par mandat, rendements à dix ans mensuels de la France, de la Grèce et de l'Allemagne (Eurostat) et au jour (Banque de France, Banque de Grèce), intérêts et dépense d'enseignement selon trois périmètres, prévisions de charge d'intérêts (Cour des comptes, Gouvernement), comptes de l'inventaire de la séance ; pour les textes de campagne des candidats à l'élection présidentielle de 2027, comptes par registre et énoncés chiffrés testés à la date de leur texte, avec l'adresse et l'empreinte de chaque pièce."
  couverture_temporelle: "1949/2026"
  couverture_spatiale: "France"
  variables:
    - {nom: "Verdict par formule", unite: "texte", description: "question posée, verdict, autre question, qualification de la conclusion"}
    - {nom: "Écart de rendement à dix ans France moins Grèce", unite: "point de pourcentage", description: "moyennes mensuelles, Eurostat"}
    - {nom: "Capacité ou besoin de financement des administrations publiques", unite: "milliards d'euros et % du PIB", description: "annuel depuis 1949, Insee"}
    - {nom: "Hausse de la dette de Maastricht", unite: "milliards d'euros", description: "selon la date de départ, au 8 septembre 2025 et révisée"}
  sources:
    - "https://www.assemblee-nationale.fr/dyn/17/comptes-rendus/seance"
    - "https://www.insee.fr/fr/statistiques/2381402"
    - "https://ec.europa.eu/eurostat/databrowser/view/irt_lt_mcby_m/default/table?lang=fr"
    - "https://www.ccomptes.fr/fr/publications/la-situation-des-finances-publiques-debut-2025"
    - "https://www.banque-france.fr/fr/statistiques/taux-et-cours"
  mots: ["dette publique", "débat public", "vérification des faits", "déficit public", "charge de la dette", "taux d'intérêt", "Grèce", "Assemblée nationale", "François Bayrou"]
  fichiers: ["dette_formules.csv", "dette_formules.json"]
faq:
  - question: "Les chiffres cités à l'Assemblée le 8 septembre 2025 étaient-ils faux ?"
    answer: "Les montants sont souvent exacts ou proches des références disponibles : plus de 1 000 milliards de dette en plus depuis 2017, pas de budget en équilibre depuis cinquante et un ans, des taux supérieurs à ceux de la Grèce. Cela ne rend pas automatiquement exactes les propositions qu'ils servent : le verdict change souvent avec la date, l'unité, le périmètre ou l'année, et la conclusion qu'on en tire demande d'autres preuves. Une seule erreur de définition est établie : le service de la dette défini avec le remboursement du capital, puis chiffré sans lui."
  - question: "La France empruntait-elle plus cher que la Grèce en septembre 2025 ?"
    answer: "Oui. Le jour de la séance, le 8 septembre 2025, la France empruntait à dix ans à {form.f8_tec8} % (Banque de France) et la Grèce à {form.f8_hdat8} % (Banque de Grèce). Le 4 septembre, la Banque de Grèce, avec la même mesure pour les deux pays, donnait {form.f8_j4_fr} % contre {form.f8_j4_gr} %. La France était passée au-dessus en {form.f8_premier}, en moyenne mensuelle ; la Grèce l'a de nouveau dépassée {form.f8_dessous}. Le prix du marché ne dit pas, à lui seul, qu'un pays est plus fragile que l'autre."
  - question: "Un déficit de 3 % arrête-t-il la hausse de la dette ?"
    answer: "Pas en euros : un déficit de 3 % représente un besoin de financement d'environ {form.f16_eur} milliards d'euros par an, qui s'ajoute à la dette aux ajustements flux-stock près. En pourcentage du PIB, sans écart entre déficit et hausse de la dette, il stabilise le ratio si la croissance nominale atteint un seuil, environ {form.f16_seuil24} % avec le ratio de 2024 connu le jour de la séance, et le fait baisser au-delà. La croissance a dépassé ce seuil en 2024 ({form.f16_g24} % dans les comptes actuels), pas en 2025 ({form.f16_g25} %, connu après la séance, pour un seuil de {form.f16_seuil} % au ratio de 2025) ; rien ne dit ce qu'elle sera en 2029. En juillet 2025, la Cour des comptes avertissait que revenir sous 3 % ne suffirait pas, à lui seul, à garantir la soutenabilité de la dette."
  - question: "Quel est le lien avec le livre Dette publique : qui paie vraiment ?"
    answer: "Le chapitre 9 du livre analyse par le langage des formules de ce type : qui parle, avec quel droit, en fermant quelles possibilités. Cette page confronte aux comptes celles de la séance du 8 septembre 2025. Le livre a été soumis aux mêmes tests : ses grandeurs centrales tiennent, certains passages du chiffre à la cause ne sont pas établis."
ressource:  # index /ressources/ (layouts/ressources/list.html)
  type: ["explicatif-causal", "quantitatif"]
  conception: "docs/conception/formules-du-debat-sur-la-dette.md"  # fiche de conception (règle 12)
  refonte: "2026-11-02"  # page de données nouvelle : née refondue (relecture attestée du jour)
  bloc: "dette"
  livres: ["dette-publique-qui-paie-vraiment"]
  rang: 50
  nature: "Confrontation d'énoncés publics aux séries officielles (Assemblée nationale, Insee, Eurostat, Cour des comptes)"
  prolongement: true
reperes:  # deux résultats, chacun écrit dans sa section avec sa date (règle 17 ; passe de forme du 27/11/2026,
  # arbitrage ENTRANTE_2026-11-27 : la question et le résultat d'abord, jamais le volume du corpus). Jetons {form.*}.
  - ancre: "interets-education"
    fort: "{form.f4_r} %"
    texte: "de la dépense d'enseignement : les intérêts de l'ensemble des administrations publiques en {form.f4_an}. Pour le seul budget de l'État, hors pensions, le rapport équivalent vaut {form.f4_r_etat} % en loi de finances pour 2025 : le périmètre décide de la réponse"
  - ancre: "mesurer"
    fort: "Environ {form.f16_eur} milliards"
    texte: "d'euros : ce qu'un déficit de 3 % du PIB (PIB de 2024) ajoute à peu près chaque année à la dette. En part du PIB, il peut l'empêcher de monter, mais seulement si la croissance est assez forte : une condition que la phrase du Premier ministre ne nomme pas"
dossier_dette: prolongement
dossier_dette_titre: "Que prouvent les chiffres du débat ?"
dossier_dette_role: "8 septembre 2025, onze formules"
dossier_dette_titre_en: "What do the debate's figures prove?"
dossier_dette_role_en: "8 September 2025, eleven claims"
---

{{< dossier-dette volet="prolongement" >}}

{{< reutiliser-ancre >}}

<p class="donnees-ligne"><span class="badge-donnees">Calcul du&nbsp;: {{< form-val "date_donnees" >}}</span> Compte rendu intégral de la séance du 8&nbsp;septembre 2025 (Assemblée nationale)&nbsp;; comptes des administrations publiques (Insee, Eurostat)&nbsp;; taux à dix ans (Eurostat, Banque de France, Banque de Grèce)&nbsp;; Cour des comptes, Gouvernement, Sénat. Télécharger&nbsp;: <a href="/dette_formules.csv">CSV</a> · <a href="/dette_formules.json">JSON</a> · <a href="#sources">méthode</a></p>

## Plus d'argent pour les intérêts que pour l'éducation&nbsp;? {#interets-education}

<div class="paire">
<div>

Le 15&nbsp;juillet 2025, le gouvernement présente au Parlement le plafond des dépenses de l'année suivante. Page&nbsp;3, une phrase&nbsp;: la dette entraîne «&nbsp;une charge de la dette toutes administrations publiques confondues de plus de 66&nbsp;Md€ et qui dépasse aujourd'hui le budget du ministère de l'éducation nationale&nbsp;». Huit semaines plus tard, à la tribune de l'Assemblée, Laurent Wauquiez (Droite républicaine) en fait une prévision&nbsp;: «&nbsp;À ce rythme, nous allons bientôt dépenser plus pour payer les intérêts de la dette que pour former nos enfants.&nbsp;»

</div>
<div>

Les montants de la phrase du gouvernement sont conformes aux prévisions du moment, et elle nomme ses deux périmètres. Elle compare pourtant deux choses qui n'ont pas la même taille&nbsp;: les intérêts payés par **toutes** les administrations publiques (l'État, la sécurité sociale, les collectivités) et le budget d'**un** ministère de l'État. La comparaison n'est pas homogène. Elle ne permet donc pas, sans changer de question, d'affirmer que la France dépense plus en intérêts que pour l'éducation.

</div>
</div>

Mesurée chaque fois au même périmètre, la comparaison donne deux réponses. Pour l'ensemble des administrations publiques, les deux dépenses ne sont pas près de se croiser&nbsp;: en {{< form-val "f4_an" >}}, les intérêts représentaient {{< form-val "f4_r" >}}&nbsp;% de la dépense d'enseignement ({{< form-val "f4_int" >}} milliards d'euros contre {{< form-val "f4_ens" >}}). La trajectoire que reprend la Cour des comptes porte les intérêts à {{< form-val "f4_cour29" >}}&nbsp;milliards en 2029&nbsp;: c'est encore moins que la dépense d'enseignement de {{< form-val "f4_an" >}}, et un croisement demanderait en outre que celle-ci baisse. Pour l'État seul, l'écart se resserre. En loi de finances pour 2025, sa charge de la dette valait {{< form-val "f4_r_etat" >}}&nbsp;% des crédits de la mission «&nbsp;Enseignement scolaire&nbsp;», hors pensions. Et le même rapport de juillet plafonnait pour 2026 la mission budgétaire qui porte la charge de la dette à {{< form-val "f4_ef26" >}}&nbsp;milliards, contre {{< form-val "f4_es26" >}} pour l'enseignement scolaire. Pensions des enseignants comprises, la charge de la dette de l'État représente, en 2025, {{< form-val "f4_r_pens" >}}&nbsp;% des crédits de l'enseignement scolaire.

**«&nbsp;Bientôt&nbsp;» est donc plausible pour le budget de l'État hors pensions, pas pour la dépense publique d'éducation.** La formule était défendable, et son périmètre décidait de tout. Qu'une comparaison soit mal construite ne dit pas que les intérêts ne pèsent pas sur les marges du budget&nbsp;: ils y pèsent, mais cette comparaison ne permet pas de le mesurer. Les onze formules examinées ici, prononcées le même jour par le Premier ministre et des orateurs de six groupes, du camp qui soutient le gouvernement comme de l'opposition, suivent presque toutes ce schéma.

<div class="figure-lecture">
<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/dette-formules-grille-m.svg" width="300" height="2740">
    <img src="/img/dette-formules-grille.svg" alt="Tableau de onze formules prononcées le 8 septembre 2025, en trois groupes (mesurer, expliquer, conclure) : pour chacune, l'orateur, le verdict sur la question qu'elle pose, ce qui change si l'on pose une autre question, et la qualification de la conclusion tirée. Par exemple : pas de budget en équilibre depuis 1974, exact ; taux supérieurs à ceux de la Grèce, exact le jour même, {{< form-val "f8_tec8" >}} % contre {{< form-val "f8_hdat8" >}} % le 8 septembre 2025 ; plus de 1 000 milliards de dette en plus depuis 2017, exact sous toutes les variantes testées ; la charge augmente de 18 millions par heure, sous-estimé si cette charge est la dette ({{< form-val "f5_hausse" >}})." width="720" height="897" loading="lazy">
  </picture>
  <figcaption>Une ligne par formule, aucune case «&nbsp;vrai&nbsp;» ou «&nbsp;faux&nbsp;»&nbsp;: le verdict sur la question posée, puis la question voisine qui le change (calcul de l'auteur&nbsp;; Assemblée nationale, Insee, Eurostat, Cour des comptes, Gouvernement, Sénat, Banque de France, Banque de Grèce).</figcaption>
</figure>
<div class="figure-lecture__texte">
<div class="resultat-phrase">

**Le résultat en une phrase.** Sur onze cas chiffrés de la séance du 8&nbsp;septembre 2025, un seul montant reste exact sous toutes les variantes testées («&nbsp;plus de 1&nbsp;000 milliards de dette en plus&nbsp;» depuis 2017), un seul repose sur une erreur de définition établie, et pour les autres la réponse change avec la date, l'unité, le périmètre ou l'année retenus, ce qui revient souvent à poser une autre question, sans infirmer la réponse à la première&nbsp;; aucune des conclusions qu'on en tire n'est démontrée par le chiffre.

</div>

Ces onze cas, retenus parmi dix-huit formules relevées avant les calculs, forment une étude de cas, non un échantillon&nbsp;: aucune proportion n'en est étendue au débat.

Chaque formule fait quatre pas, et chacun demande sa preuve&nbsp;: une **grandeur** vérifiable (67&nbsp;milliards d'intérêts, 3&nbsp;% de déficit)&nbsp;; un **cadrage** choisi (la période, l'unité, le périmètre, la définition)&nbsp;; une **explication** («&nbsp;c'est la conséquence de…&nbsp;»)&nbsp;; une **conclusion** («&nbsp;nous n'avons pas le choix&nbsp;», «&nbsp;il faut faire autrement&nbsp;»). Le chiffre acquiert une autorité qui passe, sans preuve suffisante, au pas suivant. Le tableau suit cet ordre en trois temps&nbsp;: **mesurer**, ce que les chiffres tranchent souvent&nbsp;; **expliquer**, rarement&nbsp;; **conclure**, jamais seuls.
</div>
</div>

## Mesurer&nbsp;: la même grandeur, d'autres questions {#mesurer}

**«&nbsp;La France n'a pas connu de budget en équilibre depuis cinquante et un ans&nbsp;»** (François Bayrou, Premier ministre). Exact&nbsp;: le dernier excédent des administrations publiques, l'État compris, date de {{< form-val "f1_an" >}}, {{< form-val "f1_exc" >}}&nbsp;milliard d'euros, et chaque année depuis {{< form-val "f1_an1" >}} est en déficit (Insee, série depuis 1949). La formule tient à la question qu'elle pose, le solde total. Hors intérêts, le solde a été positif {{< form-val "f1_prim_l" >}}&nbsp;années depuis 1995, de {{< form-val "f1_prim" >}}&nbsp;: «&nbsp;nous dépensons plus […] que nos ressources&nbsp;» dépend donc de ce qu'on range dans les dépenses.

**«&nbsp;Un euro de déficit, c'est un euro de dette supplémentaire&nbsp;»** (François Bayrou). L'égalité ne vaut que si l'on met de côté les ajustements entre flux et stock (trésorerie, prêts, primes à l'émission), qui sont une composante normale du passage du déficit à la dette, et non une anomalie. Ils comptent&nbsp;: plus de quatre années sur dix, l'écart entre le déficit et la hausse de la dette dépasse 20&nbsp;% du déficit, {{< form-val "f2_sup" >}}&nbsp;années sur {{< form-val "f2_n" >}} de {{< form-val "f2_an0" >}} à {{< form-val "f2_an1" >}} dans les comptes actuels. Vérification rétrospective, non reconstitution des comptes publiés en septembre 2025&nbsp;: sans 2025, que la séance ne connaissait pas, le compte reste de {{< form-val "f2_sup_s" >}}&nbsp;années sur {{< form-val "f2_n_s" >}}. En 2020, la dette a augmenté de {{< form-val "f2_2020" >}}&nbsp;milliards de plus que le déficit, parce que les administrations publiques, l'État et la sécurité sociale notamment, ont gonflé leur trésorerie pendant la crise sanitaire. Sur trente ans, les cumuls se rapprochent ({{< form-val "f2_def" >}} milliards de déficits, {{< form-val "f2_var" >}} de dette en plus), mais des écarts de sens contraire qui se compensent ne font pas une égalité.

**«&nbsp;Atteindre en 2029 le seuil de 3&nbsp;% de déficit public, seuil à partir duquel la dette n'augmente plus&nbsp;»** (François Bayrou). La phrase dit «&nbsp;la dette&nbsp;» sans préciser laquelle, et ses deux lectures donnent deux verdicts. En euros, elle est inexacte&nbsp;: un déficit de 3&nbsp;% du PIB est un besoin de financement d'environ {{< form-val "f16_eur" >}}&nbsp;milliards par an (PIB de 2024, dernière année connue le jour de la séance, dans l'édition actuelle des comptes), qui s'ajoute à la dette aux ajustements flux-stock près. En pourcentage du PIB, le ratio se stabilise quand le déficit égale le ratio de dette multiplié par la croissance nominale (celle du PIB en euros courants, inflation comprise), divisé par un plus cette croissance. Avec le ratio de 2024, dernière année connue le jour de la séance ({{< form-val "f16_dette24" >}}&nbsp;%), et sans écart entre déficit et hausse de la dette, 3&nbsp;% stabilisent le ratio si la croissance nominale atteint environ {{< form-val "f16_seuil24" >}}&nbsp;%, et le font baisser au-delà. Ce seuil était franchi en 2024 ({{< form-val "f16_g24" >}}&nbsp;% dans les comptes actuels)&nbsp;: cette année-là, 3&nbsp;% auraient suffi à faire baisser le ratio. Mais la phrase vise 2029, et la croissance d'une année passée ne dit pas celle de 2029. Il n'a pas été franchi en 2025, ce qu'on n'a su qu'après&nbsp;: {{< form-val "f16_g25" >}}&nbsp;%, pour un seuil de {{< form-val "f16_seuil" >}}&nbsp;% au ratio de 2025. **La variable qui décide n'est pas nommée&nbsp;: la croissance.** La Cour des comptes, qui recommande l'ajustement, allait plus loin en juillet 2025&nbsp;: «&nbsp;le retour du déficit public total sous les 3&nbsp;% ne suffira pas. L'impératif de soutenabilité de la dette publique commande de stabiliser puis de faire refluer le ratio d'endettement&nbsp;».

**«&nbsp;La France s'endette à des taux supérieurs à ceux de la Grèce&nbsp;»** (Laurent Wauquiez). Exact le jour même. Le 8&nbsp;septembre 2025, la France empruntait à dix ans à {{< form-val "f8_tec8" >}}&nbsp;% selon la Banque de France, la Grèce à {{< form-val "f8_hdat8" >}}&nbsp;% selon la Banque de Grèce. Les deux banques centrales ne mesurent pas tout à fait la même chose (un taux à maturité constante, l'obligation de référence). Mais le 4&nbsp;septembre, la Banque de Grèce, avec la même mesure pour les deux pays, donnait {{< form-val "f8_j4_fr" >}}&nbsp;% contre {{< form-val "f8_j4_gr" >}}&nbsp;%, et l'écart entre méthodes ne dépassait pas quelques centièmes&nbsp;: bien moins que l'avance française du 8. Six mois plus tôt, la formule était fausse&nbsp;:

<figure class="figure-ciseau">
  <picture>
    <source media="screen and (max-width: 899px)" srcset="/img/dette-formules-grece-m.svg" width="300" height="685">
    <img src="/img/dette-formules-grece.svg" alt="Barres mensuelles de janvier 2024 à {{< form-val "f8_dernier" >}} de l'écart entre les taux à dix ans de la France et de la Grèce : la Grèce au-dessus jusqu'en juin 2025, à égalité en juillet, la France au-dessus dès {{< form-val "f8_premier" >}} ({{< form-val "f8_aout_fr" >}} % contre {{< form-val "f8_aout_el" >}} %), puis en septembre 2025 ({{< form-val "f8_sept_fr" >}} % contre {{< form-val "f8_sept_el" >}} %), la Grèce de nouveau au-dessus {{< form-val "f8_dessous" >}}." width="720" height="381" loading="lazy">
  </picture>
  <figcaption>Moyennes mensuelles (Eurostat)&nbsp;; la ligne pointillée marque la séance. Un prix de marché dit le coût d'emprunt du moment, pas, à lui seul, la solidité relative de deux pays.</figcaption>
</figure>

**La même affirmation peut être exacte un mois et inexacte un autre&nbsp;: la date de la mesure décide.** La France est passée au-dessus de la Grèce en {{< form-val "f8_premier" >}}, en moyenne mensuelle. La Grèce l'a de nouveau dépassée {{< form-val "f8_dessous" >}}. En 2025, l'écart de rendement de leurs obligations souveraines à dix ans avec l'Allemagne était presque identique&nbsp;: en moyenne des écarts mensuels, {{< form-val "f8_frde_pt" >}} pour la France, {{< form-val "f8_elde" >}} pour la Grèce. Quant à la conclusion implicite, «&nbsp;nous en sommes au point où…&nbsp;», un taux d'intérêt dit le prix demandé par les prêteurs à ce moment&nbsp;: il ne mesure ni la dette, ni la notation, ni la structure des détenteurs, qui distinguent les deux pays.

**«&nbsp;Ce n'est pas l'augmentation des dépenses publiques, restées stables depuis 2017, qui a creusé le déficit, mais la baisse des recettes&nbsp;»** (Cyrielle Chatelain, Écologiste et social). La décomposition du solde en points de PIB, sur les comptes publiés à la date de la séance, confirme la prépondérance comptable de la baisse des recettes, sans en établir les causes&nbsp;: de 2017 à 2024, les dépenses publiques varient de {{< form-val "f6d_dep_pt" >}} de PIB et les recettes de {{< form-val "f6d_rec_pt" >}} (Insee, mai 2025). Si l'on part de 2019, la réponse change&nbsp;: les dépenses augmentent de {{< form-val "f6d_dep19_hausse" >}}. Les deux années de départ répondent à deux questions, et 2017 n'est pas un choix arbitraire pour qui juge la politique conduite depuis. Une décomposition comptable ne dit pas pour autant quelles décisions ont fait baisser les recettes&nbsp;: mesures fiscales et conjoncture s'y mêlent. La Cour des comptes, elle, expliquait le dérapage de 2024 d'abord par la dépense, ensuite par des prévisions de recettes trop optimistes&nbsp;: une autre année, une autre question. La [décomposition complète, fenêtre par fenêtre](/pourquoi-la-dette-publique-augmente/#depenses-recettes), se lit dans le premier volet du dossier. Une révision des comptes suffit d'ailleurs à déplacer la frontière&nbsp;: sur 2019-2024, les comptes de mai 2025 faisaient dominer la hausse des dépenses ({{< form-val "f6d_dep19" >}} contre {{< form-val "f6d_rec19" >}}), les comptes révisés la baisse des recettes ({{< form-val "f6_dep19" >}} contre {{< form-val "f6_rec19" >}}).

**«&nbsp;66 milliards en 2026&nbsp;» contre «&nbsp;75 milliards en 2026&nbsp;».** Le même jour, Éric Ciotti (UDR) annonce une charge de la dette de 66&nbsp;milliards en 2026, et François Bayrou 75&nbsp;milliards d'«&nbsp;annuités&nbsp;» pour la même année. Les deux parlent expressément de 2026&nbsp;: leurs prévisions divergent. Les 75 milliards sont compatibles avec la progression que reprenait la Cour des comptes pour l'ensemble des administrations ({{< form-val "f3_25" >}}&nbsp;milliards en 2025, {{< form-val "f3_29" >}} en 2029), sans qu'une valeur pour 2026 permette de les vérifier. Les 66 milliards ne correspondent à aucune prévision pour 2026 retrouvée ici&nbsp;: ni pour les administrations, ni pour la mission budgétaire de l'État qui porte la charge de la dette ({{< form-val "f14_ef26" >}}&nbsp;milliards plafonnés en juillet). Ils égalent en revanche le chiffre officiel de **2025**, celui du rapport de juillet. Un glissement d'année est une explication possible&nbsp;; elle n'est pas prouvée.

## Expliquer&nbsp;: un montant exact n'est pas une cause {#expliquer}

**«&nbsp;Nous créerons donc 50&nbsp;milliards par le travail et transférerons plus de 100&nbsp;milliards à nos créanciers, soit le double&nbsp;!&nbsp;»** (François Bayrou). Les intérêts cités, l'orateur le dit lui-même, viennent de la Cour des comptes&nbsp;: ce sont ses projections, dont il reprend fidèlement les montants&nbsp;; les 50&nbsp;milliards de production supplémentaire relèvent d'un autre calcul, celui de l'orateur. Selon la Cour, les intérêts de l'ensemble des administrations publiques passeraient de {{< form-val "f3_25" >}}&nbsp;milliards d'euros en 2025 à {{< form-val "f3_29" >}} en 2029 et {{< form-val "f3_31" >}} en 2031, dans la trajectoire du gouvernement. Trois glissements séparent pourtant la formule de ces comptes, et c'est le deuxième qui fait le «&nbsp;double&nbsp;».
- **La définition glisse.** Peu avant, l'orateur définit le service de la dette comme «&nbsp;les intérêts et la part de capital qu'on doit rembourser&nbsp;». Les montants de la Cour ne contiennent que les intérêts. Le capital, d'un autre ordre de grandeur, se refinance pour l'essentiel.
- **Les dates se croisent.** Les intérêts de 2029 sont opposés au surcroît de production d'aujourd'hui (celui de 2025 vaut {{< form-val "f3_surcroit25" >}}&nbsp;milliards). La trajectoire reprise par la Cour implique un PIB d'environ {{< form-val "f3_pib29" >}}&nbsp;milliards en 2029. À une croissance nominale de 2 à 3&nbsp;%, le surcroît de 2029 serait de {{< form-val "f3_s29_bas" >}} à {{< form-val "f3_s29_haut" >}}&nbsp;milliards&nbsp;: les intérêts en vaudraient {{< form-val "f3_r_bas" >}} à {{< form-val "f3_r_haut" >}}&nbsp;fois, et non le double. C'est un ordre de grandeur, calculé sur une hypothèse de croissance de l'auteur de la page, non de la Cour.
- **La conclusion ne suit pas.** «&nbsp;Le fruit de tout le travail […] est entièrement reversé à nos créanciers&nbsp;!&nbsp;» Même avec des années alignées, la comparaison rapproche trois objets distincts&nbsp;: le coût annuel des intérêts, le surcroît de production et les ressources publiques qui paient ces intérêts.

Une institution indépendante fournit des chiffres exacts, ceux de la trajectoire du gouvernement qu'elle analyse, et un orateur en tire une conclusion qu'elle n'énonce pas. Ce que la charge d'intérêts représente, et ce qu'elle rémunère, est l'objet du [volet sur le coût de la dette](/cout-de-la-dette-publique/).

<div class="paire">
<div>

**«&nbsp;La dette a augmenté de plus de 1&nbsp;000&nbsp;milliards d'euros&nbsp;»** (Boris Vallaud, Socialistes)&nbsp;; **«&nbsp;les spéculations hasardeuses du Mozart de la finance nous ont coûté 1&nbsp;000&nbsp;milliards de dette supplémentaire&nbsp;»** (Mathilde Panot, La France insoumise). Le montant tient sous toutes les variantes testées. Au dernier trimestre publié le jour de la séance, la dette a augmenté de {{< form-val "f12d_elec" >}}&nbsp;milliards depuis l'élection de 2017, de {{< form-val "f12d_jan" >}} depuis janvier 2017. C'est la seule formule qui reste exacte sous toutes les variantes testées&nbsp;: dates de départ et d'arrivée, version des comptes. «&nbsp;Nous ont coûté&nbsp;» pose pourtant une autre question&nbsp;: mesurer une hausse n'est pas l'attribuer à une politique. La période contient la crise sanitaire et l'inflation, et aucun scénario sans ces politiques n'est posé.

</div>
<div>

**«&nbsp;1&nbsp;200&nbsp;milliards d'euros de dette supplémentaire depuis 2017, […] après que celle-ci a augmenté de 400&nbsp;milliards sous François Hollande&nbsp;»** (Éric Ciotti). Jugés à la précision qu'ils annoncent, à la centaine de milliards près, les 400&nbsp;milliards tiennent&nbsp;: la hausse a été de {{< form-val "f12d_hol" >}}. Les 1&nbsp;200&nbsp;milliards tiennent de justesse depuis janvier 2017 ({{< form-val "f12d_jan" >}}, à quelques milliards de la limite de l'arrondi), pas depuis l'élection ({{< form-val "f12d_elec" >}}), que la phrase désigne pourtant («&nbsp;sous la présidence d'Emmanuel Macron&nbsp;»). La comparaison implicite entre les deux mandats dépend ensuite de l'unité&nbsp;: en euros, la dette a augmenté de {{< form-val "f13_eur_mac" >}}&nbsp;milliards par an contre {{< form-val "f13_eur_hol" >}}, près du double&nbsp;; en points de PIB, de {{< form-val "f13_pts_mac_pt" >}} par an contre {{< form-val "f13_pts_hol" >}}, presque autant.

</div>
</div>

## Conclure&nbsp;: du chiffre à la décision {#conclure}

**«&nbsp;Mesurons bien la charge que nous laisserons à nos enfants et qui, chaque heure, augmente de 18&nbsp;millions d'euros&nbsp;!&nbsp;»** (Paul Christophe, Horizons). Le chiffre est proche du déficit prévu pour 2025 (environ {{< form-val "f5_prevu" >}}&nbsp;millions par heure), et il sous-estime la hausse de la dette, si c'est elle que désigne «&nbsp;la charge&nbsp;» qui augmente (l'orateur venait de chiffrer la dette à «&nbsp;plus de 3&nbsp;400&nbsp;milliards&nbsp;»)&nbsp;: {{< form-val "f5_hausse" >}}&nbsp;millions par heure, du premier trimestre 2024 au premier trimestre 2025. Dix-huit millions par heure font 5&nbsp;000&nbsp;euros par seconde&nbsp;: c'est le même chiffre que la formule de François Bayrou du 15&nbsp;juillet 2025, «&nbsp;chaque seconde, la dette augmente de 5&nbsp;000&nbsp;euros&nbsp;», sous une autre unité, et le même écart avec la hausse mesurée. La conclusion pose une question que le chiffre horaire ne tranche pas&nbsp;: quels transferts nets entre générations résultent de la dette, de son remboursement et de ce qu'elle a financé&nbsp;? Les générations suivantes héritent d'impôts à venir, mais aussi d'actifs publics et des titres eux-mêmes. Le refinancement ne supprime pas la contrainte&nbsp;: il en change le calendrier. C'est aussi une question de répartition, entre ménages qui détiennent les titres, créanciers étrangers, contribuables et bénéficiaires des dépenses&nbsp;: le [volet sur les générations futures](/dette-publique-generations-futures/) mesure à quoi les déficits ont correspondu, celui sur [qui paie](/qui-paie-la-dette-publique/) qui en porte la charge.

**Deux usages de la contrainte.** Au-delà des onze cas, les {{< form-val "inv_n" >}}&nbsp;énoncés de la séance qui portent sur la dette ont été relevés et codés deux fois par des agents automatiques d'un même modèle de langage, puis les désaccords arbitrés par un troisième. Deux registres y apparaissent, chacun presque entièrement d'un seul côté de l'hémicycle.
- **Ceux qui gouvernent présentent la contrainte comme une nécessité technique**&nbsp;: «&nbsp;impossible de ne pas l'acquitter&nbsp;; sinon, c'est la banqueroute&nbsp;», «&nbsp;nous ne pouvons pas vivre sans emprunter&nbsp;». On compte {{< form-val "inv_tech" >}}&nbsp;énoncés de ce type selon le codage, tous au gouvernement ou chez ses soutiens. François Bayrou en prononce {{< form-val "inv_bayrou" >}} à lui seul&nbsp;: c'est le registre d'un orateur, celui qui engage sa responsabilité, plus que d'un camp. L'obligation de payer les intérêts est réelle&nbsp;; ce qui se discute est son extension à une politique présentée comme sans alternative.
- **L'opposition minimise la contrainte ou en conteste l'usage**, dans {{< form-val "inv_neg" >}}&nbsp;énoncés. La plupart ne contestent pas les chiffres&nbsp;: ils contestent l'usage de l'alarme («&nbsp;vous utilisez la dette pour effrayer les Français&nbsp;»). Contester une politique au nom de laquelle on invoque la dette n'est pas nier la contrainte.
- «&nbsp;Si nous ne faisons rien…&nbsp;» est une formule du gouvernement et de ses soutiens ({{< form-val "inv_cond" >}}&nbsp;énoncés)&nbsp;; on ne la trouve jamais dans l'opposition.

Ces registres ne sont pas symétriques. Reconnaître une contrainte, juger de son degré de nécessité et en faire un usage politique sont trois choses différentes, que les deux camps mêlent chacun à sa manière. Dans cette séance, les registres suivent davantage la position occupée (gouverner ou s'opposer) qu'une opposition simple entre droite et gauche&nbsp;; il faudrait d'autres configurations pour le vérifier. La [page sur la baisse de la dette](/dette-publique-peut-elle-baisser/) montre ce que d'autres pays ont fait de cette contrainte, et le [volet sur les règles du jeu](/dette-publique-quels-futurs/) ce que changeraient les propositions qui veulent la modifier, et qui devrait en décider.

## Six questions à poser à un chiffre du débat public {#six-questions}

<div class="liste-cartes">

1. **À quelle date&nbsp;?** Un jour de marché, un mois, une moyenne annuelle (les taux de la France et de la Grèce).
2. **Dans quelle unité&nbsp;?** Des euros courants ou des points de PIB (les mandats comparés).
3. **Sur quel périmètre&nbsp;?** L'État ou l'ensemble des administrations publiques (les intérêts et l'éducation).
4. **Sur quelle période&nbsp;?** L'année de départ et celle d'arrivée, et la version des comptes (les dépenses depuis 2017).
5. **Que mesure-t-on exactement&nbsp;?** Un stock ou un ratio, un déficit ou une hausse de dette, des intérêts ou des remboursements (le seuil de 3&nbsp;%, les «&nbsp;annuités&nbsp;» de 2026).
6. **Que peut-on en conclure&nbsp;?** Une cause, une responsabilité, une décision demandent une preuve de plus, que le chiffre seul ne donne pas.

</div>

## Hors de l'hémicycle&nbsp;: les candidats de 2027 {#hors-hemicycle}

Les formations sans député n'ont pas la parole le 8&nbsp;septembre, et les candidats à la présidentielle n'y parlent pas en leur nom. Pour étendre l'enquête aux courants absents de la séance, le même protocole a été appliqué à un autre corpus&nbsp;: les textes d'engagement publiés en 2026 par les candidats déclarés à l'élection présidentielle de 2027 (programmes, projets, livrets, mesures) et, pour ceux qui n'en avaient pas encore publié, leur dernier texte officiel (déclaration de la présidentielle de 2022, profession de foi des européennes de 2024). Sur {{< form-val "hh_declares" >}}&nbsp;candidats déclarés au 2&nbsp;novembre 2026, {{< form-val "hh_avec" >}} ont au moins un texte au corpus, soit {{< form-val "hh_docs" >}}&nbsp;documents. Pour les {{< form-val "hh_sans_l" >}} autres, dont François Asselineau (Union populaire républicaine), aucun texte n'a été retrouvé. Philippe Poutou n'est pas candidat&nbsp;: son parti soutient Jean-Luc Mélenchon. Pour le Rassemblement national, aucun texte ne répond aux critères&nbsp;: le site du parti ne publie, au 2&nbsp;novembre 2026, que le contre-budget de son groupe parlementaire pour 2026, que la règle exclut, et aucun texte du contre-budget présenté par Marine Le Pen le 6&nbsp;octobre 2026&nbsp;; sa déclaration de 2022 ne contient aucun énoncé sur la dette. Ses députés, eux, parlent dans la séance de septembre 2025.

Le relevé suit la règle de la séance&nbsp;: {{< form-val "hh_enonces" >}}&nbsp;énoncés sur la dette chez {{< form-val "hh_cand" >}}&nbsp;candidats, codés par deux agents automatiques du même modèle de langage, dont l'un sans le nom du candidat, puis arbitrés par un troisième. Parmi eux, {{< form-val "hh_test" >}} portent un chiffre vérifiable&nbsp;; tous ont été testés, chacun à la date de son texte et sur les données publiées à cette date.

**Un seul énoncé nie explicitement la contrainte.** Sur les {{< form-val "hh_enonces" >}}, {{< form-val "hh_crpc" >}} l'admettent en refusant la politique qu'on en déduit (du type&nbsp;: la dette existe, mais…), {{< form-val "hh_nec" >}} la présentent comme une nécessité qui ferme le choix, {{< form-val "hh_ala" >}} contestent l'usage de l'alarme, {{< form-val "hh_dil" >}} appellent à annuler une part de la dette (dont {{< form-val "hh_dil_melenchon" >}} chez Jean-Luc Mélenchon, à propos des titres détenus par la Banque centrale européenne, une proposition dont la page «&nbsp;Qui paie&nbsp;» examine [ce qu'elle déplacerait](/qui-paie-la-dette-publique/#annuler-banque-de-france))&nbsp;; les {{< form-val "hh_auc" >}} autres ne prennent position sur aucun de ces registres (constats, mesures). Ces comptes ne mesurent pas l'adhésion des candidats à la contrainte&nbsp;: ils disent comment leurs textes l'emploient. Les énoncés du registre de la contrainte reconnue sont les plus nombreux chez Jean-Luc Mélenchon ({{< form-val "hh_crpc_melenchon" >}}&nbsp;énoncés), François Ruffin ({{< form-val "hh_crpc_ruffin" >}}), Marine Tondelier ({{< form-val "hh_crpc_tondelier" >}}) et Florian Philippot ({{< form-val "hh_crpc_philippot" >}}), partisan de la sortie de l'Union européenne&nbsp;: un même usage de l'argument, qui ne dit rien d'une convergence des programmes. La nécessité vient d'abord de Gabriel Attal ({{< form-val "hh_nec_attal" >}})&nbsp;; on la trouve aussi chez Jean-François Legendre ({{< form-val "hh_nec_legendre" >}}), David Lisnard ({{< form-val "hh_nec_lisnard" >}}) et François Ruffin ({{< form-val "hh_nec_ruffin" >}}). Les textes de Jean-François Legendre et de François Ruffin emploient les deux registres. Les deux corpus ne sont pas de même nature, un texte écrit de campagne contre un débat oral&nbsp;: leurs comptes ne se comparent pas.

**Les mêmes difficultés de mesure réapparaissent.** Pour la même dette, à quelques mois d'écart, les textes écrivent «&nbsp;3000&nbsp;», «&nbsp;3.305&nbsp;», «&nbsp;3417&nbsp;», «&nbsp;3500&nbsp;» et «&nbsp;3&nbsp;600&nbsp;»&nbsp;milliards. Les comptes trimestriels donnaient {{< form-val "hh_t1" >}}&nbsp;milliards au premier trimestre 2026, {{< form-val "hh_t2" >}} au deuxième. David Lisnard cite le montant de mi-2025. Florian Philippot cite celui de fin 2024 tel qu'il a été publié en mai 2025, révisé depuis, mais il l'écrit comme un seuil («&nbsp;dépasse&nbsp;») que la dette a bien franchi. La hausse depuis 2017 s'écrit «&nbsp;1&nbsp;300&nbsp;» chez Jean-Luc Mélenchon, «&nbsp;1&nbsp;400&nbsp;» chez Nicolas Dupont-Aignan&nbsp;: l'écart tient au point de départ, l'élection de 2017 ou janvier 2017, et à la date d'observation ({{< form-val "hh_elec2" >}} et {{< form-val "hh_jan2" >}}&nbsp;milliards au deuxième trimestre 2026), comme chez Éric Ciotti dans la séance. Écrits en juillet, sur le premier trimestre, les «&nbsp;mille quatre cents milliards&nbsp;» de Bernard Cazeneuve ne tiennent dans aucune des deux lectures ({{< form-val "hh_elec1" >}} et {{< form-val "hh_jan1" >}}).

<div class="paire">
<div>

**Premier poste, deuxième, ou devant l'Éducation nationale&nbsp;?** Trois candidats donnent trois rangs à la charge de la dette dans le budget de l'État, et le document lu en décide. Florian Philippot parle de 2025&nbsp;: en loi de finances, la mission qui porte la charge de la dette, {{< form-val "hh_ef25" >}}&nbsp;milliards, était la deuxième, derrière l'enseignement scolaire ({{< form-val "hh_es25" >}}) et devant la Défense ({{< form-val "hh_def25" >}}). En loi de finances pour 2026, l'ordre est le même ({{< form-val "hh_ef26" >}} contre {{< form-val "hh_es26" >}})&nbsp;: quand Nathalie Arthaud écrit, fin juin, que ce poste «&nbsp;est passé devant celui de l'Éducation nationale&nbsp;», ce n'est vrai qu'en comparant les intérêts de toutes les administrations ({{< form-val "hh_int_c" >}}&nbsp;milliards en {{< form-val "hh_an_c" >}}) au budget d'un seul ministère, comme le rapport du gouvernement de juillet 2025 par lequel cette page s'ouvre. Le {{< form-val "hh_p26_date" >}}, les plafonds proposés pour 2027 placent la mission en tête&nbsp;: {{< form-val "hh_ef27" >}}&nbsp;milliards, devant l'enseignement scolaire ({{< form-val "hh_es27" >}}) et la Défense ({{< form-val "hh_def27" >}}). La lettre de Bernard Cazeneuve, datée du même jour, écrit «&nbsp;le premier poste&nbsp;»&nbsp;: c'est exact pour ce document, pas pour le budget en vigueur. Ces rangs sont ceux d'une mission budgétaire, hors pensions et hors remboursements d'impôts, qui contient la charge de la dette et d'autres dépenses&nbsp;; ils ne valent pas classement universel des intérêts.

</div>
<div>

**Les baisses d'impôt expliquent-elles la hausse&nbsp;?** À gauche, plusieurs candidats attribuent la hausse de la dette aux baisses d'impôt. Jean-Luc Mélenchon chiffre un contrefactuel&nbsp;: si les recettes étaient restées à leur part du PIB de 2017 ({{< form-val "hh_rec17" >}}&nbsp;%), «&nbsp;le déficit serait de 2,9&nbsp;% du PIB&nbsp;» au lieu de {{< form-val "hh_solde_c" >}}&nbsp;%. Le calcul est exact avec la première estimation des comptes de 2025, publiée en mars 2026, qui donnait des recettes de {{< form-val "hh_rec_c" >}}&nbsp;% du PIB en {{< form-val "hh_an_c" >}}&nbsp;; les comptes détaillés de mai 2026, publiés avant le texte et repris dans son propre graphique, les relevaient déjà, comme l'édition d'Eurostat du {{< form-val "hh_rec_rev_maj" >}}, qui les porte à {{< form-val "hh_rec_rev_c" >}}&nbsp;% et donne {{< form-val "hh_sans_rev" >}}&nbsp;%. C'est une arithmétique à dépenses inchangées&nbsp;: elle ne dit pas quelle part de la baisse des recettes vient des mesures fiscales, quelle part de la conjoncture, ni si des baisses d'impôt ont été compensées par d'autres prélèvements. Cumulé de 2018 à {{< form-val "hh_an_c" >}}, le même calcul donne {{< form-val "hh_manque" >}}&nbsp;milliards, environ {{< form-val "hh_manque_pts" >}} de PIB, avant intérêts et effets sur l'activité. Il ne suffit ni à établir ni à réfuter la dette «&nbsp;au moins inférieure de 400&nbsp;milliards d'euros&nbsp;» qu'en tire Jean-Luc Mélenchon, ni l'attribution de Marine Tondelier&nbsp;: «&nbsp;A cause de ces cadeaux fiscaux, la dette publique a augmenté de 20&nbsp;points de PIB&nbsp;». La hausse est exacte ({{< form-val "hh_pts_h14" >}} depuis fin 2017)&nbsp;; son attribution aux seules baisses d'impôt n'est pas établie par ces données, ce qui ne veut pas dire qu'elle soit réfutée.

</div>
</div>

**Le périmètre décide encore.** Nicolas Dupont-Aignan décrit une dette «&nbsp;détenue à plus de 55&nbsp;% par des opérateurs étrangers&nbsp;»&nbsp;: c'est exact pour la dette négociable de l'État ({{< form-val "hh_nr_etat" >}}&nbsp;% {{< form-val "hh_nr_etat_per" >}}), pas pour celle de toutes les administrations ({{< form-val "hh_nr_apu" >}}&nbsp;%). Bruno Retailleau écrit qu'il manque aux retraites «&nbsp;au moins 40&nbsp;milliards d'euros chaque année&nbsp;»&nbsp;; le Conseil d'orientation des retraites chiffre le besoin de financement du système à {{< form-val "hh_cor_pct" >}} de PIB en {{< form-val "hh_cor_an" >}}, environ {{< form-val "hh_cor_md" >}}&nbsp;milliards. D'autres présentations comptent comme un besoin les contributions d'équilibre que l'État verse, comme employeur, au régime de ses fonctionnaires&nbsp;; le texte ne dit pas quelle convention donne 40&nbsp;milliards, et le verdict en dépend.

Hors de l'hémicycle comme dedans, plusieurs écarts tiennent moins à l'opération arithmétique qu'à des conventions souvent implicites&nbsp;: la date, le point de départ, le périmètre, le document. S'y ajoute la distance, plus fondamentale, entre un calcul exact et l'explication qu'on en tire&nbsp;: les quatre pas d'une formule, de la grandeur à la conclusion, se retrouvent dans les textes de campagne.

<details class="repli"><summary>Les énoncés des candidats testés</summary>

Le tableau reprend {{< form-val "hh_n_page" >}}&nbsp;énoncés&nbsp;: ceux que la section discute, choisis parce qu'ils illustrent les difficultés de date, de périmètre, de précision et d'attribution, et deux énoncés exacts de candidats qu'elle ne cite pas autrement. Ils ne forment pas un échantillon représentatif. Les {{< form-val "hh_test" >}}&nbsp;énoncés testables, avec leur texte et leur document, figurent dans les données téléchargeables&nbsp;; leurs tests sont consignés dans le dossier de recherche de l'auteur, et une partie y reste non déterminée, faute que le site détienne la pièce qui trancherait (prévisions de l'automne 2026, lois de financement de la sécurité sociale, comparaisons européennes), ni validée ni infirmée. Les nombres de la deuxième colonne sont ceux des candidats&nbsp;; chaque citation a été confrontée au texte intégral de sa pièce.

| Candidat, date du texte | Ce qu'écrit le texte | Verdict, sur les données publiées à cette date |
|---|---|---|
| {{< form-val "hh_n_H00" >}}, {{< form-val "hh_d_H00" >}} (synthèse de la campagne) | «&nbsp;{{< form-val "hh_c_H00" >}}&nbsp;» | {{< form-val "hh_v_H00" >}} |
| {{< form-val "hh_n_H01" >}}, {{< form-val "hh_d_H01" >}} | «&nbsp;{{< form-val "hh_c_H01" >}}&nbsp;» | {{< form-val "hh_v_H01" >}} |
| {{< form-val "hh_n_H03" >}}, {{< form-val "hh_d_H03" >}} | «&nbsp;{{< form-val "hh_c_H03" >}}&nbsp;» | {{< form-val "hh_v_H03" >}} |
| {{< form-val "hh_n_H02" >}}, {{< form-val "hh_d_H02" >}} | «&nbsp;{{< form-val "hh_c_H02" >}}&nbsp;» | {{< form-val "hh_v_H02" >}} |
| {{< form-val "hh_n_H04" >}}, {{< form-val "hh_d_H04" >}} | «&nbsp;{{< form-val "hh_c_H04" >}}&nbsp;» | {{< form-val "hh_v_H04" >}} |
| {{< form-val "hh_n_H05" >}}, {{< form-val "hh_d_H05" >}} | «&nbsp;{{< form-val "hh_c_H05" >}}&nbsp;» | {{< form-val "hh_v_H05" >}} |
| {{< form-val "hh_n_H06" >}}, {{< form-val "hh_d_H06" >}} | «&nbsp;{{< form-val "hh_c_H06" >}}&nbsp;» | {{< form-val "hh_v_H06" >}} |
| {{< form-val "hh_n_H07" >}}, {{< form-val "hh_d_H07" >}} | «&nbsp;{{< form-val "hh_c_H07" >}}&nbsp;» | {{< form-val "hh_v_H07" >}} |
| {{< form-val "hh_n_H09" >}}, {{< form-val "hh_d_H09" >}} | «&nbsp;{{< form-val "hh_c_H09" >}}&nbsp;» | {{< form-val "hh_v_H09" >}} |
| {{< form-val "hh_n_H10" >}}, {{< form-val "hh_d_H10" >}} | le service de la dette «&nbsp;{{< form-val "hh_c_H10" >}}&nbsp;» | {{< form-val "hh_v_H10" >}} |
| {{< form-val "hh_n_H08" >}}, {{< form-val "hh_d_H08" >}} | «&nbsp;{{< form-val "hh_c_H08" >}}&nbsp;» | {{< form-val "hh_v_H08" >}} |
| {{< form-val "hh_n_H11" >}}, {{< form-val "hh_d_H11" >}} | «&nbsp;{{< form-val "hh_c_H11" >}}&nbsp;» | {{< form-val "hh_v_H11" >}} |
| {{< form-val "hh_n_H17" >}}, {{< form-val "hh_d_H17" >}} | «&nbsp;{{< form-val "hh_c_H17" >}}&nbsp;» | {{< form-val "hh_v_H17" >}} |
| {{< form-val "hh_n_H18" >}}, {{< form-val "hh_d_H18" >}} | «&nbsp;{{< form-val "hh_c_H18" >}}&nbsp;» | {{< form-val "hh_v_H18" >}} |
| {{< form-val "hh_n_H12" >}}, {{< form-val "hh_d_H12" >}} | si les recettes étaient restées au niveau de 2017, «&nbsp;{{< form-val "hh_c_H12" >}}&nbsp;» | {{< form-val "hh_v_H12" >}} |
| {{< form-val "hh_n_H13" >}}, {{< form-val "hh_d_H13" >}} | «&nbsp;{{< form-val "hh_c_H13" >}}&nbsp;» | {{< form-val "hh_v_H13" >}} |
| {{< form-val "hh_n_H14" >}}, {{< form-val "hh_d_H14" >}} | «&nbsp;{{< form-val "hh_c_H14" >}}&nbsp;» | {{< form-val "hh_v_H14" >}} |
| {{< form-val "hh_n_H15" >}}, {{< form-val "hh_d_H15" >}} | la dette, «&nbsp;{{< form-val "hh_c_H15" >}}&nbsp;» | {{< form-val "hh_v_H15" >}} |
| {{< form-val "hh_n_H16" >}}, {{< form-val "hh_d_H16" >}} | «&nbsp;{{< form-val "hh_c_H16" >}}&nbsp;» (le système de retraite) | {{< form-val "hh_v_H16" >}} |

</details>

## Certains orateurs s'appuient-ils sur les mêmes sources chiffrées&nbsp;? {#meme-stock}

Plusieurs orateurs de camps différents mobilisent des montants tirés des mêmes documents officiels, et ces chiffres circulent. Le rapport du gouvernement de juillet compare lui-même deux périmètres, et un orateur du camp qui soutient le gouvernement en fait une prévision. Un orateur de l'opposition annonce pour 2026 le montant que ce rapport donnait pour 2025, et avance un argument voisin («&nbsp;supérieur au budget de n'importe quel ministère&nbsp;»). Le Premier ministre reprend fidèlement, en la nommant, les montants projetés par la Cour des comptes, tirées de la trajectoire du gouvernement qu'elle analyse, et en tire une conclusion qu'elle n'écrit pas.

Ces rapprochements établissent des chiffres communs et, pour l'argument du ministère dépassé, une formulation officielle antérieure. Ils ne prouvent aucune reprise&nbsp;: une ressemblance n'est pas une filiation.

## Le livre que prolonge cette page passe-t-il les mêmes tests&nbsp;? {#livre}

Le livre que cette page prolonge, *Dette publique&nbsp;: qui paie vraiment&nbsp;?*, a été soumis aux mêmes tests que les orateurs, dans son édition du 17&nbsp;octobre 2026&nbsp;; la page&nbsp;208, qui porte trois des affirmations testées, a été réécrite dans l'édition du 9&nbsp;novembre, et celle du 27&nbsp;novembre en a repris quatre autres&nbsp;: la dette fin 2025 y est à 115,7&nbsp;% du PIB, chiffre révisé par l'Insee en mai 2026 (L1), la part de 17&nbsp;% y est une répartition au prorata (L3), l'équation de la dette une formule approchée (L5), et l'exemple local du multiplicateur a disparu (L11). Ses grandeurs centrales tiennent&nbsp;: le niveau de la dette fin 2025, la charge de la dette de l'État, l'arithmétique du taux et de la croissance. Les faiblesses sont ailleurs, dans le passage du chiffre à la cause. Rapprocher le paiement des intérêts de fermetures de maternités, comme le fait le livre, suggère un arbitrage budgétaire. La concomitance ne démontre pas le lien&nbsp;: il faudrait identifier les décisions de financement, les contraintes locales et les ressources qui auraient pu être réaffectées. L'agrégat national ne tranche pas non plus dans l'autre sens&nbsp;: depuis 2011, les intérêts sont passés de {{< form-val "lv_int0" >}} à {{< form-val "lv_int1" >}}&nbsp;points de PIB et la dépense publique de santé de {{< form-val "lv_sante0" >}} à {{< form-val "lv_sante1" >}}, ce qui n'exclut ni les fermetures ni un arbitrage local. Dans cette édition, le livre attribuait aussi un stock de titres «&nbsp;fin 2025&nbsp;» à l'ensemble des banques centrales de la zone euro&nbsp;; les séries du site ne permettent pas de le vérifier, car elles ne donnent que la part de la Banque de France. Quant au discours de la fatalité que décrit le chapitre&nbsp;9, une séance ne peut ni établir ni infirmer sa fréquence. Celle du 8&nbsp;septembre, qui n'était pas le corpus du livre, le montre sous sa forme technique et surtout chez un orateur&nbsp;; il n'y domine pas.

<details class="repli"><summary>Les treize affirmations du livre testées</summary>

Édition du 17&nbsp;octobre 2026 (sa page&nbsp;208, qui porte L8 à L10, a été réécrite dans l'édition du 9&nbsp;novembre&nbsp;; L1, L3, L5 et L11 ont été repris dans celle du 27&nbsp;novembre), chapitres&nbsp;9 et 10 et annexe «&nbsp;7&nbsp;arguments&nbsp;». Sont retenues toutes les affirmations sur un fait observable que les séries du site permettent de tester, en tout ou en partie&nbsp;; mêmes deux verdicts et mêmes règles que pour les orateurs. Les nombres de la deuxième colonne sont ceux du livre.

| | Affirmation du livre (page) | Verdict sur le fait | Verdict sur le raisonnement |
|---|---|---|---|
| L1 | 3&nbsp;460&nbsp;milliards d'euros, 115,6&nbsp;% du PIB fin 2025&nbsp;; conversions par habitant (p.&nbsp;131, 135) | exact&nbsp;; conversions non vérifiées, cohérentes entre elles | normatif («&nbsp;ça achète…&nbsp;») |
| L2 | 65&nbsp;milliards d'intérêts en 2025, 77 en 2026, plus de 100 en 2029 (p.&nbsp;131, 135) | inexact à l'unité pour 2025 (hors tolérance avant comme après la révision de la série)&nbsp;; 2026 en dessous de la prévision publiée&nbsp;; 2029 compatible | pas d'inférence |
| L3 | 54&nbsp;milliards d'intérêts de l'État, 17&nbsp;% de ses impôts (p.&nbsp;134) | exact pour 54&nbsp;; le dénominateur n'est pas vérifié | non établi&nbsp;: le livre en tire une conclusion sur l'hôpital, qui relève d'un autre périmètre |
| L4 | «&nbsp;baisser les impôts de 60&nbsp;milliards&nbsp;» (p.&nbsp;132) | montant non vérifié&nbsp;; sens exact | étayé comme contribution comptable, non établi comme cause |
| L5 | équation de la dette, croissance contre taux (p.&nbsp;130, 207) | exact | **démontré** (identité) |
| L6 | Japon et France (p.&nbsp;207) | exact sur la dette brute et sur le taux français&nbsp;; taux japonais et banque centrale non vérifiés | non établi |
| L7 | la Grèce empruntait «&nbsp;presque au taux allemand&nbsp;» (p.&nbsp;207) | exact | non établi («&nbsp;qui a payé&nbsp;») |
| L8 | l'Eurosystème détenait environ 660&nbsp;milliards de dette française fin 2025, en décrue depuis 2023 (p.&nbsp;208) | non vérifiable sur les séries du site, qui ne donnent que la part de la Banque de France&nbsp;; décrue exacte | pas d'inférence |
| L9 | «&nbsp;zéro épargnant touché&nbsp;», «&nbsp;l'État se doit à lui-même&nbsp;» (p.&nbsp;208) | exact sur le détenteur | non établi&nbsp;; normatif |
| L10 | maternités, intérêts, mortalité infantile (p.&nbsp;208-209) | exact sur les intérêts&nbsp;; fermetures et mortalité non vérifiées | lien causal non établi&nbsp;; coût d'opportunité hors d'atteinte sans scénario |
| L11 | multiplicateur du FMI, service d'urgence (p.&nbsp;207) | non vérifié | non établi |
| L12 | découplage entre PIB et émissions (p.&nbsp;208) | exact pour la France&nbsp;; non vérifié pour le monde | normatif |
| L13 | thèse du chapitre&nbsp;9&nbsp;: sujet effacé, registre de la fatalité (p.&nbsp;119-124) | non vérifié sur le corpus du livre&nbsp;; indéterminé sur la séance | non établi |

Aucune inférence n'est contredite par les séries&nbsp;; une seule est démontrée. Comme chez les orateurs, les faiblesses tiennent surtout au pas qui va du chiffre exact à la cause.

</details>

## Ce que cette page ne dit pas {#limites}

<div class="paire">
<div>

**Une séance n'est pas le débat.** Le corpus est le compte rendu d'une seule séance, choisie pour qu'aucune citation ne soit triée&nbsp;: tous les groupes y parlent des finances publiques (dette, déficit, économies) le même jour. Il ne représente ni les plateaux, ni la presse, ni d'autres séances. Les onze formules ont été retenues, parmi dix-huit relevées avant les calculs, parce qu'elles portaient un chiffre testable&nbsp;; d'autres énoncés chiffrés de la séance ne sont pas testés ici. C'est une étude de cas, pas un échantillon, et aucune proportion n'en est étendue au débat.

</div>
<div>

**Les verdicts jugent des phrases, pas des politiques.** Une formule exacte ne valide pas la politique qu'elle défend, et une formule inexacte ne la réfute pas.

**Tous les courants ne parlent pas dans cette séance, et les autres ne sont entendus que par leurs textes.** La section «&nbsp;Hors de l'hémicycle&nbsp;» teste les textes de campagne des candidats, pas leur parole publique (discours, entretiens, réseaux sociaux), que la règle du corpus exclut. Aucun texte n'a été retrouvé pour {{< form-val "hh_sans_l" >}} candidats déclarés, dont celui de l'Union populaire républicaine&nbsp;; l'extrême gauche y est représentée par Lutte ouvrière, le Nouveau Parti anticapitaliste-Révolutionnaires par un texte de 2024 sans énoncé sur la dette.

</div>
</div>

<div class="paire">
<div>

**Un relevé peut manquer un énoncé.** Un filtre par mots-clés, contrôlé par la lecture sans filtre d'un échantillon tiré au sort, manquait des énoncés dans {{< form-val "hh_tem_manq" >}}&nbsp;documents sur {{< form-val "hh_tem_docs" >}}, au-delà du seuil fixé à l'avance ({{< form-val "hh_tem_seuil" >}}&nbsp;%)&nbsp;: tous les textes ont alors été relus en entier. Cette relecture a encore laissé passer une phrase de la lettre de Bernard Cazeneuve qui ne contient pas le mot «&nbsp;dette&nbsp;»&nbsp;; le même énoncé, présent dans la synthèse publiée par sa campagne, est testé.

**Les contrôles automatiques vérifient la cohérence, pas la pertinence.** Le programme qui écrit la page vérifie que les principales phrases restent conformes aux nombres&nbsp;; il ne prouve ni la justesse des catégories ni celle des interprétations.

</div>
<div>

**Le codage de l'inventaire a été fait par des agents automatiques**, celui de la séance comme celui des textes de campagne. Deux codeurs, l'un aveugle à l'orateur, et un arbitre sont des instances du même modèle de langage, appliquant la même règle écrite. Sur les textes de campagne, leur accord (kappa) vaut {{< form-val "hh_k_ret" >}} pour le choix des énoncés et {{< form-val "hh_k_reg" >}} pour le registre&nbsp;; {{< form-val "hh_arb" >}}&nbsp;désaccords ont été arbitrés. Cet accord mesure la reproductibilité de la règle, non la validité des catégories ni l'absence d'un biais commun. Aucun codeur humain n'a relu l'échantillon&nbsp;: les comptes par registre restent exploratoires. Les [règles de relevé et de classement](/dette_formules_regles_classement.txt) sont publiées dans un fichier téléchargeable, avec l'empreinte de chaque fichier d'origine. Les vérifications chiffrées des formules, elles, ne dépendent pas de ce codage et se refont sur les sources.

</div>
</div>

{{< faq-visible colonnes="2" >}}

**Dans le dossier dette publique**

{{< pastilles label="Dans le dossier dette publique" >}}
- [Pourquoi la dette publique augmente-t-elle&nbsp;?](/pourquoi-la-dette-publique-augmente/)
- [Combien coûte la dette publique&nbsp;?](/cout-de-la-dette-publique/)
- [Qui paie vraiment la dette publique&nbsp;?](/qui-paie-la-dette-publique/)
- [Et ailleurs&nbsp;?](/dette-publique-comparaison-internationale/)
- [La dette publique peut-elle baisser&nbsp;?](/dette-publique-peut-elle-baisser/)
{{< /pastilles >}}

{{< appel-livre slug="dette-publique-qui-paie-vraiment" sur="Pour prolonger l’analyse" avis="non" >}}
Le chapitre&nbsp;9 du livre analyse par le langage des formules de ce type&nbsp;: qui parle, avec quel droit, en fermant quelles possibilités. Cette page confronte aux comptes celles de la séance du 8&nbsp;septembre 2025. Le livre examine aussi qui paie la dette, et les choix qui le décident.
{{< /appel-livre >}}

## D'où viennent ces chiffres {#sources}

**Les formules.** Assemblée nationale, compte rendu intégral de la séance du 8&nbsp;septembre 2025 (déclaration de politique générale suivie d'un vote, au titre de l'article&nbsp;49, alinéa&nbsp;1er, de la Constitution), *Journal officiel*, débats, p.&nbsp;7691 et suivantes. Les citations sont exactes&nbsp;; la page de chaque citation figure dans les données téléchargeables. Les {{< form-val "inv_n" >}}&nbsp;énoncés sur la dette ont été relevés par une règle écrite avant l'extraction des énoncés (après une première lecture partielle de la séance, ce que la règle déclare), puis toute la séance a été relue sans filtre pour vérifier qu'aucun n'avait été omis. Les onze cas viennent d'une liste de dix-huit formules relevées avant les calculs&nbsp;: sont retenues celles qui portent un chiffre testable par une série publiée&nbsp;; sont écartées les formules normatives ou sans grandeur mesurable («&nbsp;la France ne peut vivre éternellement à crédit&nbsp;»), et deux cas réunissent deux orateurs.

<div class="paire">
<div>

**Solde public.** Insee, [capacité ou besoin de financement des administrations publiques](https://www.insee.fr/fr/statistiques/2381402) depuis 1949, comptes nationaux base 2020. Déficit, dépenses, recettes et dette depuis 1995&nbsp;: Eurostat et Insee, jeux du dossier dette. Pour les comptes connus le jour de la séance&nbsp;: Insee, *Informations rapides* n°&nbsp;163 (dette au premier trimestre 2025, 26&nbsp;juin 2025, corrigée le 15&nbsp;juillet) et *Insee Première* n°&nbsp;2054 (comptes des administrations publiques en 2024, 28&nbsp;mai 2025). Les verdicts se jugent sur ces comptes&nbsp;; les comptes révisés depuis ne changent aucun verdict, mais ils changent la prédominance des dépenses ou des recettes sur 2019-2024.

</div>
<div>

**Taux.** Eurostat, [rendements des emprunts d'État à long terme](https://ec.europa.eu/eurostat/databrowser/view/irt_lt_mcby_m/default/table?lang=fr), moyennes mensuelles. Au jour&nbsp;: Banque de France, indices obligataires quotidiens (taux à dix ans à maturité constante, {{< form-val "f8_tec8" >}}&nbsp;% le 8&nbsp;septembre 2025)&nbsp;; Banque de Grèce, prix et rendements officiels des obligations de référence (plateforme HDAT, {{< form-val "f8_hdat8" >}}&nbsp;% le 8&nbsp;septembre, lu sur une copie archivée de sa page des trente derniers jours de bourse)&nbsp;; Banque de Grèce, *Note on the Greek economy* des 5 et 19&nbsp;septembre 2025, tableau&nbsp;7.1 (rendements à dix ans de la Grèce et de la France, même source pour les deux).

</div>
</div>

**Charge de la dette et enseignement.** Cour des comptes, [*La situation des finances publiques début 2025*](https://www.ccomptes.fr/fr/publications/la-situation-des-finances-publiques-debut-2025), p.&nbsp;70 (intérêts prévus) et synthèse du rapport du 2&nbsp;juillet 2025&nbsp;; Gouvernement, rapport sur les plafonds de dépenses du projet de loi de finances pour 2026, 15&nbsp;juillet 2025, p.&nbsp;3 et tableau des missions&nbsp;; Sénat, rapports sur les missions «&nbsp;Engagements financiers de l'État&nbsp;» et «&nbsp;Enseignement scolaire&nbsp;» (projet de loi de finances pour 2026, qui reprend les crédits de la loi de finances pour 2025). Dépense d'enseignement des administrations publiques&nbsp;: Eurostat, classification des fonctions des administrations publiques. La mission «&nbsp;Engagements financiers de l'État&nbsp;» contient la charge de la dette et d'autres dépenses&nbsp;: elle majore un peu la seule charge de la dette.

**Textes de campagne.** Sites de campagne des candidats, ou de leur parti à défaut, relevés au 2&nbsp;novembre 2026&nbsp;; liste des candidats déclarés à cette date, recoupée entre plusieurs médias. Chaque pièce est archivée avec son empreinte&nbsp;; pour les énoncés du tableau, son adresse figure dans les données téléchargeables. Un texte sans date lisible est jugé à sa date de relevé. Dette trimestrielle&nbsp;: Insee&nbsp;; dette de fin 2024 telle que publiée en mai 2025&nbsp;: *Insee Première* n°&nbsp;2054&nbsp;; missions de l'État (lois de finances pour 2025 et 2026, plafonds pour 2027)&nbsp;: rapports du gouvernement du 15&nbsp;juillet 2025, tableau&nbsp;1&nbsp;bis, et du 15&nbsp;juillet 2026, tableau&nbsp;2&nbsp;bis (lu sur une copie publiée par un tiers)&nbsp;; intérêts des administrations centrales prévus pour 2027&nbsp;: même rapport, tableau&nbsp;1&nbsp;; recettes pour le contrefactuel&nbsp;: Eurostat, édition du {{< form-val "hh_rec_rev_maj" >}}&nbsp;; détenteurs&nbsp;: Banque de France pour la dette négociable de l'État, Banque centrale européenne pour l'ensemble des administrations&nbsp;; retraites&nbsp;: Conseil d'orientation des retraites, rapport annuel de juin 2026. Le manque de recettes cumulé additionne, de 2018 à {{< form-val "hh_an_c" >}}, l'écart entre la part des recettes dans le PIB de 2017 et celle de chaque année, appliqué au PIB de l'année.

**Règles de jugement.** Un nombre rond est jugé à la précision qu'il annonce&nbsp;: 400&nbsp;milliards à la centaine près, 18&nbsp;millions à l'unité près. «&nbsp;Plus de&nbsp;» se vérifie au seuil, «&nbsp;bientôt&nbsp;» sur l'horizon des trajectoires publiées à la date, «&nbsp;stable&nbsp;» à un point de PIB près. «&nbsp;Depuis 2017&nbsp;» se lit de deux façons, depuis janvier ou depuis l'événement que la phrase désigne, et les deux verdicts sont donnés. Une donnée ou une prévision publiée après la séance peut éclairer un verdict, jamais le fonder. Ces seuils ont été arrêtés après la lecture des premières valeurs&nbsp;; deux verdicts y sont sensibles et le disent&nbsp;: les 1&nbsp;200&nbsp;milliards, à quelques milliards de la limite de l'arrondi, et la stabilité des dépenses depuis 2017, qui tient à un point près mais pas toujours à un demi-point.

**Méthode.** Les valeurs tirées des comptes et des taux sont lues par le script qui écrit la page. Celles tirées de documents publiés (Cour des comptes, rapport du gouvernement, Sénat, Banque de France, Banque de Grèce) sont transcrites, chacune avec sa page et son extrait, et vérifiées contre la pièce archivée. Le script s'arrête si une donnée ne remplit plus les conditions dont dépendent les principales phrases. Le protocole de test a été écrit avant les calculs&nbsp;; les règles de tolérance l'ont été après les premières valeurs et sont publiées comme telles. Six contre-analyses, réalisées par des modèles de langage et arbitrées par écrit point par point après retour aux sources, ont fait retirer des proportions trompeuses, corriger plusieurs verdicts, trouver le taux grec du jour de la séance et réorganiser la page. La même règle, fixer la fenêtre et l'objet avant de comparer, rapproche dans le working paper [AWP-09](/awp/awp-09/) trois lectures publiques réputées contradictoires.

{{< dette-methode >}}

{{< reutiliser figures="figures_dette_formules" jeu="dette_formules" sources="Assemblée nationale, Insee, Eurostat, Cour des comptes, Gouvernement, Sénat, Banque de France, Banque de Grèce" donnees="Le verdict de chacune des onze formules, avec la question posée et la question voisine ; le solde public depuis 1949, le déficit et la hausse de la dette année par année, les fenêtres des dépenses et des recettes (comptes de mai 2025 et comptes révisés), la hausse de la dette par date de départ, les taux à dix ans mensuels et au jour, les intérêts et l'enseignement selon trois périmètres, les comptes de l'inventaire ; pour les candidats de 2027, les comptes par registre et les énoncés testés, avec leurs pièces ; les séries chiffrées existent aussi en CSV, au format long." >}}
Sur onze cas chiffrés de la séance de l'Assemblée nationale du 8&nbsp;septembre 2025, beaucoup de montants résistent à la vérification, mais le verdict change souvent avec la date, l'unité, le périmètre ou l'année. Un seul montant reste exact sous toutes les variantes testées, un seul repose sur une erreur de définition établie. Aucune des conclusions qu'on en tire n'est démontrée par le chiffre.
{{< /reutiliser >}}
