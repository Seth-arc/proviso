# AfCFTA Live Product Requirements Document

Version: `0.3-draft`

Product: AfCFTA Live / AfCFTA Intelligence System (AIS)

Repository: `afcfta-live`

Status: current-repo product contract

Last updated: 2026-07-11

Document owner: Sysaiu Product Owner, AfCFTA Live

Required ratifiers: Product Owner, Engineering Lead, Legal/Corpus Steward, and
Security/Privacy Lead

Ratification rule: this document moves from `draft` to `approved` only when all
four required roles approve the same version in the repository change record.
Approval of this PRD does not approve a deployment or public launch; those
remain subject to the current-head gates in Sections 16 and 20.

## 1. Document purpose

This PRD defines the product represented by this repository as it exists today
and the requirements for moving it from a deterministic engine prototype to a
deployment-ready public trader product. It deliberately distinguishes:

- behavior already implemented in the repository;
- behavior required before deployment;
- behavior required before a public launch; and
- work that is outside the locked v0.1 scope.

This document replaces the older PRD that described an early five-country
prototype without the current replay, NIM, browser-BFF, corpus, deployment, and
verification contracts.

Normative language:

- **MUST** and **MUST NOT** are release-blocking requirements.
- **SHOULD** is the expected implementation unless a documented decision
  provides an equivalent result.
- **MAY** is optional.
- **Current** describes behavior evidenced in the repository; it is not a claim
  that the behavior has passed a fresh production gate.
- **Required** describes the intended product contract and may still be open.

When documents disagree, the runtime schemas and tested contracts describe
current behavior. `AGENTS.md` controls non-negotiable engineering invariants.
The source registry and manifests control corpus truth. Current-head gate
artifacts control release evidence. Historical documentation alone does not
prove readiness.

## 2. Product definition

AfCFTA Live is a deterministic trade-eligibility and decision-support platform
for the African Continental Free Trade Area. It evaluates a declared HS6
product, trade direction, assessment year, production facts, and evidence
inventory against versioned rules, tariffs, statuses, and evidence
requirements.

The product answers five questions within its explicitly supported scope:

1. Can the declared product qualify for AfCFTA preferential treatment?
2. Which product-specific rule pathway was evaluated or satisfied?
3. What preferential and base tariff data applies for the direction and year?
4. Which evidence is required and which items are missing?
5. Which legal, status, data, or operational constraints limit the result?

AfCFTA Live includes an additive NIM assistant. NIM may parse a natural-language
request, ask focused clarifying questions, and explain a completed engine
result. NIM does not determine eligibility and cannot modify deterministic
decision fields.

## 3. Product principles

1. **Deterministic ownership remains in the engine.** The same released data,
   typed inputs, and engine version must produce the same result.
2. **Replay evidence is frozen when a decision is written.** New evaluations
   cannot be persisted as valid decisions without their required provenance
   snapshots.
3. **Missing or unverifiable truth fails closed.** The product must not convert
   incomplete facts, stale sources, unsupported corridors, or persistence
   failure into a positive decision.
4. **Legal eligibility and readiness are different.** Documents, operational
   conditions, status, and tariff availability must remain visible without
   being silently collapsed into eligibility.
5. **Every important result shows its basis.** Rules, tariffs, provisions,
   checks, and replay mode must be inspectable.
6. **Machine and browser trust boundaries stay separate.** Reusable API and NIM
   credentials must never be shipped to the browser.
7. **NIM is additive and degradable.** A NIM outage must not corrupt or change a
   deterministic assessment.
8. **Coverage is allowlisted and versioned.** Country presence is not proof that
   every product, direction, tariff, or corridor profile is available.
9. **Legacy rows are labeled, not rewritten.** A legacy evaluation may use the
   documented live fallback but can never be relabeled as snapshot-frozen.

## 4. Users and jobs to be done

### 4.1 Exporter or trader

The exporter needs to:

- check a product and direction before claiming preference;
- understand which production facts affect the rule;
- see missing facts and required evidence;
- understand the difference between eligibility, completeness, readiness, and
  tariff status;
- inspect a plain-language explanation without losing legal traceability; and
- retain replay identifiers for the recorded assessment.

### 4.2 Officer

The officer needs to:

- create and retrieve structured cases;
- execute a consistent assessment from recorded facts;
- inspect atomic checks, applied pathways, general-rule results, status, tariff,
  and evidence;
- traverse from a result to its source and supporting provisions; and
- distinguish frozen replay from legacy live fallback.

### 4.3 Analyst

The analyst needs to:

- query rules, tariffs, statuses, sources, and corridor profiles;
- compare supported trade directions and assessment years;
- inspect alerts and data limitations; and
- use machine-readable contracts without relying on NIM-generated prose.

### 4.4 Operator and corpus steward

The operator needs to:

- run migrations and controlled seed or ingestion workflows;
- validate and promote parser artifacts without silent inference;
- confirm source provenance and snapshot completeness;
- operate health, logging, metrics, rate limits, caching, and error tracking;
- reproduce current-head unit, integration, NIM, load, and deployment gates; and
- fail a release when evidence is missing, stale, or unverifiable.

