=========
changelog
=========

0.2.0 (2026-12-07)
------------------

- **Complete Vatican ``Cod. Urb. lat. 632`` Archival Corpus & Deterministic Assembly (``geometor.piero.assemble``)**: Ingested all 154 full-color Vatican manuscript scans of Piero della Francesca's *Libellus de Quinque Corporibus Regularibus* (c. 1482–1492, ``f. 1r–68v`` + Urbino crimson morocco binding), vision-transcribed 99/135 body folios (honestly flagging 36 recitation-blocked folios with DigiVatLib + GitHub witness notices), cropped all 179 full-color parchment diagrams and gold-leaf *bianchi girari* illuminations without inversion (``invert_png: false``), and deterministically assembled all 15 canonical units across ``epistola`` and ``tractatus_1``–``tractatus_4`` (71 synchronized RST track files, 265 verified Euclid InterSphinx links, universal ``summary.rst``, compact ``provenance-colophon`` notes, and ``.. collection::`` navigation) directly from ``resources/quinque_corporibus/``.
- Enforced primary-source Vatican Latin/English title parity (zero editorial glosses), retired the manual ``Four Treatises`` table in favor of ``.. collection::`` cards (with gold-leaf illuminated initial **M** ``0009.g1.png`` hero card), cleaned ``docsrc/sources/`` (zero ``_stats.rst.inc``), and added full deterministic assembly and title-parity tests (``tests/test_assemble.py``, ``tests/test_title_parity.py``).

0.1.0 (2026-11-15)
------------------

- Initialize ``geometor.piero`` (codex archetype): Folio-verified Digital Scriptorium codex of Libellus de Quinque Corporibus Regularibus by Piero della Francesca.
