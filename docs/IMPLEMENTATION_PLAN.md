# AI Health Scanner — Parallel Implementation Plan

See the [Clinical Product Blueprint](CLINICAL_PRODUCT_BLUEPRINT.md), [Technical Design](TECHNICAL_DESIGN.md), [Product Scope](PRODUCT_SCOPE.md) and [Roadmap](ROADMAP.md).

## Product direction
Build a Tanzania-first, bilingual digital health assistant for health literacy, structured health histories, safe care navigation, verified laboratory-result understanding and continuity of care. It must not impersonate a doctor or replace professional assessment.

## Recommended technical foundation
- Backend API: FastAPI (Python), PostgreSQL, versioned REST endpoints.
- Android: Kotlin, Jetpack Compose, CameraX, AndroidX BiometricPrompt.
- Website: retain the working static prototype while gradually migrating to a responsive TypeScript/React application.
- Knowledge layer: clinician-reviewed, versioned content with references and review dates.
- File storage: encrypted object storage with short-lived access links, after security review.
- Development/test data: synthetic only.
- AI pattern: deterministic safety/workflow layer + retrieval from approved clinical content + language model for explanation/translation. Do not rely on an unconstrained chatbot as the clinical safety layer.

## Parallel workstreams

### A — Product, clinical governance and community
1. Define intended use, target users, exclusions and risk tier for each feature.
2. Co-design symptom history and health education with Tanzanian clinicians, pharmacists, laboratory scientists and community representatives.
3. Create a Kiswahili/English content review and update process.
4. Define red-flag escalation and local referral pathways with qualified providers.
5. Establish clinical safety lead, incident reporting, feature rollback and post-release monitoring.
6. Measure comprehension, safe care navigation, access equity and safety outcomes.

### B — Backend and data
1. Maintain the FastAPI health endpoint scaffold.
2. Define versioned API contracts for identity, consent, health records, reports and audit.
3. Add PostgreSQL schema/migrations using synthetic fixtures.
4. Implement authentication, account recovery, least-privilege roles and session revocation.
5. Add purpose-specific consent, access logs and data rights workflows.
6. Add report metadata, secure upload sessions and OCR draft pipeline.
7. Add human verification, provenance, corrections and audit trail.
8. Integrate partner labs only after contract, patient matching and sandbox testing.

### C — Website
1. Preserve the currently deployed prototype.
2. Improve accessibility, responsive layout, low-bandwidth performance and clear safety messaging.
3. Build public health education pages with reviewed references and review dates.
4. Build structured symptom history with unknown/not answered states.
5. Add user-controlled profile, allergies, medicines and health timeline after secure backend is ready.
6. Add shareable clinician summary.
7. Add WebAuthn/passkeys without collecting fingerprint images or templates.
8. Add report upload only after backend authorization, encryption and audit controls exist.

### D — Android
1. Create Kotlin/Compose app shell with English/Kiswahili.
2. Implement CameraX preview and torch capability checks on physical devices.
3. Add Android BiometricPrompt for local re-authentication; never expect raw fingerprint data.
4. Implement secure account/session handling after backend contracts are stable.
5. Support camera, file picker and accessible report upload workflow.
6. Add offline-safe drafts only with secure local storage and clear sync status.
7. Test on affordable Android devices, varied screen sizes and limited connectivity.

### E — Laboratory, records and clinical AI
1. Define canonical result schema preserving original lab wording, units, methods, specimen and reference intervals.
2. Build PDF/image report upload and OCR draft extraction; never auto-trust OCR.
3. Require user or authorised professional confirmation against the original report.
4. Explain verified CBC/biochemistry results using clinician-reviewed rules.
5. Capture genotype only from an appropriate laboratory report or verified partner integration.
6. Build longitudinal trends with source and timestamp.
7. Develop symptom navigation only from clinician-authored pathways and validate it before public clinical claims.
8. Add AI explanations grounded in approved sources, with abstention, uncertainty and citations.
9. No disease probabilities or treatment recommendations until clinically validated and appropriately cleared.

### F — Fingerprint research (separate and later)
1. Keep biometric login entirely separate from research collection.
2. Define a scientifically meaningful research question and protocol.
3. Obtain ethics approval, legal review and explicit optional research consent before collecting samples.
4. Minimise raw biometric retention; separate pseudonymous research records and restrict access.
5. Do not claim fingerprint patterns reveal genotype or disease without robust independent evidence.

## First milestone acceptance criteria
- Website prototype remains available and bilingual.
- Backend health endpoint is documented and locally runnable.
- Android app shell project is created and can be tested on a physical device.
- Clinical product blueprint and intended-use boundaries are documented.
- No real patient data, reports, fingerprints, genetic data, credentials or secrets are committed.
- No unsupported diagnosis, clinical measurement or accuracy claims are shown.

## Not yet implemented
Secure accounts, PostgreSQL persistence, report upload/OCR, verified laboratory workflows, partner integrations, clinical triage, retrieval-grounded AI, Android app code, fingerprint research and production hosting.

## Deployment and regulatory gate
Do not process real patient data or market clinical functions until the privacy impact assessment, threat model, legal review, quality processes, clinical validation and applicable TMDA assessment/clearance have been completed.