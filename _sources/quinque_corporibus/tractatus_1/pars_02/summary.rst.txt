:order: 2
:layout: book
:type: summary
:title: Summary — Part II — Folios 9r–13r
:breadcrumb_title: Summary
:canonical_id: I.2 (Summary)
:original_id: I.2
:excerpt: Square diagonals, cossist quadratic relations between sides and areas, inscribed rectangles, and oblique area-dividing secants through specified boundary points (Cases XXIV–XXVI).
:folio: 0023
:folios: 0023, 0024, 0025, 0026, 0027, 0028, 0029, 0030, 0031
:tracks: English: index | Latin: la | Summary: summary | Notes: notes

.. _quinque_corporibus-tractatus_1-pars_02-summary:

=================================
Summary — Part II — Folios 9r–13r
=================================

.. rubric:: Quadrilaterals & Squares — Cases XXIV–XXVI (ff. 9r–13r)

Overview
--------

Part II of the First Treatise (*Cod. Urb. lat. 632*, ff. 9r–13r; scans ``0023``–``0031``) completes the final triangular cevian problem on f. 9r and opens Piero's dedicated section on squares and quadrilaterals (*De Superficiebus quadrilateris*) beneath the illuminated gold-leaf initial *S*. Moving from the Pythagorean diagonal of a square through an explicit sequence of Renaissance cossist (*Algebra*) equations linking side, perimeter, diagonal, and area, Piero culminates in geometric area-division problems across a square of side 6—the first leaves in the codex to carry rubricated marginal Roman case numerals (**Cases XXIV–XXVI**).

Core Geometric Methods & Algebraic Results
------------------------------------------

- **Square Diagonal & Pythagorean Reciprocity (ff. 9r–9v)**: Applying :ref:`Euclid I.47 <euclid:i.47>`, Piero demonstrates that the square of the diagonal equals twice the square of the side (:math:`d^2 = 2s^2`): side :math:`6` yields diagonal :math:`\sqrt{72}`, and conversely diagonal :math:`8` yields side :math:`\sqrt{32}`.
- **Cossist Algebra on Square Invariants (ff. 9v–11v)**: Identifying the square area as *census* (:math:`x^2`) and the side as *res* (:math:`x`), Piero solves six graded equations—linear-quadratic, completing-the-square, irrational binomial, biquadratic, and pure sextic (*census cubicus*):

  .. math::

     \begin{aligned}
     x^2 &= 8x &&\implies x = 8,\; A = 64, \\
     x^2 &= 4x + 60 &&\implies x = 10,\; A = 100, \\
     x^2 + 3 &= 4x &&\implies x = 3,\; A = 9, \\
     \frac{2}{9}x^2 &= 4x &&\implies x = 18,\; A = 324, \\
     (x + 6)^2 &= 2x^2 &&\implies x = 6 + \sqrt{72},\; d = 12 + \sqrt{72}, \\
     x \cdot x\sqrt{2} &= \sqrt{32} &&\implies x = 2,\; d = \sqrt{8}, \\
     x^2 \cdot x\sqrt{2} &= 500 &&\implies 2x^6 = 250000 \implies x^2 = \sqrt[3]{125000} = 50 \implies x = \sqrt{50},\; d = 10.
     \end{aligned}

- **Area-Dividing Secants & Diagonal Intersections (ff. 11v–13r, Cases XXIV–XXVI)**: Beginning on f. 11v beneath a blue-and-gold initial *C*, Piero investigates subdivisions of square :math:`ABCD` of side :math:`6` (area :math:`36`):
  - **Bisection through the center (ff. 11v–12r)**: A secant :math:`EF` from :math:`E` (:math:`AE = 1`) through the diagonal intersection :math:`K` bisects the square into two congruent trapezoids of area :math:`18`, with :math:`FD = 1`, :math:`FC = 5`, and :math:`EF = \sqrt{6^2 + 4^2} = \sqrt{52}`.
  - **Case XXIV (ff. 12r–12v)**: Cutting off :math:`\frac{1}{3}` of the square (area :math:`12`) from :math:`E` (:math:`AE = 1`) by drawing auxiliary strip :math:`AL = 2` and parallel :math:`LF \parallel EM`, yielding :math:`CF = 3` and :math:`EF = \sqrt{40}`.
  - **Case XXV (ff. 12v–13r)**: Cutting off :math:`\frac{1}{3}` of the square by a line :math:`EF` parallel to diagonal :math:`AD`, yielding right isosceles triangle :math:`EBF` with altitude :math:`\sqrt{12}`, hypotenuse :math:`EF = \sqrt{48}`, and legs :math:`EB = BF = \sqrt{24}`.
  - **Case XXVI (f. 13r)**: Finding all four segments formed where the one-third secant :math:`EF` of Case XXIV intersects diagonal :math:`BC` at :math:`K`. Invoking :ref:`Euclid VI.24 <euclid:vi.24>` on similar parallelograms about the diagonal to establish orthogonal coordinates :math:`\left(2\frac{1}{4}, 3\frac{3}{4}\right)`, Piero obtains:

    .. math::

       CK = \sqrt{10\frac{1}{8}}, \qquad
       BK = \sqrt{28\frac{1}{8}}, \qquad
       FK = \sqrt{5\frac{5}{8}}, \qquad
       EK = \sqrt{15\frac{5}{8}}.

Euclidean Foundations & 1509 Pacioli Correspondence
---------------------------------------------------

Piero anchors his square geometry directly in :ref:`Euclid I.47 <euclid:i.47>` (diagonal and secant hypotenuses), :ref:`Euclid I.26 <euclid:i.26>` (congruence of triangles about the center and auxiliary parallel), and :ref:`Euclid VI.24 <euclid:vi.24>` (parallelograms about a diagonal). This entire quadrilateral and cossist-algebra block reappears in Luca Pacioli's *De Divina Proportione*, Part III (Venice, 1509, scans ``0090``–``0093``), where Pacioli keeps Piero's exact numerical parameters (side 6, :math:`d = x + 6`, :math:`x^2 d = 500`, and the four diagonal-secant radicals of Case XXVI).
