"""Composition des paires de la règle « Une grille, deux compositions » (auteur, 17/12/2026), dans la source Markdown.
Règle : CLAUDE.md du site, section du même nom. Compositions des pages, avec le motif de chaque paire : dossier du
chantier (D:\\PRO\\06_PROMOTION\\_ARCHIVE\\DIRECTION_ARTISTIQUE_2026-12-16\\COMPOSITIONS\\ après sa clôture).

  python scripts/grille_paires.py lister <page.md> [composition.json]   blocs de premier niveau (coupes de la composition faites)
  python scripts/grille_paires.py appliquer <page.md> <composition.json>  coupes, duos, paires ; contrôle d'invariance du texte

composition.json : {"coupes": ["début de la phrase qui ouvre le nouveau paragraphe", ...],
                    "duos": [[k, [i, ...]], ...],             figure k (nue ou déjà en duo) et sa lecture à droite
                    "paires": [[[i, ...], [j, ...]], ...]}   indices du listing APRÈS les coupes.
Un duo prend les blocs qui SUIVENT la figure : une figure nue est enveloppée (figure-lecture), une figure déjà en duo
reçoit les blocs dans sa lecture, après le résultat en une phrase. L'ordre de lecture ne change jamais.
Une coupe insère un saut de paragraphe devant une phrase (aucun caractère changé) ; une paire enveloppe des blocs
CONTIGUS : <div class="paire"><div>gauche</div><div>droite</div></div>. Le texte de la page, lignes vides et enveloppes
retirées, doit rester identique caractère pour caractère : sinon rien n'est écrit.
"""
import json, re, sys
from pathlib import Path

OUVRE = re.compile(r"<(div|details|figure|aside|section|nav|table|ul|ol|blockquote)\b")
FERME = re.compile(r"</(div|details|figure|aside|section|nav|table|ul|ol|blockquote)>")
SC_OUVRE = re.compile(r"\{\{< *([a-z-]+)\b(?![^}]*/ *>\}\})")
ENVELOPPES = {'<div class="paire">', "<div>", "</div>", '<div class="figure-lecture">', '<div class="figure-lecture__texte">'}


def separer(texte):
    m = re.match(r"(---\n.*?\n---\n)(.*)", texte, re.S)
    return (m.group(1), m.group(2)) if m else ("", texte)


def blocs(corps):
    """Blocs de premier niveau : (début, fin) en numéros de ligne (fin exclue), type, texte."""
    L = corps.split("\n"); out = []; i = 0
    paires_sc = set(re.findall(r"\{\{< */([a-z-]+) *>\}\}", corps))
    while i < len(L):
        if not L[i].strip(): i += 1; continue
        d = i; s = L[i].lstrip()
        if s.startswith("#"):
            out.append((d, i + 1, "H" + str(len(s) - len(s.lstrip("#"))), s)); i += 1; continue
        m = SC_OUVRE.match(s)
        if m and m.group(1) in paires_sc:
            nom = m.group(1)
            while i < len(L) and not re.search(r"\{\{< */" + nom + r" *>\}\}", L[i]): i += 1
            out.append((d, i + 1, "SC:" + nom, "")); i += 1; continue
        if OUVRE.match(s):
            prof = 0
            while i < len(L):
                prof += len(OUVRE.findall(L[i])) - len(FERME.findall(L[i])); i += 1
                if prof <= 0: break
            cl = re.search(r'class="([^"]*)"', s)
            out.append((d, i, "HTML:" + (cl.group(1) if cl else s[1:s.find(">") if ">" in s else 12]), "")); continue
        if re.match(r"(- |\* |\d+\. )", s): kind = "LISTE"
        elif s.startswith("|"): kind = "TABLE"
        elif s.startswith("{{<"): kind = "SC:" + (re.match(r"\{\{< *([a-z-]+)", s).group(1) if re.match(r"\{\{< *([a-z-]+)", s) else "?")
        elif s.startswith("<"): kind = "HTML:" + s[1:20]
        else: kind = "P"
        while i < len(L) and L[i].strip(): i += 1
        out.append((d, i, kind, " ".join(x.strip() for x in L[d:i])))
    return out


def visible(t):
    t = re.sub(r"\{\{< *[a-z]+-val \"([^\"]+)\" *>\}\}", r"[\1]", t)   # tous les jetons <x>-val, pas seulement dyn-val
    t = re.sub(r"\{\{[<%].*?[>%]\}\}", "", t); t = re.sub(r"<[^>]+>", "", t)
    return re.sub(r"\s+", " ", t.replace("&nbsp;", " ").replace("**", "")).strip()


