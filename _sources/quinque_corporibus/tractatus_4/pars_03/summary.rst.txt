:order: 3
:layout: book
:type: summary
:title: Summary — Part III — Folios 61r–64v
:breadcrumb_title: Summary
:canonical_id: IV.3 (Summary)
:original_id: IV.3
:excerpt: Concave groin-vault surface area (Case XI), 13-14-15 triangular pyramid circumscribing a sphere (Case XII), obliquely sectioned square pyramid and cone (first Case XIV), and maximal sphere in a triangular pyramid (second Case XIV).
:folio: 0127
:folios: 0127, 0128, 0129, 0130, 0131, 0132, 0133, 0134
:tracks: English: index | Latin: la | Summary: summary | Notes: notes

.. _quinque_corporibus-tractatus_4-pars_03-summary:

===================================
Summary — Part III — Folios 61r–64v
===================================

.. rubric:: Groin Vault Surface, Inscribed Spheres in Pyramids & Oblique Sections — Cases XI–XIV (ff. 61r–64v)

Overview
--------

Part III of the Fourth Treatise (*Cod. Urb. lat. 632*, ff. 61r–64v; scans ``0127``–``0134``) is fully transcribed across all eight folios without a single blocked leaf and encompasses four major solid-geometry problems: the concave surface area of a Renaissance groin cross-vault (Case XI), an irregular 13–14–15 triangular pyramid circumscribing a given sphere (Case XII), two independent volume derivations for an obliquely sectioned square pyramid extended to a right circular cone (first Case XIIII), and the dual problem of finding the maximal inscribed sphere and unequal slant edges of a 13–14–15 triangular pyramid of height 16 (duplicate Case XIIII).

Core Geometric Methods & Exact Results
--------------------------------------

- **Case XI — Concave Surface Area of a Groin Cross-Vault (ff. 61r–61v)**: Completing Case X's final line on f. 61r (:math:`42\frac{2}{3}` cubic braccia), Piero turns directly to architectural vaulting: a groin cross-vault (*testudo seu volta per modum crucis*, diagram ``0127.g1.png``) spanning an :math:`8 \times 8` braccia square bay with semicircular arches of height :math:`4`. Treating the vault as the union of two intersecting half-cylinders whose total full-cylinder lateral area is :math:`\frac{22}{7} \cdot 8 \cdot 8 = 201\frac{1}{7}` minus four curved triangular groin spandrels (*4 scachetti*), Piero applies the half-bicylinder volume theorem from Case X and Archimedes' *On the Sphere and Cylinder* Book I Prop. 33 (34): the half-bicylinder volume is double the inscribed square pyramid (:math:`2 \times \frac{1}{3} \cdot 64 \cdot 4 = 170\frac{2}{3}`), whence the spandrel surface area is :math:`\frac{3 \times 170\frac{2}{3}}{4} = 128`, leaving exact concave vault surface area:

  .. math::

     S_{\text{vault}} = 201\frac{1}{7} - 128 = 73\frac{1}{7}\ \text{square braccia.}

- **Case XII — Irregular 13–14–15 Triangular Pyramid Circumscribing a Sphere of Diameter 6 (ff. 61v–62v)**: Over the scalene 13–14–15 base :math:`BCD` (inradius :math:`r = 4` centered at incenter :math:`E`, diagram ``0129.g1.png``), Piero places a sphere of diameter :math:`6` resting at :math:`E` and tangent to all four faces. Constructing the vertical normal section (semicircle :math:`EKI` of radius :math:`3`, base :math:`HE = 4`, hypotenuse :math:`HO = 5` by :ref:`Euclid I.47 <euclid:i.47>`, diagram ``0129.g2.png``), he computes the tangent triangle :math:`HEK` and scales altitude :math:`KM = \sqrt{14\frac{466}{625}}` over :math:`HM = \sqrt{1\frac{159}{625}}` to obtain exact pyramid height :math:`AE^2 = 188\frac{4}{49}` and all three unequal slant edges:

  .. math::

     AB = \sqrt{240\frac{4}{49}}, \qquad AC = \sqrt{268\frac{4}{49}}, \qquad AD = \sqrt{253\frac{4}{49}}.

