# -*- coding: utf-8 -*-
# Relecture (lecture seule) apres le lot du 09/12/2026 : P856 de L'Odyssee des idees (Q138911733) vers sa fiche du
# site, presente une fois, langue P407 = francais seul ; P856 de Dette publique (Q138910896), presente une fois, langue
# francais seul (option acceptee par l'auteur le 09/12) et sa reference P854 gardee. Sortie 0 si les deux sont en
# place, 1 sinon. API wbgetentities (non mise en cache), jamais Special:EntityData, qui peut servir une version
# anterieure.
import json
import sys
import urllib.request

ODY = "https://stephane-lalut.com/livres/lodyssee-des-idees/"
DET = "https://stephane-lalut.com/livres/dette-publique-qui-paie-vraiment/"
REF_DET = "https://stephane-lalut.com/a-propos/"
u = ("https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=claims|info"
     "&ids=Q138911733|Q138910896")
d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "readback-script/1.0"}),
                                     timeout=60))["entities"]


def p856(qid, url):
    trouves = [c for c in d[qid]["claims"].get("P856", []) if c["mainsnak"].get("datavalue", {}).get("value") == url]
    langues = [q["datavalue"]["value"]["id"] for c in trouves for q in c.get("qualifiers", {}).get("P407", [])]
    refs = [x["datavalue"]["value"] for c in trouves for r in c.get("references", []) for x in r["snaks"].get("P854", [])]
    return len(trouves), langues, refs


ok = True
n, langues, _ = p856("Q138911733", ODY)
bon = n == 1 and langues == ["Q150"]
ok &= bon
print(f"Q138911733 revision {d['Q138911733'].get('lastrevid')}")
print(f"{'OK ' if bon else 'MANQUE'} P856 {ODY} : {n} declaration(s), langue {langues}")
n, langues, refs = p856("Q138910896", DET)
bon = n == 1 and langues == ["Q150"] and refs == [REF_DET]
ok &= bon
print(f"Q138910896 revision {d['Q138910896'].get('lastrevid')}")
print(f"{'OK ' if bon else 'MANQUE'} P856 {DET} : {n} declaration(s), langue {langues}, reference {refs}")
sys.exit(0 if ok else 1)
