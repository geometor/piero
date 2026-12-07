"""Primary-source title parity, track-language purity, and RST heading hygiene tests for Piero."""

from __future__ import annotations

import json
import re
from pathlib import Path

from geometor.piero.assemble import EDITION_SLUG

REPO_ROOT = Path(__file__).resolve().parents[1]
RESOURCES_DIR = REPO_ROOT / "resources" / EDITION_SLUG
DOC_BOOK = REPO_ROOT / "docsrc" / EDITION_SLUG

_RST_ADORNMENTS = set("=-~^\"#*+`:.'_")
_ANACHRONISM_PATTERNS = (
    re.compile(r":math:", re.I),
    re.compile(r"\(pp?\.\s*[IVXLCDM0-9–\-]+\)", re.I),
    re.compile(r"\(\*[^*]+\*\)", re.I),
    re.compile(r"\(\d{4}\s*/\s*\d{4}", re.I),
    re.compile(r"—\s*(?:Latin|Greek|German|French|Italian)\s*(?:\(|$)", re.I),
    re.compile(r"\((?:Deutsch|Textus Latinus|Latin|Greek|French|Italian)\b", re.I),
    re.compile(
        r"(?<!\w)(Prop\.|Chapter|Book|Theorem|Problem|Section|Definition)\s+\1(?=\s|$)",
        re.I,
    ),
    re.compile(
        r"\b(?:Quadrance|Conformal Inversion|Triple Quad|Circular Inversion"
        r"|SAS Spherical|Side-Angle-Side|Socratic Ignorance|Euler Line)\b",
        re.I,
    ),
)


def _is_adornment(line: str, min_len: int = 3) -> bool:
    return len(line) >= min_len and len(set(line)) == 1 and line[0] in _RST_ADORNMENTS


def _extract_meta_and_h1(rst_path: Path) -> tuple[dict[str, str], str]:
    """Return ``(frontmatter_dict, top_h1_title)`` for a compiled codex RST file."""
    lines = rst_path.read_text(encoding="utf-8").splitlines()
    meta: dict[str, str] = {}
    for ln in lines:
        s = ln.strip()
        if not s:
            if meta:
                break
            continue
        if s.startswith(":") and ":" in s[1:] and not s.startswith(":math:`"):
            k, v = s[1:].split(":", 1)
            meta[k.strip()] = v.strip()
        else:
            break

    h1 = ""
    for i in range(len(lines) - 1):
        line = lines[i].strip()
        nxt = lines[i + 1].strip()
        if line and not _is_adornment(line) and _is_adornment(nxt) and len(nxt) >= len(line):
            h1 = line
            break
        if _is_adornment(line) and i + 2 < len(lines):
            mid = lines[i + 1].strip()
            bot = lines[i + 2].strip()
            if mid and bot == line:
                h1 = mid
                break
    return meta, h1


def _copies_english_heading(en_h1: str, lh1: str) -> bool:
    """Detect whether an original-language H1 copies the English H1 verbatim."""
    en_low = en_h1.strip().lower()
    lh_low = lh1.strip().lower()
    if len(en_low) <= 18:
        return False
    if re.match(r"^(?:Introduction|Appendix|Preface|Prologue|Applications)", en_h1, re.I):
        return False
    if lh_low == en_low:
        return True
    en_words = re.findall(r"[a-zA-Z\u00c0-\u024f\u0370-\u03ff]+", en_low)
    lh_words = re.findall(r"[a-zA-Z\u00c0-\u024f\u0370-\u03ff]+", lh_low)
    if not en_words or not lh_words:
        return False
    shared = sum(1 for a, b in zip(en_words, lh_words) if a == b)
    overlap = len(set(en_words) & set(lh_words)) / max(len(set(en_words)), 1)
    return lh_low.startswith(en_low[:18]) and (shared >= 4 or overlap >= 0.60)