- **Case XIIII (first; numeral XIII skipped) — Obliquely Sectioned Square Pyramid & Cone (ff. 62v–64r)**: A square pyramid :math:`ABCDE` of base :math:`6 \times 6` and height :math:`AF = 12` (total volume :math:`144`) is sliced obliquely by plane :math:`GHCD` passing 4 braccia above base edge :math:`BE` down to opposite edge :math:`CD`. Piero solves this twice:

  1. *Orthographic Decomposition* (ff. 63r–63v, diagrams ``0131.g1.png``, ``0131.g2.png``): Partitioning base :math:`BCDE` into two :math:`1 \times 1` corner pyramids (:math:`2\frac{2}{3}`), one :math:`1 \times 4` wedge (:math:`8`), two :math:`1 \times 5` side pyramids (:math:`13\frac{1}{3}`), and one :math:`4 \times 5` central prism-wedge (:math:`40`) sums exactly to lower volume :math:`64` and upper volume :math:`80`.
  2. *General Oblique-Altitude Method for Pyramids and Cones* (ff. 63v–64r, diagram ``0132.g1.png``): Computing altitude :math:`LV = \sqrt{9\frac{31}{41}}` onto oblique line :math:`GC = \sqrt{41}` and scaling by :math:`AT = 9\frac{3}{5}` gives perpendicular height :math:`TX^2 = 56\frac{8}{41}` onto section :math:`GHCD` (area :math:`\sqrt{1025}`), confirming upper volume :math:`\sqrt{6400} = 80`. Replacing the trapezoid by an elliptical section (:math:`\sqrt{632\frac{153}{196}}`) immediately solves the obliquely cut right circular cone (upper :math:`62\frac{6}{7}`, lower :math:`50\frac{2}{7}`, total :math:`113\frac{1}{7}`), justified by equal-base parallel-plane equivalence citing :ref:`Euclid I.37 <euclid:i.37>` and :ref:`Euclid XI.19 <euclid:xi.19>` (compare Heiberg :ref:`Euclid XI.31 <euclid:xi.31>` and :ref:`Euclid XII.5 <euclid:xii.5>`).

- **Case XIIII (duplicate marginal numeral) — Maximal Sphere Inscribed in a 13–14–15 Triangular Pyramid of Height 16 (ff. 64r–64v, concluded on f. 65r)**: Solving the inverse of Case XII, Piero takes a triangular pyramid on the 13–14–15 base with given vertical altitude :math:`AF = 16` above base incenter :math:`F` (diagrams ``0134.g1.png``, ``0134.g2.png``). Using the vertical isosceles section :math:`MKL` (base :math:`8`, height :math:`16`) and applying Campanus's :ref:`Euclid III.17 <euclid:iii.17>` (Heiberg :ref:`Euclid III.18 <euclid:iii.18>`, radius perpendicular to tangent) to similar right triangles :math:`PRL` and :math:`RNQ`, he derives exact inscribed sphere radius :math:`QN = \sqrt{17} - 1` and diameter :math:`\sqrt{68} - 2`, then sets up the Pythagorean slant edges completed at the opening of Part IV (:math:`AB = \sqrt{308}`, :math:`AC = \sqrt{336}`, :math:`AD = \sqrt{321}`).

Connection to Irregular Tetrahedron Stereometry
-----------------------------------------------

Together, Case XII and duplicate Case XIIII form a matched pair of irregular triangular pyramids whose complete six-edge geometry (three unequal base edges :math:`13, 14, 15` and three distinct slant edges) is determined from an inscribed sphere and vertical apex projection—complementing Piero's general six-edge irregular tetrahedron volume calculation (which anticipates the Cayley–Menger determinant formula) within the broader irregular-pyramid tradition of the *Libellus* and *Trattato d'abaco*.
