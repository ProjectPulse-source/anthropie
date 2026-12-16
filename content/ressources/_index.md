---
title: "Ressources — données, dossiers et repères"
date: 2026-09-28  # mise en ligne de l'index (commit c664bc2) ; la date de mise à jour se déduit des ressources (page-date.html)
description: "Les chiffres du débat public circulent souvent sans leur source ni leur méthode. Les dossiers les reprennent aux séries officielles et aux textes, les recalculent et disent ce qu'ils montrent et ce qu'ils ne montrent pas : dette publique, école, institutions. Dans un espace distinct, l'auteur présente son cadre d'analyse, ses notions et ses outils documentaires."
# Index éditorial. La PRÉSENCE vient des pages elles-mêmes : une page entre ici en déclarant
# `ressource.bloc` dans son front matter (layouts/ressources/list.html). Ce fichier ne porte
# que l'ordre et l'intitulé des blocs. Un bloc inconnu arrête le build ; un bloc vide avertit.
# Arbitrage : .claude/external-audits/ARBITRATIONS/PRO-20260921-105434_arbitrage_2026-09-28.md
parcours:  # trois entrées en tête d'index, une par usage (auteur, 02/11/2026)
  - titre: "Découvrir"
    texte: "L'hypothèse de l'anthropie, sa définition et les notions qu'elle mobilise."
    lien: "Lire la définition"
    url: "/quest-ce-que-lanthropie/"
  - titre: "Chercher"
    texte: "Un chiffre ou une règle : dette, école, pouvoirs du président, repris aux séries et aux textes officiels."
    lien: "Aller aux dossiers"
    url: "#dette"
  - titre: "Réutiliser"
    texte: "Figures, données et citation prêtes à reprendre : les pages de données ont leur bloc « Réutiliser »."
    lien: "Voir un exemple"
    url: "/pourquoi-la-dette-publique-augmente/#reutiliser"
