---
title: "Livres offerts — page d'essai"
description: "Choisissez un livre numérique offert : exemplaires financés par leur auteur."
# Page d'ESSAI du gabarit des comités. Elle n'attribue rien tant que le comité « essai » n'est pas inscrit au guichet
# (python gift.py partner add --id essai --name "Essai" --quota 1) : le guichet répond alors « offre inactive ».
partner: "essai"
partenaire: "Comité d'essai"
og_title: "Votre comité vous offre un livre numérique"  # « Comité d'essai vous offre… » se lisait sans article
public: "bénéficiaires"
intro: "Six livres pour découvrir, comprendre ou s'évader : choisissez celui qui vous tente."
ordre: ["lodyssee-des-idees", "dette-publique-qui-paie-vraiment", "livresque-des-mots", "la-societe-du-premier-coup", "un-president-peut-il-tenir-ses-promesses", "anthropie-ordre-ici-dette-ailleurs"]
# Ordre de présentation générale (auteur, 02/12/2026 : « pour une présentation générale, cet ordre me paraît bon », modèle atscaf-24) ; une page ciblée garde l'ordre le plus pertinent pour sa cible.
fin: 2027-03-31
noindex: true
lang_repli: "/en/books/"
_build:
  list: never
  render: always
---
