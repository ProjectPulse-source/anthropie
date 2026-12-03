# -*- coding: utf-8 -*-
# Relecture (lecture seule) de l'item d'AWP-04 apres le lot du 03/12/2026 : titres de la version 2 en libelles, titres
# de la version 1 en alias, descriptions, et les deux liens P953 de la version 2, chacun avec sa langue P407.
# Sortie 0 si tout est en place, 1 sinon.
import json
import sys
import urllib.request

QID = "Q139771992"
LIBELLES = {"fr": "Transition énergétique : les gains environnementaux résistent-ils au changement de périmètre ?",
            "en": "Energy Transition: Do Environmental Gains Hold Across System Boundaries?"}
ALIAS = {"fr": ["Transition énergétique ou transfert entropique ?"],
         "en": ["Energy transition or entropic transfer?", "Energy Transition, or Anthropic Transfer?"]}
DESCRIPTIONS = {"fr": "Working paper de Stéphane Lalut sur la transition énergétique et les effets de périmètre (AWP-04, 2026)",
                "en": "Working paper by Stéphane Lalut on the energy transition and boundary effects (AWP-04, 2026)"}
LIENS = {"https://zenodo.org/records/24768004": "Q150", "https://zenodo.org/records/24768021": "Q1860"}
u = f"https://www.wikidata.org/wiki/Special:EntityData/{QID}.json"
e = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "anthropie-site-readback/1.0"}),
                                     timeout=60))["entities"][QID]
print("revision", e.get("lastrevid"))
ok = True
for l, v in LIBELLES.items():
    bon = e["labels"].get(l, {}).get("value") == v
    ok &= bon
    print(f"{'OK ' if bon else 'MANQUE'} libelle {l}")
for l, vs in ALIAS.items():
    have = [a["value"] for a in e.get("aliases", {}).get(l, [])]
    for v in vs:
        ok &= v in have
        print(f"{'OK ' if v in have else 'MANQUE'} alias {l} : {v}")
for l, v in DESCRIPTIONS.items():
    bon = e["descriptions"].get(l, {}).get("value") == v
    ok &= bon
    print(f"{'OK ' if bon else 'MANQUE'} description {l}")
for url, langue in LIENS.items():
    trouves = [c for c in e["claims"].get("P953", []) if c["mainsnak"].get("datavalue", {}).get("value") == url]
    langues = [q["datavalue"]["value"]["id"] for c in trouves for q in c.get("qualifiers", {}).get("P407", [])]
    bon = len(trouves) == 1 and langues == [langue]
    ok &= bon
    print(f"{'OK ' if bon else 'MANQUE'} {url} : {len(trouves)} declaration(s), langue {langues}")
print("P356", [c["mainsnak"]["datavalue"]["value"] for c in e["claims"].get("P356", [])])
sys.exit(0 if ok else 1)
