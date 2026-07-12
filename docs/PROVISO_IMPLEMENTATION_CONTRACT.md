You are acting as a principal software architect, staff data engineer, database architect, corpus-engineering lead, API and event-contract architect, security engineer, privacy engineer, test architect, site-reliability engineer, and implementation lead.

You are working directly inside the existing Proviso repository.

Your task is to translate the approved Proviso product and data architecture contracts into the canonical executable and operational artifacts required to build, migrate, test, release, operate, and audit the Platform.

The required artifact families are:

1. canonical schemas;
2. database migrations;
3. ingestion and transformation pipelines;
4. API and event contracts;
5. automated tests and release gates;
6. corpus and product manifests;
7. operational runbooks;
8. implementation traceability;
9. deployment and rollback controls;
10. supporting repository governance updates.

Do not produce another strategy document or architecture essay.

Create or update the actual repository artifacts.

---

# 1. Required governing documents

Before modifying any file, read completely:

1. `AGENTS.md`
2. `PROVISO_PLATFORM_PRD.md`
3. `PROVISO_ENGINE_PRD.md`
4. `PROVISO_DATA_ARCHITECTURE_AND_ENGINEERING_SPEC.md`
5. applicable ADRs;
6. current schemas;
7. current migrations;
8. current APIs;
9. current event contracts;
10. current corpus manifests;
11. current tests;
12. current deployment configuration;
13. current runbooks;
14. current CI workflows.

If exact filenames differ, locate the authoritative equivalents.

Do not begin implementation before reconciling the governing documents with the existing repository.

---

# 2. Source-of-truth precedence

For current implementation truth, use:

1. executable runtime schemas;
2. passing contract and integration tests;
3. approved migrations;
4. approved API and event schemas;
5. corpus manifests and source registry;
6. current-candidate release artifacts;
7. approved ADRs;
8. `AGENTS.md`;
9. approved PRDs and architecture specifications;
10. supporting documentation.

For target behavior, use:

1. approved Platform PRD;
2. approved Engine PRD for Engine-owned semantics;
3. approved Data Architecture and Engineering Specification;
4. approved ADRs;
5. approved release manifests;
6. approved implementation plans.

Do not change runtime behavior merely to match stale prose.

Do not change approved product semantics merely because the current implementation is incomplete.

Where the current implementation and target contract differ, create:

* an explicit migration;
* a compatibility layer;
* a decision record;
* or a blocked implementation item.

Do not silently choose one.

---

# 3. Mandatory task-start procedure

Before editing files:

1. Read `AGENTS.md`.
2. Inspect the repository tree.
3. Inspect `git status`.
4. Identify uncommitted or concurrent user work.
5. Identify the governing requirement IDs.
6. Locate affected schemas, migrations, services, tests, manifests, and runbooks.
7. Search for all references to affected fields, enums, tables, events, and routes.
8. Create a change-impact assessment.
9. Identify protected invariants at risk.
10. State the intended implementation sequence.
11. State what will not be changed.
12. Identify decisions that block safe implementation.

Do not overwrite unrelated work.

Do not perform destructive Git operations.

---

# 4. Primary implementation objective

Translate approved requirements into a coherent executable contract chain:

```text
PRD requirement
→ data requirement
→ canonical schema
→ migration
→ pipeline or service behavior
→ API or event contract
→ test
→ manifest
→ observability
→ runbook
→ release evidence
```

No normative requirement may remain implemented only in prose.

No new executable artifact may exist without traceability to an approved requirement, defect, security finding, operational requirement, corpus promotion, or ADR.

---

# 5. Required implementation statuses

Classify every requested artifact or change as one of:

* `EXISTS_AND_VERIFIED`
* `EXISTS_BUT_INCOMPLETE`
* `REQUIRES_UPDATE`
* `NEW_REQUIRED`
* `DEPRECATED`
* `BLOCKED_BY_DECISION`
* `NOT_APPLICABLE`

