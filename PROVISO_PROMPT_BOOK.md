# Proviso Build Prompt Book

**Status:** execution plan of record  
**Audience:** operator directing ChatGPT Codex in Visual Studio Code  
**Build boundary:** documentary greenfield to deployed, investor-demonstrable Phase 0 product  
**Authority:** this book governs sequence, session discipline, gates, commits, and stops. `PROVISO_IMPLEMENTATION_CONTRACT.md` (the IC) governs artifact completeness. Where the IC's brownfield execution assumptions conflict with this book, this book governs execution; the IC continues to govern required artifact content.

This book is deliberately fail-closed. A prompt is complete only after its Verification block passes, the operator reviews the full diff, the change ledger is complete, and the specified commit is made. Codex never records an approval, authors legal corpus, lowers a gate, or claims a capability merely because a contract or scaffold exists.

---

# Part I — Operator's Guide

## 1. Repository preflight

The starting repository is a **documentary greenfield**. The GitHub repository already exists and has already been cloned; this working directory is that clone. It contains no application implementation, package manifest, migration, CI workflow, or runtime evidence. In the supplied workspace, `AGENTS.md` and `README` are at the root and the six governing inputs are currently under `docs/`; P1 relocates and normalizes them. Do not create or reclone a repository, replace `origin`, initialize a nested repository, or manually move the governing documents before P1.

Before P0:

1. Verify, without changing it, that the current working tree is the intended clone: inspect `git rev-parse --show-toplevel`, `git remote -v`, `git status --short`, and the current branch. Stop on a missing or unexpected remote and let the operator correct it.
2. Commit and push the documentary baseline, including this Prompt Book, only after the operator reviews the diff and confirms the existing remote and branch.
3. Protect `main`: pull request required, required checks enabled as they appear, force-push and deletion disabled, secret scanning enabled where the GitHub plan supports it.
4. Create GitHub environments `staging` and `production`; require operator approval for `production`.
5. Inventory the local toolchain before P1. Check availability and versions of Git, Python, pip, Node.js, npm, Docker, Docker Compose, and PowerShell; do not assume any package, browser binary, Python environment, global CLI, or service is installed. Record missing or incompatible prerequisites and let the human install them. Re-run the inventory after installation and before scaffolding.
6. Configure these repository/environment secrets when their consumers exist:
   - `CI_DATABASE_URL`
   - `CI_REDIS_URL`
   - `CI_MINIO_ENDPOINT`
   - `CI_MINIO_ACCESS_KEY`
   - `CI_MINIO_SECRET_KEY`
   - `CONTAINER_REGISTRY_USERNAME`
   - `CONTAINER_REGISTRY_TOKEN`
   - `STAGING_DATABASE_RUNTIME_URL`
   - `STAGING_DATABASE_ADMIN_URL`
   - `STAGING_REDIS_URL`
   - `STAGING_MINIO_ENDPOINT`
   - `STAGING_MINIO_ACCESS_KEY`
   - `STAGING_MINIO_SECRET_KEY`
   - `PRODUCTION_DATABASE_RUNTIME_URL`
   - `PRODUCTION_DATABASE_ADMIN_URL`
   - `SUPABASE_PROJECT_REF` only after DR-INFRA-01 selects managed Supabase
   - `SUPABASE_ACCESS_TOKEN` only for operator-controlled backup/restore automation after DR-INFRA-01 approval
   - `PRODUCTION_REDIS_URL`
   - `PRODUCTION_OBJECT_STORE_ENDPOINT`
   - `PRODUCTION_OBJECT_STORE_ACCESS_KEY`
   - `PRODUCTION_OBJECT_STORE_SECRET_KEY`
   - `API_AUTH_KEY`
   - `SESSION_SIGNING_KEY`
   - `NIM_API_KEY` only after DR-AI-01 approval
   - `ERROR_TRACKING_DSN` only after its processor/privacy approval
7. Never create a `VITE_API_KEY`, frontend service credential, real legal fixture, or production personal-data fixture.

Run this read-only preflight from the cloned repository:

```powershell
git rev-parse --show-toplevel
git remote -v
git branch --show-current
git status --short
$commands = @('git','python','pip','node','npm','docker','pwsh')
foreach ($command in $commands) {
  $resolved = Get-Command $command -ErrorAction SilentlyContinue
  if ($null -eq $resolved) { Write-Output "MISSING $command" } else { Write-Output "FOUND $command $($resolved.Source)" }
}
git --version
python --version
python -m pip --version
node --version
npm --version
docker --version
docker compose version
$PSVersionTable.PSVersion
```

Missing prerequisites are expected preflight findings, not permission to improvise installation. Codex reports exact, platform-appropriate installation commands and version constraints, but the human performs installations. Project dependencies are declared and locked by P1, installed only after manifest review, and verified from the lockfiles. Global installation is prohibited when a repository-local tool or virtual environment suffices.

## 2. Session rule

Use one fresh Codex session per prompt. P1 and P12 may each use two sessions; if split, the first session ends only at the named checkpoint with a `wip(P1): repository skeleton checkpoint` or `wip(P12): trader interface checkpoint` commit and a corresponding ledger entry. Each P19 Track 2 instantiation is its own session and is identified as `P19/<ORIGIN>-<DESTINATION>`. No other prompt may be split.

Use Codex 5.6 High with high reasoning for P2, P4, P5, P6, P7, P10, and every P19 Track 2 run. Codex 5.5–5.6 High is acceptable elsewhere. Never trade reasoning quality for speed at a corpus, determinism, persistence, event, security, or release gate.

## 3. Operator-as-approver rule

The operator personally fills every named owner and approval role until formally delegated: Engineering Lead, Security/Privacy Lead, Legal/Corpus Steward, Product Owner, and Release Owner. Only the operator writes dated approvals to `DECISIONS.md`. Codex may draft an ADR or decision request, but must never mark it approved, add the approving entry, infer approval from silence, or proceed through a blocked gate.

## 4. Greenfield and truth rules

These statements are inherited by every prompt:

- Every capability called “current or partially current” in AGENTS.md §5 is an obligation to build, not an asset already present. Capabilities listed as not automatically current remain out of scope unless a prompt explicitly authorizes them.
- Until Milestone A is recorded by the operator in `DECISIONS.md`, new code does not outrank the PRDs or data specification merely because it runs. Only behavior whose gate passed and whose ledger entry exists may participate in AGENTS.md §6.1 runtime truth.
- Codex never authors, infers, or fabricates HS classifications, rules of origin, tariff rows, evidence requirements, legal statuses, corridor facts, institutional facts, or coverage claims. Operator-supplied sources enter through the governed pipeline. Other data is record-level labeled synthetic and excluded from public/legal coverage claims.
- Build for the continental vision in quality, region-neutral naming, clean extension seams, and documentation—never in scope. Corridor and jurisdiction are data, not code. `schemas/` contains publicly specifiable contracts; proprietary assurance logic remains in `app/`. Speculative abstractions and unused configuration are defects. Every ADR includes a “Continental-scale consequence” section.
- Main is diligence-ready at each commit: strict typing, blocking lint/format, structured errors and logs, pinned/scanned dependencies, no secrets, no unregistered TODOs, and same-prompt documentation.

## 5. Locked technical decisions

- Python, FastAPI, `pyproject.toml`, Alembic, pytest, coverage configuration under `[tool.coverage.run]`.
- PostgreSQL is the system of record, search substrate, and transactional-outbox store. Managed Supabase Postgres is the preferred production-provider candidate, subject to DR-INFRA-01; it does not replace FastAPI, Alembic, repositories, or the API boundaries.
- Redis is used only for route rate limiting and, if DR-ID-01 selects it, server-side sessions.
- MinIO is the local immutable artifact store; P17 records an object-lock/versioning-capable production provider. Supabase Storage is not eligible for immutable corpus artifacts because the required object-lock and versioning contract is absent.
- React 19, TypeScript strict, Vite, Tailwind, Playwright, and `@axe-core/playwright`.
- Browser calls use same-origin `/web/api/`; machine/operator calls use API-key-protected `/api/v1/`.
- NIM is additive and degradable. A deterministic renderer always works and exposes `explanation_fallback_used`.
- Dockerfile, production Compose contract, and GitHub Actions are checked in.
- P1–P18 assessment scope is exactly AGENTS.md §10. Only P19 Track 2 may expand it. Tier C never assesses, joins the allowlist, or contributes to Engine coverage counts.

## 6. Standing test and commit rules

Every prompt writes the narrow contract test first, observes its expected failure, implements the smallest coherent change, and finishes with all existing pytest and Playwright tests green. Schema/migration tests use PostgreSQL; unit, contract, integration, golden/replay, security/privacy, event/DLQ, and AI-write-denial tests use pytest; user journeys, visible states, accessibility, mobile, and EN/FR use Playwright. Coverage floors are reported but advisory through P7 and CI-blocking from P8: unit 90%, integration 75% of `app`.

The operator runs every Verification block. Codex does not run commands unless separately and explicitly authorized. A passing claim must cite operator-provided output. Verification commands are path authority: implementation conforms to them.

Every closing commit uses the exact title shown and this description:

```text
Prompt: P<N> — <title>
Implements: <named governing sections>
Invariants touched: <AGENTS.md §8 invariants>
Tests: <added/updated suites and operator-reported result>
Gates: <exact commands and operator-reported outcomes>
Ledger: <change ID>
Out of scope: <deferred items and decision/debt reference>
```

Every `docs/change-ledger.md` entry contains all IC §24 fields. Every compromise proposed for operator acceptance uses all IC §25 debt fields in `docs/debt-register.md`. Only a dated operator entry in `DECISIONS.md` accepts debt. IC §25 prohibited debt is absolute.

## 7. Diff discipline

Before accepting each prompt, review `git status`, the complete diff, new untracked files, and generated artifacts. Reject any unrequested invariant touch, geography expansion, legal-content authorship, self-approval, secret exposure, framework substitution, hidden flag, stale documentation, test weakening, or claim beyond a manifest. No emojis appear in code, UI, or documentation.

---

# Part II — P0: Decision Register

## P0 — Decision Register and ADR Gates

**Codex model/setting:** 5.6 High  
**Depends on:** documentary baseline committed; operator available to answer decisions  
**Documents to load:** `AGENTS.md` §§2–20, 27–29; Platform PRD §§2, 14–16 and Appendices A–I; Engine PRD §§5, 11, 13, 16, 18, 21; Data Spec §§3–8, 32–33, 43–52 and Appendices O–V; IC §§2–5, 24–26, 29; this book Parts I–II  
**Milestone alignment:** pre-Milestone A governance  
**Completeness criteria:** IC §§24–26; Platform PRD §16  
**Canonical paths introduced:** `DECISIONS.md`, `docs/adr/ADR-000-template.md`, `docs/adr/ADR-001-identity-session.md`, `ADR-002-privacy-retention-residency.md`, `ADR-003-nim-provider.md`, `ADR-004-evidence-boundary.md`, `ADR-005-performance-budgets.md`, `ADR-006-framework-confirmation.md`, `ADR-007-licensing.md`, `ADR-008-production-data-services.md`, `docs/change-ledger.md`

### Prompt (paste verbatim into Codex)

You are executing P0 of the Proviso Prompt Book. This is governance work only; write no application code. First read the named documents and inspect the full tree. State the objective, named requirement, proposed files, affected contracts, protected invariants, assumptions, unresolved decisions, risks, and verification plan before editing.

Treat this repository as a documentary greenfield. Until Milestone A is operator-recorded, PRDs and the Data Spec govern unproven code. Never author legal corpus or record an approval yourself. Fail closed; keep legal eligibility separate from readiness; keep AI additive; outcome data never changes law; keep the five-country/nine-direction assessment lock. Build for continental reuse in quality and naming, never by adding scope. No emojis or TODO comments.

Create `DECISIONS.md` as an append-only operator decision register with fields: decision ID, question, status, safe default, prompts blocked, options considered, operator decision, rationale, owner roles, approval date, review trigger, linked ADR, security/privacy/corpus/release impact. Leave approval and decision fields explicitly `PENDING OPERATOR ENTRY`; do not fill them.

Create complete ADR stubs using a common template containing ID, title, status, context, constraints, options, decision, consequences, rejected alternatives, migration impact, rollback, security, privacy, operational impact, continental-scale consequence, review trigger, owners, and dated operator approval. Cover:

