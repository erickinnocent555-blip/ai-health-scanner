# AI Health Scanner — Technical Design (Draft v1)

## 1. Product decision record

- Platforms: Android application + responsive website.
- Languages: English and Kiswahili; language choice is available before account creation.
- Fingerprint: authentication to unlock an account/records and a separately governed research workstream. Fingerprint data is never used as a proxy for blood genotype or diagnosis.
- Genotype: accept verified laboratory reports and, later, integrate with partner laboratories through secure APIs.
- Initial market: Tanzania. Expansion requires country-specific privacy, clinical and regulatory review.

## 2. Critical capability boundary

A phone fingerprint sensor is an authenticator, not a genetic analyser. Android biometric APIs return an authentication outcome; they do not provide the app with a fingerprint image or reusable fingerprint template. Website passkeys/WebAuthn similarly perform user verification locally and do not disclose the biometric sample to the website.

Therefore:
- Authentication can protect access to the user's health records.
- Fingerprint research is an opt-in research programme with its own protocol, consent, ethics approval and validation. It must not produce genotype labels, disease probabilities or clinical advice unless a specific claim has been independently demonstrated and approved.
- Hb genotype is sourced from a laboratory test/report or a verified laboratory integration. Preserve the exact reported result and method; do not infer it from a fingerprint or camera.
- Camera PPG and other camera measurements remain experimental until clinically validated for a precisely defined intended use.

## 3. Proposed architecture

### Client applications

**Android**
- Kotlin + Jetpack Compose.
- CameraX for camera preview, image capture and torch control.
- AndroidX Biometric BiometricPrompt for biometric re-authentication; Credential Manager for sign-in/passkeys where appropriate.
- Encrypted local storage for short-lived drafts and tokens; never store raw biometric templates.
- Camera permissions and torch capability are checked at runtime; show a clear unsupported-device state.

**Website**
- TypeScript + React (or a lightweight equivalent) with responsive layouts.
- WebAuthn/passkeys for sign-in or step-up authentication on supported devices.
- Browser camera access only for supported, consented experiments; torch support is feature-detected and never assumed.
- Do not attempt to capture or extract fingerprint sensor data through the website.

### Backend (when accounts and synchronisation are introduced)
- HTTPS API with versioned endpoints under /api/v1.
- Modular service boundary: identity/access, user consent, health records, laboratory reports, research, audit.
- PostgreSQL for structured records and consent/audit metadata.
- Encrypted object storage for uploaded reports; short-lived signed upload/download URLs.
- Background worker for OCR/extraction. Extracted values remain unverified until the user or an authorised reviewer confirms them.
- Keep research datasets logically and access-control separated from operational patient records.
- Do not put secrets, patient data, report images or biometric material in the public GitHub repository.

A practical first backend can be a single modular service (for example FastAPI or a comparable maintained framework) rather than premature microservices. Select hosting only after a threat model, data-residency review and cost assessment.

## 4. Main modules and data flows

### A. Identity and fingerprint authentication
1. User creates an account using a verified sign-in method.
2. User may enable a passkey/biometric re-authentication on their device.
3. Android calls BiometricPrompt; website uses WebAuthn/passkeys.
4. Device verifies locally and returns a cryptographic authentication result.
5. Backend authorises access using session/token policy and role-based permissions.
6. Provide PIN/password/recovery fallback and session revocation.

The server stores public-key credential metadata for passkeys, not fingerprint images/templates. Authentication is not identity proofing by itself; account recovery and high-risk changes need additional checks.

### B. Fingerprint research (separate from login)
1. Display a distinct research information sheet and obtain explicit, optional consent.
2. Confirm ethics approval and legal basis before collecting any fingerprint images or derived features.
3. Define the research question, sampling plan, data dictionary, controls, exclusion criteria and pre-registered analysis.
4. Store research identifiers separately from direct identity details; restrict access and log every access.
5. Prefer not to retain raw fingerprint images. If scientifically necessary, justify retention, encrypt them, restrict access, set a deletion schedule and document the risk.
6. Analyse only under an approved protocol. Publish aggregate results with uncertainty and limitations.
7. No operational clinical output until independent replication, representative validation and regulatory review.

Fingerprint patterns are not established substitutes for haemoglobin testing. Any proposed association with genotype is a research hypothesis, not a product feature or clinical result.

### C. Genotype and laboratory reports

**Upload path**
1. User uploads a report (PDF/image) and confirms ownership/consent.
2. Malware/type/size checks; encrypt object at rest.
3. OCR extracts candidate fields into a review screen.
4. User or authorised reviewer verifies patient identity, sample date, test method and exact result against the source report.
5. Save both the original source reference and verified structured result with provenance.
6. Display a plain-language explanation and advise clinical follow-up where appropriate.

**Partner laboratory path**
- Use authenticated, encrypted APIs; partner-specific credentials and scopes.
- Map each partner's test codes/results into a canonical model while preserving the original code and wording.
- Verify patient matching using a consented, robust identifier workflow; never match by name alone.
- Record laboratory identity, specimen ID, sample date, method, result, units/reference data where applicable, verification status and timestamp.
- Handle corrections, amended reports, duplicate results and revocation.

