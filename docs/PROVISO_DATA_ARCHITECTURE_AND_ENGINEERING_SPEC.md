# Proviso Data Architecture and Engineering Specification

## 1. Document control

| Field | Value |
|---|---|
| Document ID | `PROVISO-DATA-SPEC-001` |
| Version | `1.0-draft` |
| Status | `DRAFT_FOR_RATIFICATION` |
| Date | 2026-07-12 |
| Owner | Principal Data Architect |
| Required approvers | Product Owner; Engineering Lead; Legal/Corpus Steward; Security/Privacy Lead |
| Governing sources | `PROVISO-PLATFORM-PRD-001` `1.0-draft`; Engine PRD `0.3-draft`; `AGENTS.md`; consolidated embedded baselines |
| Repository evidence | Documentation-only checkout; no executable schemas, migrations, manifests, tests, or runtime artifacts were supplied |
| Authority | Target data implementation contract; not release, coverage, legal, security, privacy, or institutional-adoption evidence |

Ratification requires every approver to approve the same version. Ratification does not authorize production data, new geography, evidence files, regulated activity, an integration, or a release.

## 2. Purpose and scope

`PRINCIPLE DAT-ARC-001`: The Platform PRD defines what Proviso must do. This specification defines how the data layer makes those requirements possible.

This specification governs acquisition, classification, fingerprinting, extraction, normalization, validation, review, promotion, versioning, storage, indexing, linking, authorization, sharing, transformation, audit, replay, reconciliation, analysis, migration, monitoring, archival, deletion, and retirement. It is sufficient to guide canonical schemas, migrations, pipelines, events, tests, manifests, and runbooks. It does not write application code or create a release claim.

Out of scope are vendor selection, institution-specific legal rules, new coverage, raw evidence storage, KYC, underwriting, filing, certificate issuance, payment execution, and predictive legal decisions.

## 3. Relationship to the governing hierarchy

```text
Proviso Platform Strategy
        ↓
Promethean Product and Agency Doctrine
        ↓
Proviso Platform PRD
        ↓
Proviso Engine PRD
        ↓
Proviso Data Architecture and Engineering Specification
        ↓
Canonical schemas, migrations, pipelines, events, tests, manifests, and runbooks
```

No requirement in this document may independently redefine product behavior, legal semantics, authority, release scope, institutional authority, or phase. Every normative requirement traces to a parent in Appendix X.

## 4. Source-of-truth precedence

### 4.1 Current implementation truth

1. Executable runtime schemas.
2. Passing contract and integration tests.
3. Approved database migrations.
4. Approved API and event schemas.
5. Approved corpus manifests and source registry.
6. Current-candidate verification artifacts.
7. Approved ADRs.
8. `AGENTS.md`.
9. Engine PRD.
10. Supporting prose.

### 4.2 Target product truth

1. Approved Platform PRD.
2. Approved Engine PRD for Engine-owned semantics.
3. Approved ADRs.
4. Approved release manifests.
5. Approved implementation plans.
6. This approved specification.

### 4.3 Data implementation truth

1. Approved canonical schemas.
2. Approved migrations.
3. Approved data contracts.
4. Approved event schemas.
5. Approved corpus manifests.
6. Approved transformation contracts.
7. Passing quality and reconciliation tests.
8. Operational runbooks.
9. Supporting documentation.

Stale prose never changes valid runtime behavior. A conflict creates a reconciliation record and, where necessary, an additive migration.

## 5. Normative language and statement metadata

`MUST` and `MUST NOT` are release-blocking. `SHOULD` and `SHOULD NOT` require an approved equivalent. `MAY` is optional. Statements are typed `PRINCIPLE`, `INVARIANT`, `REQUIREMENT`, `DECISION`, `ASSUMPTION`, `RISK`, `METRIC`, `EVIDENCE`, or `PROHIBITION`.

Status is independently one of `CURRENT_IMPLEMENTED`, `CURRENT_PARTIAL`, `APPROVED_TARGET`, `FUTURE_CANDIDATE`, `DECISION_REQUIRED`, `DEPRECATED`, or `PROHIBITED`. Earliest phase is independently one of `CURRENT_ENGINE`, `PRIVATE_PILOT`, `PUBLIC_BETA`, `INSTITUTIONAL_PRODUCTION`, `POST_LAUNCH`, `NOT_APPLICABLE`, or `BLOCKED_PENDING_DECISION`.

Because no runtime evidence is present, inherited Engine claims are `CURRENT_PARTIAL`. A requirement record contains ID, parent, statement, rationale, status, phase, owner, data product, dependencies, acceptance criteria, failure behavior, security/privacy impact, observability, and test level. Appendix A is the normative requirement catalogue.

## 6. Current implementation boundary

The inherited baseline claims deterministic HS6 assessment, typed RoO evaluation, tariffs, status, evidence readiness, cases/evaluations, atomic snapshots, replay, machine API, browser BFF, NIM overlay, profiles, alerts, corpus promotion, frontend, and load foundations. In this checkout those claims are not executable evidence and remain `CURRENT_PARTIAL`.

Not current: institutional tenancy/RBAC, public identity, consent, file evidence, OCR, verification, bank/customs/insurer integration, underwriting, certificate issuance, customs filing, or continental Engine coverage. Institutional adoption is `NO_EXTERNAL_EVIDENCE`.

## 7. Current mirrored and target corpus scope

The released Engine geography remains only `CMR`, `CIV`, `GHA`, `NGA`, and `SEN`. Its directed allowlist is `GHA>NGA`, `NGA>GHA`, `CMR>NGA`, `NGA>CMR`, `CIV>NGA`, `SEN>NGA`, `GHA>CIV`, `CIV>SEN`, and `GHA>CMR`. Allowlist, golden test, active profile, mirrored corpus, real transaction, and production support are distinct claims.

The embedded local tariff mirror describes five countries and 20 directed permutations with raw responses, staged headers/lines/rates, cross-references, metadata, and one source-registry row. It is a partial legacy mirror, not release evidence.

The nine-country corpus-development target (`BFA`, `CMR`, `CIV`, `COD`, `GHA`, `KEN`, `NGA`, `RWA`, `SEN`) and 72 permutations are `FUTURE_CANDIDATE`. Great Lakes routes, ports, border posts, OSBPs, ICDs, PAPSS, NTBs, and Nigerian/DRC subnational nodes are also targets. None changes the release manifest.

The embedded legal baseline—Appendix IV `COM-12`, effective `2023-12-12`, `HS2017`—is an assumption pending manifest reconciliation. Mirrored does not mean parsed, promoted, or executable.

## 8. Protected data invariants

| ID | Invariant | Enforced by | Gate evidence |
|---|---|---|---|
| `DAT-ARC-I01` | Same release, typed input, Engine version, configuration, and assessment date yield the same result | immutable release IDs; canonical serialization; configuration fingerprint | golden/replay tests and hashes |
| `DAT-DEC-I01` | Decision and required provenance freeze in one transaction | non-null snapshot references; deferred constraints; one transaction | rollback-on-freeze-failure integration test |
| `DAT-DEC-I02` | History is append-preserving | no update/delete application privilege on decisions; successor links | immutability and reassessment tests |
| `DAT-DQ-I01` | Missing, contradictory, stale, unsupported, or unverifiable truth fails closed | typed blocker states; promotion gates | negative cases |
| `DAT-AUT-I01` | Authority classes never collapse | field assertion envelope; constraints | mixed-authority tests |
| `DAT-COR-I01` | Policy and analytics do not rewrite law | separate schemas and write roles | privilege and lineage tests |
| `DAT-LIN-I01` | Frozen replay uses snapshots; legacy stays labeled | replay mode constraint | frozen/legacy tests |
| `DAT-SEC-I01` | Identifier possession is not authorization | tenant/object/purpose checks | IDOR/isolation tests |
| `DAT-AI-I01` | AI cannot write authoritative or Engine-owned data | candidate store and denied DB role | permission and promotion tests |
| `DAT-HS-I01` | Released cumulation requires every material geography | manifest-valid scope join | unsupported-cumulation test |

All invariant failures emit a request/correlation-linked structured event, bounded metric, operator alert where material, and fail-closed release gate.

## 9. Data architecture thesis

Proviso uses one canonical, region-neutral model with governed extensions. PostgreSQL is the initial operational system of record; immutable object storage holds source artifacts and release bundles; a PostgreSQL transactional outbox decouples durable events. PostgreSQL search remains default. A dedicated warehouse, search engine, graph database, or event broker requires measured need and an ADR.

Truth domains remain separate: source truth, normalized corpus, released executable truth, reusable profile truth, transaction truth, institutional policy/decision truth, advisory output, operational telemetry, and derived analytics. References connect domains; copying authority does not.

## 10. Logical data domains

