# Knowledge change ledger

This directory contains append-only change records for verified claims, decisions, and blocking relationships.

Recommended layout:

```text
history/
  YYYY/
    MM/
      KCH-YYYY-NNNNN.yaml
```

Do not place raw meeting transcripts or task work here. Reference their governed source location.

Production deployments may replace this directory with an append-only database or audit service, but the logical schema and invariants remain the same.