## 5. Locked v0.1 scope

### 5.1 Geography

The only v0.1 countries accepted by the assessment contract are:

| Code | Country | Regional context |
|---|---|---|
| `NGA` | Nigeria | ECOWAS |
| `GHA` | Ghana | ECOWAS |
| `CIV` | Côte d’Ivoire | ECOWAS |
| `SEN` | Senegal | ECOWAS |
| `CMR` | Cameroon | ECCAS/CEMAC |

The runtime corridor allowlist contains nine directed pairs:

- `GHA -> NGA`
- `NGA -> GHA`
- `CMR -> NGA`
- `NGA -> CMR`
- `CIV -> NGA`
- `SEN -> NGA`
- `GHA -> CIV`
- `CIV -> SEN`
- `GHA -> CMR`

An allowlisted pair is not, by itself, a claim that every HS6 product, tariff
year, or published corridor profile is available.

The complete v0.1 reconciliation is:

| Directed pair | Runtime allowlist | Golden acceptance | Active seeded corridor profile | Current meaning |
|---|---:|---:|---:|---|
| `GHA -> NGA` | Yes | Yes | Yes | Assessed and profile-published in the seeded slice |
| `NGA -> GHA` | Yes | Yes | No | Golden assessment coverage; no published profile |
| `CMR -> NGA` | Yes | Yes | Yes | Assessed and profile-published in the seeded slice |
| `NGA -> CMR` | Yes | No | No | Allowlisted only; no golden or profile publication claim |
| `CIV -> NGA` | Yes | Yes | Yes | Assessed and profile-published in the seeded slice |
| `SEN -> NGA` | Yes | Yes | Yes | Assessed and profile-published in the seeded slice |
| `GHA -> CIV` | Yes | No | No | Allowlisted only; no golden or profile publication claim |
| `CIV -> SEN` | Yes | Yes | No | Golden assessment coverage; no published profile |
| `GHA -> CMR` | Yes | No | Yes | Seeded profile only; no golden assessment claim |

The six golden corridors are `GHA -> NGA`, `NGA -> GHA`, `CMR -> NGA`,
`CIV -> NGA`, `SEN -> NGA`, and `CIV -> SEN`. The two allowlist-only
directions (`NGA -> CMR` and `GHA -> CIV`) MUST remain unpublished until
verified corpus data and acceptance cases exist.

### 5.2 Product and legal resolution

- Canonical resolution is HS6.
- The current assessment default is `HS2017`.
- HS8 and HS10 may be stored for source fidelity but are not computed as
  independent decision levels.
- Automatic probabilistic HS classification is outside v0.1.
- Product-specific rule pathways include supported combinations of `WO`, `VA`,
  `VNM`, `CTH`, `CTSH`, `CC`, `PROCESS`, alternatives, exceptions, and notes.
- General-origin checks remain separate from product-specific rule evaluation.

The public beta MUST NOT offer probabilistic classification. Product
identification MUST use deterministic exact-code entry plus an exact/prefix
search over mirrored `HS2017` codes and descriptions. Search suggestions are
navigation aids only; the trader must confirm one canonical HS6 before
assessment. Fuzzy or LLM-proposed classifications may be shown only as
unconfirmed guidance and cannot enter the engine until explicitly confirmed.

Assessment time is currently derived as `year-01-01`. The direct assessment
schema accepts years from 2020 through the current calendar year plus one; the
stored-case schema still permits 2020–2040. That inconsistency is a contract
defect. Before public beta, all entry points MUST use one shared validation rule
and the API MUST accept an explicit `assessment_date`, because tariff and status
validity can change inside a calendar year. `assessment_date`, not a bare year,
will be the authoritative resolution date; year remains a convenience input
only until that contract migration is complete.

### 5.3 Acceptance slice versus public intelligence

The repository README records the March 30, 2026 acceptance slice as:

- 9 distinct HS6 products;
- 15 locked golden cases;
- 9 HS chapters; and
- 6 directed assessment corridors.

The seeded published `corridor_profile` surface is narrower:

- `GHA -> NGA`
- `CMR -> NGA`
- `CIV -> NGA`
- `SEN -> NGA`
- `GHA -> CMR`

Golden assessment coverage is test evidence. It MUST NOT be presented as a
published corridor-profile claim. A missing profile may correctly return `404`
even when a synthetic or acceptance assessment exists for the pair.

### 5.4 Out of scope

The repository must not add the following to v0.1 without an explicit scope
decision:

- new countries or directed corridors;
- continent-wide or complete AfCFTA coverage claims;
- HS8/HS10 decision execution;
- probabilistic eligibility or confidence estimation;
- customs filing or certificate issuance;
- legal advice or competent-authority certification;
- finance origination or underwriting;
- payments, supplier marketplace, or logistics fulfillment;
- real-time legal websites as runtime truth; or
- silent inference of missing production facts.

## 6. Current product surfaces

### 6.1 Deterministic engine

Current service capabilities include:

- canonical HS6 resolution;
- product-specific rule and pathway resolution;
- typed expression evaluation;
- general-origin checks including insufficient operations, cumulation, and
  direct transport where data and facts support them;
