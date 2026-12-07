"""Deterministic source-first assembly, audit, and cold-rebuild parity tests for Piero."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from geometor.piero.assemble import (
    DIGIVATLIB_BASE,
    EDITION_SLUG,
    KNOWN_BLOCKED_FOLIOS,
    PROVENANCE_MARKER,
    assemble_all,
    assemble_edition,
    audit_quinque_corporibus_structure,
    compile_unit_la_rst,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
ED_DIR = REPO_ROOT / "resources" / EDITION_SLUG
DOC_BOOK = REPO_ROOT / "docsrc" / EDITION_SLUG


def _sha256_file(path: Path) -> str:
    """Return lowercase hexadecimal SHA-256 digest of ``path``."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_init_does_not_import_assemble_or_publish() -> None:
    """Ensure ``__init__.py`` stays free of ``assemble`` / ``photon_platform`` imports for CI."""
    init_path = REPO_ROOT / "src" / "geometor" / "piero" / "__init__.py"
    init_txt = init_path.read_text(encoding="utf-8")
    assert "assemble" not in init_txt
    assert "photon_platform" not in init_txt


def test_folio_layer_manifests_normalized_statuses_and_known_blocked_folios() -> None:
    """Verify all 154 Vatican scans, normalized statuses, 36 blocked folios, and 179 plates."""
    folios_dir = ED_DIR / "folios"
    smap = json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))
    fmap = json.loads((ED_DIR / "folio_map.json").read_text(encoding="utf-8"))

    disk_scans = sorted(
        p.stem
        for p in folios_dir.glob("[0-9][0-9][0-9][0-9].png")
        if re.fullmatch(r"\d{4}", p.stem)
    )
    assert len(disk_scans) == 154
    assert smap["total_scans"] == 154
    assert set(smap["folios"].keys()) == set(disk_scans)
    assert set(fmap.keys()) == set(disk_scans)

    for fid in disk_scans:
        entry = smap["folios"][fid]
        assert (folios_dir / f"{fid}.notes.rst").is_file(), f"Missing {fid}.notes.rst"
        assert (folios_dir / f"{fid}.json").is_file(), f"Missing {fid}.json"
        jdata = json.loads((folios_dir / f"{fid}.json").read_text(encoding="utf-8"))

        if entry["kind"] != "body":
            assert entry["status"] == "non_content"
        elif fid in KNOWN_BLOCKED_FOLIOS:
            assert entry["status"] == "blocked"
            assert entry.get("transcription_blocked") is True
            assert jdata.get("transcription_blocked") is True
            assert not (folios_dir / f"{fid}.rst").is_file(), (
                f"Blocked folio {fid} must not have .rst"
            )
        else:
            assert entry["status"] == "transcribed"
            assert not entry.get("transcription_blocked")
            assert (folios_dir / f"{fid}.rst").is_file(), f"Missing {fid}.rst"

        for g in jdata.get("graphics") or []:
            assert g.get("invert_png") is False, (
                f"Full-color manuscript plate must not invert: {fid}"
            )

    audit = audit_quinque_corporibus_structure(ED_DIR, smap=smap)
    assert audit["ok"] is True
    assert audit["total_scans"] == 154
    assert audit["content_folios"] == 135
    assert audit["non_content_folios"] == 19
    assert audit["transcribed_folios"] == 99
    assert audit["blocked_count"] == 36
    assert tuple(audit["blocked_folios"]) == KNOWN_BLOCKED_FOLIOS
    assert audit["known_blocked_match"] is True
    assert audit["blocked_with_rst"] == []
    assert audit["unmapped_scans"] == []
    assert audit["missing_scans"] == []
    assert audit["duplicate_folios"] == []
    assert audit["unassigned_body_folios"] == []
    assert audit["missing_rst"] == []
    assert audit["missing_notes"] == []
    assert audit["missing_json"] == []
    assert audit["total_graphics"] == 179
    assert audit["missing_crops"] == []
    assert audit["inverted_flagged"] == []


