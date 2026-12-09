# -*- coding: utf-8 -*-
"""Contrôle du balisage VISIBLE dans ce que reçoit le lecteur : livres livrés (EPUB Kindle, KPF, intérieur PDF) et site
construit (pages HTML, PDF publics). Tout ce que le lecteur verrait comme du texte alors que c'était du balisage — balise
HTML échappée (« I<sup>er</sup> » affiché tel quel), entité non résolue (« &nbsp; »), reste de Markdown (« *italique* »,
« **gras** », « {#ancre} », « ](https:// », « [^1] »), reste de shortcode Hugo, octet de contrôle.

Cas fondateurs : L'Odyssée des idées, escale 136, « Napoléon I<sup>er</sup> » dans l'EPUB et le broché en vente (relevé
par l'auteur le 09/12/2026) ; « *Panem et circenses* » et « *DE L'ESPRIT DES LOIS* » dans deux livres ; le même jour, sur
le site construit, « *Panem et circenses* » (registre des coûts déportés, FR et EN), « 2026&nbsp;; » affiché en clair
(/boucle-anthropique/) et « L&#39;ouvrage » dans le JSON-LD des six fiches de livres. Aucun contrôle ne le voyait : tous
comparaient le produit à sa source, qui portait la même chaîne.

    python -X utf8 controle_balisage_visible.py <fichier|dossier> [...]   0 sain · 1 défaut · 2 n'a rien pu conclure
    python -X utf8 controle_balisage_visible.py --temoin                   preuve que le contrôle mord, branche par branche

Surfaces lues (le texte que voit le lecteur, jamais la source) :
  EPUB  pages XHTML et sommaire natif `toc.ncx` ; balises réelles retirées, entités résolues une fois ;
  KPF   l'EPUB que le fichier embarque (`book.epub`), même lecture ;
  PDF   couche texte, page par page ;
  HTML  texte visible de la page (sans `script`, `style`, `pre`, `code`, `kbd`, `samp`, `textarea`, `template`,
        `noscript` : un bloc de code montre son balisage exprès), plus `<title>`, méta-descriptions (description, og:,
        twitter:) et les champs texte du JSON-LD (name, headline, description, text…), que lisent moteurs et assistants.
Un dossier est parcouru récursivement (.epub, .kpf, .pdf, .html) ; les fichiers de couverture et les archives sont
écartés par leur nom. ÉCHEC FERMÉ : une cible introuvable, illisible, ou un examen qui ne porte sur AUCUN fichier rend 2.

Bloquant : balise HTML, entité, gras / italique / ancre / lien / note Markdown, échappement Markdown (« \\* »), reste de
shortcode, octet de contrôle (EPUB, KPF et HTML). Signalé sans bloquer : italique au tiret bas (« _mot_ »). Un passage
qui PARLE de balisage s'écarte par une exception motivée et relue : `balisage_exceptions.json`, à côté de ce script
({fichier: fragment du chemin, contexte: extrait exact, motif}).

Domicile unique : ce fichier (dépôt du site, lu par l'intégration continue). La chaîne des livres l'appelle par
`D:\PRO\02_FABRIQUE\control-plane\modules\chaine-livre\controle_balisage_visible.py`, qui ne fait que le nommer.

Version 1.1 (09/12/2026). Condition de mort : retiré quand les chaînes de fabrication des livres et du site refuseront le
balisage échappé à la source, refus vu mordre (registre d'activation, outil « balisage-visible »).
"""
import html, json, re, sys, tempfile, zipfile
from pathlib import Path

for _f in (sys.stdout, sys.stderr):  # console Windows cp1252 : une sortie non encodable ne doit jamais tuer le contrôle
    try:
        _f.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

VERSION = "1.1"
BLOQUANT = {
    "balise HTML": re.compile(r"</?(?:sup|sub|em|i|b|strong|br|span|p|a|div|small|u|li|ul|ol|h[1-6]|blockquote)\b[^<>]{0,60}>", re.I),
    "entité": re.compile(r"&(?:[a-zA-Z]{2,8}|#\d{2,6}|#x[0-9a-fA-F]{2,5});"),
    "gras Markdown": re.compile(r"\*\*[^*\n]{1,80}\*\*"),
    "italique Markdown": re.compile(r"(?<![\w*])\*[^\s*][^*\n]{0,60}[^\s*]\*(?![\w*])"),
    "ancre Markdown": re.compile(r"\{#[\w\-]+\}"),
    "lien Markdown": re.compile(r"\]\(\s*(?:https?://|/)"),
    "note Markdown": re.compile(r"\[\^[\w-]{1,12}\]"),
    "échappement Markdown": re.compile(r"\\[*_#\[\]`]"),
    "shortcode Hugo": re.compile(r"\{\{[<%]|[>%]\}\}"),
}
CONTROLE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]")  # bloquant hors PDF (l'extraction PDF a ses propres codes)
SIGNALE = {"italique au tiret bas": re.compile(r"(?<![\w_/.-])_[^\s_][^_\n]{0,60}[^\s_]_(?![\w_])")}
CHAMPS_JSONLD = {"name", "headline", "alternativeHeadline", "alternateName", "description", "abstract", "text", "caption"}
EXTENSIONS = (".epub", ".kpf", ".pdf", ".html", ".htm")


