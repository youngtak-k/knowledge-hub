# Knowledge model

## Core objects

### Claim

An atomic, falsifiable or confirmable statement about the organization, product, operation, customer, or system.

Required properties:

- stable ID;
- atomic statement;
- scope and relevant entities;
- lifecycle status;
- source evidence and exact locators;
- owner;
- validity period;
- confidence while unverified;
- version and audit history.

### Decision

A choice made by an authorized person or group.

In addition to claim properties, a decision records:

- rationale;
- decision maker;
- decision date;
- alternatives considered or rejected;
- effective date;
- conditions and constraints.

### Summary

A non-canonical view generated exclusively from selected claims and decisions. A summary must record its inputs and become stale whenever an input changes.

## Change history

Claims and decisions are never overwritten without an auditable change record. Each accepted change records:

- previous and new versions;
- author and approver;
- reason for change;
- source evidence or triggering work item;
- changed dimensions;
- impact manifest;
- dispositions for affected objects;
- evaluation result;
- timestamp and effective date.

The current object may contain a compact `revision` reference, while the complete immutable record lives under `history/YYYY/MM/`. Git history is supporting evidence, not the only audit store, because enterprise deployments may use storage other than Git.

## Lifecycle

```text
proposed -> verified
proposed -> rejected
verified -> superseded
verified -> archived
```

Conflicting knowledge remains visible until an authorized owner resolves it.

## Relationship types

| Type | Meaning |
| --- | --- |
| `supports` | Evidence or knowledge increases confidence in a target |
| `contradicts` | Objects cannot both be valid within the same scope |
| `supersedes` | Source replaces target for a stated scope and time |
| `depends_on` | Source requires target to remain valid |
| `constrained_by` | Target limits possible source values |
| `derived_from` | Source was produced from target |
| `affects` | A target requires review when source changes |
| `implements` | Code realizes a requirement or decision |
| `verified_by` | A test or evidence verifies a target |
| `summarized_by` | Target is a derived summary |

## Relationship evidence levels

| Level | Origin | Enforcement |
| --- | --- | --- |
| `declared` | Human-approved or policy-defined | May block |
| `observed` | Deterministic parser or explicit reference | Warning or block by rule |
| `inferred` | LLM semantic judgment | Review suggestion only |
| `rejected` | Human rejected a proposed relation | Suppress repeated proposal |

A relation must include scope, provenance, status, and enforcement behavior. LLM inference alone cannot create a blocking edge.

## Scale rule

The product promises complete handling of registered critical dependencies, not exhaustive pairwise comparison of every object.

Candidate relations are generated using project, feature, entity, source, policy, API, schema, identifier, and lexical indexes. The system records whether the applicable candidate set has been reviewed.
