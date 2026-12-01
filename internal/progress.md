# Progress

Updated at the end of every work session. A topic counts as done only when its file, its SVGs, its coverage row, and a passing audit check are pushed to `main`.

## State

| Phase | Owner | State |
| --- | --- | --- |
| 1. Initialization | shared | complete — structure, notation, SVG spec, curriculum extraction, audit tooling committed |
| 2. Authoring — Mechanics | Mechanics Author | not started |
| 2. Authoring — E&M | E&M Author | not started |
| 3. Audit | Independent Auditor | blocked: awaiting both textbooks on `main` |

## Extracted curriculum

- 41 Mechanics topics (units 1–7), 65 learning objectives.
- 31 E&M topics (units 8–13), 43 learning objectives.
- Machine-readable form: `internal/curriculum.json`.

## Exact remaining tasks

1. Mechanics Author: author `mechanics/1.1.md` … `mechanics/7.5.md`, 41 files, with figures in `assets/mechanics/`.
2. E&M Author: author `electromagnetism/8.1.md` … `electromagnetism/13.6.md`, 31 files, with figures in `assets/electromagnetism/`.
3. Both: set each coverage row in `internal/curriculum-mechanics.md` / `internal/curriculum-em.md` to `drafted`, then `covered` after self-verification.
4. Auditor: run `python3 scripts/audit_check.py` to zero errors, verify every learning objective against `internal/prerequisite-graph.md`, inspect every SVG, correct defects directly, set all rows to `covered`, record findings in `internal/audit-log.md`, merge to `main`.

## Blockers

None at the infrastructure level. Authoring is the gating work.