def _sans_balises(s, html_page=False):
    blocs = "script|style|pre|code|kbd|samp|textarea|template|noscript" if html_page else "script|style"
    s = re.sub(rf"(?is)<({blocs})\b.*?</\1\s*>", " ", s)
    s = re.sub(r"(?is)<head\b.*?</head>", " ", s)
    s = re.sub(r"(?s)<!--.*?-->", " ", s)
    return html.unescape(re.sub(r"<[^>]+>", " ", s))


def textes_epub(f, z=None):
    z = z or zipfile.ZipFile(f)
    for n in z.namelist():
        if n.lower().endswith((".xhtml", ".html", ".htm", ".ncx")):  # .ncx : sommaire natif du Kindle (libellés)
            yield n, _sans_balises(z.read(n).decode("utf-8", "replace")), True


def textes_kpf(f):
    z = zipfile.ZipFile(f)
    if "book.epub" not in z.namelist():
        raise ValueError("KPF sans book.epub : rien de lisible")
    import io
    yield from textes_epub(f, zipfile.ZipFile(io.BytesIO(z.read("book.epub"))))


def textes_pdf(f):
    try:  # pdfium : rapide (un livre de 700 pages en quelques secondes) ; pypdf en repli
        import pypdfium2 as pdfium
        doc = pdfium.PdfDocument(str(f))
        for i in range(len(doc)):
            yield f"p. {i + 1}", doc[i].get_textpage().get_text_range() or "", False
    except ImportError:
        from pypdf import PdfReader
        for i, p in enumerate(PdfReader(str(f)).pages, 1):
            yield f"p. {i}", p.extract_text() or "", False


def _chaines_jsonld(x, cle=""):
    if isinstance(x, str):
        if cle in CHAMPS_JSONLD:
            yield cle, x
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from _chaines_jsonld(v, k)
    elif isinstance(x, list):
        for v in x:
            yield from _chaines_jsonld(v, cle)


def textes_html(f):
    s = Path(f).read_text(encoding="utf-8", errors="replace")
    yield "texte", _sans_balises(s, html_page=True), True
    m = re.search(r"(?is)<title>(.*?)</title>", s)
    if m:
        yield "<title>", html.unescape(m.group(1)), True
    for m in re.finditer(r'(?is)<meta\s[^>]*?(?:name|property)=["\']?(description|og:title|og:description|twitter:title|'
                         r'twitter:description)["\']?[^>]*?content=(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))', s):
        yield f"méta {m.group(1)}", html.unescape(m.group(2) or m.group(3) or m.group(4) or ""), True
    for i, m in enumerate(re.finditer(r"(?is)<script[^>]*application/ld\+json[^>]*>(.*?)</script>", s), 1):
        try:
            d = json.loads(m.group(1))
        except ValueError as e:
            raise ValueError(f"JSON-LD n° {i} illisible : {e}") from e
        for k, v in _chaines_jsonld(d):
            yield f"JSON-LD {k}", v, True


EXCEPTIONS = []  # passages relus et écartés, chacun avec son motif (balisage_exceptions.json, à côté de ce script)
_ex = Path(__file__).with_name("balisage_exceptions.json")
if _ex.exists():
    EXCEPTIONS = json.loads(_ex.read_text(encoding="utf-8"))


def excepte(f, ctx):
    chemin = str(f).replace("\\", "/").lower()
    return next((e for e in EXCEPTIONS if e["fichier"].replace("\\", "/").lower() in chemin and e["contexte"] in ctx), None)


