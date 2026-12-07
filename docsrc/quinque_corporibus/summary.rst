:layout: book
:type: summary
:title: Summary — On the Five Regular Bodies
:canonical_id: Libellus (Summary)
:breadcrumb_title: Summary
:folio: 0001
:folios: 0001
:tracks: English: index | Latin: title-la | Summary: summary

.. _quinque_corporibus-summary:

====================================
Summary — On the Five Regular Bodies
====================================

.. rubric:: Structural Synopsis & Witness Concordance (Cod. Urb. lat. 632 · Mancini 1915 · Pacioli 1509)

.. picture:: 0001.g1.png
   :alt: Vatican Cod. Urb. lat. 632 crimson morocco leather front binding
   :caption: Biblioteca Apostolica Vaticana, Cod. Urb. lat. 632 (scan 0001) — Gilt triple-fillet crimson morocco binding housing Piero della Francesca's presentation manuscript of the Libellus de Quinque Corporibus Regularibus.

Composed in the final decade of :person:`Piero della Francesca's <piero-della-francesca>` life (c. 1482–1492) and dedicated to Guidobaldo da Montefeltro, Duke of Urbino, the *Libellus de quinque corporibus regularibus* transforms the classical synthetic stereometry of Euclid's *Elements* (Books XII–XV) into an exact, constructive arithmetic of nested radicals, binomials, apotomes, and cossist quadratic equations.

Structure of the Codex
----------------------

The Vatican presentation codex ``Cod. Urb. lat. 632`` comprises **154 archival scans** (135 body folios ``ff. 1r–68r`` plus 19 binding, flyleaf, blank, and archive-target folios) and **179 cropped full-color plates** (gold-leaf *bianchi girari* illuminated initials, crimson morocco binding, and Piero's autograph red-and-brown-ink geometric diagrams). The work unfolds across five canonical manuscript divisions compiled into 15 synchronized reading units:

.. list-table::
   :header-rows: 1
   :widths: 18 14 14 14 40

   * - Division
     - ``Urb. lat. 632``
     - Mancini (1915)
     - Venice (1509)
     - Mathematical Scope
   * - :doc:`Preface <epistola/index>` (*Prohemium*)
     - ``ff. 1r–1v``
     - ``pp. 488–489``
     - *(omitted)*
     - Dedication to Guidobaldo da Montefeltro placing the *Libellus* beside *De prospectiva pingendi* and declaring its program of translating Euclidean solid geometry to arithmetic.
   * - :doc:`First Treatise <tractatus_1/index>` (*56 Cases*)
     - ``ff. 2r–23v``
     - ``pp. 490–516``
     - ``0085–0100``
     - Plane polygonal bases: triangles, squares, **regular pentagon chords and diagonals over** :math:`\mathbb{Q}(\sqrt{5})`, hexagons, octagons, and inscribed circle segments.
   * - :doc:`Second Treatise <tractatus_2/index>` (*37 Cases*)
     - ``ff. 24r–37v``
     - ``pp. 517–537``
     - ``0101–0111``
     - Exact radical edges, axes, surface areas, circumspheres, and volumes of all **five regular Platonic solids** inscribed in a sphere (reference diameter :math:`12`).
   * - :doc:`Third Treatise <tractatus_3/index>` (*29 Cases*)
     - ``ff. 38r–49r``
     - ``pp. 538–557``
     - ``0111–0121``
     - Mutual inscriptions among the five regular solids—featuring **Case IV**, Piero's original inscription of a regular **icosahedron of edge** :math:`\sqrt{180}-6 = 12/\phi` **in a cube of side** :math:`12`—followed by spherical surfaces, cones, and equisurface/equivolume transmutations.
   * - :doc:`Fourth Treatise <tractatus_4/index>` (*18 Cases*)
     - ``ff. 49v–68r``
     - ``pp. 558–580``
     - ``0121–0136``
     - The **72-faced mazzocchio sphere**, **five truncated Archimedean solids**, irregular triangle divisions and centroid, exact **bicylinder cross-vault volume** :math:`\tfrac{2}{3}d^3` and concave groin-vault surface, inscribed spheres in pyramids, the **cylindrically bored sphere**, wine-barrel frusta, and hydrostatic displacement.

Archival Witness Fidelity & Blocked-Folio Transparency
------------------------------------------------------

All 154 Vatican scans have been visually catalogued with per-folio ``.json`` manifests and paleographic ``.notes.rst`` dossiers, and all 179 full-color manuscript diagrams and gold-leaf illuminations are preserved without monochrome inversion (``invert_png: false``). Ninety-nine body folios carry complete diplomatic Latin transcriptions and direct-voice English translations; thirty-six body folios remain transparently flagged ``transcription_blocked: true`` in ``resources/quinque_corporibus/``, linking readers directly to the Biblioteca Apostolica Vaticana DigiVatLib viewer, the raw GitHub scan PNG, and the local paleographic notes while still presenting every cropped diagram and illumination from those leaves.
