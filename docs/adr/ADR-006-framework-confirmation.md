# ADR-006 — Framework Confirmation

- **ID:** DR-FRAME-01
- **Title:** FastAPI and Alembic framework confirmation
- **Status:** Approved.
- **Operator decision:** Confirm FastAPI as the backend API framework and Alembic as the database migration tool.
- **Rationale:** Both are mature, free, MIT-licensed Python tools that match Proviso’s PostgreSQL architecture.
- **Owner roles:** Engineering Lead and Product Owner
- **Approval date:** 2026-07-12

## Context

The Prompt Book lists Python, FastAPI, pyproject.toml, Alembic, and PostgreSQL as standing technical choices, while P1 must not scaffold application code until the operator records the framework decision.

## Constraints

This ADR does not authorize P1, dependencies, scaffolding, migrations, or runtime claims. Any framework replacement is an architecture change requiring explicit security, compatibility, operational, migration, and rollback analysis.

## Options considered

1. Safe default: FastAPI and Alembic stand; make no framework change.
2. Select a different API or migration framework through a separately justified architecture decision.

## Decision



## Consequences

P1 application scaffolding remains blocked pending operator entry. The safe default prevents substitution but is not approval to implement.

## Rejected alternatives

PENDING OPERATOR ENTRY

## Migration impact

None in P0. A replacement choice must describe contract compatibility, data migration, phased adoption, dependency effects, and historical migration handling.

## Rollback

Before implementation, retain the documentary greenfield. After future implementation, rollback must use an approved compatibility plan and must never rewrite frozen decisions or make migrations implicit at startup.

## Security impact

Review framework validation, dependency maintenance, middleware, secret handling, migration privilege separation, and vulnerability response.

## Privacy impact

Framework selection provides no authority to collect or process personal data and must remain subordinate to DR-PRIV-01.

## Operational impact

The choice affects packaging, deployment, migration execution, observability, support skills, patching, and recovery procedures.

## Continental-scale consequence

The framework must support region-neutral APIs and canonical models without embedding corridors, jurisdictions, or institution policy in code.

## Review trigger

Before P1 or any proposal to replace the API, persistence-access, or migration framework.

## Owners

- **Accountable owner roles:** PENDING OPERATOR ENTRY
- **Required reviewer roles:** PENDING OPERATOR ENTRY

## Dated operator approval

- **Operator decision:** PENDING OPERATOR ENTRY
- **Approved by:** Sethu Nguna
- **Approval date:** PENDING OPERATOR ENTRY
- **Approval evidence:** PENDING OPERATOR ENTRY

Owner roles: Project Owner (acting as Product Owner, Engineering Lead, Security/Privacy Lead, Legal/Corpus Steward, and Release Owner)