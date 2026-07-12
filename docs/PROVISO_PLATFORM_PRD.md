# Proviso Platform Product Requirements Document

| Field | Value |
|---|---|
| Document ID | `PROVISO-PLATFORM-PRD-001` |
| Version | `1.0-draft` |
| Status | `DRAFT_FOR_RATIFICATION` |
| Date | 2026-07-12 |
| Owner | Proviso Product Owner |
| Required approvers | Product Owner; Engineering Lead; Legal/Corpus Steward; Security/Privacy Lead |
| Repository relationship | Target product contract for this repository; not release evidence |
| Related specifications | Proviso Engine PRD `0.3-draft`; Institutional Workflow PRDs; Engine Release Manifest; Platform Strategy; Promethean Doctrine; `AGENTS.md` |
| Audience | Product, engineering, architecture, legal, corpus, security, privacy, data, design, accessibility, institutions, operations, procurement, integrations |
| Ratification | All required approvers MUST approve the same version. Approval does not approve deployment, coverage, processing, or institutional reliance. |

`MUST`/`MUST NOT` are release-blocking; `SHOULD`/`SHOULD NOT` require an approved equivalent; `MAY` is optional. Statement types are `PRINCIPLE`, `INVARIANT`, `REQUIREMENT`, `DECISION`, `ASSUMPTION`, `RISK`, `METRIC`, `EVIDENCE`, and `PROHIBITION`.

Implementation status is exactly `CURRENT_IMPLEMENTED`, `CURRENT_PARTIAL`, `APPROVED_TARGET`, `FUTURE_CANDIDATE`, `DECISION_REQUIRED`, `DEPRECATED`, or `PROHIBITED`. Earliest phase is independently exactly `CURRENT_ENGINE`, `PRIVATE_PILOT`, `PUBLIC_BETA`, `INSTITUTIONAL_PRODUCTION`, `POST_LAUNCH`, `NOT_APPLICABLE`, or `BLOCKED_PENDING_DECISION`. Current claims require runtime contract/module, passing test, migration, current-candidate artifact, or verified production observation. Because this documentation-only checkout supplies no executable evidence, inherited current capabilities are `CURRENT_PARTIAL` pending current-candidate verification.

Institutional evidence is exactly `NO_EXTERNAL_EVIDENCE`, `PARTNER_INTEREST`, `WORKFLOW_VALIDATED`, `PILOT_AGREED`, `TECHNICALLY_INTEGRATED`, `OPERATIONALLY_ACCEPTED`, `PRODUCTION_RELIED_UPON`, or `CROSS_INSTITUTION_REUSED`. This PRD assigns all candidate institutional capabilities `NO_EXTERNAL_EVIDENCE`.

## 1. Executive product contract

`PRINCIPLE P-001`: Proviso is continental trade-assurance and agency infrastructure. It converts informal productive intent into an append-preserving, evidence-backed, institution-readable Trade Record. The deterministic Engine owns legal calculations; the Platform owns reusable transaction truth and orchestration; competent institutions own their decisions.

```text
Proviso Engine -> Proviso Trade Record -> Institutional Decision Services
```

The Platform MUST reduce expertise, gatekeeper dependence, duplicate coordination and minimum economically reviewable transaction size without fabricating certainty, bypassing lawful authority, creating dependence, or silently using outcomes to rewrite law.

## 2. Document hierarchy and source precedence

The Platform PRD owns the canonical Trade Record, lifecycle, tenancy, consent, interoperability, handoff and outcomes. The Engine PRD retains HS6, rules, general origin, tariffs, status, evidence requirements, legal outcomes, corpus, atomic snapshots and replay. Separate workflow PRDs own customs/certification, finance, insurance and other institution-specific semantics. The Engine Release Manifest alone states released countries, pairs, HS versions/lines, pathways, tariffs, statuses, source/effective dates, evidence, languages, profiles and valid combinations.

Current truth precedence: runtime schemas/contracts; passing tests; migrations/events; corpus registry/manifests; approved ADRs; `AGENTS.md`; Engine PRD; historical prose. Target truth: approved Platform PRD; workflow PRDs; ADRs; release manifests; implementation plans. Strategy and doctrine interpret targets but never prove implementation, coverage, authority or adoption.

## 3. Existing Proviso Engine Baseline

`REQ-ENG-001` — statement `REQUIREMENT`; status `CURRENT_PARTIAL`; phase `CURRENT_ENGINE`; owner Engineering Lead; evidence required: current-candidate contracts/tests/manifests.

The repository contains or claims deterministic HS6 and rule/pathway resolution, typed expressions, general-origin checks, status overlays, date-aware tariffs, evidence readiness, failure/missing-fact/counterfactual output, case/evaluation persistence, atomic freeze, frozen audit reconstruction, protected machine API, browser BFF, NIM intake/explanation, corridor profiles, alerts, corpus promotion, golden cases, frontend thin slice and deployment/load foundations. These claims do not prove tenancy, RBAC, consent, public identity, integrations, file evidence, verification, underwriting, filing, issuance, acceptance or continental coverage.

