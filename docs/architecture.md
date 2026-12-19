# Architecture

## Logical architecture

```mermaid
flowchart TD
    A[Internal raw sources] --> B[Inventory permissions deduplication]
    B --> C[LLM extraction]
    C --> D[Consolidation conflict and relation analysis]
    D --> E[Human verification]
    E --> F[Verified document wiki]
    G[Source code tests configuration] --> H[Code knowledge graph]
    F --> I[Unified knowledge graph]
    H --> I
    I --> J[PRD skills and agents]
    I --> K[Impact checks]
    J --> L[Evaluation hub]
    K --> L
```

## Shared platform services

- identity and source-permission synchronization;
- immutable source snapshots and provenance locators;
- full-text and metadata indexes;
- entity registry and stable object IDs;
- explicit relationship store;
- change-dimension classifier;
- impact traversal and enforcement rules;
- artifact versioning;
- evaluation orchestration and scorecards;
- audit logging.

## Document Hub

The Document Hub performs semantic refinement:

```text
source inventory
  -> per-document atomic extraction
  -> project/feature consolidation
  -> cross-source conflict detection
  -> relationship proposal
  -> human verification
  -> canonical publication
```

The system processes the permitted corpus in batches. It must not imply that one model invocation reads the entire enterprise corpus.

## Codebase Hub

Source code is canonical for implemented behavior, but not necessarily for business intent. The hub derives addressable nodes for repositories, services, modules, APIs, schemas, events, configuration, functions, classes, and tests.

Static analysis and deterministic parsing should establish observable code relationships. LLM inference supplements these relationships but does not replace them.

## Vectorless retrieval

Allowed mechanisms:

- source-native search;
- full-text/BM25 and exact phrase search;
- structured metadata and entity indexes;
- stable IDs and references;
- graph traversal;
- file path, symbol, import, call, API, and schema analysis;
- iterative LLM search and reading.

Embeddings and vector databases are out of scope for the baseline architecture.
