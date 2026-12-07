:layout: book
:type: summary
:order: 3
:title: Summary — Second Treatise
:canonical_id: Tractatus II (Summary)
:breadcrumb_title: Summary
:tracks: English: index | Summary: summary

.. _quinque_corporibus-tractatus_2-summary:

=========================
Summary — Second Treatise
=========================

.. rubric:: Arithmetizing Euclid Book XIII — The Five Regular Solids in a Sphere (Cod. Urb. lat. 632, ff. 24r–37v)

The **Second Treatise** (*Tractatus Secundus*, ff. 24r–37v, scans ``0053``–``0080``, 37 numbered
cases plus an opening sphere-section lemma and a closing comparative epilogue) marks the passage
from plane polygon mensuration (*Tractatus Primus*) into three-dimensional Euclidean stereometry.
Whereas Euclid's *Elements* Book XIII constructs the five regular polyhedra synthetically inside a
given sphere (:ref:`Euclid XIII.13 <euclid:xiii.13>` through :ref:`Euclid XIII.18 <euclid:xiii.18>`),
Piero della Francesca systematically arithmetizes every solid over exact quadratic, biquadratic,
and sixth-root radical towers.

Architecture of the Treatise
----------------------------

Piero organizes the Second Treatise into three continuous manuscript parts across 28 Vatican folios
(17 transcribed in full, 11 deferred as ``transcription_blocked: true``, accompanied by 47
full-color parchment diagrams and illuminated initials):

- **Part I (ff. 24r–28v, Cases I–XIII)**: Opens with the illuminated initial ``C`` (*Corpora tres
  habent dimensiones*) and a sphere-section chord lemma (*De lineis intersecantibus corpora*,
  invoking :ref:`Euclid I.47 <euclid:i.47>` and the semicircle right angle of
  :ref:`Euclid III.31 <euclid:iii.31>`). Develops the complete mensuration of the regular
  tetrahedron (*quadribasis*, :ref:`Euclid XIII.13 <euclid:xiii.13>`), extends to general six-edge
  scalene triangular pyramids (Cases VIII–XI, solving the altitude of the
  :math:`(20, 18, 16, 15, 14, 13)` tetrahedron exactly in rational fractions), and computes parallel
  plane slices removing prescribed fractions of the axis (Cases XII–XIII).
- **Part II (ff. 29r–32r, Cases XIIII–XXVII)**: Closes the pyramid section with an inverse
  volume-slicing cube-root problem (Case XIIII), then treats the **cube** (:ref:`Euclid XIII.15 <euclid:xiii.15>`,
  Cases XV–XX), the **regular octahedron** (:ref:`Euclid XIII.14 <euclid:xiii.14>`, Cases XXI–XXVI,
  including an elementary six-pyramid cube dissection illustrating the one-third volume law of
  :ref:`Euclid XII.10 <euclid:xii.10>` and :ref:`Euclid XII.7 <euclid:xii.7>`), and opens the
  **regular dodecahedron** (:ref:`Euclid XIII.17 <euclid:xiii.17>`, Case XXVII) via cossic quadratic
  algebra (*res* and *census*).
- **Part III (ff. 32v–37v, Cases XXVIII–XXXVII & Epilogue)**: Completes the **regular dodecahedron**
  (Cases XXVIII–XXX, combining Ptolemy's chord relation with :ref:`Euclid Book XIV <euclid:voliii.appendix.book_xiv>`
  to compute surface area and exact four-term volume), develops the **regular icosahedron**
  (:ref:`Euclid XIII.16 <euclid:xiii.16>`, Cases XXXI–XXXVII, climaxing in a 30-digit exact
  rationalization of a binomial divisor for the edge of a volume-400 icosahedron), and concludes on
  f. 37v with Piero's iconic master semicircle diagram comparing all five regular solids inside a
  single sphere of diameter :math:`12` (:ref:`Euclid XIII.18 <euclid:xiii.18>`).

Master Radical Table in a Sphere of Diameter Twelve
---------------------------------------------------

On the concluding folio (f. 37v, ``0080.g1.png``), Piero unifies all five solids inside one sphere
of diameter :math:`d = 12` (:math:`d^2 = 144`), matching :ref:`Euclid XIII.18 <euclid:xiii.18>`:

.. list-table:: Exact Edges of the Five Regular Solids in a Sphere of Diameter 12
   :header-rows: 1

   * - Regular Solid
     - Euclidean Source
     - Ratio :math:`a^2 / d^2`
     - Piero's Exact Edge (:math:`d = 12`)
   * - Tetrahedron (*quadribasis*)
     - :ref:`Euclid XIII.13 <euclid:xiii.13>`
     - :math:`\frac{2}{3}`
     - :math:`\sqrt{96}`
   * - Octahedron (*ottobasis*)
     - :ref:`Euclid XIII.14 <euclid:xiii.14>`
     - :math:`\frac{1}{2}`
     - :math:`\sqrt{72}`
   * - Cube (*cubus*)
     - :ref:`Euclid XIII.15 <euclid:xiii.15>`
     - :math:`\frac{1}{3}`
     - :math:`\sqrt{48}`
   * - Icosahedron (*20 bases*)
     - :ref:`Euclid XIII.16 <euclid:xiii.16>`
     - :math:`\frac{5 - \sqrt{5}}{10}`
     - :math:`\sqrt{72 - \sqrt{1036\frac{4}{5}}}`
   * - Dodecahedron (*12 bases*)
     - :ref:`Euclid XIII.17 <euclid:xiii.17>`
     - :math:`\frac{3 - \sqrt{5}}{6}`
     - :math:`\sqrt{72 - \sqrt{2880}}`

Methodological Innovations
--------------------------

Three computational methods unify Piero's treatment across all 37 cases:

1. **Exact Radical Scaling (Rule of Three in Powers)**: Instead of decimal approximations, Piero
   scales linear quantities, surfaces, and volumes by raising integers to the second, third, fourth,
   or sixth power (*radix*, *radix cuba*, *radix radicis*, *radix radicis cube*), preserving exact
   symbolic identities throughout.
2. **Cossic Algebra Integrated with Euclidean Ratios**: For the octahedron of given surface area
   (Case XXV) and the golden-ratio solids (Cases XXVII, XXVIII, XXVIIII), Piero introduces the
   abacus unknown (*res* :math:`x`, *census* :math:`x^2`, *census census* :math:`x^4`) directly
   inside Latin Euclidean proofs to invert area and extreme-and-mean-ratio relations
   (:ref:`Euclid VI.30 <euclid:vi.30>`).
3. **Pythagorean Orthogonal Projection in Three Dimensions**: In Cases VIIII–XI and XXX/XXXVI, Piero
   reduces spatial distances, apothems, and scalene pyramid altitudes to chains of plane right
   triangles (:ref:`Euclid I.47 <euclid:i.47>`), foreshadowing descriptive geometry and the
   six-edge irregular tetrahedron volume problem revisited in Treatise IV.