`INVARIANT I-001`: identical released corpus, normalized typed input, Engine version, policy-independent configuration and assessment date MUST yield the same result. Missing, stale, contradictory, unsupported, unverifiable or unpersistable truth fails closed.

`INVARIANT I-002`: new persisted evaluations atomically freeze decision and required provenance; freeze failure prevents persistence. Reassessment creates a new evaluation. Frozen history is never rewritten.

`INVARIANT I-003`: legal outcomes are exactly `eligible`, `not_eligible`, `uncertain`, `not_yet_operational`, `insufficient_information`, `unsupported_scope`. Deprecated Boolean `eligible` is true only for the first. Determination basis is exactly `complete`, `provisional`, `incomplete`, never probability; `confidence_class` is a deprecated alias. Replay is exactly `snapshot_frozen` or `legacy_live_fallback`; legacy is visibly labeled and never upgraded. `existing_documents` is canonical; `submitted_documents` is legacy input only. Persona is `exporter`, `officer`, `analyst`, `system` and never changes deterministic results.

`REQ-ENG-002` — status `APPROVED_TARGET`; phase `PUBLIC_BETA`: one ISO-8601 date-only `assessment_date` is authoritative across entry points; effective-date resolution is jurisdiction-aware; event timestamps are UTC. A year-only compatibility input maps through a versioned disclosed policy and warning. Frozen dates are not rewritten.

Current Engine geography is only `NGA`, `GHA`, `CIV`, `SEN`, `CMR`; allowlisted pairs are `GHA>NGA`, `NGA>GHA`, `CMR>NGA`, `NGA>CMR`, `CIV>NGA`, `SEN>NGA`, `GHA>CIV`, `CIV>SEN`, `GHA>CMR`. The acceptance slice is 9 HS6 products, 15 golden cases, 9 chapters, 6 assessment corridors. `NGA>CMR` and `GHA>CIV` remain unpublished. Allowlist, golden coverage, profile publication, corpus, real transactions and integration are distinct.

Machine routes remain `/api/v1/`; browser routes remain same-origin `/web/api/` and currently comprise assessment, assistant assessment and audit retrieval. The frontend remains React 19, TypeScript, Vite and Tailwind. Declared document types are current; upload/storage/OCR/scanning/extraction/verification are not. NIM remains optional, server-side, 2,000-character capped unless versioned, additive and degradable; response types remain `clarification`, `assessment`, `error`; Engine fields pass unchanged and deterministic fallback is labeled.

## 4. Product definition, users and scope

Primary actors are exporters/producers/cooperatives, suppliers, buyers, representatives, corpus stewards, analysts, brokers/logistics actors, banks/DFIs, insurers, certification/customs bodies, support/security/privacy operators and integration administrators. Each may access only purpose-relevant authorized fields. Limited participation MAY avoid full onboarding only with identity, expiry, revocation, least privilege, consent and audit.

`REQ-PLAT-001` — `APPROVED_TARGET`, `PRIVATE_PILOT`: the Trade Record MUST progress intent into structured parties, product-origin, corridor assessment, evidence, named-workflow readiness, authorized submission, outcome, remediation and history while retaining provenance and revisions.

Platform target nodes are West/Central (`NGA,GHA,CIV,SEN,CMR`), East (`KEN,UGA,TZA,RWA`) and Southern (`ZAF,ZMB,ZWE,MOZ,BWA`). Only West/Central is current Engine geography. Expansion requires a promoted Trade Assurance Pack and manifest; no country membership inference is allowed.

Coverage is exactly Tier A Operational Assurance (promoted law/tariff/status/product/evidence/institution mappings, golden and real tests, workflow, replay, monitoring/support), Tier B Assessment (bounded deterministic origin/tariff/evidence with limitations), or Tier C Intelligence (cited advisory profile; no full determination). A Trade Assurance Pack is `directed corridor × product family × institutional workflow` and owns scope, corpus, HS6, tariffs/status, permits/evidence, institution mapping, tests, integration, escalation and support.

## 5. Canonical Trade Record domain model

`REQ-DOM-001` — `APPROVED_TARGET`, `PRIVATE_PILOT`: every canonical object MUST have stable ID, schema version, tenant/owner, lifecycle, authority, provenance, privacy class, retention and compatibility. Core semantics MUST NOT hide in generic metadata.

| Object | Contract and relationship |
|---|---|
| Trade Record | root append-preserving aggregate; revisions/supersession, never destructive mutation |
| Trade Intent / Opportunity | incomplete user objective / scoped plausible opportunity; neither is approval |
| Party Profile | reusable attributed party facts with consent/validity |
| Product-Origin Profile | reusable versioned product, facility, process, BOM, suppliers and origin facts |
| Corridor Profile | date-aware sources, jurisdictions, route, institutions, tier and limitations |
| Transaction Instance | transaction-specific parties, goods, quantity/value, route and requests |
| Evidence Item / Manifest | item declaration/approved artifact and workflow-specific requirements, verification, contradiction, expiry/revocation |
| Decision Record | immutable Engine, human or institution decision envelope; correction supersedes |
| Workflow Definition | institution-owned versioned policy/process outside Engine law |
| Consent Grant | purpose/field/recipient/time-bound sharing authorization |
| Outcome Event | source-owned returned status that cannot rewrite Engine truth |

