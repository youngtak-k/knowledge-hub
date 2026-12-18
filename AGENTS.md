# Agent instructions

This repository specifies an enterprise Knowledge Hub.

## Non-negotiable principles

- Do not add vector databases or embeddings without an explicit architecture decision.
- Raw sources are evidence; verified claims and decisions are canonical knowledge.
- Summaries and PRDs are derived artifacts, not independent sources of truth.
- Every generated statement must preserve provenance.
- Never silently overwrite a verified claim or decision; create an auditable change record.
- Inferred relationships cannot become blocking checks until verified or approved by rule.
- Every change to a PRD, skill, agent, or code path must trigger the relevant evaluation suite.
- Never bypass source-system permissions.
- Prefer text-first, reviewable artifacts and deterministic checks.
- Mark uncertainty explicitly. Do not silently resolve conflicting sources.
- Keep temporary task artifacts under `work/<task-id>/`; promote only durable claims and decisions into the wiki.
- Treat daily and weekly knowledge-maintenance cadences as part of the product, not optional administration.

## Change discipline

When editing a knowledge object:

1. identify changed dimensions;
2. traverse declared relationships;
3. produce an impact manifest;
4. update or review every blocking target;
5. run the relevant evaluation suite;
6. preserve an audit trail.

## Documentation style

Use stable IDs, explicit status values, source locators, and concrete examples. Separate current decisions from proposals.