def examiner(f):
    suf = f.suffix.lower()
    gen = {".epub": textes_epub, ".kpf": textes_kpf, ".pdf": textes_pdf}.get(suf, textes_html)(f)
    bloq, sig = [], []
    for lieu, t, octets in gen:
        motifs = dict(BLOQUANT, **({"octet de contrôle": CONTROLE} if octets else {}))
        for nom, rx in motifs.items():
            for m in rx.finditer(t):
                brut = t[max(0, m.start() - 50):m.end() + 40]
                if nom == "octet de contrôle":  # l'octet se montre par son code, sinon il disparaît dans l'espace
                    brut = CONTROLE.sub(lambda c: f"⟨U+{ord(c.group()):04X}⟩", brut)
                ctx = re.sub(r"\s+", " ", brut).strip()
                e = excepte(f, ctx)
                (sig if e else bloq).append((lieu, nom if not e else f"{nom}, écarté : {e['motif']}", ctx))
        for nom, rx in SIGNALE.items():
            for m in rx.finditer(t):
                sig.append((lieu, nom, re.sub(r"\s+", " ", t[max(0, m.start() - 50):m.end() + 40]).strip()))
    return bloq, sig


def cibles(args):
    """(chemin, None) pour un fichier à examiner ; (None, motif) pour une cible qui ne peut pas l'être."""
    for a in args:
        p = Path(a)
        if p.is_dir():
            trouves = sorted(x for x in p.rglob("*") if x.is_file() and x.suffix.lower() in EXTENSIONS
                             and not re.search(r"(?i)couverture|cover|archive", str(x.relative_to(p))))
            if not trouves:
                yield None, f"AUCUN fichier lisible (.epub, .kpf, .pdf, .html) dans {a}"
            for x in trouves:
                yield x, None
        elif p.is_file():
            yield (p, None) if p.suffix.lower() in EXTENSIONS else (None, f"TYPE NON LU ({p.suffix}) : {a}")
        else:
            yield None, f"INTROUVABLE : {a}"


def verifier(args, bavard=True):
    """Rend (code, nb fichiers, nb défauts bloquants)."""
    n_fichiers = n_bloq = n_err = 0
    for f, motif in cibles(args):
        if f is None:
            n_err += 1
            print(f"ERREUR {motif}")
            continue
        try:
            bloq, sig = examiner(f)
        except Exception as e:  # noqa: BLE001 -- un fichier illisible n'est jamais un fichier sain
            n_err += 1
            print(f"ERREUR illisible {f} : {type(e).__name__}: {e}")
            continue
        n_fichiers += 1
        n_bloq += len(bloq)
        if bavard or bloq:
            print(f"{'DÉFAUT' if bloq else 'sain  '} {len(bloq):3d} bloquant(s), {len(sig):3d} signalé(s)  {f}")
        for lieu, nom, ctx in bloq[:25]:
            print(f"    [{nom}] {lieu} : …{ctx}…")
        for lieu, nom, ctx in sig[:5]:
            print(f"    (à vérifier, {nom}) {lieu} : …{ctx}…")
    if n_fichiers == 0 and not n_err:
        n_err += 1
        print("ERREUR aucune cible donnée")
    code = 2 if n_err else (1 if n_bloq else 0)
    print(f"BILAN balisage visible {VERSION} : {n_fichiers} fichier(s) examiné(s), {n_bloq} défaut(s) bloquant(s), "
          f"{n_err} cible(s) non examinée(s) -> {['sain', 'DÉFAUT', 'NON CONCLU'][code]}")
    return code, n_fichiers, n_bloq


