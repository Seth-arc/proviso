# AGENTS.md — Proviso Repository Constitution

**Repository:** Proviso  
**Legacy repository/product names:** AfCFTA Live, AfCFTA Intelligence System (AIS)  
**Applies to:** Codex, other coding agents, human contributors, contractors, maintainers, corpus stewards, and integration teams  
**Status:** Normative repository instruction  
**Primary objective:** Preserve Proviso’s product intent, deterministic truth, security boundaries, auditability, and architectural coherence while enabling rapid implementation

---

## 1. Read this first

This file is the operating constitution for work in this repository.

Before changing any file, an agent MUST:

1. Read this `AGENTS.md` in full.
2. Inspect the repository tree.
3. Read the applicable product and technical documents.
4. Identify the exact requirement, defect, or approved change being implemented.
5. Inspect the existing implementation and tests before proposing a change.
6. State the intended scope, affected contracts, risks, and verification plan.
7. Keep the change narrow unless a broader approved requirement explicitly demands otherwise.

Do not begin by rewriting architecture, replacing frameworks, renaming core concepts, or creating new abstractions.

The repository is not a blank-slate project.

---

## 2. Product mission

Proviso is continental trade-assurance and agency infrastructure for African cross-border commerce.

It converts informal productive intent into a persistent, evidence-backed, institution-readable **Trade Record** that can progress through:

- origin and tariff assessment;
- evidence preparation;
- certification readiness;
- customs readiness;
- trade-finance readiness;
- insurance readiness;
- institutional handoff;
- shipment and border events;
- remediation;
- and transaction outcomes.

Its initial wedge is AfCFTA rules of origin, tariffs, evidence readiness, and transaction assurance.

Its long-term purpose is:

> Reduce the institutional knowledge, social capital, political access, procedural expertise, and repeated coordination effort required to turn African productive intent into completed cross-border trade.

The product must reduce system friction without hiding legal limits or impersonating institutional authority.

---

## 3. Strategic doctrine

All implementation work MUST remain consistent with these doctrines.

### 3.1 Agency without expertise

Users should not need to become customs, legal, finance, insurance, or logistics experts before initiating a supported trade.

The system should absorb institutional complexity without reducing user control.

### 3.2 Authority without opacity

Every material fact, source, determination, policy, decision, and explanation must expose its authority, provenance, effective date, and limitations.

### 3.3 Coordination without institutional impersonation

Proviso may prepare, verify, route, and coordinate a transaction.

Proviso must not falsely claim to:

- issue a certificate of origin;
- make a customs decision;
- approve credit;
- bind an insurer;
- issue a permit;
- or exercise another institution’s legal authority.

### 3.4 Automation without fabricated certainty

AI may parse, clarify, explain, translate approved content, and suggest non-authoritative next steps.

AI must not manufacture legal truth, institutional approval, evidence, or missing facts.

### 3.5 Reuse before reconstruction

Previously verified information should be reused through governed profiles and records rather than repeatedly collected.

### 3.6 Open standard, proprietary assurance

The core Trade Record and interoperability model may be publicly specified.

The executable corpus, assurance logic, institutional workflow mappings, evidence intelligence, remediation, integrations, and outcome intelligence are controlled product assets.

### 3.7 Outcomes improve operations, not law

Transaction outcomes may improve workflow design, routing, remediation, and analytics.

Outcome data must never silently change deterministic legal logic.

### 3.8 Integrate where possible; route around fragmentation where necessary

Proviso should integrate with institutions where approved interfaces exist.

Where they do not exist, Proviso may prepare lawful structured handoffs. It must not bypass lawful authority.

---

## 4. Product architecture

The governing product relationship is:

```text
Proviso Engine
      ↓
Proviso Trade Record
      ↓
Institutional Decision Services
```

### 4.1 Proviso Engine

The Engine owns deterministic assessments based on released, versioned, promoted data.

It includes:

- HS6 resolution;
- product-specific rules of origin;
- typed rule expressions;
- general-origin checks;
- cumulation where supported;
- direct-transport checks where supported;
- tariff resolution;
- operational-status overlays;
- evidence requirements;
- deterministic legal outcomes;
- atomic persistence;
- provenance snapshots;
- and replay.

### 4.2 Proviso Trade Record

The Trade Record is the canonical economic object.

It represents economic intent as it matures through:

```text
Trade Intent
→ Trade Opportunity
→ Party and Product Profiles
→ Product-Origin Profile
→ Corridor and Regulatory Assessment
→ Evidence Package
→ Institution-Ready Transaction
→ Institutional Submission
→ Shipment and Border Events
→ Institutional Outcome
→ Post-Clearance and Historical Record
```

The Trade Record must accumulate history. It must not destructively rewrite past decisions.

### 4.3 Institutional Decision Services

These services prepare and route Trade Records into external workflows.

They may support:

- customs and certification readiness;
- finance readiness;
- insurance readiness;
- evidence review;
- institutional intake;
- remediation;
- and outcome return.

External institutions retain final authority.

---

## 5. Current implementation boundary

The current repository originated as **AfCFTA Live / AIS** and already contains a bounded Engine product.

