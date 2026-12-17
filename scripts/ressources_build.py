"""ressources_build.py -- les pages ressources dans le site CONSTRUIT : où elles sont, quel niveau, quel texte est servi.

Organe commun (industrialisation des ressources, arbitrage OPTIMUM-26 du 2026-10-11) de check-rendu-ressources.py
(chantiers 1 et 2) et de check-relecture.py (chantier 4) : les deux lisent les mêmes pages et le même texte, sinon
la relecture attestée et le contrôle du rendu ne parleraient pas du même objet.

- pages(build) : chaque page de content/ qui déclare `ressource:` (brouillons exclus), avec sa langue, son niveau
  (`ressource.refonte`, absent = pas encore refondue) et son fichier dans le build. Une page attendue absente du
  build lève une erreur : un contrôle qui ne trouverait pas la page la croirait propre.
- texte(html, racine) : le texte servi du <main>, balises retirées, entités résolues, une ligne par bloc (paragraphe,
  titre, élément de liste, cellule, légende) ; scripts, styles, barres de navigation (<nav>) et sommaire replié du
  gabarit exclus. Puis ce que la page affirme hors de ses blocs de texte (auteur, 27/11/2026 : « étends la relecture
  aux alt, title et textes des figures ») : textes alternatifs (`alt`), infobulles (`title`) et textes des figures
  servies -- chaque SVG que le <main> sert (`src`, `srcset` : versions ordinateur et téléphone, lues dans `racine`,
  la racine du build) et les SVG en ligne. `racine` est obligatoire : sans elle, les figures manqueraient en silence.
- textes_figure(svg) : les textes d'une figure, une ligne par élément <text> ; les lignes consécutives d'une même
  classe `pied-*` sont recousues (une note coupée sur deux lignes redevient une phrase), comme les lignes d'un même titre
  coupé (même x, même taille, ligne suivante en minuscule ou sans lettre initiale, aucun autre élément entre les deux :
  deux légendes, séparées par leur pastille, restent distinctes). Écartés, et comptés : les
  éléments sans aucune lettre (valeurs, années, graduations) -- rien à y relire en langue, leur exactitude est tenue
  par les gardes des générateurs et le contrôle des figures, et chaque mise à jour de données en ferait une alerte.
- phrases(texte) : découpage en phrases (point, ? ou ! suivis d'une espace et d'une capitale, ou fin de ligne).
"""
from __future__ import annotations

import html as _html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"


def _front_matter(texte: str) -> str:
    if not texte.startswith("---"):
        return ""
    fin = texte.find("\n---", 3)
    return texte[3:fin] if fin > 0 else ""


def pages(build: Path) -> list[dict]:
    import yaml
    out = []
    for p in sorted(CONTENT.rglob("*.md")):
        fm_txt = _front_matter(p.read_text(encoding="utf-8"))
        if not re.search(r"^ressource:", fm_txt, re.M):
            continue
        fm = yaml.safe_load(fm_txt) or {}
        if fm.get("draft") is True:
            continue
        en = p.name.endswith(".en.md")
        url = fm.get("url")
        if not url:
            dossier = p.parent.relative_to(CONTENT).as_posix()
            url = ("/en/%s/" if en else "/%s/") % dossier
        fichier = build / url.strip("/") / "index.html"
        if not fichier.is_file():
            raise FileNotFoundError("page ressource absente du build : %s -> %s" % (p.relative_to(ROOT).as_posix(), fichier))
        r = fm.get("ressource") or {}
        out.append(dict(source=p.relative_to(ROOT).as_posix(), lang="en" if en else "fr", url=url, fichier=fichier,
                        refonte=None if r.get("refonte") is None else str(r.get("refonte")),
                        cle=url.strip("/").replace("/", "__") + (".en" if en and not url.startswith("/en/") else "")))
    return out