Do not recreate an artifact that already satisfies the governing contract.

Do not mark an artifact complete without verification evidence.

---

# 6. Required repository output structure

Use the existing repository conventions where present.

Where no approved structure exists, use a structure equivalent to:

```text
docs/
  product/
    PROVISO_PLATFORM_PRD.md
    PROVISO_ENGINE_PRD.md

  architecture/
    PROVISO_DATA_ARCHITECTURE_AND_ENGINEERING_SPEC.md
    ARCHITECTURE.md

  adr/
    ADR-XXXX-*.md

  corpus/
    README.md
    SOURCE_REGISTRY.md
    MANIFEST.md
    INGESTION_LOG.md
    releases/
      <corpus-release-id>.yaml

  contracts/
    data/
    api/
    events/
    institutional/
    extensions/

  runbooks/
    migrations/
    corpus/
    events/
    restore/
    rollback/
    incidents/
    integrations/

schemas/
  trade-record/
  corpus/
  api/
  events/
  institutional/
  extensions/

migrations/

scripts/
  corpus/
  migrations/
  reconciliation/
  release/
  operations/

tests/
  unit/
  contract/
  integration/
  corpus/
  migrations/
  replay/
  authorization/
  privacy/
  events/
  performance/
  operations/

manifests/
  corpus/
  product/
  coverage/
  release/

.github/
  workflows/
  pull_request_template.md
```

Do not create duplicate directory trees if the repository already has canonical equivalents.

---

# 7. Canonical schemas

Create or update canonical schemas for the approved data products.

At minimum cover:

## 7.1 Source and corpus schemas

* Source Registry
* Source Version
* Raw Source Artifact
* Extraction Artifact
* Ingestion Run
* Corpus Candidate
* Review Queue Item
* Corpus Release
* Corpus Release Item
* Corpus Promotion Record
* Source Supersession
* Coverage Manifest Entry

## 7.2 HS and legal-rule schemas

* HS Edition
* HS Chapter
* HS Heading
* HS Subheading
* HS6 Product
* HS Concordance
* Product-Specific Rule
* Rule Component
* Eligibility Pathway
* Rule Applicability
* General-Origin Provision
* Cumulation Configuration
* Direct-Transport Requirement
* Insufficient Operation
* Rule Status Assertion

## 7.3 Tariff schemas

* Tariff Schedule Header
* Tariff Schedule Line
* Tariff Rate by Period
* Tariff Category
* Tariff Phase
* Operational Tariff Status
* Tariff Source Reconciliation
* Compound or Non-Ad-Valorem Duty representation

## 7.4 Platform schemas

* Party Profile
* Party Role
* External Identity Reference
* Product-Origin Profile
* Product-Origin Profile Version
* Bill of Materials
* Material Input
* Supplier Reference
* Production Process
* Corridor Profile
* Route
* Logistics Node
* Trade Record
* Trade Record Version
* Trade Intent
* Trade Opportunity
* Transaction Instance
* Evidence Manifest
* Evidence Item
* Decision Record
* Assurance Determination
* Remediation Task
* Shipment Event
* Outcome Event

## 7.5 Authority, consent, and institutional schemas

* Authority Assertion
* Provenance Reference
* Consent Grant
* Consent Revocation
* Sharing View
* Participant Invitation
* Institutional Workflow Definition
* Institutional Workflow Version
* Institutional Requirement
* Institutional Submission
* Institutional Field Disposition
* Institutional Case Reference
* Institutional Decision
* Institutional Outcome
* Institution-Private Annotation

## 7.6 Audit and integration schemas

* Audit Event
* Outbox Event
* Event Delivery Attempt
* Dead-Letter Event
* Processed Event
* Integration Principal
* Integration Credential Metadata
* Webhook Subscription
* Webhook Delivery
* Idempotency Record
* Replay Record

For every schema define:

* stable schema ID;
* schema version;
* owner;
* description;
* fields;
* data types;
* required fields;
* nullability;
* enums;
* constraints;
* identifiers;
* natural keys;
* authority fields;
* temporal fields;
* tenant fields;
* privacy classification;
* retention class;
* relationships;
* compatibility;
* and examples.

---

# 8. Canonical schema rules

All canonical schemas MUST:

* use stable, non-semantic identifiers;
* distinguish valid time and system time where required;
* preserve authority and provenance;
* preserve historical versions;
* support explicit supersession;
* support explicit unsupported states;
* use language-neutral identifiers;
* use fixed-precision types for money, tariffs, ratios, and percentages;
* use timezone-aware timestamps for instants;
* use date types for legal effective dates where time-of-day is irrelevant;
* define privacy and retention classes;
* define tenant ownership;
* define access implications;
* and be version controlled.

Canonical schemas MUST NOT:

* carry core domain semantics in untyped `metadata`;
* silently truncate HS8 or HS10 into HS6 without lineage;
* treat parser confidence as legal confidence;
* merge user declarations and verified facts;
* merge institution policy and legal source;
* merge legal eligibility and readiness;
* allow extensions to override canonical fields;
* use identifiers as authorization;
* or rewrite historical decisions.

---

# 9. Schema format

Use the format already approved by the repository.

Where no format is established, use:

* JSON Schema for external data contracts;
* OpenAPI schemas for HTTP APIs;
* AsyncAPI or equivalent versioned schemas for events;
* SQLAlchemy or repository-native models for runtime domain objects;
* SQL migrations for database structure;
* YAML for release and coverage manifests;
* Markdown dictionaries for human-readable governance.

Do not create competing definitions of the same schema.

Generate machine-readable contracts from one canonical source where practical.

If code generation is used, generated files must be clearly identified and reproducible.

---

# 10. Database migrations

Create migrations required to move from current state to approved target state.

Every migration must include:

* migration ID;
* governing requirement;
* purpose;
* source state;
* target state;
* compatibility strategy;
* upgrade procedure;
* downgrade or recovery procedure;
* data backfill;
* reconciliation;
* observability;
* expected duration;
* locking implications;
* rollback trigger;
* and tests.

Prefer expand-and-contract:

1. add new structures;
2. deploy compatible readers and writers;
3. backfill;
4. reconcile;
5. migrate consumers;
6. stop legacy writes;
7. remove legacy structures after the compatibility window.

Do not:

* rewrite frozen evaluation snapshots;
* delete historical decisions;
* mutate historical assessment dates;
* change authority classes in place;
* rename fields without compatibility handling;
* perform implicit production migrations at application startup;
* or combine application deployment with unreviewed corpus promotion.

---

# 11. Required migration families

At minimum evaluate and implement or explicitly block:

1. `assessment_year` or year-only input to authoritative `assessment_date`;
2. legacy `case_id` mapping to `trade_record_id`;
3. legacy `evaluation_id` mapping to `decision_record_id`;
4. preservation of `snapshot_frozen`;
5. preservation of `legacy_live_fallback`;
6. canonical authority fields;
7. Party Profile introduction;
8. Product-Origin Profile introduction;
9. Trade Record versioning;
10. Consent Grant introduction;
11. tenant ownership;
12. object authorization fields;
13. institutional workflow definitions;
14. event outbox;
15. idempotency records;
16. canonical event delivery records;
17. corpus release manifests;
18. source-version and supersession records;
19. coverage-manifest reconciliation;
20. deprecation of `submitted_documents`;
21. retention of canonical `existing_documents`;
22. migration of compatible expression trees;
23. quarantine of incompatible expression trees;
24. retirement of insecure browser audit access.

Where a migration is not currently safe, create a blocked migration plan rather than a partial implementation that weakens invariants.

---

# 12. Corpus pipelines

Create or update the following governed pipelines.

## 12.1 Source registration pipeline

