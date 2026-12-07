:order: 4
:layout: book
:type: summary
:title: Summary — Part IV — Folios 65r–68r
:breadcrumb_title: Summary
:canonical_id: IV.4 (Summary)
:original_id: IV.4
:excerpt: Closing problems of the Fourth Treatise: the cylindrically bored sphere (Case XV), double-frustum wine barrel (Case XVI), hydrostatic displacement of a nude statue (Case XVII), and determining triangle sides from base and incircle (Case XVIII).
:folio: 0135
:folios: 0135, 0136, 0137, 0138, 0139, 0140, 0141
:tracks: English: index | Latin: la | Summary: summary | Notes: notes

.. _quinque_corporibus-tractatus_4-pars_04-summary:

==================================
Summary — Part IV — Folios 65r–68r
==================================

.. rubric:: Bored Sphere, Wine-Barrel Frusta, Hydrostatic Volume & Inscribed Circle — Cases XV–XVIII (ff. 65r–68r)

Overview
--------

Part IV of the Fourth Treatise (*Cod. Urb. lat. 632*, ff. 65r–68r; scans ``0135``–``0141``) closes Piero della Francesca's *Libellus de Quinque Corporibus Regularibus* across seven fully transcribed leaves. After finishing the slant edges of duplicate Case XIIII (:math:`AB = \sqrt{308}`, :math:`AC = \sqrt{336}`, :math:`AD = \sqrt{321}`), Piero delivers four remarkable applied and classical problems: the bored sphere (napkin-ring problem, Case XV), wine barrel (*veges*) gauging by conical frusta (Case XVI), Archimedean hydrostatic water-displacement measurement of a nude sculpture (Case XVII), and a crowning plane-geometry problem recovering the unknown sides 13 and 15 of a triangle from its base 14 and an inscribed circle of diameter 8 (unnumbered Case XVIII).

Core Geometric Methods & Exact Results
--------------------------------------

- **Case XV — The Bored Sphere / Napkin-Ring Volume Problem (ff. 65r–65v)**: A sphere of diameter :math:`10` is drilled orthogonally through its center by a cylindrical auger (*terebellum*) of diameter :math:`2` (diagrams ``0135.g1.png``, ``0136.g1.png``). Invoking the intersecting-chords theorem (:ref:`Euclid III.35 <euclid:iii.35>`), Piero sets cap height :math:`KD = x` (1 *res*) and solves the cossist quadratic:

  .. math::

     10x - x^2 = 1 \implies KD = 5 - \sqrt{24}.

  Computing the spherical cap surface via chord :math:`CD^2 = 50 - \sqrt{2400}`, subtracting cone :math:`GCF` from spherical sector :math:`GCDF` for both caps, and adding the central cylinder :math:`BCEF` of height :math:`HK = \sqrt{96}` yields the exact removed volume (with :math:`\pi = \frac{22}{7}`):

  .. math::

     V_{\text{removed}} = 523\frac{17}{21} - \sqrt{242750\frac{34}{49}} = \frac{4}{3} \cdot \frac{22}{7} \left(5^3 - (\sqrt{24})^3\right).

  Equivalently, the remaining pierced sphere ("napkin ring") has volume :math:`\sqrt{242750\frac{34}{49}} = \frac{\pi}{6} h^3`, depending solely on the bore height :math:`h = \sqrt{96}`!
- **Case XVI — Wine Barrel (Veges) Gauging via Conical Frusta (ff. 65v–66v)**: Applying the exact circular conical frustum formula :math:`V = \frac{11}{14} \cdot \frac{h}{3}(d_1^2 + d_1 d_2 + d_2^2)` piecewise across multiple cross-sectional diameters, Piero demonstrates two cask-gauging algorithms:

  1. *Equally spaced sections* (heads :math:`2`, intermediate :math:`2\frac{2}{9}`, bung :math:`2\frac{1}{4}`, total length :math:`2`), obtaining :math:`7\frac{23600}{54432}` cubic braccia.
  2. *Unevenly spaced sections* (diagram ``0137.g1.png``: diameters :math:`8, 9, 10, 9, 8` at axial intervals :math:`2, 3, 3, 2`, total length :math:`10`), summing the middle pair of frusta (length :math:`6`) and outer pair (length :math:`4`) to obtain :math:`656\frac{1}{14}` cubic braccia (preserving a small scribal carry in the middle frustum product).

- **Case XVII — Hydrostatic Volume Measurement of a Nude Statue (f. 66v)**: Recognizing that sculptural forms—marble, bronze, or wooden figures of human beings and animals—cannot be squared by straight-edge geometry, Piero gives a clear workshop protocol derived from Archimedes' principle of fluid displacement: submerge a well-proportioned 3-braccia *statua hominis nudi* in a level, watertight rectangular wooden tank (:math:`3\frac{1}{4} \times 1\frac{1}{2} \times 1` braccia), mark the waterline before and after immersion, and multiply the rise (:math:`\frac{1}{4}` braccio) by the tank cross-section to obtain exact volume :math:`3\frac{1}{4} \times 1\frac{1}{2} \times \frac{1}{4} = 1\frac{7}{32}` cubic braccia.
- **Case XVIII (unnumbered) — Recovering Triangle Sides from Base and Inscribed Circle (ff. 66v–68r)**: Closing the entire *Libellus* on the same 13–14–15 Heronian triangle with which Treatise I began, Piero gives base :math:`BC = 14` and an inscribed circle :math:`EFG` of diameter :math:`8` tangent to :math:`BC` at :math:`E` with :math:`BE = 6` (large concluding diagram ``0141.g1.png`` on f. 68r). Applying :ref:`Euclid I.47 <euclid:i.47>` to the right kites :math:`BDEF` and :math:`CDEG`, he finds chords :math:`FE = \sqrt{44\frac{4}{13}}` and :math:`EG = \sqrt{51\frac{1}{5}}`, tangency-point altitudes :math:`FI = 5\frac{7}{13}` and :math:`GL = 6\frac{2}{5}`, overall triangle altitude :math:`12`, and finally the two sought sides :math:`AB = 13` and :math:`AC = 15`.

Closing Arc of the *Libellus*
-----------------------------

Ending with the recovery of the 13–14–15 triangle from its incircle creates a deliberate ring composition uniting the opening leaves of *Tractatus Primus* (f. 2v) with the final explicit on f. 68r (*"Et latus AC est 15 quod quesitum fuerat"*). Across all four treatises, Piero demonstrates that classical Euclidean rigor, Archimedean solid geometry, cossist algebra, and the practical craft of the painter, architect, and sculptor belong to one unified mathematical discipline.
