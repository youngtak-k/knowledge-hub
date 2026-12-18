# Project workspace

## Boundary

The wiki stores durable, verified organizational knowledge. The `work/` tree stores task-specific work products used to discover, analyze, design, coordinate, or validate that knowledge.

Examples that belong in `work/`:

- financial projections and business cases;
- project plans, schedules, risks, and status reports;
- BA analysis and process mapping;
- product discovery and option analysis;
- design research, flows, prototypes, and handoff notes;
- QA exploratory notes, test plans, and temporary result sets;
- operations checklists and migration plans.

A work artifact is not canonical merely because it is polished or approved for a task.

## Task layout

```text
work/
  <task-id>/
    metadata.yaml
    README.md
    inputs/
    analysis/
    outputs/
    reviews/
    handoff/
```

Teams may omit empty subdirectories.

## Promotion to the wiki

If work produces a durable claim or decision:

1. create a proposed knowledge object;
2. reference the exact work artifact and raw evidence;
3. assign an owner;
4. run duplicate, conflict, and relationship analysis;
5. verify it through the normal wiki workflow;
6. link the accepted knowledge object back to the work item.

The work folder remains the project record; the verified object becomes canonical knowledge.

## Roles

| Role | Typical work artifacts |
| --- | --- |
| Product Manager / BA | discovery, options, business cases, financial projections |
| Project Manager | plan, dependencies, risks, status, handoff |
| Operations Manager | rollout, runbook drafts, cadence reports, issue analysis |
| QA | test plans, exploratory evidence, regression scope |
| Designer | research, journeys, flows, prototypes, handoff |
| Engineer | implementation plan, migration notes, technical investigation |

## Lifecycle

Task folders use `planned`, `active`, `blocked`, `review`, `done`, or `cancelled`. Completion does not delete the folder. Retention follows enterprise policy.
