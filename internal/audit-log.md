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