| Domain | Owner | Write authority | Canonical products |
|---|---|---|---|
| Corpus/source | Corpus Steward | ingestion and dual-control promotion roles | Source Registry, Corpus Release |
| Engine | Engineering + Corpus | deterministic service | Assessment, Decision Snapshot |
| Reusable profiles | tenant owner | authorized participants/reviewers | Party, Product-Origin |
| Trade transaction | tenant owner | authorized collaborators | Trade Record, Transaction, Evidence Manifest |
| Institution | named institution | institution principal | Workflow, Intake, Decision, Outcome |
| Consent/access | Privacy + tenant owner | grantor/security service | Consent Grant, Access Grant |
| Integration/events | Integration owner | outbox publisher/adapters | Event, Delivery, DLQ |
| Audit | Security/Compliance | append-only audited services | Audit Entry |
| Analytics | Data owner | governed transformations | Metric Facts, Aggregates |

## 11. Authority and provenance

Every material assertion uses `FieldAssertion`: `assertion_id`, `subject_type`, `subject_id`, `field_path`, typed `value`, `authority_class`, `authority_owner_id`, `source_record_id`, `source_version_id`, `issuer_id`, `verification_method`, `verifier_id`, `valid_period`, `recorded_period`, `captured_at`, `verified_at`, `supersedes_assertion_id`, `revoked_at`, `tenant_id`, `visibility`, `purpose_codes`, `consent_grant_id`, and `provenance_snapshot_id`. Mixed-authority records therefore carry field-level, not merely record-level, authority.

Allowed authority classes are exactly `AUTHORITATIVE_SOURCE`, `ENGINE_DETERMINATION`, `INSTITUTION_VERIFIED`, `USER_DECLARED`, `INSTITUTION_POLICY`, `INSTITUTION_DECISION`, `HUMAN_REVIEW`, and `ADVISORY`. A change of authority creates a new assertion; it never edits the old assertion.

Source roles are Tier 1 binding, Tier 2 official operational, Tier 3 official implementation/infrastructure, and Tier 4 analytical/research. Tier 3/4 cannot determine legal eligibility. Conflicts preserve both assertions, apply approved precedence, and open a review blocker when material.

## 12. Temporal model

All tables distinguish valid time (`valid_from`, `valid_to`) from system/recorded time (`recorded_at`, `superseded_at`). Events additionally carry `occurred_at` and `ingested_at`; corpus carries publication, effective, capture, and retrieval dates; verification carries `verified_at`; Engine input carries date-only `assessment_date`.

Intervals are half-open `[from,to)`; `to = NULL` means open-ended. Exclusion constraints prevent overlapping active versions for the same natural scope. Late data is inserted with its true valid period and current recorded time, triggers impact analysis, and never mutates frozen outputs. Corrections create successors. Year-only compatibility maps through a versioned policy, emits a warning, and may not alter frozen history.

## 13. Identifier strategy

Internal IDs are opaque UUIDv7 or database-neutral equivalent; externally exposed IDs use opaque stable strings. IDs convey identity, never authorization. Every aggregate has `schema_version`, `tenant_id`, `owner_id`, and immutable creation metadata. Natural keys are separately constrained: ISO codes, HS version+code+valid period, source fingerprint, release version, event idempotency scope, and institution case reference. Old AfCFTA/AIS names remain aliases in migration metadata; historical IDs are not rewritten.

## 14. Canonical data products

Each product has an owner, versioned schema, authority model, lifecycle, quality SLO, lineage, access/retention policy, compatibility policy, runbook, and release evidence. The catalogue is Appendix C. Core products are Source Registry, Corpus Ingestion, HS Reference, RoO Rule Set, Tariff Schedule, Corpus Release, Party Profile, Product-Origin Profile, Trade Record, Transaction Instance, Evidence Manifest, Decision Record, Workflow Definition, Consent Grant, Institutional Submission/Outcome, Event Stream, Audit Ledger, and Analytics Mart.

## 15. Trade Record model

`TradeRecord` is the aggregate root. `TradeRecordVersion` is append-only and links intent/opportunity, parties, reusable profile versions, corridor, transaction, evidence manifest, decision records, workflows, submissions, outcomes, remediation, and lifecycle events. State is `draft`, `active`, `institution_ready`, `in_execution`, `completed`, `cancelled`, or `superseded`. A transition requires actor, expected version, typed evidence, idempotency key, event, and audit entry.

Current `case_id` maps through `LegacyObjectMap` to a Trade Record without changing the case. Each `evaluation_id` maps to an immutable Decision Record. Frozen inputs/outputs and replay mode are referenced; `legacy_live_fallback` remains visibly restricted from public decision sharing and new referral workflows.

## 16. Party model

`PartyProfile` stores attributed, purpose-limited organization/person references and roles; `PartyProfileVersion` holds assertions, identifiers, contacts only when approved, validity, verification, privacy class, and supersession. Roles do not grant access. Identity/KYC data is blocked by `DAT-DCS-008`; references to an approved identity service are preferred over copying documents.

States are `draft`, `declared`, `review`, `validated`, `rejected`, `expired`, `revoked`, and `superseded`. Cross-tenant reuse requires explicit recipient, fields, purpose, expiry, and consent.

## 17. Product-Origin model

`ProductOriginProfileVersion` binds tenant product, confirmed HS version/HS6, description, facility, process, BOM line assertions, supplier/origin assertions, candidate pathway, evidence links, valid period, invalidation conditions, and review state. BOM and process are commercially sensitive. A version used in an assessment is referenced by ID and snapshotted as typed input; profile correction triggers reassessment analysis but cannot rewrite a decision.

## 18. Evidence model

The current approved model stores declared document-type inventory and workflow requirements, not files. `EvidenceItem` records type, issuer/holder, related facts, authority, dates, declaration/verification state, contradictions, acceptance scope, revocation, and provenance. `EvidenceManifestVersion` records named workflow/version, required and supplied item references, gaps, and readiness; evidence completeness is never legal eligibility.

Raw file upload, object storage, OCR, malware scanning, extraction, and verification are `DECISION_REQUIRED` and prohibited until `DAT-DCS-002` is approved and implemented.

## 19. Source Registry

`SourceFamily` groups a legal or operational publication. `SourceVersion` is immutable and requires title, issuing body, jurisdiction, source type, authority tier, retrieval/publication/effective dates where known, version label, SHA-256 or stronger checksum, acquisition reference, scope, HS version, language, content type, decision role, review/promotion status, reviewer, licence/use restriction, and supersession. `SourceArtifact` records immutable object key, byte size, media type, fingerprint, capture tool, and custody.

Unknown required metadata blocks deterministic/public promotion. URI contents are never runtime truth. Source conflict and supersession are first-class records.

## 20. Corpus processing and promotion

Responsibilities remain separated conceptually as raw corpus artifacts, scripts, staged derivatives, and runtime releases. A conforming repository may retain `docs/corpus/{01_primary_law,...,07_phase_2_protocols}` or adopt equivalent paths documented in a manifest; scripts never live among source artifacts.

The append-only `IngestionRun` captures timestamp, source, script/method/version, runner, status, scope, source version, raw/derived locations, checksums, HS version, counts, quality checks, failures, limitations, overrides, reconciliation, and follow-up. Corrections supersede; they do not edit history.

Promotion order is source registration → HS6 → tariffs → Appendix IV extraction → classification → HS normalization → decomposition → pathways → inheritance → referential insertion → validation → review export → status → evidence mapping → promotion. Promotion requires immutable raw capture, schema/provenance/semantic/expression validation, human review where required, golden tests, reconciliation, signed release manifest, activation record, and limitations. Startup promotion is prohibited.

## 21. HS architecture

`HS2017` is the current canonical Engine version and HS6 the decision key. `HSCodeVersion` stores six digits without punctuation, display code, chapter, heading, subheading, description, section, valid period, and source. Source HS8/HS10 values remain separate and record their mapping transformation; no silent truncation is allowed. Concordances are directional, versioned, sourced, effective-dated, may be one-to-many, and never auto-confirm a classification. Suggestions remain candidate until explicit confirmation.

## 22. Rules-of-origin architecture

`ProductSpecificRule` owns applicability scope, verbatim text, normalized text, source/version/location, valid period, status, review state, and release. `RuleComponent` uses `WO`, `VA`, `VNM`, `CTH`, `CTSH`, `CC`, `PROCESS`, `ALT_RULE`, `EXCEPTION`, or `NOTE`, with `and`, `or`, `not`, or `standalone`. `EligibilityPathway` is a separate prioritized alternative and references a typed expression tree. `RuleApplicability` resolves chapter→heading→subheading→stored national line with deterministic specificity; a broader rule cannot silently override a narrower one.

Raw text is preserved. Ambiguity receives an extraction quality state and human review; parser confidence is never legal confidence.

## 23. Expression grammar

Machine execution uses versioned typed JSON; bounded normalized text is display/audit only. The registry key is `(grammar_version, operation)`. Baseline combinators are `all(children[])` and `any(children[])`. Baseline leaves are `formula_lte`, `formula_gte`, `fact_eq`, `fact_ne`, and `every_non_originating_input`; nested tests are `heading_ne_output`, `subheading_ne_output`, and candidate `chapter_ne_output`.

`vnom_percent = non_originating / ex_works * 100`; `va_percent = (ex_works - non_originating) / ex_works * 100`. Inputs use one declared currency, fixed precision decimal, no binary float, and `ex_works > 0`. Intermediate precision is at least 12 significant decimal digits; comparison rounds only as the released rule explicitly declares. Missing/mismatched currency, zero denominator, overflow, unknown fact, or unknown operation returns a typed blocker, never zero/false/empty.

