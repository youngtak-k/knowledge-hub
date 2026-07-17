# clock-hanger — design.md

---

## Metadata

```yaml
metadata:
  name: clock-hanger
  version: 0.1.0
  status: draft
  license: CC-BY-4.0
  printer: Bambu Lab X1C
  material: PETG
  nozzle_diameter: 0.4
  layer_height: 0.2
  contracts:
    - NoScratch
    - NoSupport
    - NoDrillRequired
```

---

## Intent

```
Mount a round wall clock (diameter ~300mm) on a Japanese apartment wall
without drilling. The hanger must be invisible from the front when the
clock is mounted. Installation must be reversible — adhesive only.
Total load including clock must be supported safely for years.
```

---

## Constraints

> **Note:** All numeric values below are placeholders estimated before measurement.
> Replace with actual measurements before starting CAD. Values will differ for every project.

```yaml
constraints:
  geometry:
    - id: GEO-01
      rule: max_depth_from_wall <= 25mm  # PLACEHOLDER — measure actual wall clearance needed
      reason: wall clearance; clock must appear flush-mounted
    - id: GEO-02
      rule: clock_seat_diameter >= 295mm  # PLACEHOLDER — measure actual clock diameter
      reason: 300mm clock with 5mm clearance on each side
    - id: GEO-03
      rule: all hanger geometry must be behind clock face plane when mounted
      reason: visibility requirement (see NoScratch contract)

  manufacturing:
    - id: MFG-01
      rule: no overhangs beyond 45 degrees
      reason: NoSupport contract
    - id: MFG-02
      rule: minimum wall thickness >= 2.5mm
      reason: PETG structural minimum at this scale

  physics:
    - id: PHY-01
      rule: load_capacity >= 2.0kg  # PLACEHOLDER — weigh actual clock, then apply safety factor
      reason: clock mass ~0.8kg, safety factor 2.5x
    - id: PHY-02
      rule: no permanent deformation under continuous load over 2 years
      reason: PETG creep behavior at room temperature

  assembly:
    - id: ASM-01
      rule: adhesive contact area >= 35cm2 total  # PLACEHOLDER — confirm strip count and rating
      reason: 3M Command Strip large (rated 2.27kg per strip, 2 strips = 4.54kg)
    - id: ASM-02
      rule: assembly requires no tools
      reason: AssemblyToolless contract
```

---

## Decisions

```yaml
decisions:
  - id: DEC-01
    decision: Use PETG instead of PLA
    reason: sustained load resistance; PLA creeps under constant stress at room temperature
    alternatives_considered:
      - PLA: acceptable strength initially, fails under sustained load (creep)
      - ABS: better thermal resistance but warps without enclosure
    evidence_refs: []
    constraints_addressed: [PHY-02]
    status: decided

  - id: DEC-02
    decision: Two-point adhesive mounting (top and bottom bracket)
    reason: distributes load; prevents rotation; reduces peel stress per pad
    alternatives_considered:
      - Single central mount: higher peel stress; risk of rotation under clock weight asymmetry
    evidence_refs: []
    constraints_addressed: [ASM-01, PHY-01]
    status: decided

  - id: DEC-03
    decision: Lip-style seat (not a full ring)
    reason: reduces material; easier print; clock installs from front without tools
    alternatives_considered:
      - Full ring: heavier; harder to install clock
    evidence_refs: []
    constraints_addressed: [GEO-02, MFG-01]
    status: tentative — validate after first print
```

---

## Evidence

```yaml
evidence: []
# Populated after first print and physical test.
# See notes.md for informal session notes.
```

---

## Interfaces

```yaml
interfaces:
  scripts:
    - path: scripts/adhesive_area.py
      purpose: verify adhesive contact area meets ASM-01
      status: not yet written

    - path: scripts/stress_analysis.py
      purpose: calculate bracket stress under PHY-01 load
      status: not yet written

  cad:
    - path: cad/hanger_v01.step
      tool: Fusion 360
      status: not yet started

  simulation:
    - path: null
      tool: planned for v0.2
```
