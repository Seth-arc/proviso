# Proviso Change-Impact Ledger

This ledger is append-only. Each entry follows the Proviso Implementation Contract §24. An entry records change impact; it does not approve a decision, accept debt, or prove a release gate.

## CHG-P0-001 — Decision Register and ADR Gates

- **Change ID:** CHG-P0-001
- **Title:** Decision Register and ADR Gates
- **Change type:** Approved requirement implementation
- **Requirement:** Prompt Book P0; Platform PRD §16; AGENTS.md §§14–19; IC §§24–26

- **Affected domain:** Governance, operator approvals, architecture decision records, release gating
- **Affected schemas:** None
- **Affected tables:** None
- **Affected states:** Decision states remain pending; no runtime state changes
- **Affected APIs:** None
- **Affected events:** None
- **Affected pipelines:** None
- **Affected corpus:** None
- **Affected manifests:** None
- **Affected runbooks:** None
- **Affected metrics:** None; DR-NFR-01 requests future operator-supplied budgets without assigning values

- **Authority impact:** Establishes operator-only decision and approval provenance; Codex records no approval
- **Security impact:** Adds decision gates for identity/session, AI provider, evidence files, and production infrastructure
- **Privacy impact:** Adds fail-closed gates for personal data, retention, residency, AI processing, and evidence files
- **Retention impact:** No retention schedule is selected; DR-PRIV-01 remains pending
- **Data residency impact:** No region or provider is selected; DR-PRIV-01 and DR-INFRA-01 remain pending

- **Migration:** None
- **Backfill:** None
- **Compatibility:** Documentation-only local working artifacts; no runtime, API, schema, event, repository, or data compatibility change
- **Observability:** None introduced; operational requirements remain decision-gated
- **Rollback:** Remove only the P0 governance artifacts before operator use; after operator entries exist, supersede append-only rather than deleting history
- **Reconciliation:** IDs and blocker maps must agree across `DECISIONS.md`, ADR-001 through ADR-008, Platform PRD §16, and Prompt Book P0
- **Tests:** Local structural heading/ID checks; negative checks for accepted/approved status, invented dates, and application/package/migration additions. Git diff/status evidence is deferred unless the operator later elects to load these documents into a repository.

- **Assumptions:** Documentary greenfield; baseline documents are user-owned; safe defaults are reversible controls and not approvals
- **Decisions:** DR-ID-01, DR-PRIV-01, DR-AI-01, DR-EVID-01, DR-NFR-01, DR-FRAME-01, DR-LIC-01, and DR-INFRA-01 are PENDING OPERATOR ENTRY
- **Dependencies:** Operator review; applicable Security/Privacy, Legal/Corpus, Product, Engineering, and Release owner review. Repository loading is intentionally out of scope for this step.
- **Owners:** PENDING OPERATOR ENTRY
- **Approvers:** PENDING OPERATOR ENTRY
- **Release phase:** Pre-Milestone A governance
- **Release blockers:** Decision-specific blocker maps remain pending. These artifacts are intentionally local and ignored for this step; no commit or repository-loading claim is required. If later loaded into a repository, the operator must run the Prompt Book's Git-based verification before accepting that separate repository change.

### Debt

No debt is accepted or proposed by CHG-P0-001.
