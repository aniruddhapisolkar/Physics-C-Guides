# Audit Log

Findings are recorded with severity and resolution. The auditor corrects directly; this file is the record, not a request list.

## 2026-11-30 — Baseline (Phase 1)

Scope: repository structure, curriculum extraction, tooling. No textbook content existed at this point, so content findings are pending.

Findings resolved in this session:

| # | Severity | Finding | Resolution |
| --- | --- | --- | --- |
| 1 | high | Repository was empty: no structure, no curriculum source, no shared standards. Authors would have produced divergent layouts and notation. | Added `AGENTS.md`, `SVG_STYLE.md`, `internal/notation.md`, `sources/` CEDs, topic-file and asset conventions. |
| 2 | high | No authoritative, machine-readable topic list; names and numbering are easy to corrupt under parallel editing. | Extracted 72 topics and 108 learning-objective codes from both CEDs into `internal/curriculum.json`; generated the two coverage matrices from it. |
| 3 | medium | No mechanical gate for metadata leakage, LaTeX balance, SVG validity, link rot, or cross-subject duplication. | Added `scripts/audit_check.py`; smoke-tested against a valid topic file, a valid SVG, and deliberately defective versions (metadata leak, `<script>`, off-palette fill, missing accessibility elements, broken link). |
| 4 | medium | Two symbol collisions across subjects (`k`, `L`) would produce inconsistent notation. | Fixed the resolution rule in `internal/notation.md`. |

Verified:

- All 108 learning-objective codes in both CEDs map to a listed topic; no unmatched codes.
- Topic names and unit titles match the CED text exactly.

| 5 | medium | No sufficiency test existed; covering objectives on paper does not prove the text can solve problems. | Added `internal/audit-tests.md`: 39 representative tasks across 13 units, each with the capability it demands. Content audit runs these against the authored text. |

Pending: content audit of both textbooks, which cannot start until they are authored.

## Template for content findings

| # | Severity | Location | Finding | Corrective edit |
| --- | --- | --- | --- | --- |

## 2026-12-01 — Full audit of both textbooks (Phase 3)

Scope: all 72 topic files (41 Mechanics, 31 E&M), all 108 learning objectives, all 41 SVGs rendered and inspected, cross-subject notation and redundancy.

### Content corrections