Do not describe future Platform capabilities as implemented.

Current or partially current capabilities include:

- deterministic assessment;
- HS6 resolution;
- rule and pathway evaluation;
- general-origin checks;
- tariff and status resolution;
- evidence requirement calculation;
- case and evaluation persistence;
- frozen snapshots and replay;
- API-key-protected machine routes;
- browser-safe BFF routes;
- NIM-assisted intake and explanation;
- corridor profiles and alerts;
- corpus ingestion and promotion;
- golden tests;
- a React/Vite trader interface;
- and deployment/load-test foundations.

The following are not automatically current capabilities:

- institutional multi-tenancy;
- RBAC dashboards;
- public identity;
- public-to-institution consent;
- evidence file storage;
- OCR;
- automated evidence verification;
- bank integration;
- customs integration;
- insurer integration;
- certificate issuance;
- customs filing;
- finance underwriting;
- continent-wide Engine coverage;
- or cross-institution record reuse.

When uncertain, classify a capability conservatively and inspect the implementation.

---

## 6. Source-of-truth hierarchy

### 6.1 Current runtime truth

When sources disagree, use this order:

1. Executable schemas and validated runtime contracts.
2. Passing contract and integration tests.
3. Approved database migrations.
4. Approved event schemas.
5. Corpus source registry, manifests, and promotion records.
6. Approved architecture decision records.
7. This `AGENTS.md`.
8. Approved PRDs.
9. API documentation.
10. README and explanatory documentation.

Do not change valid runtime behavior merely to match stale prose.

Correct stale documentation or create an approved migration.

### 6.2 Product target truth

Use this order:

1. Approved Proviso Platform PRD.
2. Approved Proviso Engine PRD.
3. Approved Institutional Workflow PRD.
4. Approved architecture decision records.
5. Approved release manifest.
6. Approved implementation plan.
7. Strategy and supporting documentation.

A strategy document does not authorize implementation by itself.

---

## 7. Documents to inspect

Before implementing a task, inspect applicable files if present:

- `AGENTS.md`
- `README.md`
- `CONTRIBUTING.md`
- `ARCHITECTURE.md`
- `SECURITY.md`
- `PRIVACY.md`
- `DATA_GOVERNANCE.md`
- `THREAT_MODEL.md`
- `COVERAGE.md`
- `RELEASE.md`
- `CHANGELOG.md`
- `CODEOWNERS`
- `docs/product/`
- `docs/adr/`
- `docs/corpus/`
- `docs/integrations/`
- `docs/runbooks/`
- `schemas/api/`
- `schemas/events/`
- `schemas/trade-record/`
- release manifests
- `pyproject.toml`
- frontend `package.json`
- CI workflows
- migrations
- existing tests near the affected code

If one of these documents does not exist, do not invent its contents inside unrelated implementation work. Record the missing governance artifact and create it only when the task authorizes that work.

---

## 8. Protected invariants

No change may weaken these invariants without an approved ADR, migration plan, rollback plan, required owner approval, and release-blocking tests.

### 8.1 Deterministic ownership

The same:

- released corpus;
- normalized typed inputs;
- Engine version;
- policy-independent Engine configuration;
- and assessment date

must produce the same deterministic result.

### 8.2 Fail closed

Missing, stale, contradictory, unverifiable, unsupported, or unpersistable truth must not become a positive determination.

### 8.3 Explicit unsupported scope

Unsupported countries, corridors, products, dates, rules, tariffs, material origins, and workflows must return explicit typed unsupported or insufficient-information states.

They must not be silently approximated.

### 8.4 Legal eligibility is not readiness

Keep separate:

- legal outcome;
- determination basis;
- tariff outcome;
- evidence readiness;
- operational status;
- certification readiness;
- customs readiness;
- finance readiness;
- insurance readiness;
- institutional acceptance;
- and integrity signals.

Do not replace these with one universal score.

### 8.5 Atomic snapshot freezing

Every newly persisted deterministic evaluation must atomically preserve the required decision and provenance snapshots.

If required provenance cannot be frozen, persistence must fail.

### 8.6 Immutable historical decisions

Reassessment creates a new evaluation or decision record.

Do not overwrite an existing historical evaluation.

### 8.7 Replay integrity

Replay modes remain:

- `snapshot_frozen`
- `legacy_live_fallback`

Never relabel a legacy record as frozen.

Never silently fall back from a missing frozen snapshot to current live data.

### 8.8 Authority separation

Material values must remain distinguishable as:

- `AUTHORITATIVE_SOURCE`
- `ENGINE_DETERMINATION`
- `INSTITUTION_VERIFIED`
- `USER_DECLARED`
- `INSTITUTION_POLICY`
- `INSTITUTION_DECISION`
- `HUMAN_REVIEW`
- `ADVISORY`

Do not collapse these into a generic fact or result.

### 8.9 Source authority separation

Preserve source tiers:

- binding;
- official operational;
- interpretive;
- analytic enrichment.

Interpretive or analytic material must not silently override binding or official operational truth.

### 8.10 Engine-policy separation