- DR-ID-01: identity/session model; safe default anonymous assessment with no personal identifiers; blocks P9 ownership and P12 retrieval.
- DR-PRIV-01: privacy, retention, residency; safe default no real/production personal data; blocks real personal data and P17.
- DR-AI-01: provider, model, processing location, retention, training use, subprocessors, timeout, retry, breaker, fallback, evaluation, incident response; safe default deterministic-only; blocks external calls, not P11.
- DR-EVID-01: manifest-only evidence; raw file storage/OCR stays out of scope absent a new approved design.
- DR-NFR-01: operator-supplied falsifiable p95 latency by route class, error ceiling, and 10c/100c thresholds; Codex must not propose numbers; blocks P16.
- DR-INFRA-01: production data services. Evaluate managed Supabase Postgres as the preferred database-provider candidate and record region/residency, plan/support/SLA, PostgreSQL version and required extensions, runtime versus admin connection modes, IPv4/IPv6 constraints, connection and pool limits, PITR/retention, encrypted off-provider logical exports, isolated restore rehearsal, monitoring, incident response, cost controls, and provider-exit plan. Safe default: local PostgreSQL/Redis/MinIO only and no production deployment; blocks P17, not local development. Explicitly exclude Supabase Data API browser access, Auth pending DR-ID-01, Storage for immutable corpus artifacts, Realtime, Edge Functions, and service-role keys unless separately approved.
- Framework decision: FastAPI and Alembic stand unless the operator chooses otherwise here.
- Licensing: proprietary/all-rights-reserved default; separately defer possible open licensing of `schemas/`.

Create the IC §24 ledger structure and add `CHG-P0-001`. Do not accept debt. Documentation is for the future CTO and diligence reviewer and must distinguish defaults from approvals. Out of scope: implementation, dependencies, CI, corpus, runtime claims, or any irreversible decision.

Write a contract-style pytest-free governance validation script only if it uses the standard library and merely checks required headings/IDs; otherwise use deterministic PowerShell verification below. Finish by showing the diff summary, decision fields the operator must fill, and exact verification commands. Do not commit.

### Required tests

- Structural checks that the ADR template and ADR-001 through ADR-008 exist with all required headings.
- Negative search proving no ADR is marked `Accepted` and no operator approval date was invented.
- Negative search proving no application/package/migration file was introduced.

### Verification (operator runs before accepting)

```powershell
git diff --check
rg -n "DR-ID-01|DR-PRIV-01|DR-AI-01|DR-EVID-01|DR-NFR-01|DR-INFRA-01" DECISIONS.md docs/adr
rg -n "PENDING OPERATOR ENTRY|Continental-scale consequence|Rollback|Security impact|Privacy impact" DECISIONS.md docs/adr
if (rg -n "Status:\s*(Accepted|Approved)|Approval date:\s*20" docs/adr DECISIONS.md) { exit 1 }
git status --short
```

Pass means every decision is present with its safe default and blocker map, no approval is self-recorded, no code exists, and the diff is clean.

### Commit

```text
chore(governance): record decision register and ADR stubs

Prompt: P0 — Decision Register and ADR Gates
Implements: PLATFORM_PRD §16; AGENTS.md §§14–19; IC §§24–26
Invariants touched: §8.1–§8.20 governance protection; no runtime behavior
Tests: governance structure and negative approval checks; PASS
Gates: P0 Verification commands; PASS
Ledger: CHG-P0-001
Out of scope: all runtime capability; gated by recorded decisions
```

### Stop conditions

Stop if Codex chooses an operator decision, assigns NFR numbers, marks an ADR accepted, weakens an invariant, creates application code, authors corpus, or treats a safe default as approval.

---

# Part III — Build Sequence

## P1 — Repository Initiation

**Codex model/setting:** 5.6 High; two sessions permitted  
**Depends on:** P0 committed; framework and license decisions recorded  
**Documents to load:** AGENTS.md §§1–18, 20, 27–30; Engine PRD §§6, 10–11, 16; Data Spec §§26–27, 32, 43–46; IC §6; P0 artifacts  
**Milestone alignment:** Milestone A foundation  
**Completeness criteria:** IC §6  
**Canonical paths introduced:** `pyproject.toml`, `app/`, `alembic.ini`, `migrations/`, `frontend/`, `e2e/`, `compose.yaml`, `Dockerfile`, `.github/workflows/ci.yml`, `.pre-commit-config.yaml`, `.env.example`, governance/documentation directories

### Prompt (paste verbatim into Codex)

Execute P1 in the already-created, already-cloned GitHub repository. Do not run `git init`, create another repository, reclone, or change `origin`. Read all named inputs and inspect the tree, decisions, status, remote, current branch, and diff. Before editing, state objective, governing requirement, exact scope, affected contracts, invariants, assumptions, risks, and verification plan. This is a documentary greenfield: capabilities are obligations, never inherited claims. PRDs govern unverified code until Milestone A. Never author law or approvals. Fail closed, separate eligibility/readiness, keep AI degradable, lock geography, expose no browser secret, and build region-neutral seams without speculative scope. No emojis, unregistered TODOs, Any escape hatches, or unpinned direct dependencies.

Before scaffolding, perform the Operator Guide's read-only toolchain inventory. Do not assume Python, pip, Node.js, npm, Docker, Compose, Playwright browsers, or any package is installed. Report found versions, compare them with the versions you intend to declare, and stop before implementation if a required base tool is missing or incompatible. Give the human exact installation/remediation commands, then wait for the human to install and confirm by rerunning the inventory. Do not install global packages or system software yourself. After manifests and lockfiles are created and reviewed, give the human exact repository-local dependency installation commands; do not claim dependencies exist until their version and lockfile checks pass.

Relocate the six governing documents without changing normative content: PRDs, strategy, and doctrine to `docs/product/`; Data Spec and IC to `docs/architecture/`; keep `AGENTS.md` at root. Preserve history with moves. Replace the aspirational root `README` with `README.md` that accurately labels the skeleton and gives a sub-15-minute local start. Create IC §6 directories, `ARCHITECTURE.md`, `SECURITY.md`, `COVERAGE.md`, `CHANGELOG.md`, operator-named `CODEOWNERS`, decided `LICENSE`, `docs/change-ledger.md`, and empty schema-complete `docs/debt-register.md`.

Scaffold a strict Python/FastAPI `app` package with structured typed error envelopes, request IDs, bounded structured health logs, `/health/live` and dependency-aware `/health/ready`; Alembic explicit CLI wiring; React 19/TypeScript strict/Vite/Tailwind frontend shell; root `e2e/playwright.config.ts` with desktop Chromium and one mobile project; `e2e/smoke.spec.ts` checking shell and API health. Add PostgreSQL, Redis, and MinIO to `compose.yaml`; local development and deterministic CI must remain self-contained and require no Supabase account or internet connection. Define separate typed configuration surfaces for runtime database access, migration/admin database access, Redis, and immutable object storage; never reuse an admin credential at runtime. The API and frontend must use health checks and no embedded secrets. Add production-oriented multi-stage `Dockerfile`, `.dockerignore`, `.gitignore`, `.env.example`, pinned dependency lock strategy, pre-commit with secret scanning, Ruff, formatting, mypy strict, ESLint, TypeScript check, frontend build, pytest, and Playwright smoke in GitHub Actions. Configure `[tool.coverage.run]` and advisory coverage reporting.

Write the contract tests first: typed health response, request ID, degraded readiness on missing dependency, browser bundle/source secret denial, and Playwright smoke. Do not claim commands passed. If split, checkpoint only after filesystem/governance/backend scaffold is internally consistent; ledger and commit the exact WIP title. Update architecture for incoming CTO, README for new engineer, security for diligence, and ledger `CHG-P1-001`. Out of scope: domain schemas, legal corpus, assessment, sessions, machine APIs beyond health, external NIM, production deployment.

### Required tests

- `tests/unit/test_health.py`: live typed success, request ID, ready fail-closed dependency state.
- `tests/security/test_frontend_secret_boundary.py`: forbidden key names absent from source/config.
- `e2e/smoke.spec.ts`: shell renders and health endpoint returns its versioned contract on desktop and mobile.
- CI config validation: lint, strict type, format, build, unit, and smoke jobs exist.
- Toolchain preflight: repository root, existing remote, branch, and required base-tool versions are captured; missing tools cause a stop rather than an assumed install.

### Verification (operator runs before accepting)

```powershell
docker compose config --quiet
docker compose build
docker compose up -d --wait
python -m ruff check .
python -m ruff format --check .
python -m mypy app tests
python -m pytest tests/unit tests/security -q --cov=app --cov-report=term-missing
npm --prefix frontend run lint
npm --prefix frontend run typecheck
npm --prefix frontend run build
npx --prefix e2e playwright test e2e/smoke.spec.ts
curl.exe -fsS http://localhost:8000/health/live
git diff --check
git status --short
```

Pass means the existing clone and remote remain unchanged, all declared dependencies came from reviewed manifests/lockfiles, the stack is healthy, both test projects pass, strict gates pass, and no secret or capability overclaim exists.

### Commit

```text
chore(repo): scaffold governance and CI foundations

Prompt: P1 — Repository Initiation
Implements: ENGINE_PRD §§6, 10–11, 16; DATA_SPEC §§26–27, 43–46; IC §6
Invariants touched: §8.2 fail closed; §8.11 browser-machine trust; §8.19 AI degradability
Tests: health, secret-boundary, and Playwright smoke suites; PASS
Gates: P1 Verification commands; PASS
Ledger: CHG-P1-001
Out of scope: domain behavior, corpus, assessment, identity, and production
```

### Stop conditions

Stop on a missing/incompatible base tool, unexpected Git remote or repository root, request to reinitialize/reclone/change `origin`, unreviewed or global package installation, dependency substitution, browser credential, implicit migration, real data, legal fixture, invented approval, relaxed strictness, red suite, or unsupported capability claim.

## P2 — Canonical Schemas and Identifiers

**Codex model/setting:** 5.6 High, high reasoning  
**Depends on:** P1  
**Documents to load:** Platform PRD §§5–10, 20; Data Spec §§10–18, 27–33 and Appendices B–F; IC §§7–9, 11; existing domain/tests  
**Milestone alignment:** Platform Phase 0 contract foundation  
**Completeness criteria:** IC §§7–9 and §11 disposition  
**Canonical paths introduced:** `app/domain/`, `schemas/`, `scripts/generate_json_schemas.py`, `docs/architecture/LEGACY_DISPOSITION.md`

### Prompt (paste verbatim into Codex)

Execute P2 after framing scope and risks. Preserve every standing doctrine: unverified code yields to specifications; fail closed; no legal content or approval; eligibility is not readiness; AI cannot own truth; outcomes cannot rewrite law; geography is locked; vision affects quality, not scope; no emojis/TODOs/Any.

Implement the complete IC §7 schema catalogue as strict Pydantic models under `app/domain/`: source/corpus, HS/legal rule, tariff, Platform, authority/consent/institutional, audit/integration. Each includes every IC §7 definition element and obeys IC §8. Schemas for disabled capabilities are definitions only and carry `capability_not_enabled`; they create no service, route, table behavior, or claim. Use stable region-neutral IDs, schema versions, UTC time, `assessment_date`, authority/provenance, owner/tenant, privacy and retention classifications, temporal validity, natural keys, compatibility policy, and record-level synthetic/source classification.

Make Pydantic authoritative. Generate committed JSON Schema under `schemas/` through `scripts/generate_json_schemas.py`; mark generated files and fail CI on drift. Define no generic core metadata escape hatch. Create `LEGACY_DISPOSITION.md`: canonical names from birth; never create `case_id`, `evaluation_id`, `assessment_year`, `submitted_documents`, a legacy replay row, or insecure browser audit access. Map surviving concerns to their later prompts and classify legacy migrations NOT_APPLICABLE—greenfield. Write tests first for required fields, enums, invariants, examples, schema drift, and forbidden legacy terms. Update `ARCHITECTURE.md`, schema catalogue docs, CI, and ledger `CHG-P2-001`. Out of scope: tables, evaluator, routes, enabled institutional workflows, identity, consent processing, or corpus facts.

### Required tests

- `tests/contract/test_domain_schemas.py`: every IC family, definition element, strict unknown-field denial, authority/temporal/tenant/privacy fields.
- `tests/contract/test_json_schema_generation.py`: reproducible committed output.
- `tests/contract/test_legacy_names_absent.py`: forbidden names absent from models, migrations, and contracts.
- Full existing pytest and Playwright smoke.

### Verification (operator runs before accepting)

```powershell
python scripts/generate_json_schemas.py --check
python -m pytest tests/contract/test_domain_schemas.py tests/contract/test_json_schema_generation.py tests/contract/test_legacy_names_absent.py -q
python -m pytest -q --cov=app --cov-report=term-missing
npx --prefix e2e playwright test
python -m ruff check .
python -m mypy app tests scripts
git diff --check
```