| # | Severity | Location | Finding | Correction |
| --- | --- | --- | --- | --- |
| 6 | high | `mechanics/2.10.md` | Learning objective 2.10.B (circular orbits, Kepler's third law) had no enabling text in its own topic; the capability appeared only later in 6.6. | Added the gravity-as-centripetal derivation, $v=\sqrt{GM/r}$, and $T^2\propto r^3$ with the statement that the constant depends only on the central mass. |
| 7 | high | `mechanics/5.3.md` | Stated a couple's torque is the same about "every axis parallel to the pair's plane"; that projection is zero. | Corrected to the torque being perpendicular to the plane of the pair, with equal magnitude about every axis perpendicular to that plane. |
| 8 | medium | `electromagnetism/12.3.md` | Uniform-field net force on a curved wire was scoped to "a straight segment", contradicting the integral it followed. | Restated: the integral depends only on the vector from start to end, so a curved wire feels the force of the straight chord. |
| 9 | low | `mechanics/2.1.md` | Centre-of-mass sentence was garbled ("can accelerate even when no object ... is at rest"). | Rewritten to state that the centre of mass can stay at rest while the parts move. |
| 10 | low | `mechanics/6.6.md` | Comparable-mass two-body orbits were not distinguished from the fixed-central-body case. | Added that $M$ becomes the total mass and $r$ the separation for two comparable masses. |

### Figure corrections

| # | Severity | Figure | Finding | Correction |
| --- | --- | --- | --- | --- |
| 11 | high | `12.1-bar-magnet.svg` | Field lines left and entered the top and bottom faces of the bar, implying flux through the sides rather than the poles. | Redrew: lines leave the N face, loop around outside, enter the S face, and return through the interior S→N. |
| 12 | high | `8.1-coulomb-force.svg` | Like charges were drawn with force arrows pointing toward each other, i.e. attraction. | Arrows reversed to point away from each charge. |
| 13 | high | `12.2-circular-motion.svg` | Field dots (out of page) labelled "B into page"; the force arrow was consistent with the dots, not the label. | Label corrected to "B out of page"; force and velocity unchanged and now consistent. |
| 14 | high | `13.3-loop-entering-field.svg` | Dots, label, and induced-current direction could not all be true at once; the drawn current would have reinforced the flux change. | Label set to "B out of page" and current made clockwise, so the induced field opposes entry and the magnetic force still points opposite the velocity. |
| 15 | medium | `10.4-dielectric-polarization.svg` | The depolarizing field arrow pointed along $E_0$ instead of against it. | Reversed. |
| 16 | low | `9.2-equipotentials-dipole.svg` | Label ran past the viewBox and was clipped. | Moved to the free top-left corner. |
| 17 | low | `8.5-flux-tilted-surface.svg`, `13.1-magnetic-flux.svg` | Field lines stopped at the surface, implying the field terminates there. | Lines extended through the surface. |

### Consistency corrections

| # | Severity | Finding | Correction |
| --- | --- | --- | --- |
| 18 | medium | Mechanics used bold vectors (`\mathbf`), E&M used arrows (`\vec`), 104 occurrences — a visible break between the two books of one series. | Converted E&M to `\mathbf`; both books now match `internal/notation.md`. |
| 19 | low | `internal/notation.md` promised `\rho_{\mathrm{res}}` for resistivity and bold italic vectors, neither of which the books use. | Specification aligned with delivered practice: bold `\mathbf` vectors, `\rho` defined locally, third symbol collision recorded. |

### Verification performed

- 108/108 learning objectives in `internal/curriculum.json` read against their topic text; one gap found (2.10.B) and closed.
- Every displayed result was checked against standard calculus-based treatments: dimensions, signs, limiting cases, and constants. No further errors were found in the equations examined; the five listed above were corrected.
- All 41 SVGs rendered at 900 px and inspected before and after correction; no clipping, arrow-direction, or label-overlap defects remain.
- `python3 scripts/audit_check.py`: 0 errors, 0 warnings, 72/72 topic files, 41 SVGs.
- Cross-subject duplicate-sentence scan: none.
- Representative tasks from `internal/audit-tests.md` spot-checked against the text; required capabilities found (massive-pulley acceleration, rolling friction threshold, SHM from $U''$, vis-viva, ring-axis field maximum, spherical and cylindrical capacitance, LR and LC solutions, motional-emf terminal speed).

## 2026-12-02 — Winter-break self-study revision

Reviewed both textbooks and their figures. Revised wording in place and kept the original topic structure; in particular:

| Location | Correction |
| --- | --- |
| Mechanics 1.2 and 2.10 | Distinguish scalar component equations from their vector forms, and distinguish the inward radial net force from the total force during nonuniform circular motion. |
| Mechanics 6.4 and 7.3 | State when angular momentum about a projectile's launch point is conserved, and delay the leading velocity graph by a quarter period to align its phase with displacement. |
| E&M 9.1 and 11.6 | Correct the signs of the work involved in separating charge pairs, and state the magnetic-flux condition for the basic loop rule. |
| Compound circuit and motional emf figures | Remove a wire bypassing the resistor branch and make the sliding-rod current consistent with the field and motion. |
| Other figures | Clarify axes, force directions, labels and field geometry, including rolling velocities, the SHM energy baseline, and the dipole equipotentials. Add descriptive Markdown alt text to the Mechanics images. |

Preservation check against the original: 72 topic headings and paragraph counts, 1,159 math expressions (including 330 display blocks), all original link destinations, all 41 SVG files, and both coverage matrices retained. Incorrect statements and geometry were corrected in place. Repository audit: 0 errors and 0 warnings.
