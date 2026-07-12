# ADR-004 — Evidence Boundary

- **ID:** DR-EVID-01
- **Title:** Manifest-only evidence and future file boundary
- **Status:** PENDING OPERATOR ENTRY

## Context

Declared document-type inventory is distinct from raw evidence-file handling. Upload, storage, OCR, scanning, extraction, comparison, and verification introduce a new architecture plus security, privacy, retention, legal-hold, backup, and provider boundary.

## Constraints

The safe default is manifest-only. No implementation may imply that a declared document was received, verified, or accepted. Raw evidence must not enter corpus, logs, events, or generic metadata. Any future file capability requires a separately approved design.

## Options considered

1. Safe default: manifest-only evidence declarations.
2. Approved references to documents held by another system, using bounded metadata.
3. A future Proviso-managed evidence service covering storage, encryption/key ownership, MIME/size validation, malware scanning, access/sharing, retention/deletion/legal hold, backup/restore, and providers.

## Decision

PENDING OPERATOR ENTRY

## Consequences

Raw file storage, upload, OCR, scanning, extraction, comparison, and verification remain out of scope. Manifest-based readiness must remain distinct from evidence receipt, verification, institutional acceptance, and legal eligibility.

## Rejected alternatives

PENDING OPERATOR ENTRY

## Migration impact

No file schema, store, processor, or migration is authorized. A future design must add versioned contracts without changing historical manifest meaning.

## Rollback

Disable file intake and processing, preserve manifest truth, revoke file access, and follow the approved deletion/legal-hold procedure. Never relabel declarations as verified evidence.

## Security impact

The default avoids an unapproved malware/content-type, encryption-key, file-access, sharing, backup, and exfiltration surface.

## Privacy impact

The default avoids collecting document contents and embedded personal/commercial data. A future design requires purpose, minimization, retention, deletion, sharing, transfer, and data-subject controls.

## Operational impact

No file service, scanner, OCR provider, storage provider, restore process, or file-support workflow is introduced.

## Continental-scale consequence

The manifest model should remain portable and institution-neutral. Future file handling must use canonical governed contracts without regional forks or implied institutional acceptance.

## Review trigger

Any proposal to upload, store, reference, scan, extract, compare, verify, share, retain, delete, or place legal hold on raw evidence files.

## Owners

- **Accountable owner roles:** PENDING OPERATOR ENTRY
- **Required reviewer roles:** PENDING OPERATOR ENTRY

## Dated operator approval

- **Operator decision:** PENDING OPERATOR ENTRY
- **Approved by:** PENDING OPERATOR ENTRY
- **Approval date:** PENDING OPERATOR ENTRY
- **Approval evidence:** PENDING OPERATOR ENTRY