### Commit

```text
feat(domain): define canonical versioned schemas

Prompt: P2 — Canonical Schemas and Identifiers
Implements: PLATFORM_PRD §§5–10; DATA_SPEC §§10–18; IC §§7–9, 11
Invariants touched: §8.4 separation; §8.8 authority; §8.13 tenancy; §8.15 versioning
Tests: schema, generation-drift, and legacy-denial contracts; PASS
Gates: P2 Verification commands; PASS
Ledger: CHG-P2-001
Out of scope: persistence and enabled workflows
```

### Stop conditions

Stop on invented core field semantics, generic metadata, legacy alias, silent enum/nullability change, scope enablement, approval invention, or incomplete IC §7 field definition.

## P3 — PostgreSQL Foundation

**Codex model/setting:** 5.6 High  
**Depends on:** P2  
**Documents to load:** Data Spec §§12–18, 26–33, 41; IC §§10, 18.2; domain models and migration tests  
**Milestone alignment:** Milestone A persistence foundation  
**Completeness criteria:** IC §§10, 18.2  
**Canonical paths introduced:** `app/db/`, `migrations/versions/`, `tests/migration/`

### Prompt (paste verbatim into Codex)

Execute P3. Start with the mandated task frame and call-site/schema inspection. Apply all standing doctrines, including no legal content, self-approval, scope growth, speculative abstractions, browser secrets, emojis, TODOs, or test weakening.

Create explicit Alembic migrations and strict repository primitives for corpus, Trade Record/decision, authority/consent/workflow contract storage, transactional outbox, and immutable audit domains. Every migration document and revision must satisfy the complete IC §10 content set: requirement, source/target, compatibility, upgrade, downgrade/recovery, backfill, reconciliation, observability, duration/locking, rollback trigger, and tests. Use PostgreSQL constraints for stable IDs, schema versions, owner/tenant scoping, authority, temporal intervals, privacy/retention, immutable decision identity, and bounded data. Keep SQL and repositories portable across the pinned local PostgreSQL and managed Supabase Postgres. Inventory every required extension, version, privilege, role, trigger, and connection/session assumption; reject an unsupported or provider-specific dependency unless DR-INFRA-01 explicitly approves it. Alembic and controlled backup/restore tooling use the admin connection; FastAPI uses a least-privilege runtime connection. RLS may be defense in depth but never replaces repository/API authorization. Do not enable out-of-scope workflows merely because tables exist.

Provide transaction boundaries and tenant-required repository interfaces from birth. Tenant feature UX, organization onboarding, RBAC dashboards, and cross-tenant administration remain out of scope. Migrations never run at application startup. Never rewrite snapshots, delete historical decisions, mutate authority classes in place, or create legacy aliases. Write migration/constraint failure tests first, including upgrade from empty, downgrade to empty in disposable DB, schema/model parity, tenant NOT NULL and isolation, immutable-row protection foundations, runtime-role privilege denial, admin/runtime connection separation, required-extension inventory, portability, and no startup migration. Update architecture, database operations draft, CI, and ledger `CHG-P3-001`.

### Required tests

- `tests/migration/test_schema_upgrade.py`, `test_schema_downgrade.py`, `test_constraints.py`, `test_model_parity.py`.
- `tests/security/test_tenant_constraints.py`, `test_database_roles.py`, and `test_no_startup_migration.py`.
- `tests/integration/test_postgres_portability.py`: provider-neutral schema/transaction contract and explicit required-extension inventory; run against managed Supabase staging once DR-INFRA-01 is approved.
- Full pytest and Playwright.

### Verification (operator runs before accepting)

```powershell
docker compose up -d postgres
python -m alembic upgrade head
python -m pytest tests/migration tests/security/test_tenant_constraints.py tests/security/test_no_startup_migration.py -q
python -m alembic downgrade base
python -m alembic upgrade head
python -m pytest -q --cov=app --cov-report=term-missing
npx --prefix e2e playwright test
python -m ruff check .
python -m mypy app tests
git diff --check
```

### Commit

```text
feat(db): establish canonical PostgreSQL schema

Prompt: P3 — PostgreSQL Foundation
Implements: DATA_SPEC §§26–33, 41; IC §§10, 18.2
Invariants touched: §8.5 atomic foundation; §8.6 immutability; §8.13 tenancy
Tests: migration up/down, constraint, parity, tenant, and startup-denial suites; PASS
Gates: P3 Verification commands; PASS
Ledger: CHG-P3-001
Out of scope: domain execution and multi-tenant product features
```

### Stop conditions

Stop on destructive/irreversible migration, implicit startup migration, missing tenant constraint, frozen-history rewrite, approval assumption, or red downgrade/re-upgrade gate.

## P4 — Corpus Pipeline and Synthetic Seed

**Codex model/setting:** 5.6 High, high reasoning  
**Depends on:** P3  
**Documents to load:** Engine PRD §§5, 9; Data Spec §§19–24, 34–37 and Appendices G–L; IC §§12.1–12.6, 13, 18.3, 20.1  
**Milestone alignment:** Milestone A corpus foundation  
**Completeness criteria:** IC §§12.1–12.6, 13, 18.3, 20.1  
**Canonical paths introduced:** `app/corpus/`, `scripts/corpus/`, `tests/corpus/`, `tests/fixtures/synthetic_corpus/`, `manifests/corpus/`, `docs/runbooks/corpus/`

### Prompt (paste verbatim into Codex)

Execute P4 with a written task frame and adversarial corpus-risk analysis. The corpus authorship prohibition is absolute: never author, infer, normalize into existence, or fabricate HS, origin rules, tariff rows, evidence requirements, legal/operational status, or coverage. Operator sources alone may become real corpus. Synthetic records must say `synthetic` at record, bundle, manifest, test, UI boundary, and ledger; they never support public claims. All standing invariants and truth rules apply.

Build Source Registry plus source registration, HS reference, tariff, Appendix IV decomposition, operational-status, and evidence-requirement pipelines with ingestion → staging → explicit human review → explicit promotion. Each pipeline implements every IC §13 field and prohibition. Fingerprint raw bytes and normalized artifacts; write immutable MinIO objects locally through a provider-neutral object-store interface; make retries idempotent; quarantine ambiguous/invalid rows; preserve every rejected row and reason; emit bounded structured logs/metrics with request/correlation IDs; generate the complete IC §20.1 corpus release manifest and immutable release bundle. The production object-store contract requires versioning, object lock/WORM retention, checksum verification, independent backup, and isolated restore. Document Supabase Storage as rejected for this corpus boundary unless a future approved ADR proves those capabilities. Resolution is date-aware. No implicit promotion, guessed meaning, discarded row, or positive missing default.

Create a minimal promoted **synthetic** seed sufficient to test locked-scope mechanics without asserting real law. Use unmistakably fictional source IDs and values and exclude it from public manifests/claims. Institutional, outcome, and analytical pipelines remain out of scope. Write failure-first tests for checksums, immutability, idempotency, quarantine, review/promotion separation, source authority, date selection, manifest completeness, synthetic firewall, and missing source. Update architecture, corpus runbook, security/data governance, and ledger `CHG-P4-001`.

### Required tests

- `tests/corpus/test_source_registry.py`, `test_ingestion.py`, `test_review_promotion.py`, `test_release_bundle.py`, `test_date_resolution.py`, `test_synthetic_firewall.py`.
- Integration tests against PostgreSQL and MinIO for retry/immutability.
- Full pytest and Playwright.

### Verification (operator runs before accepting)

```powershell
docker compose up -d --wait postgres minio
python -m pytest tests/corpus -q
python scripts/corpus/build_release.py --fixture tests/fixtures/synthetic_corpus --output manifests/corpus/test-release.json
python scripts/corpus/validate_release.py manifests/corpus/test-release.json
python -m pytest -q --cov=app --cov-report=term-missing
npx --prefix e2e playwright test
python -m ruff check .
python -m mypy app tests scripts
git diff --check
```

### Commit

```text
feat(corpus): build governed corpus promotion pipeline

Prompt: P4 — Corpus Pipeline and Synthetic Seed
Implements: ENGINE_PRD §9; DATA_SPEC §§19–24, 34–37; IC §§12.1–12.6, 13, 18.3, 20.1
Invariants touched: §8.2 fail closed; §8.9 source tiers; §8.16 date resolution; §8.18 synthetic truth
Tests: corpus contract, failure, integration, release, and synthetic-firewall suites; PASS
Gates: P4 Verification commands; PASS
Ledger: CHG-P4-001
Out of scope: real legal corpus and institutional/outcome/analytics pipelines
```

### Stop conditions

Stop if sources are absent for real content, Codex invents meaning, promotion is automatic, raw artifacts mutate, a rejected row disappears, synthetic data supports a claim, or an operator review is self-certified.

## P5 — Expression Grammar and Evaluator

**Codex model/setting:** 5.6 High, high reasoning  
**Depends on:** P4  
**Documents to load:** Data Spec §§22–23 and Appendix I; IC §14; current schema/corpus contracts  
**Milestone alignment:** Milestone A deterministic foundation  
**Completeness criteria:** IC §14  
**Canonical paths introduced:** `app/grammar/`, `schemas/grammar/`, `manifests/grammar/`, `tests/grammar/`

### Prompt (paste verbatim into Codex)

Execute P5 after inspecting every expression consumer. Apply all standing doctrines; grammar evaluates typed, promoted data and never authors law. Create one versioned canonical operation registry consumed by parser, generated JSON Schema, DB validation, API validation, evaluator, migrations, and tests. Include exactly `all`, `any`, `formula_lte`, `formula_gte`, `fact_eq`, `fact_ne`, `every_non_originating_input`, `heading_ne_output`, `subheading_ne_output`, `vnom_percent`, and `va_percent`. Exclude `chapter_ne_output` unless a dated operator-approved ADR exists; if absent, reject it explicitly.

Define maximum depth/node count, approved fact/formula names, decimal precision, rounding, missing-fact behavior, invalid/unknown operation behavior, alternative pathways, and compatibility version. Unknown, incompatible, over-complex, missing, non-finite, or malformed expressions fail closed with typed errors. Absolutely prohibit `eval`, `exec`, dynamic import, arbitrary calls, attribute access, or untrusted compilation. Write parity vectors first and prove every consumer accepts/rejects identically. Add fuzz/property tests within existing approved dependencies, complexity limits, arithmetic edge cases, and static forbidden-construct scans. Update architecture/ADR if required, grammar contract docs, and ledger `CHG-P5-001`.

### Required tests

- `tests/grammar/test_registry.py`, `test_consumer_parity.py`, `test_evaluator.py`, `test_limits.py`, `test_security_denials.py`, `test_compatibility.py`.
- Full pytest and Playwright.

### Verification (operator runs before accepting)

```powershell
python -m pytest tests/grammar -q
python scripts/generate_json_schemas.py --check
python -m pytest -q --cov=app --cov-report=term-missing
npx --prefix e2e playwright test
if (rg -n "\beval\(|\bexec\(|__import__|getattr\(" app/grammar) { exit 1 }
python -m ruff check .
python -m mypy app tests
git diff --check
```

### Commit

```text
feat(grammar): implement one fail-closed operation registry

Prompt: P5 — Expression Grammar and Evaluator
Implements: DATA_SPEC §§22–23 and Appendix I; IC §14
Invariants touched: §8.1 determinism; §8.2 fail closed; §8.15 versioning
Tests: registry, parity, evaluator, limit, security, and compatibility suites; PASS
Gates: P5 Verification commands; PASS
Ledger: CHG-P5-001
Out of scope: chapter shift absent approval and assessment orchestration
```

### Stop conditions

Stop on consumer divergence, arbitrary execution, float-dependent legal arithmetic, unapproved operation, guessed fact, raised limit to pass, or incompatible expression accepted.

## P6 — Deterministic Engine Core

**Codex model/setting:** 5.6 High, high reasoning  
**Depends on:** P5  
**Documents to load:** AGENTS.md §§8–10; Engine PRD §§5, 7–9, 16.2; Data Spec §§21–24, 35; IC §18.4  
**Milestone alignment:** Milestone A  
**Completeness criteria:** IC §18.4  
**Canonical paths introduced:** `app/engine/`, `tests/unit/engine/`, `tests/golden/`

### Prompt (paste verbatim into Codex)