- status overlays;
- year/date-aware tariff resolution;
- evidence requirement and readiness calculation;
- failure codes, missing facts, counterfactual support, and decision rendering;
- case and evaluation persistence; and
- frozen audit reconstruction.

### 6.2 Machine/operator API

The `/api/v1/` family is protected by API-key authentication or the configured
authenticated principal dependency. Rate limits are applied by route class.

Current resources include:

- liveness and readiness health;
- rules;
- tariffs;
- cases and case-backed assessment;
- direct assessments;
- NIM-assisted assessment;
- evidence readiness;
- evaluation and case audit retrieval;
- sources and legal provisions;
- corridor profiles; and
- intelligence alerts.

The precise current route and schema contract is defined by `app/api/v1/` and
`app/schemas/`. Documentation must not publish endpoints absent from those
surfaces.

### 6.3 Browser API boundary

The browser uses same-origin `/web/api/` routes and never receives the machine
API key. The current BFF exposes only:

- `POST /web/api/assessments`;
- `POST /web/api/assistant/assess`; and
- `GET /web/api/audit/evaluations/{evaluation_id}`.

Browser audit URLs and headers are rewritten to the browser-safe route family.
The browser client sends `X-Request-ID`, uses same-origin credentials, parses
typed errors, and captures case, evaluation, and audit replay headers.

### 6.4 Trader frontend

The current React/Vite frontend provides one assessment page with:

- HS6 entry;
- exporter and importer selection;
- assessment year;
- loading and request-error states;
- NIM clarification, assessment, and structured error states;
- eligibility and status presentation;
- tariff, failures, missing facts, and evidence display;
- deterministic or NIM-assisted rendering;
- collapsible explanation; and
- an audit link when persistence is confirmed.

Current limitation: the form constructs only a minimal production-fact set and
routes it through the assistant endpoint. It is a functional thin slice, not a
complete public trader intake experience.

The go-forward Milestone B frontend stack is the existing React 19, TypeScript,
Vite, and Tailwind stack. The rebuild MUST remain within that stack unless the
Engineering Lead and Product Owner approve an architecture change with a
migration plan. No new frontend framework or build system is implied by the
required intake redesign.

### 6.5 NIM assistant

NIM means NVIDIA Inference Microservice in this repository: an optional
OpenAI-compatible model endpoint configured by `NIM_BASE_URL`, `NIM_MODEL`, and
server-side `NIM_API_KEY`. It may be self-hosted or supplied by an external
operator. The deployment owner MUST document the actual provider, processing
location, model, retention policy, training-use policy, and subprocessors before
enabling NIM with public traffic.

The current assistant request accepts up to 2,000 characters plus optional
persona, exporter, importer, and year hints. Its response discriminator is:

- `clarification`;
- `assessment`; or
- `error`.

For an assessment response, the engine-owned assessment object must pass
through unchanged. NIM metadata and parsing confidence must not enter the
deterministic request. When explanation generation fails, the system may use a
deterministic renderer and must expose `explanation_fallback_used`.

## 7. Assessment requirements

### 7.1 Input contract

An assessment accepts:

- HS6 code and HS version;
- exporter and importer from the locked v0.1 country set;
- supported assessment year;
- persona mode;
- typed production facts;
- an optional existing-document inventory; and
- an optional existing case ID.

`existing_documents` is canonical. `submitted_documents` is input-only legacy
compatibility and MUST NOT appear in responses, NIM schemas, or new examples.

Allowed `persona_mode` values are `exporter`, `officer`, `analyst`, and
`system`. Persona may select evidence questions, detail level, or rendering. It
MUST NOT alter rule resolution, pathway evaluation, tariff resolution, legal
status, atomic checks, or final deterministic decision for otherwise identical
facts.

The engine MUST validate rather than infer required typed facts. User-supplied
facts must retain their declared source and value type through persistence and
replay.

### 7.2 Decision response

The current frozen public assessment response contains:

- `hs6_code`;
- `legal_outcome`;
- `eligible`;
- `pathway_used`;
- `rule_status`;
- `tariff_outcome`;
- `failures`;
- `missing_facts`;
- `evidence_required`;
- `missing_evidence`;
- `readiness_score`;
- `completeness_ratio`;
- `determination_basis`;
- `confidence_class`; and
- `audit_persisted`.

`determination_basis` means how settled the legal/status and factual basis is
(`complete`, `provisional`, or `incomplete`). It is not a probability, model
confidence score, or banded version of document completeness. During the
parallel-change window, `confidence_class` is a deprecated alias with the same
value.

`readiness_score` and `completeness_ratio` are currently identical values on
the inclusive range 0.0–1.0. The formula is `provided required document types /
total required document types`; when no documents are required, the result is
1.0. Duplicate declarations do not increase the numerator. `confidence_class`
is derived separately from legal/status state and missing facts: agreed or
in-force status maps to `complete`, provisional or pending maps to
`provisional`, and missing facts or other blocking states map to `incomplete`.
None of these values is a likelihood of legal success.