Maximum tree depth, node count, string length, and fact allowlist are versioned configuration in the grammar manifest. `eval`, `exec`, arbitrary formula text, functions, attributes, and imports are prohibited. Parser, schema, database, API, and evaluator must consume the same generated registry and pass contract vectors.

`fact_ne` and `chapter_ne_output` are `DECISION_REQUIRED` until runtime schema/evaluator tests establish support. Existing expressions using an unsupported operation remain quarantined; migration inventories them, blocks promotion/execution, and either migrates through an approved semantic equivalence or retains the old evaluator version. No silent rewrite is permitted. Alternative legal pathways remain separate rows unless an approved Engine migration says otherwise.

## 24. Tariff architecture

`TariffScheduleVersion` records importer, exporter scope/direction, HS version, source, publication/effective period, category, phase-in method, status, and release. `TariffLine` preserves source HS detail, normalized HS6 reference, `ex` scope, bilingual label, base duty expression, source locations, and review. `TariffRatePeriod` uses fixed-precision amount/rate, currency/unit where relevant, duty kind, target rate, and half-open validity.

Ad valorem, specific, compound, mixed, duty-free, excluded/sensitive, missing, and provisional values are typed. Non-ad-valorem duties are never forced into percentages. Validation rejects invalid/orphan HS, unapproved bounds, overlaps, contradictory official rates, missing direction, missing authority, and unresolved merged/ranged rows.

## 25. Route and node architecture

`Route`, `RouteVersion`, `RouteLeg`, and `TradeNode` represent advisory geography: countries, subnational markets, ports, border posts, OSBPs, ICDs, and payment/NTB overlays. They are date-aware, sourced, tiered, and separate from legal corpus. A route never expands assessment scope. Current route graphs and target nodes are `FUTURE_CANDIDATE`; missing routes return explicit absence, not invented intelligence.

## 26. Storage architecture

PostgreSQL stores operational domain data, normalized/promoted corpus, manifests, profiles, records, decisions, consent, workflows, submissions, outcomes, audit indexes, and outbox. Immutable object storage stores raw/extraction artifacts, release bundles, and exports. Evidence files are excluded pending decision. Backups are encrypted, access-controlled, retention-aware, restored into isolated environments, and tested.

Search begins with PostgreSQL full-text/trigram indexes over approved non-sensitive fields. Analytical replicas or a warehouse require workload isolation evidence. Graph and streaming platforms are future candidates, not dependencies.

## 27. Database design

Schemas are separated by responsibility: `corpus`, `engine`, `platform`, `institution`, `security`, `integration`, `audit`, and `analytics`. Foreign keys never cross tenants without an authorized sharing object. Core tables include `tenant_id`; global reference tables are explicitly classified. Unique/exclusion/check constraints enforce versions, temporal overlap, enums, natural keys, source fingerprints, state transitions, and outbox idempotency where feasible.

Application roles are least privilege: ingest cannot promote; promoter cannot alter raw artifacts; Engine reads only promoted releases and atomically writes snapshots; AI writes only candidates; analytics reads governed views; adapters cannot read unrelated tenant fields. Row-level security is an additional defense only after `DAT-DCS-006`; service-layer authorization remains mandatory.

## 28. Event architecture

The canonical envelope is:

```json
{
  "event_id": "opaque",
  "event_type": "trade_record.version_created",
  "schema_version": "1.0",
  "producer": "platform",
  "tenant_id": "opaque",
  "actor": {"type": "service", "id": "opaque"},
  "subject": {"type": "trade_record", "id": "opaque", "sequence": 4},
  "occurred_at": "UTC timestamp",
  "ingested_at": "UTC timestamp",
  "correlation_id": "opaque",
  "causation_id": "opaque",
  "idempotency_key": "bounded",
  "authority_class": "USER_DECLARED",
  "privacy_class": "COMMERCIAL_CONFIDENTIAL",
  "purpose_code": "workflow_preparation",
  "payload": {}
}
```

The transaction that changes an aggregate inserts its outbox row and aggregate sequence. Delivery is at least once; consumers deduplicate `(consumer,event_id)` and enforce per-subject sequence where ordering matters. Payloads are bounded and contain references rather than files or free text. Retry is exponential with jitter and cap; exhaustion moves to an access-controlled DLQ. Replay is authorized, audited, range-bounded, idempotent, and suppresses non-replayable external side effects.

## 29. Institutional workflow framework

`WorkflowDefinitionVersion` is institution-owned configuration, never Engine law. It specifies institution, jurisdiction, workflow type, accepted fields/schemas, purpose, required evidence, policy assertions, validation rules, states, handoff/response contracts, SLOs, support, effective period, and exit/export/deletion. Configurations are canonical plus namespaced governed extensions; no regional/institution schema fork.

Workflow states, actors, entry evidence, idempotency, failure paths, and compensations follow the Platform PRD. Adoption remains `NO_EXTERNAL_EVIDENCE` until the canonical evidence taxonomy is met.

## 30. Institutional intake

`SubmissionVersion` is authorized against an active consent snapshot and workflow version, stores a payload fingerprint, not mutable source data, and moves `draft→authorized→sent→acknowledged|delivery_failed|withdrawn|superseded`. Institution intake moves `received→validating→accepted|rejected|more_information→closed`. Acceptance requires returned institution case ID, timestamp, validation/status, requests/decision, and correlation without mandatory baseline re-entry. PDF/manual export is a handoff artifact, not integration.

## 31. Consent and sharing

`ConsentGrantVersion` names grantor, tenant, data subjects/objects and field paths, recipient, purpose, workflow, legal basis where applicable, valid period, delegation, withdrawal method, and downstream obligations. State is `proposed→granted→active→revoked|expired|superseded`. Every read, write, export, cache, event, and analytical use checks tenant, object, field, recipient, and purpose. Revocation blocks future use and emits propagation tasks; it does not rewrite lawful historical decisions. Treatment of derived aggregates is decision-gated.

## 32. Security

Default deny applies to tenants, objects, fields, purposes, exports, events, search, cache, and support. Human principals use approved identity, MFA where required, short sessions, CSRF/fixation defenses, and access review; machines use rotated scoped identities. Secrets never reach browsers or logs. Encryption applies in transit and at rest; field encryption is decision-gated by threat model and query needs. Break-glass is approved, purpose/time bounded, logged, notified, reviewed, and auto-revoked. Audit captures actor, tenant, purpose, decision, policy version, request/correlation, affected object, and result without sensitive payloads.

## 33. Privacy, classification, and retention

Classes are `PUBLIC`, `INTERNAL`, `COMMERCIAL_CONFIDENTIAL`, `PERSONAL`, `SENSITIVE_COMMERCIAL`, and `RESTRICTED_REGULATORY`. Each data class requires owner, purpose, authority, minimization, access, sharing, residency/transfer, retention trigger/period, deletion/correction/export, legal hold, backup handling, and audit before production use.

No fixed retention duration is invented here. `DAT-DCS-003` blocks production personal data until counsel approves the jurisdiction schedule and immutable-audit exception. Deletion uses tombstone/crypto-erasure or physical deletion according to the approved class; frozen legal artifacts retain only what the approved basis permits. Backups expire by policy and do not resurrect deleted operational access. Production data is prohibited in lower environments unless irreversibly de-identified under an approved process.

## 34. Data quality

Quality is product-specific across completeness, validity, consistency, uniqueness, timeliness, provenance, effective dating, reconciliation, authority, and referential integrity. Each `DataQualityRuleVersion` identifies scope, severity, blocking stage, owner, query/validator version, threshold, exception, metric, and remediation. No universal score exists.

Failure actions are `BLOCK_ACQUISITION`, `BLOCK_NORMALIZATION`, `BLOCK_PROMOTION`, `BLOCK_EXECUTION`, `BLOCK_SHARING`, `REVIEW_REQUIRED`, or `ADVISORY`. Promoted truth requires 100% mandatory schema/provenance validity, zero unresolved material conflicts, valid expressions, references, reconciliation, and signed review.

## 35. Lineage and replay

```text
source artifact → source version → normalized corpus record → promoted release
→ typed Engine input → Engine version + assessment_date → output snapshot
→ Trade Record decision → institutional submission → response/outcome
```

`LineageEdge` records upstream/downstream type+ID+version, transformation ID/version, field mapping, authority effect, run ID, timestamp, and checksum. Assertion, promotion, decision, event, handoff, and metric lineage is queryable in both directions. Frozen replay verifies snapshot hashes and uses no live corpus. Legacy fallback is explicit and restricted. Analytical replay is side-effect free; external submissions require a new authorized command, never event replay.

## 36. Transformations

Every transformation contract states ID, owner, input/output schemas, authority effect, semantic meaning, version, deterministic flag, null/error behavior, reconciliation, lineage, tests, deployment, and rollback. Transformations cannot elevate authority. AI transformations produce candidates. Breaking semantic changes create a new transformation version and impact/reassessment analysis.

## 37. Pipelines

