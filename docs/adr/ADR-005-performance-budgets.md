# ADR-005 — Performance and Reliability Budgets

- **ID:** DR-NFR-01
- **Title:** Falsifiable performance and reliability budgets
- **Status:** PENDING OPERATOR ENTRY

## Context

P16 requires release-blocking, current-candidate load evidence. The operator must define p95 latency by route class, an error ceiling, and exact 10-concurrency and 100-concurrency thresholds. Codex must not invent or silently inherit numeric acceptance values.

## Constraints

Budgets must identify route classes, environment, workload, concurrency, request counts, data set, measurement window, success/error definitions, absolute and regression thresholds, evidence freshness, and baseline replacement rules. No budget may weaken deterministic, security, privacy, provenance, or fail-closed gates.

## Options considered

PENDING OPERATOR ENTRY. The operator must supply falsifiable alternatives and numeric values; this ADR intentionally proposes none.

## Decision

PENDING OPERATOR ENTRY

## Consequences

P16 remains blocked and any numeric gate fails closed until approval. Historical measurements may inform operator review but are not converted here into approved targets.

## Rejected alternatives

PENDING OPERATOR ENTRY

## Migration impact

No load harness, baseline, CI, configuration, or dependency change is authorized. Approved values later require versioned configuration, documentation, and exact-candidate evidence.

## Rollback

Revert to the last operator-approved budget and baseline only through a documented, reviewed change. If no approved budget exists, fail the release gate rather than adopting a convenient baseline.

## Security impact

The budget must include abuse and dependency-degradation behavior and must not reward bypassing authentication, authorization, validation, or rate limits.

## Privacy impact

Load data and telemetry must avoid personal or sensitive free text and follow an approved retention and access policy.

## Operational impact

Approval must define measurement ownership, environment parity, monitoring, capacity review, baseline replacement, incident thresholds, and runbook action.

## Continental-scale consequence

Route-class budgets should be workload-based and region-neutral, allowing measured capacity planning without implying coverage expansion or uniform network conditions.

## Review trigger

Before P16; after a deliberate workload, topology, dependency, or environment change; or when observed capacity invalidates an approved budget.

## Owners

- **Accountable owner roles:** PENDING OPERATOR ENTRY
- **Required reviewer roles:** PENDING OPERATOR ENTRY

## Dated operator approval

- **Operator decision:** PENDING OPERATOR ENTRY
- **Approved by:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Approval evidence:** PENDING OPERATOR ENTRY
