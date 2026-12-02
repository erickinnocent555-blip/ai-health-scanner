# AI Health Scanner — Product and Delivery Roadmap

See [Clinical Product Blueprint](CLINICAL_PRODUCT_BLUEPRINT.md), [Technical Design](TECHNICAL_DESIGN.md) and [Implementation Plan](IMPLEMENTATION_PLAN.md).

## Phase 0 — Product foundation
- [x] Repository and public prototype established
- [x] Bilingual prototype and optional symptom questions
- [x] Manual health/lab data capture without diagnosis
- [x] Technical architecture proposal
- [x] Clinical product blueprint and safety model
- [ ] Review product scope with Tanzanian clinicians, pharmacists, lab scientists and community representatives
- [ ] Define intended use and excluded use for every planned feature

## Phase 1 — Responsible public information MVP
- [x] Create professional bilingual public dashboard shell and navigation
- [ ] Build reviewed Kiswahili/English health education library with source and review date
- [x] Add local symptom-history note builder (not diagnostic; no server storage)
- [ ] Redesign symptom history flow with clear unknown/not answered options
- [ ] Add clinically reviewed emergency warning-sign and care-navigation content
- [ ] Add user-controlled health profile and medication/allergy list
- [ ] Add printable/shareable health summary
- [ ] Accessibility, low-bandwidth and low-cost Android usability testing
- [ ] Clinical content governance and review process

## Phase 2 — Platform and privacy foundation
- [ ] Android Kotlin/Compose application shell
- [ ] Website responsive application shell
- [ ] FastAPI backend and PostgreSQL migrations
- [ ] Authentication, account recovery, passkeys and Android biometric re-authentication
- [ ] Consent, privacy notice, audit events and user data rights workflows
- [ ] Threat model, privacy impact assessment and security testing
- [ ] Select production hosting only after legal/data-location review

## Phase 3 — Laboratory and longitudinal records
- [ ] Structured health record and measurement provenance model
- [ ] Secure report upload and OCR draft extraction
- [ ] Human verification against original report
- [ ] CBC and biochemistry explanations using clinician-reviewed rules
- [ ] Genotype result capture with method, laboratory and specimen provenance
- [ ] Laboratory sandbox integration and partner agreements
- [ ] Trend charts and clinician-ready export

## Phase 4 — Clinically governed symptom navigation
- [ ] Define narrow intended-use populations and settings
- [ ] Develop clinician-authored triage pathways and red-flag rules
- [ ] Retrospective testing followed by appropriate prospective validation
- [ ] Evaluate sensitivity, specificity, false reassurance, over-triage and subgroup performance
- [ ] Establish clinical oversight, incident reporting and post-release monitoring
- [ ] Obtain relevant regulatory assessment/clearance before medical claims

## Phase 5 — Research and advanced AI
- [ ] Fingerprint research question, protocol and ethics approval
- [ ] Separate research consent, identifiers, dataset and access control
- [ ] No fingerprint-to-genotype claims without robust independent evidence
- [ ] Retrieval-grounded AI explanation layer using approved sources
- [ ] Validate language quality, factual accuracy, uncertainty and safety in Kiswahili and English
- [ ] Model versioning, monitoring, rollback and independent evaluation
- [ ] Clinical AI device pathway assessment where intended purpose requires it

## Phase 6 — Partnerships and social impact
- [ ] Pilot with willing health facilities, pharmacies, laboratories and universities
- [ ] Referral pathway agreements and professional escalation process
- [ ] Community co-design and accessibility programme
- [ ] Measure comprehension, appropriate referral, user trust and safety outcomes
- [ ] Expand beyond Tanzania only after country-specific adaptation and approval

## Release gates
No real patient data before privacy/security controls are approved. No research fingerprint samples before ethics and legal approval. No diagnosis, treatment or clinical performance claims before appropriate clinical validation and regulatory assessment.