blocs:
  - id: dette
    titre: "Dette publique"
    barre: "propre"   # chaque page appelle `dossier-dette volet="…"` (questions, source, prolongements)
    dossier: true     # en-tête de dossier dans l'index (variante A, auteur, 06/10/2026)
    pastille: "Dossier dette publique"   # celle de la barre des pages
    bande_donnees: "dossier_dette"       # libellés des questions : data/dossier_dette.yaml, source de la barre
    chapo: "Pourquoi elle augmente, ce qu'elle coûte, qui la paie, ce qui se passe ailleurs et à quelles conditions elle peut baisser."
  - id: ecole
    titre: "École, lycée et université"
    dossier: true
    chapo: "Le niveau des élèves, leur maîtrise de la langue, le manque de professeurs, les chances d'admission dans le supérieur et la santé des étudiants : ce que les séries officielles établissent, et ce qu'elles ne disent pas."
    # Bloc créé le 07/10/2026 (ressource « Manque-t-il des professeurs au lycée ? », pendant la consultation nationale des
    # lycéens). Élargi le 23/10/2026 à l'université (décision de l'auteur ; chantier
    # 06_PROMOTION/RECHERCHE_MALAISE_ETUDIANT_2026-10-23). Chapô réécrit le 18/11/2026 pour nommer les questions du bloc,
    # supérieur compris, sans nombre (décision déléguée par l'auteur, lot enseignants-ecole-et-parcours, § D). Français seulement : pas de bloc dans _index.en.md tant qu'aucune page anglaise n'existe (exclusion déclarée).
  - id: enseigner
    titre: "Pour enseigner"
    dossier: true
    chapo: "Un dossier par discipline, des activités prêtes pour la classe : fiches élèves et corrigés, et en SES des figures et des données tirées des mêmes séries que les analyses."
    # UN DOSSIER PAR DISCIPLINE (auteur, 03/10/2026) : l'index montre une carte par discipline, qui ouvre la page à
    # onglets de ses thèmes. Les pages déclarent `ressource.discipline` et `ressource.theme` ; une discipline sans page
    # s'affiche grisée, sans lien (« à venir »), et prend sa carte active avec sa première page.
    disciplines:
      - id: "ses"
        titre: "Sciences économiques et sociales"
        court: "SES"
        nature: "SES — Première et Terminale"
        desc: "Chaque activité part d'une figure projetable et se prolonge en fiche élève imprimable, avec son corrigé et ses données."
        bouton: "Ouvrir le dossier SES"
      - id: "emc"
        titre: "Enseignement moral et civique"
        court: "EMC"
        nature: "EMC — Terminale"
        desc: "Chaque activité s'appuie sur les données publiques des pages du site et se prolonge en fiche élève imprimable, avec son corrigé."
        bouton: "Ouvrir le dossier EMC"
      - id: "litterature"
        titre: "Littérature"
        court: "Littérature"
        nature: "Français — Première"
        desc: "Chaque activité part de textes vérifiés dans leurs œuvres et se prolonge en fiche élève imprimable, avec son corrigé."
        bouton: "Ouvrir le dossier Littérature"
      - id: "philosophie"
        titre: "Philosophie"
  - id: promesses
    titre: "Promesses présidentielles : du pouvoir aux résultats"
    titre_barre: "Promesses présidentielles"   # pastille de la barre : le titre entier déborde à 390 px
    dossier: true
    chapo: "Qui peut décider, avec quels accords, dans quel délai — et comment vérifier le résultat ?"
    # Remplace le bloc « Pouvoir et institutions » (arbitrage PRO-20261005-153428, décision de l'auteur du 05/10).
  - id: ia
    # Quatrième territoire de l'auteur (décision du 04/12/2026, commande /dossier-ia-societe) : le dossier relie ses
    # textes publiés sur l'IA. Bloc d'une seule page pour l'instant (pas de barre) ; accueillera les ressources
    # internationales sur l'IA (arbitrage d'exécution du 04/12, point 8). Fiche : docs/conception/intelligence-artificielle-et-societe.md
    titre: "Intelligence artificielle et société"
    chapo: "L'intelligence artificielle comme fait économique, historique, politique, culturel et social : les textes de l'auteur parus en revue, ses livres et ses working papers, et la question qui les relie."
  - id: notions
    # Le cadre d'analyse de l'auteur (arbitrage PRO-20261025-225715, 25/10/2026) : la définition, les notions et le
    # Registre des coûts déportés, séparés des dossiers de faits, qui ne sont jamais présentés comme ses démonstrations.
    # L'identifiant `notions` est gardé : l'ancre /ressources/#notions est publiée. Le bloc « Corpus et documentation »
    # est retiré : le Registre vient ici, le répertoire de La Société du premier coup vit sous la page de son livre.
    titre: "L'anthropie : le cadre d'analyse de l'auteur"
    titre_barre: "Cadre d'analyse de l'auteur"   # ligne d'appartenance des pages (partials/ressource-appartenance.html)
    chapo: "L'hypothèse de l'auteur et sa définition, les notions qu'elle mobilise, chacune attribuée à qui l'a forgée, et le Registre qui l'applique à l'histoire longue."
  - id: guides
    titre: "Chiffres et règles, vérifiés à la source"   # remplace « Données et droit », ambigu pour quatre lecteurs sur sept ; vaut aussi pour la ligne d'appartenance des pages (13/11/2026)
    chapo: "Des questions du débat public, examinées dans les séries et les textes officiels : data centers, déchets radioactifs, découplage énergie-croissance, dépense imprévue, durée d’inscription des erreurs."
  - id: reperes
    titre: "Idées et méthode"
    chapo: "Des éclairages d’histoire des idées et de méthode : l’écriture, le pouvoir, la tabula rasa, les citations, la recherche hors institution."
  # Escales de L'Odyssée des idées en accès libre (décision de l'auteur du 08/12/2026 : la page rangée dans les ressources,
  # et quelques autres escales sur ce modèle, pour les réseaux et le référencement). Français seul : aucune page anglaise.
  - id: escales
    titre: "Escales de L’Odyssée des idées"
    titre_barre: "Escales en accès libre"
    chapo: "Le texte intégral d’escales du livre, tel que publié : à lire, à citer, à reproduire et à diffuser librement, avec mention de la source."
  # D'une citation à l'autre (Livresque des mots) : des citations qui se suivent dans le livre, dans son ordre, et leur
  # lecture par l'auteur (arbitrages du 16/12/2026 ; la page de méthode du livre tient lieu de page d'ouverture). Français seul.
  - id: citation-a-l-autre
    titre: "D’une citation à l’autre"
    titre_barre: "D’une citation à l’autre"
    chapo: "Des citations qui se suivent dans Livresque des mots, dans l’ordre du livre, et ce que l’une fait lire dans l’autre."
---