`legal_outcome` is the authoritative closed legal result: `eligible`,
`not_eligible`, `uncertain`, `not_yet_operational`, `insufficient_information`,
or `unsupported_scope`. During the parallel-change window, `eligible` is a
deprecated derived Boolean and is true only when `legal_outcome = eligible`.
Existing frozen snapshots are never rewritten; audit replay derives and labels
the new names from stored immutable fields when necessary.

### 7.3 Case-centered execution

- Direct assessments without a case ID MUST create a submitted case so the
  result can be persisted and replayed.
- Case-backed and direct-payload entry points MUST produce equivalent decisions
  for equivalent normalized facts.
- Reassessment creates a new evaluation; it does not rewrite historical
  evaluations.
- A successful recorded assessment MUST expose case ID, evaluation ID, and
  audit URL headers.
- The assistant MUST NOT claim a legally recorded result when
  `audit_persisted` is false.

### 7.4 Atomic freeze

For every new persisted evaluation, the assessment and required provenance
snapshots MUST be written atomically. The decision snapshot must preserve:

- normalized decision input;
- resolved HS6 data;
- rule and pathway evaluation;
- general-origin checks;
- status overlay;
- tariff result;
- evidence readiness;
- atomic checks and final decision;
- rule provenance; and
- tariff provenance.

Rule snapshots must include source identity, title, version, publication and
effective dates, page/table/row references where present, capture time, and no
more than five thin, deterministically ordered supporting provisions.

Tariff snapshots must preserve schedule and rate source identities, equivalent
version and date metadata, line/rate references, table/row references, capture
time, and bounded provisions.

If a required source snapshot cannot be frozen, persistence MUST fail. The
system must not save an evaluation for later provenance repair.

### 7.5 Replay

Audit responses MUST label replay as exactly one of:

- `snapshot_frozen`; or
- `legacy_live_fallback`.

Frozen evaluations must reconstruct rule and tariff provenance from the stored
decision snapshot, not current source rows. Legacy rows may use the documented
live fallback and must remain visibly labeled. Missing frozen evidence is a
failure, not permission to silently fall back.

Before deployment, operators MUST publish a current count of legacy rows by
case/evaluation date and expose a metric for legacy-fallback reads. Legacy rows
are retained only for historical audit; they are not eligible for public
decision sharing or new referral workflows. The public audit view MUST show a
prominent “legacy — reconstructed from current live sources” warning and MUST
not present the replay as equivalent to a frozen decision. Retirement means
expiry or archival under the approved retention policy, never backfilling
`snapshot_frozen`.

The audit trail must expose the evaluation, case summary, original facts,
resolved HS6, rule, pathways, general rules, status, tariff, evidence, atomic
checks, and final decision.

## 8. Evidence and status requirements

- Evidence readiness must report required items, missing items, readiness
  score, and completeness ratio consistently between the standalone evidence
  API and assessment flow.
- Evidence completeness must not be described as legal eligibility.
- Missing evidence may block claim readiness even when a legal pathway passes.
- Rule, tariff, provision, and transition statuses must be preserved as typed
  values and shown without upgrading provisional or pending material.
- Date-sensitive rule, tariff, status, and evidence resolution must use the
  assessment-time contract rather than unrelated current dates.

## 9. Provenance and corpus requirements

### 9.1 Source authority

Sources must retain an authority tier:

- binding;
- official operational;
- interpretive; or
- analytic enrichment.

Only appropriate mirrored, versioned, and promoted sources may determine a
legal or tariff outcome. Interpretive and analytic sources may explain or
enrich but must not silently override binding or official operational truth.

### 9.2 Ingestion and promotion

- Raw captured source and extraction artifacts are immutable.
- Parser output must preserve verbatim text and provenance.
- Ambiguous rows go to review; the parser must not invent a rule.
- Promotion must validate schema, references, allowed scope, counts, and
  deterministic expressions.
- Each run must record source, method, version, checksum, counts, quality
  checks, notes, and files changed.
- The current mirrored scope in `docs/corpus/` controls release claims; a target
  architecture scope does not.

### 9.3 Coverage disclosure

Before public launch, AfCFTA Live MUST publish one current, self-contained
coverage statement distinguishing:

- allowed countries and directed corridors;
- HS and Appendix IV versions;
- mirrored rule and tariff coverage;
- assessment-valid combinations;
- published corridor profiles;
- golden test-only combinations;
- effective dates and source evidence; and
- explicit blockers and unsupported combinations.

A stale or ambiguous coverage statement is a release blocker.

## 10. Frontend requirements

### 10.1 Required public journey

The deployment-ready trader experience must allow a user to:

1. understand the product boundary and non-legal-advice notice;
2. identify a product or supply a known HS6 code;
3. choose exporter, importer, and assessment year;
4. supply every production fact required by the resolved pathway;
5. provide an evidence inventory;
6. answer focused clarification questions;
7. submit a deterministic assessment;
8. distinguish eligible, not eligible, uncertain, incomplete, unsupported, and
   system-error states;
9. inspect the rule, tariff, evidence, failures, provenance, and replay link;
   and
