# desk-lamp — Session Notes

---

## Session Log

### 2026-07-15 — Initial design

- Height: 150mm extended
- Fold mechanism: living hinge (PETG)
- Light source: LED module, press-in snap fit
- Base: table-top, no clamp
- Cable: external routing acceptable
- Design language: Herman Miller — form follows function, proportions are the aesthetic

Open questions before CAD:
- [ ] Measure LED module: diameter, depth, cable exit position
- [x] Decide base unit dimension → 8mm (Tolomeo Micro scaled)
- [ ] Living hinge test (DP-01 resolved: Test first)
- [ ] Confirm folded height target (currently 30mm placeholder)

---

## Living Hinge Test — Print Spec

Print a simple test strip before starting CAD. Goal: find the thickness that flexes smoothly without fracturing.

---

### Why PETG

PETG is a compromise material for living hinges. Understanding its characteristics helps interpret test results:

| Property | PETG | PLA | PP |
|----------|------|-----|----|
| Flexibility | Medium | Low (brittle) | High (best for hinges) |
| Fatigue resistance | Medium | Poor | Excellent |
| Print reliability on FDM | High | High | Low (warps, poor adhesion) |
| Creep under load | Medium | High | Low |

PETG was chosen because PP is difficult to print reliably. If hinge durability becomes a problem at later iterations, PP is the upgrade path.

Key PETG hinge behavior to expect:
- Flex cycles cause gradual stress whitening (visible but not failure)
- Fracture is sudden — no gradual warning
- Performance degrades faster at high temperatures (above ~60°C)
- Layer orientation matters more than thickness: wrong orientation = delamination regardless of thickness

---

### Geometry

- Strip: 80mm long × 20mm wide
- Hinge zone: 5mm wide, centered at 40mm
- Three strips: 0.6mm / 0.7mm / 0.8mm hinge thickness
- Everything else: 2.5mm wall

---

### Print Settings

- Material: PETG
- Layer height: 0.2mm
- Infill: 100% solid
- **Layer orientation:** hinge flex axis must be perpendicular to layer lines
  → Print strip lying flat on bed, hinge running across the short axis
  → Wrong: hinge running parallel to layer lines → delamination failure

---

### Test Protocol

For each of the three strips (0.6 / 0.7 / 0.8mm):

| Step | Action | Record |
|------|--------|--------|
| 1 | Fold to 90° and back — 5 times | Smooth / Stiff / Resistance level |
| 2 | Fold to 180° and back — 10 times | Smooth / Stiff / Fractured |
| 3 | Fold to 180° and hold 30 seconds | Springback angle after release |
| 4 | Repeat 180° fold — 50 more times | First sign of stress whitening |
| 5 | Fold to 180° and back — 50 more times (total 110 cycles) | Fractured / Survived |

---

### Interpreting Results

**If 0.6mm fractures before 10 cycles:** PETG is too brittle at this thickness. Move to 0.8mm or reconsider PP.

**If all three pass 10 cycles:** 10 cycles is a minimum functional test only — not a durability guarantee. A desk lamp hinge will see hundreds of cycles over its lifetime.

Minimum recommended material spec if 10-cycle test passes:

| Condition | Recommendation |
|-----------|---------------|
| Passes 10 cycles, fails before 110 | Use 0.8mm. Acceptable for prototype. Flag for redesign in v0.2 (consider PP or thicker friction joint). |
| Passes 110 cycles, some whitening | Use thinnest passing thickness. PETG is acceptable for this product. |
| Passes 110 cycles, no whitening | PETG confirmed. Use thinnest passing thickness for best flex feel. |
| All three fail before 110 cycles | PETG is not suitable. Switch to PP or redesign mechanism (friction joint instead of living hinge). |

**Minimum acceptable for shipping a real product:** 110-cycle pass with no fracture. Whitening is acceptable.

---

### Record results in Evidence (EVD-02) after test.
