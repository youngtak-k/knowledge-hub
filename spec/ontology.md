# Ontology — ObjectOS

Taxonomy of constraint types, decision categories, and evidence types used in `design.md`.

This file defines the **vocabulary** of ObjectOS — the stable, cross-project classification layer. It is a different layer from `design.md`, which contains project-specific values.

- **Ontology (this file):** categories and types, shared across all projects — relatively stable
- **Spec (design.md):** concrete instantiation of those categories for a specific product — changes per project

Starting point: 8 constraint types, 7 decision categories. When working on a project, map each constraint and decision to the closest existing category. If no category fits, that is a signal to reconsider the taxonomy. Categories are adjusted based on accumulated project experience, not theoretical anticipation.

---

## Constraint Types

Constraints are classified by the physical or engineering domain they govern.

| Type | Key | Description | Example |
|------|-----|-------------|---------|
| Geometry | `geometry` | Shape, dimension, spatial relationships | `max_depth_from_wall <= 20mm` |
| Manufacturing | `manufacturing` | What the printer can and cannot produce | `no_overhang_beyond_45deg` |
| Physics | `physics` | Structural, thermal, mechanical behavior | `load_capacity >= 2.0kg` |
| Assembly | `assembly` | How parts connect and separate | `adhesive_area >= 40cm2` |
| Cost | `cost` | Material and time budget | `print_time <= 4h` |
| Aesthetic | `aesthetic` | Visual acceptability conditions derived from design language — proportions, finish, hidden hardware | `visible_from_front: false`, `base_unit: 5mm` |
| Environment | `environment` | Operating conditions | `temperature_range: 0–40°C` |
| Material | `material` | Material selection constraints | `food_safe: true` |

---

## Decision Categories

Every decision in ObjectOS belongs to one of these categories.

| Category | Description | Example |
|----------|-------------|---------|
| `material_selection` | Choice of filament or material | PETG vs PLA vs ABS |
| `geometry_choice` | Shape or form factor decision, including proportions derived from design language | Split vs single part; base unit selection |
| `fastening_method` | How parts attach to each other or to surface | Snap fit vs M3 bolt |
| `manufacturing_strategy` | Print orientation, support strategy | Vertical vs horizontal print orientation |
| `tolerance_choice` | Fit tolerance for mating parts | 0.2mm clearance vs 0.3mm |
| `structural_strategy` | How load is distributed | Cantilever vs two-point support |
| `interface_design` | How user interacts with object | Tool-required vs toolless assembly |

---

## Evidence Types

| Type | Key | Description |
|------|-----|-------------|
| Physical test | `physical_test` | Result of testing a printed part |
| Measurement | `measurement` | Dimensional or weight measurement of printed part |
| Known failure | `known_failure` | A failure mode observed in practice |
| Simulation | `simulation` | Output from FEA, CFD, or other computational model |
| Calculation | `calculation` | Result of an analytical computation (via script) |
| Research | `research` | External source: material datasheet, published study |
| Observation | `observation` | Qualitative finding from using the object |

---

## Status Values

Used in `metadata.status`:

| Value | Meaning |
|-------|---------|
| `draft` | Design is in progress; not yet printed |
| `active` | Current production version; has been printed and tested |
| `deprecated` | Superseded by a newer version |
| `archived` | Project complete; no further iteration planned |

---

## Iteration Versioning Convention

Versions follow semver semantics adapted for physical objects:

- **Major (x.0.0):** Breaking change — mating parts are no longer compatible with prior version
- **Minor (0.x.0):** Non-breaking improvement — prior prints still work with this version
- **Patch (0.0.x):** Minor fix — dimensional tweak, no functional change

Example: `v0.3.1` = third minor iteration, first patch fix, not yet validated to v1.0 stability.