10. revise inputs or begin a new assessment without corrupting the recorded
    result.

For v0.1, evidence intake is a declared checklist of document types only. File
upload, document storage, OCR, document-content extraction, and automated
evidence verification are out of scope. Adding uploads requires a separately
approved storage, malware-scanning, content-type validation, encryption,
retention, deletion, and access-control design.

### 10.2 Explicit UI states

Every frontend operation must provide:

- loading;
- success;
- empty;
- validation error;
- unsupported scope;
- incomplete or clarification;
- rate-limited retry;
- network/server error with request ID;
- NIM degraded fallback; and
- persistence/replay failure.

The UI must never show a positive or legally recorded result when persistence
failed.

### 10.3 Trust, accessibility, and mobile

- Decision surfaces must visibly show citations/provenance and replay status.
- NIM prose must be visually distinct from engine-owned fields.
- The UI must meet WCAG 2.2 AA for keyboard use, focus, labels, status
  announcements, contrast, and reduced motion.
- All core journeys must work at mobile widths.
- Validation errors must be associated with their controls and summarized when
  submission fails.
- Loading and dynamic result changes must be announced to assistive technology.
- Error handling must remain usable on slow or intermittent connections.
- Public beta must provide English and French for the complete trader journey,
  notices, validation, result labels, evidence names, errors, and coverage
  statement. Deterministic IDs and engine results remain language-neutral.
  French legal/explanatory templates require Legal/Corpus Steward review; an
  LLM translation alone cannot constitute approved legal copy.

## 11. API, authentication, and security requirements

### 11.1 API boundary

- Machine/operator clients use `/api/v1/` with a reusable credential supplied
  outside the browser.
- Browser clients use `/web/api/` with the browser/session boundary.
- `API_AUTH_KEY`, `NIM_API_KEY`, and equivalent secrets must never appear in
  frontend source, built assets, browser storage, or browser requests.
- Browser endpoints must expose only the minimum operations required by the
  public UI.

### 11.2 Common API behavior

- Validation failures must use stable structured errors.
- Every request must have a request ID, supplied or generated.
- Rate-limit responses must provide actionable retry information.
- Unexpected exceptions must not leak secrets, SQL, stack traces, or raw NIM
  payloads.
- Mutating calls that may be retried MUST define idempotency behavior before
  public launch.
- API documentation must match the live routes and canonical schema names.

The configured rate-limit source of truth is `app/config.py` and
`.env.example`. Current defaults use a 60-second window: 10 assessment or
assistant requests and 120 default-route requests per authenticated principal.
For unauthenticated browser traffic, the public-beta design MUST define a
trusted-client-key strategy, per-IP and per-session budgets, burst protection,
bot/automation controls, and a NIM cost ceiling. `Retry-After` and the typed
error body must reflect the enforced window. Rate-limit values may be tuned only
through the documented configuration and production capacity review.

Before public beta, case creation, direct assessment, assistant assessment, and
any future consent/referral mutation MUST support idempotency keys with a
documented replay window and payload-conflict behavior. Owner: Engineering Lead.

### 11.3 Browser audit ownership and session decision

`GET /web/api/audit/evaluations/{evaluation_id}` currently has no public-user
identity or object-ownership check. UUID entropy is not authorization. The route
MUST NOT be exposed to an unrestricted public beta in its current form.

The product decision is that public users must be able to retrieve their own
recorded assessment during a bounded browser session. Before public beta, the
browser assessment write MUST bind the case and evaluation to an opaque,
rotated, secure, HTTP-only same-site session; audit reads MUST verify that
binding server-side. Possession of an evaluation ID alone is insufficient.
Session expiry, recovery, deletion, CSRF, fixation, and shared-device behavior
must be documented and tested. Owner: Security/Privacy Lead with Engineering.

### 11.4 Current product boundary

The current repository has API-key protection and a browser-safe proxy, but it
does not yet implement a public-user identity system, institutional tenancy,
RBAC dashboards, or public-to-institution consent. Those are not current
product capabilities and must not be described as implemented authentication.

## 12. NIM requirements

- `user_input` remains capped at 2,000 characters unless the contract is
  explicitly versioned.
- Intake extraction must produce typed candidate facts and must not bypass
  schema validation.
- Clarification questions must correspond to real missing deterministic facts
  or evidence.
- Engine-owned fields pass through unchanged.
- Explanations must not add unsupported legal claims, evidence, or tariff data.
- NIM failures must use the circuit-breaker/degraded path and preserve the
  deterministic service.
- Logs and metrics must capture bounded breaker state, retry count, timeout,
  and fallback reason without recording sensitive free text.
- When deterministic rendering is used, the response must label the fallback.
- NIM evaluation cases must cover extraction, clarification, contradiction,
  unsafe inference, explanation alignment, and degraded behavior.

`NIM_LOG_IO=false` prevents application logging of raw input; it does not govern
the model provider. Public NIM activation is blocked until the
Security/Privacy Lead approves a data-processing record covering provider
retention, training use, geography, subprocessors, deletion, incident notice,
and contractual confidentiality. Commercially sensitive production facts must
not be sent to a provider whose policy permits model training or uncontrolled
retention.