Execute P6. First map the assessment contract through corpus and grammar and state risks to every touched invariant. Apply all standing doctrines. Implement pure deterministic orchestration for normalized assessment input, confirmed HS6 resolution, rule/pathway evaluation, general-origin checks, tariff and operational-status resolution, and evidence-requirement calculation. Use exactly the legal outcomes and determination bases in AGENTS.md §9. `eligible` is true only for legal outcome `eligible`; readiness dimensions remain separate.

Every missing/ambiguous/stale/unsupported fact, date, rule, tariff, direction, or persistence prerequisite returns the correct typed absence—never approximation. Enforce the exact five-country/nine-direction allowlist as versioned data/config and date-aware selection. Persona cannot change Engine fields. No NIM call or prose enters the decision path. Until P11, explicitly deny AI write/pass-through mutation. Use only P4 synthetic fixtures and label every golden case per IC §19 fields. Write contract/golden tests first for all six outcomes, all three bases, unsupported scope, missing facts, assessment dates, evidence/readiness separation, pathway alternatives, persona invariance, deterministic repeatability, and AI denial. Update architecture, Engine contract docs, coverage limitation, and ledger `CHG-P6-001`.

### Required tests

- `tests/unit/engine/test_assessment.py`, `test_fail_closed.py`, `test_scope.py`, `test_persona_invariance.py`, `test_ai_write_denial.py`.
- `tests/golden/test_synthetic_acceptance.py` with complete IC §19 metadata.
- Full pytest and Playwright.

### Verification (operator runs before accepting)

```powershell
python -m pytest tests/unit/engine tests/golden -q
python -m pytest -q --cov=app --cov-report=term-missing
npx --prefix e2e playwright test
python -m ruff check .
python -m mypy app tests
git diff --check
```

### Commit

```text
feat(engine): implement deterministic fail-closed assessment

Prompt: P6 — Deterministic Engine Core
Implements: ENGINE_PRD §§5, 7–9, 16.2; DATA_SPEC §§21–24, 35; IC §18.4
Invariants touched: §8.1–§8.4, §8.9–§8.10, §8.16, §8.19
Tests: Engine unit, denial, scope, persona, and synthetic golden suites; PASS
Gates: P6 Verification commands; PASS
Ledger: CHG-P6-001
Out of scope: persistence, HTTP APIs, NIM, and real corpus
```

### Stop conditions

Stop on probabilistic score, Boolean-as-authority, hidden approximation, geography expansion, AI mutation, persona-dependent result, invented legal fact, or changed golden expectation without governed reason.

## P7 — Atomic Freeze and Replay

**Codex model/setting:** 5.6 High, high reasoning  
**Depends on:** P6  
**Documents to load:** AGENTS.md §§6, 8.5–8.7; Engine PRD §§7.3–7.5; Data Spec §35; IC §§18.2, 18.4  
**Milestone alignment:** Milestone A  
**Completeness criteria:** IC §§18.2, 18.4  
**Canonical paths introduced:** `app/services/assessment_service.py`, `app/repositories/decision_records.py`, `app/replay/`, replay migrations/tests

### Prompt (paste verbatim into Codex)

Execute P7 and frame atomicity/replay risks before editing. Apply all standing doctrines. Persist each new assessment, immutable decision snapshot, complete required rule/tariff/provision provenance, and outbox-ready audit facts in one PostgreSQL transaction. If any required snapshot cannot freeze, persist nothing and emit typed failure, structured log with request ID, bounded metric, and operator guidance. Supporting provisions are deterministic, thin, bounded to five per source, and contain only the AGENTS.md fields.

Frozen replay reads only persisted snapshots. Missing/corrupt frozen data fails closed and never silently reads live corpus. Because this is greenfield, do not create legacy rows or `legacy_live_fallback`; document the compatibility concept only. Reassessment creates a new record and relationship, never overwrites history. Replay response labels frozen/current comparisons without changing the historical result. Write failure-first transaction tests: success, each freeze failure rollback, concurrent/idempotent writes, mutation denial, corpus supersession, missing snapshot, deterministic replay months-later simulation, tenant ownership, connection loss, pool exhaustion, and transaction semantics through the approved managed-Postgres runtime connection mode. Prove that decision, provenance, audit facts, and outbox insertion remain one PostgreSQL transaction without any Supabase API dependency. Enforce unit 90% and integration 75% as blocking at this prompt's close and update CI, architecture, replay runbook, metrics docs, and ledger `CHG-P7-001`.

### Required tests

- `tests/integration/test_atomic_assessment.py`, `test_freeze_rollback.py`, `test_reassessment_immutability.py`, `test_tenant_ownership.py`.
- `tests/replay/test_frozen_replay.py`, `test_missing_snapshot.py`, `test_corpus_supersession.py`.
- Full pytest/Playwright and enforced coverage.

### Verification (operator runs before accepting)

```powershell
docker compose up -d --wait postgres
python -m alembic upgrade head
python -m pytest tests/integration tests/replay -q
python -m pytest tests/unit -q --cov=app --cov-report=term-missing --cov-fail-under=90
python -m pytest tests/integration -q --cov=app --cov-append --cov-report=term-missing --cov-fail-under=75
npx --prefix e2e playwright test
python -m ruff check .
python -m mypy app tests
git diff --check
```

### Commit

```text
feat(replay): freeze decisions atomically and replay snapshots

Prompt: P7 — Atomic Freeze and Replay
Implements: ENGINE_PRD §§7.3–7.5; DATA_SPEC §35; IC §§18.2, 18.4
Invariants touched: §8.5 atomic freeze; §8.6 immutability; §8.7 replay integrity
Tests: atomicity, rollback, immutability, ownership, and frozen replay suites; PASS
Gates: P7 Verification commands and coverage floors; PASS
Ledger: CHG-P7-001
Out of scope: legacy rows and HTTP exposure
```

### Stop conditions

Stop on partial write, live fallback for frozen record, minted legacy state, historical mutation, unbounded snapshot, missing provenance, or lowered coverage floor.

## P8 — Machine and Operator API

**Codex model/setting:** 5.6 High  
**Depends on:** P7  
**Documents to load:** Engine PRD §11; IC §15; API/security tests; AGENTS.md §§20, 27  
**Milestone alignment:** Milestone A  
**Completeness criteria:** IC §15  
**Canonical paths introduced:** `app/api/v1/`, `schemas/api/v1/`, `docs/contracts/api-v1.md`, `tests/api/v1/`

### Prompt (paste verbatim into Codex)

Execute P8 with an endpoint inventory justified by approved capabilities; no route exists merely because an object exists. Apply all standing doctrines. Implement `/api/v1/` machine/operator endpoints for assessment submission, retrieval, replay, and approved corpus/status reads only. FastAPI is the sole decision-service boundary; no Supabase Data API, REST endpoint, RPC, or client library may bypass it. Protect with hashed/constant-time API-key validation, tenant context, authorization, bounded request bodies, typed versioned errors, request/correlation IDs, audit, timeouts, pagination where listed, and Redis rate limiting. Retriable mutations define idempotency scope/window, stored response, conflict behavior, and audit.

For every operation document all IC §15 fields. Never expose stack traces, SQL, raw provider payload, secrets, another tenant's object, or success after persistence failure. Preserve Engine fields byte-for-byte through serialization. Write contract tests first for happy paths and invalid key, tenant mismatch, IDOR, duplicate key, payload conflict, rate limit, unsupported scope, persistence failure, timeout, and schema compatibility. Enforce coverage floors. Update OpenAPI snapshot, API docs, architecture/security/runbook, and ledger `CHG-P8-001`. Out of scope: browser use, sessions, public identity, administration, NIM, institutional APIs.

### Required tests

- `tests/api/v1/test_assessments.py`, `test_replay.py`, `test_auth.py`, `test_idempotency.py`, `test_rate_limits.py`, `test_errors.py`, `test_openapi_contract.py`.
- Security IDOR/tenant tests and full regression suites.

### Verification (operator runs before accepting)

```powershell
docker compose up -d --wait
python -m pytest tests/api/v1 tests/security -q
python -m pytest tests/unit -q --cov=app --cov-fail-under=90
python -m pytest tests/integration -q --cov=app --cov-fail-under=75
curl.exe -i http://localhost:8000/api/v1/assessments
npx --prefix e2e playwright test
python -m ruff check .
python -m mypy app tests
git diff --check
```

### Commit

```text
feat(api): expose protected machine assessment contracts

Prompt: P8 — Machine and Operator API
Implements: ENGINE_PRD §11; IC §15
Invariants touched: §8.2 fail closed; §8.11 trust boundary; §8.12 ownership; §8.13 tenancy
Tests: API contract, auth, IDOR, idempotency, rate-limit, error, and OpenAPI suites; PASS
Gates: P8 Verification commands and coverage floors; PASS
Ledger: CHG-P8-001
Out of scope: browser, identity, admin, NIM, and institutional APIs
```

### Stop conditions

Stop on browser reuse of API key, UUID-as-auth, tenant leak, untyped error, undocumented route, weak idempotency, persistence failure returned as success, or coverage relaxation.

## P9 — Browser BFF and Session Boundary

**Codex model/setting:** 5.6 High  
**Depends on:** P8 and operator-approved DR-ID-01  
**Documents to load:** Engine PRD §§6.3, 11.1–11.3; IC §§15, 18.6; ADR-001; frontend/API clients  
**Milestone alignment:** Milestones A–B boundary  
**Completeness criteria:** IC §§15, 18.6  
**Canonical paths introduced:** `app/api/web/`, `frontend/src/api/client.ts`, `schemas/api/web/`, BFF tests/specs

### Prompt (paste verbatim into Codex)

Execute P9 only if DR-ID-01 is accepted by a dated operator entry. If not, stop with a decision request and no edits. Apply all standing doctrines. Build same-origin `/web/api/` BFF routes and the session-aware typed frontend client exactly per the approved identity/session model. Browser requests never contain `API_AUTH_KEY`, `NIM_API_KEY`, reusable backend credentials, or privileged tokens. Keep `/api/v1/` and `/web/api/` distinct.

Enforce object ownership, tenant/session binding, CSRF appropriate to the decision, secure cookie attributes, rotation/expiry/logout, bounded errors, request IDs, rate limiting, audit ownership, and persistence-failure rendering contract. If anonymous mode is approved, define honest ephemeral ownership and deny retrieval beyond it. The browser must not call Supabase Data APIs or receive project database URLs, database credentials, service-role keys, Supabase access tokens, or any reusable privileged credential. Supabase Auth remains disabled unless DR-ID-01 separately approves it; an anonymous/public Supabase key is not added merely because the database provider is Supabase. Document all IC §15 fields. Write failure-first auth/session/IDOR/CSRF tests and Playwright interactions for any BFF-served shell behavior. Scan built assets and browser network captures for secret names/values and direct Supabase traffic. Update architecture, security, privacy, API docs, runbook, and ledger `CHG-P9-001`.

### Required tests

- `tests/api/web/test_sessions.py`, `test_ownership.py`, `test_csrf.py`, `test_errors.py`, `test_secret_boundary.py`.
- `e2e/bff-boundary.spec.ts`: interaction, expired session, typed retry, and network-secret denial.
- Full regression and coverage floors.

### Verification (operator runs before accepting)

```powershell
docker compose up -d --wait
python -m pytest tests/api/web tests/security -q
npm --prefix frontend run build
if (rg -n "API_AUTH_KEY|NIM_API_KEY|VITE_API_KEY" frontend/dist frontend/src) { exit 1 }
npx --prefix e2e playwright test e2e/bff-boundary.spec.ts
python -m pytest tests/unit -q --cov=app --cov-fail-under=90
python -m pytest tests/integration -q --cov=app --cov-fail-under=75
npx --prefix e2e playwright test
git diff --check
```

### Commit

```text
feat(web): establish session-bound browser BFF

Prompt: P9 — Browser BFF and Session Boundary
Implements: ENGINE_PRD §§6.3, 11.1–11.3; IC §§15, 18.6; DR-ID-01
Invariants touched: §8.11 browser-machine trust; §8.12 ownership; §8.13 tenancy
Tests: BFF session, ownership, CSRF, errors, secret scans, and Playwright boundary; PASS
Gates: P9 Verification commands; PASS
Ledger: CHG-P9-001
Out of scope: public identity beyond DR-ID-01 and institutional access
```

### Stop conditions

Stop without DR-ID-01, or on secret in browser, crossed API family, UUID authorization, weak cookie/CSRF, tenant leak, invented identity/KYC, or unreviewed personal data.

## P10 — Transactional Outbox and Events

**Codex model/setting:** 5.6 High, high reasoning  
**Depends on:** P9  
**Documents to load:** Data Spec §28 and Appendix J; IC §§16–18.5; current transactions/audit  
**Milestone alignment:** Platform Phase 0 foundation  
**Completeness criteria:** IC §§16–17, 18.5  
**Canonical paths introduced:** `app/events/`, `schemas/events/`, `docs/contracts/events/`, `tests/events/`