The pipeline catalogue is Appendix K. Required families cover source registration, legal ingestion, HS loading, tariff ingestion, Appendix IV extraction, classification, HS normalization, decomposition, pathways, inheritance, status, evidence mapping, promotion, supersession, reassessment, Trade Record events, outcomes, analytics, release manifests, and backup/restore verification. Every pipeline defines trigger/schedule, owner, dependencies, checkpoint, idempotency, retry/backoff, dead-letter/quarantine, partial-failure boundary, alert, reconciliation, backfill, rollback, and tests.

## 38. Analytics

Operational, tenant-private institutional, corridor, policy, and public aggregate analytics are separate products and access paths. Every metric version defines ID, owner, numerator, denominator, population, grain, exclusions, missing/late data, correction, suppression, source lineage, and limitation. Tenant metrics never leak across tenants. Public aggregates require a decided suppression threshold and re-identification review. Synthetic/golden/sparse data is labeled and never represented as market evidence. Analytics writes cannot reach corpus, decisions, or authority assertions.

## 39. AI-data boundary

AI may triage sources, propose extraction/classification/mappings, ask clarification, translate candidates, and explain approved outputs. AI records provider/model/prompt version, processing geography, retention/training/subprocessors, input/output classification, timeout/retry/breaker, review state, and lineage. Output remains `candidate`, `unverified`, `review_required`, or `advisory`.

Database grants prohibit AI from promoted corpus, tariffs, institution decisions, verified evidence, frozen snapshots, and Engine-owned writes. Provider use with sensitive data is blocked pending contract and privacy approval. Deterministic operation remains available when AI fails.

## 40. Interoperability

Canonical models map through versioned adapters to relevant WCO Data Model, UN/CEFACT, ICC DSI, ISO 3166, ISO 4217, standard units/dates, HS editions, legal entity identifiers, single-window/customs/finance schemas, and transferable-record frameworks. Each mapping records standard/version, direction, lossiness, authority effect, conformance evidence, licence, and owner. Mapping does not imply certification. `DAT-DCS-009` decides which standards and licences are approved.

## 41. Migration architecture

Migration is expand-and-contract: add structures; deploy compatible readers/writers; backfill lawfully; reconcile; move consumers; stop legacy writes; remove only after the compatibility window. Ordered increments are source registry, release manifests, authority assertions, assessment-date normalization, case mapping, frozen/legacy evaluation mapping, Party, Product-Origin, Trade Record versions, consent/tenancy, workflows, outbox, handoff/outcome, analytics, aliases/deprecation, insecure browser-audit retirement, and old-name archival.

Every migration records method, actor, timestamp, source, affected rows, failures, checksums, reconciliation, rollback, and current-candidate evidence. Frozen snapshots and historical decisions are never rewritten. Incompatible expressions remain bound to their evaluator/release or quarantined.

## 42. Operations

Environments are isolated with separate identities, keys, databases, buckets, manifests, and provider configurations. Migrations and corpus promotion are explicit operator actions. Release activation is atomic and rollback selects a prior signed release; it does not edit artifacts. Backups meet inherited RPO ≤24h and restore RTO ≤4h only after an isolated restore exercise. Application rollback target remains 30 minutes. Runbooks cover ingestion, review/promotion, source conflict/supersession, freeze failure, legacy replay, migration/backfill, outbox/DLQ/replay, consent revocation, tenant incident, integration failure, retention/deletion/legal hold, backup/restore, and release rollback.

## 43. Testing

Required layers are schema/constraint, migration, unit, contract, integration with PostgreSQL, golden, security/privacy, event/DLQ, replay, analytical reconciliation, restore/rollback, performance, and load. Failure behavior is mandatory. Tests cover invalid source, ambiguous parser row, expression mismatch, bad tariff period, temporal overlap, source conflict, missing snapshot, legacy label, immutable history, authority confusion, tenant/consent denial, idempotency conflict, duplicate/lost/out-of-order events, outcome reconciliation, deletion/hold, restore consistency, and AI write denial.

Inherited 10c/100c thresholds and coverage floors cannot be lowered. Synthetic fixtures are labeled. Only candidate-commit evidence passes a release gate.

## 44. Observability

Structured logs include bounded request/correlation/run IDs, component, action, status, failure code, tenant class, and latency; they exclude raw sensitive text, legal bodies, credentials, and arbitrary high-cardinality IDs. Metrics cover source freshness/conflicts, ingestion/promotion failures, parser quarantine, expression incompatibility, tariff overlap, freeze failure, legacy fallback, lineage gaps, reassessment backlog, tenant/consent denial, outbox lag, duplicates, DLQ, integration errors, deletion backlog, restore verification, AI degradation, and storage/capacity pressure. Every alert links a runbook and owner.

## 45. Ownership and approval

Corpus/Legal own source authority and promotion; Engineering owns Engine, schemas, migrations, evaluator, and replay; Product owns Trade Record semantics; Security owns identity/access/audit; Privacy/Legal own purpose, consent, retention, residency, and rights; named institutions own policies/decisions; Data owns transformations/metrics; Operations owns release/recovery; integration owners own adapters. Separation of duties requires a different reviewer for deterministic promotion and privileged access changes.

## 46. Implementation phases

| Phase | Scope | Exit evidence |
|---|---|---|
| A — Corpus stabilization | source registry, artifacts, checksums, HS/rule/tariff dates, promotion, manifests, lineage, golden cases | signed release and reconciliation |
| B — Trade Record foundation | IDs, authority, profiles, record versions, decisions, additive mapping, audit | migration and immutability evidence |
| C — Events/integrations | outbox, envelope, idempotency, retry, DLQ, observability | duplicate/replay/failure tests |
| D — Institutional intake | workflows, policies, schemas, field acceptance, case/status return | named conformance evidence and consent |
| E — Analytics | progression/evidence/corridor/reuse and privacy aggregates | metric contracts and reconciliation |
| F — Predictive systems | advisory only after governed outcome sufficiency | separately approved PRD/ADR and bias/privacy evidence |

No later phase weakens an earlier truth gate.

## 47. Metrics

Core data metrics are: promoted source freshness by family; mandatory metadata/provenance completeness; unresolved material conflicts; parser quarantine and false-promotion rate; expression compatibility; tariff overlap; snapshot-freeze success (target 100%); replay labeling (100%); lineage completeness (100% for material outputs); unsupported combinations shown as supported (zero); tenant exposure (zero); consent violations (zero); outbox loss (zero after reconciliation); duplicate side-effect rate (zero); restore/RPO/RTO evidence; and metric-version drift. Product metrics use Appendix M contracts and never substitute for correctness.

## 48. Risks

Appendix U records stale/poisoned sources, ambiguity, invalid expressions, parser/evaluator divergence, wrong tariff periods, scope overclaim, provenance/lineage loss, mutable history, temporal overlap, bad concordance, authority confusion, policy-as-law, event duplicate/loss/order, tenant/consent/private leakage, re-identification, metric drift, sparse overclaim, AI leakage, migration/backfill/restore failure, retention conflict, and corpus capacity failure. Catastrophic risks block release until prevention, detection, response, remedy, and evidence exist.

## 49. Decisions

Appendix R is normative. Safe defaults are centralized operational PostgreSQL with tenant isolation, manifest-only evidence, no graph/warehouse/broker, no production sensitive data, no public aggregates, no new identity/KYC fields, and no disputed expression operation. A default is reversible and fail-closed; it is not a decided production architecture.

## 50. Data debt

Technical and data debt may be accepted explicitly, but it may never enter the system anonymously. Appendix P is the ledger. Debt cannot accept false-positive law, cross-tenant exposure, lost provenance, rewritten history, silent authority change, fabricated attribution, uncontrolled AI writes, or unverifiable institution decisions.

## 51. Acceptance criteria

This specification is accepted for implementation planning when approvers confirm: no orphan requirements; current/target/decision claims are separate; all protected invariants map to controls/tests/observability/gates; entity, temporal, authority, expression, event, security/privacy, migration, pipeline, and traceability contracts are internally coherent; all blockers have owners and release effects; and no scope/adoption claim exceeds evidence.

## 52. Definition of done

A data requirement is done only when its approved schema, migration, code/pipeline, narrow failure tests, docs/runbook/manifest, security/privacy/corpus review, rollout/rollback, reconciliation, current-candidate evidence, and owner approval exist. The human release owner closes gates. This document alone completes none of them.

# 53. Appendices and traceability

## Appendix A — Normative requirement catalogue

Common test levels: `S` schema/constraint, `U` unit, `C` contract, `I` integration, `G` golden, `SEC` security/privacy, `O` operational, `L` load. Observability means structured event + bounded metric + owner/runbook for blocking failures.

