# Wikidata — nouvelle version d'AWP-07 (2026-11-29)

> ✅ **EXÉCUTÉ ET RELU le 29/11/2026.** Relecture par l'API (`python lire_item.py`, sortie 0), révision
> **2576065660** : `zenodo.org/records/24650321` présent une fois, langue Q150 ; `…/24650322` présent une fois, langue
> Q1860 ; P356 inchangé (`10.5281/ZENODO.21200286`). `scripts/check-wikidata-registre.py` : 24 items avec P50 → auteur,
> 24 QID au registre, « Parité Wikidata <-> registre. OK » (sortie 0). Rien à reporter côté site : le QID ne change pas.

Laura — le working paper AWP-07 (*La boucle anthropique*) a une version 2 publiée sur Zenodo le 29/11/2026, en français
et en anglais. L'item existe déjà ; il s'agit seulement d'y ajouter les pages Zenodo de la nouvelle version, comme le
20/11 pour AWP-02, AWP-03 et AWP-08.

| Item | Œuvre | Ajouts (texte intégral P953, langue P407) |
|---|---|---|
| **Q140446195** | AWP-07, version 2 | `zenodo.org/records/24650321` (français Q150) ; `…/24650322` (anglais Q1860) |

Inchangé : le DOI de l'item (P356 `10.5281/ZENODO.21200286`, celui de la v1, valeur unique, qui continue de désigner
l'article) et les liens existants. État relu par l'API le 29/11 (lecture seule) : aucun des deux liens n'est présent.
Lot lu sans écriture par l'API d'import de QuickStatements le 29/11 : `status: OK`, **4 commandes** (2 liens et leurs
2 qualificatifs de langue).

## Comment faire

1. **Ouvrir le fichier `deeplink.txt`** et copier son lien depuis le fichier lui-même (jamais depuis une copie collée
   dans une conversation : le 20/11, des adresses ont été coupées par une espace). Il ouvre QuickStatements avec le lot
   chargé (2 lignes).
2. Vérifier d'être connectée, puis **« Run »** : c'est un lot de déclarations avec qualificatifs sur un même item, qui
   ne doit pas s'écrire en parallèle (leçon du 20/11).
   *(Repli : coller `lot.txt` en mode Import.)*
3. Prévenir Stéphane : rien à renvoyer, le QID ne change pas.
