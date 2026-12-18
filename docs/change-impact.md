# Change-impact checks

## Change proposal

Every material modification is represented as a structured proposal containing:

- subject;
- before and after states;
- changed dimensions;
- rationale;
- proposer;
- affected scope;
- proposed effective date.

Examples of dimensions include eligibility, pricing, user flow, API contract, data retention, SLA, operational ownership, metric definition, and rollout.

## Impact algorithm

1. Identify the changed knowledge objects and dimensions.
2. Traverse declared and rule-enforced relationships.
3. Add observed and inferred relationships as warnings.
4. Produce an impact manifest.
5. Require a disposition for each blocking target.
6. Run consistency checks and relevant evaluations.
7. Publish or merge only when gates pass.

## Required dispositions

- `updated`
- `reviewed_no_change` with rationale and reviewer
- `exception_approved` with approver and expiry
- `pending`

Any blocking target left `pending` prevents publication or merge.

## Typical Feature A impact

```text
Feature A claim or decision
  -> dependent claims and decisions
  -> generated summaries
  -> PRD and acceptance criteria
  -> operational process and FAQ
  -> KPI and analytics definitions
  -> API, schema, configuration, and code
  -> tests and regression suites
  -> skills and agents using the feature
```

## Bidirectional checks

- Wiki or PRD change: inspect implementation, tests, operations, metrics, and skills.
- Code change: inspect requirements, API documentation, tests, analytics, policies, and customer communication.
- Test change: inspect covered acceptance criteria and requirement status.

The system guarantees review of declared critical relationships. It must communicate uncertainty for inferred or unregistered dependencies.
