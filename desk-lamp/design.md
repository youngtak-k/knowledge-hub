# desk-lamp — design.md

---

## Metadata

```yaml
metadata:
  name: desk-lamp
  version: 0.1.0
  status: draft
  license: CC-BY-4.0
  printer: Bambu Lab
  material: PETG
  nozzle_diameter: 0.4
  layer_height: 0.2
  product_type: articulated stand / lamp
  contracts:
    - NoSupport
    - AssemblyToolless
    - NoLivingHingeUnderLoad
```

---

## Intent

```
Design a 15cm folding desk lamp referencing the Artemide Tolomeo Micro —
thin structural arm, exposed pivot joints as visual elements, no decorative surfaces.
Structure itself is the aesthetic.

Folds flat for storage. Stands on a table without clamping.
Houses a 30mm COB LED module directly. External cable routing is acceptable.
The lamp should look considered, not assembled.

Design language: Option A — Reference product (Tolomeo Micro)
Reference proportions (Tolomeo Micro, scaled to 150mm height):
  - Base unit: 8mm (arm cross-section)
  - Joint diameter: 14mm (~1.75× base unit)
  - Shade diameter: 70mm (~8.75× base unit)
  - All wall thicknesses, radii, and gaps derived from base unit
```

---

## Constraints

> **Note:** Numeric values marked PLACEHOLDER must be measured or decided before CAD.
> Values will differ if LED module or material changes.

```yaml
constraints:
  geometry:
    - id: GEO-01
      rule: total_height_extended == 150mm
      reason: stated requirement
    - id: GEO-02
      rule: total_height_folded <= 30mm  # PLACEHOLDER — confirm acceptable folded profile
      reason: flat storage; desk drawer compatible
    - id: GEO-03
      rule: base_footprint <= 80x80mm
      reason: desk space constraint; must not tip at full extension
    - id: GEO-04
      rule: shade_opening_angle: 90–120deg  # PLACEHOLDER — decide based on LED beam angle
      reason: useful illumination spread for desk work
    - id: GEO-05
      rule: arm_cross_section == 8mm
      reason: base unit derived from Tolomeo Micro scaled to 150mm height
    - id: GEO-06
      rule: joint_diameter == 14mm
      reason: 1.75× base unit; maintains Tolomeo proportional ratio
    - id: GEO-07
      rule: shade_diameter == 70mm
      reason: 8.75× base unit; maintains Tolomeo proportional ratio; fits 30mm COB LED

  manufacturing:
    - id: MFG-01
      rule: no overhangs beyond 45 degrees
      reason: NoSupport contract
    - id: MFG-02
      rule: pin-socket joint tolerance: 0.1–0.3mm radial clearance (PLACEHOLDER — validate with test print)
      reason: >
        FDM print tolerance varies by printer, material, and temperature.
        Too tight: parts cannot assemble. Too loose: joint wobbles, arm drifts.
        Target is "friction fit" — tight enough to hold position under shade weight,
        loose enough to rotate by hand without tools.
        Must be validated with a tolerance test print before final assembly geometry is made.
      status: UNVALIDATED — see DP-01
    - id: MFG-03
      rule: minimum wall thickness >= 1.5mm for non-structural, >= 2.5mm for load-bearing
      reason: PETG structural minimum

  physics:
    - id: PHY-01
      rule: base must not tip when arm is at full extension
      reason: stability; tipping is a failure mode
    - id: PHY-02
      rule: living hinge must survive >= 500 open/close cycles without fracture
      reason: product lifespan expectation
    - id: PHY-03
      rule: arm must hold position when released (no drift)
      reason: living hinge or friction joint must provide sufficient resistance

  assembly:
    - id: ASM-01
      rule: LED module insertion requires no tools
      reason: AssemblyToolless contract
    - id: ASM-02
      rule: all parts connect without adhesive  # PLACEHOLDER — confirm if snap fit is sufficient
      reason: reversible assembly; user can replace LED

  aesthetic:
    - id: AES-01
      rule: no visible fasteners from top or front
      reason: Herman Miller design language — hardware is hidden or structural
    - id: AES-02
      rule: all edges chamfered or filleted; no sharp corners
      reason: considered finish; sharp edges read as unfinished
    - id: AES-03
      rule: proportions must be consistent — wall thickness, gap size, and fillet radius
      rule_detail: pick one base unit and derive all dimensions from it
      reason: visual coherence; inconsistent proportions break the Herman Miller feel
```

---

## Decisions

