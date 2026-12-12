# Fiche de conception — Qu'est-ce que l'effet rebond (paradoxe de Jevons) ?

<!-- Refonte de présentation du 26/10/2026 (demande de l'auteur : encadrés et graphes structurants). Fiche écrite après le
pilote de l'effet rebond et avant la publication ; la page n'est pas déclarée refondue : les étapes non faites sont dites
ci-dessous. -->

Page : `/effet-rebond/` (FR) · `/en/rebound-effect/` (EN) · ouverte le 2026-07-24 · fiche du 2026-10-26

## Forme

`notion` : une définition sourcée, son origine, sa frontière avec les notions voisines, un exemple et une limite ou un
contre-exemple. L'encadré « La notion en bref » les rend visibles en tête ; le schéma montre le mécanisme ; la comparaison
trace la frontière. Aucun chiffre publié, donc pas de jeu de données.

## Fiche de conception

### Question centrale

Pourquoi un gain d'efficacité énergétique ne réduit-il pas forcément la consommation totale ?

### Enjeu

Les politiques d'efficacité annoncent des économies que le rebond rogne ; le lecteur doit pouvoir dire pourquoi, et jusqu'où.

### Croyance initiale

Plus efficace veut dire moins consommé.

### Découverte principale

Le service devenu moins cher est davantage utilisé : par trois canaux (direct, indirect, macroéconomique), la reprise rogne le gain, et peut le dépasser (paradoxe de Jevons) — relecture R1, l. 4-5, 47-49 et 73, conformes à Jevons (ch. VII) et à Sorrell (2009). L'ampleur reste discutée : à l'échelle d'une économie, le rebond « pourrait effacer plus de la moitié » des économies attendues (Brockway et al., 2021, R1 § 1).

### Mécanisme explicatif

Le prix : l'efficacité abaisse le coût du service, la demande augmente (R1, l. 25a et 54, conformes à Jevons, ch. VII). Le postulat de Khazzoom-Brookes (Saunders, 1992) en est la version forte, à l'échelle de l'économie, qui reste discutée (R1, l. 12 et 26).

### Preuve décisive

Jevons, *The Coal Question* (1865) ; postulat de Khazzoom-Brookes ; Fressoz (*Sans transition*, 2024) sur l'addition des énergies.

### Pouvoir discriminant

Sans objet : la page ne publie aucune série ; ses schémas décrivent un mécanisme, ils ne départagent pas d'explications
(champ ajouté le 26/10/2026, arbitrage PRO-20261026-033434).

### Limite

L'ampleur de chaque canal varie selon les usages et les secteurs ; le rebond n'annule pas tout gain.

### Valeur finale

Distinguer efficacité et sobriété, et demander où le coût s'est déplacé.

### Singularité

Cette page existe parce qu'elle relie le rebond au cadre anthropique (effet boomerang, AWP-04), ce que le lecteur ne découvre pas dans l'entrée courte du glossaire (lue : une définition de trois phrases).

### Raccords

- Définition de l'anthropie — retenu (« Pour aller plus loin »).
- Livre — retenu (*ANTHROPIE*, exemplaire de consultation).
- Working paper — retenu : AWP-04 (lecture anthropique et encadré).
- Pages voisines — glossaire retenu (paradoxe de Jevons, effet boomerang).

## Fiche D0

Non faite pour cette refonte de présentation (motif : aucune fiche D0 antérieure dans la feuille de route GEO pour
cette page). Résultat visé au plus près de la finalité : une notion comprise et citée correctement (lecteurs, enseignants,
moteurs de réponse) ; état initial à relever au relevé J+60 déjà prévu pour l'architecture des ressources (25/10/2026).

## Étapes de la méthode

- Plan d'outils (`outils_du_produit.py ressource`) : fait le 26/10/2026 (méthode et fiche, LanguageTool, recette retenus ;
  MAGNIFIER et panel : voir ci-dessous).
- Protocole du type `notion` : fait le 26/10/2026 — l'encadré « La notion en bref » rend visibles définition, origine,
  frontière, exemple, limite ou portée, lecture anthropique, tous repris de la page (aucun fait nouveau).
- Scénarios d'architecture : deux pesés le 26/10/2026 — (a) figures SVG dessinées page par page, version téléphone à part ;
  (b) un organe commun en HTML et CSS (fiche, schéma en étages, comparaison, carte), contenu dans le front matter de
  chaque page. Retenu : (b), texte lisible, traduit et indexable, une seule mise en page qui passe en colonne.
