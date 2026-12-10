# -*- coding: utf-8 -*-
"""Veille EXTERIEURE du guichet des livres offerts (auteur, 10/12/2026).

    python scripts/veille_guichet.py [--seuil-heures 3]

Ce que le poste de l'auteur ne peut pas signaler lui-meme : il est eteint ou sans reseau, son jeton a expire, ou le
guichet en ligne ne repond plus. Le cerveau local ecrit l'heure de sa derniere synchronisation aboutie sur l'etagere
(meta.last_sync) ; le guichet la rend dans /stock (champ « sync »). Ce script, lance chaque heure par
.github/workflows/guichet-veille.yml depuis un serveur de GitHub, lit /stock et imprime :

    OK<TAB>detail                      rien a signaler
    PANNE<TAB>titre du ticket<TAB>detail    une ligne par anomalie ; le workflow ouvre UN ticket par titre

Le titre porte le jour : une panne qui dure n'ouvre qu'un ticket par jour. Sortie 0 dans tous les cas (le workflow
decide) ; aucune ecriture, aucune attribution possible (lecture de /stock seulement).

Anomalies : guichet injoignable ; guichet ferme ; battement absent ; battement plus vieux que le seuil ; page de
demonstration inactive (partenaire essai-comites inconnu du guichet). Un titre vide en rayon n'ouvre pas de ticket
(l'alerte de stock du guichet s'en charge) : il est seulement dit dans le detail.

Condition de mort : avec l'offre (dotations en cours jusqu'au 31/03/2027). A cette date, supprimer ce fichier et
.github/workflows/guichet-veille.yml.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import time
import urllib.error
import urllib.request

GUICHET = "https://gift-guichet.stephane-lalut.workers.dev"
TEMOIN = "essai-comites"          # partenaire des pages de demonstration : doit toujours etre actif
TITRES = 6


def lire(url: str, essais: int = 3, attente: float = 10.0):
    """(statut HTTP ou None, corps JSON ou None, erreur). Trois essais : un hoquet n'est pas une panne."""
    erreur = ""
    for n in range(essais):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "veille-guichet/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, json.loads(r.read().decode("utf-8")), ""
        except urllib.error.HTTPError as e:
            try:
                return e.code, json.loads(e.read().decode("utf-8")), ""
            except Exception:  # noqa: BLE001
                erreur = "HTTP %d, reponse illisible" % e.code
        except Exception as e:  # noqa: BLE001 -- reseau, DNS, delai, JSON
            erreur = type(e).__name__
        if n + 1 < essais:
            time.sleep(attente)
    return None, None, erreur


def diagnostic(statut, corps, erreur, maintenant: dt.datetime, seuil_heures: float) -> list[tuple[str, str]]:
    """Liste de (titre du ticket, detail). Vide : rien a signaler."""
    jour = maintenant.strftime("%d/%m/%Y")
    if corps is None:
        return [("Guichet des livres offerts : injoignable (%s)" % jour,
                 "Aucune reponse lisible de /stock apres trois essais (%s). Les pages de l'offre affichent "
                 "« Exemplaires momentanement indisponibles »." % (erreur or "sans detail"))]
    if not corps.get("ok"):
        return [("Guichet des livres offerts : ferme (%s)" % jour,
                 "/stock repond HTTP %s sans « ok » : le guichet est ferme (interrupteur meta.enabled) ou en erreur. "
                 "Sur le poste : python gift.py guichet." % statut)]
    pannes = []
    sync = corps.get("sync")
    if not sync:
        pannes.append(("Guichet des livres offerts : battement absent (%s)" % jour,
                       "/stock ne rend pas l'heure de la derniere synchronisation (champ « sync ») : le Worker en "
                       "ligne n'est plus celui du depot, ou le cerveau local n'a jamais synchronise."))
    else:
        try:
            vu = dt.datetime.strptime(sync, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=dt.timezone.utc)
            age = (maintenant - vu).total_seconds() / 3600
        except ValueError:
            vu, age = None, None
        if age is None or age > seuil_heures:
            pannes.append(("Guichet des livres offerts : cerveau local muet (%s)" % jour,
                           "Derniere synchronisation aboutie : %s UTC, soit %s. Seuil : %g h. Tant que cela dure, le "
                           "rayon n'est plus reapprovisionne et les liens non acceptes ne sont plus repris. Causes "
                           "frequentes : poste eteint ou sans reseau, jeton Cloudflare expire, tache planifiee "
                           "arretee. Sur le poste : data/gift.log, puis python gift.py guichet."
                           % (sync, ("il y a %.1f h" % age) if age is not None else "date illisible", seuil_heures)))
    if corps.get("partner") is None:
        pannes.append(("Guichet des livres offerts : page de demonstration inactive (%s)" % jour,
                       "Le partenaire « %s » est inconnu du guichet, inactif ou echu : les pages de demonstration "
                       "citees dans les courriels affichent « Cette offre n'est pas ou plus active »." % TEMOIN))
    return pannes


def main() -> int:
    ap = argparse.ArgumentParser(description="Veille exterieure du guichet des livres offerts")
    ap.add_argument("--seuil-heures", type=float, default=3.0,
                    help="age du battement au-dela duquel le cerveau local est dit muet (defaut : 3)")
    a = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    maintenant = dt.datetime.now(dt.timezone.utc)
    statut, corps, erreur = lire("%s/stock?p=%s" % (GUICHET, TEMOIN))
    pannes = diagnostic(statut, corps, erreur, maintenant, a.seuil_heures)
    stock = (corps or {}).get("stock") or {}
    en_rayon = sum(1 for v in stock.values() if v is True)
    suffixe = " Titres en rayon : %d sur %d." % (en_rayon, TITRES)
    if pannes:
        for titre, detail in pannes:
            print("PANNE\t%s\t%s%s" % (titre, detail, suffixe if corps else ""))
    else:
        print("OK\tguichet ouvert, derniere synchronisation %s UTC, compteur de la demonstration %s.%s"
              % (corps.get("sync"), corps.get("partner"), suffixe))
    return 0


if __name__ == "__main__":
    sys.exit(main())