## 13. Data protection and privacy

Public assessment facts, document declarations, NIM input, IP/session data, and
audit records may contain personal or commercially sensitive information.
Before public beta, the Legal/Privacy owner MUST document:

- controller/processor roles and lawful basis by processing purpose;
- applicability and implementation requirements for South Africa POPIA,
  Nigeria NDPA, Ghana DPA, Côte d’Ivoire and Senegal requirements, Cameroon
  requirements, and GDPR where applicable;
- field-level data classification and collection minimization;
- retention and deletion periods for cases, evaluations, chat/NIM traffic,
  logs, rate-limit identifiers, audit records, and backups;
- data-subject access, correction, deletion, objection, and export procedures;
- cross-border transfer and subprocessors;
- encryption, access review, incident response, and breach notification; and
- the legal basis for retaining immutable decision/audit evidence after a
  deletion request.

No production personal data may be accepted until this policy, the public
notice, and the deployed controls agree. Evidence file uploads remain out of
scope under Section 10.1.

## 14. Corridor intelligence requirements

The current intelligence surface consists of seeded corridor profiles and alert
listing. It is advisory and separate from deterministic legal ownership.

- A corridor profile must be versioned and date/status aware.
- Missing profiles must not be converted into invented route intelligence.
- Alerts must retain type, severity, status, affected entity, source basis, and
  timestamps.
- Corridor risk may inform warnings or guidance but must not change eligibility
  unless a separately modeled deterministic legal rule requires it.
- Public claims must distinguish an allowlisted assessment direction from an
  available active corridor profile.

Structured trader-reported friction, institutional rollups, route graphs,
logistics-node registries, and dashboards are future product work. They are not
implemented current-repo capabilities.

Cumulation is evaluated only when every country/material relationship required
by the claim is represented by released deterministic corpus data. A declared
material origin outside the five-country runtime scope, including Kenya, MUST
produce an explicit unsupported-cumulation or insufficient-information result;
it MUST NOT be treated as non-originating by default, silently ignored, or
evaluated from general AfCFTA membership alone. Expansion requires versioned
corpus promotion and an explicit scope change.

## 15. Observability and operations

### 15.1 Application observability

The application must emit structured request logs containing bounded fields
such as request ID, authenticated principal class, method, route, status, and
latency. Assessment decisions and persisted legal artifacts require separate
audit events.

Required observable failures include:

- assessment persistence and snapshot freeze;
- provenance resolution;
- legacy replay fallback use;
- NIM timeout, breaker, retry, and degraded mode;
- browser auth/session boundary failure;
- rate limiting;
- database and pool pressure;
- Redis/cache degradation;
- corridor/intelligence lookup failure; and
- error-tracking delivery failure.

Metrics labels must remain bounded and must not include user input, credentials,
arbitrary IDs, or legal text.

### 15.2 Deployment

- Production uses the checked-in Dockerfile and production Compose contract.
- Required production settings fail fast when absent.
- Readiness includes database connectivity; liveness alone is insufficient.
- Production must not use source bind mounts or development secrets.
- Database migrations and seed/promotion operations are explicit operator
  actions, not implicit application startup side effects.
- Rollback and production runbooks must match current commands, environment
  variables, artifacts, and health checks.

## 16. Quality and release gates

Release evidence must come from the candidate commit and documented environment.
Historical artifacts cannot pass a current gate.

### 16.1 Required automated gates

- secret scanning;
- JavaScript/Python static analysis and linting;
- unit tests;
- PostgreSQL-backed integration tests with migrations and seed data;
- frontend client tests and production build;
- NIM contract and full-flow tests;
- deterministic golden cases;
- parser artifact validation;
- snapshot freeze and replay tests;
- browser-secret and `/web/api/` boundary tests;
- production image build; and
- 10-concurrency and 100-concurrency load gates without threshold relaxation.

The integration coverage floor is 75% line coverage of the `app` package as
configured by `[tool.coverage.run]` in `pyproject.toml`; branch coverage is not
currently enabled. CI unit coverage separately enforces 90% line coverage.
These percentages do not replace required contract and failure-closed tests.

### 16.2 Golden acceptance requirements

- Every golden case must declare its source or synthetic acceptance status.
- The same typed input must reproduce the same engine result.
- A new supported product/pathway/direction requires a golden or narrow
  integration case that would fail without it.
- Test-only fixtures must never be promoted into public coverage claims by test
  presence alone.

### 16.3 Load requirements

- The 10c gate uses the documented 50-request CI report contract.
- The 100c gate uses the documented 500-request contract and current
  `baseline_100c.json` comparison.
- Success rate must remain at least 95%.
- Baseline-relative latency tolerance must not be silently widened.
- Dirty-worktree runs are diagnostic and cannot serve as release evidence.

The current 10c gate requires at least 95% success, zero network errors, an
absolute p95 of at most 0.5 seconds, and no more than 25% p95 regression from
`tests/load/baseline.json`. The 100c gate requires at least 95% success, zero
network errors, and no more than 50% p95 regression from
`tests/load/baseline_100c.json`; it currently has no absolute p95 ceiling.

