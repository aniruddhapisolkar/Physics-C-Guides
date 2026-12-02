# Progress

Updated at the end of every work session. A topic counts as done only when its file, its SVGs, its coverage row, and a passing audit check are pushed to `main`.

## State

| Phase | Owner | State |
| --- | --- | --- |
| 1. Initialization | shared | complete — structure, notation, SVG spec, curriculum extraction, audit tooling committed |
| 2. Authoring — Mechanics | Mechanics Author | complete — 41 topic files, 10 SVGs, condensed and merged |
| 2. Authoring — E&M | E&M Author | complete — 31 topic files, 31 SVGs, merged |
| 3. Audit | Independent Auditor | complete — 14 defects corrected, all 72 coverage rows `covered` |

## Extracted curriculum

- 41 Mechanics topics (units 1–7), 65 learning objectives.
- 31 E&M topics (units 8–13), 43 learning objectives.
- Machine-readable form: `internal/curriculum.json`.

## Mechanics figures

Rendered and visually inspected, with computed geometry:

- `1.1-vector-components.svg`, `1.3-velocity-graph.svg`, `1.5-projectile.svg`
- `2.2-fbd-incline.svg`, `2.10-circular-motion.svg`
- `3.3-potential-well.svg`
- `5.3-torque.svg`
- `6.5-rolling.svg`
- `7.3-shm-graphs.svg`, `7.4-energy-shm.svg`

## E&M figures

31 figures, one per topic, rendered and inspected. Corrected during audit: `8.1-coulomb-force.svg`, `8.5-flux-tilted-surface.svg`, `9.2-equipotentials-dipole.svg`, `10.4-dielectric-polarization.svg`, `12.1-bar-magnet.svg`, `12.2-circular-motion.svg`, `13.1-magnetic-flux.svg`, `13.3-loop-entering-field.svg`.

## Concision pass

- Mechanics narrative reduced from 18,296 to 8,880 words (51.5%), retaining every definition, result, condition, worked capability, figure, and audit correction.
- `python3 scripts/audit_check.py` after the pass: 0 errors, 0 warnings, 72/72 topic files, 41 SVGs.
- Final rendering pass: all display equations converted to block form, angle brackets escaped in math, percentages written as words, and all 10 figures restored and loaded on the live GitHub pages.

## Audit outcome

- `python3 scripts/audit_check.py`: 0 errors, 0 warnings, 72/72 topic files, 41 SVGs.
- 14 defects corrected in this audit (5 content, 7 figure, 2 consistency), recorded in `internal/audit-log.md`.
- Cross-book vector notation unified to `\mathbf`; `internal/notation.md` aligned.

## Concision revision

All 31 E&M topics were rewritten to the minimum wording that preserves each capability: 14,217 to 8,774 words (38% reduction), with every definition, equation, sign convention, limit, and coverage mapping retained. No figures changed. `scripts/audit_check.py`: 0 errors, 0 warnings. The rewrite is a wording revision, not a content change; coverage rows remain `covered`.

## GitHub math fix

E&M: every `<` and `>` inside math replaced with `\lt` and `\gt`, because GitHub's MathJax reported "Extra open brace or missing close brace" on raw `<` in expressions such as `U_E<0` and `i<j`. The incomplete `$d\ll$` was written out. All 31 E&M pages were loaded on GitHub after the fix: every math block rendered, zero MathJax errors. `audit_check.py`: 0 errors, 0 warnings.

## Final polish

E&M: all 153 display equations moved to GitHub's block form, with `$$` on their own lines, so they render as display math rather than inline. Percent values in RC/LR topics are written as "63.2 percent" etc., avoiding GitHub's dropped `\%`. Rechecked: 555 expressions parse; all 31 live pages render with zero MathJax errors and block display.

## Remaining work

None identified. Any future edit must rerun `scripts/audit_check.py` and re-render every changed SVG before committing.

## Blockers

None.

## Winter-break study revision

- The study-guide revision adds a three-block route to the README, clarifies the explanations in all 72 topic files, and adds meaningful alt text to the 10 Mechanics figures.
- The edit keeps the existing topic order, headings, equations, curriculum mappings, and image paths. Coverage rows remain unchanged and marked `covered`.
- See the December 2 entry in [the audit log](audit-log.md) for the main physics and illustration corrections. The revision is on `study-guide-polish` for review; `main` is unchanged.
