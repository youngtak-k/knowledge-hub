# Philosophy — ObjectOS

## ObjectOS is an Intermediate Representation

ObjectOS is not:
- a CAD format
- a documentation system
- a project management tool

ObjectOS is an **Intermediate Representation (IR)** — the structured layer between human intent and the tools that turn that intent into a physical product.

Its purpose is to help users build better physical products. The IR is the means, not the end.

```
Human Intent
     │
     ▼
ObjectOS (IR)          ← structured context for AI and tools
     │
     ▼
LLM + Python + CAD
     │
     ▼
Simulation → Experiment
     │
     ▼
Physical Product
     │
     ▼
ObjectOS Update
```

**For less experienced users:** ObjectOS gives AI enough context to ask the right questions and surface constraints the user doesn't yet know to consider. The goal is a result that matches what they imagined.

**For more experienced users:** ObjectOS eliminates the overhead of re-establishing context every session. Decisions, evidence, and constraints are preserved — so iteration is faster and hard-won knowledge doesn't get lost.

Both users are trying to make a good product. ObjectOS serves that goal.

---

## design.md is Not a Document

The most important design decision in ObjectOS:

`design.md` is an **executable design specification** that AI reads and reasons over.

Human readability is secondary. Engineering correctness is primary.

This changes everything:
- Fields are defined for AI parsability, not human aesthetics
- Constraints are semantically typed, not free-form prose
- Decisions carry structured evidence, not narrative explanation
- Interfaces point to runnable scripts, not described procedures

---

## Engineering Contracts

Constraints have a stronger form: **Engineering Contracts**.

A contract is an invariant that an AI agent must never violate — equivalent to an interface contract or invariant in software engineering.

```yaml
contract:
  name: NoScratch
  rule: watch_case shall never contact printed edge
```

```yaml
contract:
  name: NoSupport
  rule: geometry shall be self-supporting at 45° overhang limit
```

```yaml
contract:
  name: AssemblyToolless
  rule: all fastening shall require no tools
```

Contracts are non-negotiable. They encode hard-won knowledge about what makes a design physically acceptable.

---

## Computation Lives Outside ObjectOS

ObjectOS does not contain calculations. It **defines** what needs to be calculated and **references** the tools that do it.

```yaml
interfaces:
  scripts:
    - scripts/stress.py
    - scripts/gear_ratio.py
    - scripts/weight.py
```

Mathematics is performed by Python, SymPy, and FEA solvers. ObjectOS captures the problem formulation and the verified results — not the solver logic.

---

## Evidence is First-Class

Evidence is not an appendix. It is the justification layer for every constraint and decision.

Evidence types:
- Simulation results
- Physical measurements
- Known failure modes
- External research
- Prior iteration data

When an AI asks "why PETG?", it reads the Evidence section — not the chat history.

---

## Design Language is an Engineering Input

In products where aesthetic is part of the specification, design language is not decorative intent — it is an engineering constraint. It must be resolved before geometry is finalized.

The sequence matters:

1. Declare design language in `intent:`
2. Choose how to ground it — reference product (Option A) or principles only (Option B)
3. Derive `constraints: aesthetic` from the design language
4. Derive `constraints: geometry` from aesthetic constraints
5. Verify geometry meets `constraints: manufacturing` and `constraints: physics`

If a manufacturing constraint conflicts with a proportion derived from the design language, that is a real engineering decision. It belongs in `decisions:` with explicit trade-offs.

**Option A — Reference product**
Ground the design language in a specific existing product. Research that product and record findings in `evidence: research` before setting any dimensions. This produces more precise proportions but requires upfront research.

Research scope: get only what you need — official product page and 1–2 major retailers are sufficient for dimensions and proportions. Do not over-research. If a measurement is not published in those sources, note it as unverified and move on.

**Option B — Principles only**
Define aesthetic as a set of rules without a specific reference. Proportions emerge through iteration — print, evaluate against the principles, adjust. This is faster to start but slower to converge.

Neither option is better by default. The choice belongs in `decisions:` with the reason recorded.

---

## The Specification Emerges from Practice

ObjectOS schema is not invented upfront. It is **discovered** by doing real engineering work and observing what information AI repeatedly needs but lacks.

Phase 1 produces real products.
Phase 2 extracts the recurring patterns.
Phase 3 validates whether those patterns improve outcomes.

The specification earns its complexity through use, not through design.
