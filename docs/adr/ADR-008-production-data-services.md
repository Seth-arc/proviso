# ADR-008 — Production Data Services

- **ID:** DR-INFRA-01
- **Title:** Production PostgreSQL, Redis, and immutable-object services
- **Status:** PENDING OPERATOR ENTRY

## Context

Production deployment needs a system-of-record PostgreSQL service, narrowly scoped Redis, and object-lock/versioning-capable immutable artifact storage. Managed Supabase Postgres is the preferred database-provider candidate, not an approved provider. P17 requires operator-supplied target details and verified backup, restore, monitoring, incident, cost, and exit evidence.

## Constraints

PostgreSQL remains the system of record, search substrate, and outbox store; FastAPI, Alembic, repositories, and API boundaries remain authoritative. Redis is limited to route rate limiting and, only if DR-ID-01 selects it, server-side sessions. Production corpus artifacts require object lock/versioning. Runtime and admin database access must be separate and least-privileged.

Supabase Data API browser access, Supabase Auth pending DR-ID-01, Supabase Storage for immutable corpus artifacts, Realtime, Edge Functions, and service-role keys are excluded unless separately approved. No browser connects directly to production data services.

## Options considered

1. Safe default: local PostgreSQL, Redis, and MinIO only; no production deployment.
2. Managed Supabase Postgres as the preferred database-provider candidate, with separately suitable Redis and immutable-object providers.
3. Another managed PostgreSQL provider plus suitable Redis and immutable-object providers.
4. Operator-managed PostgreSQL, Redis, and immutable-object services with equivalent evidence.

Before selection, the operator must record for the candidate:

- region and residency alignment with DR-PRIV-01;
- plan, support model, and SLA;
- PostgreSQL version and required extensions;
- least-privilege runtime connection mode and separate admin connection mode;
- IPv4/IPv6 reachability constraints;
- provider connection limits, application pool limits, and capacity ownership;
- PITR and retention contract;
- encrypted off-provider logical exports;
- isolated restore rehearsal;
- monitoring and alert ownership;
- incident response and outage procedure;
- cost controls and escalation thresholds; and
- provider-exit plan with export, restore, substitution, and evidence.

## Decision

PENDING OPERATOR ENTRY

## Consequences

P17 remains blocked, while local development is not blocked. No Supabase project or other production service is provisioned or approved. A database choice does not choose identity, immutable artifact storage, browser data access, or additional platform services.

## Rejected alternatives

PENDING OPERATOR ENTRY

## Migration impact

No provider, schema, migration, connection string, extension, or production configuration is authorized. A future plan must preserve Alembic ownership, explicit migrations, atomic writes, replay, tenant controls, and reversible provider exit.

## Rollback

Return application traffic to the last verified compatible service, restore from verified encrypted exports/PITR into an isolated environment, reconcile records and outbox state, and preserve frozen history. Provider exit must be rehearsed before production approval.

## Security impact

Requires TLS, network restrictions, secret isolation, runtime/admin role separation, least privilege, pool limits, encryption, monitoring, incident response, access review, backup protection, and no service-role key in application or browser paths.

## Privacy impact

Region, residency, transfers, backups, retention, deletion, support access, and subprocessors must match DR-PRIV-01. Infrastructure approval alone does not authorize production personal data.

## Operational impact

Requires availability/support ownership, connection and pool capacity, migrations, monitoring, alerts, PITR, logical export, isolated restore, Redis recovery, immutable-object recovery, incident response, cost controls, and provider exit.

## Continental-scale consequence

The provider contract must support region-neutral application contracts and future lawful regional deployment without schema forks, direct browser-provider coupling, or implied assessment expansion.

## Review trigger

Before P17; provider, region, plan, PostgreSQL version/extension, connection mode, limit, retention, or exit change; material outage; restore failure; or cost/control breach.

## Owners

- **Accountable owner roles:** PENDING OPERATOR ENTRY
- **Required reviewer roles:** PENDING OPERATOR ENTRY

## Dated operator approval

- **Operator decision:** PENDING OPERATOR ENTRY
- **Approved by:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Approval evidence:** PENDING OPERATOR ENTRY
