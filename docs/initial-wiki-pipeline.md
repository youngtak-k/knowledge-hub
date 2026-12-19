# Initial wiki pipeline

## Objective

Build the first verified wiki from all permitted internal sources without using vectorization.

## Pipeline

### 1. Corpus inventory

- enumerate accessible sources;
- preserve source IDs, locations, owners, timestamps, and permissions;
- hash and deduplicate exact or near-duplicate versions;
- record collection completeness and failures.

### 2. Per-document extraction

A strong LLM extracts atomic claims, decisions, entities, dates, scopes, owners, explicit dependencies, and unresolved questions. Every extraction retains an exact source locator.

### 3. Consolidation

Within each project and feature:

- merge equivalent statements without losing evidence;
- separate statements whose scope or validity differs;
- distinguish historical from current decisions;
- identify contradictions and possible supersession;
- propose relationships.

Cross-project checks then inspect shared policies, platforms, APIs, schemas, metrics, and operational processes.

### 4. Human verification

The primary owner reviews each proposed claim and decision. The interface must show:

- proposed object;
- original evidence;
- scope and validity;
- duplicates and conflicts;
- proposed relationships;
- likely downstream impact.

Available actions:

- verify;
- edit and verify;
- reject;
- mark duplicate;
- mark outdated or superseded;
- request another owner;
- leave unresolved.

### 5. Baseline publication

Only verified objects enter the canonical wiki. Unresolved and conflicting objects remain queryable with clear status but cannot silently drive generated requirements.

## Quality gates

- no claim without provenance;
- no verified decision without authority and date when discoverable;
- no hidden conflict resolution;
- no summary treated as canonical;
- no relationship promoted to blocking solely by LLM inference;
- no permission expansion during refinement.
