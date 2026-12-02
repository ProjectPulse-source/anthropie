# Lot Wikidata du 02/12/2026 — corrections factuelles de l'audit SEO/GEO (décision de l'auteur)

**Pour Laura** : ouvrir le lien de `deeplink.txt` dans QuickStatements, connectée au compte habituel, et lancer
(12 lignes, 4 éléments). **Ne pas lancer** `deeplink_optionnel_C3.txt` sans l'accord écrit de l'auteur.

## Ce que fait le lot, et pourquoi

Corrections décidées par l'auteur le 02/12/2026 (`06_PROMOTION\AUDIT_ANTHROPIE_FR_EN_2026-12-01\ARBITRAGE_Definitif_SEO_GEO_2026-12-02.md`,
A3, A4, A9, D5). État relu par l'API le 02/12 avant d'écrire.

| Élément | Avant | Après | Motif |
|---|---|---|---|
| Concept *Anthropie* Q138827949, P973 page FR | langue P407 = français **et anglais britannique** | français seul | la page est en français |
| Q138827949, P973 page EN | `/en/what-is-anthropy/` (alias `noindex` qui redirige) | `/en/quest-ce-que-lanthropie/` (page canonique), anglais | le lien doit viser la page, pas son alias |
| Auteur Q138909233, P856 site | français **et anglais britannique** ; références `/` et `/en/` | français **et anglais** (Q1860) ; mêmes références | le site est bilingue FR/EN, pas en anglais britannique |
| AWP-07 Q140446195, P953 | trois URL sans langue | langue ajoutée : v1 Zenodo FR, page FR → français ; page EN → anglais | les autres AWP qualifient déjà leurs URL |
| Série Q139040913 | libellé anglais « Anthropie Working Papers » | libellé anglais « Anthropy Working Papers », alias anglais « Anthropie Working Papers » | une série, deux dénominations (nom des PDF anglais déposés) |

Forme : retrait de la déclaration puis recréation, avec ses références (même modèle que les lots du 04/10, du 23/10
et du 31/10 ; ajouter un qualificatif à une déclaration existante s'est déjà terminé en vert sans rien écrire). Les
P953 d'AWP-07, sans référence ni qualificatif, reçoivent leur qualificatif par fusion sur la même valeur.

## Optionnel, sur décision de l'auteur (C3)

`batch_optionnel_C3_P1343.txt` : P1343 (décrit par la source) du concept → AWP-01 (Q139771989), qui en donne la
définition formelle. Admissible au regard de la règle (la source décrit effectivement le sujet). L'édition anglaise
du livre n'est **pas** ajoutée : elle est une édition de l'œuvre déjà citée (Q138827344), ce serait un doublon.

## Signalé, non corrigé (hors liste arbitrée)

La série Q139040913 a pour nature (P31) « article scientifique » (Q13442814) : une série n'est pas un article. À
trancher par l'auteur ; non modifié ici.

## Après exécution

Relire les quatre éléments par l'API (`wbgetclaims`) : P973 du concept = deux URL, langues fr / en ; P856 de
l'auteur = fr + en, deux références ; P953 d'AWP-07 tous qualifiés ; libellé et alias anglais de la série.
Consigner la révision ici, puis `python scripts/check-wikidata-registre.py`.
