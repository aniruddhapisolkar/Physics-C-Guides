# Source Tracking

Internal record of what was consulted and which claim class each source supports.

## 1. Curriculum authority

| Source | File | Used for |
| --- | --- | --- |
| AP Physics C: Mechanics Course and Exam Description, Course Framework V.1 (College Board) | `sources/ap-physics-c-mechanics-ced.pdf` | Units 1–7 numbering, topic names, learning objectives, essential knowledge, exam weightings, required-equation list |
| AP Physics C: Electricity and Magnetism Course and Exam Description, Course Framework V.1 (College Board) | `sources/ap-physics-c-em-ced.pdf` | Units 8–13 numbering, topic names, learning objectives, essential knowledge, exam weightings, required-equation list |

The CED is authoritative for scope, numbering, and names. It is not authoritative for depth, derivation, or notation; those follow standard calculus-based university physics.

## 2. Content references

Consulted to verify statements, derivations, and constants; never copied.

| Reference | Role |
| --- | --- |
| Halliday, Resnick & Walker, *Fundamentals of Physics* (extended) | standard results, validity conditions, order of presentation |
| Young & Freedman, *University Physics* | calculus-based derivations, E&M field calculations |
| Griffiths, *Introduction to Electrodynamics* | rigorous E&M statements, Gauss/Ampère/Faraday applications |
| Kleppner & Kolenkow, *An Introduction to Mechanics* | rigid-body and rotational results |
| Taylor, *Classical Mechanics* | oscillations, small-angle validity, coupled systems |
| Feynman Lectures, Vol. I–II | qualitative physical reasoning |
| NIST CODATA | fundamental constants |

## 3. Illustration reference

| Source | Role |
| --- | --- |
| Algebrica, `github.com/antoniolupetti/algebrica` | visual language only: stroke weights, typography scale, label placement, geometric construction. No artwork copied. |

## 4. Verification record

| Claim class | Authority | Checked by |
| --- | --- | --- |
| topic numbering and names | CED | auditor, against `internal/curriculum.json` |
| learning objective coverage | CED | auditor, topic by topic |
| equations and constants | two independent references per claim | auditor |
| SVG geometry | rendered inspection | author, then auditor |
| cross-subject redundancy | repository comparison | auditor |

Reserved College Board practice exams and progress checks are not used as source material at any stage.