def main_html(h: str) -> str:
    m = re.search(r"<main\b[^>]*>(.*)</main>", h, re.S)
    if not m:
        raise ValueError("pas de <main> dans la page")
    return m.group(1)


_BLOC = re.compile(r"</?(?:p|h[1-6]|li|td|th|tr|figcaption|summary|blockquote|div|section|dt|dd|br|caption)\b[^>]*>", re.I)


_VAL = r"\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))"
_ALT = re.compile(r"<img\b[^>]*?\salt" + _VAL, re.I)
_TITLE = re.compile(r"<[a-z][\w-]*\b[^>]*?\stitle" + _VAL, re.I)
_SVG_SERVI = re.compile(r"<(?:img|source)\b[^>]*?\s(?:src|srcset)\s*=\s*[\"']?(?:https?://[^/\s\"']+)?(/[^\"'\s>,]+?\.svg)\b", re.I)
_TEXTE_SVG = re.compile(r"<text\b([^>]*)>(.*?)</text>", re.S | re.I)
_CLASSE = re.compile(r"\bclass\s*=\s*[\"']?([\w-]+)")
_LETTRE = re.compile(r"[^\W\d_]")  # au moins une lettre, toutes écritures


def _propre(s: str) -> str:
    s = _html.unescape(re.sub(r"<[^>]+>", " ", s)).replace("\xa0", " ").replace(" ", " ")
    return " ".join(s.split())


def _textes_svg(svg: str) -> tuple[list[str], int]:
    retenus, ecartes, prec = [], 0, None   # prec : (x, y, taille, classe, fin) de la dernière ligne retenue
    for mt in _TEXTE_SVG.finditer(svg):
        attrs, contenu = mt.group(1), mt.group(2)
        t = _propre(contenu)
        if not t:
            continue
        m = _CLASSE.search(attrs)
        classe = m.group(1) if m else None
        x, y, fs = _num(attrs, "x"), _num(attrs, "y"), _num(attrs, "font-size")
        suite = False
        if retenus and prec:
            if classe and classe.startswith("pied-") and classe == prec[3]:
                suite = True   # ligne suivante d'une même note, d'une même source (« 2018) » compris)
            elif (None not in (x, y, fs, prec[0], prec[1], prec[2]) and abs(x - prec[0]) < 0.5 and abs(fs - prec[2]) < 0.01
                  and 0 < y - prec[1] <= 1.6 * fs and classe == prec[3] and (t[0].islower() or not _LETTRE.match(t))
                  and not re.search(r"<(?!/?(?:text|tspan)\b)[a-z]", svg[prec[4]:mt.start()], re.I)):
                # ligne suivante d'un même titre coupé (« PISA 2022 et » / « 2025) ») : rien ne s'intercale entre les
                # deux lignes ; deux légendes, elles, sont séparées par leur pastille
                suite = True
        if suite:
            # Mot coupé à son trait d'union (« Proto- » / « cuneiform », 17/12/2026, ticket 220) : recollé sans espace ;
            # un trait d'union suspendu (« low- » / « and intermediate-level », « moyen- » / « et long terme ») garde la sienne.
            coupe = re.search(r"[^\W_]-$", retenus[-1]) and not re.match(r"(?:and|or|to|et|ou|à)\b", t)
            retenus[-1] += ("" if coupe else " ") + t
            prec = (x, y, fs, classe, mt.end())
            continue
        if not _LETTRE.search(t):
            ecartes += 1
            prec = None
            continue
        retenus.append(t)
        prec = (x, y, fs, classe, mt.end())
    return retenus, ecartes


def _num(attrs: str, nom: str) -> float | None:
    m = re.search(r"(?<![\w-])%s\s*=\s*[\"']?(-?\d+(?:\.\d+)?)" % re.escape(nom), attrs)
    return float(m.group(1)) if m else None