def lire(page):
    b = Path(page).read_bytes().decode("utf-8"); eol = "\r\n" if "\r\n" in b else "\n"
    return b.replace("\r\n", "\n"), eol


def couper(corps, coupes):
    for phrase in coupes:
        n = corps.count(" " + phrase)
        if n != 1: sys.exit(f"coupe introuvable ou ambiguë ({n}) : {phrase!r}")
        corps = corps.replace(" " + phrase, "\n\n" + phrase, 1)
    return corps


def lister(page, comp=None):
    _, corps = separer(lire(page)[0])
    if comp: corps = couper(corps, json.loads(Path(comp).read_text(encoding="utf-8")).get("coupes", []))
    for k, (d, f, kind, t) in enumerate(blocs(corps)):
        if kind.startswith("H"):
            print(f"\n{k:3} {kind} {visible(t)[:110]}"); continue
        if kind in ("P", "LISTE"):
            v = visible(t); print(f"{k:3} {kind:5} {len(v):5}  {v[:150]}" + (f" […] {v[-60:]}" if len(v) > 210 else ""))
        else:
            print(f"{k:3} {kind[:40]}")


def normal(corps):
    return " ".join(x.strip() for x in corps.split("\n") if x.strip() and x.strip() not in ENVELOPPES)


def appliquer(page, comp):
    brut, eol = lire(page); fm, corps = separer(brut)
    C = json.loads(Path(comp).read_text(encoding="utf-8"))
    ref = normal(corps)
    corps = couper(corps, C.get("coupes", []))
    B = blocs(corps); L = corps.split("\n")
    avant, apres, retire = {}, {}, set()
    for k, lec in C.get("duos", []):
        if lec != list(range(k + 1, k + 1 + len(lec))): sys.exit(f"duo {k} : la lecture doit suivre la figure ({lec})")
        texte = []
        for i in lec:
            if B[i][2] not in ("P", "LISTE"): sys.exit(f"duo {k} : bloc {i} ({B[i][2]}) n'est pas du texte")
            texte += [""] + L[B[i][0]:B[i][1]]; retire.update(range(B[i][0], B[i][1]))
        d, f = B[k][0], B[k][1]
        if B[k][2] == "HTML:figure-lecture":
            fins = [n for n in range(d, f) if L[n].strip() == "</div>"]
            if len(fins) < 2 or fins[-1] != f - 1: sys.exit(f"duo {k} : fin du duo illisible")
            avant.setdefault(fins[-2], []).extend(texte + [""])
        elif B[k][2].startswith("HTML:figure"):
            avant.setdefault(d, []).append('<div class="figure-lecture">')
            apres.setdefault(f - 1, []).extend(['<div class="figure-lecture__texte">'] + texte + ["", "</div>", "</div>"])
        else: sys.exit(f"duo {k} : {B[k][2]} n'est pas une figure")
    for g, dr in C.get("paires", []):
        tous = g + dr
        if tous != list(range(tous[0], tous[-1] + 1)): sys.exit(f"paire non contiguë : {g} {dr}")
        for k in tous:
            if B[k][2] not in ("P", "LISTE"): sys.exit(f"bloc {k} ({B[k][2]}) ne s'apparie pas")
        avant.setdefault(B[g[0]][0], []).extend(['<div class="paire">', "<div>", ""])
        apres.setdefault(B[g[-1]][1] - 1, []).extend(["", "</div>", "<div>", ""])
        apres.setdefault(B[dr[-1]][1] - 1, []).extend(["", "</div>", "</div>"])
    out = []
    for n, ligne in enumerate(L):
        out += avant.get(n, [])
        if n not in retire: out.append(ligne)
        out += apres.get(n, [])
    corps2 = re.sub(r"\n{3,}", "\n\n", "\n".join(out))
    if normal(corps2) != ref: sys.exit("ÉCHEC : le texte a changé (rien n'est écrit)")
    Path(page).write_bytes((fm + corps2).replace("\n", eol).encode("utf-8"))
    print(f"{page} : {len(C.get('coupes', []))} coupe(s), {len(C.get('duos', []))} duo(s), {len(C.get('paires', []))} paire(s) ; texte identique")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "lister": lister(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
    else: appliquer(sys.argv[2], sys.argv[3])
