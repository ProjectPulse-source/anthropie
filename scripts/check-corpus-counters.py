#!/usr/bin/env python3
"""Linter cohérence corpus AWP — détecte les chiffres durs désynchronisés.

Vérité runtime : compte les AWP par glob de content/awp/awp-*.md (FR) et
content/awp/awp-*.en.md (EN). Puis scanne content/, layouts/, i18n/, data/
à la recherche de mentions textuelles "cinq Anthropie Working Papers",
"five AWP", "5 Anthropie Working Papers", etc. qui divergent de la vérité.

Sortie : rapport ordonné par chemin/ligne. Code de sortie 0 si aucune
divergence, 1 sinon.

Stdlib pure. Python 3.10+. Encodage UTF-8 forcé pour Windows.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# Encodage console — la promesse du docstring, effectivement tenue
# ---------------------------------------------------------------------------
# Windows sort en cp1252, qui ne sait pas encoder « ✓ », « → », « ⚠ ». Sans
# cette reconfiguration, c'est l'impression de la ligne de SUCCÈS qui lève
# UnicodeEncodeError : le linter sort 1 alors qu'il n'a rien trouvé — un faux
# positif indiscernable d'une divergence réelle, sur le gate que CLAUDE.md
# déclare bloquant avant commit. Vérifié le 2026-08-11 : exit 1 sur corpus sain.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")


# ---------------------------------------------------------------------------
# Conversion mots → entiers (FR + EN, 1 à 10)
# ---------------------------------------------------------------------------
WORDS_TO_INT_FR = {
    "un": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5,
    "six": 6, "sept": 7, "huit": 8, "neuf": 9, "dix": 10,
}
WORDS_TO_INT_EN = {
    "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
    "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
}


# ---------------------------------------------------------------------------
# Patterns de détection (regex, insensibles à la casse)
# ---------------------------------------------------------------------------
PATTERNS = [
    # FR mots AWP (avec ou sans "Anthropie")
    (re.compile(
        r"\b(un|deux|trois|quatre|cinq|six|sept|huit|neuf|dix)\s+"
        r"(?:Anthropie\s+)?Working\s+Papers?\b",
        re.IGNORECASE,
    ), "fr_word"),
    # FR mots AWP sigle (sans "un" : article indéfini polysémique, on n'écrit
    # pas "un AWP" comme compteur cardinal — on dit "1 AWP" si besoin)
    (re.compile(
        r"\b(deux|trois|quatre|cinq|six|sept|huit|neuf|dix)\s+AWP\b",
        re.IGNORECASE,
    ), "fr_word"),
    # EN mots AWP avec qualificatif "Anthropy" ou "Anthropie"
    (re.compile(
        r"\b(one|two|three|four|five|six|seven|eight|nine|ten)\s+"
        r"(?:Anthropy|Anthropie)\s+Working\s+Papers?\b",
        re.IGNORECASE,
    ), "en_word"),
    # EN mots AWP variante (sans qualificatif)
    (re.compile(
        r"\b(one|two|three|four|five|six|seven|eight|nine|ten)\s+"
        r"Working\s+Papers?\b",
        re.IGNORECASE,
    ), "en_word"),
    # EN mots AWP sigle (sans "one" : article indéfini polysémique en EN aussi)
    (re.compile(
        r"\b(two|three|four|five|six|seven|eight|nine|ten)\s+AWP\b",
        re.IGNORECASE,
    ), "en_word"),
    # Numériques AWP (FR + EN, ambigu sur la langue → détection par chemin).
    # Trois chiffres au plus : une année n'est pas un compteur (« in their 2014 working
    # paper », page effet rebond, 12/12/2026, signalée « claimed=2014 »).
    (re.compile(
        r"\b(\d{1,3})\s+(?:Anthropie|Anthropy)?\s*Working\s+Papers?\b",
        re.IGNORECASE,
    ), "numeric"),
    # Numériques AWP sigle
    (re.compile(
        r"\b(\d{1,3})\s+AWP\b",
        re.IGNORECASE,
    ), "numeric"),
    # Périphrase « N textes » : compte les AWP SANS les nommer. Tous les motifs
    # ci-dessus exigent « Working Papers » ou « AWP » accolé au nombre ; le
    # gabarit layouts/serie-awp/list.html écrit « Six textes pour formaliser
    # l'hypothèse ». Le compteur y est donc resté à « Six » alors que la série
    # comptait huit papers, dans les DEUX langues, sans qu'aucun motif ne le voie
    # — un audit externe l'avait signalé le 2026-08-02, et le linter continuait à
    # sortir « Aucune divergence détectée ✓ ». On ancre la formulation elle-même,
    # stable et propre au corpus, comme pour /a-propos/ plus bas : un motif large
    # sur « N textes » déclencherait à tort sur « Deux textes de méthode »
    # (/ressources/) ou « les dix-sept textes » (/a-propos/).  (2026-09-29)
    (re.compile(
        r"\b(deux|trois|quatre|cinq|six|sept|huit|neuf|dix)\s+textes?\s+pour\s+formaliser",
        re.IGNORECASE,
    ), "fr_word"),
    (re.compile(
        r"\b(two|three|four|five|six|seven|eight|nine|ten)\s+texts?\s+to\s+formali[sz]e",
        re.IGNORECASE,
    ), "en_word"),

    # ---- CORPUS DE LIVRES (et non plus AWP) -------------------------------------
    # Ancres exigeantes : le compteur doit etre suivi, dans la meme phrase, d'une
    # marque du cadre anthropique. Sans cette contrainte, « deux livres » dans une
    # phrase quelconque du site declencherait a tort.
    (re.compile(
        r"\b(deux|trois|quatre|cinq|six)\s+(?:ouvrages?|livres?)\b"
        r"(?=[^.]{0,70}anthropi)",
        re.IGNORECASE,
    ), "fr_word", "livre"),
    (re.compile(
        r"\b(two|three|four|five|six)\s+(?:books?|works?)\b"
        r"(?=[^.]{0,70}anthropi)",
        re.IGNORECASE,
    ), "en_word", "livre"),
    (re.compile(
        r"\b(two|three|four|five|six)\s+developing\s+the\s+anthropic\b",
        re.IGNORECASE,
    ), "en_word", "livre"),
    # Le lookahead des deux motifs generiques ci-dessus exige « anthropi » APRES
    # le compteur. Sur /a-propos/, la phrase le place AVANT (« Il developpe le
    # cadre anthropique [...] dans une serie de working papers et deux ouvrages
    # publies ») : le compteur y est reste faux apres la parution du 3e livre,
    # dans les DEUX langues, sans que rien ne le signale. RE2/Python n'ont pas de
    # lookbehind de longueur variable exploitable ici -> on ancre la formulation
    # elle-meme, qui est stable et propre au corpus.  (2026-08-11)
    (re.compile(
        r"\b(deux|trois|quatre|cinq|six)\s+ouvrages?\s+publi",
        re.IGNORECASE,
    ), "fr_word", "livre"),
    # « published books » n'est propre au corpus que dans une phrase qui nomme le cadre (/a-propos/) :
    # /chercheur-independant/ compte tout le catalogue (« six published books », 05/11/2026), vrai
    # et accuse a tort. Ancre : « anthrop » (anthropy, anthropic) plus tot dans la meme phrase,
    # motif consommant ; temoin : « five » mis a la place de « four » sur /a-propos/ est signale.
    (re.compile(
        r"anthrop[^.]{0,250}?\b(two|three|four|five|six)\s+published\s+books?\b",
        re.IGNORECASE,
    ), "en_word", "livre"),
]


# ---------------------------------------------------------------------------
# Normalisation HTML inline (tolérer <em>, <i>, <strong>, <b>, <span>)
# ---------------------------------------------------------------------------
# Le hero index.html écrit p.ex. "cinq <em>Anthropie Working Papers</em>" ;
# sans normalisation le pattern \b(cinq)\s+Anthropie\b ne matche pas car le
# tag <em> est intercalé. On retire les tags inline simples avant matching,
# mais on garde la ligne d'origine pour l'extrait affiché à l'utilisateur.
INLINE_TAGS_RE = re.compile(
    r"</?(?:em|i|strong|b|span|a|code|kbd|mark|small|sub|sup)\b[^>]*>",
    re.IGNORECASE,
)


def _strip_inline_html(line: str) -> str:
    """Retire les tags HTML inline simples, conserve le reste."""
    return INLINE_TAGS_RE.sub("", line)


# ---------------------------------------------------------------------------
# Exclusions
# ---------------------------------------------------------------------------
EXCLUDED_PREFIXES = (
    ".git/", ".git\\",
    "node_modules/", "node_modules\\",
    "public/", "public\\",
    "resources/", "resources\\",
    ".hugo_cache/", ".hugo_cache\\",
    "docs/archive/", "docs\\archive\\",
    "scripts/", "scripts\\",  # exclure le linter lui-même
)
EXCLUDED_FILES = (
    "BRIEF-CLAUDE-CODE-REDESIGN.md",
)
SCANNED_DIRS = ("content", "layouts", "i18n", "data")
SCANNED_EXTS = (".md", ".html", ".toml", ".yaml", ".yml")


def _is_excluded(rel_path: str) -> bool:
    """Vrai si le chemin (forme relative) est exclu du scan."""
    rp = rel_path.replace("\\", "/")
    if any(rp.startswith(p.replace("\\", "/")) for p in EXCLUDED_PREFIXES):
        return True
    if Path(rp).name in EXCLUDED_FILES:
        return True
    return False


def _detect_lang(rel_path: str) -> str:
    """Détecte la langue d'un fichier par convention de nommage du repo."""
    rp = rel_path.replace("\\", "/")
    name = Path(rp).name.lower()
    if name.endswith(".en.md") or name.endswith(".en.html"):
        return "en"
    if name.endswith(".fr.md") or name.endswith(".fr.html"):
        return "fr"
    if rp == "i18n/en.toml" or name == "en.toml":
        return "en"
    if rp == "i18n/fr.toml" or name == "fr.toml":
        return "fr"
    return "fr"  # defaultContentLanguage du site