Institution-specific policy must remain outside the deterministic legal Engine.

Do not encode a bank, insurer, DFI, customs office, or programme policy as general law.

### 8.11 Browser-machine trust separation

Reusable API credentials, NIM keys, service secrets, and privileged tokens must never enter:

- frontend source;
- browser bundles;
- browser storage;
- browser-visible network requests;
- or public logs.

### 8.12 Object ownership is authorization

Possession of an identifier is not authorization.

UUID entropy must never be treated as an access-control mechanism.

### 8.13 Tenant isolation

No code path may permit cross-tenant reads, writes, search, analytics, cache access, event delivery, or file access without explicit authorization.

### 8.14 Consent enforcement

Sharing and institutional handoff must enforce the approved consent and purpose model at read, write, export, and event-delivery time.

### 8.15 Versioned contracts

APIs, events, schemas, corpus entries, institutional policies, and release coverage must be versioned.

### 8.16 Date-aware resolution

The authoritative resolution field is `assessment_date` once the approved migration is complete.

Do not introduce new year-only decision paths.

### 8.17 Transparent coverage

Country presence does not imply full:

- corridor;
- product;
- rule;
- tariff;
- evidence;
- date;
- profile;
- workflow;
- or institutional coverage.

### 8.18 Test evidence is not market evidence

Golden, synthetic, and fixture data must never be presented as real transaction coverage.

### 8.19 AI is additive and degradable

A model outage must not corrupt, change, or block a deterministic assessment that can proceed with valid typed input.

### 8.20 Outcome data cannot rewrite law

Institutional outcomes may inform operational analytics and product improvement.

They must not automatically modify released legal rules or legal determinations.

---

## 9. Existing Engine semantic contracts

Preserve these meanings unless an approved Engine migration explicitly changes them.

### 9.1 Legal outcomes

- `eligible`
- `not_eligible`
- `uncertain`
- `not_yet_operational`
- `insufficient_information`
- `unsupported_scope`

A deprecated Boolean `eligible` may only be derived as true when:

```text
legal_outcome == "eligible"
```

The Boolean is not the authoritative legal result.

### 9.2 Determination basis

- `complete`
- `provisional`
- `incomplete`

These are not probabilities.

Do not introduce probabilistic legal confidence by renaming or extending `confidence_class`.

### 9.3 Evidence fields

`existing_documents` is canonical.

`submitted_documents` is legacy input compatibility only.

Do not introduce new uses of the legacy name.

### 9.4 Persona modes

- `exporter`
- `officer`
- `analyst`
- `system`

Persona may alter questions, detail, or rendering.

Persona must not alter deterministic legal fields for equivalent facts.

### 9.5 NIM response types

Where the existing NIM contract remains active:

- `clarification`
- `assessment`
- `error`

Engine-owned fields must pass through unchanged.

---

## 10. Current locked Engine geography

Unless an approved scope change and corpus promotion authorize expansion, the current v0.1 Engine country set is:

- `NGA` — Nigeria
- `GHA` — Ghana
- `CIV` — Côte d’Ivoire
- `SEN` — Senegal
- `CMR` — Cameroon

Current runtime directed pairs include:

- `GHA -> NGA`
- `NGA -> GHA`
- `CMR -> NGA`
- `NGA -> CMR`
- `CIV -> NGA`
- `SEN -> NGA`
- `GHA -> CIV`
- `CIV -> SEN`
- `GHA -> CMR`

Do not add, advertise, or infer support for a new country or direction from general AfCFTA membership.

Cumulation involving an origin outside released corpus coverage must return an explicit unsupported or insufficient-information result.

---

## 11. Continental Platform target

The wider Platform strategy targets three regional nodes:

### West/Central

- Nigeria
- Ghana
- Côte d’Ivoire
- Senegal
- Cameroon

### East

- Kenya
- Uganda
- Tanzania
- Rwanda

### Southern

- South Africa
- Zambia
- Zimbabwe
- Mozambique
- Botswana

These are Platform targets, not current Engine release claims.

A task that adds a new regional node, country, corridor, HS family, tariff set, or institutional workflow requires explicit scope, corpus, security, test, and release-manifest approval.

---

## 12. Corridor coverage tiers

Use exactly these coverage concepts.

### Tier A — Operational Assurance Corridor

Requires promoted legal and tariff corpus, operational status, product coverage, evidence mappings, institutional mappings, golden cases, real transaction testing, at least one institutional workflow, provenance, replay, monitoring, and support ownership.

### Tier B — Assessment Corridor

Supports bounded origin/tariff assessment and selected evidence requirements with explicit limitations.

It is not institutionally integrated.

### Tier C — Intelligence Corridor

Provides advisory corridor information, sources, institutions, requirements, and known friction.

It must not produce a full Transaction Assurance Determination.

Do not create alternate coverage labels without an approved product decision.

---

## 13. Trade Assurance Pack

The governed expansion unit is:

```text
directed corridor
× sector or product family
× institutional workflow
```

A Trade Assurance Pack may include:

- directed corridor;
- transit route;
- priority HS6 lines;
- origin rules;
- tariffs;
- operational status;
- licences and permits;
- responsible institutions;
- evidence requirements;
- certification workflow;
- customs mapping;
- finance mapping;
- insurance mapping;
- golden cases;
- real transaction tests;
- integration contract;
- escalation;
- support owner;
- and coverage tier.

Do not expand countries, corridors, product families, or workflows independently without reconciling the full pack impact.

---

## 14. Repository working protocol

### 14.1 At the start of every task

The agent MUST produce a short internal or user-visible task frame containing:

- objective;
- governing requirement or defect;
- files likely affected;
- protected invariants at risk;
- assumptions;
- decisions required;
- and verification plan.

Do not start editing until the scope is coherent.

### 14.2 Inspect before editing

Before editing a component:

1. Read its public interfaces.
2. Read its models and schemas.
3. Read nearby tests.
4. Search for all call sites.
5. Search for duplicated terminology.
6. Check migrations and compatibility constraints.
7. Check whether documentation or release manifests are affected.

### 14.3 Prefer the smallest coherent change

Do not combine:

- feature work;
- refactoring;
- dependency replacement;
- naming cleanup;
- formatting changes;
- and architecture changes

in one task unless the approved scope requires them together.

### 14.4 Preserve unrelated work

Do not revert, reformat, rename, or “clean up” unrelated files.

Assume uncommitted or concurrent work may belong to the user.

### 14.5 Keep a change ledger

For non-trivial tasks, maintain a concise ledger in the task response or approved working file:

```text
Requirement or defect:
Scope:
Files changed:
Schemas changed:
APIs changed:
Events changed:
Migrations:
Security impact:
Privacy impact:
Corpus impact:
Compatibility impact:
Tests:
Documentation:
Remaining risks:
```

### 14.6 Context recovery after interruption

If context is lost or a session resumes:

1. Re-read `AGENTS.md`.
2. Inspect `git status` and current diff.
3. Re-read the applicable requirement and ADR.
4. Reconstruct the change ledger.
5. Run the narrowest relevant tests before continuing.
6. Do not assume previous reasoning remains correct.

---

## 15. Requirement traceability

Every non-trivial change MUST be tied to one of:

- a PRD requirement ID;
- a named defect;
- a security finding;
- a privacy finding;
- an approved ADR;
- a corpus promotion;
- an operational incident;
- or an approved maintenance task.

Do not implement a strategy statement directly.

If no approved requirement exists:

1. record the gap;
2. propose a requirement or decision;
3. stop before making a product-semantic or irreversible change.

Commit messages and pull requests should reference the governing identifier.

---

## 16. Change classification

Classify each change as exactly one primary type:

- defect correction;
- approved requirement implementation;
- security remediation;
- privacy remediation;
- corpus update;
- data migration;
- performance improvement;
- operational improvement;
- behavior-preserving refactor;
- dependency update;
- experimental work;
- architecture change.

A behavior-preserving refactor must not include undocumented behavior changes.

Experimental work must remain disabled in production by default and must have an owner and expiry.

---

## 17. Stop-and-escalate conditions

An agent MUST stop and request an explicit product, architecture, legal, corpus, security, or privacy decision before doing any of the following:

### Product and authority

- Add or redefine an authority class.
- Change legal-outcome semantics.
- Change determination-basis semantics.
- Collapse readiness dimensions.
- Give Proviso a new institutional decision authority.
- Add probabilistic eligibility.
- Add fraud findings rather than integrity signals.
- Change the Trade Record’s canonical ownership model.

### Scope and corpus

- Add a country.
- Add a directed corridor.
- Add a new HS decision level.
- Add a new rule pathway type.
- Expand cumulation scope.
- Promote a new source authority type.
- Change source precedence.
- Use live websites as runtime legal truth.
- Publish coverage not reconciled to the release manifest.

### Security and privacy

- Add identity or KYC processing.
- Add public sharing.
- Add cross-tenant sharing.
- Add file upload or document storage.
- Add OCR or document extraction.
- Add biometric, bank-account, or payment data.
- Change retention or deletion.
- Add a new processor or AI provider.
- Change cross-border data processing.
- Add predictive risk profiling.
- Create a new administrative access path.

### Architecture and data

- Replace the frontend framework or build system.
- Replace the persistence model.
- Introduce a new service boundary.
- Introduce a new event broker.
- Introduce a graph database.
- Create a regional schema fork.
- Create institution-specific Engine logic.
- Perform an irreversible migration.
- Rewrite frozen historical records.
- Change replay semantics.
- Change the canonical event envelope.

### Operations

- Lower test thresholds.
- Replace performance baselines merely to obtain a pass.
- Bypass a release gate.
- Add a production-only code fork.
- Add a hidden feature flag.
- Add an undocumented environment variable.
- Make migrations implicit at startup.
- Make corpus promotion implicit at startup.

The agent must not resolve these through an undocumented assumption.

---

## 18. AI coding-agent rules

### 18.1 The agent MUST

