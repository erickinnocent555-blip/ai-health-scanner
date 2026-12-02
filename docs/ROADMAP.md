# AI Health Scanner — Development Roadmap

See [Technical Design](TECHNICAL_DESIGN.md) for the proposed architecture, data flows, security controls and implementation boundaries.

## Sprint 1: Public research prototype
- [x] Founder-controlled repository verified
- [x] First-launch English/Kiswahili language choice
- [x] Optional symptom questions with skip path
- [x] Experimental camera PPG interface
- [x] Manual lab-value interface without diagnosis
- [x] Product scope and safety limitations documented
- [x] Technical architecture proposal documented
- [ ] Verify GitHub Pages HTTPS camera access on target Android devices

## Sprint 2: Application foundation
- [ ] Accessibility and responsive UI tests
- [ ] Explicit units, provenance, dates and laboratory reference ranges
- [ ] Consent and privacy notice before processing personal health data
- [ ] Secure local export/import for user-controlled test data
- [ ] Automated tests and dependency review
- [ ] Select Android Kotlin/Jetpack Compose and web TypeScript/React implementation foundations

## Sprint 3: Identity and secure records
- [ ] Account lifecycle and secure recovery
- [ ] Android BiometricPrompt re-authentication and passkeys where supported
- [ ] Website WebAuthn/passkeys where supported
- [ ] Backend API, role-based access, consent records and audit trail
- [ ] Encrypted health-record storage and user-controlled export

## Sprint 4: Medical data handling
- [ ] Structured CBC, biochemistry and genotype data model with provenance
- [ ] Lab report upload, OCR draft and human verification
- [ ] Clinician-reviewed educational explanations
- [ ] Pilot one laboratory integration in a sandbox
- [ ] Handle amended reports, duplicate results and patient matching safely

## Sprint 5: Research and validation
- [ ] Define fingerprint research question and protocol separately from authentication
- [ ] Obtain ethics approval, legal review and explicit research consent before collecting samples
- [ ] Select legally usable, representative datasets
- [ ] Define intended use and evaluation protocol
- [ ] Evaluate sensitivity, specificity, calibration, uncertainty and subgroup performance
- [ ] Independent clinical review and appropriate prospective validation
- [ ] Assess Tanzanian privacy and medical-device requirements

## Sprint 6: Deployment and business
- [ ] Complete data protection impact assessment and threat model
- [ ] Select secure hosting, data governance and retention approach
- [ ] Conduct supervised pilot only within approved scope
- [ ] Validate customer demand and costs before pricing