| ID | Parent | Statement; rationale | Status / phase / owner | Product; dependencies | Acceptance; failure | Impact; observability; tests |
|---|---|---|---|---|---|---|
| `DAT-ARC-001` | `P-001`,`REQ-DOM-001` | MUST use one versioned canonical model with governed extensions; prevents forks | `APPROVED_TARGET` / `PRIVATE_PILOT` / Architecture | all; approved schemas | canonical IDs/versions and no overriding extension; block incompatible write | security medium/privacy medium; drift metric; S,C,I |
| `DAT-SRC-001` | Engine §9, `I-001` | Deterministic truth MUST be mirrored, fingerprinted, reviewed, promoted, and released; live sites are discovery only | `APPROVED_TARGET` / `CURRENT_ENGINE` / Corpus | Source Registry; licences/review | complete metadata, checksum, signed manifest; block promotion/execution | low/high; freshness/conflict; S,I,G,O |
| `DAT-SRC-002` | embedded ingestion baseline | Ingestion history MUST be append-only and reconcilable | `APPROVED_TARGET` / `CURRENT_ENGINE` / Data Engineering | Ingestion Log; object store | immutable run/correction record and counts; quarantine failed run | low/medium; run failures; S,I,O |
| `DAT-HS-001` | Engine §5.2 | HS6 MUST be canonical, versioned, six digits, date-aware; finer detail preserved | `APPROVED_TARGET` / `CURRENT_ENGINE` / Corpus | HS Reference; source/version | valid codes/concordance and explicit confirmation; block invalid classification | low/low; orphan metric; S,C,G |
| `DAT-RUL-001` | Engine §§5.2,9 | RoO rules/pathways MUST preserve legal text, applicability, source, dates, review, typed expression, priority | `APPROVED_TARGET` / `CURRENT_ENGINE` / Corpus+Engineering | Rule Set; grammar | specificity deterministic and golden cases pass; block ambiguity | low/low; review queue; S,C,I,G |
| `DAT-RUL-002` | embedded grammar §18 | One registry MUST govern parser/schema/DB/API/evaluator; unknown/disputed ops fail closed | `DECISION_REQUIRED` / `BLOCKED_PENDING_DECISION` / Engineering | Expression Registry; runtime inventory | compatibility matrix and migration approved; quarantine otherwise | low/low; incompatible-op metric; S,C,I,G |
| `DAT-TAR-001` | Engine §§7–9 | Tariffs MUST be directional, typed, fixed precision, effective-dated, sourced, non-overlapping | `APPROVED_TARGET` / `CURRENT_ENGINE` / Corpus | Tariff product; HS/source | all duty kinds preserved and overlap tests pass; block unresolved rate | low/low; conflict metric; S,C,I,G |
| `DAT-COR-001` | `REQ-PLAT-001`, Engine §14 | Mirror, allowlist, profile, golden, release, and institution support MUST remain distinct | `APPROVED_TARGET` / `CURRENT_ENGINE` / Product+Corpus | Coverage Manifest | claim resolves to manifest evidence; suppress unsupported claim | low/low; claim mismatch alert; C,I,O |
| `DAT-PTY-001` | `REQ-DOM-001`,`REQ-SEC-002` | Party facts MUST be versioned, attributed, purpose-limited, tenant-authorized | `APPROVED_TARGET` / `PRIVATE_PILOT` / Product+Privacy | Party Profile; identity decision | lifecycle/auth/consent tests; deny access/write | high/high; denial/audit; S,I,SEC |
| `DAT-POR-001` | `REQ-DOM-001` | Product-origin truth MUST be reusable, versioned, attributed, and snapshotted when assessed | `APPROVED_TARGET` / `PRIVATE_PILOT` / Product | Product-Origin; Party/HS | correction triggers new version/impact; block unsupported reuse | high/high; reassessment backlog; S,I,SEC |
| `DAT-TRD-001` | `REQ-PLAT-001`,`REQ-STATE-001` | Trade Record MUST be append-preserving with authorized versioned transitions | `APPROVED_TARGET` / `PRIVATE_PILOT` / Product | Trade Record; tenancy | optimistic/idempotent transitions and history; reject overwrite/conflict | high/high; transition failures; S,C,I,SEC |
| `DAT-TXN-001` | `REQ-DOM-001` | Transaction-specific truth MUST remain separate from reusable profiles | `APPROVED_TARGET` / `PRIVATE_PILOT` / Product | Transaction; Trade Record | explicit references/snapshots; reject semantic copy | medium/high; lineage gaps; S,I |
| `DAT-EVD-001` | Engine §§8,10 | Evidence inventory/readiness MUST remain separate from eligibility/verification | `APPROVED_TARGET` / `CURRENT_ENGINE` / Product | Evidence Manifest; workflows | named requirement/version and typed states; fail incomplete | medium/high; missing/expired metrics; S,C,I |
| `DAT-DEC-001` | `I-002`, Engine §§7.4–7.5 | New decisions MUST atomically freeze input/output and required provenance | `APPROVED_TARGET` / `CURRENT_ENGINE` / Engineering | Decision; source/release | rollback on any missing snapshot; no persisted decision | high/high; freeze alert; S,I,G,O |
| `DAT-DEC-002` | `I-003` | Legal outcomes, basis, readiness, and replay modes MUST retain exact semantics | `APPROVED_TARGET` / `CURRENT_ENGINE` / Engineering | Decision schema | enum/alias/legacy vectors pass; fail closed | medium/low; semantic-contract metric; C,I,G |
| `DAT-AUT-001` | `REQ-AUTH-001` | Every material field MUST carry primary authority and provenance | `APPROVED_TARGET` / `PRIVATE_PILOT` / Architecture | Field Assertion; all domains | mixed-authority tests and no elevation; block promotion/share | high/high; missing-authority metric; S,C,I,SEC |
| `DAT-CNS-001` | `REQ-SEC-002`,`REQ-PRIV-001` | Sharing MUST enforce tenant/object/field/recipient/purpose/time consent | `DECISION_REQUIRED` / `BLOCKED_PENDING_DECISION` / Privacy+Security | Consent; identity/privacy decisions | policy and revocation propagation tests; deny by default | critical/critical; denial/violation alert; S,I,SEC |
| `DAT-WF-001` | `REQ-WF-001` | Institution policy MUST be versioned configuration outside Engine law | `APPROVED_TARGET` / `INSTITUTIONAL_PRODUCTION` / Workflow Owner | Workflow; named institution | conformance and authority tests; block handoff | high/high; config drift; C,I,SEC |
| `DAT-INT-001` | `REQ-WF-001`,`REQ-API-001` | Intake MUST be idempotent, consented, correlated, and return institution-owned status | `APPROVED_TARGET` / `INSTITUTIONAL_PRODUCTION` / Integration | Submission/Outcome; partner | case ID/status reconciliation; retry or DLQ, no false acceptance | high/high; SLO/DLQ; C,I,SEC,O |
| `DAT-EVT-001` | `REQ-EVT-001` | State change and outbox insert MUST be atomic; delivery at least once and consumers idempotent | `APPROVED_TARGET` / `PRIVATE_PILOT` / Engineering | Event Stream; DB | duplicate/order/loss/replay tests; retry/DLQ | high/high; lag/DLQ; S,C,I,O,L |
| `DAT-AUD-001` | `REQ-SEC-002` | Privileged/material actions MUST create append-only privacy-minimized audit | `APPROVED_TARGET` / `PRIVATE_PILOT` / Security | Audit Ledger; retention decision | completeness/tamper/access tests; block action if required audit fails | critical/high; audit-write alert; S,I,SEC,O |
| `DAT-SEC-001` | `REQ-SEC-001/002` | All access MUST enforce principal, tenant, object, field, purpose; IDs are not authorization | `APPROVED_TARGET` / `PUBLIC_BETA` / Security | all operational products; identity | cross-tenant/IDOR/export/cache/event tests; deny | critical/critical; denial/incidents; SEC,I |
| `DAT-PRV-001` | `REQ-PRIV-001` | Every production class MUST have approved purpose, minimization, retention, rights, transfer, backup policy | `DECISION_REQUIRED` / `BLOCKED_PENDING_DECISION` / Privacy+Legal | all personal/commercial data | policy-notice-control match; prohibit production data | high/critical; deletion/transfer metrics; SEC,O |
| `DAT-DQ-001` | `I-001`, Engine §9 | Product-specific versioned DQ rules MUST gate appropriate lifecycle stages | `APPROVED_TARGET` / `CURRENT_ENGINE` / Data Owner | all; rule registry | 100% mandatory promoted checks; quarantine/block | low/medium; quality dashboard; S,I,G,O |
| `DAT-LIN-001` | `I-002/003` | Every material output MUST trace source→release→input→Engine→decision→handoff→outcome | `APPROVED_TARGET` / `PRIVATE_PILOT` / Data Architecture | Lineage; all versions | bidirectional complete lineage; block promotion/share if material gap | medium/high; lineage completeness; S,I,O |
| `DAT-ANA-001` | `REQ-NFR-001`,`I-001` | Metrics MUST be versioned, tenant-safe, reconciled, limited, and unable to mutate law | `APPROVED_TARGET` / `INSTITUTIONAL_PRODUCTION` / Data | Analytics; privacy decisions | metric contracts/reconciliation/suppression; withhold output | high/high; drift/re-id alert; C,I,SEC |
| `DAT-AI-001` | `REQ-AI-001` | AI output MUST remain candidate/advisory and cannot write authoritative stores | `APPROVED_TARGET` / `PUBLIC_BETA` / AI+Security | AI Candidate; provider approval | DB privilege and unsafe-inference tests; deterministic fallback | high/high; degraded/denied writes; C,I,SEC |
| `DAT-MIG-001` | `REQ-PLAT-001`,`I-002` | Migration MUST be additive, reconciled, reversible, and preserve frozen/legacy history | `APPROVED_TARGET` / `PRIVATE_PILOT` / Engineering | Migration Ledger; decisions | row/hash reconciliation and rollback; halt/restore | high/high; backfill mismatch; S,I,O |
| `DAT-OPS-001` | `REQ-NFR-001`, Engine §§15–16 | Promotion/migration/release MUST be explicit, observable, recoverable, candidate-evidenced | `APPROVED_TARGET` / `CURRENT_ENGINE` / Operations | all; runbooks | restore/RPO/RTO/rollback/gates evidenced; fail release | high/high; gate/restore alerts; O,L |
| `DAT-MET-001` | Platform §15 | Metrics MUST define population, formula, grain, exclusions, late/correction, suppression, limitations | `APPROVED_TARGET` / `PRIVATE_PILOT` / Data | Metric Registry | versioned contract and reconciliation; withhold invalid metric | medium/high; metric drift; C,I |