- read this file before acting;
- identify the requirement or defect;
- inspect existing code and tests;
- preserve protected invariants;
- follow existing patterns unless an ADR authorizes change;
- create typed schemas instead of implicit dictionaries for core domains;
- add the narrowest meaningful tests;
- test failure behavior;
- update affected documentation;
- update release or coverage artifacts when applicable;
- report assumptions;
- report files changed;
- report tests run;
- report tests not run and why;
- report compatibility impact;
- and report remaining risks.

### 18.2 The agent MUST NOT

- invent product requirements;
- infer partnerships or integrations;
- broaden geography or coverage;
- infer legal facts;
- infer missing production facts;
- add AI-generated authoritative fields;
- weaken validation;
- weaken authorization;
- treat UUIDs as access control;
- expose secrets;
- log sensitive free text;
- disable tests;
- delete failing tests;
- lower coverage thresholds;
- silently change enums;
- silently rename fields;
- silently change nullability;
- add institution-specific legal logic to the Engine;
- add untyped core metadata;
- rewrite snapshots;
- alter historical decisions;
- add dependencies for convenience without review;
- or claim work is complete without verification evidence.

### 18.3 The agent SHOULD

- favor explicit domain types;
- favor reversible changes;
- favor expand-and-contract migrations;
- favor additive API evolution;
- favor idempotent writes;
- favor transactional outbox patterns for external events;
- favor deterministic renderers as AI fallback;
- favor configuration over customer-specific code;
- and favor one canonical model with governed extensions.

---

## 19. Architecture decision records

Create or update an ADR when a task materially changes:

- service or module boundaries;
- database technology;
- Trade Record ownership;
- identity;
- tenancy;
- authorization;
- consent;
- API versioning;
- event architecture;
- evidence storage;
- document processing;
- AI provider abstraction;
- corpus model;
- standards mapping;
- audit storage;
- data residency;
- deployment topology;
- or frontend framework.

An ADR must include:

- ID;
- title;
- status;
- context;
- constraints;
- considered options;
- decision;
- consequences;
- rejected alternatives;
- migration impact;
- rollback;
- security impact;
- privacy impact;
- operational impact;
- and review trigger.

Never delete superseded ADRs. Link them to their replacement.

---

## 20. API rules

### 20.1 Existing boundaries

- Machine/operator clients use `/api/v1/`.
- Browser clients use same-origin `/web/api/`.

Do not repurpose these boundaries silently.

### 20.2 Compatibility

Public and institutional APIs must define:

- version;
- authentication;
- authorization;
- tenant context;
- request ID;
- correlation ID where applicable;
- idempotency behavior for retriable mutations;
- typed errors;
- pagination;
- rate limiting;
- deprecation;
- and compatibility.

### 20.3 Prohibited API changes

Do not:

- rename fields silently;
- change enum meaning in place;
- remove fields without deprecation;
- change nullability without review;
- return untyped free-text errors where a typed contract exists;
- return success when persistence failed;
- or expose internal stack traces, SQL, secrets, or raw model-provider payloads.

### 20.4 Idempotency

Retriable mutations must define:

- idempotency key;
- key scope;
- replay window;
- stored result behavior;
- payload-conflict behavior;
- and audit behavior.

---

## 21. Event rules

Events are durable integration contracts.

Every event must define:

- event ID;
- event name;
- schema version;
- producer;
- tenant;
- actor;
- subject;
- timestamp;
- correlation ID;
- causation ID;
- idempotency key;
- authority class;
- privacy class;
- payload;
- ordering assumptions;
- delivery guarantee;
- retry policy;
- dead-letter behavior;
- replay behavior;
- and retention.

Use at-least-once delivery with idempotent consumers unless a stronger guarantee is proven.

Do not:

- repurpose existing event fields;
- reuse an event name for different semantics;
- include unbounded payloads;
- include raw sensitive documents;
- or assume global event ordering.

Breaking changes require a new event version or event type.

---

## 22. Database and migration rules

Every migration must be:

- version controlled;
- deterministic;
- reviewed;
- tested;
- observable;
- compatible with deployment strategy;
- and reversible where feasible.

Prefer expand-and-contract:

1. add new structure;
2. deploy compatible writers/readers;
3. backfill where lawful;
4. verify;
5. migrate all consumers;
6. stop old writes;
7. remove old structure after the compatibility window.

Do not:

- rewrite frozen snapshots;
- delete historical decisions;
- change authority semantics in place;
- make destructive changes without staged migration;
- rename columns without compatibility handling;
- perform undocumented production edits;
- or combine corpus promotion with application startup.

Backfills must record:

- method;
- actor;
- timestamp;
- source;
- affected rows;
- failures;
- and verification.

---

## 23. Domain-model rules

Every canonical object should have:

- stable identifier;
- schema version;
- owner;
- lifecycle;
- authority model;
- provenance;
- privacy classification;
- retention;
- and compatibility policy.

Core objects include:

- Trade Record;
- Party Profile;
- Product-Origin Profile;
- Corridor Profile;
- Transaction Instance;
- Evidence Manifest;
- Decision Record;
- Institutional Workflow Definition;
- Consent Grant;
- Institutional Submission;
- Outcome Event.

