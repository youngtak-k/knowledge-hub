# Evaluation system

## Principle

Every PRD, skill, agent, and code change triggers an evaluation plan. Triggering evaluation does not mean running every expensive test; the orchestrator selects the deterministic and model-based suites required by the affected scope.

## Evaluation lifecycle

```text
artifact change
  -> diff and impact analysis
  -> suite selection
  -> isolated trials
  -> deterministic hard checks
  -> model judges where needed
  -> scorecard and regression comparison
  -> approve, warn, or block
```

## Wiki evaluation

- source fidelity;
- claim and decision extraction recall;
- unsupported statement rate;
- provenance correctness;
- duplicate consolidation;
- contradiction and supersession detection;
- scope and validity accuracy;
- relationship precision and critical-relation recall;
- permission leakage.

## Impact evaluation

Primary metrics:

- critical-impact recall;
- missed blocker rate;
- false blocker rate;
- correct `reviewed_no_change` judgments;
- graph traversal completeness;
- time required to clear an impact manifest.

Critical-impact recall takes precedence, but excessive false blockers are also a product failure because users will bypass the system.

## PRD evaluation

- use of verified knowledge only;
- requirement coverage;
- traceability to claims and decisions;
- unsupported requirement rate;
- ambiguity and testability;
- acceptance-criteria quality;
- inclusion of policy, operations, analytics, and QA impact.

## Skill and agent evaluation

- task completion;
- tool-use correctness;
- knowledge selection;
- citation and provenance correctness;
- hallucination;
- schema compliance;
- latency and cost;
- stability across repeated trials;
- regression against the approved version.

## Code evaluation

Every commit or pull request starts an evaluation plan.

Always run applicable fast checks:

- build, type, lint, and deterministic tests;
- dependency and contract checks;
- requirement-code-test traceability;
- stale-document detection;
- permission, security, and schema checks.

Select scope-dependent suites:

- feature regression;
- PRD-to-implementation review;
- API behavior evaluation;
- QA scenario evaluation;
- LLM-assisted code review;
- past-incident regression;
- skill/agent integration tests.

## Harness requirements

The evaluation harness should support:

- baseline versus version comparisons;
- frozen suites and held-out cases;
- isolated repeated trials;
- deterministic graders;
- multiple independent model judgments when subjective grading is unavoidable;
- failure labels;
- cost accounting;
- machine-readable and human-readable scorecards.

The public second-brain-eval-kit is a reference implementation pattern, not proof that a particular skill version improves quality. KH requires its own task-specific suites and statistical power.