### Prompt (paste verbatim into Codex)

Execute P10 and map each producer transaction before editing. Apply all standing doctrines. Evaluate the full IC §16 catalogue. Implement producing contracts for `assessment.*`, `trade_record.created/updated`, `evidence.required/declared`, `source.superseded`, and `corridor_status.changed` only where capability exists. Define other versioned contracts with `capability_not_enabled`; a contract is not a runtime claim.

Use the IC §17 envelope verbatim with every listed field. Default to at-least-once delivery, atomic outbox insertion with business write, idempotent consumers, bounded payloads, privacy/authority classes, no raw documents or sensitive free text, no global-order assumption, and aggregate-key sequencing with duplicate/gap/replay handling where required. Implement dispatcher lease/retry/backoff, DLQ, replay authorization/audit, metrics, and runbook. Write failure-first tests for atomicity, crash windows, duplicate, loss simulation, out-of-order, poison message, DLQ, replay, tenant/privacy isolation, and schema compatibility. Update architecture, event catalogue, observability, and ledger `CHG-P10-001`.

### Required tests

- `tests/events/test_envelope.py`, `test_outbox_atomicity.py`, `test_dispatch.py`, `test_idempotency.py`, `test_ordering.py`, `test_dlq.py`, `test_replay.py`, `test_disabled_contracts.py`.
- Full regression and coverage floors.

### Verification (operator runs before accepting)

```powershell
docker compose up -d --wait postgres
python -m pytest tests/events -q
python scripts/generate_json_schemas.py --check
python -m pytest tests/unit -q --cov=app --cov-fail-under=90
python -m pytest tests/integration -q --cov=app --cov-fail-under=75
npx --prefix e2e playwright test
python -m ruff check .
python -m mypy app tests
git diff --check
```

### Commit

```text
feat(events): add atomic outbox and versioned contracts

Prompt: P10 — Transactional Outbox and Events
Implements: DATA_SPEC §28; IC §§16–17, 18.5
Invariants touched: §8.5 atomicity; §8.8 authority; §8.13 tenancy; §8.15 versioning
Tests: envelope, atomicity, delivery, ordering, DLQ, replay, and disabled-contract suites; PASS
Gates: P10 Verification commands; PASS
Ledger: CHG-P10-001
Out of scope: enabling institutional and outcome workflows
```

### Stop conditions

Stop on non-atomic event, raw sensitive payload, global ordering assumption, non-idempotent consumer, hidden enabled workflow, silent loss, or unaudited replay.

## P11 — NIM Assistant and Deterministic Fallback

**Codex model/setting:** 5.6 High  
**Depends on:** P10; external wiring additionally requires DR-AI-01  
**Documents to load:** AGENTS.md §§9, 26; Engine PRD §§6.5, 12; Data Spec §39; ADR-003; assistant schemas/tests  
**Milestone alignment:** Milestone B  
**Completeness criteria:** Engine PRD §12; IC §§18.4, 18.6  
**Canonical paths introduced:** `app/assistant/`, `app/api/v1/assistant.py`, BFF assistant route, assistant tests/spec

### Prompt (paste verbatim into Codex)

Execute P11. Apply all standing doctrines. NIM is additive, degradable, and never a decision authority. Implement capped 2,000-character intake and explanation contracts, persona modes and response types exactly from AGENTS.md §9, candidate-fact confirmation, deterministic renderer, `explanation_fallback_used`, timeout/retry/circuit breaker, safe-cardinality metrics, and transcript-safe structured logs without raw sensitive input. Engine-owned fields pass through unchanged.

External provider calls are allowed only with accepted DR-AI-01; otherwise implement deterministic-only mode and make every gate pass. Provider failure, malformed output, prompt injection, invented citation, or write attempt falls back and cannot block/corrupt assessment. Never write to legal corpus, decision snapshot fields, authority, or confirmed user facts. Write denial/fallback tests first, including provider outage and persona invariance. Add BFF Playwright coverage for degraded explanation if UI surface exists. Update architecture, AI/security/privacy docs, runbook, and ledger `CHG-P11-001`.

### Required tests

- `tests/assistant/test_contract.py`, `test_input_limit.py`, `test_deterministic_renderer.py`, `test_circuit_breaker.py`, `test_write_denial.py`, `test_prompt_injection.py`, `test_engine_passthrough.py`.
- `e2e/nim-degraded.spec.ts` if the BFF exposes the interaction.
- Full regression and coverage.

### Verification (operator runs before accepting)

```powershell
python -m pytest tests/assistant -q
npx --prefix e2e playwright test e2e/nim-degraded.spec.ts
python -m pytest tests/unit -q --cov=app --cov-fail-under=90
python -m pytest tests/integration -q --cov=app --cov-fail-under=75
npx --prefix e2e playwright test
python -m ruff check .
python -m mypy app tests
git diff --check
```

### Commit

```text
feat(nim): add degradable assistant with deterministic fallback

Prompt: P11 — NIM Assistant and Deterministic Fallback
Implements: ENGINE_PRD §§6.5, 12; DATA_SPEC §39; DR-AI-01
Invariants touched: §8.1 deterministic ownership; §8.19 AI degradability
Tests: assistant contract, limit, fallback, breaker, injection, denial, and pass-through; PASS
Gates: P11 Verification commands; PASS
Ledger: CHG-P11-001
Out of scope: external provider when DR-AI-01 is unapproved and all AI decision writes
```

### Stop conditions

Stop on unapproved provider, user-input logging, fabricated source, AI field mutation, missing deterministic fallback, raised input cap, or provider outage blocking assessment.

## P12 — Trader Frontend

**Codex model/setting:** 5.6 High; two sessions permitted  
**Depends on:** P11 and DR-ID-01 for retrieval behavior  
**Documents to load:** Engine PRD §§10, 6.4; Platform PRD product surfaces; frontend/BFF contracts; WCAG 2.2 AA references already captured in repo  
**Milestone alignment:** Milestone B  
**Completeness criteria:** Engine PRD §10; IC §§15, 18.6  
**Canonical paths introduced:** `frontend/src/features/assessment/`, `frontend/src/i18n/`, `e2e/trader-journey*.spec.ts`, `e2e/accessibility.spec.ts`

### Prompt (paste verbatim into Codex)

Execute P12. Before editing, inventory BFF contracts and design every state. Apply all standing doctrines and the approved React/TS/Vite/Tailwind stack. Build the Engine PRD §10.1 trader journey through `/web/api/` only: guided typed input, explicit HS confirmation, assessment, multi-state result, provenance/citations, evidence readiness, operational status, frozen replay linkage, and clearly separated AI explanation. Never reduce result to a single Boolean badge or imply institutional authority.

Render explicit loading, unsupported, insufficient, empty, validation, retryable error, session expiry, degraded NIM, persistence failure, and success states. Meet WCAG 2.2 AA: semantic structure, full keyboard use, visible focus, labels/errors, live-region restraint, contrast, reduced motion, target size, and mobile layouts. English and French journeys are complete; machine-drafted French remains visibly “Draft — pending human review” in footer and coverage until a dated operator approval exists. Do not self-remove it.

Write component contracts and Playwright specs first. Use axe in every primary page state; run desktop and mobile. Never expose secrets or raw internal errors. Update README user journey, architecture, accessibility notes, privacy/security, and ledger `CHG-P12-001`. If split, checkpoint only after typed state model, shell, and tests are coherent. Out of scope: payment, KYC, uploads/OCR, institution filing, unsupported geography, authoritative French approval.

### Required tests

- Frontend unit tests for state reducer, typed client mapping, result separation, and i18n completeness.
- `e2e/trader-journey-en.spec.ts`, `trader-journey-fr.spec.ts`, `trader-states.spec.ts`, `accessibility.spec.ts`, `mobile-journey.spec.ts`, `browser-secrets.spec.ts`.
- Each §10.2 state, keyboard journey, axe, mobile, provenance/replay, draft-French disclosure.

### Verification (operator runs before accepting)

```powershell
docker compose up -d --wait
npm --prefix frontend run lint
npm --prefix frontend run typecheck
npm --prefix frontend run test
npm --prefix frontend run build
npx --prefix e2e playwright test e2e/trader-journey-en.spec.ts e2e/trader-journey-fr.spec.ts e2e/trader-states.spec.ts e2e/accessibility.spec.ts e2e/mobile-journey.spec.ts e2e/browser-secrets.spec.ts
python -m pytest -q
npx --prefix e2e playwright test
git diff --check
```

### Commit

```text
feat(trader): deliver accessible bilingual assessment journey

Prompt: P12 — Trader Frontend
Implements: ENGINE_PRD §§6.4, 10; PLATFORM_PRD product surfaces
Invariants touched: §8.3 unsupported scope; §8.4 result separation; §8.11 trust; §8.19 AI
Tests: frontend state/i18n plus full EN/FR, states, axe, mobile, replay, and secret E2E; PASS
Gates: P12 Verification commands; PASS
Ledger: CHG-P12-001
Out of scope: KYC, payment, evidence files, filing, and unapproved French finalization
```

### Stop conditions

Stop on API-key browser use, inaccessible critical path, missing state, Boolean-only result, institutional impersonation, silent French approval, new framework, or Playwright/axe regression.

## P13 — Corridor Profiles and Coverage Disclosure

**Codex model/setting:** 5.6 High  
**Depends on:** P12  
**Documents to load:** Engine PRD §§5.1, 9.3, 14; AGENTS.md §§10–12, 25; IC §20.2; existing manifests/UI  
**Milestone alignment:** Milestone B–C  
**Completeness criteria:** IC §20.2  
**Canonical paths introduced:** `manifests/coverage/coverage.json`, generator/validator, corridor/coverage UI and tests

### Prompt (paste verbatim into Codex)

Execute P13. Apply all standing doctrines and never author corridor facts. Build sourced corridor profile contracts and a self-contained public coverage page generated from `manifests/coverage/coverage.json`. For every directed pair distinguish represented country, allowlist, promoted legal corpus, tariff corpus, golden coverage, published profile, real transaction testing, institutional workflow, production support, language, public claim, provenance, and synthetic/source status. No field derives a stronger claim from allowlist presence.

Generate UI/data from one manifest and fail CI on divergence or claim unsupported by runtime release manifests. Missing profiles render explicit absence. Keep only approved Tier A/B/C labels; this prompt does not create future Tier C data. Show limitations prominently, including synthetic corpus and French draft state. Write tests first for manifest schema, reconciliation, negative overclaim, generated page, unpublished allowlist-only directions, and Playwright manifest/UI parity. Update COVERAGE, architecture, README, and ledger `CHG-P13-001`.

### Required tests

- `tests/coverage/test_manifest.py`, `test_runtime_reconciliation.py`, `test_claim_denials.py`.
- `e2e/coverage.spec.ts`: exact manifest truth, provenance, limitations, missing profile.
- Full regression.

### Verification (operator runs before accepting)

```powershell
python scripts/generate_coverage.py --check
python scripts/validate_coverage.py manifests/coverage/coverage.json
python -m pytest tests/coverage -q
npx --prefix e2e playwright test e2e/coverage.spec.ts
python -m pytest -q
npx --prefix e2e playwright test
git diff --check
```

### Commit

```text
feat(coverage): generate honest corridor disclosure

Prompt: P13 — Corridor Profiles and Coverage Disclosure
Implements: ENGINE_PRD §§5.1, 9.3, 14; IC §20.2
Invariants touched: §8.3 unsupported scope; §8.17 transparent coverage; §8.18 test evidence
Tests: manifest, reconciliation, denial, and coverage-page E2E suites; PASS
Gates: P13 Verification commands; PASS
Ledger: CHG-P13-001
Out of scope: new geography, Tier C data, and unsupported public claims
```

### Stop conditions

Stop on invented profile, inferred claim, allowlist conflation, alternate tier, synthetic-as-market evidence, page/manifest drift, or geography expansion.

## P14 — Golden Governance and Real-Source Path

**Codex model/setting:** 5.6 High  
**Depends on:** P13; operator sources optional  
**Documents to load:** Engine PRD §16.2; IC §§18.3, 19; corpus pipeline/manifests/golden tests  
**Milestone alignment:** Milestone C  
**Completeness criteria:** IC §§18.3, 19  
**Canonical paths introduced:** `tests/golden/cases/`, `scripts/golden/`, golden governance docs

### Prompt (paste verbatim into Codex)