```text
discover or receive
→ register
→ acquire
→ fingerprint
→ archive
→ classify authority
→ create source version
```

## 12.2 HS reference pipeline

```text
acquire structured reference
→ validate edition
→ normalize codes
→ preserve source detail
→ derive chapter and heading
→ validate counts and uniqueness
→ stage
→ review
→ promote
```

## 12.3 Tariff pipeline

```text
acquire source
→ register schedule
→ extract rows
→ normalize HS codes
→ parse tariff categories
→ parse base and period rates
→ preserve compound duties
→ validate direction and dates
→ reconcile official sources
→ review
→ promote
```

## 12.4 Appendix IV pipeline

```text
acquire legal artifact
→ extract table rows
→ preserve page and row location
→ classify rows
→ normalize HS scope
→ decompose legal rule
→ build typed components
→ build pathways
→ resolve inheritance
→ validate expression
→ review
→ golden test
→ promote
```

## 12.5 Operational-status pipeline

```text
acquire official notice
→ identify affected jurisdiction and subject
→ extract candidate assertion
→ normalize status
→ assign valid period
→ review authority
→ promote
→ trigger reassessment where required
```

## 12.6 Evidence-requirement pipeline

```text
acquire legal or institutional source
→ identify requirement
→ classify evidence type
→ map applicable rule or workflow
→ define conditions
→ review
→ version
→ promote
```

## 12.7 Institutional workflow pipeline

```text
receive approved institution contract
→ normalize required facts and evidence
→ define policy configuration
→ define workflow states
→ define field dispositions
→ conformance test
→ institution approve
→ activate version
```

## 12.8 Outcome ingestion pipeline

```text
receive external outcome
→ authenticate source
→ validate schema
→ validate consent and purpose
→ deduplicate
→ map institutional case
→ persist outcome
→ emit event
→ update shared state where authorized
→ publish analytics derivative where permitted
```

## 12.9 Analytical pipeline

```text
consume governed operational events
→ classify privacy
→ isolate tenant data
→ de-identify or aggregate
→ transform semantic models
→ test metrics
→ suppress sparse outputs
→ publish approved datasets
```

---

# 13. Pipeline contract requirements

Every pipeline must define:

* pipeline ID;
* parent requirement;
* owner;
* trigger;
* schedule;
* input contract;
* output contract;
* authority effect;
* storage zones;
* checkpoints;
* idempotency;
* retries;
* backoff;
* timeout;
* partial failure;
* dead-letter behavior;
* review queue;
* reconciliation;
* backfill;
* rollback;
* data-quality checks;
* logging;
* metrics;
* alerts;
* runbook;
* and tests.

Pipelines MUST NOT:

* promote data implicitly;
* guess ambiguous legal meaning;
* overwrite source artifacts;
* silently discard failed rows;
* silently coerce unsupported data;
* default missing legal facts to positive values;
* or mutate released corpus without a new release record.

---

# 14. Expression grammar and evaluator contracts

Create one canonical operation registry shared by:

* parser;
* JSON schema;
* database validation;
* API validation;
* evaluator;
* tests;
* and migration tools.

Resolve the known compatibility questions around:

* `fact_ne`;
* `chapter_ne_output`;
* parser operation lists;
* evaluator operation lists;
* stored expression compatibility;
* and alternative pathway representation.

The baseline grammar includes:

## Combinators

* `all`
* `any`

## Leaf operations

* `formula_lte`
* `formula_gte`
* `fact_eq`
* `fact_ne`
* `every_non_originating_input`

## Nested tariff-shift tests

* `heading_ne_output`
* `subheading_ne_output`
* `chapter_ne_output`, only if approved and implemented consistently

## Approved derived variables

* `vnom_percent`
* `va_percent`

Define:

* exact JSON schemas;
* maximum depth;
* maximum node count;
* approved facts;
* approved formulas;
* numeric precision;
* rounding;
* missing-fact behavior;
* invalid-operation behavior;
* compatibility version;
* and migration.