A baseline may be replaced only after a deliberate performance or environment
change, three clean-worktree runs in the documented CI-equivalent environment,
Engineering Lead review of all three reports, selection of a representative
non-best run, an explanatory commit, and unchanged minimum success/network-error
floors. A slower baseline cannot be adopted merely to make a regression pass.

## 17. Current completion assessment

The following table is a product-status summary, not fresh gate evidence.

| Capability | Current repository state | Product status |
|---|---|---|
| Deterministic assessment engine | Implemented with rules, pathways, general rules, status, tariff, and evidence | Core capability present |
| Case and evaluation persistence | Implemented | Core capability present |
| Frozen provenance and replay | Implemented for new evaluations; legacy fallback explicitly labeled | Core capability present; release gate still required |
| Machine API | Implemented and API-key protected | Operator/private integration surface |
| NIM assistant | Intake, clarification, explanation, fallback, and envelope implemented | Foundation present, not autonomous decision-maker |
| Browser BFF | Three narrow routes implemented without browser API key | Private-beta boundary present |
| Trader UI | Single assessment thin slice implemented | Not yet world-class public product |
| Corpus pipeline | Staged/processed artifacts, promotion scripts, registry, manifest, and logs present | Coverage remains deliberately narrow |
| Corridor intelligence | Profile lookup and alerts present | Advisory thin slice |
| Institutional tenancy/RBAC | Not implemented as a product surface | Out of current product claim |
| Agency/bank dashboards | Not implemented | Future scope |
| Structured friction capture | Not implemented | Future scope |
| Public-user identity/consent | Not implemented | Public-launch blocker if record sharing is added |
| External production monitoring | Configurable foundations exist; external service evidence required | Deployment blocker until verified |

## 18. Product milestones

### Milestone A: deployment-ready deterministic service

Owner/approver: Engineering Lead, with Legal/Corpus Steward approval for corpus
truth and Security/Privacy Lead approval for production controls. Milestone A
has no product milestone dependency and is a prerequisite for Milestone B.

Required outcomes:

- current-head unit, integration, NIM, parser, replay, security, build, and load
  gates pass;
- production database, Redis, error tracking, metrics, alerts, backups, restore,
  and rollback are verified;
- current corpus and coverage statements match runtime truth;
- all new assessments freeze atomically; and
- production configuration and operator docs are aligned.

### Milestone B: credible public trader beta

Owner/approver: Product Owner. Milestone B depends on Milestone A and also
requires Security/Privacy and Legal/Corpus approval.

Required outcomes:

- complete fact and document intake rather than the minimal synthetic form;
- clear multi-state results instead of relying on a Boolean badge alone;
- visible provenance, replay, legal-status, and non-legal-advice cues;
- explicit unsupported, empty, retry, degraded, and persistence-failure states;
- WCAG 2.2 AA and mobile acceptance;
- secure session-bound ownership and retrieval for recorded assessments;
- approved privacy/retention and NIM-provider processing contracts;
- deterministic HS2017 product search and confirmation;
- English and French trader journeys;
- a public, current, self-contained coverage statement.

### Milestone C: expanded utility inside locked geography

Owner/approver: Legal/Corpus Steward and Product Owner. Corpus preparation may
run in parallel with Milestones A and B, but no expanded entry may be published
until Milestone A gates and the entry-specific acceptance evidence pass.

Required outcomes:

- more verified HS6 rules, tariff rows, statuses, and evidence requirements;
- new golden and integration cases tied to real promoted corpus entries;
- no change to the five-country/nine-direction lock without explicit approval;
  and
- coverage expansion measured separately from corridor-profile publication.

### Milestone D: institutional product decision

Owner/approver: Product Owner with Security/Privacy Lead. Milestone D is not
authorized by this PRD and requires a separately approved institutional PRD.

Agency/bank dashboards, multi-tenancy, RBAC, consent, public-case sharing,
friction aggregation, privacy thresholds, and exports require a separate
approved product increment. They must not be inferred from the current API-key
operator surface.

## 19. Success metrics

### 19.1 Correctness and trust

- zero known false-positive eligibility decisions in the released golden
  corpus;
- 100% snapshot-freeze success for persisted new evaluations;
- 100% replay-mode labeling;
- 100% required provenance completeness for frozen evaluations;
- zero browser-visible reusable backend credentials; and
- zero unsupported combinations presented as supported.

### 19.2 Product usability

- at least 80% assessment completion among moderated-beta users who begin with a
  supported combination and have the required facts;
- at least 70% completion after the first clarification request;
- 100% of successfully persisted results have a retrievable, ownership-checked
  audit trail;
- at least 90% of usability-test participants correctly distinguish legal
  eligibility from evidence readiness;
- mobile completion is no more than 10 percentage points below desktop; and
- zero critical or high-severity WCAG 2.2 AA defects at beta launch.

### 19.3 Reliability

- at least 99.5% monthly availability for the deterministic assessment API,
  excluding approved maintenance;
- the success and latency thresholds in Section 16.3 at both load gates;
- zero accepted responses that claim persistence when snapshot persistence
  failed;
