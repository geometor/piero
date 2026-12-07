"""Deterministic source-first Book Codex assembler for Piero della Francesca's *Libellus*.

Compiles 100% of ``docsrc/quinque_corporibus/`` strictly from
``resources/quinque_corporibus/`` on every ``publish assemble`` invocation:

- All 5 declarative ``.. collection::`` container pages (Book Root + Treatises I–IV)
  from ``structure_map.json["collections"]`` via ``photon_platform.publish.folio_assemble``
- Native Latin title page (``title-la.rst``) from ``resources/quinque_corporibus/apparatus/``
- Book Root summary (``docsrc/quinque_corporibus/summary.rst``) and all 4 Treatise container
  summaries (``docsrc/quinque_corporibus/tractatus_{1..4}/summary.rst``) from ``summaries/``
- All 15 manuscript divisions/parts across 4 synchronized tracks:

  - ``index.rst``: Direct-voice English translation wrapped from
    ``resources/quinque_corporibus/en/``
  - ``la.rst``: Diplomatic Vatican ``Cod. Urb. lat. 632`` Latin compiled directly from visually
    vetted ``resources/quinque_corporibus/folios/<NNNN>.rst`` transcriptions (99 transcribed
    body folios), healing cross-folio word and sentence breaks, emitting dignified Vatican
    archival folio notices for the 36 honestly flagged ``transcription_blocked: true`` folios,
    and embedding all cropped full-color parchment diagrams & gold-leaf illuminations as
    ``.. picture::`` directives without dark-inversion (``invert_png: false``)
  - ``summary.rst``: Analytical synopsis wrapped from ``resources/quinque_corporibus/summaries/``
  - ``notes.rst``: Codicological and mathematical notes wrapped from
    ``resources/quinque_corporibus/notes/`` plus a compact ``.. container:: provenance-colophon``
    rendered via ``photon_platform.publish.folio_assemble.render_provenance_colophon``

- All 179 cropped full-color Renaissance manuscript plates (1 Urbino morocco binding plate at
  Book Root + 178 body diagrams and gold-leaf illuminations across the 14 treatise parts)
  copied byte-for-byte without inversion.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        NON_CONTENT_FOLIO_KINDS,
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        is_blockquote,
        is_heading_block,
        is_structural_block,
        join_across_folio_boundary,
        parse_folio_rst,
        render_provenance_colophon,
        should_merge_folio_boundary,
        sync_collection_containers,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout in monorepo
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        NON_CONTENT_FOLIO_KINDS,
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        is_blockquote,
        is_heading_block,
        is_structural_block,
        join_across_folio_boundary,
        parse_folio_rst,
        render_provenance_colophon,
        should_merge_folio_boundary,
        sync_collection_containers,
    )

EDITION_SLUG = "quinque_corporibus"
BOOK_DOCSRC = "quinque_corporibus"
GH_ORG = "geometor"
GH_REPO = "piero"
GH_BRANCH = "main"
GITHUB_BLOB_BASE = (
    f"https://github.com/{GH_ORG}/{GH_REPO}/blob/{GH_BRANCH}/resources/{EDITION_SLUG}/folios"
)
DIGIVATLIB_BASE = "https://digi.vatlib.it/view/MSS_Urb.lat.632"

UNIT_TRACKS = "English: index | Latin: la | Summary: summary | Notes: notes"
ROOT_TRACKS = "English: index | Latin: title-la | Summary: summary"
PART_TRACKS = "English: index | Summary: summary"
PROVENANCE_MARKER = ".. container:: provenance-colophon"

# Exact set of 36 Vatican Cod. Urb. lat. 632 body folios honestly marked transcription_blocked=true
KNOWN_BLOCKED_FOLIOS: tuple[str, ...] = (
    "0009",
    "0011",
    "0012",
    "0013",
    "0014",
    "0023",
    "0025",
    "0027",
    "0028",
    "0030",
    "0033",
    "0034",
    "0046",
    "0057",
    "0058",
    "0065",
    "0066",
    "0070",
    "0072",
    "0073",
    "0074",
    "0076",
    "0077",
    "0080",
    "0083",
    "0084",
    "0085",
    "0086",
    "0087",
    "0088",
    "0095",
    "0106",
    "0107",
    "0118",
    "0119",
    "0126",
)

# Folio pairs where the Renaissance scribe split a word across a leaf boundary without a hyphen
_UNHYPHENATED_WORD_SPLITS: dict[tuple[str, str], tuple[str, str]] = {
    ("0140", "0141"): ("la", "tus"),
}

_SOURCE_META_LINE_RE = re.compile(r"^:([a-zA-Z0-9_-]+):(?!`)\s*(.*)$")
_INLINE_FOLIO_RE = re.compile(r"^\.\.\s+folio::\b")
_MARGINALIA_RUBRIC_RE = re.compile(r"^\.\.\s+rubric::\s*Marginalia\b", re.IGNORECASE)
_FOOTNOTE_START_RE = re.compile(r"^\.\.\s+\[#([A-Za-z0-9_]+)\]\s+")
_FN_REF_RE = re.compile(r"\[#([A-Za-z0-9_]+)\]_")
_PROVENANCE_SPLIT_RE = re.compile(
    r"\n+(?:(?:Archival Folio Provenance|Folio Audit Trail & Scholarly Provenance)\n-+|"
    r"\.\.\s+container::\s+provenance-colophon\b)"
)
_TOCTREE_SPLIT_RE = re.compile(r"\n+\.\.\s+toctree::\b")

__all__ = [
    "BOOK_DOCSRC",
    "DIGIVATLIB_BASE",
    "EDITION_SLUG",
    "GITHUB_BLOB_BASE",
    "KNOWN_BLOCKED_FOLIOS",
    "PART_TRACKS",
    "PROVENANCE_MARKER",
    "ROOT_TRACKS",
    "UNIT_TRACKS",
    "assemble_all",
    "assemble_edition",
    "audit_quinque_corporibus_structure",
    "compile_unit_la_rst",
    "default_repo_root",
    "main",
]

# Keep shared publish primitives referenced cleanly for downstream callers and static analysis
_PUBLISH_PRIMITIVES = (assemble_unit_folios, parse_folio_rst)


def default_repo_root() -> Path:
    """Return the root directory of the ``geometor/piero`` repository."""
    return Path(__file__).resolve().parents[3]


def _sha256_bytes(data: bytes) -> str:
    """Return lowercase hexadecimal SHA-256 digest of ``data``."""
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    """Return lowercase hexadecimal SHA-256 digest of ``path``."""
    return _sha256_bytes(path.read_bytes())


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    """Write ``content`` to ``path`` when changed and ``write`` is True."""
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _copy_if_changed(src: Path, dst: Path, *, write: bool) -> bool:
    """Copy ``src`` to ``dst`` byte-for-byte when bytes differ and ``write`` is True."""
    if not src.is_file():
        raise FileNotFoundError(f"Missing source asset: {src}")
    same = dst.is_file() and _sha256_file(src) == _sha256_file(dst)
    if not same and write:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    return not same


def _rst_overlined_h1(title: str) -> str:
    """Render an overlined and underlined RST H1 heading."""
    clean = " ".join(title.splitlines()).strip()
    bar = "=" * max(3, len(clean))
    return f"{bar}\n{clean}\n{bar}"


def _format_frontmatter(fields: list[tuple[str, str]]) -> str:
    """Render non-empty ``(key, value)`` pairs as RST field-list frontmatter."""
    return "\n".join(f":{k}: {v}" for k, v in fields if v)


def _split_source_meta_and_body(text: str) -> tuple[dict[str, str], str]:
    """Split optional leading ``:key: value`` lines without misparsing inline ``:math:`` roles."""
    lines = text.splitlines()
    meta: dict[str, str] = {}
    idx = 0
    while idx < len(lines):
        stripped = lines[idx].strip()
        if not stripped:
            idx += 1
            if meta:
                break
            continue
        m = _SOURCE_META_LINE_RE.match(stripped)
        if m:
            meta[m.group(1).strip()] = m.group(2).strip()
            idx += 1
            continue
        break
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    return meta, "\n".join(lines[idx:]).strip()


def _parse_folio_rst_safe(text: str) -> tuple[dict[str, str], list[str], list[str]]:
    """Parse a Piero folio ``.rst`` cleanly even when line 1 begins with ``:math:``."""
    meta, body = _split_source_meta_and_body(text)
    body_lines: list[str] = []
    fn_lines: list[str] = []
    in_footnotes = False
    for line in body.splitlines():
        if _FOOTNOTE_START_RE.match(line):
            in_footnotes = True
        if in_footnotes:
            fn_lines.append(line)
        else:
            body_lines.append(line)

    body_str = "\n".join(body_lines).strip()
    body_blocks = [b.rstrip() for b in re.split(r"\n\s*\n", body_str) if b.strip()]

    fn_str = "\n".join(fn_lines).strip()
    fn_blocks: list[str] = []
    if fn_str:
        matches = list(re.finditer(r"(?m)^\.\.\s+\[#[^\]]+\]\s+", fn_str))
        for pos, match in enumerate(matches):
            start = match.start()
            end = matches[pos + 1].start() if pos + 1 < len(matches) else len(fn_str)
            fn_blocks.append(fn_str[start:end].strip())

    return meta, body_blocks, fn_blocks


def _strip_inline_folio_directives(body: str) -> str:
    """Remove any stray inline ``.. folio::`` directive blocks from ``body``."""
    lines = body.splitlines()
    out: list[str] = []
    idx = 0
    n = len(lines)
    while idx < n:
        if _INLINE_FOLIO_RE.match(lines[idx].strip()):
            idx += 1
            while idx < n:
                nxt = lines[idx]
                if not nxt.strip():
                    idx += 1
                    break
                if nxt.startswith((" ", "\t")):
                    idx += 1
                    continue
                break
            continue
        out.append(lines[idx])
        idx += 1
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def _clean_prose_block(block: str) -> str:
    """Join soft-wrapped lines inside plain prose blocks cleanly without altering directives."""
    if is_structural_block(block) or is_blockquote(block):
        return block
    lines = [ln.strip() for ln in block.splitlines() if ln.strip()]
    if len(lines) <= 1:
        return block.strip()
    joined = lines[0]
    for nxt in lines[1:]:
        if joined.endswith("-") and not joined.endswith("--"):
            joined = joined[:-1] + nxt
        else:
            joined = f"{joined} {nxt}"
    return joined


def _wrap_long_prose_line(line: str, *, max_len: int = 2000) -> str:
    """Split over-long prose lines at whitespace so docutils's 10,000-char limit is never hit."""
    if len(line) <= max_len:
        return line
    chunks: list[str] = []
    remaining = line
    while len(remaining) > max_len:
        split_at = -1
        pos = max_len
        while pos > 200:
            cand = remaining.rfind(" ", 0, pos)
            if cand <= 0:
                break
            nxt = remaining[cand + 1 :].lstrip()
            if (
                nxt
                and not nxt.startswith(("-", "*", "+", ":", "..", "|", "."))
                and not re.match(r"^(?:\d+|[a-zA-Z])[.)]\s", nxt)
            ):
                split_at = cand
                break
            pos = cand
        if split_at <= 0:
            split_at = remaining.rfind(" ", 0, max_len)
        if split_at <= 0:
            break
        chunks.append(remaining[:split_at].rstrip())
        remaining = remaining[split_at + 1 :].lstrip()
    if remaining:
        chunks.append(remaining)
    return "\n".join(chunks)