def textes_figure(svg: Path) -> tuple[list[str], int]:
    """(lignes retenues, nombre d'éléments écartés faute de lettre) d'une figure SVG servie."""
    return _textes_svg(svg.read_text(encoding="utf-8", errors="replace"))


def hors_prose(h: str, racine: Path) -> tuple[list[str], int]:
    """Ce que le <main> affirme hors de ses blocs de texte : alt, title, textes des figures (lignes, éléments écartés).

    Les zones que texte() retire comme navigation ou gabarit (nav sauf repères, sommaire, ligne d'appartenance)
    restent retirées ici : leurs title ne sont pas des affirmations de la page."""
    c = main_html(h)
    c = re.sub(r"<(script|style|template)\b.*?</\1>", " ", c, flags=re.S | re.I)
    c = re.sub(r"<nav\b(?![^>]*\breperes-page\b).*?</nav>", " ", c, flags=re.S | re.I)
    c = re.sub(r"<p class=[\"']?ressource-appartenance.*?</p>", " ", c, flags=re.S | re.I)
    c = re.sub(r"<details class=\"?sommaire-page\b.*?</details>", " ", c, flags=re.S)
    c = re.sub(r"<!--.*?-->", " ", c, flags=re.S)
    lignes, ecartes = [], 0
    for rx in (_ALT, _TITLE):
        for m in rx.finditer(c):
            v = _propre(next(g for g in m.groups() if g is not None))
            if v:
                lignes.append(v)
    for bloc in re.findall(r"<svg\b.*?</svg>", c, flags=re.S | re.I):   # figures en ligne
        r, e = _textes_svg(bloc)
        lignes += r
        ecartes += e
    vus = []
    for chemin in _SVG_SERVI.findall(c):
        if chemin in vus:
            continue
        vus.append(chemin)
        f = racine / chemin.lstrip("/")
        if not f.is_file():
            raise FileNotFoundError("figure servie absente du build : %s -> %s" % (chemin, f))
        r, e = textes_figure(f)
        lignes += r
        ecartes += e
    return lignes, ecartes


def texte(h: str, racine: Path) -> str:
    c = main_html(h)
    # Les repères sous le chapô (partials/reperes-page.html) sont servis dans un <nav> : ce sont des affirmations
    # chiffrées, pas une barre de navigation. Ils restent dans le texte, un repère par ligne (27/11/2026).
    c = re.sub(r"<nav\b[^>]*\breperes-page\b[^>]*>(.*?)</nav>",
               lambda m: "<div>" + m.group(1).replace("</a>", "</a><br>") + "</div>", c, flags=re.S | re.I)
    c = re.sub(r"<(script|style|svg|template|nav)\b.*?</\1>", " ", c, flags=re.S | re.I)
    # Ligne d'appartenance : un nom de bloc, navigation et non phrase (arbitrage du 02/11/2026).
    c = re.sub(r"<p class=[\"']?ressource-appartenance.*?</p>", " ", c, flags=re.S | re.I)
    c = re.sub(r"<details class=\"?sommaire-page\b.*?</details>", " ", c, flags=re.S)  # gabarit, pas de la prose
    c = re.sub(r"<!--.*?-->", " ", c, flags=re.S)
    c = _BLOC.sub("\n", c)
    c = re.sub(r"<[^>]+>", "", c)
    c = _html.unescape(c).replace(" ", " ").replace(" ", " ")
    lignes = [re.sub(r"[ \t\r\f\v]+", " ", l).strip() for l in c.split("\n")]
    # puis alt, title et textes des figures (27/11/2026)
    return "\n".join([l for l in lignes if l] + hors_prose(h, racine)[0])


_COUPE = re.compile(r"(?<=[.?!…])\s+(?=[«\"“(]?[A-ZÀÂÉÈÊÎÔÛÇ0-9])")


def phrases(t: str) -> list[str]:
    out = []
    for ligne in t.split("\n"):
        out.extend(s.strip() for s in _COUPE.split(ligne) if s.strip())
    return out
