# ADR-002 — Privacy, Retention, and Residency

- **ID:** DR-PRIV-01
- **Title:** Privacy, retention, and residency
- **Status:** PENDING OPERATOR ENTRY

## Context

Assessment facts, declared documents, NIM input, session/IP data, audit records, and future Trade Records may contain personal or commercially sensitive information. Production processing requires jurisdiction-specific purpose, role, retention, residency, transfer, notice, and data-subject decisions aligned with deployed controls.

## Constraints

No real or production personal data is accepted by default. Collection must be minimized and purpose-bound. Immutable decision/audit evidence needs an explicit lawful retention and deletion-exception model. Provider-side retention is not controlled by application logging settings.

## Options considered

1. Safe default: synthetic or non-personal local data only; no production-sensitive processing.
2. Jurisdiction-specific schedules and deployments.
3. One approved restrictive schedule where lawful across the intended deployment.
4. Residency-constrained deployments with documented transfer and subprocessor controls.

## Decision

PENDING OPERATOR ENTRY

## Consequences

Real personal data and P17 remain blocked. Approval must specify data classes, purpose/basis, controller/processor roles, access, correction, export, deletion, legal hold, backups, notices, incidents, transfers, and each applicable jurisdiction.

## Rejected alternatives

PENDING OPERATOR ENTRY

## Migration impact

No data migration or backfill is authorized. Any approved schedule requires schema, policy, notice, control, and deletion/retention migration plans that preserve frozen legal decisions.

## Rollback

Stop collection and production processing, revoke access, and execute the approved export/deletion/retention procedure without rewriting protected history.

## Security impact

Requires encryption, least privilege, access reviews, incident response, backup controls, audit protection, and verified deletion boundaries.

## Privacy impact

This is the governing privacy decision for minimization, purpose, lawful basis, retention, correction, deletion, export, residency, transfer, subprocessors, and notices.

## Operational impact

Requires policy-control reconciliation, data inventories, response procedures, backup lifecycle evidence, provider records, monitoring, and owner review.

## Continental-scale consequence

The schedule must support jurisdiction-aware governance through one canonical model, without claiming continental legal coverage or creating regional schema forks.

## Review trigger

Before real personal data, P17, a new data class/purpose/processor/jurisdiction, or any retention, deletion, residency, or transfer change.

## Owners

- **Accountable owner roles:** PENDING OPERATOR ENTRY
- **Required reviewer roles:** PENDING OPERATOR ENTRY

## Dated operator approval

- **Operator decision:** PENDING OPERATOR ENTRY
- **Approved by:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Approval evidence:** PENDING OPERATOR ENTRY
