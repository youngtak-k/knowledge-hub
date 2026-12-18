# Knowledge operations

## Purpose

Knowledge freshness is an operating process, not a one-time ingestion job. The Operations Manager owns the cadence, queues, service levels, and evidence that keep the wiki aligned with actual work.

## Responsibilities

The Operations Manager:

- maintains daily and weekly knowledge-review cadences;
- ensures meeting outputs are captured from permitted raw sources;
- routes proposed claims and decisions to the right owner;
- tracks stale, conflicting, unresolved, and unowned knowledge;
- follows up until blocking updates are verified or explicitly rejected;
- publishes freshness and backlog metrics;
- manages exceptions without silently weakening the audit trail.

The Product Manager or designated knowledge owner remains accountable for the meaning and approval of product claims and decisions.

## Daily cadence

After daily meetings or operational reviews:

1. ingest or link the meeting artifact;
2. extract proposed claims, decisions, questions, and action items;
3. compare them with the current wiki;
4. route proposed knowledge changes to owners;
5. record urgent impact manifests;
6. close, defer, or escalate the daily queue.

A daily meeting does not automatically change canonical knowledge. It produces proposals with provenance.

## Weekly cadence

The weekly review covers:

- proposed claims and decisions awaiting verification;
- conflicts and supersession candidates;
- stale summaries, PRDs, runbooks, FAQs, tests, and code links;
- impact manifests with pending dispositions;
- knowledge without an owner;
- failed or skipped evaluation runs;
- upcoming projects likely to change shared knowledge.

## Suggested service levels

| Queue | Target |
| --- | --- |
| Critical product or policy change | Same business day |
| Blocking decision awaiting verification | 2 business days |
| Routine claim verification | 5 business days |
| Stale derived artifact | Before next publication or release |
| Unowned knowledge | Assign in the next weekly review |

Service levels are policy defaults and may be configured per organization.

## Metrics

- verified knowledge freshness by domain;
- median proposal-to-verification time;
- unresolved conflict age;
- overdue impact dispositions;
- stale derived artifacts;
- unowned canonical objects;
- source ingestion failures;
- eval failure and waiver rate.

Metrics measure process health. They do not by themselves prove that knowledge is correct.
