# ObjectOS Design Schema

Version: 0.1 (draft — to be refined through Phase 1–2 practice)

`design.md` is an AI-readable engineering specification. Every field is defined to enable AI agents to reason over engineering context — not to produce human-readable documentation.

---

## File Structure

```yaml
# design.md

metadata:
  ...

intent: |
  ...

constraints:
  ...

decisions:
  ...

evidence:
  ...

interfaces:
  ...
```

---

## 1. Metadata

Identifies the object, its production context, and the domain knowledge it should draw from.

```yaml
metadata:
  name: string           # object name
  version: string        # semver (e.g. 0.3.1)
  status: string         # draft | active | archived
  license: string        # e.g. CC-BY-4.0
  printer: string        # e.g. Bambu Lab X1C
  material: string       # e.g. PETG
  nozzle_diameter: float # mm
  layer_height: float    # mm
  product_type: string   # see shared/manufacturing/fdm-mechanisms.md for known types
  contracts: []          # list of Engineering Contract names that apply to this product
```

**`product_type`** tells AI which accumulated domain knowledge to consult first.
Known types are defined in `shared/manufacturing/fdm-mechanisms.md`.
If no type matches, omit the field and treat the project as novel.

**`contracts`** declares which Engineering Contracts are non-negotiable for this product.
AI must verify all listed contracts before proposing any geometry change.
Contracts are defined in `spec/contracts.md`.

---

## 2. Intent

The design goal. AI must never make a decision that contradicts Intent.

This is the most important field. It answers: **What problem is this object solving, and what does it need to feel like?**

```yaml
intent: |
  Design a wall-mounted hanger for a round clock (diameter 30cm)
  in a Japanese apartment where drilling is prohibited.
  Must use adhesive mounting only. Must be invisible from the front.
```

Write Intent as a constraint on the solution space, not a feature list.

If the product has a design language (aesthetic direction), declare it here. Design language is an engineering input — it drives proportions, wall thickness, and finish decisions upstream of CAD.

**Two ways to specify design language:**

**Option A — Reference product**
Name a specific existing product. Proportions and design principles are derived from that reference. Record key measurements in `evidence: research` before setting dimensions.

Research scope: official product page and 1–2 major retailers are sufficient. Extract only the measurements you need (arm cross-section, joint diameter, shade dimensions). Do not over-research — if a number is not published in those sources, note it as unverified and proceed.

```yaml
intent: |
  ...
  Design language: Herman Miller Areos chair arm — thin structural sections,
  no decorative elements, exposed fasteners only where structural.
  Reference: [product name / source to measure from]
```

**Option B — Principles only**
Define the aesthetic as a set of rules without referencing a specific product. Proportions are discovered through iteration rather than derived from a reference.

```yaml
intent: |
  ...
  Design language principles:
    - form follows function; no decorative elements
    - single base unit drives all proportions
    - structural members are as thin as physics allows
    - no visible fasteners from primary viewing angle
```

Which option to use:
- Choose **Option A** when a specific product captures the target feel precisely. Expect to do research before setting dimensions.
- Choose **Option B** when the direction is a sensibility rather than a specific product. Expect more iteration to land on proportions that feel right.

Either way, aesthetic constraints belong in `constraints: aesthetic` and are resolved before `constraints: geometry` is finalized.

---

## 3. Constraints

Semantic constraints that AI must not violate.

Constraints are organized by domain. Each constraint has a type, value, and rationale.

```yaml
constraints:
  geometry:
    - id: GEO-01
      rule: max_depth_from_wall <= 20mm
      reason: apartment space limitation
    - id: GEO-02
      rule: clock_diameter_support >= 295mm
      reason: 5mm clearance on 300mm clock

  manufacturing:
    - id: MFG-01
      rule: no_overhang_beyond_45deg
      reason: no support material allowed (NoSupport contract)
    - id: MFG-02
      rule: wall_thickness >= 2mm
      reason: PETG minimum for structural integrity at this scale

  physics:
    - id: PHY-01
      rule: load_capacity >= 2.0kg
      reason: clock weight 0.8kg, safety factor 2.5x

  assembly:
    - id: ASM-01
      rule: adhesive_pad_contact_area >= 40cm2
      reason: 3M Command Strip load rating
```