The evaluator MUST NOT use:

* `eval`;
* `exec`;
* dynamic imports;
* arbitrary function calls;
* attribute access;
* or untrusted code compilation.

Unknown or incompatible expressions must fail closed.

---

# 15. API contracts

Create or update API contracts only for approved capabilities.

Preserve existing boundaries:

* machine and operator APIs under `/api/v1/`;
* browser-safe APIs under `/web/api/`;

until an approved migration changes them.

Define API resources for approved Platform capabilities, including where applicable:

* Trade Records;
* Party Profiles;
* Product-Origin Profiles;
* assessments;
* evidence metadata;
* consent;
* sharing;
* institutional submissions;
* outcomes;
* audit;
* replay;
* corridor profiles;
* corpus releases;
* and integrations.

Every API operation must define:

* route;
* method;
* purpose;
* authentication;
* authorization;
* tenant context;
* consent;
* request schema;
* response schema;
* error schema;
* idempotency;
* pagination;
* rate limits;
* timeouts;
* compatibility;
* deprecation;
* audit;
* and tests.

Do not create endpoints merely because a domain object exists.

---

# 16. Event contracts

Create versioned event schemas for approved event families.

At minimum evaluate:

* `trade_record.created`
* `trade_record.updated`
* `trade_record.shared`
* `trade_record.revoked`
* `product_origin_profile.created`
* `product_origin_profile.updated`
* `product_origin_profile.invalidated`
* `assessment.requested`
* `assessment.completed`
* `assessment.failed`
* `assessment.reassessment_required`
* `evidence.required`
* `evidence.declared`
* `evidence.verified`
* `evidence.rejected`
* `evidence.expired`
* `integrity_signal.created`
* `human_review.required`
* `institutional_intake.submitted`
* `institutional_intake.accepted`
* `institutional_intake.returned`
* `institutional_decision.received`
* `shipment_status.changed`
* `source.superseded`
* `corridor_status.changed`
* `consent.granted`
* `consent.revoked`

The presence of an event contract must not imply the full workflow is currently enabled.

Every event schema must define:

* event name;
* schema version;
* producer;
* consumers;
* subject;
* authority;
* privacy class;
* purpose;
* payload;
* ordering;
* delivery guarantee;
* idempotency;
* retry;
* dead-letter behavior;
* replay behavior;
* retention;
* compatibility;
* and examples.

---

# 17. Canonical event envelope

Use one canonical envelope:

```text
event_id
event_type
schema_version
producer
tenant_id
actor_id
actor_type
subject_type
subject_id
occurred_at
ingested_at
correlation_id
causation_id
idempotency_key
authority_class
privacy_class
purpose_code
payload
```

Default delivery is at least once.

Consumers must be idempotent.

Do not assume global ordering.

Where aggregate ordering matters, define:

* aggregate key;
* sequence number;
* gap handling;
* duplicate handling;
* and replay behavior.

---

# 18. Automated tests

Create or update tests for every material implementation change.

Required categories include:

## 18.1 Schema tests

* required fields;
* nullability;
* enums;
* formats;
* constraints;
* extension validation;
* compatibility.

## 18.2 Migration tests

* upgrade;
* downgrade or recovery;
* backfill;
* dual read;
* dual write;
* reconciliation;
* frozen-history preservation;
* tenant isolation;
* rollback.

## 18.3 Corpus tests

* source metadata;
* checksums;
* authority tiers;
* HS validity;
* rule expressions;
* tariff periods;
* duplicate active records;
* promotion;
* rollback;
* source supersession;
* coverage reconciliation.

## 18.4 Deterministic Engine tests

* legal outcomes;
* determination basis;
* unsupported scope;
* missing facts;
* assessment dates;
* snapshots;
* replay;
* legacy fallback;
* persona invariance;
* AI pass-through.

## 18.5 Event tests