def temoin():
    """Chaque surface et chaque classe doivent mordre ; les versions propres doivent passer ; le vide doit bloquer."""
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import Paragraph, SimpleDocTemplate
    d = Path(tempfile.mkdtemp()); ok = True

    def attendre(nom, args, code_attendu, bloq_attendu=None):
        nonlocal ok
        print(f"--- témoin {nom}")
        code, _, nb = verifier(args, bavard=False)
        bon = code == code_attendu and (bloq_attendu is None or nb == bloq_attendu)
        ok &= bon
        print(f"    -> code {code}, {nb} défaut(s) ; attendu code {code_attendu}"
              + (f", {bloq_attendu} défaut(s)" if bloq_attendu is not None else "") + ("" if bon else "   <<< ÉCHEC"))

    def epub(nom, frag, ncx=None):
        e = d / f"{nom}.epub"
        with zipfile.ZipFile(e, "w") as z:
            z.writestr("mimetype", "application/epub+zip")
            z.writestr("t.xhtml", f"<html><head><title>x</title></head><body><p>{frag}</p></body></html>")
            if ncx:
                z.writestr("toc.ncx", f"<ncx><navMap><navPoint><navLabel><text>{ncx}</text></navLabel></navPoint></navMap></ncx>")
        return e

    propre = epub("propre", "Napoléon I<sup>er</sup>, <em>Panem et circenses</em>, le 1<sup>er</sup> janvier.", "Panem et circenses")
    defaut = epub("defaut", "Napoléon I&lt;sup&gt;er&lt;/sup&gt;, un &amp;nbsp; resté, du **gras**, un {#ancre}, *Panem et "
                            "circenses*, une note[^3], un \\* échappé, un {{&lt; ref &gt;}} et un \x0c octet.",
                  "*Panem et circenses*")
    # <sup>, </sup>, &nbsp;, **gras**, {#ancre}, *Panem*, [^3], \*, {{<, >}}, \x0c, *Panem* (ncx) = 12
    attendre("EPUB propre", [propre], 0, 0)
    attendre("EPUB défectueux (pages et toc.ncx)", [defaut], 1, 12)
    kpf = d / "livre.kpf"
    with zipfile.ZipFile(kpf, "w") as z:
        z.write(defaut, "book.epub"); z.writestr("resources/book.kdf", b"\0")
    attendre("KPF (EPUB embarqué)", [kpf], 1, 12)
    kpf_vide = d / "vide.kpf"
    with zipfile.ZipFile(kpf_vide, "w") as z:
        z.writestr("resources/book.kdf", b"\0")
    attendre("KPF sans EPUB (illisible)", [kpf_vide], 2)
    jsonld_bon = json.dumps({"@type": "Book", "description": "L'ouvrage fondateur"}, ensure_ascii=False)
    jsonld_mauvais = json.dumps({"@type": "Book", "description": "L&#39;ouvrage fondateur"}, ensure_ascii=False)
    site = d / "site"; (site / "page").mkdir(parents=True)
    (site / "page" / "index.html").write_text(
        f'<html><head><title>Titre</title><meta name=description content="Une page"><script type=application/ld+json>'
        f'{jsonld_bon}</script></head><body><p>Escale « 110 · <em>Panem et circenses</em> » ; 2026&#8239;;</p>'
        f'<pre><code>*code* &amp;nbsp; **gras**</code></pre></body></html>', encoding="utf-8")
    attendre("site propre (bloc de code écarté)", [site], 0, 0)
    (site / "autre").mkdir()
    (site / "autre" / "index.html").write_text(
        f'<html><head><title>*Titre*</title><meta name="description" content="Une page &amp;amp; plus">'
        f'<script type="application/ld+json">{jsonld_mauvais}</script></head><body><p>Escale « 110 · *Panem et '
        f'circenses* » ; AWP-07 (2026&amp;nbsp;; version 2) ; \x0c ; {{{{% note %}}}}</p></body></html>', encoding="utf-8")
    # titre *Titre*, méta &amp;, JSON-LD &#39;, *Panem*, &nbsp;, \x0c, {{%, %}} = 8
    attendre("site défectueux (texte, titre, méta, JSON-LD)", [site / "autre"], 1, 8)
    (site / "casse").mkdir()
    (site / "casse" / "index.html").write_text('<html><head><script type="application/ld+json">{"a": </script></head></html>',
                                               encoding="utf-8")
    attendre("site au JSON-LD illisible", [site / "casse"], 2)
    for nom, texte, attendu in (("propre", "Napoléon I<super>er</super>, <i>Panem et circenses</i>.", 0),
                                ("défectueux", "Napoléon I&lt;sup&gt;er&lt;/sup&gt;, du **gras**, *Panem et circenses*.", 4)):
        pdf = d / f"{nom}.pdf"
        SimpleDocTemplate(str(pdf)).build([Paragraph(texte, getSampleStyleSheet()["Normal"])])
        attendre(f"PDF {nom}", [pdf], 1 if attendu else 0, attendu)
    vide = d / "vide"; vide.mkdir()
    (vide / "couverture.pdf").write_bytes((d / "propre.pdf").read_bytes())  # seule une couverture : rien d'examinable
    attendre("dossier sans fichier examinable", [vide], 2)
    attendre("cible introuvable", [d / "nexiste_pas"], 2)
    print("TÉMOIN :", "le contrôle mord sur chaque surface et laisse passer le propre" if ok else "ÉCHEC")
    return 0 if ok else 1


def main(argv):
    if "--temoin" in argv:
        return temoin()
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    return verifier(argv)[0]


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except Exception as exc:  # noqa: BLE001 -- une panne du contrôle n'est ni un succès ni un défaut du texte : 2
        print(f"ERREUR du contrôle lui-même : {type(exc).__name__}: {exc}")
        sys.exit(2)
