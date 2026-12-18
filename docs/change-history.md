# Knowledge change history

## Principle

A verified claim or decision is versioned like code. Its current representation is easy to read, while every accepted change preserves who changed what, why, based on which evidence, with whose approval, and with what downstream impact.

## Storage model

- The current claim or decision stores its version and latest change-record ID.
- Immutable change records live under `history/YYYY/MM/` or an equivalent append-only enterprise store.
- Source documents and work items are referenced, not copied without need.
- Git commits may mirror the record but are not the only audit mechanism.

## Change record

A change record contains:

- stable change ID;
- target object and version transition;
- before and after values or patch;
- changed dimensions;
- author, reviewer, and approver;
- reason and triggering event;
- evidence and related work item;
- impact manifest and dispositions;
- evaluation suite and result;
- creation and effective times;
- rollback or supersession link when applicable.

## Review flow

```text
proposal
  -> evidence and reason check
  -> impact analysis
  -> owner review
  -> evaluation
  -> approve or reject
  -> append history record
  -> publish new current version
```

A rejected proposal is also retained with its reason when it affected material work or may recur.

## Current-object reference

```yaml
id: CLM-FEATURE-A-001
version: 3
latest_change: KCH-2026-00128
status: verified
```

## Audit invariants

- No in-place overwrite of verified knowledge without a change record.
- No blocking edge removal without review and reason.
- No history rewrite through summary regeneration.
- No approval attributed to an inferred person.
- No exception without owner, reason, and expiry.
