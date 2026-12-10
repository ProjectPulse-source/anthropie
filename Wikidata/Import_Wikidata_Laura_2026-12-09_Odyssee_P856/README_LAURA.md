# Wikidata — *L'Odyssée des idées* reliée à sa fiche du site (2026-12-09)

> ✅ **EXÉCUTÉ ET RELU le 10/12/2026.** `deeplink_complet.txt` passé par Laura : six modifications, un seul lot
> QuickStatements (`#temporary_batch_1796871976615`, 10/12/2026 à 03 h 06 UTC), soit les six commandes lues sans
> écriture le 09/12. *L'Odyssée des idées* (Q138911733) : P856 `…/livres/lodyssee-des-idees/` créée, langue Q150,
> révision **2580330803**. *Dette publique* (Q138910896) : ancienne P856 retirée puis recréée, langue Q150 seule,
> référence `https://stephane-lalut.com/a-propos/` gardée, révision **2580330831**. Relecture par l'API
> (`python lire_item.py`, sortie 0) : une seule P856 par item, langue `['Q150']`. Avant le lot, la même relecture
> sortait 1. `scripts/check-wikidata-registre.py` : « Parité Wikidata <-> registre. OK » (24 items, 24 QID). Rien à
> reporter côté site : les QID ne changent pas.

**Pour Laura** : un seul lien, **`deeplink_complet.txt`** (les deux lots ci-dessous, l'option *Dette publique* ayant
reçu l'accord de l'auteur le 09/12/2026 : « oui pour Dette »). Copier le lien depuis le fichier lui-même (jamais depuis
une copie collée dans une conversation : le 20/11, des adresses ont été coupées par une espace), vérifier d'être
connectée au compte habituel, puis **« Run »** (pas « Run in background » : retrait puis recréation sur un même item,
qui ne doit pas s'écrire en parallèle). *(Repli : coller `lot_complet.txt` en mode Import.)* Prévenir Stéphane
ensuite : rien à renvoyer, les QID ne changent pas. `deeplink.txt` et `deeplink_optionnel_dette_P407.txt` restent les
deux lots d'origine : ne pas les lancer en plus.

| Item | Œuvre | Changement |
|---|---|---|
| **Q138911733** | *L'Odyssée des idées* | ajout : site officiel (P856) `https://stephane-lalut.com/livres/lodyssee-des-idees/`, langue (P407) français (Q150) |
| **Q138910896** | *Dette publique : qui paie vraiment ?* | P856 `https://stephane-lalut.com/livres/dette-publique-qui-paie-vraiment/` : langue français seul (au lieu de français et anglais britannique), référence existante gardée |

## Pourquoi

Les autres livres de l'auteur portent déjà ce lien, en P856 vers leur fiche du site : ANTHROPIE (Q138827344) et son
édition anglaise (Q140645013), *Dette publique* (Q138910896), *La Société du premier coup* (Q141072263), *Un président
peut-il tenir ses promesses ?* (Q141640333), *Livresque des mots* (Q140517745) ; relu par l'API le 09/12/2026.
*L'Odyssée* est le seul sans. Le maillage de mai le prévoyait « si une page dédiée existe »
(`wikidata_maillage_lalut_v1.md`, l. 245) ; la fiche existe depuis le 03/07/2026 et n'avait jamais été reliée. Elle
mène aux six escales du livre publiées en texte intégral (08-09/12/2026).

Décision de l'auteur, 09/12/2026 : « ajoute la P973 sur Wikidata ». La propriété en usage pour ce lien sur tous ses
autres livres est P856 : le lot pose donc P856, pour le même lien. P973 (« décrit à l'URL ») reste aux pages de tiers
qui décrivent une œuvre.

Inchangé : toutes les autres déclarations. Rien à reporter sur le site : `data/works.yaml` et la fiche portent déjà le
QID (`sameAs` en place).

Lots lus sans écriture par l'API d'import de QuickStatements le 09/12 : principal `status: OK`, 2 commandes
(déclaration, qualificatif) ; option `status: OK`, 4 commandes. Relecture avant le lot : `python lire_item.py` sort 1
(P856 absent).

## Dette publique : option acceptée par l'auteur (09/12/2026, « oui pour Dette »)

`lot_optionnel_dette_P407.txt` : la déclaration P856 de *Dette publique* (Q138910896) est qualifiée « français » **et
« anglais britannique »** (Q7979), alors que la fiche n'existe qu'en français. C'est le défaut corrigé le 02/12 sur
l'item de l'auteur, et la même forme de correction : retrait, puis recréation avec la seule langue française et sa
référence existante (`https://stephane-lalut.com/a-propos/`). Réuni au lot principal dans `lot_complet.txt` (3 lignes),
lu sans écriture par QuickStatements le 09/12 : `status: OK`, 6 commandes (déclaration et qualificatif de *L'Odyssée* ;
retrait, déclaration, qualificatif et référence de *Dette publique*). Relecture avant le lot : sortie 1 (*L'Odyssée* :
0 déclaration ; *Dette publique* : langues Q150 et Q7979).

## Après exécution

`python lire_item.py` (sortie 0 attendue : les deux items) ; consigner ici la révision ;
`python scripts/check-wikidata-registre.py`.
