# FDM Mechanism Guide

Accumulated knowledge about mechanical mechanisms for FDM-printed products.
Updated as projects are completed. Do not invent entries — add only from real project experience.

---

## Joint Types

| Type | Use when | Position-holding | Typical clearance | Do NOT use when |
|------|----------|-----------------|-------------------|-----------------|
| `press-fit socket` | Fixed, non-rotating connection | N/A | 0.0–0.05mm | Rotation needed |
| `pin-socket friction joint` | Rotation needed, must hold position under load | Yes | 0.1–0.3mm (validate per printer) | Load too heavy for friction alone |
| `ball-socket` | Multi-axis rotation needed | Partial | 0.2–0.4mm | Single-axis is sufficient — harder to print |
| `living hinge` | Thin cover, lid, snap — zero sustained load | No | 0.6–0.8mm thickness | Any load-bearing or position-holding use |
| `sliding dovetail` | Linear motion needed | Yes | 0.1–0.2mm | Rotation needed |

### Living Hinge — When It Is and Is Not Appropriate

**Appropriate:**
- Battery cover
- Small lid or cap
- Cable routing clip
- Any thin flexure where: no sustained load, no position-holding required, angle returns to neutral

**Not appropriate:**
- Arm joint on a lamp, stand, or articulated fixture
- Anything that must hold an angle under gravity
- Any joint where the user expects the part to "stay" where they put it

Rule: if the user puts it at 90° and lets go, and it must stay there — it is not a living hinge application.

---

## Tolerance Test Protocol

Before finalizing any friction joint, print a tolerance test piece.

**Test piece geometry:**
- Pin: 8mm diameter, 15mm long, mounted on a 20×20×5mm base
- Sockets: three holes on a 60×20×10mm block — 0.1 / 0.2 / 0.3mm radial oversize relative to pin
- Print both parts flat on bed, PETG, 0.2mm layer, 3 perimeters

**Test:**
1. Try each socket on the pin
2. Target: tightest fit that rotates smoothly by hand with moderate force
3. Record: which clearance achieved this on this printer/material combination
4. Use that clearance for all friction joints in the project

**Known results:**
- Bambu Lab / PETG / 0.2mm: not yet tested (update after desk-lamp DP-01)

---

## Product Type Reference

Accumulated starting points for common product types. Validate per project.

### Articulated stand / lamp
- Joints: pin-socket friction for all rotation points
- Base: weighted (solid infill) to prevent tip at full extension
- Arm: square or circular cross-section, min 8mm for rigidity
- Shade attachment: pin-socket or press-fit depending on tilt requirement

### Enclosure / case (e.g. AirPods mock-up)
- Lid: press-fit or magnetic snap (magnet insert)
- Shell split: part along a natural seam; avoid splitting through curved surfaces
- Tolerance for shell halves: 0.1–0.15mm clearance on mating edges
- Insert fit (e.g. eartip, module): press-fit 0.0–0.1mm clearance

*(Add entries as projects are completed)*