Do not use generic JSON or “metadata” fields to avoid modeling core:

- legal;
- identity;
- transaction;
- evidence;
- authority;
- policy;
- or decision semantics.

Extension fields must be:

- namespaced;
- schema validated;
- versioned;
- governed;
- and prohibited from overriding canonical fields.

---

## 24. Corpus rules

Legal, tariff, status, and evidence-requirement changes are executable product changes, not ordinary content edits.

Every corpus update must record:

- source;
- authority tier;
- source version;
- publication date;
- effective date;
- capture date;
- checksum;
- parser version;
- extraction artifact;
- reviewer;
- validation output;
- affected jurisdictions;
- affected directions;
- affected HS lines;
- affected cases;
- promotion state;
- and reassessment impact.

Raw source and extraction artifacts are immutable.

Ambiguous parser output must enter review.

The parser must never invent a rule.

Corpus changes must pass:

- schema validation;
- source validation;
- expression validation;
- provenance validation;
- regression tests;
- golden tests;
- coverage reconciliation;
- and promotion gates.

---

## 25. Coverage-claim rules

No code, UI, README, API documentation, proposal, or marketing copy may claim support beyond the current approved release manifest.

Always distinguish:

- represented country;
- allowlisted direction;
- promoted rule corpus;
- tariff corpus;
- golden test;
- published corridor profile;
- real transaction testing;
- institutional workflow;
- and production support.

A coverage change must update:

- runtime allowlists;
- corpus manifests;
- coverage statement;
- release manifest;
- tests;
- UI disclosures;
- API behavior;
- and documentation.

---

## 26. AI and NIM rules

AI is a boundary service, not a decision authority.

AI may:

- parse ordinary-language intent;
- produce candidate typed facts;
- ask focused clarification questions;
- explain deterministic results;
- support navigation;
- support approved multilingual copy;
- and suggest advisory next actions.

AI must not:

- choose an HS code without explicit confirmation;
- infer missing production facts as truth;
- change Engine fields;
- determine legal eligibility;
- fabricate evidence;
- fabricate sources;
- issue an institution decision;
- or hide unsupported scope.

Candidate facts must be confirmed or independently verified before use where required.

Preserve provider governance:

- provider;
- model;
- prompt version;
- processing location;
- retention;
- training use;
- subprocessors;
- timeout;
- retries;
- circuit breaker;
- fallback;
- evaluation suite;
- and incident response.

Application log settings do not govern provider-side retention.

Do not log raw sensitive user input by default.

---

## 27. Security rules

Mandatory security review is required for changes to:

- authentication;
- authorization;
- sessions;
- cookies;
- tokens;
- secrets;
- encryption;
- file upload;
- document processing;
- external callbacks;
- webhooks;
- public links;
- cross-tenant sharing;
- identity verification;
- payment information;
- AI-provider transmission;
- administration;
- or data export.

Security-sensitive code must have explicit ownership and tests.

Support users must not have default access to sensitive transaction content.

Break-glass access must be:

- time limited;
- purpose limited;
- approved;
- logged;
- reviewable;
- and automatically revoked.

---

## 28. Privacy rules

Mandatory privacy review is required for changes to:

- collected personal data;
- commercially sensitive data;
- processing purpose;
- retention;
- deletion;
- data sharing;
- subprocessors;
- cross-border transfer;
- automated profiling;
- public analytics;
- evidence storage;
- invitations;
- or outcome reuse.

Every new data element must have:

- purpose;
- authority;
- minimization rationale;
- privacy class;
- retention;
- access policy;
- sharing policy;
- correction process;
- deletion behavior;
- and audit behavior.

Do not accept production-sensitive data until policy, notice, contracts, and deployed controls agree.

---

## 29. Evidence-file boundary

Declared document-type inventory is distinct from raw evidence-file storage.

Do not add:

- file upload;
- file storage;
- OCR;
- malware scanning;
- document extraction;
- document verification;
- or content comparison

without a separately approved architecture and security/privacy design.

Such a design must cover:

- storage location;
- encryption;
- key ownership;
- antivirus and malware scanning;
- content-type validation;
- size limits;
- access control;
- sharing;
- retention;
- deletion;
- legal hold;
- backup;
- restore;
- and provider contracts.

---

## 30. Frontend rules

The approved near-term frontend stack is:

- React 19;
- TypeScript;
- Vite;
- Tailwind.

Do not replace the framework or build system without an approved ADR and migration plan.

The frontend must:

- use browser-safe BFF routes;
- preserve typed errors;
- show explicit unsupported and degraded states;
- distinguish AI prose from Engine fields;
- show provenance and replay state;
- support mobile widths;
- meet WCAG 2.2 AA;
- and preserve English/French language-neutral deterministic IDs.

The frontend must not:

- expose service secrets;
- claim persistence when persistence failed;
- show a positive determination from unsupported or incomplete facts;
- or hide legal/status limitations behind a single badge.

---

## 31. Accessibility and localization

Core workflows must satisfy WCAG 2.2 AA.

Changes affecting UI must consider:

- keyboard access;
- focus order;
- semantic labels;
- validation association;
- live-region announcements;
- contrast;
- reduced motion;
- mobile use;
- slow connections;
- and error recovery.

English and French public trader journeys require reviewed copy.

Machine translation alone is not approved legal or institutional copy.

Identifiers, enums, and deterministic fields remain language neutral.

---

## 32. Error contracts

Errors must be typed.

Each error should define:

- code;
- protocol status;
- safe user message;
- operator detail;
- retryability;
- remediation;
- request ID;
- and audit behavior.

Keep distinct:

- validation failure;
- unsupported scope;
- insufficient information;
- permission denial;
- consent denial;
- institutional rejection;
- rate limit;
- persistence failure;
- dependency failure;
- AI degradation;
- and unexpected system failure.

Never return a success status for failed persistence.

---

## 33. Logging, metrics, and audit

Operational logs, metrics, and legal audit records are different systems of concern.

### 33.1 Logs must not contain

- secrets;
- reusable tokens;
- raw evidence documents;
- full bank details;
- unbounded free text;
- sensitive production formulas;
- or unnecessary personal data.

### 33.2 Metrics labels must not contain

- user IDs;
- transaction IDs;
- case IDs;
- organization names;
- HS descriptions;
- free text;
- or other high-cardinality values.

### 33.3 Audit records must preserve

- actor;
- action;
- authority;
- affected object;
- previous state where applicable;
- new state;
- source;
- timestamp;
- correlation;
- consent basis;
- and reason.

Do not substitute application logs for legal audit history.

---

## 34. Test requirements

Use the narrowest meaningful tests and include failure paths.

Relevant categories include:

- unit;
- domain rule;
- schema;
- API contract;
- event contract;
- integration;
- PostgreSQL migration;
- golden corpus;
- snapshot freeze;
- replay;
- authorization;
- tenant isolation;
- consent;
- idempotency;
- frontend;
- accessibility;
- localization;
- performance;
- load;
- security;
- privacy;
- restore;
- rollback;
- and end-to-end workflow tests.

A requirement is not complete when only the happy path is tested.

### 34.1 Existing minimum Engine gates

Preserve existing inherited controls unless an approved change strengthens them.

- Integration line coverage floor: 75% for the configured application package.
- CI unit line coverage floor: 90%.
- 10-concurrency gate:
  - 50 requests;
  - at least 95% success;
  - zero network errors;
  - p95 no greater than 0.5 seconds;
  - no more than 25% regression from approved baseline.
- 100-concurrency gate:
  - 500 requests;
  - at least 95% success;
  - zero network errors;
  - no more than 50% p95 regression from approved baseline.

Do not lower thresholds or replace baselines merely to make a run pass.

---

## 35. Golden-case rules

Every golden case must include:

- stable ID;
- source or synthetic classification;
- rationale;
- normalized input;
- effective date;
- expected legal result;
- expected pathway;
- expected provenance;
- supported scope;
- and owner.

Do not update a golden expectation simply because code output changed.

A golden change must explain whether:

- the previous expectation was incorrect;
- the corpus changed;
- the law changed;
- the schema changed;
- or the implementation was defective.

Synthetic golden cases must never be represented as real transaction evidence.

---

## 36. Dependency rules

Before adding a dependency, assess:

- necessity;
- existing alternatives;
- maintenance;
- security history;
- licence;
- update cadence;
- data access;
- network access;
- bundle or image impact;
- ecosystem maturity;
- and removal difficulty.

Commit lockfiles.

High-risk dependencies require extra review, especially:

- authentication;
- cryptography;
- parsers;
- document processing;
- AI SDKs;
- ORM/migration systems;
- and infrastructure agents.

Do not add a dependency merely to avoid understanding existing code.

---

## 37. Configuration rules

Every environment variable or configuration field must define:

- canonical name;
- type;
- default;
- required environments;
- validation;
- security classification;
- owner;
- and documentation.

Production-critical configuration must fail fast.

Secrets must not have insecure defaults.

Configuration that affects:

- legal outcomes;
- coverage;
- source selection;
- security;
- privacy;
- retention;
- or institutional policy

requires the same review discipline as code.

---

## 38. Feature-flag rules

A feature flag must have:

- owner;
- purpose;
- default;
- audience;
- security impact;
- start date;
- expiry date;
- cleanup issue;
- and rollback behavior.

A feature flag must not:

- bypass authorization;
- bypass legal validation;
- weaken snapshot freezing;
- expose unsupported coverage;
- change authority classes;
- or become a permanent alternate architecture.

Expired flags must be removed or explicitly renewed before release.

---

## 39. Performance and operational rules

Current inherited targets include:

- deterministic API availability of at least 99.5% monthly, excluding approved maintenance;
- RPO of 24 hours or less;
- RTO of 4 hours or less;
- staged rollback within 30 minutes;
- production-blocking alert acknowledgement within 15 minutes during the declared support window.

Do not lower these values.

Institutional production may require stricter targets through an approved decision.

Production must use:

- explicit migrations;
- explicit corpus promotion;
- checked-in deployment contracts;
- fail-fast settings;
- database-aware readiness;
- tested backup and restore;
- tested rollback;
- monitoring;
- alert delivery;
- and current-candidate release evidence.