- at least 99% successful deterministic fallback when NIM is unavailable and a
  valid typed assessment can proceed;
- recovery point objective of 24 hours or less and recovery time objective of 4
  hours or less, verified by restore exercise before production;
- rollback to the prior application release within 30 minutes in a staged
  exercise; and
- acknowledgement of production-blocking alerts within 15 minutes during the
  declared support window.

Usage volume and conversion metrics must never substitute for legal correctness,
replay safety, source integrity, or coverage truth.

## 20. MVP acceptance criteria

The repository's v0.1 MVP is accepted only when a current release candidate can
demonstrate all of the following:

1. All 15 locked golden cases reproduce their expected outcomes.
2. Direct, case-backed, and assistant-triggered assessments preserve the same
   deterministic fields for equivalent facts.
3. Every newly persisted assessment returns replay identifiers and reconstructs
   as `snapshot_frozen`.
4. A missing required source snapshot prevents evaluation persistence.
5. Seeded legacy rows remain labeled `legacy_live_fallback`.
6. Rule, tariff, status, evidence, source, provision, case, audit, intelligence,
   and health APIs meet their documented contracts.
7. The browser UI uses only `/web/api/` and contains no reusable backend secret.
8. NIM clarification and degraded fallback never fabricate or alter engine
   fields.
9. The public UI clearly handles missing facts, incomplete evidence,
   non-operational/provisional status, unsupported scope, API failure, rate
   limiting, NIM degradation, and persistence failure.
10. The published coverage statement distinguishes the acceptance corpus from
    active corridor profiles and real mirrored corpus scope.
11. Current-head unit, integration, frontend, NIM, security, build, production
    image, and 10c/100c gates pass without weakened criteria.
12. Production runbook, rollback, backup/restore, monitoring, and incident paths
    are verified using reproducible evidence.

Passing the engine MVP does not by itself mean the product is ready for an
unrestricted public launch. Public-launch readiness additionally requires the
Milestone B experience, accessibility, session, coverage-publication, and trust
requirements.

## 21. Risks and explicit blockers

### 21.1 Product risks

- A Boolean `eligible` field can obscure uncertain or incomplete outcomes if
  UI copy and status fields are ignored.
- The current form supplies too few production facts for many real rule
  pathways.
- Acceptance fixtures can be mistaken for published product coverage.
- `confidence_class` can be mistaken for probabilistic confidence.
- NIM fluency can make advisory prose appear more authoritative than the engine
  result.

### 21.2 Data and legal risks

- Real tariff and status coverage may lag the allowlisted geography.
- Source material may be provisional, superseded, or incomplete.
- Parser ambiguity can produce invalid executable expressions if promotion
  controls are bypassed.
- Legacy live fallback cannot guarantee the same replay quality as frozen rows.

### 21.3 Deployment risks

- Application instrumentation does not prove external alerting, retention, or
  on-call readiness.
- Historical load or test artifacts do not prove current-head behavior.
- Production settings, database pool size, worker count, and Redis behavior
  require environment-specific validation.
- A private API-key beta must not be described as public-user authentication.

### 21.4 Named release blockers

| ID | Blocker | Owner | Blocks |
|---|---|---|---|
| `PRD-B01` | Replace Boolean-only public outcome with the multi-state API and UI contract | Engineering Lead | Public beta |
| `PRD-B02` | Unify assessment date validation and add explicit `assessment_date` | Engineering + Legal/Corpus | Public beta |
| `PRD-B03` | Bind browser cases/audits to secure sessions and enforce object ownership | Security/Privacy + Engineering | Public beta |
| `PRD-B04` | Approve privacy, retention, data-subject, transfer, and immutable-audit policy | Security/Privacy + Legal | Production personal data |
| `PRD-B05` | Approve deployed NIM provider processing and retention terms | Security/Privacy | Public NIM traffic |
| `PRD-B06` | Implement public abuse controls and NIM cost budgets | Engineering + Security | Public beta |
| `PRD-B07` | Add idempotency for assessment-producing mutations | Engineering Lead | Public beta |
| `PRD-B08` | Deliver reviewed English and French trader journeys | Product + Legal/Corpus | Francophone public beta |
| `PRD-B09` | Publish current coverage statement and legacy-row inventory | Legal/Corpus Steward | Deployment/public claims |
| `PRD-B10` | Verify monitoring, alert response, backup/restore, RPO/RTO, and rollback SLOs | Engineering Lead | Deployment readiness |

## 22. Definition of done

A product requirement is complete only when:

1. Code implements the intended behavior without weakening deterministic,
   replay, secret, API-family, coverage, or legacy invariants.
2. The narrowest meaningful test fails without the behavior and passes with it.
3. User, API, corpus, developer, and operator documentation describes the same
   runtime contract.
4. Required verification evidence is generated from the current candidate.
5. Any remaining limitation is explicitly labeled as a blocker rather than
   hidden behind a completion percentage.

The human product owner decides when a milestone is accepted after reviewing
the corresponding gate evidence. Documentation or an AI-generated status claim
cannot mark the product released.