Reusable truth (profiles), transaction truth (instance) and institutional truth (policy/decision) remain separately owned and linked by provenance.

## 6. Authority, source and assurance model

`REQ-AUTH-001` — `APPROVED_TARGET`, `PRIVATE_PILOT`: every material value carries exactly one primary class: `AUTHORITATIVE_SOURCE`, `ENGINE_DETERMINATION`, `INSTITUTION_VERIFIED`, `USER_DECLARED`, `INSTITUTION_POLICY`, `INSTITUTION_DECISION`, `HUMAN_REVIEW`, `ADVISORY`. Source tiers are binding, official operational, interpretive and analytic; lower tiers cannot silently override higher tiers.

The Transaction Assurance Determination answers whether a supported trade is sufficiently evidenced and prepared for a named workflow and what typed next actions remain. Its Trade Assurance Vector separately reports scope, confirmed classification, legal outcome/basis, tariff, evidence readiness, operational status, applicable certification/customs/finance/insurance readiness, integrity signals, review, next action and replay. Every dimension carries authority, source/version, effective/expiry, limitation and supersession. No universal score is permitted.

Level 1 Proviso outputs are Engine determinations and bounded readiness. Level 2 prepares or records institution-owned decisions. Level 3 routes authorized records/actions. Product capability never implies institutional authority or adoption.

## 7. Formal state machines

`REQ-STATE-001` — `APPROVED_TARGET`, `PRIVATE_PILOT`: transitions require authorized actor, entry evidence, idempotency/version check, typed event, audit, prior-state preservation and failure behavior. Correction creates a revision; cancellation preserves history; timeout is explicit; retry cannot duplicate side effects.

| Object | Forward states | Actor / evidence / compensation |
|---|---|---|
| Trade Record | `draft>active>institution_ready>in_execution>completed`; `>cancelled|superseded` | owner activates; system gates readiness; outcomes complete; revision compensates |
| Opportunity | `identified>qualifying>qualified|not_supported|abandoned>converted` | owner/system; conversion creates instance |
| Product-Origin Profile | `draft>declared>review>validated|rejected>expired|revoked|superseded` | producer/reviewer; review evidence required |
| Evidence Item | `declared>received>validation_pending>verified|rejected>expired|revoked|superseded` | holder/verifier; verification is scoped |
| Evidence Manifest | `draft>collecting>reviewable>reviewed>complete|deficient>superseded` | collaborators/reviewer; named workflow required |
| Assurance | `requested>calculating>issued|blocked|failed>expired|superseded` | Platform; issuance requires persisted result |
| Consent | `proposed>granted>active>revoked|expired|superseded` | grantor; revocation blocks future use/propagates |
| Invitation | `created>sent>accepted|declined|expired|revoked` | inviter/invitee; acceptance does not bypass role grant |
| Submission | `draft>authorized>sent>acknowledged|delivery_failed>withdrawn|superseded` | owner/adapter; idempotent retry |
| Intake | `received>validating>accepted|rejected|more_information>closed` | institution only |
| Institutional Decision | `pending>issued>corrected|appealed>final|withdrawn` | competent institution; correction supersedes |
| Remediation | `open>assigned>in_progress>submitted>accepted|rejected>closed|cancelled` | workflow owner/assignee |
| Shipment | `planned>booked>dispatched>in_transit>border_hold|cleared>delivered|cancelled` | authorized logistics/institution source |
| Corridor Coverage | `candidate>validating>tier_c|tier_b|tier_a>suspended|retired` | corpus/release owners; promotion gate evidence |
| Corpus Release | `draft>extracted>review>validated>promoted>superseded|rolled_back` | dual-control steward/reviewer |
| Integration | `proposed>sandbox>conformant>pilot>production>suspended|retired` | institution/integration/security owners |
| Debt | `identified>triaged>accepted|scheduled>remediating>verified>closed|expired_exception` | accountable owner; waiver expires |

Schema tests MUST detect unreachable/dead-end nonterminal states, unauthorized/implicit/circular transitions, missing failure paths and historical overwrite.

## 8. Institutional workflows and handoff

`REQ-WF-001` — `APPROVED_TARGET`, `INSTITUTIONAL_PRODUCTION`; adoption `NO_EXTERNAL_EVIDENCE`: customs/certification readiness MAY prepare classification, origin facts, evidence, submission data, corrections and outcomes but cannot issue certificates or customs decisions. Finance readiness MAY structure intake, completeness and integrity signals but cannot score credit, underwrite or approve. Insurance readiness is `FUTURE_CANDIDATE` pending its workflow PRD.

Institutional Intake Acceptance exists only when a named institution opens a formal case without mandatory baseline re-entry and returns case ID, timestamp, validation/status, requests, decision and correlation. Cross-institution reuse requires a second institution plus fresh field/purpose consent.

