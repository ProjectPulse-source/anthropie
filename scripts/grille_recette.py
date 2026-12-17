"""Recette de la règle « Une grille, deux compositions » (auteur, 17/12/2026) sur les pages construites du site.

Usage : python scripts/grille_recette.py <build_recette> <port> <sortie.json> [largeurs] /url1/ /url2/ ...
(build construit avec hugo -b http://127.0.0.1:<port>/ ; largeurs : liste séparée par des virgules, « 1280x600 » admis).

Pour chaque page et chaque largeur, toutes les notes ouvertes (details) :
- débordement horizontal ; largeur et bord gauche de la colonne ; état de la grille (bloc de 1 200 px ou empilé) ;
- PLAFONDS : tout texte (p, li, h2-h4, dt, dd) plus étroit que la boîte qui le contient, hors organes à disposition propre
  (figures, onglets, pastilles, FAQ en colonnes, cartes, livre, tableaux) — règle § 3 : « un cadre large contenant encore
  des paragraphes plafonnés constitue un défaut » ;
- paires : largeurs des deux colonnes, hauteurs, écart en lignes (règle § 1 : au-delà de deux lignes environ, revoir la
  coupure) ;
- duos figure-lecture : largeurs, dépassement de la lecture sous la figure (règle : 150 px au plus) ;
- plus petit texte des figures tel qu'il s'affiche (12 px au moins) ;
- caractères par ligne pleine : texte seul, paires, lecture (médiane / 90e centile).
"""
import functools, http.server, json, os, re, statistics, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

build, port, sortie = Path(sys.argv[1]), int(sys.argv[2]), Path(sys.argv[3])
args = sys.argv[4:]
LARGEURS = [320, 390, 768, 1024, 1263, 1264, 1440, 1920, 2560, 3440, "1280x600"]
if args and not args[0].startswith("/"):
    LARGEURS = [w if "x" in w else int(w) for w in args[0].split(",")]; args = args[1:]
URLS = args

SVG = {}
for f in (Path(__file__).resolve().parent.parent / "static" / "img").rglob("*.svg"):
    t = f.read_text(encoding="utf-8", errors="ignore")
    vb = re.search(r'viewBox="0 0 ([\d.]+) ', t); fs = [float(x) for x in re.findall(r'font-size[=:]\s*"?([\d.]+)', t)]
    if vb and fs: SVG[f.name] = [float(vb.group(1)), min(fs)]