def _wrap_long_prose_block(block: str, *, max_len: int = 2000) -> str:
    """Wrap any single prose line exceeding ``max_len`` in non-structural blocks."""
    if is_structural_block(block) or is_blockquote(block):
        return block
    if all(len(ln) <= max_len for ln in block.splitlines()):
        return block
    return "\n".join(_wrap_long_prose_line(ln, max_len=max_len) for ln in block.splitlines())


def _load_folio_json(folios_dir: Path, fid: str) -> dict[str, Any]:
    """Load ``<fid>.json`` from ``folios_dir`` if present."""
    jpath = folios_dir / f"{fid}.json"
    if not jpath.is_file():
        return {}
    return json.loads(jpath.read_text(encoding="utf-8"))


def _render_picture_block(graphic: dict[str, Any], ms_folio: str) -> str:
    """Render a full-color parchment/gold-leaf ``.. picture::`` block without inversion."""
    fname = str(graphic.get("file") or "").strip()
    label = " ".join(str(graphic.get("label") or fname).split())
    caption_raw = " ".join(str(graphic.get("caption") or "").split())
    alt_text = label or caption_raw or fname
    caption = caption_raw or f"Cod. Urb. lat. 632, {ms_folio} — {label}"
    if ms_folio and ms_folio not in caption and "Urb. lat. 632" not in caption:
        caption = f"Cod. Urb. lat. 632, {ms_folio} — {caption}"
    return f".. picture:: {fname}\n   :alt: {alt_text}\n   :caption: {caption}"