Every workflow defines buyer/users, executive/operational/technical/legal/data/integration/support owners, procurement, onboarding/configuration, policy mapping, sandbox/conformance, training, pilot, production acceptance, SLA/escalation, outcome return, renewal and exit/export/deletion. Adoption states follow the canonical evidence taxonomy; an MOU, workshop, demo or PDF is not adoption.

## 9. Integrity, API, events and AI

Integrity outputs are explainable signals with source, method, severity, status, dispute/remedy and resolution—not fraud findings or automatic denial.

`REQ-API-001` — `APPROVED_TARGET`, `PRIVATE_PILOT`: APIs define version, authn/authz, tenant/purpose, request/correlation IDs, typed errors, pagination, rate limits, compatibility/deprecation. Retriable mutations use tenant+principal+operation-scoped idempotency key, replay window, payload-hash conflict and stored audited response. Institutional APIs require a new namespace; existing families are not repurposed.

`REQ-EVT-001` — `APPROVED_TARGET`, `INSTITUTIONAL_PRODUCTION`: every event has ID/name/schema version/producer/tenant/actor/subject/UTC time/correlation/causation/idempotency/authority/privacy/bounded payload/ordering scope/retention. Use transactional outbox, at-least-once delivery, idempotent consumers, bounded retry, DLQ and authorized replay. Required families cover record/profile/evidence/assessment/consent/invitation/submission/intake/decision/integrity/shipment/remediation/coverage/corpus/integration. Raw documents and unbounded sensitive text are prohibited.

`REQ-AI-001` — `APPROVED_TARGET`, `PUBLIC_BETA`: AI may extract candidate facts, clarify, explain, translate approved content and advise. Confirmation/schema validation precedes Engine use. AI never decides law, silently selects HS6, invents facts/evidence/sources, alters Engine fields or issues institution decisions. Record provider/model/prompt, geography, retention/training/subprocessors/deletion, timeout/retry/breaker and evaluation. Deterministic service/fallback remains available; sensitive data is not sent without approved terms.

## 10. Security, privacy and data governance

`REQ-SEC-001` — `APPROVED_TARGET`, `PUBLIC_BETA`: browser sessions use secure HttpOnly SameSite cookies, CSRF protection, fixation prevention, expiry/revocation/recovery and server-side object ownership. UUID possession is never authorization.

`REQ-SEC-002` — `APPROVED_TARGET`, `INSTITUTIONAL_PRODUCTION`: all reads/writes/search/cache/export/analytics/events enforce tenant, object, field and purpose authorization. Cross-tenant sharing is deny-by-default and needs active consent. Institutional SSO/MFA/service principals, least privilege, RBAC+contextual ABAC, separation of duties, reviews and expiring audited break-glass are gates.

`REQ-PRIV-001` — `DECISION_REQUIRED`, `BLOCKED_PENDING_DECISION`: before production data, jurisdiction counsel decides controller/processor, lawful basis, minimization, retention/deletion/correction/export, audit exception, transfer/residency, subprocessors and notices for applicable South African, Nigerian, Ghanaian, Ivorian, Senegalese, Cameroonian, East/Southern African and GDPR contexts. Policy, notice, contracts and deployed controls MUST agree.

Data classes include identity/organization/party/supplier/buyer, product/process/BOM/value/invoice, finance/insurance request, declared documents, future files, legal sources, Engine input/output, institution policy/decision/status, shipment, integrity, AI input/output, telemetry, audit and analytics. Each schema MUST specify owner, authority/source, sensitivity, personal/commercial flags, tenant, purposes/basis, collection/validation/storage/encryption/access/sharing/transfers, retention/deletion/correction/export/legal hold/audit and prohibited uses. Raw source, normalized fact, derivation, attestation, institution decision, operational analytics and aggregates remain distinct.

Evidence files/OCR are `DECISION_REQUIRED`; an ADR must cover storage, encryption/key ownership, MIME/size/malware, access/sharing, retention/deletion/legal hold, backup/restore and providers before implementation.

## 11. Negative Requirements

`PROHIBITION PRO-001` — status `PROHIBITED`, phase `NOT_APPLICABLE`: Proviso MUST NOT present AI as law; infer missing facts as verified; silently choose HS; claim institution decisions; collapse eligibility/readiness; produce positive unsupported results; hide stale/contradictory sources; overwrite history; use IDs as access; expose browser secrets; permit cross-tenant/purpose misuse; publish unsupported coverage; promote unreviewed corpus; fork regional schemas; encode institution policy as law; claim synthetic tests as market proof; use opaque ranking/social-worth scoring; or become surveillance infrastructure.

Prevention is typed authority, fail-closed manifest/corpus gates, confirmation, BFF, tenant/consent enforcement, immutable revisions, dual-control promotion and methodology/privacy review. Detection is contract/golden/security/isolation/bundle/replay tests plus audit/anomaly metrics. Any violation blocks release; production violations trigger containment, key/access revocation where applicable, evidence preservation, correction/user remedy and incident review.