* schema compatibility;
* outbox atomicity;
* delivery;
* duplicates;
* ordering;
* retries;
* dead letters;
* replay;
* idempotency.

## 18.6 Authorization and privacy tests

* tenant isolation;
* object ownership;
* consent;
* purpose;
* field-level sharing;
* revocation;
* support access;
* break-glass access;
* export;
* retention;
* deletion.

## 18.7 Institutional contract tests

* submission;
* partial field acceptance;
* rejection;
* additional requirements;
* duplicate submission;
* conflicting idempotency key;
* returned status;
* institution-private fields.

## 18.8 Analytics tests

* metric definitions;
* late events;
* correction;
* tenant isolation;
* suppression;
* sparse data;
* synthetic-data exclusion;
* non-mutation of legal truth.

## 18.9 Operational tests

* backup;
* restore;
* rollback;
* alerting;
* runbooks;
* release manifest;
* current-candidate evidence.

Tests must cover failure paths, not only successful behavior.

---

# 19. Golden-case governance

Golden cases must include:

* stable case ID;
* source or synthetic classification;
* rationale;
* normalized input;
* effective date;
* expected legal outcome;
* expected pathway;
* expected provenance;
* supported scope;
* and owner.

A golden expected result must not be changed merely because implementation output changed.

Every change must state whether:

* the previous expectation was wrong;
* the source changed;
* the law changed;
* the schema changed;
* or the implementation contained a defect.

Synthetic cases must never be presented as real transaction evidence.

---

# 20. Required manifests

Create or update machine-readable manifests.

## 20.1 Corpus release manifest

Must include:

* corpus release ID;
* release date;
* source versions;
* checksums;
* HS editions;
* rule versions;
* tariff versions;
* operational-status versions;
* evidence-requirement versions;
* countries;
* corridors;
* product scope;
* effective dates;
* known limitations;
* validation evidence;
* golden-case result;
* reviewer approval;
* rollback release;
* and supersession state.

## 20.2 Product coverage manifest

Must distinguish:

* represented country;
* allowlisted direction;
* promoted legal corpus;
* promoted tariff corpus;
* golden coverage;
* corridor profile;
* real transaction testing;
* institutional workflow;
* production support;
* supported language;
* and public claim.

## 20.3 Application release manifest

Must include:

* application version;
* commit;
* Engine version;
* API version;
* event version;
* schema version;
* migration version;
* corpus version;
* supported countries;
* supported directions;
* supported HS editions;
* supported workflows;
* feature flags;
* known limitations;
* open blockers;
* open debt;
* tests;
* security evidence;
* privacy evidence;
* restore status;
* rollback status;
* and approvals.

## 20.4 Pipeline manifest

Must include:

* pipeline version;
* code commit;
* input contracts;
* output contracts;
* parser version;
* transformation versions;
* quality rules;
* dependencies;
* and compatibility.

## 20.5 Integration manifest

Must include:

* institution or partner;
* integration ID;
* contract version;
* authentication;
* scopes;
* schemas;
* events;
* endpoint or transport;
* environment;
* data classes;
* consent requirements;
* support owner;
* test status;
* and production status.

No manifest may imply current support beyond runtime truth.

---

# 21. Required runbooks

Create implementation-grade runbooks for at least:

## Corpus operations

* register a new source;
* ingest a new source version;
* re-run a parser;
* handle ambiguous extraction;
* promote a corpus release;
* rollback a corpus release;
* supersede a source;
* trigger reassessment;
* reconcile coverage.

## Database operations

* apply migration;
* validate migration;
* backfill;
* resume failed backfill;
* rollback;
* restore;
* handle incompatible data;
* verify frozen-history preservation.

## Event operations

* inspect outbox lag;
* replay event;
* recover consumer;
* process dead-letter event;
* stop duplicate side effects;
* rotate webhook secret;
* disable compromised integration.

## Institutional integration

* onboard a new institutional sandbox;
* validate conformance;
* activate workflow version;
* rotate credentials;
* revoke access;
* handle partial acceptance;
* reconcile missing outcome events;
* suspend integration.