---

## 40. Git and repository hygiene

Before changing code:

- inspect `git status`;
- inspect relevant diffs;
- do not overwrite user changes;
- do not run destructive Git commands unless explicitly instructed;
- do not force push;
- do not rewrite history;
- do not delete branches;
- and do not remove files merely because they appear unused without tracing consumers.

Keep generated artifacts out of source control unless the repository explicitly tracks them.

Do not commit:

- secrets;
- local environment files;
- personal data;
- proprietary source documents not approved for storage;
- large test artifacts without policy;
- or transient logs.

---

## 41. Pull-request and final-response format

For a completed non-trivial change, report:

### Summary

What changed and why.

### Governing requirement

Requirement ID, defect, ADR, or approved task.

### Files changed

List the important files and their roles.

### Contract impact

- schemas;
- API;
- events;
- database;
- corpus;
- security;
- privacy;
- compatibility.

### Verification

Exact tests, checks, builds, or inspections performed.

### Not verified

Anything not run or not available.

### Migration and rollback

Required steps and rollback path.

### Remaining risks

Known limitations, decisions, or follow-up work.

Do not claim success when required tests failed or were not run.

---

## 42. Canonical command discovery

Do not invent project commands.

At the start of implementation, inspect:

- `pyproject.toml`;
- `package.json`;
- lockfiles;
- `Makefile`;
- task runner configuration;
- CI workflows;
- Docker and Compose files;
- and runbooks.

Use the same commands CI and maintainers use.

If multiple commands conflict, prefer the current CI workflow and document the inconsistency.

When adding a new canonical command, update the appropriate developer documentation and CI if applicable.

---

## 43. Definition of ready

A task is ready for implementation only when it has:

- governing requirement or defect;
- user or institutional value;
- exact scope;
- exclusions;
- affected objects;
- affected states;
- acceptance criteria;
- dependencies;
- authority owner;
- security impact;
- privacy impact;
- migration impact;
- compatibility impact;
- and test strategy.

If these are missing for a high-risk change, stop and request a decision.

---

## 44. Definition of done

A change is done only when:

1. It implements an approved requirement or defect correction.
2. Protected invariants remain intact.
3. The narrowest meaningful tests fail without the behavior and pass with it.
4. Failure behavior is tested.
5. Schemas, APIs, events, migrations, and corpus artifacts are updated where applicable.
6. Security and privacy reviews are complete where triggered.
7. Documentation matches runtime behavior.
8. Observability is present.
9. Migration and rollback are documented.
10. Release evidence comes from the candidate code.
11. Known limitations are explicit.
12. No temporary bypass remains without an owner and expiry.
13. Coverage claims remain reconciled with runtime truth.
14. No frozen history was rewritten.

---

## 45. No invisible debt

Technical or product debt may be accepted only explicitly.

Every accepted debt item must have:

- debt ID;
- description;
- reason accepted;
- affected invariant or component;
- owner;
- risk;
- repayment trigger;
- target date or phase;
- release restriction;
- and verification for closure.

Do not introduce “temporary” behavior without recording its removal condition.

The governing rule is:

> Technical debt may be accepted deliberately, but it may never enter Proviso anonymously.

---

## 46. Prohibited shortcuts

Do not:

- comment out failing tests;
- delete tests to obtain a pass;
- lower thresholds to obtain a pass;
- use a best-case load run as a baseline;
- merge unresolved critical security findings;
- edit production databases manually without a controlled record;
- edit promoted corpus directly in production;
- run migrations implicitly at application startup;
- share production credentials;
- create environment-specific code forks;
- hard-code institution policies in the Engine;
- hard-code unsupported coverage;
- create undocumented API behavior;
- create undocumented configuration;
- add unreviewed generated code;
- silently suppress errors;
- or label incomplete work as complete.

---

## 47. Promethean product test

Before building or approving a major capability, test it against these questions:

1. Does it reduce the expertise required from the user?
2. Does it reduce dependence on gatekeepers?
3. Does it remove repeated coordination?
4. Does it clarify lawful institutional requirements?
5. Does it create reusable transaction truth?
6. Does it improve institutional interoperability?
7. Does it become more useful with governed use?
8. Does it preserve authority boundaries?
9. Can it create value before perfect political cooperation?
10. Does it move an economic actor to the next real transaction stage?

A feature that fails these tests should be removed, deprioritized, or justified as necessary enabling infrastructure.

---

## 48. Final constitutional principle

> The Proviso codebase is not merely an implementation. It is the executable institutional memory of the product’s authority boundaries, legal truth, security model, interoperability commitments, and user trust.

Move quickly on:

- user experience;
- workflow discovery;
- distribution;
- reversible implementation;
- and approved integrations.

Move deliberately on:

- truth;
- legal semantics;
- identity;
- authority;
- security;
- privacy;
- corpus promotion;
- institutional reliance;
- and irreversible migration.

No contributor, institution, or coding agent may trade long-term correctness for short-term convenience without an explicit, reviewed, reversible decision.
