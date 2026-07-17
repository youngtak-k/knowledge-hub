# bottle-waterer — design.md

---

## Metadata

```yaml
metadata:
  name: bottle-waterer
  version: 0.1.0
  status: draft
  license: CC-BY-4.0
  printer: Bambu Lab
  material: PETG
  nozzle_diameter: 0.4
  layer_height: 0.2
  product_type: fluid device
  contracts:
    - NoSupport
    - AssemblyToolless
```

---

## Intent

```
Design a watering rose adapter that screws onto a standard Japanese
convenience store PET bottle (inverted) and delivers water to plants
as a gentle, laminar shower — no turbulence, no bubbling, no soil erosion.

This is the nozzle end of a watering can, not a drip stake.
The bottle is held inverted by the user or a stand; water flows
through the adapter and exits as fine, even droplets.

Three non-negotiable requirements:
  1. Screws onto standard Japanese PET bottle neck (PCO-1881)
  2. Air pressure equalization — air must enter as water exits,
     or the bottle vacuum-locks and flow stops
  3. Laminar flow — water must exit as a gentle, even shower;
     no turbulence, no jets, no soil erosion, no leaf damage
```

---

## Constraints

```yaml
constraints:
  geometry:
    - id: GEO-01
      rule: thread matches PCO-1881 PET bottle neck standard
      reason: Japanese convenience store bottles are PCO-1881 — Ø28mm neck, 3.175mm pitch, 2-start
      status: confirmed (PCO-1881 is universal for Japanese convenience store PET bottles)
    - id: GEO-02
      rule: rose face diameter 60–80mm
      reason: larger face distributes flow across more holes; 70mm is a practical starting point
    - id: GEO-03
      rule: internal channel expands gradually from neck to rose face — no sudden steps
      reason: sudden expansion breaks up flow; gradual taper keeps it even

  physics:
    - id: PHY-01
      rule: air inlet must allow equalized pressure flow
      reason: >
        Inverted bottle creates vacuum if sealed completely.
        Air must enter to replace exiting water.
        Method: dedicated air tube (tube-in-tube) running up through
        the water channel center — proven mechanism used in all
        commercial gravity-fed watering devices.
    - id: PHY-02
      rule: water exits as gentle, even shower — no single jet
      reason: >
        At PET bottle head pressure (~25cm water column = 245 Pa),
        flow is inherently slow. This is 1/200 of typical tap pressure.
        The engineering task is distribution, not flow control.
        Achieved by: rose face with 20–40 holes of 1.0–1.5mm +
        honeycomb insert to align flow before exit.
        No sharp internal corners (radius >= 1mm).
        Flow rate and gentleness are validated by physical test, not calculation.
    - id: PHY-03
      rule: flow rate acceptable for small plant watering
      reason: >
        At this pressure, any configuration with >= 20 holes of <= 1.5mm
        produces a gentle shower suitable for delicate seedlings.
        Exact rate is determined by test print, not upfront calculation.

  manufacturing:
    - id: MFG-01
      rule: no overhangs beyond 45 degrees
      reason: NoSupport contract
    - id: MFG-02
      rule: minimum wall thickness >= 1.2mm for all water channels
      reason: PETG minimum for watertight walls at 0.2mm layer height; 4+ perimeters on thread
    - id: MFG-03
      rule: rose holes >= 1.0mm diameter
      reason: FDM minimum reliable hole size; smaller holes print inconsistently and clog

  assembly:
    - id: ASM-01
      rule: sealing between bottle neck and adapter must prevent leakage
      reason: >
        PETG thread alone will leak at the cap-bottle interface.
        Requires either:
          (A) O-ring groove on adapter face (standard Ø28mm O-ring)
          (B) Soft TPU gasket printed as separate part
        O-ring is more reliable; requires user to source one standard O-ring.
      status: PLACEHOLDER — decide O-ring vs TPU gasket (see DP-01)
```

---

## Decisions

```yaml
decisions:
  - id: DEC-01
    decision: Use PETG for main body
    reason: water resistance; no degradation when wet; safe for plant use
    alternatives_considered:
      - PLA: biodegrades and softens when continuously wet — fails within weeks
      - ABS: chemical concerns; warping without enclosure
    evidence_refs: []
    constraints_addressed: [MAT-01]
    status: decided

  - id: DEC-02
    decision: Tube-in-tube air equalization
    reason: >
      Proven mechanism for gravity-fed inverted bottle devices.
      Dedicated air tube running up through water channel center
      allows reliable, consistent air intake without flow interruption.
      Pinhole alternative risks clogging with mineral deposits.
    alternatives_considered:
      - Pinhole air inlet: simpler geometry but clogs with hard water deposits
    evidence_refs: []
    constraints_addressed: [PHY-01]
    status: decided

  - id: DEC-03
    decision: Flow straightener + multi-hole rose face
    reason: >
      Flow straightener (honeycomb insert or multi-channel section) aligns
      incoming turbulent flow into parallel laminar streams.
      Rose face with 20–40 holes of 1.0–1.5mm keeps velocity per hole low,
      maintaining laminar exit. Same principle as premium Japanese teapot spouts.
    alternatives_considered:
      - Single large hole: jet stream — damages leaves and erodes soil
      - Labyrinth path: complex to print at FDM resolution; clogs easily
    evidence_refs: []
    constraints_addressed: [PHY-02, PHY-03]
    status: decided
```

