# ADR-007 — Licensing

- **ID:** DR-LIC-01
- **Title:** Repository and schema licensing
- **Status:**  Approved

## Context

Proviso distinguishes potentially public, interoperable Trade Record contracts from proprietary corpus, assurance logic, workflow mappings, remediation, evidence intelligence, integrations, and outcomes intelligence. No licence may be inferred from repository visibility.

## Constraints

The safe default is proprietary and all rights reserved. Possible open licensing of schemas is a separate deferred decision. Source and corpus rights remain source-specific. Licensing cannot authorize disclosure of secrets, personal/commercial data, legal corpus, or proprietary assurance logic.

## Options considered

1. Safe default: proprietary/all rights reserved for the entire repository.
2. An operator-approved repository-wide licence.
3. Proprietary product with a separately approved open licence limited to publicly specifiable schemas.

## Decision

Proviso remains proprietary and all rights reserved. Possible Apache 2.0 licensing of publicly specifiable schemas is deferred to a separate legal and commercial review.

## Consequences

P1 licence finalization and all open-source, standards-publication, and redistribution claims remain blocked. The safe default grants no publication or reuse permission.

## Rejected alternatives

Repository-wide open-source licensing is rejected for the current build. Immediate open licensing of `schemas/` is deferred pending separate legal and commercial review.

## Migration impact

No file headers, licence files, notices, dependency policy, corpus rights, or publication artifacts are changed in P0. A later choice must identify compatibility and attribution obligations.

## Rollback

Withdraw only material lawfully published under reversible terms; acknowledge that an irrevocable open licence may not be retractable. This risk must be resolved before approval.

## Security impact

Licence selection does not permit disclosure of credentials, vulnerabilities, sensitive configuration, or proprietary operational controls.

## Privacy impact

Licence selection does not permit publication or redistribution of personal, transaction, institution, telemetry, or commercially sensitive data.

## Operational impact

Requires ownership verification, contribution policy, dependency-licence review, notices, release packaging, and a process for external contributions and claims.

## Continental-scale consequence

A separately governed schema licence could support interoperability across regions while proprietary assurance assets remain protected; it cannot imply standards adoption or assessment coverage.

## Review trigger

Before P1 licence creation, external distribution, standards publication, accepting external contributions, or creating/open licensing the schemas directory.

## Owners

- **Accountable owner roles:** Sethu Nguna, Project Owner
- **Required reviewer roles:** Sethu Nguna, acting as Product Owner and Legal/Corpus Steward

## Dated operator approval

- **Operator decision:** Proprietary and all rights reserved; possible Apache 2.0 licensing of `schemas/` is deferred.
- **Approved by:** Sethu Nguna
- **Approval date:** 2026-07-12
- **Approval evidence:** Operator entry in `DECISIONS.md` under `DR-LIC-01`, dated 2026-07-12