Constraint IDs are referenced in Decisions and Evidence.

---

## 4. Decisions

Structured record of engineering decisions.

Every non-obvious decision must answer: Why? What alternatives were considered? What evidence supports it?

```yaml
decisions:
  - id: DEC-01
    decision: Use PETG instead of PLA
    reason: Better creep resistance under sustained load
    alternatives_considered:
      - PLA: rejected due to creep at sustained 0.8kg load
      - ABS: rejected due to warping risk without enclosure
    evidence_refs:
      - EVD-02
    constraints_addressed:
      - PHY-01

  - id: DEC-02
    decision: Split into two parts joined by M3 bolt
    reason: Bed size limitation; improves layer orientation for strength
    alternatives_considered:
      - Single print: exceeds 256mm build volume
    evidence_refs: []
    constraints_addressed:
      - MFG-01
```

---

## 5. Evidence

Verified engineering knowledge accumulated through the design process.

Evidence is the justification layer. AI reads this when deciding whether a constraint is well-founded.

```yaml
evidence:
  - id: EVD-01
    type: physical_test
    description: Prototype v0.1 failed at 1.2kg — bracket cracked at wall joint
    date: 2026-07-10
    iteration: v0.1
    conclusion: Wall thickness at joint must be >= 3mm (updated MFG-02)

  - id: EVD-02
    type: research
    source: Bambu Lab materials guide
    description: PETG creep rate 3x lower than PLA under constant load > 6 hours
    conclusion: PETG is correct choice for sustained-load applications

  - id: EVD-03
    type: measurement
    description: Printed bracket actual dimensions
    data:
      depth: 18.2mm
      width: 42.1mm
      weight: 23g
    conclusion: Within GEO-01 tolerance
```

Evidence types: `simulation`, `physical_test`, `measurement`, `known_failure`, `research`, `calculation`

---

## 6. Interfaces

Pointers to external tools and computations.

AI uses interfaces to invoke computations rather than attempting to calculate inline.

```yaml
interfaces:
  scripts:
    - path: scripts/stress_analysis.py
      purpose: Calculate bracket stress under load PHY-01
      inputs: [load_kg, wall_thickness_mm, bracket_depth_mm]
      outputs: [max_stress_mpa, safety_factor]

    - path: scripts/adhesive_area.py
      purpose: Verify adhesive contact area meets ASM-01
      inputs: [pad_width_mm, pad_height_mm, num_pads]
      outputs: [total_area_cm2, load_capacity_kg]

  cad:
    - path: cad/bracket_v03.step
      tool: Fusion 360

  simulation:
    - path: null
      tool: FEA (planned for v0.2)
```

**When to use scripts vs. CAD for geometry:**

Scripts (Python → STL) are appropriate for:
- Simple test artifacts: flat strips, single-feature test pieces, calibration shapes
- Parametric primitives: hooks, brackets, flat mounts
- Multi-part assemblies with simple pin/socket connections — generate each part as a separate STL, user assembles by hand

Scripts become impractical when:
- Geometry requires organic curves, complex fillets, or surfaces that cannot be described parametrically
- Proportional relationships between many features must be maintained simultaneously (complex design language)
- Assembly fit requires iterative visual judgment that benefits from a real-time 3D environment

When scripts are impractical, declare CAD as required in `interfaces: cad`.

**Default approach for FDM prototypes without CAD:**
Generate each part as a separate STL. Include a pin or socket on mating surfaces so parts can be physically assembled after printing. User assembles, tests mechanism, records results. This is a valid and fast prototyping workflow.

---