## 12. Interoperability, analytics and product surfaces

Open-standard candidates are Trade Record schemas, semantics, authority/provenance/consent, event envelope and conformance; publication/licensing is `DECISION_REQUIRED`. Proprietary candidates include corpus, assurance, workflow mappings, remediation, evidence/outcome/corridor intelligence and integrations.

Analytics may improve preparation/routing/remediation and measure progression, never law or hidden consequential profiles. Publishing comparisons requires minimum cohorts, quality/method disclosure, privacy review and institution response. Product surfaces are exporter multi-party workspace, institutional workspace, Audit, Corridors and integration console; all are `APPROVED_TARGET` and must render error/empty/retry/degraded states, authority/provenance/replay, responsive WCAG 2.2 AA interaction and reviewed localization.

## 13. Logical architecture and migration

Logical capabilities are identity/access, Trade Record, Engine adapter, evidence manifest, orchestration, consent, integration, event/outbox, corpus, audit, notification and analytics. This does not authorize new deployable services/databases; boundary changes require ADR.

Migration is additive: stabilize Engine contracts/date/ownership; introduce versioned Trade Record mapped to cases/evaluations; add profiles and authority; add tenant/consent; add workflows/outbox; pilot outcome return; then cross-institution reuse. Use expand-contract migrations, dual-compatible readers/writers, verified backfill only where lawful, and rollback. Frozen evaluations/dates are never rewritten; legacy remains labeled; API fields/enums/nullability are never silently changed.

## 14. Nonfunctional requirements and quality gates

`REQ-NFR-001` — `DECISION_REQUIRED`, `BLOCKED_PENDING_DECISION`: owners must set measured availability/error, dependency degradation, retry/breaker, queue lag/event delivery, endpoint/assessment/intake/UI/batch/export latency, throughput/concurrency, RPO/RTO/rollback/restore, security remediation/session/token/key rotation, privacy-response SLAs, freshness/duplicate/contradiction/outcome budgets. Existing 10c/100c Engine gates cannot be relaxed.

Fixed gates: 100% required provenance/schema validity for promoted truth; zero unresolved promotion blockers; WCAG 2.2 AA with keyboard/screen-reader/error/320px checks; reviewed English/French for relevant beta; visible missing-key behavior; unit/contract/integration/golden/replay/isolation/idempotency/event/DLQ/AI/privacy/accessibility/localization/load/restore/rollback tests. Current-candidate release evidence includes commit and all application/Engine/API/event/schema/migration/corpus versions, manifest, tests, security/privacy/load/replay/restore/rollback, limitations/debt/decisions and approvals. Historical or other-commit evidence fails.

Every new failure emits structured request-correlated logs, bounded metrics and runbook action. Track freeze, legacy fallback, AI degradation, session/auth, persistence, tenant/consent denial, integration, DLQ, corpus freshness and capacity pressure without sensitive free text.

## 15. Release phases, proof and success metrics

| Phase/proof | Required evidence; stop condition |
|---|---|
| Phase 0 / deterministic truth | exact-candidate fail-closed, freeze/replay, provenance and B01–B10 evidence; stop on integrity failure |
| Private pilot / user agency | low-expertise user creates valid supported record; measured study; no production implication |
| Shadow decisioning | institution compares outputs; no Proviso authority claim |
| Institutional intake | institution accepts baseline without re-entry and returns case ID; stop absent conformance/consent |
| Outcome return | correlated requests/status/decisions reconcile into history |
| Cross-institution reuse | second independent institution reuses authorized fields |
| Marginal-trade viability | measured reduction in minimum economically reviewable size/cost |
| Network compounding | cohort evidence improves preparation/routing, not law |
| Regional repeatability | full Pack reproduced in another node without schema fork |

Every experiment specifies hypothesis, users/institution, corridor/product, sample, baseline/intervention, primary/guardrail measures, consent/data/analysis, thresholds/stopping rule, ethics/operations risks and promotion. Metrics include deterministic/replay/provenance/scope integrity; time to valid record/readiness/intake/decision/clearance; re-entry/clarification/evidence rejection/manual touch; analyst cost/time; progression count/value attributable to Proviso; participants/invitations/profile reuse/institutions/outcomes/cross-use; smaller trades reviewed. Usage never substitutes for truth.

## 16. Risks, decisions and blockers

| ID | Type / owner | Resolution and release effect |
|---|---|---|
| `DR-ID-01` | identity/security / Security+Product | choose canonical roles, IdP/session and limited participation; default deny; blocks beta/production |
| `DR-PRIV-01` | legal/privacy / Privacy+Legal | jurisdiction schedule, basis, retention/residency/transfers; default no production data |
| `DR-AI-01` | AI/security / Security+Privacy | approve provider terms or deterministic-only; blocks public AI |
| `DR-EVID-01` | architecture/privacy / Architecture+Privacy | approve file boundary or manifest-only; blocks files |
| `DR-NFR-01` | operational / Engineering+Product | measured budgets; default gate fail |
| `DR-STD-01` | standards/commercial / Product+Legal | publication/licence/value capture; default unpublished |
| `DR-REG-01` | regulatory / Legal | jurisdiction perimeter decisions; default prohibit regulated activity |

