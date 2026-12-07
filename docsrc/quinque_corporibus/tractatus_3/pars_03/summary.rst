:order: 3
:layout: book
:type: summary
:title: Summary — Part III — Folios 45r–49r
:breadcrumb_title: Summary
:canonical_id: III.3 (Summary)
:original_id: III.3
:excerpt: Sphere volume and cube-sphere equisurface and equivolume transmutations, spherical segments and frusta, inscribed cones and cylinders, and the closing synthesis of the Third Treatise (Cases XVI–XXIX).
:folio: 0095
:folios: 0095, 0096, 0097, 0098, 0099, 0100, 0101, 0102, 0103
:tracks: English: index | Latin: la | Summary: summary | Notes: notes

.. _quinque_corporibus-tractatus_3-pars_03-summary:

===================================
Summary — Part III — Folios 45r–49r
===================================

.. rubric:: Spherical Caps, Cones & Solid Transmutations — Cases XVI–XXIX (ff. 45r–49r)

Part III of the Third Treatise (ff. 45r–49r, scans ``0095``–``0103``, Cases XVI–XXIX) completes Piero's study of curved solids with **19 full-color diagrams**, moving from sphere volume and solid transmutations (Cases XVI–XXII) to the exact Archimedean measurement of spherical caps and parallel-plane spherical zones (Cases XXIII–XXIX).

Sphere Volume & Solid Transmutations (Cases XVI–XXII)
-----------------------------------------------------

- **Volume & Equisurface Conversions (Cases XVI–XVIII, f. 45r, blocked ``0095``)**: Preserving all five marginal diagrams (``0095.g1.png``–``0095.g5.png``), f. 45r derives the sphere's volume (*quadratura*) for axis :math:`7` as :math:`\tfrac{11}{21} \cdot 7^3 = 179\frac{2}{3}` via Archimedes (*On the Sphere and Cylinder* II.1), converts a sphere of axis :math:`7` (surface :math:`154`) to an equal-surface cube of edge :math:`\sqrt{25\frac{2}{3}}`, converts a cube of edge :math:`4` (surface :math:`96`) to an equal-surface sphere of axis :math:`\sqrt{30\frac{6}{11}}`, and opens Case XIX.
- **Equivolume Sphere–Cube Transmutations (Cases XIX–XX, f. 45v)**: Using the Archimedean chain of ratios—sphere :math:`= \tfrac{2}{3}` circumscribing cylinder, cylinder :math:`= \tfrac{11}{14}` circumscribing cube, hence sphere :math:`= \tfrac{11}{21}` cube—Piero expresses equivolume conversions through exact cube roots (*radix cuba*), grounded in the triplicate scaling of similar solids (:ref:`Euclid XII.18 <euclid:xii.18>`):
  - Sphere of axis :math:`7` (volume :math:`179\frac{2}{3}`) :math:`\to` cube of edge :math:`\sqrt[3]{179\frac{2}{3}}`.
  - Cube of volume :math:`64` (edge :math:`4`) :math:`\to` sphere of axis :math:`\sqrt[3]{64 \cdot \tfrac{21}{11}} = \sqrt[3]{122\frac{2}{11}}`.
- **Equivolume Sphere–Cone Transmutations (Cases XXI–XXII, ff. 45v–46r)**: For an equilateral cone (*pyramis sive conus*, slant height equal to base diameter), Piero constructs a reference cone of axis :math:`4` (base diameter squared :math:`21\frac{1}{3}`, base area :math:`16\frac{16}{21}`, cylinder :math:`67\frac{1}{21}`, cone :math:`22\frac{22}{63}` by :ref:`Euclid XII.10 <euclid:xii.10>`). Scaling by cubed axes transforms the axis-7 sphere into an equilateral cone of axis :math:`\sqrt[3]{514\frac{1}{2}}` (Case XXI) and inversely transforms the axis-4 cone into a sphere of diameter :math:`\sqrt[3]{42\frac{7546}{11319}} = \sqrt[3]{42\frac{2}{3}}` (Case XXII).

Spherical Caps & Parallel-Plane Zones (Cases XXIII–XXIX)
--------------------------------------------------------

Shifting to a reference sphere of axis :math:`AD = 14` (circumference :math:`44`, total surface :math:`616`), Piero systematically solves direct and inverse problems for planar slices cutting the axis at right angles:

.. list-table::
   :header-rows: 1
   :widths: 10 28 34 28

   * - Case
     - Given Data (Sphere :math:`d = 14`)
     - Mathematical Method
     - Exact Result
   * - **XXIII**
     - Cap height :math:`AE = 4`
     - :ref:`Euclid III.35 <euclid:iii.35>` (:math:`BE^2 = 40`), :ref:`Euclid I.47 <euclid:i.47>` (:math:`AB^2 = 56`), Archimedes I.41/42
     - Cap surface :math:`176`
   * - **XXIV**
     - Cutting chord :math:`BC = 9`
     - Cossic quadratic :math:`x^2 + 20\tfrac{1}{4} = 14x`
     - Cap height :math:`7 - \sqrt{28\tfrac{3}{4}}`
   * - **XXV**
     - Cutting chord :math:`BC = \sqrt{96}`
     - Cossic quadratic :math:`x^2 + 24 = 14x \implies x = 2`, :ref:`Euclid III.35 <euclid:iii.35>`, :ref:`Euclid I.47 <euclid:i.47>`
     - Cap surface :math:`88`
   * - **XXVI**
     - Cap surface :math:`S = 100`
     - Cossic algebra (:math:`AB^2 = 31\tfrac{9}{11}`), :ref:`Euclid I.47 <euclid:i.47>`, Archimedes I.40/42
     - Cap height :math:`2\tfrac{3}{11}`
   * - **XXVII**
     - Cap height :math:`AE = 5`
     - :ref:`Euclid VI.8 <euclid:vi.8>`, :ref:`Euclid I.47 <euclid:i.47>`; sector (:math:`513\tfrac{1}{3}`) minus central cone (:math:`94\tfrac{2}{7}`)
     - Cap volume :math:`419\tfrac{1}{21}`
   * - **XXVIII**
     - Parallel cuts at :math:`h = 3` and :math:`h = 6`
     - Difference of cap surfaces (:math:`264 - 132`) via :ref:`Euclid I.47 <euclid:i.47>`
     - Zone surface :math:`132`
   * - **XXIX**
     - Parallel cuts at :math:`h = 3` and :math:`h = 6`
     - Difference of cap volumes (:math:`565\tfrac{5}{7} - 169\tfrac{5}{7}`)
     - Segment volume :math:`396`

Every cap calculation applies Archimedes's theorem equating a spherical cap's area to the circle of radius :math:`AB` (the chord from pole :math:`A` to the rim :math:`B`, where :math:`AB^2 = d \cdot h`), and computes cap volume by subtracting the central cone from the spherical sector :math:`\tfrac{1}{3} r \cdot S_{\text{cap}}`. Taking differences between heights :math:`3` and :math:`6` closes the Third Treatise on f. 49r with an exact integer zone surface (:math:`132`) and an exact integer spherical-segment volume (:math:`396`).