- Panel avant / après : non fait (motif : refonte de présentation, texte de la page inchangé ; à décider par l'auteur).
- Contre-expertise de phase A : non faite (motif : aucune décision de fond en dépend).
- Gardes vues mordre : `glossaire-carte` arrête le build sur une ancre absente (témoin : `derisking-x`, build en échec,
  26/10/2026) ; `notion-comparaison` arrête le build sur une ligne au mauvais nombre de valeurs.
- Figures téléphone : faites — mise en page en colonne sous 600-680 px, mesurée à 320 et 390 px.
- Relecture de langue : faite le 26/10/2026 (LanguageTool FR et EN sur tous les textes des encadrés ; signalements
  tranchés : orthographe britannique des pages, « a commons », « marché de droits »).
- Fidélité à la page : faite le 26/10/2026 ; une ligne retirée parce qu'elle ne venait pas de la page (« Ce qu'elle
  gouverne », réversibilité sociale).
- Recette 320-1280 : faite le 26/10/2026 (10 pages × 4 largeurs, aucun débordement de page ni de composant).
- Gate éditorial : non fait (motif : présentation seule).
- Relecture phrase à phrase FR et EN du texte servi en entier : non faite (seuls les textes neufs relus) ; condition de
  `ressource.refonte`, qui n'est donc pas posée.
- Instantané de relecture : non fait (suit la relecture entière).
- Contre-expertise de la page : non faite.
- Accord de l'auteur : demandé avec le diff du 26/10/2026.

### Reprise du 16/11/2026 (lot « notions-b », `/reprise-ressource`, mode préparer)

- Relecture des sources par un relecteur neuf : faite (`06_PROMOTION/INTELLIGIBILITE_RESSOURCES_2026-11-11/LOTS/notions-b/SOURCES/effet-rebond_R1.md`), trois lignes sondées à la source par la session (`SONDES_SESSION.md`).
- Interventions : spécification rejouable `LOTS/notions-b/specs/effet-rebond.py` ; contrôle de la lettre justifié ligne à ligne.
- Juge interne à l'aveugle et jugement externe : voir `LOTS/notions-b/LOT.md`. `ressource.refonte` : non posée (relecture phrase à phrase entière et instantané à faire à la publication).

### Audit du 10/12/2026 (demande, littérature, écarts restants ; mode préparer)

