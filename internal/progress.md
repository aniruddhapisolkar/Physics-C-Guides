# Progress

Updated at the end of every work session. A topic counts as done only when its file, its SVGs, its coverage row, and a passing audit check are pushed to `main`.

## State

| Phase | Owner | State |
| --- | --- | --- |
| 1. Initialization | shared | complete — structure, notation, SVG spec, curriculum extraction, audit tooling committed |
| 2. Authoring — Mechanics | Mechanics Author | complete — 41 topic files and 10 SVGs on `main`; `audit_check.py` reports no Mechanics errors |
| 2. Authoring — E&M | E&M Author | complete — 31 topic files and 31 SVGs on `main`; `audit_check.py` reports no E&M errors |
| 3. Audit | Independent Auditor | ready — both textbooks on `main` |

## Extracted curriculum

- 41 Mechanics topics (units 1–7), 65 learning objectives.
- 31 E&M topics (units 8–13), 43 learning objectives.
- Machine-readable form: `internal/curriculum.json`.

## Mechanics figures

Rendered at 1× and visually inspected, with computed geometry:

- `1.1-vector-components.svg`, `1.3-velocity-graph.svg`, `1.5-projectile.svg`
- `2.2-fbd-incline.svg`, `2.10-circular-motion.svg`
- `3.3-potential-well.svg`
- `5.3-torque.svg`
- `6.5-rolling.svg`
- `7.3-shm-graphs.svg`, `7.4-energy-shm.svg`

## Exact remaining tasks

1. Auditor: run `python3 scripts/audit_check.py` to zero errors, verify every learning objective against `internal/prerequisite-graph.md`, inspect every SVG, correct defects directly, set all rows to `covered`, record findings in `internal/audit-log.md`, merge to `main`.

## Blockers

None. Both textbooks are authored and merged; audit is the remaining phase.