Inherited blockers: `PRD-B01` multi-state outcome (Engineering, beta); `PRD-B02` assessment date (Engineering/Corpus/Legal, beta); `PRD-B03` session/ownership (Security/Engineering, beta); `PRD-B04` privacy/retention (Privacy/Legal, production data); `PRD-B05` AI terms (Security/Privacy, public AI); `PRD-B06` abuse/cost (Security/Engineering, beta); `PRD-B07` mutation idempotency (Engineering, beta); `PRD-B08` reviewed English/French (Product/Legal/Corpus, Francophone beta); `PRD-B09` coverage/legacy inventory (Corpus, claims/deployment); `PRD-B10` monitoring/restore/rollback/SLOs (Engineering, deployment). Each closes only with exact-candidate policy/contract/test/operational evidence.

Catastrophic risks are false readiness, cross-tenant exposure, AI fabrication as authority, corpus corruption, false fraud claims, malicious promotion, political capture, historical rewriting and surveillance. Release blocks until prevention, detection, response, remedy and preservation are tested.

## 17. Acceptance, traceability and definition of done

| Requirement | Domain/contracts | Controls/tests | Proof |
|---|---|---|---|
| `REQ-ENG-001/002` | Engine evaluation/date/snapshot | golden, effective-date, freeze, replay | truth |
| `REQ-PLAT-001` | Trade Record/profile schemas/events/migrations | lifecycle, revision, usability | agency/reuse |
| `REQ-DOM-001/STATE-001` | all objects/state schemas | contract/transition/idempotency | all |
| `REQ-AUTH-001` | authority/assurance/decision | reliance/negative/pass-through | truth/intake |
| `REQ-WF-001` | submission/intake/outcome | conformance/reconciliation | intake/outcome/reuse |
| `REQ-API-001/EVT-001` | APIs/outbox/events | compatibility/idempotency/DLQ | intake/reuse |
| `REQ-AI-001` | assistant/provider adapter | unsafe inference/alignment/degraded | agency |
| `REQ-SEC-001/002` | session/tenant/consent | IDOR/isolation/CSRF/access/export | intake/reuse |
| `REQ-PRIV-001` | all governed data | lifecycle/DPIA/policy-control match | production |
| `REQ-NFR-001` | operations/release manifest | load/security/privacy/restore | all |

Doctrine mapping: agency→`PLAT-001`; authority/non-impersonation→`AUTH-001/WF-001`; canonical regions→`DOM-001`; safe automation→`AI-001`; reuse→`PLAT-001/SEC-002`; open assurance→`DR-STD-01`; outcomes-not-law→`WF-001`; state resilience→`API/EVT-001`. Engine behavior is retained; cases extend to records; readiness embeds without semantic change; year migrates to date; Boolean/confidence aliases deprecate; NIM abstracts; browser ownership is replaced, never layered over.

Done requires approved requirement/decision, code+schemas+migration where applicable, narrow failure tests, docs/runbooks/manifests, security/privacy/corpus review, rollout/rollback, exact-candidate evidence and owner approval. The human, not this PRD, marks gates complete.

## 18. Regulatory perimeter

| Activity | Proviso boundary | Reserved/trigger risk | Default pending counsel |
|---|---|---|---|
| finance readiness | completeness/routing | credit scoring, underwriting, lending | no score/approval/origination |
| integrity signal | inconsistency with remedy | fraud determination/consequential profiling | no adverse action |
| insurer routing | preparation/referral | brokerage/intermediation | no binding/commissioned recommendation |
| certificate readiness | evidence/package preparation | certification authority | no issuance |
| customs readiness | structured preparation | brokerage/representation/filing | no filing/representation |
| analytics | aggregate operations | discriminatory/consequential profiling | minimum cohort/method/privacy review |
| coordination | workflow/status | payment, agency, fiduciary activity | no custody/payment/agency |

`DR-REG-01` requires jurisdiction, activity, user, compensation, authority, human oversight, disclaimer/liability and licence analysis before launch. Product drift into regulated activity is prohibited.

## 19. Economic, operating and corpus capacity

| Unit | Fixed/variable burden | Scaling risk/automation/owner |
|---|---|---|
| Engine/corpus | source acquisition, legal/parser/steward review / change monitoring, reassessment | truth capacity bottleneck; controlled tooling; Corpus+Legal |
| exporter workspace | UX/localization/accessibility / support, AI | onboarding/support; guided deterministic fallback; Product |
| institutional workflow | policy mapping/conformance / cases, support, events | bespoke consulting; templates/adapters; Workflow Owner |
| regional node/Pack | legal/translation/institution setup / source changes, monitoring | maintenance exceeds capacity; promotion cap; Regional+Corpus owner |
| platform operations | security/compliance/hosting / storage/events/inference/support | unit economics and manual intervention; FinOps/Operations |

