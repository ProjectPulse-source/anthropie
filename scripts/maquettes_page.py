"""Maquettes HTML d'une page du site, sur les données réelles : état actuel, variante A, variante B.

Méthode des pages vitrines (CLAUDE.md, règle 9) et de la surface « feuille blanche » : au moins deux maquettes avant
toute mise en ligne, l'auteur choisit. Construit le site (Hugo, adresse de production, puis typo_build.py), lit la
page, y intègre la feuille de style et les polices, rend absolus les chemins des images et des scripts (appelés à leur
adresse publique), ajoute la feuille de variantes, puis écrit dans <sortie> : <nom>_<langue>_{actuel,a,b}.html. La
feuille de variantes vise `html[data-mq="a"]` et `html[data-mq="b"]` ; un script facultatif s'ajoute en fin de page
(maquette d'un état que le site calcule à l'affichage). Rien n'est écrit dans le dépôt.

    python scripts/maquettes_page.py <sortie> <nom> <chemin fr> <chemin en|-> <variantes.css> <marqueur> "<libellé A>" "<libellé B>" [script.js]
    ex. : python scripts/maquettes_page.py D:/PRO/06_PROMOTION/MAQUETTES_<SUJET>_<date>/MAQUETTES awp serie-awp/index.html
          en/serie-awp/index.html variantes_awp.css awp-entree "A · UNE FEUILLE PAR PAPIER" "B · UNE FEUILLE PAR ÉTAPE"

<chemin> : chemin de la page dans le site construit (une page d'alias mène à la vraie page) ; « - » pour une page sans
version anglaise. <marqueur> : texte qui doit figurer dans la page (garde contre une maquette de la mauvaise page).

Origine : outils des chantiers « direction artistique » (16/12/2026) et « fond blanc » (17-18/12/2026), réunis ici à la
clôture du second ; archives : D:\\PRO\\06_PROMOTION\\_ARCHIVE\\MAQUETTES_ACCUEIL_FOND_BLANC_2026-12-17\\.
"""
import base64, re, subprocess, sys, tempfile
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
BASE = "https://stephane-lalut.com"


def construire(dest: Path) -> None:
    r = subprocess.run(["hugo", "--minify", "-b", BASE + "/", "-d", str(dest)], cwd=SITE, capture_output=True, text=True)
    if r.returncode:
        sys.exit("hugo : " + r.stderr[-2000:])
    subprocess.run([sys.executable, str(SITE / "scripts/typo_build.py"), str(dest)], cwd=SITE, capture_output=True)


def suivre(build: Path, chemin: str) -> str:
    html = (build / chemin).read_text(encoding="utf-8")
    m = re.search(r'<meta http-equiv="?refresh"?[^>]*url=([^">\s]+)', html)
    if m:  # page d'alias : la vraie page
        html = (build / (m.group(1).split("stephane-lalut.com/", 1)[-1].strip("/") + "/index.html")).read_text(encoding="utf-8")
    return html


def integrer_css(html: str, build: Path) -> str:
    m = re.search(r'<link rel=stylesheet href="?(?:https://stephane-lalut\.com)?(/css/[^ ">]+\.css)"?[^>]*>', html)
    if not m:
        sys.exit("feuille de style introuvable")
    css = (build / m.group(1).lstrip("/")).read_text(encoding="utf-8-sig")

    def police(mm):
        chemin = mm.group(1).strip("'\"")
        f = build / chemin.lstrip("/")
        if chemin.startswith("/fonts/") and f.exists():
            return "url(data:font/woff2;base64," + base64.b64encode(f.read_bytes()).decode() + ")"
        return "url(" + (BASE + chemin if chemin.startswith("/") else chemin) + ")"
    css = re.sub(r"url\(([^)]+)\)", police, css)
    return html.replace(m.group(0), "<style>" + css + "</style>")


def absolues(html: str) -> str:
    # data-desktop, data-mobile… : chemins lus par les scripts de la page (figure de la boucle, 18/12/2026), absolus aussi.
    html = re.sub(r'((?:src|href|poster|data-[a-z-]+)=)("?)/(?!/)', lambda m: m.group(1) + m.group(2) + BASE + "/", html)

    def srcset(m):
        v = ", ".join((BASE + p.strip() if p.strip().startswith("/") else p.strip()) for p in m.group(2).split(","))
        return m.group(1) + '"' + v + '"'
    return re.sub(r'(srcset=)"?([^">]+?)"?(?=[ >])', srcset, html)


def main() -> None:
    if len(sys.argv) < 9:
        sys.exit(__doc__)
    sortie, nom, fr, en, css_f, marqueur, lib_a, lib_b = sys.argv[1:9]
    sortie = Path(sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    css = Path(css_f).read_text(encoding="utf-8")
    js = Path(sys.argv[9]).read_text(encoding="utf-8") if len(sys.argv) > 9 else ""
    libelles = {"actuel": "ÉTAT ACTUEL", "a": lib_a, "b": lib_b}
    bandeau = ('<div style="position:fixed;bottom:0;left:0;right:0;z-index:99;font:12px/1.4 sans-serif;'
               'background:#1B2A4E;color:#fff;padding:4px 10px">MAQUETTE · %s · %s</div>')
    with tempfile.TemporaryDirectory() as t:
        build = Path(t) / "public"
        construire(build)
        for lg, chemin in (("fr", fr), ("en", en)):
            if chemin == "-":
                continue  # page sans version anglaise
            html = suivre(build, chemin)
            if marqueur not in html:
                sys.exit(f"{lg} : marqueur {marqueur!r} introuvable ({chemin})")
            html = absolues(integrer_css(html, build)).replace("</head>", "<style>" + css + "</style></head>")
            for v, lib in libelles.items():
                h = re.sub(r"<html\b", f'<html data-mq="{v}"', html, count=1)
                h = h.replace("</body>", ("<script>" + js + "</script>" if js else "") + bandeau % (nom.upper(), lib) + "</body>")
                f = sortie / f"{nom}_{lg}_{v}.html"
                f.write_text(h, encoding="utf-8")
                print(f)


if __name__ == "__main__":
    main()
