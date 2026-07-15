# ObjectOS

**The Engineering Context Layer between human intent and reliable physical realization.**

ObjectOS is a common language that humans, AI agents, and manufacturing systems can all reason over. It does not replace mathematical solvers or physics engines — it provides structured engineering context that enables AI agents to formulate better problems, invoke the appropriate computational tools, and preserve verified knowledge across design iterations.

---

## What ObjectOS Is Not

- Not a CAD application
- Not a slicer
- Not a simulation engine
- Not a note-taking app
- Not another documentation system

ObjectOS is the engineering context layer **between** these tools.

---

## The Core Loop

```
Human Intent
     │
     ▼
ObjectOS (design.md)
     │
     ├── LLM
     ├── Python / SymPy
     └── CAD
          │
          ▼
     Simulation (optional)
          │
          ▼
     Bambu Lab Printer
          │
          ▼
     Physical Prototype
          │
          ▼
     Measurements
          │
          ▼
ObjectOS Knowledge Update
```

---

## The Product

The product is not the specification. The product is a demonstrably better engineering workflow.

ObjectOS succeeds when:
- An AI agent can improve a design **without violating critical engineering constraints**
- A new engineer (human or AI) can understand a project **without talking to its original author**
- A design can be reproduced **from the repository alone**
- Each iteration becomes measurably better **because previous knowledge is preserved**

---

## Repository Structure

```
3d-object-os/
├── README.md
├── docs/
│   ├── charter.md          — project charter and vision
│   ├── roadmap.md          — phase-by-phase development plan
│   └── philosophy.md       — design principles
├── spec/
│   ├── design-schema.md    — ObjectOS field definitions
│   ├── contracts.md        — engineering contract specification
│   └── ontology.md         — constraint and decision type taxonomy
├── projects/
│   └── clock-hanger/       — first reference project
│       ├── design.md       — engineering context (primary artifact)
│       ├── cad/
│       ├── scripts/
│       ├── prints/
│       ├── photos/
│       └── measurements/
├── harness/
│   ├── benchmarks/
│   ├── evaluations/
│   ├── metrics/
│   └── reports/
└── shared/
    ├── printer/            — Bambu Lab configuration
    ├── materials/          — material property database
    └── guidelines/         — shared engineering rules
```

---

## Phases

| Phase | Goal | Status |
|-------|------|--------|
| 0 | Learn the medium — calibrate printer, establish workflow | Planned |
| 1 | Build real products — complete several engineering projects | Planned |
| 2 | Discover the specification — extract recurring patterns into ObjectOS schema | Planned |
| 3 | Evaluate AI — measure whether ObjectOS improves engineering quality | Planned |
| 4 | Iterate the standard — refine schema from real engineering experience | Planned |

---

## Quick Start

To understand a project, read its `design.md`. That file is the engineering context — intent, constraints, decisions, and evidence.

To run computations, see `design.md → interfaces → scripts`.

To understand the specification itself, read `spec/design-schema.md`.
