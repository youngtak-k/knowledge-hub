# Project Charter — ObjectOS

Repository: `3d-object-os`

---

## Vision

Help anyone build better physical products — faster and with fewer wasted iterations — by giving AI the engineering context it needs to be a reliable making partner.

## Mission

Build an AI-native Engineering Context Layer (ObjectOS) that enables users to realize physical products that meet their expectations, regardless of their prior fabrication experience.

## Product Thesis

ObjectOS is the missing intermediate layer between human intent and reliable physical realization — a common language that humans, AI agents, and manufacturing systems can all reason over.

## Who It's For

**Users with less fabrication experience:** ObjectOS helps AI ask the right questions, surface the right constraints, and guide toward a result that matches expectations — without requiring the user to already know what they don't know.

**Users with more fabrication experience:** ObjectOS removes the repetitive overhead of re-establishing context every session. Engineering knowledge, decisions, and evidence are preserved — so experienced makers spend more time on hard problems and less time on setup.

Both users share the same goal: a good product, made efficiently.

## Success Definition

ObjectOS succeeds when users — regardless of experience level — consistently produce physical products that meet their intent, with fewer iterations and less wasted effort than without it.

---

## Problem

Making a physical product today means managing fragmented context across tools, sessions, and people.

Requirements live in one place. CAD in another. Simulation results are disconnected. Design rationale is buried in chat history. Manufacturing constraints live in someone's head.

For less experienced users, this fragmentation means AI gives generic advice that misses the real constraints — and the result doesn't match what they imagined.

For experienced users, this means re-explaining the same context every session, repeating the same debugging steps across iterations, and losing hard-won knowledge when the project pauses.

The problem is not geometry generation. The problem is missing engineering context.

---

## Hypothesis

If engineering intent, constraints, design rationale, validated assumptions, and experimental evidence are represented in a structured format, AI will make significantly better product decisions — and users will reach good results faster and more reliably.

---

## What ObjectOS Is Not

ObjectOS is not another documentation system. It is an Engineering Context Layer.

`design.md` is the first reference implementation of that layer — not the product itself. Toward investors, partners, and adopters: the value is not a new Markdown format. The value is AI that makes better engineering decisions because it has structured context to reason over.

This framing ensures that future implementations — YAML, JSON-LD, PLM integration, CAD plugins, APIs — do not change the project's fundamental identity.

---

## Core Principles

**Reality over theory.** Every important concept must be validated through physical products. Specifications emerge from engineering work, not theoretical design.

**Engineering over documentation.** Only information that improves engineering decisions belongs in ObjectOS. Documentation is a byproduct. Engineering is the objective.

**Separate context from computation.** ObjectOS stores context. External tools perform computation — CAD, Python, SymPy, FEA, CAM, manufacturing software.

**Manufacturing-agnostic.** The specification must not assume a specific manufacturing process. FDM is the first validation environment. The long-term scope includes CNC, injection molding, casting, sheet metal, robotics, and consumer hardware.

**AI-native.** The specification optimizes for machine reasoning without sacrificing human readability.

---

## System Architecture

```
Human Intent
     │
     ▼
ObjectOS (Engineering Context Layer)
     │
     ├── LLM
     ├── CAD Tools
     └── Computational Tools (Python, SymPy, FEA)
          │
          ▼
     Manufacturing Process
          │
          ▼
     Physical Prototype
          │
          ▼
     Evaluation
          │
          ▼
     ObjectOS Update
```

---

## Validation Strategy

ObjectOS will not be validated by documentation quality. It will be validated by user outcomes.

**Stage 1 — FDM validation (Bambu Lab)**
Do users produce products that match their intent more reliably with ObjectOS than without?
Metrics: print success rate, iterations to working prototype, constraint violations, time to validated design.

**Stage 2 — Experience range**
Does ObjectOS help both less experienced and more experienced users — in different but complementary ways?
Less experienced: does the result match what they imagined?
More experienced: does it reduce repetitive setup and accelerate iteration?

**Stage 3 — Knowledge transfer**
Can another person — or another AI — continue a project from ObjectOS alone, without additional explanation?

**Stage 4 — Manufacturing generalization**
Can the same specification support CNC, casting, or injection molding with only manufacturing-specific constraints changing?

---

## Project Phases

**Phase 0 — Learn the medium.**
Bambu Lab setup, CAD workflow, slicer workflow, printing calibration.

**Phase 1 — Build real products.**
The goal is not to perfect ObjectOS. The goal is to discover recurring engineering patterns.

**Phase 2 — Define ObjectOS v0.1.**
Promote recurring patterns into the specification.

**Phase 3 — Build the evaluation harness.**
Measure whether ObjectOS actually improves AI-assisted engineering.

**Phase 4 — Expand beyond FDM.**
Validate across additional manufacturing methods.

---

## Non-goals

This project is not building:
- a CAD application
- a slicer
- a simulation engine
- a note-taking app
- another documentation system

ObjectOS is the context layer between these tools.

---

## Repository Structure

```
3d-object-os/
├── docs/
│   ├── charter.md
│   ├── roadmap.md
│   ├── philosophy.md
│   └── architecture.md
├── spec/
│   ├── design-schema.md
│   ├── contracts.md
│   └── ontology.md
├── projects/
│   ├── clock-hanger/
│   ├── watch-stand/
│   └── desk-lamp/
├── shared/
│   ├── materials/
│   ├── manufacturing/
│   └── design-guidelines/
└── harness/
    ├── benchmarks/
    ├── evaluations/
    └── reports/
```