Execute P14. Apply all standing doctrines. Expand the governed golden runner and catalogue, not assessment geography. Every case contains stable ID, source/synthetic class, rationale, normalized input, assessment/effective date, expected legal outcome and basis, pathway, provenance, supported scope, owner, and change history. Synthetic cases remain excluded from coverage claims.

If operator-supplied source documents exist, ingest them only through P4 and stop at every review/promotion approval. If none exist, complete the harness with labeled synthetic cases and record the real-source gap; never fabricate law. A golden expectation changes only with a classified reason: prior expectation wrong, source/law/schema changed, or implementation defect; require operator/corpus-steward review for source/law reasons. Write tests first for schema, deterministic repetition, provenance, date boundaries, mutation/change reason, manifest linkage, and claim firewall. Update golden governance, COVERAGE, ledger `CHG-P14-001`, and manifests only to verified truth.

### Required tests

- `tests/golden/test_catalogue_contract.py`, `test_reproduction.py`, `test_change_governance.py`, `test_release_linkage.py`, `test_claim_firewall.py`.
- Full regression and coverage.

### Verification (operator runs before accepting)

```powershell
python scripts/golden/validate_cases.py tests/golden/cases
python -m pytest tests/golden -q
python scripts/golden/run.py --repeat 3
python scripts/validate_coverage.py manifests/coverage/coverage.json
python -m pytest -q
npx --prefix e2e playwright test
git diff --check
```

### Commit

```text
test(golden): govern deterministic acceptance evidence

Prompt: P14 — Golden Governance and Real-Source Path
Implements: ENGINE_PRD §16.2; IC §§18.3, 19
Invariants touched: §8.1 determinism; §8.9 authority; §8.18 test evidence
Tests: golden catalogue, reproduction, change, linkage, and claim-firewall suites; PASS
Gates: P14 Verification commands; PASS
Ledger: CHG-P14-001
Out of scope: geography expansion and absent real corpus, recorded as a blocker
```

### Stop conditions

Stop on invented source, changed expected output merely to pass, missing provenance/owner, synthetic coverage claim, implicit promotion, or new direction.

## P15 — Observability and Operations

**Codex model/setting:** 5.6 High  
**Depends on:** P14  
**Documents to load:** Engine PRD §15; Data Spec §§42, 44; IC §§18.9, 21; all failure modes/runbooks  
**Milestone alignment:** Milestone A operational hardening  
**Completeness criteria:** IC §§18.9, 21  
**Canonical paths introduced:** `app/observability/`, `docs/runbooks/{corpus,database,events,security,release}/`, alert rules/tests

### Prompt (paste verbatim into Codex)

Execute P15 by inventorying every existing failure mode and owner. Apply all standing doctrines. Standardize JSON logs with request/correlation IDs, safe exception taxonomy, bounded metrics/histograms, health/readiness dependencies, tracing/error-hook interfaces, and alerts for freeze failure, unsupported/legacy fallback attempt, NIM degraded mode, browser auth/session failure, persistence failure, pool pressure, outbox lag/DLQ, corpus quarantine, manifest drift, and backup/restore failure. Do not log secrets, raw sensitive text, or high-cardinality IDs as metric labels.

Implement backup jobs and restore into an isolated environment with evidence contracts; never overwrite production during verification. For managed Supabase Postgres, distinguish provider daily backup/PITR from encrypted off-provider logical exports, record RPO/RTO, restore database roles and credentials safely, and rehearse restore into a separate project/database. Explicitly state that database backup does not back up object-store contents. Back up immutable corpus artifacts independently and verify object versions, retention/lock, checksums, and restore. Deliver applicable IC §21 runbooks for corpus, DB, events, security/privacy, and release/recovery, including `docs/runbooks/database/supabase-operations.md`, `backup-and-pitr.md`, `isolated-restore.md`, and `provider-exit.md` when DR-INFRA-01 selects Supabase. Each runbook contains purpose, trigger, prerequisites, role, exact steps, verification, failure, escalation, audit evidence, rollback, closure. Defer institutional runbooks explicitly. Write operational failure tests first, including log redaction, metric labels, alerts, backup integrity, isolated restore, role recovery, frozen-history verification, object/database reconciliation, and degraded modes. Update architecture/security/README and ledger `CHG-P15-001`.

### Required tests

- `tests/operational/test_logging.py`, `test_metrics.py`, `test_alerts.py`, `test_backup_restore.py`, `test_database_object_reconciliation.py`, `test_degraded_modes.py`.
- Runbook structure validation and full regression.

### Verification (operator runs before accepting)

```powershell
python -m pytest tests/operational -q
python scripts/validate_runbooks.py docs/runbooks
python scripts/backup.py --target manifests/backups/verification
python scripts/restore_verify.py --source manifests/backups/verification --isolated
python -m pytest -q
npx --prefix e2e playwright test
python -m ruff check .
python -m mypy app tests scripts
git diff --check
```

### Commit

```text
feat(ops): add observable failure modes and recovery runbooks

Prompt: P15 — Observability and Operations
Implements: ENGINE_PRD §15; DATA_SPEC §§42, 44; IC §§18.9, 21
Invariants touched: §8.2 fail closed; §8.5 freeze; §8.7 replay; §8.11 auth boundary
Tests: logging, metrics, alerts, backup/restore, degraded-mode, and runbook suites; PASS
Gates: P15 Verification commands; PASS
Ledger: CHG-P15-001
Out of scope: institutional integration runbooks and production provider setup
```

### Stop conditions

Stop on sensitive logging, unbounded labels, destructive restore, unverifiable backup, missing owner/escalation, silent new failure, or runbook claiming unbuilt capability.

## P16 — Full CI, Manifests, and Load Gates

**Codex model/setting:** 5.6 High  
**Depends on:** P15 and accepted DR-NFR-01  
**Documents to load:** Engine PRD §16; IC §§20.3–20.5, 22; ADR-005; CI/manifests/debt  
**Milestone alignment:** Milestone A release gate  
**Completeness criteria:** IC §§20.3–20.5, 22  
**Canonical paths introduced:** `tests/load/`, `scripts/load/`, `manifests/release/`, pipeline/integration manifests, completed CI

### Prompt (paste verbatim into Codex)

Execute P16 only with accepted DR-NFR-01 containing concrete budgets. Otherwise stop without edits. Apply all standing doctrines. Cross-check Engine PRD §16.1 and IC §22 and make CI block on formatting, lint, strict types, unit/integration coverage, migration up/down, schema drift, API/event contracts, corpus/golden/replay, security/privacy, dependency and secret scanning, frontend build, Playwright desktop/mobile/axe/EN/FR, manifest generation, backup/restore, production image build, and load gates. Local PostgreSQL remains the deterministic mandatory CI baseline. When DR-INFRA-01 selects managed Supabase, add a separately credentialed staging compatibility gate for migrations, required extensions, runtime-role privileges, atomic transactions, pool exhaustion/recovery, and restore—not a production test and not a replacement for local CI. Local commands and CI commands must be identical for each environment-specific gate.

Create load harness/report contracts implementing DR-NFR-01 verbatim for 10c and 100c, with environment, commit SHA from Git, dataset manifest, warm-up, duration/request count, route class, latency distribution, error rate, resource signals, connection mode, application pool size, provider plan/limits, result, timestamp, and artifact checksum. Never load-test production, invent SHA/result/path, exceed provider-authorized limits, or lower a threshold. Diagnostic runs are visibly non-release evidence.

Generate complete application and pipeline manifests and a no-integrations integration manifest. Pull known limitations, blockers, and debt from registers; fail on divergence. Write CI/meta-tests and load-report validation first. Update architecture, release docs, testing docs, ledger `CHG-P16-001`.

### Required tests

- `tests/load/test_report_contract.py`, `test_budget_enforcement.py`, `test_diagnostic_label.py`.
- CI control-presence/parity, manifest completeness/drift, dependency/secret scan.
- When DR-INFRA-01 selects Supabase: staging-only migration/extension/role/atomicity/pool/restore compatibility tests, with production targets explicitly denied.
- Entire suite and real 10c/100c operator runs.

### Verification (operator runs before accepting)

```powershell
docker compose up -d --wait
python -m alembic upgrade head
python -m pytest -q --cov=app --cov-report=term-missing
npm --prefix frontend run lint
npm --prefix frontend run typecheck
npm --prefix frontend run build
npx --prefix e2e playwright test
python scripts/load/run.py --concurrency 10 --mode release --output manifests/release/load-10c.json
python scripts/load/run.py --concurrency 100 --mode release --output manifests/release/load-100c.json
python scripts/load/validate.py manifests/release/load-10c.json manifests/release/load-100c.json
python scripts/generate_manifests.py --check
docker compose build
python -m alembic downgrade base
python -m alembic upgrade head
git diff --check
```

### Commit

```text
ci(release): enforce complete quality and load gates

Prompt: P16 — Full CI, Manifests, and Load Gates
Implements: ENGINE_PRD §16; IC §§20.3–20.5, 22; DR-NFR-01
Invariants touched: §8.1–§8.20 release enforcement
Tests: CI parity, manifest, load-report, budget, diagnostic, and full product suites; PASS
Gates: P16 Verification commands including 10c/100c; PASS
Ledger: CHG-P16-001
Out of scope: production deployment and integrations
```

### Stop conditions

Stop without DR-NFR-01, on threshold reduction, fabricated evidence/SHA, stale artifact, diagnostic-as-release evidence, skipped gate, unpinned vulnerable dependency, or any red suite.

## P17 — Production Deployment and Milestone A Evidence

**Codex model/setting:** 5.6 High  
**Depends on:** P16; accepted DR-PRIV-01 and DR-INFRA-01; production provider/operator access  
**Documents to load:** Engine PRD §§15.2, 18 Milestone A; IC §§20–22; production/security/privacy/runbooks; decision register  
**Milestone alignment:** Milestone A  
**Completeness criteria:** IC §§20–22  
**Canonical paths introduced:** `compose.production.yaml`, production deployment/environment docs, release evidence manifest

### Prompt (paste verbatim into Codex)

Execute P17 only when DR-PRIV-01 and DR-INFRA-01 are accepted and the operator supplies target details. Codex must not deploy, provision Supabase, or record Milestone A; it prepares artifacts and commands for the operator. Apply all standing doctrines.

Create hardened production Compose contract for application services, non-root/read-only containers where feasible, explicit migrations, health/resource limits, TLS/reverse-proxy contract, secret references rather than values, immutable object provider, Redis limited to approved roles, logging/metrics endpoints, image digests, rollback, and zero browser secrets. When DR-INFRA-01 selects managed Supabase Postgres, provision no database in production Compose. Document the operator-owned Supabase project, approved region/residency and plan, PostgreSQL version/extensions, TLS, IPv4/IPv6 reachability, direct admin connection for Alembic/backup/restore, least-privilege runtime connection using the approved direct or session-pool mode, connection limits/application pool size, PITR/retention, encrypted off-provider logical export, monitoring/alerts, cost controls, isolated restore rehearsal, outage procedure, and provider exit. Supabase Data API, Auth, Storage for corpus, Realtime, Edge Functions, and service-role keys remain disabled unless separately approved. Create `.env.production.example` with names only. Write deployment, rollback, key rotation, backup/restore, incident, provider-exit, and evidence-capture runbooks. Validate the complete Milestone A checklist and generate a candidate evidence report that remains `UNVERIFIED` until operator pastes actual outputs and signs `DECISIONS.md`.

Write configuration/security tests first. Update README, ARCHITECTURE, SECURITY, privacy/data governance, manifests, ledger `CHG-P17-001`. Never claim deployed, externally monitored, restored, or Milestone A until actual operator evidence exists. No real personal data unless every DR-PRIV-01 control is deployed.

### Required tests

- `tests/operational/test_production_config.py`, `test_secret_references.py`, `test_database_connection_separation.py`, `test_supabase_feature_denials.py`, `test_container_hardening.py`, `test_release_evidence_contract.py`.
- Production Compose config/image/security scan, full suite, staging deploy/rollback/restore rehearsal performed by operator.

### Verification (operator runs before accepting)

```powershell
docker compose -f compose.production.yaml config --quiet
docker compose -f compose.production.yaml build
python -m pytest tests/operational -q
python scripts/validate_manifests.py manifests
python scripts/validate_runbooks.py docs/runbooks
python -m pytest -q
npx --prefix e2e playwright test
docker compose -f compose.production.yaml up -d --wait
if (-not $env:PRODUCTION_HOST) { throw 'Set PRODUCTION_HOST to the approved deployment hostname' }
curl.exe -fsS "https://$env:PRODUCTION_HOST/health/live"
curl.exe -fsS "https://$env:PRODUCTION_HOST/health/ready"
git diff --check
```