## 7. Assembly Structure

For products with multiple parts, declare the part list and joint types explicitly. AI uses this to reason about assembly sequence, tolerances, and which parts must be designed together.

```yaml
assembly:
  parts:
    - id: PART-01
      name: string
      description: shape, key dimensions, connection points

  joints:
    - between: [PART-XX, PART-YY]
      type: one of the joint types below
```

**FDM joint types:**

| Type | Use when | Position-holding | Notes |
|------|----------|-----------------|-------|
| `press-fit socket` | Fixed connection, no rotation needed | N/A — does not move | Clearance 0.0–0.05mm; permanent or semi-permanent |
| `pin-socket friction joint` | Rotation needed, position must hold under load | Yes — friction | Clearance 0.1–0.3mm; validate with tolerance test print |
| `ball-socket` | Multi-axis rotation needed | Partial — friction in all axes | Harder to print; use only if single-axis insufficient |
| `living hinge` | Thin cover, lid, or snap — **no sustained load** | No — springs back | 0.6–0.8mm PETG; never use for load-bearing arm joints |
| `sliding dovetail` | Linear motion needed | Yes — friction | Tolerances tight; validate before use |

**Living hinge is not a rotation joint for load-bearing applications.** It is appropriate only for covers, lids, and snaps where no sustained load is applied and position-holding is not required.

---

## 8. Decision Points

Some design decisions cannot be resolved by reasoning alone — they require a physical test or user choice before CAD can proceed reliably. These are **decision points**.

AI should surface decision points explicitly rather than silently assuming a value.

```yaml
decision_points:
  - id: DP-01
    question: Proceed to CAD, or validate living hinge thickness first?
    context: >
      Living hinge performance depends on three factors together:
      thickness, material, and print layer orientation.
      If any one is wrong, the hinge fractures or is too stiff to use.
      Proceeding to CAD without testing means the hinge geometry may
      need to be redesigned after the first print.
    options:
      - label: Test first
        description: Print a small hinge test piece (0.6 / 0.7 / 0.8mm × 3 materials if available).
        recommended: true
        reason: Resolves the highest-risk unknown before investing in full CAD.
      - label: Proceed to CAD
        description: Use 0.7mm PETG as default assumption. Accept that hinge may need redesign.
        recommended: false
        reason: Faster start, but first print is more likely to require iteration.
    blocks: [MFG-02, DEC-01]
    status: open
```

Decision points are resolved when the user makes a choice or test results are recorded in `evidence:`. Once resolved, update `status: resolved` and add the outcome to the relevant constraint or decision.

**When to add a decision point:**
- A constraint value depends on a physical test (material behavior, fit tolerance, mechanism durability)
- Two valid paths exist with meaningfully different trade-offs
- Less experienced users are unlikely to know the question needs to be asked

**How AI should use decision points:**
AI recommends the `recommended: true` option by default and explains why in one sentence. The user can follow the recommendation without needing to understand the full trade-off. Decision points are not a way to push decisions onto the user — they are a way to make AI's recommendation explicit and overridable.

When a decision point involves a physical test, AI must also provide:
- Material context: why this material was chosen and what its relevant characteristics are
- Test protocol: exact steps, what to measure, what to record
- Interpretation guide: what each outcome means and what the minimum acceptable result is for moving forward
- Upgrade path: if the test result is marginal, what the next better option would be
- **Test artifact:** the STL file (or script to generate it) needed to run the test — a test recommendation without a printable file is incomplete

The goal is that a user with no prior knowledge of the material or mechanism can run the test, read the result, and know what to do next — without asking a follow-up question. That includes having the file ready to send to the printer.

---

## Minimum Viable design.md

A valid design.md must contain at minimum:

1. `metadata.name`
2. `intent` (non-empty)
3. At least one `constraints` entry
4. At least one `decisions` entry

Evidence, Interfaces, and Decision Points are optional in early iterations and added as the design matures.
