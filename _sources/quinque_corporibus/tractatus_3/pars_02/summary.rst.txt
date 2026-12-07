:order: 2
:layout: book
:type: summary
:title: Summary — Part II — Folios 42r–44v
:breadcrumb_title: Summary
:canonical_id: III.2 (Summary)
:original_id: III.2
:excerpt: Icosahedron inscribed in octahedron and dodecahedron, dodecahedron inscribed in icosahedron, and the transition from regular polyhedra to the surface area of the sphere (Cases IX–XV).
:folio: 0089
:folios: 0089, 0090, 0091, 0092, 0093, 0094
:tracks: English: index | Latin: la | Summary: summary | Notes: notes

.. _quinque_corporibus-tractatus_3-pars_02-summary:

==================================
Summary — Part II — Folios 42r–44v
==================================

.. rubric:: Mutual Polyhedral Inscriptions & Opening of the Sphere — Cases IX–XV (ff. 42r–44v)

Part II of the Third Treatise (ff. 42r–44v, scans ``0089``–``0094``) is **100% transcribed and visually verified**, uniting the final six mutual inscriptions of the Platonic solids (Cases VIII–XIII) with the formal opening of Piero's treatise on the sphere (Cases XIV–XV) across nine full-color red-ink diagrams.

Dodecahedron & Icosahedron Inscriptions (Cases VIII–XIII)
---------------------------------------------------------

Piero organizes the remaining inscriptions around two reference outer solids carried over from Treatise II: a **regular dodecahedron of edge 4** (circumdiameter squared :math:`72 + \sqrt{2880}`, insphere diameter squared :math:`40 + \sqrt{1548\frac{4}{5}}`) and a **regular icosahedron in a sphere of diameter 12** (edge :math:`\sqrt{72 - \sqrt{1036\frac{4}{5}}}`, insphere diameter squared :math:`48 + \sqrt{1843\frac{1}{5}}`).

.. list-table::
   :header-rows: 1
   :widths: 10 26 24 40

   * - Case
     - Inscription
     - Method & Authorities
     - Exact Squared Edge Derived by Piero
   * - **VIII**
     - Tetrahedron in Dodecahedron (edge 4)
     - :ref:`Euclid XV.10 <euclid:voliii.appendix.book_xv>` + Case VII cube edge :math:`\sqrt{20}+2`
     - :math:`2(\sqrt{20}+2)^2 = 48 + \sqrt{1280}`
   * - **IX**
     - Octahedron in Dodecahedron (edge 4)
     - :ref:`Euclid XV.9 <euclid:voliii.appendix.book_xv>` midradius diameter :math:`6 + \sqrt{20}`; verified by :ref:`Euclid I.47 <euclid:i.47>`
     - :math:`\tfrac{1}{2}(6+\sqrt{20})^2 = 28 + \sqrt{720}`
   * - **X**
     - Icosahedron in Dodecahedron (edge 4)
     - Proportional scaling onto dodecahedron insphere :math:`40 + \sqrt{1548\frac{4}{5}}`
     - :math:`20 + \sqrt{387\frac{5184}{25920}} - \sqrt{80} - \sqrt{77\frac{228096}{518400}}`
   * - **XI**
     - Cube in Icosahedron (:math:`D = 12`)
     - Insphere :math:`D^2 - (2R_{\text{face}})^2 = 48 + \sqrt{1843\frac{1}{5}}`; cube :math:`a^2 = \tfrac{1}{3}d^2`
     - :math:`16 + \sqrt{204\frac{4}{5}}`
   * - **XII**
     - Tetrahedron in Icosahedron (:math:`D = 12`)
     - Case II + :ref:`Euclid XV.1 <euclid:voliii.appendix.book_xv>` (:math:`a_{\text{tet}}^2 = 2a_{\text{cube}}^2`)
     - :math:`32 + \sqrt{819\frac{1}{5}}`
   * - **XIII**
     - Dodecahedron in Icosahedron (:math:`D = 12`)
     - Conjugate rationalization of binomial divisor :math:`72 + \sqrt{2880}`
     - :math:`8 + \sqrt{460\frac{2654083}{3317760}} - \sqrt{320}` *(exact:* :math:`8 + \sqrt{460\frac{4}{5}} - \sqrt{320}` *)*

- **Dual Verification in Case IX (ff. 42r–42v)**: Piero proves twice that the octahedron inscribed in the dodecahedron has circumsphere diameter :math:`6 + \sqrt{20}`—first synthetically via :ref:`Euclid XV.9 <euclid:voliii.appendix.book_xv>` (summing the pentagon edge :math:`4` and diagonal :math:`\sqrt{20} + 2`), and second metrically via :ref:`Euclid I.47 <euclid:i.47>` by subtracting the squared half-edge :math:`AY^2 = 4` from the dodecahedron's squared circumradius :math:`AX^2 = 18 + \sqrt{180}` to obtain the squared midradius :math:`XY^2 = 14 + \sqrt{180}`, whose doubled length squares to :math:`56 + \sqrt{2880}`.
- **Algebraic Tour de Force in Cases X and XIII (ff. 43r, 44r)**: For the dual inscriptions between dodecahedron and icosahedron, Piero scales squared edges by the ratio of insphere-to-circumsphere diameters squared. In Case XIII, dividing by the binomial :math:`72 + \sqrt{2880}` requires multiplying numerator and denominator by the conjugate :math:`72 - \sqrt{2880}` (norm :math:`2304`, squared norm :math:`5308416`), demonstrating complete mastery of fifteenth-century radical arithmetic up to ten-digit integers.

Transition to the Sphere (Cases XIV–XV, f. 44v)
-----------------------------------------------

Closing the polyhedral sequence, Piero opens the spherical section by pairing two canonical definitions:

- **Kinematic definition** (:ref:`Euclid XI Def. 14 <euclid:xi.def.14>`): the surface swept by revolving a semicircle around its fixed diameter until it returns to its origin.
- **Metric locus definition** (Theodosius of Bithynia, *Sphaerica* I, Def. 1–3): a solid bounded by a single surface whose center is equidistant from every point on its circumference, with any line through the center terminating on the surface called the *axis*.

Fixing the Archimedean ratio :math:`\pi = 3\frac{1}{7}` for the remainder of the treatise, Piero computes the great circle of a reference sphere of axis :math:`7` as :math:`C = 22` (**Case XIV**) and establishes its surface area as :math:`154` by two equivalent routes (**Case XV**): directly as :math:`d \cdot C = 7 \times 22 = 154`, and via Archimedes (*On the Sphere and Cylinder* I.32/33) as four times the great-circle area :math:`4 \times \tfrac{11}{14} \cdot 49 = 4 \times 38\frac{1}{2} = 154`.