Each Pack inventory records source count/types/languages, change/review frequency, steward/legal/translation capacity, monitoring/fallback, reassessment and exactly one class: `LOW_CHANGE`, `MODERATE_CHANGE`, `HIGH_CHANGE`, `MANUAL_INTENSIVE`, `INSTITUTION_DEPENDENT`. Promotion cannot exceed demonstrated maintenance capacity. Quantities, margin and staffing are `DECISION_REQUIRED` and validated through measured pilots, time tracking, source inventory and cost allocation.

## 20. Canonical glossary and semantic controls

The owner of Engine terms is the Engineering/Corpus owner; Platform terms the Product owner; institutional terms the named institution; consent/privacy terms the Privacy owner. Schema representations use versioned typed objects/enums named below. Their lifecycle is the corresponding state machine or immutable revision policy.

| Canonical term | Exact meaning; adjacent-term boundary / prohibited ambiguous use |
|---|---|
| Proviso Engine / Platform | deterministic legal evaluator / record and orchestration system; neither is a competent institution |
| Trade Record | canonical append-preserving economic aggregate; not a report, assessment or mutable form |
| Trade Intent / Opportunity | incomplete objective / scoped plausible trade; neither means supported, viable or approved |
| Party Profile / Product-Origin Profile | reusable attributed party truth / versioned product-production-origin truth; neither is transaction truth |
| Corridor Profile | dated advisory and coverage object; not proof of assessment or integration |
| Transaction Instance | facts for one proposed/executed trade; not a reusable profile by default |
| Evidence Manifest | workflow-specific evidence inventory and states; not proof of authenticity or legal success |
| Decision Record | immutable authority-tagged decision envelope; correction creates a successor |
| Transaction Assurance Determination / Trade Assurance Vector | named-workflow preparation determination / its separate typed dimensions; never institutional acceptance or one score |
| legal outcome / determination basis | Engine closed legal result / completeness of legal-factual basis; neither is probability |
| evidence readiness / institutional readiness | required evidence presence/state / preparation for a named institution policy; neither is eligibility or acceptance |
| institution-ready transaction | meets a named versioned intake contract; not approved or accepted |
| institutional intake / acceptance / reuse | institution receives/validates / opens formal workflow without baseline re-entry / second authorized institution consumes fields |
| authoritative source / Engine determination | source-tier fact / deterministic derivation from released corpus; do not call either an institution decision |
| institution-verified / user-declared fact | named institution attestation with method/scope/time / attributed unverified declaration |
| institution policy / decision | versioned institution rule / institution-owned outcome; policy is not universal law |
| human review / advisory output | scoped reviewer conclusion / non-authoritative guidance; neither silently overrides Engine truth |
| supported scope | exact manifest-valid country-direction-product-date-workflow combination; country presence is insufficient |
| coverage tier / Trade Assurance Pack | canonical A/B/C claim / governed corridor×product-family×workflow expansion unit |
| snapshot / replay / provenance | immutable decision/source capture / reconstruction mode / source-transformation-custody chain |
| consent / tenant / participant | purpose-field-recipient-time authorization / organizational isolation boundary / authorized principal; identifier possession is none of these |
| outcome event | source-owned returned workflow fact; cannot mutate historical law |

“Verified” requires verifier, method, scope, time and validity; “approved” and “accepted” require the named competent authority; “ready” requires a named workflow/version; “eligible” means only Engine `legal_outcome=eligible`; “complete” names its dimension; “confidence” is prohibited for legal likelihood; “operational” requires effective official status; “supported” requires the manifest; “integrated” requires conformance-tested exchange and outcome return. Schemas and APIs MUST NOT use these words with another meaning.

# Appendices

## Appendix A — Change-Impact Assessment

Template: change ID/type; governing requirement; value; affected domains/schemas/states/APIs/events; invariants; security/privacy/corpus; migration/compatibility; configuration/flags; observability/runbook; rollback; tests; decisions/dependencies/debt; owner/reviewers/approvers; release blocker and candidate evidence.

## Appendix B — No-Invisible-Debt Ledger

Every entry: debt ID/category/reason; affected invariant; exact compromise; owner; operational risk; repayment trigger/plan/deadline; release restriction; monitoring; status; acceptance record; closure evidence. Anonymous, perpetual or hidden debt is prohibited.

## Appendix C — Repository Ownership and Approval Matrix

| Area | Accountable / required review | Release escalation |
|---|---|---|
| Engine/snapshots/replay | Engineering / Corpus+test owner | Product+Engineering+Corpus |
| corpus/coverage | Corpus / Legal+test owner | Corpus+Legal+Product |
| identity/tenant/consent | Security / Privacy+Engineering | Security+Privacy+Product |
| APIs/events/migrations | Engineering / Security+domain+test | Engineering+release owner |
| AI | AI owner / Security+Privacy+Engine | Security+Privacy+Product |
| workflows/integrations | Workflow owner / institution+Security+Legal | Product+institution owner |
| frontend/accessibility | Product/Design / accessibility+Security | Product+Engineering |
| operations/release | Operations / Security+test+owners | all required ratifiers |