def test_compile_unit_la_rst_depagination_footnotes_blocked_notices_and_plates() -> None:
    """Verify all 15 Latin units compile cleanly with healed splits and 178 body plates."""
    smap = json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))
    folios_dir = ED_DIR / "folios"
    compiled: dict[str, str] = {}
    body_plates_total = 0

    for unit in smap["units"]:
        rst, plates = compile_unit_la_rst(unit, folios_dir, smap_folios=smap["folios"])
        upath = str(unit["path"])
        compiled[upath] = rst
        body_plates_total += len(plates)

        assert ".. folio::" not in rst
        assert ".. py_file::" not in rst
        assert ".. rubric:: Marginalia" not in rst
        assert ":class: archival-plate" not in rst
        assert f":title: {unit['title_la']}" in rst
        assert f":folios: {', '.join(unit['folios'])}" in rst

        for pname in plates:
            assert f".. picture:: {pname}" in rst

        for fid in unit["folios"]:
            if fid in KNOWN_BLOCKED_FOLIOS:
                assert f"{DIGIVATLIB_BASE}/{fid}" in rst
                assert f"{fid}.notes.rst" in rst

        refs = set(re.findall(r"\[#([A-Za-z0-9_]+)\]_", rst))
        defs = set(re.findall(r"^\.\.\s+\[#([A-Za-z0-9_]+)\]", rst, re.MULTILINE))
        assert refs == defs, f"Unbalanced footnotes in {upath}: refs={refs} defs={defs}"

        for line in rst.splitlines():
            assert len(line) < 10_000, f"Line exceeds docutils limit in {upath}"

    assert len(compiled) == 15
    assert body_plates_total == 178

    # Cross-folio word/sentence healing & leading :math: preservation
    def _flat(key: str) -> str:
        return " ".join(compiled[key].split())

    assert "ex obscuritate sua a claritate tua illustretur" in _flat("epistola")
    assert "in eadem sint proportione." in _flat("tractatus_1/pars_01")
    assert r"evenient 18 :math:`\frac{714025}{1028196}`" in _flat("tractatus_1/pars_01")
    assert r"qui est :math:`7\frac{1}{5}`" in _flat("tractatus_1/pars_01")
    assert "Igitur totus diameter est 6." in _flat("tractatus_2/pars_01")
    assert "hic est chilindrus et pyramidem vis" in _flat("tractatus_3/pars_03")
    assert r"remanet :math:`85\frac{1}{3}`" in _flat("tractatus_4/pars_03")
    assert "Et latus .AC. est .15. quod quesitum fuerat." in _flat("tractatus_4/pars_04")


