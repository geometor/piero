:order: 4
:layout: book
:type: summary
:title: Summary — Part IV — Folios 18r–23v
:breadcrumb_title: Summary
:canonical_id: I.4 (Summary)
:original_id: I.4
:excerpt: Regular hexagon and octagon mensuration, Archimedes’s 22/7 circle area and circumference, intersecting chords, and circular segments cut by regular polygon sides (Cases XXXVIII–LVI).
:folio: 0041
:folios: 0041, 0042, 0043, 0044, 0045, 0046, 0047, 0048, 0049, 0050, 0051, 0052
:tracks: English: index | Latin: la | Summary: summary | Notes: notes

.. _quinque_corporibus-tractatus_1-pars_04-summary:

==================================
Summary — Part IV — Folios 18r–23v
==================================

.. rubric:: Regular Hexagons, Octagons & Circles — Cases XXXVIII–LVI (ff. 18r–23v)

Overview
--------

Part IV of the First Treatise (*Cod. Urb. lat. 632*, ff. 18r–23v; scans ``0041``–``0052``) completes Case XXXVII on the area of the regular pentagon and then surveys the remaining polygonal and circular plane figures (**Cases XXXVIII–LVI**): the regular hexagon (*De Figura Sexanguli vel Hexigoni.*), the regular octagon (*De Ottagono.*), the circle (*De Circulo et Circunferentia.*), intersecting chords, and exact circular segments cut off by the sides of inscribed regular octagons, hexagons, pentagons, squares, and equilateral triangles.

Core Geometric Methods & Radical Results
----------------------------------------

- **Regular Hexagons (Cases XXXVIII–XXXIX, ff. 18r–19r)**: Although Piero explicitly remarks that the hexagon does not form a face of the five Platonic solids (though it will reappear crucially in Treatise IV's truncated tetrahedron, octahedron, and icosahedron), he decomposes it into six equilateral triangles (:math:`s = 6 \implies A = \sqrt{8748}`) and gives an elegant second proof via the inscribed equilateral triangle :math:`ACE` (:math:`h = 9`, base :math:`\sqrt{108}`, doubling to :math:`\sqrt{81 \times 108} = \sqrt{8748}`). Inverting area :math:`100` in **Case XXXIX** leads to the pure quartic equation :math:`\frac{3}{16}x^4 = 277\frac{7}{9}`, yielding side :math:`s = \sqrt[4]{1481\frac{13}{27}}`.
- **Regular Octagons over Q(sqrt(2)) (Cases XL–XLIII, ff. 19r–20v)**: Starting from a circle of diameter :math:`d = 7` and its largest inscribed square :math:`BDFH` of side :math:`\sqrt{24\frac{1}{2}}` (:ref:`Euclid I.47 <euclid:i.47>`), Piero derives:

  - **Case XL**: Octagon side :math:`s = \sqrt{24\frac{1}{2} - \sqrt{300\frac{1}{8}}}`.
  - **Case XLI**: Octagon area :math:`A = d \cdot s_{\text{square}} = \sqrt{49 \times 24\frac{1}{2}} = \sqrt{1200\frac{1}{2}}`, first by summing the inscribed square :math:`24\frac{1}{2}` with the four outer triangles :math:`\sqrt{1200\frac{1}{2}} - 24\frac{1}{2}` and then by the general product identity :math:`A = d \cdot \sqrt{d^2/2}`.
  - **Case XLII**: Scaling from :math:`d = 7` to area :math:`100` yields circumdiameter :math:`d = \sqrt[4]{20000}`.
  - **Case XLIII**: Inverting from side :math:`4` via the reference ratio :math:`d^2 : s^2 = 4 : (2 - \sqrt{2})` (grounded in :ref:`Euclid III.22 <euclid:iii.22>` and :ref:`Euclid III.31 <euclid:iii.31>`) yields :math:`d = \sqrt{64 + \sqrt{2048}}`.

- **Archimedean Circle Mensuration & Intersecting Chords (Cases XLIV–LI, ff. 20v–22r)**: Opening with a candid acknowledgement that no exact quadrature of the circle has yet been established, Piero adopts Archimedes's :math:`\frac{22}{7}` bound (stating the bracket between :math:`3\frac{1}{8}` and :math:`3\frac{1}{7}`): for :math:`d = 7`, :math:`C = 22` (Case XLIV) and :math:`A = \frac{11}{14}d^2 = \frac{1}{2}d \cdot \frac{1}{2}C = 38\frac{1}{2}` (Cases XLV–XLVI); conversely, area :math:`28` gives :math:`C = \sqrt{4 \cdot 3\frac{1}{7} \cdot 28} = \sqrt{352}` (Case LI). In **Cases XLVII–L**, he applies :ref:`Euclid III.35 <euclid:iii.35>` (the intersecting-chords theorem) together with cossist quadratics to compute perpendicular chords (:math:`2 \cdot 8 = 4^2`, chord :math:`8`), diameter splits (:math:`5 \mp \sqrt{13}` for chord parts :math:`3` and :math:`4`), proportional diameter recovery (:math:`x \cdot 2x = 32 \implies d = 12`), and oblique chord splits (:math:`3\frac{1}{2}` and :math:`6` for chord :math:`9\frac{1}{2}` meeting diameter :math:`10` at :math:`3` and :math:`7`).
- **Circular Segments Cut by Regular Polygons (Cases LII–LVI, ff. 22r–23v)**: Synthesizing every polygon studied in *Tractatus Primus*, Piero computes the exact area of circular segments cutting off :math:`\frac{1}{8}`, :math:`\frac{1}{6}`, :math:`\frac{1}{5}`, :math:`\frac{1}{4}`, and :math:`\frac{1}{3}` of the circumference by subtracting :math:`\frac{1}{n}` of the inscribed regular :math:`n`-gon from :math:`\frac{1}{n}` of the circle area:

  .. math::

     \begin{aligned}
     \text{Case LII}\;\left(\tfrac{1}{8},\; d=7\right)&:\quad 4\frac{13}{16} - \sqrt{18\frac{97}{128}}, \\
     \text{Case LIII}\;\left(\tfrac{1}{6},\; d=7\right)&:\quad 6\frac{5}{12} - \sqrt{28\frac{35}{256}}, \\
     \text{Case LIV}\;\left(\tfrac{1}{5},\; d=12\right)&:\quad 22\frac{22}{35} - \sqrt{202\frac{1}{2} + \sqrt{8201\frac{1}{4}}}, \\
     \text{Case LV}\;\left(\tfrac{1}{4},\; d=7\right)&:\quad 3\frac{1}{2}, \\
     \text{Case LVI}\;\left(\tfrac{1}{3},\; d=7\right)&:\quad 12\frac{5}{6} - \sqrt{28\frac{35}{256}}\quad\text{(MS: }28\frac{59}{2304}\text{)}.
     \end{aligned}

Euclidean Foundations & 1509 Pacioli Correspondence
---------------------------------------------------

Part IV builds directly upon :ref:`Euclid I.47 <euclid:i.47>`, :ref:`Euclid III.22 <euclid:iii.22>`, :ref:`Euclid III.31 <euclid:iii.31>`, :ref:`Euclid III.35 <euclid:iii.35>`, and :ref:`Euclid IV.15 <euclid:iv.15>` (hexagon side equal to radius), alongside Archimedes's *Measurement of a Circle*. Luca Pacioli translated all nineteen cases (XXXVIII–LVI) into Italian at the close of the first book of Part III of *De Divina Proportione* (Venice, 1509, scans ``0096``–``0100``), preserving Piero's exact numerical examples and circular-segment sequence.