---

## Decision Points

```yaml
decision_points:
  - id: DP-01
    question: Sealing method between adapter and bottle neck?
    context: >
      PETG-to-PET thread contact alone leaks under hydrostatic pressure.
      Need a compliant seal at the mating face.
    options:
      - label: Standard O-ring (Ø28mm ID)
        description: >
          Groove machined into adapter face accepts a standard rubber O-ring.
          User must source one O-ring (widely available, cheap).
          Very reliable seal; easy to replace.
        recommended: true
        reason: Best sealing performance; O-rings are standard consumables.
      - label: Printed TPU gasket
        description: >
          Thin TPU disc printed as separate part, press-fits into adapter face.
          No additional parts needed by user.
          Requires dual-material print or separate TPU print.
        recommended: false
        reason: Adds print complexity; TPU adhesion to PETG is less reliable than O-ring.
    blocks: [ASM-01]
    status: resolved — TPU gasket selected
    outcome: >
      Printed TPU disc press-fits into adapter face.
      Perfect seal not required — minor seepage acceptable
      as long as it does not affect laminar flow characteristics
      at the rose face.

  - id: DP-02
    question: Flow straightener geometry?
    context: >
      Need to align turbulent incoming flow before rose face.
      Geometry affects printability and flow alignment quality.
    options:
      - label: Honeycomb insert (separate part)
        description: >
          Thin disc with hexagonal cell pattern, press-fits into adapter body.
          Cell size 2–3mm. Printed separately and inserted.
          Best flow alignment; replaceable if clogged.
        recommended: true
        reason: Best laminar flow performance; cleanable.
      - label: Integrated multi-channel section
        description: >
          Array of small parallel channels molded into adapter body.
          No separate part needed.
          Harder to clean if clogged.
        recommended: false
        reason: Simpler assembly but harder to maintain.
    blocks: [PHY-02, PHY-03]
    status: resolved — honeycomb insert selected
    outcome: separate disc, press-fits into rose-body; removable for cleaning
```

---

## Assembly Structure

```yaml
assembly:
  parts:
    - id: PART-01
      name: cap-adapter
      description: >
        Screws onto inverted PET bottle neck (PCO-1881).
        Contains O-ring groove at top face.
        Central air tube channel + surrounding water channel.
        Connects to rose-body via press-fit at bottom.
    - id: PART-02
      name: air-tube
      description: >
        Thin tube (Ø3mm OD, Ø1.5mm ID) running through center of water channel.
        Top end open to atmosphere; bottom end sealed against rose-body center.
        Air travels down this tube as water flows around it outward.
    - id: PART-03
      name: flow-straightener
      description: >
        Honeycomb disc, press-fits inside rose-body before rose face.
        Aligns flow direction before exit holes.
        Ø matching rose-body ID, 5–8mm thick.
    - id: PART-04
      name: rose-body
      description: >
        Expanding chamber from cap-adapter diameter to rose face diameter.
        Houses flow-straightener. Rose face has 20–40 holes of Ø1.0–1.5mm.
        Connects to cap-adapter via press-fit.

  joints:
    - between: [PART-01, PART-04]
      type: press-fit socket — validate tolerance before final print
    - between: [PART-02, PART-01]
      type: press-fit socket — air tube seats into cap-adapter center channel
    - between: [PART-03, PART-04]
      type: press-fit socket — straightener disc seats into rose-body
```

---

## Evidence

```yaml
evidence: []
# Key unknowns to resolve before finalizing hole count and size:
#   - Actual flow rate at ~25cm water head (script: flow_rate.py)
#   - O-ring groove dimensions for standard Ø28mm O-ring
#   - Minimum printable hole size on this printer (test print needed)
```

---

## Interfaces

```yaml
interfaces:
  scripts:
    - path: scripts/flow_rate.py
      purpose: >
        Calculate flow rate from hole diameter, hole count, and head pressure.
        Verify Re < 2300 (laminar) for given geometry.
      inputs: [hole_diameter_mm, num_holes, water_column_height_mm, channel_diameter_mm]
      outputs: [flow_rate_ml_per_hour, reynolds_number, flow_regime]
      status: not yet written

  cad:
    - path: cad/bottle_waterer_v01.step
      tool: required — PCO-1881 thread + expanding channel + honeycomb geometry
      status: not yet started
      note: use standard PCO-1881 thread library; do not model thread from scratch

  reference:
    - name: PCO-1881 standard
      spec: Ø28mm neck OD, 3.175mm pitch, 2-start thread, confirmed for Japanese convenience store PET bottles
```