def count_awps(repo_root: Path) -> tuple[int, int]:
    """Compte les AWPs FR + EN par glob du filesystem."""
    fr = sorted(repo_root.glob("content/awp/awp-*.md"))
    fr = [p for p in fr if not p.name.endswith(".en.md")
          and not p.name.startswith("_index")]
    en = sorted(repo_root.glob("content/awp/awp-*.en.md"))
    en = [p for p in en if not p.name.startswith("_index")]
    return len(fr), len(en)


def count_livres_anthropie(repo_root: Path) -> tuple[int, int]:
    """Compte les livres PUBLIES du corpus anthropique (draft exclu), FR puis EN.

    Draft exclu volontairement : un livre en draft n'est pas dans la grille du site,
    donc le texte d'intro qui l'ignore est JUSTE. La garde doit se declencher au
    moment ou le livre parait, pas au moment ou on prepare sa fiche.
    """
    def compte(motif: str) -> int:
        n = 0
        for p in sorted(repo_root.glob(motif)):
            if p.name.startswith("_index"):
                continue
            txt = p.read_text(encoding="utf-8", errors="replace")
            m = re.search(r"(?s)\A---(.*?)^---", txt, re.M)
            fm = m.group(1) if m else ""
            if not re.search(r'serie:\s*"anthropie"', fm):
                continue
            if re.search(r"(?m)^draft:\s*true", fm):
                continue
            n += 1
        return n
    fr = compte("content/livres/*.md") - compte("content/livres/*.en.md")
    # ⚠ LA VÉRITÉ EN EST LA MÊME QUE LA FR, et ce n'est pas un raccourci.
    # Première version : on comptait les seuls `*.en.md` → vérité EN = 1, et le linter
    # accusait « two books » d'être faux. Vérification faite sur le HTML rendu : la page
    # /en/books/ affiche bien DEUX cartes de corpus — Hugo retombe sur la page FR quand
    # la traduction manque (`dette-publique` n'a pas de `.en.md`). Le compteur visible
    # est donc celui du corpus, pas celui des fichiers traduits.
    # Un garde-fou qui accuse à tort est pire qu'aucun : on l'apprend à ignorer.
    return fr, fr