def _render_blocked_folio_notice_la(fid: str, ms_folio: str) -> str:
    """Emit a dignified Latin-track ``.. note::`` notice for an honestly blocked Vatican folio."""
    vat_url = f"{DIGIVATLIB_BASE}/{fid}"
    png_url = f"{GITHUB_BLOB_BASE}/{fid}.png"
    notes_url = f"{GITHUB_BLOB_BASE}/{fid}.notes.rst"
    return (
        ".. note::\n\n"
        f"   **Cod. Urb. lat. 632, {ms_folio}** (``{fid}``) — Transcriptio diplomatica huius folii "
        f"differtur (``transcription_blocked: true``). Consule exemplar Vaticanum "
        f"(`DigiVatLib Urb.lat.632/{fid} <{vat_url}>`_), imaginem codicis "
        f"(`{fid}.png <{png_url}>`_) atque adnotationes paleographicas "
        f"(`{fid}.notes.rst <{notes_url}>`_)."
    )


def _join_piero_boundary(prev_block: str, next_block: str, *, prev_fid: str, curr_fid: str) -> str:
    """Join prose across a folio boundary, healing both hyphenated and known unhyphenated splits."""
    split_pair = _UNHYPHENATED_WORD_SPLITS.get((prev_fid, curr_fid))
    if split_pair is not None:
        tail_seg, head_seg = split_pair
        if prev_block.rstrip().endswith(tail_seg) and next_block.lstrip().startswith(head_seg):
            return prev_block.rstrip() + next_block.lstrip()
    return join_across_folio_boundary(prev_block, next_block)