JS = r"""([svg, compte]) => {
  for (const d of document.querySelectorAll('.home-section details')) d.open = true;
  const hs = document.querySelector('.home-section'); const H = hs.getBoundingClientRect();
  const lh = parseFloat(getComputedStyle(hs.querySelector(':scope > p') || hs).lineHeight) || 29.7;
  const vis = e => e.offsetParent !== null || getComputedStyle(e).position === 'fixed';
  const contenu = e => { const c = getComputedStyle(e); return e.clientWidth - parseFloat(c.paddingLeft) - parseFloat(c.paddingRight); };
  const nom = e => (e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.trim().split(/\s+/).join('.') : ''));
  const chemin = e => { const r = []; for (let k = e; k && k !== hs; k = k.parentElement) r.unshift(nom(k)); return r.slice(0, 4).join(' > '); };
  const texte = e => (e.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 60);
  const PROPRE = 'figure, nav, .pouvoirs-fiches, .dette-chiffres, .futurs-matrice, .liste-cartes, .liste-colonnes, .outils-grille, .grille-questions, .notion-fiche, .fiche__dossier, .axes-dossier, .vignettes-pages, .registre, .encadre-exemple, .dossier-collant, .faq-visible--colonnes, .cartes-paire, .appel-livre, table, .transmettre, .reutiliser__cartes, .sommaire-page, .figure-lecture, .paire, .resultat-phrase, .ressource-retour, .badge-donnees';
  const plafonds = [];
  for (const e of hs.querySelectorAll('p, li, h2, h3, h4, dt, dd, summary')) {
    if (!vis(e) || e.closest(PROPRE)) continue;
    if (getComputedStyle(e).display.startsWith('inline')) continue;
    const par = e.parentElement; const cw = contenu(par); const w = e.getBoundingClientRect().width;
    if (w < cw - 4) plafonds.push({el: chemin(e), w: Math.round(w), boite: Math.round(cw), texte: texte(e)});
  }
  const paires = [...hs.querySelectorAll('.paire')].filter(vis).map(p => {
    const cs = [...p.children].map(c => c.getBoundingClientRect());
    const grille = getComputedStyle(p).display === 'grid';
    return {grille, l: cs.map(c => Math.round(c.width)), h: cs.map(c => Math.round(c.height)),
            ecart_lignes: grille ? Math.round(Math.abs(cs[0].height - cs[1].height) / (parseFloat(getComputedStyle(p.querySelector('p') || p).lineHeight) || lh) * 10) / 10 : null,
            debut: texte(p.children[0])};
  });
  const duos = [...hs.querySelectorAll('.figure-lecture')].filter(vis).map(d => {
    const f = d.querySelector('figure'), t = d.querySelector('.figure-lecture__texte');
    const F = f.getBoundingClientRect(), T = t ? t.getBoundingClientRect() : {width: 0, height: 0, bottom: 0};
    const grille = getComputedStyle(d).display === 'grid';
    return {grille, fig: Math.round(F.width), lec: Math.round(T.width), depasse: grille ? Math.round(T.bottom - F.bottom) : null, debut: texte(t || d)};
  });
  const compter = (p) => {
    const w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); const par = new Map(); let n;
    while ((n = w.nextNode())) { const t = n.textContent;
      for (let i = 0; i < t.length; i++) { const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + 1);
        const b = r.getClientRects()[0]; if (!b) continue; const k = Math.round(b.top); par.set(k, (par.get(k) || 0) + 1); } }
    const v = [...par.entries()].sort((a, b) => a[0] - b[0]).map(x => x[1]); v.pop(); return v; };
  const cpl = {seul: [], paires: [], lecture: []};
  if (compte) for (const p of hs.querySelectorAll(':scope > p, .paire p, .figure-lecture__texte p')) {
    if (!vis(p) || p.innerText.trim().length < 120 || p.closest('.resultat-phrase')) continue;
    const k = p.closest('.paire') ? 'paires' : p.closest('.figure-lecture__texte') ? 'lecture' : 'seul';
    cpl[k].push(...compter(p));
  }
  let txt = 99;
  for (const f of hs.querySelectorAll('figure img')) { if (!vis(f)) continue;
    const w = f.getBoundingClientRect().width; let src = f.getAttribute('src') || ''; const pic = f.closest('picture');
    if (pic) for (const so of pic.querySelectorAll('source')) if (!so.media || matchMedia(so.media).matches) { src = so.getAttribute('srcset').split(/[ ,]/)[0]; break; }
    const s = svg[src.split('/').pop().split('?')[0]]; if (s) txt = Math.min(txt, s[1] * w / s[0]); }
  return {debord: document.documentElement.scrollWidth > innerWidth + 1, colonne: Math.round(H.width), gauche: Math.round(H.left),
          grille: hs.classList.contains('grille-donnees'), plafonds, paires, duos, cpl, txtfig: txt === 99 ? null : Math.round(txt * 10) / 10};
}"""

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(build))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", port), functools.partial(Q, directory=str(build)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
res = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for u in URLS:
        for w in LARGEURS:
            ww, hh = (1280, 600) if w == "1280x600" else (w, 900)
            p = b.new_page(viewport={"width": ww, "height": hh})
            p.goto(f"http://127.0.0.1:{port}{u}"); p.wait_for_load_state("networkidle"); p.evaluate("document.fonts.ready")
            res[f"{u} {w}"] = p.evaluate(JS, [SVG, str(w) in os.environ.get("MG_COMPTE", "390,1264,1920").split(",")]); p.close()
    b.close()
srv.shutdown()
sortie.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

def st(L):
    L = sorted(L); return f"{statistics.median(L):g}/{L[int(0.9 * (len(L) - 1))]}" if L else "-"
lignes = []
for k, r in res.items():
    pg = sum(1 for x in r["paires"] if x["grille"]); dg = sum(1 for x in r["duos"] if x["grille"])
    ecart = max([x["ecart_lignes"] for x in r["paires"] if x["ecart_lignes"] is not None] or [0])
    dep = max([x["depasse"] for x in r["duos"] if x["depasse"] is not None] or [-999])
    lignes.append(f"{k} | col {r['colonne']} | débord {'OUI' if r['debord'] else 'non'} | plafonds {len(r['plafonds'])} | paires {pg}/{len(r['paires'])} écart max {ecart} l. | duos {dg}/{len(r['duos'])} dépasse max {dep} | txtfig {r['txtfig']} | cpl seul {st(r['cpl']['seul'])} paires {st(r['cpl']['paires'])} lecture {st(r['cpl']['lecture'])}")
sys.stdout.buffer.write(("\n".join(lignes) + "\n").encode("utf-8"))