## Appendix B — Canonical glossary

| Term | Canonical meaning |
|---|---|
| Trade Record | Append-preserving aggregate; not a report or mutable form |
| Decision Record | Immutable authority-tagged decision; correction creates successor |
| Supported scope | Exact manifest-valid country×direction×product×date×workflow combination |
| Promoted corpus | Reviewed immutable records activated by a signed release manifest |
| Parser confidence | Extraction-quality signal only; never legal confidence |
| Determination basis | `complete`, `provisional`, or `incomplete`; not probability |
| Replay | `snapshot_frozen` or visibly restricted `legacy_live_fallback` |
| Evidence readiness | Presence/state for named requirements; not eligibility or acceptance |
| Institution-ready | Meets a named workflow version; not accepted or approved |
| Verified | Named verifier, method, scope, time, and validity |
| Coverage tier | Tier A Operational Assurance, Tier B Assessment, or Tier C Intelligence |
| Trade Assurance Pack | directed corridor × product family × institutional workflow |

## Appendix C — Data-product catalogue

| Product | System of record | Owner | Lifecycle/SLO | Consumers |
|---|---|---|---|---|
| Source Registry / artifacts | PostgreSQL/object storage | Corpus | append/supersede; 100% fingerprint | corpus/release/audit |
| HS/RoO/Tariff | PostgreSQL | Corpus+Engineering | stage→review→promote; zero blocking defects | Engine |
| Corpus Release | PostgreSQL/object bundle | Release Owner | immutable signed activation | Engine/coverage |
| Trade Record/profiles | PostgreSQL | tenant/Product | version/supersede | participants/workflows |
| Decision | PostgreSQL snapshot | Engineering | immutable; 100% freeze/replay label | record/audit |
| Consent/access | PostgreSQL | Privacy/Security | version/revoke/expire | every access path |
| Workflow/submission/outcome | PostgreSQL | institution/integration | versioned/idempotent | institutions/record |
| Event/outbox/audit | PostgreSQL + delivery target | Engineering/Security | append/reconcile | integrations/operations |
| Analytics | governed views/store | Data | version/restate | authorized analysts/public aggregate |

## Appendix D — Canonical entity relationship model

```text
Tenant ──< PartyProfile ──< PartyProfileVersion ──< FieldAssertion
   │            │
   │            └──< ProductOriginProfile ──< ProductOriginProfileVersion
   │
   └──< TradeRecord ──< TradeRecordVersion ──1 TransactionInstance
                              ├── EvidenceManifestVersion ──< EvidenceItem
                              ├──< DecisionRecord ──1 FrozenSnapshot
                              ├──< SubmissionVersion ──< InstitutionalOutcome
                              └──< ConsentGrantVersion

SourceFamily ──< SourceVersion ──< SourceArtifact
     └──< IngestionRun ──< StagedRecord ──> CorpusRelease ──< ReleaseEntry
                                                  ├── HSCodeVersion
                                                  ├── ProductSpecificRule/Pathway
                                                  └── TariffSchedule/Line/Rate

Every mutation ──1 OutboxEvent; every material action ──1 AuditEntry
Every derivation ──< LineageEdge >── upstream version
```

## Appendix E — Authority and provenance matrix

| Class | Owner | May determine | Must not determine |
|---|---|---|---|
| `AUTHORITATIVE_SOURCE` | issuer | sourced law/fact within tier | institution decision |
| `ENGINE_DETERMINATION` | Engine | supported deterministic result | certificate/customs/credit decision |
| `INSTITUTION_VERIFIED` | named institution | verified fact in stated scope | general law |
| `USER_DECLARED` | declarant | attributed claim | verified fact |
| `INSTITUTION_POLICY` | institution | its workflow criteria | general legal rule |
| `INSTITUTION_DECISION` | competent institution | its case outcome | Engine history |
| `HUMAN_REVIEW` | named reviewer | scoped review result | silent source override |
| `ADVISORY` | declared publisher | explanation/navigation | legal/institutional truth |

## Appendix F — Data classification and retention matrix

| Data class | Default class | Access | Retention/deletion state |
|---|---|---|---|
| public law/release metadata | `PUBLIC` after promotion | public read | source/licence policy required |
| raw source/extraction | `INTERNAL` | corpus roles | immutable source policy required |
| party/contact | `PERSONAL` | purpose/tenant limited | `DAT-DCS-003` blocks production |
| BOM/process/value | `SENSITIVE_COMMERCIAL` | field/purpose consent | duration decision required |
| Engine snapshots | `COMMERCIAL_CONFIDENTIAL` | owner/audit roles | immutable-basis decision required |
| institution policy/private fields | `RESTRICTED_REGULATORY` | named institution | contract/policy required |
| telemetry/audit | `INTERNAL` or higher | operations/compliance | minimized, class-specific |
| public analytics | `PUBLIC` only after approval | public | suppression decision required |

## Appendix G — Source registry schema

Required entities and keys: `source_family(id, canonical_title, issuer, jurisdiction, source_type, authority_tier, decision_role)`; `source_version(id, family_id, version_label, publication_date, effective_period, retrieved_at, language, hs_version, scope, checksum, acquisition_reference, licence, review_status, supersedes_id)`; `source_artifact(id, source_version_id, object_key, media_type, byte_size, checksum, captured_at, custody)`; `source_conflict(id, left_version_id, right_version_id, materiality, resolution_status, reviewer)`; and `source_release_use(source_version_id, release_id, permitted_role)`.

## Appendix H — Corpus lifecycle and promotion checklist

Register authority and scope; capture immutable artifact; fingerprint; record ingestion; extract without invention; preserve location/text; validate schema/provenance/semantics; reconcile counts; quarantine ambiguity; review; validate expressions/references/dates; run golden/regression; assess coverage/reassessment; sign manifest with separation of duties; activate explicitly; publish limitations; monitor freshness; supersede without deletion; retain rollback bundle.

## Appendix I — Expression operation registry

| Operation | Shape | Status | Failure behavior |
|---|---|---|---|
| `all`,`any` | bounded child array | baseline target; runtime verify | invalid/empty policy fails schema |
| `formula_lte`,`formula_gte` | approved variable + decimal threshold | baseline target; runtime verify | missing/type/currency/zero blocks |
| `fact_eq` | allowlisted fact + typed value | baseline target; runtime verify | missing/type blocks |
| `fact_ne` | allowlisted fact + typed value | `DECISION_REQUIRED` | quarantine/block |
| `every_non_originating_input` | bounded inputs + nested test | baseline target; runtime verify | missing input blocks |
| `heading_ne_output`,`subheading_ne_output` | input/output HS comparison | baseline target; runtime verify | invalid HS blocks |
| `chapter_ne_output` | chapter comparison | `DECISION_REQUIRED` | quarantine/block |

## Appendix J — Event catalogue

Families: `source.registered|captured|superseded|conflict_opened`; `corpus.ingestion_completed|promotion_blocked|release_promoted|rolled_back`; `profile.version_created|validated|revoked`; `trade_record.created|version_created|state_changed`; `assessment.requested|persisted|freeze_failed|replayed`; `evidence.declared|verified|rejected|expired|revoked`; `consent.activated|revoked|expired`; `submission.authorized|sent|acknowledged|failed`; `intake.accepted|rejected|more_information`; `institution_decision.issued|corrected|withdrawn`; `outcome.recorded`; `integration.delivery_failed`; `retention.deletion_executed`; `security.access_denied|break_glass_used`. Presence in the catalogue does not claim implemented workflow support.

## Appendix K — Pipeline catalogue

