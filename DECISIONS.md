# Proviso Operator Decision Register

**Register status:** Pre-Milestone A governance record  
**Authority:** Only the operator may decide to complete decision, rationale, owner, or approval fields.  
**Mutation rule:** Append new entries or append dated supersession notes. Do not rewrite or delete prior decisions.

Safe defaults below are reversible, fail-closed controls. They are not approvals and do not authorize implementation, production processing, deployment, or scope expansion.

## DR-ID-01 — Identity and session model

- **Decision ID:** DR-ID-01
- **Question:** What identity, session, ownership, recovery, expiry, revocation, CSRF, shared-device, and limited-participation model governs browser users?
- **Status:** PENDING OPERATOR ENTRY
- **Safe default:** Anonymous assessment only, with no personal identifiers, durable user ownership, or cross-session retrieval.
- **Prompts blocked:** P9 ownership and P12 retrieval. Public identity, durable retrieval, and production user records remain blocked.
- **Options considered:** Opaque bounded browser session without identity; first-party account and session model; approved external identity provider; separately governed limited-participation model.
- **Operator decision:** PENDING OPERATOR ENTRY
- **Rationale:** PENDING OPERATOR ENTRY
- **Owner roles:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Review trigger:** Before P9 ownership work, P12 retrieval, public identity, identity-provider adoption, or any change to session/object-ownership semantics.
- **Linked ADR:** `docs/adr/ADR-001-identity-session.md`
- **Security impact:** Defines authentication, session, CSRF, fixation, recovery, revocation, and object-authorization boundaries.
- **Privacy impact:** Determines whether identifiers are collected and how shared-device and recovery risks are controlled.
- **Corpus impact:** None.
- **Release impact:** Blocks the named browser ownership and retrieval capabilities; does not authorize public beta.

## DR-PRIV-01 — Privacy, retention, and residency

- **Decision ID:** DR-PRIV-01
- **Question:** What lawful-purpose, role, minimization, retention, deletion, correction, export, immutable-audit, transfer, residency, subprocessor, and notice rules govern each data class and jurisdiction?
- **Status:** PENDING OPERATOR ENTRY
- **Safe default:** No real or production personal data and no production-sensitive data processing.
- **Prompts blocked:** Real personal data and P17 production deployment.
- **Options considered:** Jurisdiction-specific deployment schedule; a single approved restrictive schedule where lawful; residency-constrained deployments; continued synthetic/non-personal operation only.
- **Operator decision:** PENDING OPERATOR ENTRY
- **Rationale:** PENDING OPERATOR ENTRY
- **Owner roles:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Review trigger:** Before collecting real personal data, changing retention or deletion, adding a processor, transferring data across borders, or executing P17.
- **Linked ADR:** `docs/adr/ADR-002-privacy-retention-residency.md`
- **Security impact:** Requires access, encryption, incident, backup, and deletion controls to match the approved schedule.
- **Privacy impact:** Governs all personal and commercially sensitive processing and data-subject procedures.
- **Corpus impact:** Legal corpus remains separately governed and immutable; no personal data is introduced into corpus artifacts.
- **Release impact:** Blocks production personal data and P17 until operator approval and deployed-control evidence exist.

## DR-AI-01 — NIM provider and processing model

- **Decision ID:** DR-AI-01
- **Question:** Which provider, model, processing location, retention, training-use, subprocessors, timeout, retry, breaker, fallback, evaluation, and incident-response contract may support NIM?
- **Status:** PENDING OPERATOR ENTRY
- **Safe default:** Deterministic-only operation with no external model calls.
- **Prompts blocked:** External model calls and public NIM traffic. P11 deterministic fallback work is not blocked.
- **Options considered:** Deterministic-only; approved hosted provider under a processing contract; approved self-hosted model; provider abstraction with separately approved providers.
- **Operator decision:** PENDING OPERATOR ENTRY
- **Rationale:** PENDING OPERATOR ENTRY
- **Owner roles:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Review trigger:** Before any external AI call, provider/model change, processing-location change, retention/training-use change, or material evaluation failure.
- **Linked ADR:** `docs/adr/ADR-003-nim-provider.md`
- **Security impact:** Controls data egress, credentials, bounded retries, breaker behavior, provider incidents, and safe logging.
- **Privacy impact:** Requires approved purpose, data minimization, location, retention, training-use, subprocessor, deletion, and incident terms.
- **Corpus impact:** AI cannot author, promote, or modify authoritative corpus.
- **Release impact:** External/public AI remains blocked; deterministic service and P11 fallback remain permitted by their own gates.

