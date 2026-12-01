# AGENTS.md — Master Instructions

Operational instructions for every agent working in this repository. The learner-facing product is two textbooks: AP Physics C: Mechanics and AP Physics C: Electricity and Magnetism.

## 1. Product definition

The textbooks are composed exclusively of atomic agentic knowledge (AAK): the smallest independently interpretable unit of knowledge that enables a capability no other unit provides.

Every unit must be atomic (one concept), agentic (enables a calculation, prediction, derivation, inference, explanation, decision, or experimental action), unique, composable, and self-contained.

Apply five tests to every unit: removal, decomposition, redundancy, application, sufficiency. Optimize for minimum sufficient knowledge, not minimum word count.

## 2. Roles

- **Mechanics Author** (Agent 1) — owns `mechanics/`, `assets/mechanics/`, and the Mechanics rows of `internal/`.
- **E&M Author** (Agent 2) — owns `electromagnetism/`, `assets/electromagnetism/`, and the E&M rows of `internal/`.
- **Independent Auditor** (Agent 3) — owns `internal/audit-*`, `scripts/`, and corrections anywhere after both textbooks are merged. The auditor never gates authoring; it corrects directly.

An agent may edit files outside its area only to fix a defect it found while auditing, or by explicit handoff recorded in `internal/progress.md`.

## 3. Learner-facing output contract

Each topic file contains only:

1. A single `#` heading with the official topic number and name, exactly as in the CED (e.g. `# 2.6 Gravitational Force`).
2. Atomic agentic knowledge, one concept per paragraph, bullet, or equation.
3. Mathematics in LaTeX (`$...$` inline, `$$...$$` display).
4. SVG illustrations where they materially add capability, embedded with `![](../assets/<course>/<file>.svg)` and no caption prose.

Forbidden anywhere under `mechanics/` or `electromagnetism/`: learning objective or essential knowledge codes, CED metadata, custom unit identifiers, tags, prerequisite lists, difficulty ratings, reading times, mastery indicators, capability descriptions, learning outcomes, YAML frontmatter, administrative annotations, source citations, progress notes, topic introductions or summaries that repeat content.

All mapping, sourcing, and tracking lives in `internal/`.

## 4. File conventions

- One topic per file, named by official topic number: `mechanics/1.1.md`, `electromagnetism/12.4.md`.
- Unit numbering is the official CED numbering: Mechanics units 1–7, E&M units 8–13.
- Topic titles and numbers are fixed in `internal/curriculum.json`; do not rename or renumber.
- SVGs: `assets/mechanics/<topic>-<slug>.svg`, lowercase, hyphenated, one figure per file.
- Shared notation across both textbooks is fixed in `internal/notation.md`.
- Prerequisite order inside a topic file is the reading order; no explicit prerequisite lists.

## 5. Content standards

- Calculus-based: derivatives, integrals, and vector notation are used wherever they enable a capability.
- Every symbol is defined at first use; every law states its assumptions, validity conditions, and known exceptions.
- General results before special cases; scalar and vector forms both where they differ.
- Qualitative reasoning, graphical interpretation, modeling, and experimental design are knowledge in their own right, not decoration.
- Worked examples appear only when they teach a transferable capability not otherwise available.
- No filler, history, motivation, or repetition. No reserved AP final assessments as source material.
- Coverage target: every learning objective in `internal/curriculum-*.md` is enabled by the topic text.

## 6. SVG standards

`SVG_STYLE.md` is normative. Read it before drawing. Every SVG is rendered and visually inspected before commit.

## 7. Git workflow

- `main` is the integration branch. Pull before committing. Never force-push or rewrite shared history.
- Commit in logical groups with imperative subjects, e.g. `mechanics: add unit 3 energy topics`.
- A topic is complete only when its file, its SVGs, and its coverage row are all committed and pushed.
- Resolve conflicts by keeping both agents' content and re-integrating; never discard another agent's work.
- Delete temporary branches after merging.

## 8. Bookkeeping (required)

After each work session update:

- `internal/curriculum-mechanics.md` / `internal/curriculum-em.md` — coverage status per learning objective.
- `internal/progress.md` — what is done, what is next, exact remaining tasks.
- `internal/audit-log.md` — findings and their resolution (auditor).

## 9. Verification gates

Before declaring a topic complete:

1. `python3 scripts/audit_check.py` passes for the topic.
2. Every learning objective code for that topic is covered by text that enables it.
3. Every SVG renders, is labelled, and is geometrically correct.
4. No metadata leaked into learner-facing Markdown.

The project is done only when `scripts/audit_check.py` reports zero errors, every coverage row is `covered`, and every SVG has been visually inspected.
