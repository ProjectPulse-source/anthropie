# -*- coding: utf-8 -*-
# Relecture (lecture seule) apres le lot du 09/12/2026 : P856 de L'Odyssee des idees (Q138911733) vers sa fiche du
# site, presente une fois, langue P407 = francais seul. Affiche aussi l'etat de l'option (P856 de Dette publique,
# Q138910896), sans effet sur la sortie. Sortie 0 si le lot principal est en place, 1 sinon.
# API wbgetentities (non mise en cache), jamais Special:EntityData, qui peut servir une version anterieure.
import json
import sys
import urllib.request

ODY = "https://stephane-lalut.com/livres/lodyssee-des-idees/"
DET = "https://stephane-lalut.com/livres/dette-publique-qui-paie-vraiment/"
u = ("https://www.wikidata.org/w/api.php?action=wbgetentities&format=json&props=claims|info"
     "&ids=Q138911733|Q138910896")
d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "readback-script/1.0"}),
                                     timeout=60))["entities"]


def p856(qid, url):
    trouves = [c for c in d[qid]["claims"].get("P856", []) if c["mainsnak"].get("datavalue", {}).get("value") == url]
    langues = [q["datavalue"]["value"]["id"] for c in trouves for q in c.get("qualifiers", {}).get("P407", [])]
    return len(trouves), langues


n, langues = p856("Q138911733", ODY)
ok = n == 1 and langues == ["Q150"]
print("Q138911733 revision", d["Q138911733"].get("lastrevid"))
print(f"{'OK ' if ok else 'MANQUE'} P856 {ODY} : {n} declaration(s), langue {langues}")
n, langues = p856("Q138910896", DET)
etat = "francais seul" if (n == 1 and langues == ["Q150"]) else "non corrige"
print(f"(option) Q138910896 revision {d['Q138910896'].get('lastrevid')} : P856 {n} declaration(s), langue {langues}"
      f" -> {etat}")
sys.exit(0 if ok else 1)