## DR-EVID-01 — Evidence boundary

- **Decision ID:** DR-EVID-01
- **Question:** Does Proviso remain manifest-only, or may a separately designed evidence-file storage, scanning, extraction, and verification boundary be introduced?
- **Status:** PENDING OPERATOR ENTRY
- **Safe default:** Manifest-only evidence declarations; no raw file storage, upload, OCR, malware scanning, extraction, or document verification.
- **Prompts blocked:** All raw evidence-file, OCR, extraction, scanning, storage, and document-verification work.
- **Options considered:** Manifest-only; externally held documents referenced through approved metadata; a future Proviso-managed evidence service under a new approved architecture and security/privacy design.
- **Operator decision:** PENDING OPERATOR ENTRY
- **Rationale:** PENDING OPERATOR ENTRY
- **Owner roles:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Review trigger:** Any proposal to upload, store, scan, extract, compare, verify, share, retain, or place a legal hold on raw evidence files.
- **Linked ADR:** `docs/adr/ADR-004-evidence-boundary.md`
- **Security impact:** Avoids an unapproved high-risk file-processing and malware boundary.
- **Privacy impact:** Avoids unapproved collection and retention of document contents and embedded personal data.
- **Corpus impact:** Evidence files cannot be used as an implicit corpus-ingestion path.
- **Release impact:** Manifest-based readiness may proceed through later approved prompts; file capabilities remain out of scope.

## DR-NFR-01 — Falsifiable performance and reliability budgets

- **Decision ID:** DR-NFR-01
- **Question:** What operator-supplied p95 latency budget applies to each route class, what error ceiling applies, and what exact 10-concurrency and 100-concurrency thresholds are release-blocking?
- **Status:** PENDING OPERATOR ENTRY
- **Safe default:** No numeric budget is inferred; performance and release gates that require these values fail closed.
- **Prompts blocked:** P16 load and release gates.
- **Options considered:** PENDING OPERATOR ENTRY; the operator must supply falsifiable route classes, environments, workloads, thresholds, measurement windows, and evidence rules.
- **Operator decision:** PENDING OPERATOR ENTRY
- **Rationale:** PENDING OPERATOR ENTRY
- **Owner roles:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Review trigger:** Before P16, after a deliberate workload/environment change, or when observed capacity invalidates an approved budget.
- **Linked ADR:** `docs/adr/ADR-005-performance-budgets.md`
- **Security impact:** Budgets must include abuse resistance and must not encourage bypassing security controls.
- **Privacy impact:** Measurements must exclude sensitive free text and use an approved telemetry retention policy.
- **Corpus impact:** No threshold may weaken corpus validation or fail-closed assessment behavior.
- **Release impact:** P16 is blocked until falsifiable values and evidence rules are operator-approved.

## DR-FRAME-01 — Framework confirmation

- **Decision ID:** DR-FRAME-01
- **Question:** Do FastAPI and Alembic remain the application and migration framework choices?
- **Status:** PENDING OPERATOR ENTRY
- **Safe default:** FastAPI and Alembic stand; no framework replacement or application scaffolding is authorized by this default.
- **Prompts blocked:** P1 application scaffolding until the operator records the framework decision.
- **Options considered:** Confirm FastAPI and Alembic; choose another framework through an approved architecture decision with migration, security, operational, and rollback analysis.
- **Operator decision:** PENDING OPERATOR ENTRY
- **Rationale:** PENDING OPERATOR ENTRY
- **Owner roles:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Review trigger:** Before P1 or any proposal to replace the API or migration framework.
- **Linked ADR:** `docs/adr/ADR-006-framework-confirmation.md`
- **Security impact:** Framework security maintenance, validation, migration execution, and dependency controls require review.
- **Privacy impact:** No direct data-processing authorization follows from framework selection.
- **Corpus impact:** Framework choice cannot alter corpus authority, promotion, or deterministic semantics.
- **Release impact:** P1 is blocked pending operator entry; safe default prohibits substitution.

