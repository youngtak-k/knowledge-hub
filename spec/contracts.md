# Engineering Contracts — ObjectOS

Engineering Contracts are stronger than constraints. They are **invariants** that an AI agent must never violate, equivalent to interface contracts in software engineering.

A constraint says: "this dimension should be under 20mm."
A contract says: "this object shall never contact a printed surface edge. Full stop."

---

## Contract Definition Format

```yaml
contract:
  name: string         # short PascalCase identifier
  rule: string         # the invariant in plain English
  rationale: string    # why this is non-negotiable
  check: string        # how to verify compliance
```

---

## Standard Contracts

These contracts appear across most projects. Reference them in `design.md` by name rather than redefining.

### NoScratch

```yaml
contract:
  name: NoScratch
  rule: no printed surface shall directly contact a finished surface (glass, metal, lacquer)
  rationale: printed layer lines act as sandpaper under sustained contact or vibration
  check: verify soft padding or clearance gap at all contact points with finished surfaces
```

### NoSupport

```yaml
contract:
  name: NoSupport
  rule: geometry shall be self-supporting; no support material shall be required
  rationale: support removal leaves surface artifacts; adds post-processing; increases failure risk
  check: all overhangs <= 45° from vertical; all bridges <= 60mm
```

### AssemblyToolless

```yaml
contract:
  name: AssemblyToolless
  rule: all assembly steps shall require no tools
  rationale: end users may not have tools; tool-required assembly reduces reproducibility
  check: verify snap fits, friction fits, or hand-tightened fasteners only
```

### NoDrillRequired

```yaml
contract:
  name: NoDrillRequired
  rule: installation shall not require drilling into walls, floors, or ceilings
  rationale: rental apartments prohibit permanent modifications
  check: verify adhesive or tension-based mounting only
```

### NoLivingHingeUnderLoad

```yaml
contract:
  name: NoLivingHingeUnderLoad
  rule: living hinge shall not be used as a rotation joint where sustained load or position-holding is required
  rationale: >
    Living hinge is a thin flexure that bends elastically. It cannot bear sustained load
    without deforming, and it springs back rather than holding position.
    It is appropriate only for covers, lids, and snaps with no load.
    Using it as an arm joint or load-bearing pivot is a design error that will
    fail in use regardless of thickness or material.
  check: >
    For every living hinge in the design, verify:
    (1) no sustained load applied across the hinge axis
    (2) position-holding is not required
    (3) if either condition is present, replace with pin-socket friction joint or equivalent
```

### PrintInPlace

```yaml
contract:
  name: PrintInPlace
  rule: object shall be printable as a single part with no assembly
  rationale: minimizes failure points; maximizes reproducibility
  check: verify no interlocking parts require separation after printing
```

---

## How to Use Contracts in design.md

Reference contracts by name in the metadata block:

```yaml
metadata:
  name: clock-hanger
  contracts:
    - NoScratch
    - NoSupport
    - NoDrillRequired
```

This tells AI: before proposing any geometry change, verify all listed contracts still hold.

---

## Creating Project-Specific Contracts

When a project has a non-negotiable that doesn't match a standard contract, define it inline:

```yaml
contracts:
  custom:
    - name: ClockVisibility
      rule: hanger shall be invisible from the front when clock is mounted
      rationale: aesthetic requirement; visible hardware is unacceptable to owner
      check: verify all hanger geometry is occluded by clock face when viewed from front
```

---

## Contract vs. Constraint

| | Constraint | Contract |
|---|---|---|
| Strength | Should not violate | Must not violate |
| Negotiability | Can be relaxed with evidence | Non-negotiable |
| Scope | Usually quantitative | Usually qualitative / categorical |
| Origin | Engineering calculation | Hard-won rule or explicit requirement |
| Example | `wall_thickness >= 2mm` | `NoScratch` |

When in doubt: if violating it makes the design unacceptable regardless of other improvements, it's a Contract.