Do not assume every laboratory uses the same genotype panel or terminology. Preserve results such as HbAA, HbAS, HbSS, HbSC or other report-specific findings exactly as reported, with interpretation reviewed by qualified professionals.

### D. Health records and measurements
- Record source (self-entered, device, laboratory, clinician), date/time, units, method and verification status for every value.
- Never silently convert a missing value into a normal result.
- Separate measured values from user-reported symptoms and AI-generated educational explanations.
- Manual vital-sign and CBC/biochemistry entry is data capture only; it does not validate the measurement or diagnose disease.

### E. AI explanation layer
- Phase 1: deterministic explanations of verified lab values using clinician-reviewed content and explicit reference intervals supplied by the relevant laboratory.
- Phase 2: symptom education and triage support only after clinical governance and validation.
- Do not output disease percentages until the relevant model has representative clinical validation, calibration, subgroup evaluation and independent review.
- Always show uncertainty, source data, date, limitations and emergency escalation instructions. Do not prescribe treatment or replace a clinician.

## 5. Initial data model (conceptual)

- User: internal ID, account status, language preference, timestamps.
- Credential: user ID, credential public key/provider metadata, created/revoked timestamps. No biometric sample.
- Consent: user ID, purpose, version, decision, timestamp, withdrawal timestamp.
- HealthRecord: user ID, record type, value, unit, source, measured_at, verification status.
- LabReport: user ID, encrypted object reference, laboratory, specimen date/ID, report status, uploaded_at.
- LabResult: report ID, original test name/code/result, normalized code/result, unit, method, reference interval, verification status, reviewer, reviewed_at.
- ResearchParticipant: pseudonymous research ID, consent reference, protocol/version, eligibility.
- FingerprintResearchSample: research ID, sample reference or derived features, capture metadata, retention/deletion status. Raw sample only if approved and necessary.
- AuditEvent: actor, action, resource, timestamp, purpose, outcome.

Use least-privilege access, tenant separation where needed, encryption in transit/at rest, key rotation, backups, retention limits and auditable deletion workflows.

## 6. Security, privacy and governance gates

- Treat health, genetic and biometric information as highly sensitive. Tanzania's Personal Data Protection Act explicitly includes fingerprints and blood type as personal data and identifies genetic and biometric data as sensitive personal data.
- Obtain specialist Tanzanian legal advice on controller/processor obligations, registration, lawful basis/consent, cross-border transfers, retention and breach response before processing real users' data.
- Conduct a Data Protection Impact Assessment and threat model before collecting fingerprints, genetic reports or health records.
- Use explicit purpose-specific consent; research consent must be separate from core app terms and must not be a condition of using ordinary health-record features.
- Provide access, correction, export and deletion request workflows, subject to applicable legal retention duties.
- Apply role-based access, multi-factor/step-up authentication for sensitive actions, audit logs and staff confidentiality controls.
- No real patient data in test environments; use synthetic or properly de-identified test data.
- Complete clinical safety review and applicable Tanzanian regulatory assessment before making diagnostic or medical-device claims.

## 7. API outline (illustrative, not yet implemented)

- POST /api/v1/auth/register
- POST /api/v1/auth/passkeys/options
- POST /api/v1/auth/passkeys/verify
- GET /api/v1/me
- POST /api/v1/consents
- GET /api/v1/health-records
- POST /api/v1/lab-reports/upload-session
- POST /api/v1/lab-reports/{id}/confirm-extraction
- GET /api/v1/lab-reports/{id}
- POST /api/v1/lab-integrations/{partner}/results (partner-authenticated)
- Research endpoints must be separately permissioned and remain disabled until ethics/legal approval.

## 8. Delivery sequence

1. Prototype hardening: accessibility, responsive tests, camera capability messaging, units/provenance, safety copy.
2. Identity foundation: account lifecycle, passkeys/Android biometric re-authentication, recovery and session security; no health data sync yet.
3. Health record foundation: consent, encrypted storage, manual records and user-controlled export.
4. Laboratory workflow: report upload, OCR draft, human verification, genotype result provenance.
5. Partner integration: sandbox with one laboratory, test mapping, patient matching and audit.
6. Research governance: protocol, ethics approval, privacy impact assessment and secure isolated research environment before collecting fingerprint research samples.
7. Clinical AI: only after intended-use definition, representative datasets, independent validation, calibration and regulatory review.

## 9. Official technical references

- Android BiometricPrompt: https://developer.android.com/reference/androidx/biometric/BiometricPrompt
- Android biometric authentication guide: https://developer.android.com/identity/sign-in/biometric-auth
- Android CameraX torch control: https://developer.android.com/media/camera/camerax/configuration
- WebAuthn biometric privacy model: https://www.w3.org/TR/webauthn-3/
- Tanzania Personal Data Protection Act: https://pdpc.go.tz/documents/3/PERSONAL_DATA_PROTECTION_ACT_2022.pdf

---
**Status:** architecture proposal only. The backend, authentication, laboratory integrations, fingerprint research and clinical AI described here are not yet implemented.