def compile_unit_la_rst(
    unit: dict[str, Any],
    folios_dir: Path,
    smap_folios: dict[str, Any] | None = None,
) -> tuple[str, list[str]]:
    """Deterministically compile ``la.rst`` for one unit directly from ``folios/<NNNN>.rst``.

    Args:
        unit: Unit metadata dictionary from ``structure_map.json["units"]``.
        folios_dir: Path to ``resources/quinque_corporibus/folios/``.
        smap_folios: Optional ``structure_map.json["folios"]`` mapping.

    Returns:
        Tuple of ``(rendered_rst, referenced_plate_filenames)`` in canonical folio order.
    """
    unit_path = str(unit["path"])
    order = int(unit["order"])
    canonical_id = str(unit["canonical_id"])
    title_la = str(unit["title_la"]).strip()
    breadcrumb_la = str(unit.get("breadcrumb_la") or canonical_id).strip()
    ms_folios = str(unit.get("ms_folios") or "")
    folios: list[str] = [str(f) for f in unit["folios"]]
    folios_csv = ", ".join(folios)
    folio_first = folios[0]
    folio_map_meta = smap_folios or {}

    assembled_blocks: list[str] = []
    pending_diagrams: list[str] = []
    fn_defs: dict[str, str] = {}
    referenced_plates: list[str] = []
    seen_plates: set[str] = set()
    prev_fid = ""
    prev_was_blocked = False

    for fid in folios:
        jdata = _load_folio_json(folios_dir, fid)
        fmeta = folio_map_meta.get(fid, {})
        ms_folio = str(jdata.get("ms_folio") or fmeta.get("ms_folio") or f"folio {fid}")
        is_blocked = bool(fmeta.get("transcription_blocked") or jdata.get("transcription_blocked"))

        lead_plates: list[str] = []
        trail_diagrams: list[str] = []
        for g in jdata.get("graphics") or []:
            gfile = str(g.get("file") or "").strip()
            if not gfile:
                continue
            if gfile not in seen_plates:
                seen_plates.add(gfile)
                referenced_plates.append(gfile)
            pic_blk = _render_picture_block(g, ms_folio)
            if str(g.get("type") or "").strip().lower() == "plate":
                lead_plates.append(pic_blk)
            else:
                trail_diagrams.append(pic_blk)

        if is_blocked:
            if pending_diagrams:
                assembled_blocks.extend(pending_diagrams)
                pending_diagrams.clear()
            assembled_blocks.extend(lead_plates)
            assembled_blocks.append(_render_blocked_folio_notice_la(fid, ms_folio))
            assembled_blocks.extend(trail_diagrams)
            prev_fid = fid
            prev_was_blocked = True
            continue

        rst_path = folios_dir / f"{fid}.rst"
        if not rst_path.is_file():
            raise FileNotFoundError(f"Missing folio transcription for unit {unit_path}: {rst_path}")

        _, raw_body_blocks, raw_fn_blocks = _parse_folio_rst_safe(
            rst_path.read_text(encoding="utf-8")
        )

        for fblk in raw_fn_blocks:
            m_fn = _FOOTNOTE_START_RE.match(fblk.strip())
            if m_fn:
                fn_defs[m_fn.group(1)] = fblk.strip()

        clean_blocks: list[str] = []
        for blk in raw_body_blocks:
            s = blk.strip()
            if not s or _INLINE_FOLIO_RE.match(s) or _MARGINALIA_RUBRIC_RE.match(s):
                continue
            if is_heading_block(s):
                clean_blocks.append(s)
            else:
                clean_blocks.append(_clean_prose_block(blk))

        # Place illuminated initial plates before any fresh non-continuation opening
        if lead_plates:
            if pending_diagrams:
                assembled_blocks.extend(pending_diagrams)
                pending_diagrams.clear()
            assembled_blocks.extend(lead_plates)

        if clean_blocks:
            can_merge = (
                not prev_was_blocked
                and not lead_plates
                and bool(assembled_blocks)
                and (
                    (prev_fid, fid) in _UNHYPHENATED_WORD_SPLITS
                    or should_merge_folio_boundary(assembled_blocks[-1], clean_blocks[0])
                )
            )
            if can_merge:
                assembled_blocks[-1] = _join_piero_boundary(
                    assembled_blocks[-1],
                    clean_blocks[0],
                    prev_fid=prev_fid,
                    curr_fid=fid,
                )
                clean_blocks = clean_blocks[1:]
                # Flush diagrams from the previous folio once the bridged paragraph closes
                if pending_diagrams and (
                    bool(clean_blocks) or not should_merge_folio_boundary(assembled_blocks[-1], "a")
                ):
                    assembled_blocks.extend(pending_diagrams)
                    pending_diagrams.clear()
            elif pending_diagrams:
                assembled_blocks.extend(pending_diagrams)
                pending_diagrams.clear()

            assembled_blocks.extend(clean_blocks)
        elif pending_diagrams:
            assembled_blocks.extend(pending_diagrams)
            pending_diagrams.clear()

        if trail_diagrams:
            # Hold trailing diagrams if the current last block ends mid-sentence or mid-word
            if assembled_blocks and should_merge_folio_boundary(assembled_blocks[-1], "a"):
                pending_diagrams.extend(trail_diagrams)
            else:
                assembled_blocks.extend(trail_diagrams)

        prev_fid = fid
        prev_was_blocked = False

    if pending_diagrams:
        assembled_blocks.extend(pending_diagrams)
        pending_diagrams.clear()

    assembled_blocks = [_wrap_long_prose_block(blk) for blk in assembled_blocks]
    body_joined = "\n\n".join(assembled_blocks).strip()

    # Balance footnotes strictly to definitions referenced in this unit
    ref_order: list[str] = []
    for fn_id in _FN_REF_RE.findall(body_joined):
        if fn_id not in ref_order:
            ref_order.append(fn_id)
    fn_out_blocks = [fn_defs[fn_id] for fn_id in ref_order if fn_id in fn_defs]

    anchor_la = f"quinque_corporibus-{unit_path.replace('/', '-')}-la"
    fm_str = _format_frontmatter(
        [
            ("order", str(order)),
            ("layout", "book"),
            ("type", "la"),
            ("language", "la"),
            ("title", title_la),
            ("breadcrumb_title", breadcrumb_la),
            ("canonical_id", canonical_id),
            ("original_id", canonical_id),
            ("folio", folio_first),
            ("folios", folios_csv),
            ("tracks", UNIT_TRACKS),
        ]
    )

    parts: list[str] = [
        fm_str,
        f".. _{anchor_la}:",
        _rst_overlined_h1(title_la),
        f".. rubric:: Biblioteca Apostolica Vaticana, Cod. Urb. lat. 632 ({ms_folios})",
    ]
    if body_joined:
        parts.append(body_joined)
    if fn_out_blocks:
        parts.append("----")
        parts.extend(fn_out_blocks)

    return "\n\n".join(p for p in parts if p).rstrip() + "\n", referenced_plates


def _render_unit_provenance(
    folios: list[str],
    folios_dir: Path,
    smap_folios: dict[str, Any],
    *,
    repo_root: Path,
    unit_rel_docsrc: str,
) -> str:
    """Render deterministic compact ``provenance-colophon`` container for ``notes.rst``."""
    records = [
        FolioRecord(
            folio_id=fid,
            rst_path=(folios_dir / f"{fid}.rst") if (folios_dir / f"{fid}.rst").is_file() else None,
            png_path=(folios_dir / f"{fid}.png") if (folios_dir / f"{fid}.png").is_file() else None,
            notes_path=(
                (folios_dir / f"{fid}.notes.rst")
                if (folios_dir / f"{fid}.notes.rst").is_file()
                else None
            ),
            json_path=(
                (folios_dir / f"{fid}.json") if (folios_dir / f"{fid}.json").is_file() else None
            ),
            page=str((smap_folios.get(fid) or {}).get("ms_folio") or ""),
        )
        for fid in folios
    ]
    return render_provenance_colophon(
        records,
        repo_root=repo_root,
        gh_org=GH_ORG,
        gh_repo=GH_REPO,
        gh_branch=GH_BRANCH,
        unit_rel_docsrc=unit_rel_docsrc,
    )


