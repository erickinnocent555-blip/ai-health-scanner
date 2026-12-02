# AI Health Scanner — Parallel Implementation Plan

## Recommended foundation
- Backend API: FastAPI (Python), PostgreSQL.
- Android: Kotlin, Jetpack Compose, CameraX, AndroidX BiometricPrompt.
- Website: retain current static prototype while preparing a gradual TypeScript/React migration.
- File storage: encrypted object storage with short-lived access links after security review.
- Development/test data: synthetic only.

## Why this approach
FastAPI and PostgreSQL are portable and keep the core business logic under project ownership. Avoid tying clinical workflows to a single vendor. A managed PostgreSQL service may be used temporarily for non-sensitive development data, but production hosting and data location must be selected only after a Tanzania-specific privacy, security and legal assessment.

## Workstreams running in parallel

### Workstream A — Backend
1. Create API scaffold and health endpoint.
2. Define authentication, consent and audit contracts.
3. Add PostgreSQL migrations and test fixtures using synthetic records.
4. Implement secure account and session lifecycle.
5. Add laboratory report metadata and human verification workflow.
6. Add partner laboratory sandbox integration.

### Workstream B — Website
1. Preserve the existing GitHub Pages prototype.
2. Add accessibility and responsive tests.
3. Separate UI logic from data handling.
4. Add API client only after backend contracts are stable.
5. Add passkeys/WebAuthn without attempting to read fingerprint data.
6. Add secure report upload only after backend security controls exist.

### Workstream C — Android
1. Create native Kotlin/Compose app shell.
2. Add English/Kiswahili language switching.
3. Add CameraX preview and device-tested torch support.
4. Add BiometricPrompt for local re-authentication.
5. Connect to the versioned API after authentication and security review.
6. Add laboratory report workflow.

### Workstream D — clinical safety and governance
1. Define intended use for every feature.
2. Keep camera PPG experimental and non-clinical.
3. Genotype must come from verified lab reports or validated lab integration.
4. Keep fingerprint research separate from authentication and ordinary health records.
5. Obtain ethics approval and explicit research consent before collecting research samples.
6. Validate any clinical AI model before showing diagnostic probabilities or treatment recommendations.

## Definition of done for the first milestone
- Backend /health responds in local development.
- Existing website remains available.
- Android project direction and security boundaries are documented.
- No patient information, secrets or biometric data are committed.
- No feature is described as clinically validated unless evidence supports that claim.

## Not yet implemented
Authentication, PostgreSQL persistence, report upload/OCR, genotype interpretation, lab integrations, fingerprint research, AI diagnosis and production hosting.