def test_assemble_dry_run_zero_diffs_provenance_and_uninverted_plates() -> None:
    """Verify dry-run check mode reports zero diffs, colophons, and raw full-color plates."""
    res_dry = assemble_edition(REPO_ROOT, write=False)
    assert res_dry["ok"] is True
    assert res_dry["audit_ok"] is True
    assert res_dry["diffs"] == []
    assert res_dry["folios_total"] == 154
    assert res_dry["content_folios_total"] == 135
    assert res_dry["transcribed_folios_total"] == 99
    assert tuple(res_dry["blocked_folios"]) == KNOWN_BLOCKED_FOLIOS
    assert res_dry["units_count"] == 15
    assert res_dry["collections_count"] == 5
    assert res_dry["plates_total"] == 179

    res_chk = assemble_all(REPO_ROOT, check=True)
    assert res_chk["ok"] is True
    assert res_chk["diffs"] == []

    # Preserve clean docsrc/sources/ (no _stats.rst.inc telemetry table)
    assert not (REPO_ROOT / "docsrc" / "sources" / "_stats.rst.inc").exists()

    # Universal container summaries and native Latin title page
    assert (DOC_BOOK / "index.rst").is_file()
    assert (DOC_BOOK / "title-la.rst").is_file()
    assert (DOC_BOOK / "summary.rst").is_file()
    assert (DOC_BOOK / "0001.g1.png").is_file()
    for t_idx in range(1, 5):
        assert (DOC_BOOK / f"tractatus_{t_idx}" / "index.rst").is_file()
        assert (DOC_BOOK / f"tractatus_{t_idx}" / "summary.rst").is_file()

    # All 179 full-color plates copied byte-for-byte without dark inversion
    compiled_plates = sorted(DOC_BOOK.rglob("*.g*.png"))
    assert len(compiled_plates) == 179
    for dst_png in compiled_plates:
        src_png = ED_DIR / "folios" / dst_png.name
        assert src_png.is_file()
        assert _sha256_file(dst_png) == _sha256_file(src_png), (
            f"Full-color manuscript plate {dst_png.name} must remain un-inverted byte-for-byte"
        )

    # Zero inline .. folio:: / .. py_file:: directives and valid provenance-colophon in notes.rst
    for rst_file in sorted(DOC_BOOK.rglob("*.rst")):
        txt = rst_file.read_text(encoding="utf-8")
        assert not re.search(r"^\s*\.\.\s+folio::", txt, re.MULTILINE), (
            f"Inline folio in {rst_file}"
        )
        assert ".. py_file::" not in txt, f"Forbidden py_file in {rst_file}"
        assert ":class: archival-plate" not in txt, f"Unexpected archival-plate in {rst_file}"

    smap = json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))
    for unit in smap["units"]:
        u_dir = DOC_BOOK / unit["path"]
        folios_csv = ", ".join(unit["folios"])
        for track in ("index.rst", "la.rst", "summary.rst", "notes.rst"):
            t_txt = (u_dir / track).read_text(encoding="utf-8")
            assert f":folios: {folios_csv}" in t_txt
            assert ":tracks:" in t_txt

        notes_txt = (u_dir / "notes.rst").read_text(encoding="utf-8")
        assert PROVENANCE_MARKER in notes_txt
        assert "**Archival Provenance:**" in notes_txt
        assert "resources/quinque_corporibus/folios" in notes_txt
        assert f"docsrc/{EDITION_SLUG}/{unit['path']}" in notes_txt
        assert f"``{unit['folios'][0]}``" in notes_txt
        assert f"``{unit['folios'][-1]}``" in notes_txt


def test_cold_rebuild_in_tmp_path_matches_committed_codex_byte_for_byte(tmp_path: Path) -> None:
    """Cold-assembling docsrc/quinque_corporibus/ into tmp_path matches committed files."""
    (tmp_path / "resources").symlink_to(REPO_ROOT / "resources", target_is_directory=True)
    (tmp_path / "docsrc").mkdir()

    res = assemble_edition(tmp_path, write=True)
    assert res["ok"] is True
    assert res["audit_ok"] is True
    assert res["diffs"] == []
    assert res["units_count"] == 15
    assert res["collections_count"] == 5
    assert res["plates_total"] == 179

    rebuilt_codex = tmp_path / "docsrc" / EDITION_SLUG
    rebuilt_files = sorted(
        p.relative_to(rebuilt_codex).as_posix() for p in rebuilt_codex.rglob("*") if p.is_file()
    )
    committed_files = sorted(
        p.relative_to(DOC_BOOK).as_posix() for p in DOC_BOOK.rglob("*") if p.is_file()
    )
    assert rebuilt_files == committed_files

    mismatches = [
        rel
        for rel in rebuilt_files
        if _sha256_file(rebuilt_codex / rel) != _sha256_file(DOC_BOOK / rel)
    ]
    assert mismatches == [], f"Byte-level mismatches on cold rebuild: {mismatches[:10]}"

    chk = assemble_edition(tmp_path, check=True)
    assert chk["ok"] is True
    assert chk["diffs"] == []