def audit_quinque_corporibus_structure(
    ed_dir: Path,
    smap: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Audit all 154 Vatican scans, 99 transcriptions, 36 honest blocked folios, and 179 crops.

    Args:
        ed_dir: Path to ``resources/quinque_corporibus/``.
        smap: Optional pre-loaded ``structure_map.json`` dictionary.

    Returns:
        Structured audit summary dictionary.
    """
    ed_dir = ed_dir.resolve()
    smap_path = ed_dir / "structure_map.json"
    if smap is None:
        smap = json.loads(smap_path.read_text(encoding="utf-8")) if smap_path.is_file() else {}
    folios_dir = ed_dir / "folios"

    disk_scans = sorted(
        p.stem
        for p in folios_dir.glob("[0-9][0-9][0-9][0-9].png")
        if re.fullmatch(r"\d{4}", p.stem)
    )
    disk_scan_set = set(disk_scans)
    raw_folios = smap.get("folios")
    mapped_folios: dict[str, Any] = raw_folios if isinstance(raw_folios, dict) else {}
    mapped_set = set(mapped_folios.keys())

    unmapped_scans = sorted(disk_scan_set - mapped_set)
    missing_scans = sorted(mapped_set - disk_scan_set)

    unit_folios_all: list[str] = [
        str(fid) for u in (smap.get("units") or []) for fid in (u.get("folios") or [])
    ]
    seen_unit: set[str] = set()
    duplicate_folios: list[str] = []
    for fid in unit_folios_all:
        if fid in seen_unit:
            duplicate_folios.append(fid)
        seen_unit.add(fid)

    content_folios = 0
    non_content_folios = 0
    transcribed_folios = 0
    blocked_folios: list[str] = []
    blocked_with_rst: list[str] = []
    missing_rst: list[str] = []
    missing_notes: list[str] = []
    missing_json: list[str] = []
    missing_crops: list[str] = []
    inverted_flagged: list[str] = []
    unassigned_body_folios: list[str] = []
    total_graphics = 0

    for fid in disk_scans:
        entry = mapped_folios.get(fid, {})
        kind = str(entry.get("kind") or "body")
        is_non_content = kind in NON_CONTENT_FOLIO_KINDS
        if is_non_content:
            non_content_folios += 1
        else:
            content_folios += 1
            if fid not in seen_unit:
                unassigned_body_folios.append(fid)

        rst_p = folios_dir / f"{fid}.rst"
        notes_p = folios_dir / f"{fid}.notes.rst"
        json_p = folios_dir / f"{fid}.json"

        if not notes_p.is_file():
            missing_notes.append(fid)
        if not json_p.is_file():
            missing_json.append(fid)
            jdata: dict[str, Any] = {}
        else:
            jdata = json.loads(json_p.read_text(encoding="utf-8"))

        is_blocked = bool(entry.get("transcription_blocked") or jdata.get("transcription_blocked"))
        if is_blocked:
            blocked_folios.append(fid)
            if rst_p.is_file():
                blocked_with_rst.append(fid)
        elif not is_non_content:
            if rst_p.is_file():
                transcribed_folios += 1
            else:
                missing_rst.append(fid)

        for g in jdata.get("graphics") or []:
            total_graphics += 1
            gfile = str(g.get("file") or "").strip()
            if not gfile or not (folios_dir / gfile).is_file():
                missing_crops.append(f"{fid}:{gfile}")
            if g.get("invert_png") is True:
                inverted_flagged.append(f"{fid}:{gfile}")

    expected_scans = int(smap.get("total_scans") or len(disk_scans))
    scan_count_ok = len(disk_scans) == expected_scans
    known_blocked_match = tuple(blocked_folios) == KNOWN_BLOCKED_FOLIOS

    raw_publish_audit = audit_edition_structure(ed_dir)

    audit_ok = (
        smap_path.is_file()
        and scan_count_ok
        and known_blocked_match
        and not unmapped_scans
        and not missing_scans
        and not duplicate_folios
        and not unassigned_body_folios
        and not missing_rst
        and not blocked_with_rst
        and not missing_notes
        and not missing_json
        and not missing_crops
        and not inverted_flagged
    )

    return {
        "edition": EDITION_SLUG,
        "has_structure_map": smap_path.is_file(),
        "total_scans": len(disk_scans),
        "expected_scans": expected_scans,
        "content_folios": content_folios,
        "non_content_folios": non_content_folios,
        "transcribed_folios": transcribed_folios,
        "blocked_folios": blocked_folios,
        "blocked_count": len(blocked_folios),
        "known_blocked_match": known_blocked_match,
        "blocked_with_rst": blocked_with_rst,
        "unmapped_scans": unmapped_scans,
        "missing_scans": missing_scans,
        "duplicate_folios": duplicate_folios,
        "unassigned_body_folios": unassigned_body_folios,
        "missing_rst": missing_rst,
        "missing_notes": missing_notes,
        "missing_json": missing_json,
        "total_graphics": total_graphics,
        "missing_crops": missing_crops,
        "inverted_flagged": inverted_flagged,
        "publish_folio_missing_rst": raw_publish_audit.get("missing_rst", []),
        "ok": audit_ok,
    }


def _sync_container_summaries(
    ed_dir: Path,
    book_docsrc: Path,
    *,
    write: bool,
    diffs: list[str],
    expected_files: set[str],
) -> list[str]:
    """Compile Book Root and Treatises I–IV container ``summary.rst`` pages."""
    summaries_dir = ed_dir / "summaries"
    specs: list[tuple[Path, Path, str, str, list[tuple[str, str]]]] = [
        (
            summaries_dir / "index.rst",
            book_docsrc / "summary.rst",
            "quinque_corporibus-summary",
            "Summary — On the Five Regular Bodies",
            [
                ("layout", "book"),
                ("type", "summary"),
                ("title", "Summary — On the Five Regular Bodies"),
                ("canonical_id", "Libellus (Summary)"),
                ("breadcrumb_title", "Summary"),
                ("folio", "0001"),
                ("folios", "0001"),
                ("tracks", ROOT_TRACKS),
            ],
        ),
        (
            summaries_dir / "tractatus_1" / "index.rst",
            book_docsrc / "tractatus_1" / "summary.rst",
            "quinque_corporibus-tractatus_1-summary",
            "Summary — First Treatise",
            [
                ("layout", "book"),
                ("type", "summary"),
                ("order", "2"),
                ("title", "Summary — First Treatise"),
                ("canonical_id", "Tractatus I (Summary)"),
                ("breadcrumb_title", "Summary"),
                ("tracks", PART_TRACKS),
            ],
        ),
        (
            summaries_dir / "tractatus_2" / "index.rst",
            book_docsrc / "tractatus_2" / "summary.rst",
            "quinque_corporibus-tractatus_2-summary",
            "Summary — Second Treatise",
            [
                ("layout", "book"),
                ("type", "summary"),
                ("order", "3"),
                ("title", "Summary — Second Treatise"),
                ("canonical_id", "Tractatus II (Summary)"),
                ("breadcrumb_title", "Summary"),
                ("tracks", PART_TRACKS),
            ],
        ),
        (
            summaries_dir / "tractatus_3" / "index.rst",
            book_docsrc / "tractatus_3" / "summary.rst",
            "quinque_corporibus-tractatus_3-summary",
            "Summary — Third Treatise",
            [
                ("layout", "book"),
                ("type", "summary"),
                ("order", "4"),
                ("title", "Summary — Third Treatise"),
                ("canonical_id", "Tractatus III (Summary)"),
                ("breadcrumb_title", "Summary"),
                ("tracks", PART_TRACKS),
            ],
        ),
        (
            summaries_dir / "tractatus_4" / "index.rst",
            book_docsrc / "tractatus_4" / "summary.rst",
            "quinque_corporibus-tractatus_4-summary",
            "Summary — Fourth Treatise",
            [
                ("layout", "book"),
                ("type", "summary"),
                ("order", "5"),
                ("title", "Summary — Fourth Treatise"),
                ("canonical_id", "Tractatus IV (Summary)"),
                ("breadcrumb_title", "Summary"),
                ("tracks", PART_TRACKS),
            ],
        ),
    ]

    compiled: list[str] = []
    for src_path, dst_path, anchor, heading, fm_fields in specs:
        if not src_path.is_file():
            raise FileNotFoundError(f"Missing container summary source: {src_path}")
        _, raw_body = _split_source_meta_and_body(src_path.read_text(encoding="utf-8"))
        clean_body = _strip_inline_folio_directives(raw_body)
        parts = [
            _format_frontmatter(fm_fields),
            f".. _{anchor}:",
            _rst_overlined_h1(heading),
            clean_body,
        ]
        rendered = "\n\n".join(p for p in parts if p).rstrip() + "\n"
        rel_posix = dst_path.relative_to(book_docsrc).as_posix()
        expected_files.add(rel_posix)
        if _write_if_changed(dst_path, rendered, write=write):
            diffs.append(rel_posix)
        compiled.append(rel_posix)
    return compiled


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
    notes_only: bool = False,
) -> dict[str, Any]:
    """Deterministically assemble ``docsrc/quinque_corporibus/`` from ``resources/``.

    Args:
        repo_root: Repository root directory (defaults to package checkout root).
        write: When ``True`` (and ``check`` is ``False``), write synchronized files to disk.
        check: When ``True``, run non-mutating verification mode and report any diffs.
        notes_only: When ``True``, regenerate/verify only unit ``notes.rst`` files.

    Returns:
        Structured JSON-safe summary dictionary conforming to ``photon_platform.publish``.
    """
    effective_write = bool(write) and not bool(check)
    root = Path(repo_root).expanduser().resolve() if repo_root is not None else default_repo_root()
    ed_dir = root / "resources" / EDITION_SLUG
    folios_dir = ed_dir / "folios"
    en_dir = ed_dir / "en"
    summaries_dir = ed_dir / "summaries"
    notes_dir = ed_dir / "notes"
    book_docsrc = root / "docsrc" / BOOK_DOCSRC

    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))
    smap_folios: dict[str, Any] = dict(smap.get("folios") or {})
    audit = audit_quinque_corporibus_structure(ed_dir, smap=smap)
    smap_units: list[dict[str, Any]] = list(smap.get("units") or [])
    containers: list[dict[str, Any]] = list(smap.get("collections") or [])

    diffs: list[str] = []
    expected_files: set[str] = set()
    coll_results: list[dict[str, Any]] = []
    container_summaries: list[str] = []
    plates_total = 0

    if not notes_only:
        # 1. Sync all 5 declarative .. collection:: containers (Book Root + Treatises I–IV)
        coll_results = sync_collection_containers(book_docsrc, containers, write=effective_write)
        for cr in coll_results:
            rel_c = str(cr.get("path") or "index.rst")
            expected_files.add(rel_c)
            if cr.get("changed"):
                diffs.append(rel_c)

        # 2. Sync native Latin title page (title-la.rst)
        title_la_src = ed_dir / "apparatus" / "title-la.rst"
        if not title_la_src.is_file():
            raise FileNotFoundError(f"Missing Latin title page source: {title_la_src}")
        expected_files.add("title-la.rst")
        if _copy_if_changed(title_la_src, book_docsrc / "title-la.rst", write=effective_write):
            diffs.append("title-la.rst")

        # 3. Copy Urbino morocco binding plate (0001.g1.png) un-inverted to Book Root
        binding_plate = folios_dir / "0001.g1.png"
        if binding_plate.is_file():
            expected_files.add("0001.g1.png")
            plates_total += 1
            if _copy_if_changed(binding_plate, book_docsrc / "0001.g1.png", write=effective_write):
                diffs.append("0001.g1.png")

        # 4. Sync Book Root and Treatises I–IV container summary.rst pages
        container_summaries = _sync_container_summaries(
            ed_dir,
            book_docsrc,
            write=effective_write,
            diffs=diffs,
            expected_files=expected_files,
        )

    # 5. Compile all 15 leaf units across 4 synchronized tracks + copy un-inverted full-color plates
    units_out: list[dict[str, Any]] = []
    prov_repo_root = ed_dir.resolve().parents[1]

    for unit in smap_units:
        unit_path = str(unit["path"])
        order = int(unit["order"])
        canonical_id = str(unit["canonical_id"])
        title_en = str(unit["title_en"]).strip()
        breadcrumb_en = str(unit.get("breadcrumb_en") or canonical_id).strip()
        rubric = str(unit.get("rubric") or "").strip()
        excerpt = str(unit.get("excerpt") or "").strip()
        card_image = str(unit.get("card_image") or "").strip()
        folios: list[str] = [str(f) for f in unit["folios"]]
        folios_csv = ", ".join(folios)
        folio_first = folios[0]
        unit_dir = book_docsrc / unit_path
        unit_changed: list[str] = []

        rendered_la, unit_plates = compile_unit_la_rst(unit, folios_dir, smap_folios=smap_folios)
        plates_total += len(unit_plates)

        if not notes_only:
            # Copy all cropped full-color parchment diagrams & gold-leaf illuminations untouched
            for gfile in unit_plates:
                rel_g = f"{unit_path}/{gfile}"
                expected_files.add(rel_g)
                if _copy_if_changed(folios_dir / gfile, unit_dir / gfile, write=effective_write):
                    unit_changed.append(gfile)
                    diffs.append(rel_g)

            # Track 2: Diplomatic Vatican Latin (la.rst)
            rel_la = f"{unit_path}/la.rst"
            expected_files.add(rel_la)
            if _write_if_changed(unit_dir / "la.rst", rendered_la, write=effective_write):
                unit_changed.append("la.rst")
                diffs.append(rel_la)

            # Track 1: Direct-voice English translation (index.rst)
            en_src = en_dir / f"{unit_path}.rst"
            if not en_src.is_file():
                raise FileNotFoundError(f"Missing English translation source: {en_src}")
            _, en_body_raw = _split_source_meta_and_body(en_src.read_text(encoding="utf-8"))
            en_body = _TOCTREE_SPLIT_RE.split(en_body_raw)[0].strip()
            en_body = _strip_inline_folio_directives(en_body)
            anchor_en = f"quinque_corporibus-{unit_path.replace('/', '-')}-en"
            fm_en_fields: list[tuple[str, str]] = [
                ("order", str(order)),
                ("layout", "book"),
                ("type", "section"),
                ("title", title_en),
                ("breadcrumb_title", breadcrumb_en),
                ("canonical_id", canonical_id),
                ("original_id", canonical_id),
                ("excerpt", excerpt),
                ("folio", folio_first),
                ("folios", folios_csv),
                ("tracks", UNIT_TRACKS),
            ]
            if card_image:
                fm_en_fields.append(("card_image", card_image))
            en_parts = [
                _format_frontmatter(fm_en_fields),
                f".. _{anchor_en}:",
                _rst_overlined_h1(title_en),
                en_body,
            ]
            rendered_en = "\n\n".join(p for p in en_parts if p).rstrip() + "\n"
            rel_en = f"{unit_path}/index.rst"
            expected_files.add(rel_en)
            if _write_if_changed(unit_dir / "index.rst", rendered_en, write=effective_write):
                unit_changed.append("index.rst")
                diffs.append(rel_en)

            # Track 3: Analytical Summary (summary.rst)
            sum_src = summaries_dir / f"{unit_path}.rst"
            if not sum_src.is_file():
                raise FileNotFoundError(f"Missing unit summary source: {sum_src}")
            _, sum_body_raw = _split_source_meta_and_body(sum_src.read_text(encoding="utf-8"))
            sum_body = _strip_inline_folio_directives(sum_body_raw)
            sum_heading = f"Summary — {title_en}"
            anchor_sum = f"quinque_corporibus-{unit_path.replace('/', '-')}-summary"
            fm_sum = _format_frontmatter(
                [
                    ("order", str(order)),
                    ("layout", "book"),
                    ("type", "summary"),
                    ("title", sum_heading),
                    ("breadcrumb_title", "Summary"),
                    ("canonical_id", f"{canonical_id} (Summary)"),
                    ("original_id", canonical_id),
                    ("excerpt", excerpt),
                    ("folio", folio_first),
                    ("folios", folios_csv),
                    ("tracks", UNIT_TRACKS),
                ]
            )
            sum_parts = [
                fm_sum,
                f".. _{anchor_sum}:",
                _rst_overlined_h1(sum_heading),
            ]
            if rubric:
                sum_parts.append(f".. rubric:: {rubric}")
            sum_parts.append(sum_body)
            rendered_sum = "\n\n".join(p for p in sum_parts if p).rstrip() + "\n"
            rel_sum = f"{unit_path}/summary.rst"
            expected_files.add(rel_sum)
            if _write_if_changed(unit_dir / "summary.rst", rendered_sum, write=effective_write):
                unit_changed.append("summary.rst")
                diffs.append(rel_sum)

        # Track 4: Codicological & Mathematical Notes + Provenance Colophon (notes.rst)
        not_src = notes_dir / f"{unit_path}.rst"
        if not not_src.is_file():
            raise FileNotFoundError(f"Missing unit notes source: {not_src}")
        _, not_body_raw = _split_source_meta_and_body(not_src.read_text(encoding="utf-8"))
        not_body = _PROVENANCE_SPLIT_RE.split(not_body_raw)[0].strip()
        not_body = _strip_inline_folio_directives(not_body)
        not_heading = f"Notes — {title_en}"
        anchor_not = f"quinque_corporibus-{unit_path.replace('/', '-')}-notes"
        prov_colophon = _render_unit_provenance(
            folios,
            folios_dir,
            smap_folios,
            repo_root=prov_repo_root,
            unit_rel_docsrc=f"{BOOK_DOCSRC}/{unit_path}",
        )
        fm_not = _format_frontmatter(
            [
                ("order", str(order)),
                ("layout", "book"),
                ("type", "notes"),
                ("title", not_heading),
                ("breadcrumb_title", "Notes"),
                ("canonical_id", f"{canonical_id} (Notes)"),
                ("original_id", canonical_id),
                ("excerpt", excerpt),
                ("folio", folio_first),
                ("folios", folios_csv),
                ("tracks", UNIT_TRACKS),
            ]
        )
        not_parts = [
            fm_not,
            f".. _{anchor_not}:",
            _rst_overlined_h1(not_heading),
        ]
        if rubric:
            not_parts.append(f".. rubric:: {rubric}")
        not_parts.append(not_body)
        if prov_colophon.strip():
            not_parts.append(prov_colophon.strip())
        rendered_not = "\n\n".join(p for p in not_parts if p).rstrip() + "\n"
        rel_not = f"{unit_path}/notes.rst"
        expected_files.add(rel_not)
        if _write_if_changed(unit_dir / "notes.rst", rendered_not, write=effective_write):
            unit_changed.append("notes.rst")
            diffs.append(rel_not)

        units_out.append(
            {
                "unit": unit_path,
                "canonical_id": canonical_id,
                "folios": folios,
                "plates": unit_plates,
                "changed_files": unit_changed,
            }
        )

    # 6. Prune any unexpected stale files left inside docsrc/quinque_corporibus/
    if not notes_only and book_docsrc.is_dir():
        for existing_path in sorted(book_docsrc.rglob("*")):
            if not existing_path.is_file():
                continue
            rel_ex = existing_path.relative_to(book_docsrc).as_posix()
            if rel_ex not in expected_files:
                diffs.append(f"stale:{rel_ex}")
                if effective_write:
                    existing_path.unlink()

    diffs.sort()
    audit_ok = bool(audit.get("ok"))
    reported_diffs = [] if effective_write else diffs

    return {
        "edition": EDITION_SLUG,
        "ok": audit_ok and not reported_diffs,
        "audit_ok": audit_ok,
        "mode": "assembled" if effective_write else "check",
        "audit": audit,
        "folios_total": audit["total_scans"],
        "content_folios_total": audit["content_folios"],
        "transcribed_folios_total": audit["transcribed_folios"],
        "blocked_folios": audit["blocked_folios"],
        "units_total": len(units_out),
        "units_count": len(units_out),
        "plates_total": plates_total,
        "collections": coll_results,
        "collections_count": len(coll_results),
        "container_summaries": container_summaries,
        "units": units_out,
        "diffs": reported_diffs,
    }


def assemble_all(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
    notes_only: bool = False,
) -> dict[str, Any]:
    """Assemble all source-backed editions in ``geometor/piero``."""
    return assemble_edition(
        repo_root=repo_root,
        write=write,
        check=check,
        notes_only=notes_only,
    )


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for ``python -m geometor.piero.assemble``."""
    parser = argparse.ArgumentParser(
        description=(
            "Deterministically assemble and verify Piero della Francesca's "
            "Libellus de Quinque Corporibus Regularibus (Cod. Urb. lat. 632)."
        )
    )
    parser.add_argument("--repo", default=None, help="Path to repository root.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dry-run audit and deterministic parity check without writing files.",
    )
    parser.add_argument(
        "--notes-only",
        action="store_true",
        help="Regenerate or verify only unit notes.rst provenance colophons.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit compact JSON assembly summary.",
    )
    args = parser.parse_args(argv)
    res = assemble_edition(
        args.repo,
        write=not args.check,
        check=args.check,
        notes_only=args.notes_only,
    )
    if args.as_json:
        summary = {k: v for k, v in res.items() if k != "units"}
        print(json.dumps(summary, indent=2, default=str))
    else:
        mode = "CHECK" if args.check else "ASSEMBLED"
        audit = res["audit"]
        print(
            f"[{mode}] piero:{EDITION_SLUG}: "
            f"{audit['transcribed_folios']}/{audit['content_folios']} body folios transcribed "
            f"(blocked={audit['blocked_count']}, total_scans={audit['total_scans']}), "
            f"units={res['units_count']}, plates={res['plates_total']}, "
            f"diffs={len(res['diffs'])}, audit_ok={res['audit_ok']}"
        )
        for d in res["diffs"][:15]:
            print(f"  ! diff -> {d}")
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
