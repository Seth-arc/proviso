# ADR-001 — Identity and Session Model

- **ID:** DR-ID-01
- **Title:** Identity and session model
- **Status:** PENDING OPERATOR ENTRY

## Context

Browser users need server-enforced ownership before recorded assessments can be retrieved. Possession of an evaluation identifier is not authorization, and the documentary greenfield has no proven public identity, tenancy, consent, recovery, or session implementation.

## Constraints

Machine `/api/v1/` and browser `/web/api/` trust boundaries remain separate. Browser secrets are prohibited. Sessions must address secure HttpOnly SameSite cookies, CSRF, fixation, rotation, expiry, revocation, recovery, shared devices, object ownership, and audit. Identity/KYC expansion requires a separate approved scope.

## Options considered

1. Safe default: anonymous assessment without personal identifiers, durable ownership, or cross-session retrieval.
2. Opaque, bounded first-party browser session for assessment ownership.
3. First-party accounts with an approved session and recovery model.
4. An approved external identity provider and separately governed limited participation.

## Decision

PENDING OPERATOR ENTRY

## Consequences

P9 ownership and P12 retrieval remain blocked. The safe default permits no claim of public-user authentication and no identifier-based access. A future choice must define authorization and lifecycle tests before implementation.

## Rejected alternatives

PENDING OPERATOR ENTRY

## Migration impact

No migration is authorized. A selected model must use additive, compatibility-reviewed changes and must not relabel or expose historical records.

## Rollback

Disable durable retrieval and return to anonymous, non-identifying assessment. Preserve audit/history according to the approved privacy schedule; never bypass ownership checks.

## Security impact

This decision owns authentication, session lifecycle, CSRF, fixation, recovery, revocation, object authorization, rate-limit identity, and break-glass implications. UUID entropy is never a control.

## Privacy impact

The choice determines identifier minimization, device/session data, recovery data, retention, deletion, and notice. DR-PRIV-01 must agree before production personal data.

## Operational impact

Requires session monitoring, denial metrics, key rotation, incident response, support/recovery procedures, and tested expiry/revocation behavior.

## Continental-scale consequence

The model must remain jurisdiction-aware and region-neutral without creating regional schema forks or authorizing new countries, tenants, or identity data.

## Review trigger

Before P9 ownership, P12 retrieval, public identity, identity-provider adoption, or a material session/ownership change.

## Owners

- **Accountable owner roles:** PENDING OPERATOR ENTRY
- **Required reviewer roles:** PENDING OPERATOR ENTRY

## Dated operator approval

- **Operator decision:** PENDING OPERATOR ENTRY
- **Approved by:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Approval evidence:** PENDING OPERATOR ENTRY
