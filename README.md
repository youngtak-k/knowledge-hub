# Knowledge Hub

Knowledge Hub is an enterprise knowledge system that turns internal raw sources into a verified, change-aware wiki and connects that knowledge to the codebase.

It is not a vector-search or chatbot project. Its core is:

1. strong-LLM refinement from raw sources into atomic claims and decisions;
2. human verification of the initial wiki;
3. explicit relationships between knowledge objects;
4. deterministic impact checks when knowledge or code changes; and
5. continuous evaluation of documents, skills, agents, and code.

## Open core

We’re building Knowledge Hub around an open core that teams can inspect, test and extend. The public schemas and examples let you explore how a product decision connects to requirements, code and tests. As the research progresses, we plan to publish a reference implementation and reproducible benchmarks.

## Enterprise

Knowledge Hub Enterprise builds on the open core through proprietary research and development, with a focus on organizational complexity, intelligence, and scale.

## Product surfaces

Product Managers (PdM), Project Managers (PjM), Business Analysts (BA), Designers, Ops Managers, Engineers and QA use the same two hubs. Project management is a workflow shared by these users. A PjM can trace a changed decision to delivery dependencies and record the revised plan in [the task workspace](docs/project-workspace.md).

### Document Hub

- Ingests permitted internal sources.
- Builds a canonical wiki of verified claims and decisions.
- Produces summaries and PRDs as derived artifacts.
- Detects conflicts, superseded knowledge, and stale downstream documents.
- Blocks publication while required impact reviews remain unresolved.
- Uses daily and weekly operating cadences to keep the wiki current.

### Codebase Hub

Engineers and QA maintain implementation and test evidence. Other users can follow links to permitted evidence.

- Treats source code, tests, and configuration as canonical.
- Extracts code symbols and dependency relationships.
- Connects requirements, acceptance criteria, tests, and implementation.
- Triggers an appropriate evaluation plan on every code change.

## Core loop

```text
Raw sources
  -> corpus inventory and permissions
  -> claim/decision extraction
  -> consolidation and relationship classification
  -> human verification
  -> verified wiki
  -> PRD / skill / agent / code
  -> impact analysis and evaluation
  -> approved change
```

## Retrieval policy

The initial design deliberately excludes embeddings and vector databases.

Knowledge access uses source-native search, full-text/BM25 search, exact identifiers, metadata, entity indexes, graph traversal, code-symbol analysis, and iterative LLM reading.

### Deterministic hop search (proposed)

Given a stable ID, revision, access scope, edge types, direction and hop limit, traverse declared links breadth-first. Check access before expanding each node. Visit each ID once, sort ties by ID and return the shortest path with its relationship labels. Derive reverse links from the same records. Only verified or rule-approved dependencies can block a change.

## Repository map

- [Product definition](docs/product-definition.md)
- [Architecture](docs/architecture.md)
- [Knowledge model](docs/knowledge-model.md)
- [Initial wiki pipeline](docs/initial-wiki-pipeline.md)
- [Change-impact checks](docs/change-impact.md)
- [Knowledge operations](docs/operations.md)
- [Change history](docs/change-history.md)
- [Project workspace](docs/project-workspace.md)
- [Evaluation system](docs/evaluation.md)
- [Roadmap](docs/roadmap.md)
- [Feature A example](examples/feature-a/knowledge.yaml)
- [Knowledge change ledger](history/README.md)
- [Task workspace](work/README.md)
- [Machine-readable schemas](schemas)

## Current status

Architecture baseline. No production implementation has been selected yet.