The host commands intentionally require the operator-managed `PRODUCTION_HOST` environment value. Pass additionally requires operator-performed deploy, migration, external monitoring, backup, isolated restore, rollback rehearsal, evidence capture, and dated Milestone A entry. Codex must not make that entry.

### Commit

```text
feat(deploy): define hardened production release contract

Prompt: P17 — Production Deployment and Milestone A Evidence
Implements: ENGINE_PRD §§15.2, 18 Milestone A; IC §§20–22; DR-PRIV-01; DR-INFRA-01
Invariants touched: §8.2 fail closed; §8.5–§8.7 persistence/replay; §8.11 secrets; §8.13 tenancy
Tests: production config, secret, hardening, evidence, full suite, and operator rehearsal; PASS
Gates: P17 Verification and operator Milestone A evidence; PASS
Ledger: CHG-P17-001
Out of scope: unapproved personal data, integrations, and geography expansion
```

### Stop conditions

Stop without privacy/infrastructure decisions, on embedded secret, admin credential used by runtime, direct browser-to-Supabase data access, unapproved Supabase service, implicit migration, mutable artifact, missing database or object-store rollback/restore proof, invented host/evidence, or Codex self-recording Milestone A.

## P18 — Investor Demo Pack

**Codex model/setting:** 5.6 High  
**Depends on:** P17 and operator-recorded Milestone A  
**Documents to load:** Strategy §§6, 13–18, 27–31; Doctrine §§3, 10–16, 24, 39–40; runtime manifests; coverage; demo surfaces  
**Milestone alignment:** investor-demonstrable Platform Phase 0  
**Completeness criteria:** IC §§20, 23; verified runtime only  
**Canonical paths introduced:** `docs/runbooks/DEMO_RUNBOOK.md`, `docs/product/DEMO_NARRATIVE.md`, `e2e/investor-demo.spec.ts`, demo manifest/fixtures

### Prompt (paste verbatim into Codex)

Execute P18 only after Milestone A is operator-recorded. Apply all standing doctrines. Create an investor demo that proves only Phase 0 deterministic truth: trader journey → typed determination → atomic freeze → frozen replay after current-corpus contrast → provenance → coverage disclosure → corridor intelligence. Use a dedicated isolated demo namespace and visibly label every datum synthetic or source-backed on-screen and in the runbook. Never describe synthetic/golden evidence as market evidence.

Write an exact presenter script with preflight, reset, timing, expected screens, typed failure recovery, degraded-NIM path, backup route, cleanup, and limitations. Narrative may use Strategy/Doctrine for positioning but must label pilot, shadow, institutional intake, reuse, finance/customs/insurance integration, expansion, and network effects as roadmap. No institutional impersonation. Create a Playwright spec executing the exact script and asserting deterministic fields, snapshot/replay, disclosures, coverage truth, mobile-critical view, and no external-provider dependency. Generate demo data only via governed synthetic pipeline. Update README/coverage/release manifest and ledger `CHG-P18-001`.

### Required tests

- `e2e/investor-demo.spec.ts`: exact scripted journey, reset, degraded fallback, replay, coverage, disclosures.
- Demo manifest/schema and isolation tests.
- Full pytest and Playwright regression.

### Verification (operator runs before accepting)

```powershell
docker compose up -d --wait
python scripts/demo/reset.py --namespace investor-demo
python scripts/demo/validate.py
npx --prefix e2e playwright test e2e/investor-demo.spec.ts
python -m pytest -q
npx --prefix e2e playwright test
python scripts/validate_manifests.py manifests
git diff --check
```

### Commit

```text
feat(demo): deliver evidence-backed investor demonstration

Prompt: P18 — Investor Demo Pack
Implements: PLATFORM_PRD Phase 0; ENGINE_PRD Milestone A; IC §§20, 23
Invariants touched: §8.3 scope; §8.4 separation; §8.17 coverage; §8.18 test evidence; §8.19 AI
Tests: investor-demo E2E, demo isolation/manifest, and full regression suites; PASS
Gates: P18 Verification commands; PASS
Ledger: CHG-P18-001
Out of scope: roadmap capabilities, real transaction proof, and institutional authority
```

### Stop conditions

Stop without Milestone A, on fabricated demo evidence, hidden synthetic label, roadmap-as-current claim, provider dependency, institutional impersonation, or script/test divergence.

## P19 — Tier C Intelligence and Corridor Expansion

### P19 Track 1 — Tier C Advisory Intelligence Layer

**Codex model/setting:** 5.6 High  
**Depends on:** P18  
**Documents to load:** AGENTS.md §§10–13; Data Spec §25; Strategy §18; coverage and assessment contracts  
**Milestone alignment:** post-Phase 0 advisory extension  
**Completeness criteria:** IC §§7–10, 15, 18.1–18.3, 20.2  
**Canonical paths introduced:** route/node domain, migrations, advisory pipeline, Tier C UI/tests

### Prompt (paste verbatim into Codex)

Execute P19 Track 1 once. Apply all standing doctrines. Build the Data Spec §25 `Route`, `RouteVersion`, `RouteLeg`, and `TradeNode` advisory model for the FUTURE_CANDIDATE set: BFA, CMR, CIV, COD, GHA, KEN, NGA, RWA, SEN plus AGENTS.md §11 regional-node countries. This is advisory architecture, not assessment scope.

Hard boundaries: Tier C must not produce a Transaction Assurance Determination; a route never expands assessment scope; missing routes return typed absence; only Tier A/B/C labels exist; Tier C never enters the runtime allowlist, Engine coverage claims, or golden acceptance counts. Codex must never author route, node, institution, or friction facts. Operator sources use the P4 pipeline; otherwise use labeled synthetic demo fixtures excluded from public surfaces.

Implement date-aware sourced storage separate from legal corpus, provenance, advisory authority, APIs/BFF/UI only for available approved data, and prominent tier/provenance/“Advisory only — no assessment claim” disclosure. Regenerate coverage to distinguish tiers without inflating claims. Write rejection tests first proving every Tier C direction fails assessment and cannot navigate into assessment UI. Update architecture, coverage, demo expansion-story addendum, investor demo spec, runbooks, and ledger `CHG-P19-T1-001`.

### Required tests

- Route/node schema, migration, temporal, provenance, and absence tests.
- `tests/contract/test_tier_c_assessment_denial.py`.
- `e2e/tier-c.spec.ts`, `tier-c-assessment-denial.spec.ts`, updated `coverage.spec.ts` and `investor-demo.spec.ts`.
- Full regression.

### Verification (operator runs before accepting)

```powershell
python -m alembic upgrade head
python -m pytest tests/contract/test_tier_c_assessment_denial.py tests/routes -q
npx --prefix e2e playwright test e2e/tier-c.spec.ts e2e/tier-c-assessment-denial.spec.ts e2e/coverage.spec.ts e2e/investor-demo.spec.ts
python scripts/validate_coverage.py manifests/coverage/coverage.json
python -m pytest -q
npx --prefix e2e playwright test
git diff --check
```

### Commit

```text
feat(corridors): add Tier C advisory intelligence layer

Prompt: P19 Track 1 — Tier C Advisory Intelligence Layer
Implements: DATA_SPEC §25; AGENTS.md §§11–13; IC §§7–10, 15, 18, 20.2
Invariants touched: §8.2 fail closed; §8.3 unsupported; §8.17 coverage; §8.18 synthetic truth
Tests: route contracts, assessment denial, Tier C UI, coverage, demo, and full regression; PASS
Gates: P19 Track 1 Verification commands; PASS
Ledger: CHG-P19-T1-001
Out of scope: assessment expansion and unsourced advisory facts
```

### Stop conditions

Stop on assessment from Tier C, allowlist mutation, invented advisory fact, alternate tier, missing disclosure/provenance, public synthetic data, or coverage-count inclusion.

### P19 Track 2 — Corridor Expansion Template

**Codex model/setting:** 5.6 High, high reasoning  
**Depends on:** P19 Track 1; dated corridor-specific operator approval  
**Parameters:** `<ORIGIN>`, `<DESTINATION>`, `<DIRECTIONS>`, `<HS_FAMILIES>`, `<TARIFF_YEARS>`, `<SOURCE_DOCUMENTS>`  
**Milestone alignment:** approved coverage expansion  
**Completeness criteria:** IC §§12–14, 18.3–18.4, 19–20, 23  
**Canonical paths introduced:** governed source/release/golden/profile artifacts determined by existing generators; no ad hoc path

### Prompt (paste verbatim into Codex)

Execute `P19/<ORIGIN>-<DESTINATION>` with parameters `<ORIGIN>`, `<DESTINATION>`, `<DIRECTIONS>`, `<HS_FAMILIES>`, `<TARIFF_YEARS>`, and `<SOURCE_DOCUMENTS>`. Begin by validating that every slot has been replaced with a concrete value. Apply all standing doctrines. This template is the only assessment-geography expansion mechanism.

Stage 1 — Scope approval. Locate a dated operator entry in `DECISIONS.md` granting scope, corpus, security, test, and release-manifest approval for these exact parameters. Cite it. If absent/mismatched, halt with no edits. Never create or amend approval.

Stage 2 — Source intake. Verify every source is operator-supplied and accessible. Ingest through P4 with fingerprints, immutable raw/extraction artifacts, provenance, quarantine, review, and explicit operator promotion. No sources means halt; there is no synthetic path to assessment expansion. Never author or infer legal content.

Stage 3 — Corpus promotion. After operator review/promotion evidence, create an immutable signed release bundle and complete manifest. Verify date-aware resolution for every tariff year and direction. On ambiguity or absence, halt and retain only truthful completed-stage artifacts.

Stage 4 — Golden acceptance. Add IC §19 cases tied to promoted entries, at least one per direction that fails before expansion, plus negative/date-boundary cases. Do not change expectations to match output. Obtain required corpus-steward review.

Stage 5 — Allowlist. Only now update versioned allowlist data. Add a contract test asserting it exactly equals directions backed by a promoted release manifest. No code-level corridor branches.

Stage 6 — Publication truth. Regenerate coverage and profiles from runtime truth. Add reconciliation rows distinguishing allowlist, promoted corpus, golden, profile, real transaction, workflow, support, and public claim. Allowlist alone is never publication.

Stage 7 — Close. Update demo expansion story, traceability, ledger entry `CHG-P19-<ORIGIN>-<DESTINATION>`, manifests, runbooks, and docs. Run the full suite. Partial completion preserves only completed-stage claims. Recommended first runs are locked-scope NGA→CMR and GHA→CIV to regularize their evidence before any new country.

### Required tests

- Corpus fingerprint/promotion/release/date tests for each parameter.
- IC §19 golden case per direction plus negative/date boundaries.
- Exact allowlist-to-promoted-manifest contract.
- Coverage/profile reconciliation and new-corridor Playwright journey.
- Full regression and Contract-Chain Audit after completion.

### Verification (operator runs before accepting)

```powershell
python scripts/corpus/validate_release.py --approved-corridor <ORIGIN>-<DESTINATION>
python scripts/golden/validate_cases.py tests/golden/cases
python -m pytest tests/corpus tests/golden tests/contract/test_allowlist_release_reconciliation.py -q
python scripts/generate_coverage.py --check
python scripts/validate_coverage.py manifests/coverage/coverage.json
npx --prefix e2e playwright test e2e/corridor-<ORIGIN>-<DESTINATION>.spec.ts e2e/coverage.spec.ts e2e/investor-demo.spec.ts
python -m pytest -q
npx --prefix e2e playwright test
git diff --check
```

The validator must resolve the immutable release manifest from the approved corridor parameters and fail on zero or multiple matching releases. The operator replaces only the six declared Track 2 parameter slots; Codex must not invent any value.

### Commit

```text
feat(corpus): expand <ORIGIN>-<DESTINATION> assessment scope

Prompt: P19/<ORIGIN>-<DESTINATION> — Approved Corridor Expansion
Implements: dated DECISIONS.md approval for the exact corridor parameters; ENGINE_PRD §§5.1, 16.2; IC §§12–14, 18.3–18.4, 19–20, 23
Invariants touched: §8.1–§8.3, §8.9, §8.15–§8.18
Tests: promoted corpus, dates, golden, allowlist reconciliation, coverage, journey, and full regression; PASS
Gates: P19 Track 2 Verification and Contract-Chain Audit; PASS
Ledger: CHG-P19-<ORIGIN>-<DESTINATION>
Out of scope: all geography, products, years, and workflows outside the approval
```

### Stop conditions