### Status: Approved
Operator decision: Confirm FastAPI as the backend API framework and Alembic as the database migration tool.
Rationale: Both are mature, free, MIT-licensed Python tools that match Proviso’s PostgreSQL architecture.
Owner roles: Engineering Lead and Product Owner
Approval date: 2026-07-12

## DR-LIC-01 — Repository and schema licensing

- **Decision ID:** DR-LIC-01
- **Question:** What licence governs the repository, and should the publicly specifiable `schemas/` contracts later receive a separate open licence?
- **Status:** Approved
- **Safe default:** Proprietary and all rights reserved; possible open licensing of `schemas/` is separately deferred.
- **Prompts blocked:** P1 licence finalization and any publication or open-licence claim.
- **Options considered:** Proprietary/all rights reserved; a repository-wide approved licence; proprietary product with a separately approved open licence for `schemas/`.
- **Operator decision:** Proviso remains proprietary and all rights reserved. Possible Apache 2.0 licensing of publicly specifiable schemas is deferred to a separate legal and commercial review.
- **Rationale:** Protect Proviso’s corpus, deterministic engine, assurance logic, workflow intelligence, and other commercial assets while preserving a future interoperability option for schemas.
**Owner roles:** Sethu Nguna, Project Owner, acting as Product Owner, Engineering Lead, Security/Privacy Lead, Legal/Corpus Steward, and Release Owner.
- **Approval date:** 2026-07-12
- **Review trigger:** Before P1 licence creation, external distribution, standards publication, or creation/open licensing of `schemas/`.
- **Linked ADR:** `docs/adr/ADR-007-licensing.md`
- **Security impact:** Licence choice does not authorize disclosure of secrets, security-sensitive configuration, or proprietary assurance logic.
- **Privacy impact:** Licence choice does not authorize publication of personal, commercial, or production data.
- **Corpus impact:** No corpus rights or redistribution rights are inferred; corpus licensing remains source-specific and governed.
- **Release impact:** No open-source or standards-licensing claim may be made until approved.

### Status: Approved
Operator decision: Proviso remains proprietary and all rights reserved. Possible Apache 2.0 licensing of publicly specifiable schemas is deferred to a separate legal and commercial review.
Rationale: Protect Proviso’s corpus, deterministic engine, assurance logic, workflow intelligence, and other commercial assets while preserving a future interoperability option for schemas.
Owner roles: Product Owner and Legal
Approval date: 2026-07-12

## DR-INFRA-01 — Production data services

- **Decision ID:** DR-INFRA-01
- **Question:** Which production PostgreSQL, Redis, and immutable-object providers and operating contracts satisfy residency, reliability, backup, restore, monitoring, incident, cost, and exit requirements?
- **Status:** PENDING OPERATOR ENTRY
- **Safe default:** Local PostgreSQL, Redis, and MinIO only; no production deployment.
- **Prompts blocked:** P17 production deployment. Local development is not blocked.
- **Options considered:** Managed Supabase Postgres as the preferred database-provider candidate; another managed PostgreSQL provider; operator-managed PostgreSQL. Redis and immutable object storage require separately suitable production providers. Supabase Data API browser access, Auth pending DR-ID-01, Storage for immutable corpus artifacts, Realtime, Edge Functions, and service-role keys are excluded unless separately approved.
- **Operator decision:** PENDING OPERATOR ENTRY
- **Rationale:** PENDING OPERATOR ENTRY
- **Owner roles:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Review trigger:** Before P17; provider, region, plan, PostgreSQL version, extension, connection-mode, retention, or exit-plan change; material outage; failed restore rehearsal.
- **Linked ADR:** `docs/adr/ADR-008-production-data-services.md`
- **Security impact:** Requires least-privilege runtime/admin separation, TLS, secret isolation, connection controls, monitoring, incident response, and restore evidence.
- **Privacy impact:** Region, residency, transfers, retention, backups, subprocessors, and deletion must align with DR-PRIV-01.
- **Corpus impact:** Immutable corpus artifacts require an object-lock/versioning-capable provider; Supabase Storage is excluded for that role absent a separately approved contract.
- **Release impact:** P17 remains blocked; no provider is provisioned or approved by this register.

## Operator completion rule

For each entry, the operator must replace every `PENDING OPERATOR ENTRY` value only after the required review. A dated approval must identify the accountable roles and linked ADR. Silence, implementation activity, a safe default, or a preferred candidate is not approval.
