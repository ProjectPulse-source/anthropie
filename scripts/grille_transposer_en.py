"""Transpose une composition française à la page anglaise de la même ressource (règle « Une grille, deux compositions »).

  python scripts/grille_transposer_en.py <slug> <dossier_compositions> ["coupe anglaise" ...]

Lit la page française telle qu'elle est dans HEAD (avant composition) et sa composition <slug>.json, la page anglaise
de travail et ses coupes (données en argument, mêmes articulations que les coupes françaises), fait correspondre les
blocs par leur type (difflib) et écrit <slug>.en.json. Chaque paire transposée est affichée avec le début et la longueur
de ses blocs anglais : la correspondance se lit avant d'appliquer ; la mesure à l'écran tranche ensuite les hauteurs.
"""
import difflib, importlib.util, json, subprocess, sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("m", ICI / "grille_paires.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)


def main(slug, COMP, coupes_en):
    C = json.loads((COMP / f"{slug}.json").read_text(encoding="utf-8"))
    fr = subprocess.run(["git", "show", f"HEAD:content/{slug}/_index.md"], capture_output=True).stdout.decode("utf-8").replace("\r\n", "\n")
    _, cf = m.separer(fr); cf = m.couper(cf, C.get("coupes", [])); BF = m.blocs(cf)
    _, ce = m.separer(m.lire(f"content/{slug}/_index.en.md")[0]); ce = m.couper(ce, coupes_en); BE = m.blocs(ce)
    sm = difflib.SequenceMatcher(None, [b[2] for b in BF], [b[2] for b in BE], autojunk=False); mp = {}
    for a, b, n in sm.get_matching_blocks():
        for i in range(n): mp[a + i] = b + i
    paires, out = [], []
    for g, d in C["paires"]:
        if any(i not in mp for i in g + d): out.append(f"FR {g}|{d} : SANS CORRESPONDANCE (non transposée)"); continue
        ge, de = [mp[i] for i in g], [mp[i] for i in d]; paires.append([ge, de])
        txt = lambda L: " + ".join(m.visible(BE[i][3])[:42] + f"({len(m.visible(BE[i][3]))})" for i in L)
        out.append(f"FR {g}|{d} -> EN {ge}|{de} :: {txt(ge)}  ||  {txt(de)}")
    duos = [[mp[k], [mp[i] for i in lec]] for k, lec in C.get("duos", []) if k in mp and all(i in mp for i in lec)]
    json.dump({"page": f"content/{slug}/_index.en.md", "coupes": coupes_en, "duos": duos, "paires": paires,
               "reference": f"transposée de {slug}.json (correspondance des blocs par type, lue paire par paire)"},
              open(COMP / f"{slug}.en.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.stdout.buffer.write((f"== {slug}\n" + "\n".join(out) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main(sys.argv[1], Path(sys.argv[2]), sys.argv[3:])