| ID | Pipeline | Trigger/checkpoint | Failure/reconciliation |
|---|---|---|---|
| `PL-SRC-01` | source registration/legal ingestion | operator; artifact fingerprint | quarantine; byte/count/checksum |
| `PL-HS-01` | HS load/concordance | approved source; source version | reject invalid/orphan; source counts |
| `PL-TAR-01` | tariff stage/normalize | ingestion run; source row | quarantine complex/overlap; totals |
| `PL-RUL-01` | Appendix IV extract/classify/decompose/pathway/inherit | artifact page/row | review ambiguity/unknown op; counts/golden |
| `PL-STS-01` | status/evidence mapping | promoted source | block unsupported authority; scope reconciliation |
| `PL-REL-01` | corpus promotion/manifest | dual approval; release candidate | no partial activation; manifest hashes |
| `PL-SUP-01` | supersession/reassessment | promoted successor | backlog, never rewrite; impacted decision counts |
| `PL-EVT-01` | outbox delivery | committed row/sequence | retry/DLQ; source-to-delivery counts |
| `PL-OUT-01` | institution outcome | authenticated callback/poll | quarantine mismatch; case/correlation reconciliation |
| `PL-ANA-01` | analytical transform | versioned schedule/watermark | withhold invalid partition; source totals |
| `PL-OPS-01` | backup/restore verification | scheduled/operator | alert/retry; row/hash/RPO/RTO evidence |

All use idempotent run keys, bounded exponential retry, resumable checkpoints, immutable run records, owner alerts, approved backfill, and versioned rollback.

## Appendix L — Data-quality rulebook

| Rule | Scope | Action |
|---|---|---|
| source mandatory metadata/fingerprint | SourceVersion | block promotion |
| no material unresolved source conflict | release | block promotion |
| HS6 format/reference/version | HS/rule/tariff | block normalization/execution |
| expression registry/type/depth/size | pathway | block promotion/execution |
| tariff precision/type/period overlap | rate | review or block promotion |
| required frozen provenance | evaluation | block persistence |
| authority+tenant+purpose | assertion/share | block write/share |
| temporal non-overlap | versioned facts | block write |
| outbox/aggregate reconciliation | events | page owner; block release if loss |
| metric source/definition reconciliation | analytics | withhold metric |

## Appendix M — Lineage, replay, and metric contracts

Lineage edges are immutable and versioned. A replay request records requester, purpose, mode, snapshot checksum, Engine version, result checksum, and comparison; it cannot enqueue external commands. A metric contract includes ID/version/owner, numerator, denominator, population, time grain, exclusions, missing/late handling, restatement, suppression, source lineage, limitation, and effective period.

## Appendix N — Migration inventory

| Migration | Compatibility and verification |
|---|---|
| source registry/release | additive; reconcile source/manifests/checksums |
| authority/temporal fields | nullable shadow then validated; no inferred verification |
| assessment date | versioned year adapter; preserve frozen dates |
| case→Trade Record map | mapping table; no case rewrite |
| evaluation→Decision | reference snapshots; preserve exact replay mode |
| profile/record versions | dual read/write then cutover |
| tenant/consent | deny until ownership established; no UUID authorization |
| outbox | atomic dual-write replacement with reconciliation |
| workflow/outcome | new namespace/contracts only |
| aliases/deprecation | read compatibility, telemetry, announced removal |

## Appendix O — Change-Impact Assessment

```text
Change ID:
Title:
Change type:
Requirement:

Affected data domain:
Affected data products:
Affected schemas:
Affected tables or stores:
Affected states:
Affected APIs:
Affected events:
Affected pipelines:
Affected corpus:
Affected lineage:
Affected metrics:

Authority impact:
Security impact:
Privacy impact:
Retention impact:
Data residency impact:

Migration impact:
Backfill:
Compatibility impact:
Observability:
Rollback:
Reconciliation:
Tests:

Assumptions:
Unresolved decisions:
Dependencies:
Owners:
Required approvers:
Release phase:
Release blockers:
```

Worked example: `CIA-EX-001`, assessment-date migration, approved requirement `REQ-ENG-002`/`DAT-MIG-001`. It affects Engine input, cases, decisions, tariff/status resolution, assessment APIs/events, golden cases, and coverage manifests. Add `assessment_date`; retain year adapter with policy version/warning; never backfill frozen snapshots; record derived compatibility date only in a view. Reject conflicting year/date. Dual-read, compare normalized decisions, then stop year-only writes. Rollback returns to dual-read, not data removal. Tests cover intra-year boundaries, API parity, frozen replay, conflict, and unsupported dates. Owners Engineering and Corpus/Legal; Security/Privacy review timestamps; blocks public beta under `PRD-B02`.

## Appendix P — No-Invisible-Data-Debt Ledger

| Debt ID | Title/category/reason | Invariant/product/compromise | Owner and risks | Trigger/plan/deadline/restriction | Monitoring/acceptance/status/closure |
|---|---|---|---|---|---|
| `DEBT-DAT-001` | documentation-only evidence gap / legacy checkout | all current claims; no runtime verification | Engineering; operational/release risk, no added privacy risk | repay on executable repo availability by inventory/tests; before implementation status may become current | manifest/test evidence; Product+Engineering acceptance date required; `identified`; candidate evidence closes |
| `DEBT-DAT-002` | year-only compatibility / legacy contract | temporal invariant/Decision; intra-year ambiguity | Engineering+Corpus; wrong-period risk | implement `assessment_date`; before public beta; year adapter only | compatibility-use metric; inherited acceptance; `identified`; migration evidence closes |
| `DEBT-DAT-003` | legacy live replay / historical rows | replay/Decision; weaker provenance | Engineering; audit limitation | inventory, restrict sharing, retention-based archive; before claims | fallback metric; named approval required; `identified`; zero active shareable legacy rows closes |

No debt may accept a prohibited compromise. Each future entry must also record security/privacy risk, accepted-by/date, repayment owner, operational deadline, and closure evidence.

## Appendix Q — Ownership and approval matrix

| Area | Accountable | Required review | Release escalation |
|---|---|---|---|
| Engine/snapshot/replay | Engineering | Corpus, tests | Product+Engineering+Corpus |
| corpus/coverage | Corpus | Legal, tests | Corpus+Legal+Product |
| identity/tenant/consent/privacy | Security/Privacy | Legal, Engineering | Security+Privacy+Product |
| schemas/migrations/events | Engineering | domain, Security, Data | Engineering+Release |
| AI | AI Owner | Engine, Security, Privacy | Security+Privacy+Product |
| workflow/integration | Workflow Owner | institution, Security, Legal | Product+institution |
| analytics | Data Owner | Privacy, domain | Data+Privacy+Product |
| operations/release | Operations | all affected owners | required ratifiers |

## Appendix R — Decision register

| ID | Question/options/reversible default | Owner/dependencies/latest point | Consequence; blocked implementation/release |
|---|---|---|
| `DAT-DCS-001` | centralized/federated/hybrid record; default centralized PostgreSQL with tenant isolation | Architecture+Security; tenancy; before Phase B | federation deferred; institutional production blocked if model inadequate |
| `DAT-DCS-002` | evidence files; default manifest-only | Security+Privacy+Architecture; threat/DPIA; before any file pilot | no upload/OCR/storage; files blocked |
| `DAT-DCS-003` | retention/residency/immutable audit/deletion/derived-after-revocation; default no production sensitive data | Privacy+Legal; jurisdictions/providers; before production | production personal/commercial data blocked |
| `DAT-DCS-004` | graph technology; default relational | Architecture; measured workload; post-launch | no graph dependency |
| `DAT-DCS-005` | warehouse/search/event broker; defaults PostgreSQL/views/outbox | Data+Engineering; measured SLOs; before capacity breach | dedicated platforms deferred |
| `DAT-DCS-006` | RLS and field encryption; default service enforcement + encryption at rest, no claim of RLS | Security+DBA; threat/query model; before institutional production | tenancy gate remains blocked until proven control |
| `DAT-DCS-007` | identity/KYC references; default no KYC and minimal opaque principal | Product+Security+Privacy; identity PRD; before public identity | identity/KYC expansion blocked |
| `DAT-DCS-008` | sharing contract/portability/stricter institution SLO | Product+Legal+Institution; named pilot; before intake | institutional production blocked |
| `DAT-DCS-009` | standards conformance/licence | Product+Legal+Architecture; mappings; before claim/publication | no certification/conformance claim |
| `DAT-DCS-010` | public suppression threshold | Privacy+Data; cohort/re-id study; before public analytics | public aggregates withheld |
| `DAT-DCS-011` | `fact_ne` support | Engine Engineering; runtime schema/evaluator/tests; before expression promotion | operation quarantined |
| `DAT-DCS-012` | `chapter_ne_output` support | Engine Engineering+Corpus; semantics/tests; before expression promotion | operation quarantined |
| `DAT-DCS-013` | incompatible expression migration | Engineering+Corpus; inventory and old evaluator; before retiring a grammar | retain bound evaluator or quarantine; no rewrite |

Each decision record must be expanded with considered options, consequences, dependencies, latest point, approvers, rollback, and affected releases before approval.

## Appendix S — Assumption register

| ID | Assumption | Confidence/owner | Validation and effect |
|---|---|---|---|
| `DAT-ASM-001` | embedded five-country tariff mirror exists as described | low/Corpus | inspect artifacts/manifests; no release claim meanwhile |
| `DAT-ASM-002` | Appendix IV `COM-12`, `2023-12-12`, HS2017 is relevant baseline | low/Corpus+Legal | reconcile release manifest/source; block promotion if conflict |
| `DAT-ASM-003` | PostgreSQL can meet initial workload | medium/Engineering | measured load/capacity; ADR before replacement |
| `DAT-ASM-004` | canonical regional model fits pilot workflows | low/Architecture | conformance prototypes; no schema fork |
| `DAT-ASM-005` | institutions will accept baseline records | low/Partnerships | named signed pilot and returned case ID; no adoption claim |