```yaml
decisions:
  - id: DEC-01
    decision: Pin-socket friction joint for all arm rotation points
    reason: >
      Living hinge is appropriate only for thin covers and lids with no sustained load.
      A folding desk lamp arm must (1) bear the weight of the shade + LED,
      (2) hold position at arbitrary angles, and (3) survive hundreds of cycles.
      Living hinge fails all three under real use.
      Pin-socket friction joint is the standard FDM approach for this mechanism.
    alternatives_considered:
      - Living hinge: fails under load; cannot hold position; not suitable for arm joints
      - M3 bolt joint: durable but bolt head visible — violates AES-01
      - Ball-socket: multi-directional but harder to print reliably; use if single-axis is insufficient
    evidence_refs: []
    constraints_addressed: [PHY-02, PHY-03, AES-01]
    status: decided — pin tolerance must be validated (see DP-01)

  - id: DEC-02
    decision: Use PETG for all structural parts
    reason: good layer adhesion, low creep, sufficient rigidity for arm and base
    alternatives_considered:
      - PLA: higher rigidity but more brittle; acceptable if no impact load
      - ABS: better temperature resistance but warps without enclosure
    evidence_refs: []
    constraints_addressed: [PHY-02, PHY-03]
    status: decided

  - id: DEC-03
    decision: Design intent takes priority over manufacturing convenience
    reason: >
      When a manufacturing challenge arises (e.g. overhangs on circular knuckles),
      the solution is to find a way to manufacture the intended design —
      not to simplify the design for easier printing.
      Acceptable responses to manufacturing challenges:
        (1) reorient the part for printing (same geometry, different print direction)
        (2) use support material
        (3) split the part at a seam that doesn't affect the visible form
      Unacceptable response: change the geometry to something easier to print.
    constraints_addressed: [AES-01, AES-02, AES-03]
    status: decided

  - id: DEC-04
    decision: Weighted base (solid infill bottom section) for stability
    reason: 15cm height with small footprint risks tipping; mass at base lowers center of gravity
    alternatives_considered:
      - External weight insert (metal nut): better CoG but adds parts
      - Larger footprint: trades desk space for stability
    evidence_refs: []
    constraints_addressed: [PHY-01, GEO-03]
    status: tentative — validate with printed prototype

  - id: DEC-05
    decision: Snap-fit LED module holder (press-in from front of shade)
    reason: toolless; reversible; hides retention mechanism from view
    alternatives_considered:
      - Friction fit tube: simpler but LED may fall out
      - Threaded collar: requires tool
    evidence_refs: []
    constraints_addressed: [ASM-01, ASM-02, AES-01]
    status: tentative — LED module dimensions needed before finalizing
```

---

## Assembly Structure

```yaml
assembly:
  parts:
    - id: PART-01
      name: base
      description: 80x80mm flat plate, solid infill for weight, post socket on top center
    - id: PART-02
      name: post
      description: vertical rod, 8mm diameter, 40mm tall; pin on top, socket on bottom
    - id: PART-03
      name: lower-arm
      description: 100mm arm, 8mm square cross-section; socket at base end, pin at top end
    - id: PART-04
      name: upper-arm
      description: 100mm arm, 8mm square cross-section; socket at base end, pin at shade end
    - id: PART-05
      name: shade
      description: 70mm diameter shell, 40mm deep; socket at arm connection, LED seat inside
    - id: PART-06
      name: led-holder
      description: press-fit insert for 30mm COB LED module; snaps into shade

  joints:
    - between: [PART-01, PART-02]
      type: press-fit socket (non-rotating — post is fixed to base)
    - between: [PART-02, PART-03]
      type: pin-socket friction joint (rotating — sets lamp angle)
    - between: [PART-03, PART-04]
      type: pin-socket friction joint (rotating — this is the fold point)
    - between: [PART-04, PART-05]
      type: pin-socket friction joint (rotating — shade tilt)
```

---

## Decision Points

```yaml
decision_points:
  - id: DP-01
    question: What tolerance for pin-socket friction joints?
    context: >
      Three rotating joints control arm position and fold.
      FDM tolerance varies by printer and material — the right clearance
      must be found by physical test before final parts are designed.
      Too tight: cannot assemble. Too loose: arm drifts under shade weight.
    options:
      - label: Print tolerance test first
        description: >
          Print a small pin+socket test piece at 0.1 / 0.2 / 0.3mm radial clearance.
          Find the tightest fit that still rotates by hand.
          Takes ~20 minutes. Locks in the correct tolerance for all three joints.
        recommended: true
        reason: One small print prevents redesigning all three joints after a failed prototype.
      - label: Assume 0.2mm and proceed
        description: Use 0.2mm clearance as default. Accept possible joint redesign in v0.2.
        recommended: false
        reason: Faster, but 0.2mm may be too loose or too tight for this printer/material combo.
    blocks: [MFG-02, PART-02, PART-03, PART-04]
    status: open
```

---

## Evidence

```yaml
evidence:
  - id: EVD-01
    type: research
    source: Artemide Tolomeo Micro — official product page + retailer specs
    description: >
      Reference dimensions for proportional system.
      Arm tube: ~12mm OD. Joint diameter: ~22mm. Shade: 110mm diameter, 80mm depth.
      Proportional ratio — shade:joint:arm = 9:1.8:1.
    conclusion: >
      Scaled to 150mm height: base unit = 8mm (arm), joint = 14mm, shade = 70mm.
      These become GEO-05, GEO-06, GEO-07.
    verified: partial — published specs confirmed height/shade; arm and joint dimensions estimated from product photography

# Unknowns to resolve in v0.1 print:
#   - Living hinge thickness that works with PETG at 0.2mm layer height
#   - Whether base footprint is sufficient to prevent tipping
#   - Whether arm holds position or drifts under shade weight
```

---

## Interfaces

```yaml
interfaces:
  scripts:
    - path: scripts/generate_hinge_test.py
      purpose: generate isolated flat hinge test strips — valid for script (no mating parts)
      status: written

    - path: scripts/stability.py
      purpose: calculate tipping moment — base weight vs arm extension at full height
      inputs: [base_mass_g, arm_length_mm, shade_mass_g, base_width_mm]
      outputs: [tipping_margin, recommendation]
      status: not yet written

  cad:
    - path: cad/desk_lamp_v01.step
      tool: required — this lamp cannot be prototyped via script
      status: not yet started
      note: >
        Folding arm, living hinge, joint sockets, shade attachment, and base connection
        are mating parts that must be modeled together. Script-generated STL cannot
        produce a testable assembly for this geometry. CAD tool required before
        any meaningful physical prototype can be printed.

  led_module:
    - spec: PLACEHOLDER — measure LED module before CAD
      required_dims: [diameter_mm, depth_mm, cable_exit_position]
```