## Appendix D — Implementation Handoff Pack

Ordered epics: (0) close Engine blockers; (1) canonical schemas/state/authority; (2) additive Trade Record migration; (3) identity/tenant/consent; (4) workspace/accessibility/localization; (5) outbox and institutional sandbox; (6) outcome return; (7) cross-institution reuse; (8) promoted regional Pack. Each epic MUST carry referenced requirement status/phase, dependencies/blockers, modules, schema/API/event, ADR/migration, tests, rollout/rollback, evidence and owner before ready.

## Appendix E — Source Reconciliation Register

| Conflict | Resolution |
|---|---|
| continental strategy vs bounded Engine | architecture target; manifest controls release |
| year vs intra-year validity | migrate to `assessment_date`; preserve frozen history |
| Boolean eligibility vs multi-state law | multi-state authoritative; Boolean deprecated alias |
| confidence wording vs deterministic basis | probability prohibited; basis retained |
| readiness vs eligibility/acceptance | separate Vector dimensions and authorities |
| BFF vs public ownership | current partial; redesign before beta |
| declared documents vs file evidence | manifest current; files decision-blocked |
| outcomes as learning vs law | operational learning only; corpus promotion remains governed |
| regional specialization vs canonical model | namespaced extensions; no schema fork |
| strategy partnerships vs adoption | `NO_EXTERNAL_EVIDENCE` until proven |

## Appendix F — Assumption and External Dependency Registers

Assumptions: institutional record acceptance (`A-INST-01`, low, Partnerships); low-expertise guided completion (`A-USER-01`, medium, Product); maintainable/licensable sources (`A-CORPUS-01`, medium, Corpus/Legal); regional canonical fit (`A-TECH-01`, medium, Architecture); lawful transfers (`A-PRIV-01`, low, Privacy); willingness to pay (`A-COM-01`, low, Commercial). Validate respectively through signed intake pilot, usability study, source agreements/capacity audit, conformance prototypes, counsel/DPIA, priced pilot. Each blocks its corresponding proof/release.

Dependencies include legal/tariff publication, government/customs/certificate systems, bank/insurer interfaces, IdP, payment systems, AI/hosting, translation reviewers, institution staff, standards bodies and DFI support. Before use each needs owner, contract/SLA, availability/failure/fallback, exchanged data, security/privacy, exit/substitution and blocked capability. None is guaranteed; manual export is fallback, not integration.

## Appendix G — Regulatory Perimeter and Reliance Matrix

| Output | Issuer / permitted use | Prohibited reliance / remedy |
|---|---|---|
| origin/tariff | Engine / supported preparation | not certificate/customs ruling; reassess/correct source |
| evidence/workflow readiness | Platform / named workflow preparation | not legal success/acceptance; correct manifest/policy |
| institution fact/decision | named institution / stated scope | no wider reuse without consent; institution appeal/correction |
| explanation/corridor intelligence | advisory / navigation | no binding reliance; source/limitation disclosure |
| integrity signal | Proviso/source / human review | not fraud/adverse action; dispute/remedy |

Liability language and jurisdiction-specific reliance are `DR-REG-01`; all outputs expire/supersede by source, fact, policy and validity changes.

## Appendix H — Not Now Register

`NOT_NOW` is prioritization, not status.

| Capability | Status / rationale | Reconsideration trigger |
|---|---|---|
| autonomous underwriting; payment execution; insurance brokerage; autonomous customs filing | `PROHIBITED` absent regulated-product approval | ADR, licence/counsel, controls and owner |
| full KYC infrastructure | `FUTURE_CANDIDATE`; avoid identity scope expansion | approved identity PRD/privacy/security design |
| broad fraud scoring | `PROHIBITED`; authority/discrimination risk | separately approved consequential-profiling governance |
| unrestricted evidence storage | `PROHIBITED`; security/privacy boundary | approved evidence ADR and deployed controls |
| bill-of-lading infrastructure | `FUTURE_CANDIDATE`; not core proof | proven shipment workflow demand |
| unrestricted continental corpus | `PROHIBITED`; unsupported claims/capacity | Pack, promotion and maintenance capacity |
| graph-database migration | `FUTURE_CANDIDATE`; relationship model is technology-neutral | measured need plus ADR/migration/rollback |

## Appendix I — Final implementation-readiness audit

The contract separates current/target, capability/authority/adoption, reusable/transaction/institution truth and all readiness dimensions. It preserves Engine semantics, history and coverage; defines canonical objects/states/APIs/events/errors/idempotency; governs sensitive data, tenancy, consent, corpus, AI, operations, economics and reliance; and ties requirements to tests/proof. Unresolved identity, privacy, regulatory, evidence, provider, standards and numeric-budget choices are explicit decisions with fail-closed defaults. Therefore this draft is ready for ratification and decomposition, but it does not authorize public beta, institutional production, new geography, files, regulated activity or production sensitive-data processing.
