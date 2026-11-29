# -*- coding: utf-8 -*-
# Relecture (lecture seule) de l'item d'AWP-07 apres le lot du 29/11/2026 : les deux liens P953 de la version 2,
# chacun avec sa langue P407. Sortie 0 si les deux sont en place, 1 sinon.
import json
import sys
import urllib.request

QID = "Q140446195"
ATTENDU = {"https://zenodo.org/records/24650321": "Q150", "https://zenodo.org/records/24650322": "Q1860"}
u = f"https://www.wikidata.org/wiki/Special:EntityData/{QID}.json"
e = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "anthropie-site-readback/1.0"}),
                                     timeout=60))["entities"][QID]
print("revision", e.get("lastrevid"))
ok = True
for url, langue in ATTENDU.items():
    trouves = [c for c in e["claims"].get("P953", []) if c["mainsnak"].get("datavalue", {}).get("value") == url]
    langues = [q["datavalue"]["value"]["id"] for c in trouves for q in c.get("qualifiers", {}).get("P407", [])]
    bon = len(trouves) == 1 and langues == [langue]
    ok &= bon
    print(f"{'OK ' if bon else 'MANQUE'} {url} : {len(trouves)} declaration(s), langue {langues}")
print("P356", [c["mainsnak"]["datavalue"]["value"] for c in e["claims"].get("P356", [])])
sys.exit(0 if ok else 1)
