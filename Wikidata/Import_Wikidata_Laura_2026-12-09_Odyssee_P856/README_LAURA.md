# Wikidata — *L'Odyssée des idées* reliée à sa fiche du site (2026-12-09)

**Pour Laura** : une seule commande. Ouvrir `deeplink.txt` et copier le lien depuis le fichier lui-même (jamais depuis
une copie collée dans une conversation : le 20/11, des adresses ont été coupées par une espace), vérifier d'être
connectée au compte habituel, puis **« Run »**. *(Repli : coller `lot.txt` en mode Import.)* Prévenir Stéphane ensuite :
rien à renvoyer, le QID ne change pas. **Ne pas lancer** `deeplink_optionnel_dette_P407.txt` sans l'accord écrit de
l'auteur.

| Item | Œuvre | Ajout |
|---|---|---|
| **Q138911733** | *L'Odyssée des idées* | site officiel (P856) `https://stephane-lalut.com/livres/lodyssee-des-idees/`, langue (P407) français (Q150) |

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

## Option, sur accord de l'auteur seulement

`deeplink_optionnel_dette_P407.txt` (`lot_optionnel_dette_P407.txt`) : la déclaration P856 de *Dette publique*
(Q138910896) est qualifiée « français » **et « anglais britannique »** (Q7979), alors que la fiche n'existe qu'en
français. C'est le défaut corrigé le 02/12 sur l'item de l'auteur, et la même forme de correction : retrait, puis
recréation avec la seule langue française et sa référence existante (`https://stephane-lalut.com/a-propos/`).

## Après exécution

`python lire_item.py` (sortie 0 attendue) ; consigner ici la révision ; `python scripts/check-wikidata-registre.py`.