- Audit : fait le 10/12/2026 (`06_PROMOTION/INTELLIGIBILITE_RESSOURCES_2026-11-11/LOTS/effet-rebond-1012/AUDIT.md`) : demande de la Search Console sur trois mois, page confrontée à la littérature (deux sources nouvelles lues par EconPapers), écarts de la relecture du 16/11 encore ouverts. Propositions I1 à I10, à la décision de l'auteur ; rien n'est modifié sur la page.
- Fiche D0 : non faite (motif : elle s'écrit à l'application ; état initial dans l'audit, § 1).

### Application du 10/12/2026 (décision de l'auteur : « B + applique et pousse »)

- Vérification contradictoire de l'audit : arbitrée (`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-10_ARBITRAGE_85220296_arbitrage.md`).
- Titre B de l'auteur : « Qu'est-ce que l'effet rebond, et quand devient-il un paradoxe de Jevons ? » ; adresse et ancres publiées inchangées ; trois sections neuves à ancre figée et une section « Sources ».
- Sources lues : résumés de Sorrell et al. 2009, Sorrell 2009, Brockway et al. 2021 (archives du 16/11), Gillingham et al. 2016 et Stern 2020 (EconPapers), Schütt et al. 2025 (page publique rendue, scripts refusés) ; GIEC ch. 5 (texte archivé, l. 256-273 et 1380) ; DOI vérifiés (Crossref). Marchetti 1994 : notice sans l'énoncé, exemple retiré.
- Protocole du type `notion` : fait (définition, origine, frontières avec le découplage et l'addition des énergies, exemple, limite).
- Relecture phrase à phrase FR et EN du texte servi : faite le 10/12/2026 (six maladresses corrigées) ; LanguageTool : aucun défaut bloquant ; `ressource.refonte` posé ; instantanés `docs/relectures/effet-rebond.txt` et `en__rebound-effect.txt`.
- Contrôles : `check-all --ci`, build, `typo_build`, balisage visible, liens, dates, rendu : à 0 ; recette 320 à 1 600 px FR et EN : OK.
- Gate éditorial (jugement, sans note) : exactitude tenu ; clarté tenu ; accroche partiel (le titre porte la question, le premier écran la définition) ; progression tenu ; originalité partiel (synthèse de la littérature par périmètre, aucun résultat propre) ; valeur finale tenu.
- Panel avant / après : non fait (motif : refonte décidée par l'auteur sur l'audit et sa vérification contradictoire).
- Jugement externe à l'aveugle de la page : non fait avant publication (motif : publication sur décision de l'auteur). Fait après : paquet du 10/12/2026 sur les deux versions servies, FR et EN, sous deux lettres tirées au sort (`D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\effet-rebond-1012\paquet_externe\`) ; réponse archivée avant lecture et arbitrée le 10/12 (`D:\PRO\.claude\external-audits\ARBITRATIONS\ENTRANTE_2026-12-10_JUGEMENT_EFFET_REBOND_0b4504f6_arbitrage.md`) : version en ligne confirmée, corrections à appliquer (`LOTS\effet-rebond-1012\CORRECTIONS_APRES_JUGEMENT.md` : conditionnel des mécanismes, scénario de référence, schéma non additif, cas de référence de Schütt et al., lu en entier ; lecture anthropique à la décision de l'auteur).
- Corrections après les jugements à l'aveugle : appliquées le 10/12/2026 sur décision de l'auteur (« oui pour D1 + applique et pousse ») : A01 à A20 et D1, FR et EN ; propagation au glossaire (entrée « Effet Jevons », FR et EN) ; `static/llms.txt` et page d'AWP-04 relus, inchangés (déjà justes). Contrôles : `check-all --ci`, build, `typo_build`, balisage visible, liens, dates, rendu, relecture (instantanés refaits, 247 phrases FR et EN) : à 0 ; LanguageTool : signalements tous faux (cellules de tableau, titres anglais, orthographe britannique) ; recette 320 à 1 600 px FR et EN : OK. Premier écran retesté (deux lecteurs, un témoin trompeur vu mordre) : conforme (`LOTS\effet-rebond-1012\JUGE\PREMIER_ECRAN_RESULTATS.md`).
- Fiche D0 : écrite le 10/12/2026 dans `D:\PRO\06_PROMOTION\FEUILLE_DE_ROUTE_GEO_RESSOURCES.md` ; carte des compétences : ligne de l'environnement mise à jour.
- Lectures intégrales (10/12/2026, `D:\PRO\06_PROMOTION\INTELLIGIBILITE_RESSOURCES_2026-11-11\LOTS\effet-rebond-1012\LECTURES_INTEGRALES.md`) : Brockway et al. (2021) lu dans sa version publiée, la page lui est fidèle ; Gillingham et al. (2016) : document de travail lu, version publiée non obtenue. Propositions 1 et 2 appliquées sur décision de l'auteur (« applique 1 et 2 »), FR et EN : ligne du tableau (revue de 33 études, moyennes de 58 et 71 % données comme un « indicateur grossier », résultats concordants dans l'ensemble, confiance restreinte par la dispersion des estimations et les limites des études ; p. 1, 3, 9, 11 et 15) ; plus de 70 % des études recensées simulent un gain sans coût et ponctuel (p. 15). Vocabulaire aligné sur la page du découplage (« 21 études fondées sur des modèles d'équilibre général »). Contrôles : `check-all --ci`, build, `typo_build`, balisage visible, liens, dates, rendu : à 0 ; relecture phrase à phrase des phrases nouvelles du texte servi (une répétition corrigée : « confiance limitée par les limites ») ; LanguageTool : 0 signalement ; instantanés refaits (248 phrases FR et EN) ; recette 320 à 1 600 px FR et EN : OK. Publication : site `83425354`, poussé le 10/12 sur « pousse » (déploiement 48615383770) ; version servie attestée (FR et EN).
- Propositions 3 à 5 (12/12/2026, décision de l'auteur : « Appliquer 3 à 5 maintenant ») : la version publiée de Gillingham et al. reste réservée aux abonnés, le PDF du site de G. Wagner est le texte de 2014 ; la page cite donc le document de travail comme tel et l'ajoute aux sources (page de RFF lue : titre, auteurs, 18/11/2014). Ligne du tableau : rebond microéconomique total le plus souvent de l'ordre de 20 à 40 %, effets de substitution et de revenu compris (p. 23) ; « En somme » : l'hypothèse qui explique en partie l'écart avec Brockway et al., la facilité de substitution entre l'énergie et les autres facteurs (Brockway et al., p. 8 ; Gillingham et al., p. 20) ; FAQ « Peut-on « corriger » l'effet rebond ? » : leur argument de bien-être (p. 2, 6 et 24). Contrôles : `check-all --ci` à 0 après correction du linter des compteurs (il lisait « 2014 working paper » comme un nombre d'AWP ; motif borné à trois chiffres, témoin vu mordre), build, `typo_build`, balisage visible, liens, dates, rendu : à 0 ; relecture phrase à phrase des phrases nouvelles du texte servi (trois maladresses corrigées) ; LanguageTool : 0 signalement en français, 2 faux en anglais (orthographe britannique de la page) ; instantanés refaits (253 phrases FR et EN) ; recette 320 à 1 600 px FR et EN : OK. Panel et vérification contradictoire : non faits (motif : ajouts localisés, tirés d'une source lue en entier, décidés par l'auteur). Publication : poussé le 12/12 sur « pousse » (`ead83fbc..d997b292`, fusion du commit du robot de veille `ead83fbc`) ; déploiement 48985458543 réussi ; version servie attestée (FR et EN : texte servi = build = instantané relu, 253 phrases, 0 écart ; témoin : une valeur altérée dans le build, écart vu) ; IndexNow 48985458487 : les deux adresses soumises.

