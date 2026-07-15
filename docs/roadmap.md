# Roadmap — ObjectOS

## Phase 0 — Learn the Medium

**Goal:** Become fluent with FDM printing.

Activities:
- Assemble and calibrate Bambu Lab
- Print benchmark models
- Establish CAD workflow
- Establish slicer workflow
- Understand material properties (PLA, PETG, ABS characteristics)

Deliverable: Reliable, repeatable printing workflow.

Exit criteria: Can produce a dimensionally accurate part within ±0.3mm.

---

## Phase 1 — Build Real Products

**Goal:** Design and print multiple functional products using informal engineering notes.

Candidate projects:
- Clock hanger
- Watch stand
- Desk lamp
- Cable organizer
- Repair / replacement parts

For each project, capture:
- What information did you need to recall between sessions?
- What did the AI forget or get wrong?
- What constraints were violated in early iterations?

Deliverable: 3–5 complete engineering projects with informal notes.

Exit criteria: At least two projects printed and validated as physically functional.

---

## Phase 2 — Discover the Specification

**Goal:** Extract recurring engineering information patterns into ObjectOS schema.

Questions to answer from Phase 1 experience:
- What does AI repeatedly forget?
- Which constraints appear in every project?
- What decision types recur?
- What evidence formats are most useful?
- Which Engineering Contracts appear consistently?

Deliverable: ObjectOS v0.1 schema (`spec/design-schema.md`).

Exit criteria: Can retroactively write design.md for all Phase 1 projects using the schema.

---

## Phase 3 — Evaluate AI

**Goal:** Measure whether ObjectOS improves engineering quality.

Harness compares:

| Condition | Method |
|-----------|--------|
| Baseline | `Prompt → AI → CAD → Print` |
| ObjectOS | `ObjectOS → AI → CAD → Print` |

Metrics:
- Design correctness (does it meet constraints?)
- Manufacturability (can it be printed without modification?)
- Engineering consistency (does AI preserve prior decisions?)
- Iterations to working prototype
- Reproducibility score

Deliverable: Quantitative evaluation report.

Exit criteria: Measurable improvement in at least 2 of 5 metrics.

---

## Phase 4 — Iterate the Standard

**Goal:** Refine ObjectOS schema based on Phase 3 evidence.

Areas to refine:
- `design.md` field definitions
- Engineering contract semantics
- Constraint type taxonomy
- Evidence schema
- Interface conventions

Deliverable: ObjectOS v1.0 specification.

Exit criteria: Schema is stable across 3+ consecutive projects without structural changes.

---

## Timeline (6 months)

| Month | Phase | Focus |
|-------|-------|-------|
| 1 | 0 | Printer setup and calibration |
| 1–2 | 1 | First 2 projects (informal notes) |
| 2–3 | 1 | Next 2–3 projects |
| 3–4 | 2 | Extract ObjectOS v0.1 schema |
| 4–5 | 3 | Run evaluation harness |
| 5–6 | 4 | Refine to v1.0 |