def test_book_root_latin_title_page_and_container_purity() -> None:
    """Verify Book Root collection, authentic Latin title page, and four Treatise containers."""
    root_txt = (DOC_BOOK / "index.rst").read_text(encoding="utf-8")
    root_meta, root_h1 = _extract_meta_and_h1(DOC_BOOK / "index.rst")
    assert root_h1 == "On the Five Regular Bodies"
    assert root_meta.get("title") == root_h1
    assert root_meta.get("book_title") == root_h1
    assert ".. collection::" in root_txt
    assert ".. list-table::" not in root_txt, (
        "Contrived table must live in summary.rst, not index.rst"
    )
    assert "Four Treatises (~140 Cases)" not in root_txt

    # Native Latin title page: pure Latin, authentic Vatican rubrics, zero English leaks
    tla_txt = (DOC_BOOK / "title-la.rst").read_text(encoding="utf-8")
    tla_meta, tla_h1 = _extract_meta_and_h1(DOC_BOOK / "title-la.rst")
    assert tla_h1 == "Libellus de Quinque Corporibus Regularibus"
    assert tla_meta.get("language") == "la"
    assert tla_meta.get("breadcrumb_title") == "Titulus"
    assert tla_meta.get("title") == tla_h1
    expected_la_headings = (
        "Prohemium",
        "Tractatus Primus",
        "Tractatus Secundus",
        "Tractatus Tertius",
        "Tractatus Quartus",
    )
    for expected_la in expected_la_headings:
        assert expected_la in tla_txt
    forbidden_en_headings = (
        "First Treatise",
        "Second Treatise",
        "Third Treatise",
        "Fourth Treatise",
        "Preface",
    )
    for forbidden_en in forbidden_en_headings:
        assert forbidden_en not in tla_txt

    # Four Treatise containers
    expected_treatises = {
        "tractatus_1": "First Treatise",
        "tractatus_2": "Second Treatise",
        "tractatus_3": "Third Treatise",
        "tractatus_4": "Fourth Treatise",
    }
    for slug, expected_title in expected_treatises.items():
        c_meta, c_h1 = _extract_meta_and_h1(DOC_BOOK / slug / "index.rst")
        assert c_h1 == expected_title
        assert c_meta.get("title") == expected_title
        assert c_meta.get("breadcrumb_title") == expected_title
        assert c_meta.get("excerpt")
        assert "book_title" not in c_meta, f"Nested :book_title: forbidden on {slug}/index.rst"

        cs_meta, cs_h1 = _extract_meta_and_h1(DOC_BOOK / slug / "summary.rst")
        assert cs_h1 == f"Summary — {expected_title}"
        assert cs_meta.get("title") == cs_h1


def test_all_15_units_title_and_track_language_parity() -> None:
    """Enforce zero anachronisms, zero English leaks onto Latin tracks, and exact heading parity."""
    smap = json.loads((RESOURCES_DIR / "structure_map.json").read_text(encoding="utf-8"))
    english_leak_tokens = ("Part ", "Folios ", "Treatise", "Preface", "Case ", "Summary", "Notes")

    for unit in smap["units"]:
        u_dir = DOC_BOOK / unit["path"]
        en_meta, en_h1 = _extract_meta_and_h1(u_dir / "index.rst")
        la_meta, la_h1 = _extract_meta_and_h1(u_dir / "la.rst")
        sum_meta, sum_h1 = _extract_meta_and_h1(u_dir / "summary.rst")
        not_meta, not_h1 = _extract_meta_and_h1(u_dir / "notes.rst")

        assert en_h1 == unit["title_en"]
        assert en_meta.get("title") == unit["title_en"]
        assert en_meta.get("excerpt")

        assert la_h1 == unit["title_la"]
        assert la_meta.get("title") == unit["title_la"]
        assert la_meta.get("language") == "la"
        assert "excerpt" not in la_meta, f"English :excerpt: leaked onto {unit['path']}/la.rst"
        assert not _copies_english_heading(en_h1, la_h1)
        assert not re.match(r"^(?:CAPUT|CAPITOLO)\s+[IVXLCDM0-9]+\.?$", la_h1, re.I)

        for tok in english_leak_tokens:
            assert tok not in la_h1, (
                f"English token {tok!r} leaked onto {unit['path']}/la.rst: {la_h1!r}"
            )

        for val in (en_h1, en_meta.get("title", ""), la_h1, la_meta.get("title", "")):
            for pat in _ANACHRONISM_PATTERNS:
                assert not pat.search(val), (
                    f"Title purity violation ({pat.pattern}) in {unit['path']}: {val!r}"
                )

        assert sum_h1 == f"Summary — {unit['title_en']}"
        assert sum_meta.get("title") == sum_h1
        assert not_h1 == f"Notes — {unit['title_en']}"
        assert not_meta.get("title") == not_h1


def test_universal_rst_heading_underline_and_style_hygiene() -> None:
    """Verify every RST heading across all 71 compiled files has valid underline and clean text."""
    rst_files = sorted(DOC_BOOK.rglob("*.rst"))
    assert len(rst_files) == 71

    for rst_path in rst_files:
        lines = rst_path.read_text(encoding="utf-8").splitlines()
        for i in range(len(lines) - 1):
            s = lines[i].strip()
            nxt = lines[i + 1].strip()
            prev_short_adorn = (
                i > 0
                and _is_adornment(lines[i - 1].strip())
                and len(lines[i - 1].strip()) < len(s)
            )
            if (
                s
                and not s.startswith((":", "..", "|", "*", "-", " "))
                and nxt
                and len(nxt) >= 3
                and set(nxt) <= {"=", "-", "~", "^"}
                and not prev_short_adorn
            ):
                assert len(nxt) >= len(s), f"Short heading underline in {rst_path}:{i + 1}: {s!r}"
                assert ":math:" not in s, f":math: role in heading in {rst_path}:{i + 1}: {s!r}"
                assert not (s.isupper() and len(s) > 4), (
                    f"ALL-CAPS heading in {rst_path}:{i + 1}: {s!r}"
                )
