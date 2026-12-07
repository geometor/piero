:order: 3
:layout: book
:type: summary
:title: Summary — Part III — Folios 13v–17v
:breadcrumb_title: Summary
:canonical_id: I.3 (Summary)
:original_id: I.3
:excerpt: Final square division (Case XXVII) and Piero’s radical arithmetic of the regular pentagon: circumdiameters, pentagonal chords, perpendiculars, and pentagonal area via extreme and mean ratio (Cases XXVIII–XXXVII).
:folio: 0032
:folios: 0032, 0033, 0034, 0035, 0036, 0037, 0038, 0039, 0040
:tracks: English: index | Latin: la | Summary: summary | Notes: notes

.. _quinque_corporibus-tractatus_1-pars_03-summary:

===================================
Summary — Part III — Folios 13v–17v
===================================

.. rubric:: Case XXVII & Regular Pentagons over Q(sqrt(5)) — Cases XXVIII–XXXVII (ff. 13v–17v)

Overview
--------

Part III of the First Treatise (*Cod. Urb. lat. 632*, ff. 13v–17v; scans ``0032``–``0040``) closes the quadrilateral problems with **Case XXVII** and then inaugurates Piero's landmark treatise **On the Pentagon** (*De Pentagono.*, **Cases XXVIII–XXXVII**)—the algebraic heart of *Tractatus Primus* and the direct computational foundation for the regular dodecahedron and icosahedron in Treatises II and III. Across ten tightly linked propositions, Piero translates Euclid's geometric golden-ratio theorems over :math:`\mathbb{Q}(\sqrt{5}) = \mathbb{Q}(\phi)` into exact nested-radical (*biquadratic*) arithmetic.

Core Geometric Methods & Exact Radical Results over Q(sqrt(5))
--------------------------------------------------------------

- **Final Square Division (Case XXVII, f. 13v)**: A segment :math:`EF = 6` from :math:`E` (:math:`AE = 1`, :math:`EB = 5`) cuts side :math:`BD` at :math:`BF = \sqrt{11}`, giving right triangle :math:`EBF` with altitude :math:`\sqrt{7\frac{23}{36}}` upon hypotenuse :math:`6` and area :math:`\sqrt{68\frac{3}{4}} = \frac{5\sqrt{11}}{2}`.
- **Canonical Reference Pentagon (:math:`d = 4`) & Golden Conjugate Pairing**: Piero grounds his entire proportional scaling in the master reference pentagon inscribed in a circle of diameter :math:`d = 4` (:math:`d^2 = 16`), where the squares of the side :math:`s` and diagonal chord :math:`c` are exact algebraic conjugates in :math:`\mathbb{Q}(\sqrt{5})`:

  .. math::

     s^2 = 10 - \sqrt{20}, \qquad c^2 = 10 + \sqrt{20}, \qquad s^2 + c^2 = 20, \qquad s^2 + c^2 - d^2 = 4, \qquad s^2 + c^2 + d^2 = 36.

  Because the irrational conjugates :math:`-\sqrt{20}` and :math:`+\sqrt{20}` cancel cleanly in :math:`s^2 + c^2 = 20`, Piero can invert linear combinations of :math:`s^2`, :math:`c^2`, and :math:`d^2` by simple ratio scaling:

  - **Case XXVIII (ff. 13v–14r)**: Given :math:`s = 4`, rationalizing :math:`\frac{16^2}{10 - \sqrt{20}}` yields circumdiameter :math:`d = \sqrt{32 + \sqrt{204\frac{4}{5}}}`.
  - **Case XXIX (ff. 14r–14v)**: Given :math:`d = 12`, solving for the decagon side :math:`\sqrt{45} - 3` via :ref:`Euclid XIII.9 <euclid:xiii.9>` and applying :ref:`Euclid XIII.10 <euclid:xiii.10>` (:math:`s^2 = 6^2 + (\sqrt{45} - 3)^2`) gives :math:`s = \sqrt{90 - \sqrt{1620}}`.
  - **Cases XXX–XXXI (ff. 14v–15r)**: Extreme-and-mean-ratio reciprocity between side and chord (:ref:`Euclid XIII.8 <euclid:xiii.8>`): chord :math:`12` gives side :math:`\sqrt{180} - 6 = 12/\phi` (the very constant that later recurs as the edge of Piero's icosahedron inscribed in a cube of edge 12 in Treatise III, Case IV); conversely, side :math:`4` gives chord :math:`\sqrt{20} + 2 = 4\phi`.
  - **Cases XXXII–XXXIV (ff. 15v–16v)**: Scaling from the :math:`d = 4` reference pentagon:

    - :math:`s^2 + c^2 = 21` yields :math:`d = \sqrt{16\frac{4}{5}}`, :math:`s = \sqrt{10\frac{1}{2} - \sqrt{22\frac{1}{20}}}`, :math:`c = \sqrt{10\frac{1}{2} + \sqrt{22\frac{1}{20}}}` (Case XXXII).
    - :math:`s^2 + c^2 - d^2 = 20` yields :math:`d = \sqrt{80}`, :math:`s = \sqrt{50 - \sqrt{500}}`, :math:`c = \sqrt{50 + \sqrt{500}}` (Case XXXIII).
    - :math:`s^2 + c^2 + d^2 = 40` yields :math:`d = \sqrt{17\frac{7}{9}}`, :math:`s = \sqrt{11\frac{1}{9} - \sqrt{24\frac{56}{81}}}`, :math:`c = \sqrt{11\frac{1}{9} + \sqrt{24\frac{56}{81}}}` (Case XXXIV).

- **Pentagonal Altitudes & Hypsicles's Area Identity (Cases XXXV–XXXVII, ff. 16v–17v)**: For side :math:`4`, Piero computes the full vertex-to-opposite-side altitude :math:`AF = \sqrt{20 + \sqrt{320}}` (Case XXXV) and the vertex-to-chord perpendicular :math:`AF = \sqrt{10 - \sqrt{20}}` (Case XXXVI) via :ref:`Euclid I.47 <euclid:i.47>`. In **Case XXXVII**, he synthesizes :ref:`Euclid XIII.9 <euclid:xiii.9>`, :ref:`Euclid XIII.10 <euclid:xiii.10>`, :ref:`Euclid XIII.8 <euclid:xiii.8>`, and Campanus Book XIV, proposition 9 (Hypsicles) to simplify the pentagon area formula from :math:`\left(\frac{3}{4}d\right)\left(\frac{5}{6}c\right)` to :math:`\frac{5}{8}d \cdot c`, computing the area for :math:`d = 12` (completed on f. 18r at the opening of Part IV).

Euclidean Foundations & 1509 Pacioli Correspondence
---------------------------------------------------

Piero cites Campanus's Latin *Elements* explicitly on ff. 14r and 17r–17v—referencing :ref:`Euclid I.47 <euclid:i.47>`, :ref:`Euclid XIII.9 <euclid:xiii.9>` (Campanus XIII.8), :ref:`Euclid XIII.10 <euclid:xiii.10>` (Campanus XIII.9), :ref:`Euclid XIII.8 <euclid:xiii.8>` (Campanus XIII.10), and Hypsicles's Book XIV, prop. 9. Luca Pacioli reproduced Piero's entire ten-case pentagon block directly in *De Divina Proportione*, Part III (Venice, 1509, scans ``0093``–``0096``), carrying over even Piero's vernacular Italian radical inscriptions inside the diagrams and the :math:`5042\frac{1}{2}` arithmetic slip in Case XXXVII.
