# Wikidata — nouvelle version d'AWP-04 (2026-12-03)

> ✅ **EXÉCUTÉ ET RELU le 03/12/2026.** Relecture par l'API (`python lire_item.py`, sortie 0), révision
> **2577209190** : libellés FR et EN = titres v2 ; trois alias v1 présents ; descriptions FR et EN ;
> `zenodo.org/records/24768004` présent une fois, langue Q150 ; `…/24768021` présent une fois, langue Q1860 ; P356
> inchangé (`10.5281/ZENODO.19269244`). Avant le lot, la même relecture sortait 1 (révision 2500771212, tout manquait).
> `scripts/check-wikidata-registre.py` : « Parité Wikidata <-> registre. OK ». Rien à reporter côté site : le QID ne
> change pas. Lot lu sans écriture par QuickStatements avant exécution : `status: OK`, 11 commandes.

Laura — le working paper AWP-04 a une version 2 publiée sur Zenodo le 03/12/2026, en français et en anglais, **sous un
nouveau titre**. L'item existe déjà ; il s'agit de lui donner le titre de la version 2, de garder ceux de la version 1 en
alias, d'ajuster sa description (la v2 ne présente plus la transition comme un déplacement acquis) et d'ajouter les pages
Zenodo de la nouvelle version, comme le 29/11 pour AWP-07.

| Item | Œuvre | Changements |
|---|---|---|
| **Q139771992** | AWP-04, version 2 | libellés FR et EN = titres v2 ; alias = titres v1 (FR, EN, et la variante anglaise du PDF v1) ; descriptions FR et EN ; texte intégral P953 `zenodo.org/records/24768004` (français Q150) et `…/24768021` (anglais Q1860) |

Inchangé : le DOI de l'item (P356 `10.5281/ZENODO.19269244`, celui de la v1, valeur unique, qui continue de désigner
l'article), la date P577 (2026-03-10) et les liens existants.

## Comment faire

1. **Ouvrir le fichier `deeplink.txt`** et copier son lien depuis le fichier lui-même (jamais depuis une copie collée
   dans une conversation : le 20/11, des adresses ont été coupées par une espace). Il ouvre QuickStatements avec le lot
   chargé (9 lignes). *(Le 03/12, le lien a aussi été ouvert directement dans le navigateur.)*
2. Vérifier d'être connectée, puis **« Run »** : lot de déclarations avec qualificatifs sur un même item, qui ne doit pas
   s'écrire en parallèle (leçon du 20/11).
   *(Repli : coller `lot.txt` en mode Import.)*
3. Prévenir Stéphane : rien à renvoyer, le QID ne change pas.