## Appendix T — Dependency register

Dependencies are official publications, source licences, legal/corpus reviewers, IdP, object storage, PostgreSQL operations, AI/hosting providers, translation reviewers, institution systems/staff, standards/licences, security/privacy counsel, and release operations. Each onboarding record must name owner, contract/SLO, exchanged data, availability/failure/fallback, security/privacy/residency, exit/substitution, and blocked capability. Manual export is fallback, not integration.

## Appendix U — Risk register

| Risk cluster | Prevention/detection | Response/release effect |
|---|---|---|
| stale/poisoned/conflicting source | fingerprint, authority, dual review, freshness/conflict alerts | quarantine/suspend release; reassessment analysis |
| ambiguity/invalid expression/divergence | raw text, typed registry, contract vectors, golden tests | block promotion/execution; retain evaluator version |
| tariff/date/concordance error | fixed precision, temporal constraints, source comparison | block affected scope; supersede and reassess |
| scope overclaim | manifest-backed claims and negative tests | retract/suspend claim; release block |
| provenance/lineage/history loss | atomic snapshot, append-only versions, checksums | stop persistence/release; restore/reconcile |
| authority confusion | field assertions and reliance tests | withhold output; correct via successor |
| event duplicate/loss/order | outbox, idempotency, sequence, reconciliation | retry/DLQ; no duplicate side effects |
| tenant/consent/private leakage | default deny, purpose checks, isolation tests | incident response, revoke, notify; production stop |
| re-identification/metric drift/sparse claims | suppression decision, versioned metrics, reconciliation | withhold/restatement; no public claim |
| AI authority leakage | candidate role, DB denial, review, fallback | disable AI; deterministic service continues |
| migration/backfill/restore failure | expand-contract, checkpoints, hashes, restore drills | halt/rollback compatible readers; no historical rewrite |
| retention conflict/corpus capacity | legal schedule, Pack capacity class, monitoring | restrict collection/promotion; block expansion |

## Appendix V — Not Now architecture register

Graph database, streaming broker, dedicated search, warehouse, evidence files/OCR, full KYC, predictive risk/fraud, autonomous underwriting, payments, insurance brokerage, customs filing, unrestricted continental corpus, and regional schema forks are not current dependencies. Reconsider only on approved requirement/ADR, measured need, owner, security/privacy/legal design, migration/rollback, tests, and release evidence.

## Appendix W — Implementation handoff plan

Epics: reconcile runtime inventory and conflicts; stabilize Source Registry/release; establish grammar registry; implement authority/temporal base schemas; map cases/evaluations without rewrite; implement Trade Record/profile versions; decide identity/tenant/consent/privacy; add outbox/events; build named institutional sandbox; ingest outcomes; add governed analytics; harden restore/release. Every epic supplies requirement IDs, schemas/APIs/events, migration, security/privacy/corpus impact, tests, runbooks, rollout/rollback, current-candidate evidence, owner, blockers, and debt.

## Appendix X — Traceability matrices

| Parent | Data requirements | Product/schema | Pipeline/event | Quality/security/migration/test | Phase |
|---|---|---|---|---|---|
| Engine `I-001`, §§5,7–9 | `DAT-HS/RUL/TAR/DQ-001` | HS, Rule, Tariff, Release | `PL-HS/TAR/RUL/REL-01`; corpus events | DQ HS/expression/date; `DAT-MIG-001`; S/C/I/G | Current Engine/A |
| Engine `I-002/003`, §§7.4–7.5 | `DAT-DEC/LIN-001` | Decision/FrozenSnapshot/Lineage | assessment events; `PL-SUP-01` | freeze/replay/legacy; migration N | Current Engine/A–B |
| `REQ-PLAT/DOM/STATE-001` | `DAT-ARC/PTY/POR/TRD/TXN-001` | profiles/TradeRecord versions | profile/record events | authority/temporal/isolation/migration | Private Pilot/B |
| `REQ-AUTH-001` | `DAT-AUT-001` | FieldAssertion | all pipelines/events | authority and no-elevation tests | Private Pilot/B |
| `REQ-SEC/PRIV-001` | `DAT-CNS/SEC/PRV/AUD-001` | consent/access/audit | consent/security events | IDOR/isolation/deletion; tenancy migrations | Beta/Institutional |
| `REQ-WF/API/EVT-001` | `DAT-WF/INT/EVT-001` | workflow/submission/outcome/outbox | `PL-EVT/OUT-01`; intake events | idempotency/DLQ/conformance | C–D |
| `REQ-AI-001` | `DAT-AI-001` | AI Candidate | candidate/review flow | DB denial/unsafe inference/fallback | Public Beta |
| `REQ-NFR-001` | `DAT-ANA/OPS/MET-001` | analytics/release evidence | `PL-ANA/OPS-01` | reconciliation/restore/load | A–E |

Additional exact mappings:

| Concern | Current → target / permitted use |
|---|---|
| `case_id` | immutable legacy case → `LegacyObjectMap` → Trade Record; no rewrite |
| `evaluation_id` | evaluation → immutable Decision Record; snapshot referenced |
| `snapshot_frozen` | target `snapshot_frozen`; required for new persisted evaluations |
| legacy row | remains `legacy_live_fallback`; restricted, never upgraded |
| five-country/20 tariff mirror | staged partial corpus → reviewed releases; not nine-country/72 claim |
| Tier 1 source | deterministic use only after mirror/review/release |
| Tier 2 source | approved deterministic/operational role; never silently outranks Tier 1 |
| Tier 3 source | procedure/route/intelligence only by default |
| Tier 4 source | discovery/cross-check/analytics only |
| `fact_ne` / `chapter_ne_output` | decision-gated and quarantined until runtime compatibility proof |
| current coverage | five countries/nine allowlisted pairs; exact combinations only from release manifest |

No requirement is intentionally orphaned: Appendix A provides parent, product, dependencies, acceptance/failure, control, observability, tests, and phase; Appendices C–N map products, schemas, pipelines, events, quality, lineage, and migrations; this appendix closes parent and release traceability.

## Appendix Y — Final coherence and contradiction audit

The review found and classified: continental strategy versus bounded release (target versus current); five-country/20 mirror versus nine-country/72 target (partial mirror versus future candidate); Tier 3/4 sources (non-legal by default); live sites (discovery only); parser confidence (extraction only); `fact_ne` and `chapter_ne_output` (decision-gated); alternative pathways (separate prioritized rows); year-only dates (compatibility defect); transformations (versioned); history (append-only); institutions (no adoption evidence); and debt (named). No current claim is upgraded by this specification. Approval still requires runtime reconciliation and the decisions in Appendix R.

## Appendix Z — Source reconciliation register

| Conflict ID | Sources in tension | Classification and resolution | Requirement/release effect |
|---|---|---|---|
| `REC-001` | continental Platform target vs bounded Engine | target architecture does not change the manifest | `DAT-COR-001`; expansion blocked |
| `REC-002` | five-country/20-permutation mirror vs nine-country/72 target | current partial mirror vs future corpus target; neither proves released combinations | `DAT-SRC/TAR/COR-001`; claims blocked pending manifests |
| `REC-003` | Platform inherited current claims vs documentation-only checkout | `CURRENT_PARTIAL`; executable inventory and candidate evidence required | all current requirements remain unverified |
| `REC-004` | year-only inputs vs date-aware legal validity | controlled compatibility defect; migrate to `assessment_date` without rewriting snapshots | `DAT-MIG-001`; public beta blocked by `PRD-B02` |
| `REC-005` | Boolean `eligible` / `confidence_class` vs closed outcomes/basis | authoritative multi-state outcome and non-probabilistic basis; aliases deprecated | `DAT-DEC-002`; compatibility tests required |
| `REC-006` | readiness vs legal/institutional acceptance | separate typed dimensions and authority owners | `DAT-EVD/AUT/WF-001`; false readiness blocks release |
| `REC-007` | parser constants vs grammar/evaluator for `fact_ne` | no silent choice; operation quarantined until runtime proof and decision | `DAT-RUL-002`, `DAT-DCS-011` |
| `REC-008` | parsing examples vs schema/evaluator for `chapter_ne_output` | no silent choice; operation quarantined until runtime proof and decision | `DAT-RUL-002`, `DAT-DCS-012` |
| `REC-009` | mirrored/live external sources vs deterministic truth | only mirrored, reviewed, released versions execute | `DAT-SRC-001`; live access is discovery/verification only |
| `REC-010` | outcome learning vs deterministic law | outcomes may improve operations/analytics, never corpus without promotion | `DAT-ANA/AUT-001`; write separation required |
| `REC-011` | declared evidence inventory vs file evidence | inventory is current boundary; files remain decision-blocked | `DAT-EVD-001`, `DAT-DCS-002` |
| `REC-012` | browser audit identifier vs authorization | server-side session/object ownership required; UUID possession insufficient | `DAT-SEC-001`; public beta blocked by `PRD-B03` |
