# ADR-003 — NIM Provider and Processing Model

- **ID:** DR-AI-01
- **Title:** NIM provider and processing model
- **Status:** PENDING OPERATOR ENTRY

## Context

NIM may clarify, extract candidate facts, explain, and translate, but it cannot decide law or change Engine-owned fields. Any external provider creates security, privacy, reliability, cost, and governance dependencies that application log settings do not control.

## Constraints

Deterministic service and rendering must remain available. External calls may not begin without an approved provider record covering model, processing location, retention, training use, subprocessors, deletion, confidentiality, timeout, retry, breaker, fallback, evaluation, and incident response. Sensitive free text is not logged by default.

## Options considered

1. Safe default: deterministic-only with no external model calls.
2. Approved hosted provider under a reviewed processing contract.
3. Approved self-hosted model with equivalent operational and evaluation controls.
4. Provider abstraction with every provider separately approved.

## Decision

PENDING OPERATOR ENTRY

## Consequences

External model calls and public NIM traffic remain blocked. P11 may build and verify deterministic fallback and provider-disabled behavior. No option grants AI decision authority or corpus authorship.

## Rejected alternatives

PENDING OPERATOR ENTRY

## Migration impact

No provider integration or data migration is authorized. A later implementation must be additive, server-side, configuration-controlled, and compatible with deterministic-only operation.

## Rollback

Disable external calls, revoke provider credentials, open the breaker, preserve safe audit evidence, and serve deterministic fallback without changing assessment results.

## Security impact

Requires secret isolation, egress control, input/output validation, bounded retries, breaker metrics, safe logs, provider incident handling, and abuse/cost controls.

## Privacy impact

Requires approved purpose, minimization, location, retention, training-use, subprocessors, deletion, cross-border transfer, notice, and incident terms aligned with DR-PRIV-01.

## Operational impact

Requires provider SLOs, timeouts, retry policy, bounded metrics, evaluation suites, degraded-mode runbook, cost monitoring, and substitution/exit procedure.

## Continental-scale consequence

Provider governance and deterministic fallback must be reusable across languages and jurisdictions without allowing a model to create legal scope, authoritative facts, or regional decision forks.

## Review trigger

Before an external AI call; provider, model, location, retention, training-use, or subprocessor change; material evaluation regression; or provider incident.

## Owners

- **Accountable owner roles:** PENDING OPERATOR ENTRY
- **Required reviewer roles:** PENDING OPERATOR ENTRY

## Dated operator approval

- **Operator decision:** PENDING OPERATOR ENTRY
- **Approved by:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Approval evidence:** PENDING OPERATOR ENTRY
