# Reference patterns

## jha0313/second-brain-eval-kit

Useful patterns:

- isolate trials;
- compare baseline and skill versions;
- combine deterministic checks with model judges;
- freeze suites before execution;
- preserve evidence and scorecards;
- separate freshness from correctness.

KH adopts the pattern, not its code or reported effectiveness. It requires domain-specific cases for wiki extraction, impact recall, PRDs, skills, agents, and code.

## jha0313/skills_repo

The repository is MIT licensed. KH currently references design patterns rather than copying implementation.

### Patterns to adopt

1. **Separate eval authoring from eval execution.** Define observable contracts and failure modes before changing a skill or agent.
2. **Use deterministic code for deterministic work.** Counting, schema validation, diffing, routing, and placement belong in code; semantic judgment belongs to models or people.
3. **Evidence gates.** Schema validation, a test pass, or an LLM score must not be overstated as real-world correctness.
4. **Frozen before/after comparison.** Compare versions only with the same cases, evaluator, model, start state, and thresholds.
5. **Critical criteria.** A critical failure overrides aggregate quality scores.
6. **GATE versus VERIFY.** Fast deterministic checks and independent behavioral verification are separate layers.
7. **Natural routing cases.** Skill evals should test ordinary user requests, not only explicit skill invocation.
8. **Risk-aware review rules.** Review requirements should be grounded in actual repository paths, tests, and sensitive domains.
9. **Task orchestration with evidence.** Status is based on artifacts and observed results, not agent claims.
10. **Short skills, deep support files.** Keep the entry instruction focused and place detailed references, scripts, fixtures, and evals beside it.

### Possible KH adaptations

- `eval-writer` pattern -> create KH eval specifications before changing PRD/skill/agent generators;
- `skill-evaluator` pattern -> isolated, evidence-backed skill and agent trials;
- `pr-review-lite` pattern -> `KNOWLEDGE_REVIEW.md` and change-risk rules;
- `workflow-orchestrator` pattern -> task lifecycle under `work/`;
- `ai-readiness-cartography` pattern -> future KH readiness audit, treated as a heuristic rather than proof.

### Attribution

- https://github.com/jha0313/second-brain-eval-kit
- https://github.com/jha0313/skills_repo

If implementation code is copied or adapted, preserve the relevant MIT copyright and license notice.
