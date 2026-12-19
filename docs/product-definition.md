# Product definition

## Problem

Enterprise knowledge is fragmented across documents, chats, tickets, meetings, and source code. Conventional RAG can retrieve relevant passages, but retrieval quality alone does not establish which statements are current, authoritative, mutually consistent, or affected by a proposed change.

## Product thesis

Knowledge quality is driven primarily by the quality of raw-source refinement, human verification, explicit dependency modeling, and continuous evaluation.

Knowledge Hub therefore manages knowledge as versioned objects rather than as chunks in a vector database.

## Primary users

| Role | Main responsibilities |
| --- | --- |
| Product Manager / Business Analyst | Verify claims and decisions, propose feature changes, generate and approve PRDs |
| Operations Manager | Own wiki freshness cadence; use daily and weekly meetings to capture, route, and close knowledge updates; validate operational rules and exceptions |
| Project Manager | Manage delivery plans, risks, dependencies, status, and task artifacts outside the canonical wiki |
| QA | Convert requirements into acceptance criteria, maintain traceability, determine regression scope |
| Designer | Maintain research, flows, prototypes, and design-delivery artifacts outside the wiki; connect durable decisions back to it |
| Engineer | Implement requirements and review code impact |
| Knowledge owner | Resolve conflicts and approve authoritative knowledge |

## Knowledge boundary

The wiki contains durable organizational knowledge: verified claims, decisions, policies, requirements, and their relationships.

Temporary or task-specific work products belong under `work/<task-id>/`, including analyses, financial projections, delivery plans, design exploration, QA working notes, and intermediate reports. If a work product produces a durable claim or decision, that result is proposed back into the wiki with provenance.

## Canonical hierarchy

1. **Raw source:** evidence with original permissions and history.
2. **Verified claim or decision:** canonical organizational knowledge.
3. **Summary:** regenerated view over claims and decisions.
4. **PRD:** purpose-specific projection of verified knowledge.
5. **Skill or agent:** versioned execution logic using verified knowledge.
6. **Code and tests:** canonical implementation and executable verification.

## Success criteria

- Critical claims and decisions retain valid provenance.
- Feature changes identify all known critical downstream impacts.
- Users can distinguish verified, proposed, conflicting, stale, and superseded knowledge.
- PRDs are traceable to verified knowledge.
- Requirements, tests, and implementation are connected.
- Evaluation prevents measurable regressions.
- Permission leakage is zero.