def scan_file(rel_path: str, abs_path: Path,
              truths: dict) -> list[tuple[int, str, int, int, str]]:
    """Scanne un fichier, retourne [(ligne, lang, claimed, truth, extrait)]."""
    out: list[tuple[int, str, int, int, str]] = []
    try:
        text = abs_path.read_text(encoding="utf-8", errors="replace")
    except (OSError, UnicodeError):
        return out

    lang = _detect_lang(rel_path)
    lines = text.splitlines()

    # Le journal de version de data/works.yaml (meta.changelog) est un HISTORIQUE date :
    # « 8 AWP » y etait vrai a sa date et le reste. Le scanner signalait ces lignes a
    # chaque nouvel AWP (constate a l'ajout d'AWP-09, 2026-10-04) ; les reecrire
    # falsifierait l'historique. On saute le bloc, du « changelog: » au premier
    # retour a une indentation <= celle de la cle.
    histo = set()
    if rel_path.replace("\\", "/") == "data/works.yaml":
        debut = next((i for i, l in enumerate(lines) if l.strip() == "changelog:"), None)
        if debut is not None:
            ind = len(lines[debut]) - len(lines[debut].lstrip())
            i = debut + 1
            while i < len(lines) and (not lines[i].strip()
                                      or len(lines[i]) - len(lines[i].lstrip()) > ind):
                histo.add(i + 1)
                i += 1

    for lineno, line in enumerate(lines, start=1):
        if lineno in histo:
            continue
        # Ligne dé-taguée pour matching ; ligne originale conservée pour extrait
        line_stripped = _strip_inline_html(line)
        for entree in PATTERNS:
            # Les entrees historiques sont des paires ; les nouvelles portent le
            # corpus vise. Defaut « awp » : aucune regle existante n'est touchee.
            pat, ptype = entree[0], entree[1]
            corpus = entree[2] if len(entree) > 2 else "awp"
            for m in pat.finditer(line_stripped):
                token = m.group(1).lower()
                if ptype == "fr_word":
                    claimed = WORDS_TO_INT_FR.get(token)
                elif ptype == "en_word":
                    claimed = WORDS_TO_INT_EN.get(token)
                else:  # numeric
                    try:
                        claimed = int(token)
                    except ValueError:
                        continue
                if claimed is None:
                    continue
                t_fr, t_en = truths[corpus]
                truth = t_fr if lang == "fr" else t_en
                if claimed == truth:
                    continue
                extrait = line.strip()
                if len(extrait) > 100:
                    # Centrer autour du match si possible
                    start = max(0, m.start() - 30)
                    extrait = extrait[start:start + 100]
                out.append((lineno, lang, claimed, truth, extrait))
                break  # une seule détection par ligne suffit
    return out


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    truth_fr, truth_en = count_awps(repo_root)
    livre_fr, livre_en = count_livres_anthropie(repo_root)
    truths = {"awp": (truth_fr, truth_en), "livre": (livre_fr, livre_en)}

    print(f"Vérité corpus : {truth_fr} AWP FR | {truth_en} AWP EN")
    print(f"                {livre_fr} livre(s) anthropie FR publié(s) | "
          f"{livre_en} EN  (draft exclu)")
    print()

    all_findings: list[tuple[str, int, str, int, int, str]] = []

    for sub in SCANNED_DIRS:
        base = repo_root / sub
        if not base.exists():
            continue
        for path in sorted(base.rglob("*")):
            if not path.is_file():
                continue
            if path.suffix.lower() not in SCANNED_EXTS:
                continue
            rel = path.relative_to(repo_root).as_posix()
            if _is_excluded(rel):
                continue
            findings = scan_file(rel, path, truths)
            for f in findings:
                all_findings.append((rel,) + f)

    # Tri stable par chemin puis ligne
    all_findings.sort(key=lambda t: (t[0], t[1]))

    if not all_findings:
        print("Aucune divergence détectée. ✓")
        return 0

    print(f"Divergences détectées : {len(all_findings)}")
    print()
    for rel, lineno, lang, claimed, truth, extrait in all_findings:
        print(f"{rel}:{lineno} [{lang}] — claimed={claimed} truth={truth} | "
              f"{extrait}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