## Security and privacy

* respond to suspected tenant leakage;
* revoke consent;
* process data export;
* process correction;
* process deletion;
* execute break-glass access;
* investigate unauthorized access;
* rotate keys and secrets.

## Release and recovery

* build release manifest;
* validate release candidate;
* promote release;
* rollback application;
* rollback corpus;
* restore database;
* validate restore;
* recover from failed migration;
* declare degraded mode.

Every runbook must define:

* purpose;
* trigger;
* prerequisites;
* responsible role;
* steps;
* verification;
* expected duration where approved;
* failure conditions;
* escalation;
* audit evidence;
* rollback;
* and closure.

---

# 22. CI and release gates

Update CI to enforce applicable controls.

At minimum evaluate:

* secret scanning;
* dependency scanning;
* Python static analysis;
* JavaScript/TypeScript static analysis;
* linting;
* formatting checks;
* schema validation;
* migration tests;
* unit tests;
* integration tests;
* PostgreSQL-backed tests;
* frontend tests;
* production build;
* API contract tests;
* event contract tests;
* corpus tests;
* parser tests;
* expression grammar tests;
* golden tests;
* replay tests;
* snapshot tests;
* authorization tests;
* privacy tests;
* browser-secret tests;
* container build;
* manifest generation;
* 10-concurrency load test;
* 100-concurrency load test;
* backup verification;
* and rollback verification.

Preserve inherited thresholds from the Engine PRD.

Do not lower test or performance thresholds merely to pass.

Diagnostic runs must not be presented as release evidence.

---

# 23. Required traceability artifacts

Create machine- or human-readable traceability for:

* PRD requirement to data requirement;
* data requirement to schema;
* schema to migration;
* requirement to pipeline;
* requirement to API;
* requirement to event;
* requirement to test;
* requirement to manifest;
* requirement to runbook;
* blocker to release phase;
* debt to release restriction;
* and current object to target object.

No implemented artifact may remain untraceable.

---

# 24. Required change-impact record

For every non-trivial implementation unit, complete:

```text
Change ID:
Title:
Change type:
Requirement:

Affected domain:
Affected schemas:
Affected tables:
Affected states:
Affected APIs:
Affected events:
Affected pipelines:
Affected corpus:
Affected manifests:
Affected runbooks:
Affected metrics:

Authority impact:
Security impact:
Privacy impact:
Retention impact:
Data residency impact:

Migration:
Backfill:
Compatibility:
Observability:
Rollback:
Reconciliation:
Tests:

Assumptions:
Decisions:
Dependencies:
Owners:
Approvers:
Release phase:
Release blockers:
```

Do not merge a non-trivial change without this assessment.

---

# 25. No-invisible-debt rule

Any accepted temporary compromise must create a debt record containing:

* debt ID;
* title;
* category;
* reason accepted;
* affected invariant;
* affected artifact;
* current compromise;
* owner;
* operational risk;
* security/privacy risk;
* repayment trigger;
* repayment plan;
* deadline;
* release restriction;
* monitoring;
* approvers;
* accepted date;
* status;
* and closure evidence.

Use:

> Technical and data debt may be accepted explicitly, but it may never enter the system anonymously.

Do not accept debt that creates:

* false positive legal outcomes;
* cross-tenant exposure;
* lost provenance;
* rewritten history;
* fabricated authority;
* secret exposure;
* uncontrolled AI writes;
* or unverifiable institutional decisions.

---

# 26. Stop-and-escalate conditions

Stop implementation and create a decision request before:

* changing legal-outcome semantics;
* changing determination-basis semantics;
* changing replay semantics;
* rewriting frozen snapshots;
* adding a country or corridor;
* changing released coverage;
* adding a new authority class;
* introducing evidence-file storage;
* adding OCR or document verification;
* adding identity or KYC;
* adding public sharing;
* changing tenant boundaries;
* changing retention;
* adding a processor or AI provider;
* adding a new event broker;
* adding a graph database;
* adding probabilistic legal decisioning;
* introducing an irreversible migration;
* creating institution-specific Engine logic;
* or replacing the approved frontend or database architecture.