Halt at the first missing approval, source, review, promotion, provenance, date, golden case, manifest link, or passing gate. Also halt on authored law, synthetic expansion, inline allowlist change, stronger partial claim, unapproved parameter change, or invariant weakening.

---

# Part IV — Phase Map

This section is the numbering authority and must be reproduced verbatim if the book is ever split.

| Prompt | Phase | Closing commit |
|---|---|---|
| P0 | Decision Register | `chore(governance): record decision register and ADR stubs` |
| P1 | Repository initiation | `chore(repo): scaffold governance and CI foundations` |
| P2 | Canonical schemas and identifiers | `feat(domain): define canonical versioned schemas` |
| P3 | Database foundation | `feat(db): establish canonical PostgreSQL schema` |
| P4 | Corpus architecture and synthetic seed | `feat(corpus): build governed corpus promotion pipeline` |
| P5 | Expression grammar and evaluator | `feat(grammar): implement one fail-closed operation registry` |
| P6 | Deterministic Engine core | `feat(engine): implement deterministic fail-closed assessment` |
| P7 | Atomic freeze and replay | `feat(replay): freeze decisions atomically and replay snapshots` |
| P8 | Machine/operator API | `feat(api): expose protected machine assessment contracts` |
| P9 | Browser BFF | `feat(web): establish session-bound browser BFF` |
| P10 | Transactional outbox and events | `feat(events): add atomic outbox and versioned contracts` |
| P11 | NIM assistant | `feat(nim): add degradable assistant with deterministic fallback` |
| P12 | Trader frontend | `feat(trader): deliver accessible bilingual assessment journey` |
| P13 | Corridor profiles and disclosure | `feat(coverage): generate honest corridor disclosure` |
| P14 | Golden and real-source path | `test(golden): govern deterministic acceptance evidence` |
| P15 | Observability and operations | `feat(ops): add observable failure modes and recovery runbooks` |
| P16 | Full CI and load | `ci(release): enforce complete quality and load gates` |
| P17 | Production deployment | `feat(deploy): define hardened production release contract` |
| P18 | Investor demo | `feat(demo): deliver evidence-backed investor demonstration` |
| P19 Track 1 | Tier C advisory intelligence | `feat(corridors): add Tier C advisory intelligence layer` |
| P19 Track 2 | Approved corridor expansion template | `feat(corpus): expand <ORIGIN>-<DESTINATION> assessment scope` |

---

# Part V — Recovery and Audit Prompts

## V.1 — Recovery and Drift Control

### Prompt (paste verbatim into Codex)

Recover the interrupted Proviso session without expanding its scope. Read `AGENTS.md`, Parts I and IV of the Prompt Book, the active prompt, its named documents, `DECISIONS.md`, `docs/change-ledger.md`, `docs/debt-register.md`, `git status`, the last commit, and the complete working diff. Do not edit yet.

Reconstruct: active prompt ID, requirement, intended files, schemas/APIs/events/migrations, invariants, approvals, completed gates, unverified work, compatibility, and remaining risk. Verify that no legal/advisory corpus was authored, no approval/debt acceptance was self-recorded, no geography expanded outside P19 Track 2, no browser secret appeared, no historical snapshot changed, no test/gate weakened, and no capability claim exceeds manifests.

Classify every diff hunk as required, unrelated pre-existing, accidental, or blocked. Preserve unrelated user work. If the active prompt can be completed within its original authority, finish its tests/docs/ledger and provide its exact Verification block. Otherwise propose a clean, path-specific reversal of only the interrupted prompt's changes and wait for operator authorization before any destructive action. Never use `git reset --hard` or erase untracked work. Run no commands unless explicitly authorized. Do not commit until the active prompt's full gates pass. Record recovery evidence in the existing ledger entry, not a fabricated completion entry.

### Required tests

- The active prompt's full Required tests.
- Full existing pytest and Playwright suites.
- Negative corpus, approval, secret, geography, snapshot, and gate-drift searches.

### Verification (operator runs before accepting)

```powershell
git status --short
git diff --check
git diff --stat
python -m pytest -q
npx --prefix e2e playwright test
rg -n "VITE_API_KEY|API_AUTH_KEY|NIM_API_KEY" frontend app schemas
git diff -- DECISIONS.md docs/debt-register.md manifests/coverage
```

### Commit

Use the interrupted prompt's specified closing commit only after its full gate. Do not create a generic recovery commit. If a permitted P1/P12 checkpoint is required, use its exact WIP title.

### Stop conditions

Stop on ambiguous ownership of changes, needed destructive action, missing approval/source, authored law, red regression, invariant weakening, or inability to reconstruct the active prompt and ledger.

## V.2 — Contract-Chain Audit

### Prompt (paste verbatim into Codex)

Perform a read-and-report Contract-Chain Audit only after a dated Milestone A entry exists in `DECISIONS.md`. If absent, stop. Read AGENTS.md, IC §§4–5, 23, 28, the PRDs/Data Spec, all schemas, migrations, pipelines, API/event contracts, tests, manifests, observability, runbooks, decisions, debt, ledgers, release evidence, and current git state. Change no code, tests, manifests, decisions, or existing ledger entries.

Trace every in-scope requirement through: PRD requirement → data requirement → canonical schema → migration → pipeline/service behavior → API/event contract → test → manifest → observability → runbook → release evidence. Classify each artifact only as `EXISTS_AND_VERIFIED`, `EXISTS_BUT_INCOMPLETE`, `REQUIRES_UPDATE`, `NEW_REQUIRED`, `DEPRECATED`, `BLOCKED_BY_DECISION`, or `NOT_APPLICABLE`. `EXISTS_AND_VERIFIED` requires a cited passing command/output, commit, and ledger ID; never infer it.

Create only `docs/architecture/CONTRACT_CHAIN_AUDIT_<YYYY-MM-DD>.md` with IC §28 sections: summary, governing requirements, created/updated files, schemas, migrations, pipelines, APIs/events, exact tests and results, manifests, runbooks, not verified, decisions/blockers, debt, remaining risk. For each gap, propose—do not accept—a change-ledger item, debt record, or operator decision. Check public claims against manifests, synthetic/test evidence separation, corpus authorship, approval provenance, snapshot immutability, tenant/secret boundaries, and P19 expansion history. Do not claim acquisition readiness; report evidence and gaps.

### Required tests

- No new runtime test. Cite all existing relevant gates and rerun the full suite only when the operator authorizes it.
- Structural audit validation: every in-scope requirement has a row and every verified row has command, commit, and ledger evidence.

### Verification (operator runs before accepting)

```powershell
python -m pytest -q
npx --prefix e2e playwright test
python scripts/validate_manifests.py manifests
python scripts/validate_runbooks.py docs/runbooks
rg -n "EXISTS_AND_VERIFIED|BLOCKED_BY_DECISION|Remaining risk" docs/architecture/CONTRACT_CHAIN_AUDIT_*.md
git diff --check
git status --short
```

### Commit

```text
docs(audit): record contract-chain diligence review

Prompt: V.2 — Contract-Chain Audit
Implements: IC §§4–5, 23, 28
Invariants touched: read-only audit of §8.1–§8.20
Tests: full existing suites and audit structure; PASS
Gates: V.2 Verification commands; PASS
Ledger: operator-created audit reference; no runtime change entry
Out of scope: remediation and acceptance of decisions or debt
```

### Stop conditions

Stop without Milestone A, on missing evidence for a verified classification, temptation to fix while auditing, fabricated result/SHA/path, or audit claim beyond runtime truth.

---

# Part VI — Traceability Appendix

| Prompt | Governing requirements | Invariants protected | IC completeness | Required suites | Commit |
|---|---|---|---|---|---|
| P0 | Platform PRD §16; AGENTS §§14–19; DR-INFRA-01 | all by governance | §§24–26 | structural/negative governance | `chore(governance): record decision register and ADR stubs` |
| P1 | Engine §§6,10–11,16; Data §§26–27,43–46 | 8.2, 8.11, 8.19 | §6 | health, secret, smoke | `chore(repo): scaffold governance and CI foundations` |
| P2 | Platform §§5–10; Data §§10–18 | 8.4, 8.8, 8.13, 8.15 | §§7–9,11 | schema, drift, legacy denial | `feat(domain): define canonical versioned schemas` |
| P3 | Data §§26–33,41 | 8.5, 8.6, 8.13 | §§10,18.2 | migration, constraints, tenancy | `feat(db): establish canonical PostgreSQL schema` |
| P4 | Engine §9; Data §§19–24,34–37 | 8.2, 8.9, 8.16, 8.18 | §§12.1–13,18.3,20.1 | corpus/integration/firewall | `feat(corpus): build governed corpus promotion pipeline` |
| P5 | Data §§22–23 | 8.1, 8.2, 8.15 | §14 | registry/parity/security | `feat(grammar): implement one fail-closed operation registry` |
| P6 | Engine §§5,7–9,16.2 | 8.1–8.4, 8.9–8.10, 8.16, 8.19 | §18.4 | Engine/golden/denial | `feat(engine): implement deterministic fail-closed assessment` |
| P7 | Engine §§7.3–7.5; Data §35 | 8.5–8.7 | §§18.2,18.4 | atomic/replay/immutability | `feat(replay): freeze decisions atomically and replay snapshots` |
| P8 | Engine §11 | 8.2, 8.11–8.13 | §15 | API/auth/IDOR/idempotency | `feat(api): expose protected machine assessment contracts` |
| P9 | Engine §§6.3,11.1–11.3; DR-ID-01 | 8.11–8.13 | §§15,18.6 | BFF/session/CSRF/E2E | `feat(web): establish session-bound browser BFF` |
| P10 | Data §28 | 8.5, 8.8, 8.13, 8.15 | §§16–17,18.5 | event/outbox/DLQ | `feat(events): add atomic outbox and versioned contracts` |
| P11 | Engine §§6.5,12; Data §39 | 8.1, 8.19 | §§18.4,18.6 | assistant/denial/fallback | `feat(nim): add degradable assistant with deterministic fallback` |
| P12 | Engine §§6.4,10 | 8.3–8.4, 8.11, 8.19 | §§15,18.6 | unit/EN/FR/states/axe/mobile | `feat(trader): deliver accessible bilingual assessment journey` |
| P13 | Engine §§5.1,9.3,14 | 8.3, 8.17–8.18 | §20.2 | coverage/reconciliation/E2E | `feat(coverage): generate honest corridor disclosure` |
| P14 | Engine §16.2 | 8.1, 8.9, 8.18 | §§18.3,19 | golden governance/reproduction | `test(golden): govern deterministic acceptance evidence` |
| P15 | Engine §15; Data §§42,44 | 8.2, 8.5, 8.7, 8.11 | §§18.9,21 | operational/restore/runbooks | `feat(ops): add observable failure modes and recovery runbooks` |
| P16 | Engine §16; DR-NFR-01 | all release gates | §§20.3–20.5,22 | full/load/CI/manifest | `ci(release): enforce complete quality and load gates` |
| P17 | Engine §18 A; DR-PRIV-01; DR-INFRA-01 | 8.2, 8.5–8.7, 8.11, 8.13 | §§20–22 | production config, Supabase boundary, backup/restore and exit rehearsal | `feat(deploy): define hardened production release contract` |
| P18 | Platform Phase 0; Engine A | 8.3–8.4, 8.17–8.19 | §§20,23 | demo E2E/full | `feat(demo): deliver evidence-backed investor demonstration` |
| P19 T1 | Data §25; AGENTS §§11–13 | 8.2–8.3, 8.17–8.18 | §§7–10,15,18,20.2 | route/denial/coverage/demo | `feat(corridors): add Tier C advisory intelligence layer` |
| P19 T2 | corridor approval; Engine §§5.1,16.2 | 8.1–8.3,8.9,8.15–8.18 | §§12–14,18.3–18.4,19–20,23 | corpus/golden/reconcile/journey | parameterized corridor commit |
| V.1 | AGENTS §§14.4,14.6 | all active-prompt invariants | active prompt | full regression/drift | active prompt commit |
| V.2 | IC §§4–5,23,28 | audit of all | §§4–5,23,28 | full regression/audit structure | `docs(audit): record contract-chain diligence review` |

For every P19 Track 2 instantiation, append a row here with exact directions, approval ID, release manifest, golden IDs, coverage claim, test evidence, ledger ID, and commit SHA. Never pre-populate those facts.

---

# Operator closing rule

The book does not mark a prompt complete. The operator does so only after running its exact Verification block, reviewing the full diff, confirming the ledger entry, and making the specified commit. A disclosed limitation is acceptable; fabricated closure is not.