Do not resolve these through undocumented assumptions.

---

# 27. Implementation sequencing

Implement in dependency order.

## Phase 1 — Contract reconciliation

* inspect existing artifacts;
* reconcile names and semantics;
* establish canonical operation registries;
* establish schema ownership;
* identify migrations;
* identify blocked decisions.

## Phase 2 — Corpus and Engine contract stabilization

* source registry;
* corpus manifests;
* expression schemas;
* HS model;
* tariff model;
* snapshot contracts;
* assessment-date contract;
* promotion and rollback.

## Phase 3 — Canonical Platform schemas

* Party;
* Product-Origin;
* Trade Record;
* versions;
* authority;
* consent;
* decisions;
* evidence metadata.

## Phase 4 — Migration and compatibility

* existing cases;
* evaluations;
* snapshots;
* legacy fallback;
* canonical fields;
* deprecated aliases.

## Phase 5 — Event and integration foundation

* outbox;
* event schemas;
* delivery;
* retries;
* dead letters;
* idempotency;
* institutional contracts.

## Phase 6 — Analytics and operational intelligence

* semantic models;
* metrics;
* suppression;
* data-quality gates;
* reporting manifests.

## Phase 7 — Operational hardening

* CI;
* release manifests;
* backup;
* restore;
* rollback;
* monitoring;
* alerting;
* and runbooks.

Do not begin a later phase by bypassing unresolved foundational contracts.

---

# 28. Required final implementation report

At the end of the task, provide:

## Summary

What was implemented and why.

## Governing requirements

List requirement, decision, defect, or ADR IDs.

## Files created

List each new file and purpose.

## Files updated

List each updated file and purpose.

## Schemas

List schema versions and compatibility impact.

## Migrations

List migrations, backfills, and rollback paths.

## Pipelines

List implemented or updated pipelines.

## APIs and events

List contracts added, updated, deprecated, or blocked.

## Tests

List exact commands and results.

## Manifests

List generated or updated manifests.

## Runbooks

List operational runbooks created or updated.

## Not verified

State what was not run or could not be verified.

## Decisions and blockers

List unresolved decisions and blocked work.

## Debt

List all newly accepted or repaid debt.

## Remaining risk

State known limitations and follow-up work.

Do not claim successful completion when required tests fail or were not executed.

---

# 29. Final implementation rules

Do not ask follow-up questions unless the repository lacks a required source document and no safe reversible action is possible.

Prefer partial, verified implementation over speculative completion.

Do not:

* invent current schemas;
* invent production integrations;
* invent credentials;
* invent external acceptance;
* invent corpus coverage;
* invent legal conclusions;
* invent migration success;
* disable tests;
* lower thresholds;
* rewrite history;
* or overwrite unrelated work.

Use existing repository conventions where they satisfy the governing contracts.

Create new abstractions only where required to prevent semantic drift, security failure, or duplicated contracts.

The repository must emerge with one coherent executable contract system for:

* schemas;
* migrations;
* pipelines;
* APIs;
* events;
* tests;
* manifests;
* and runbooks.

---

# REQUIRED INPUT 1 — PROVISO PLATFORM PRD

docs/

---

# REQUIRED INPUT 2 — PROVISO ENGINE PRD

docs/

---

# REQUIRED INPUT 3 — PROVISO DATA ARCHITECTURE AND ENGINEERING SPECIFICATION

docs/

---

# REQUIRED INPUT 4 — AGENTS.MD

docs/

---

# REQUIRED INPUT 5 — CURRENT REPOSITORY

Inspect and preserve the existing implementation, tests, migrations, corpus artifacts, and uncommitted user work.
