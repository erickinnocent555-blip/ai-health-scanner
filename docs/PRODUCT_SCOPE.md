# AI Health Scanner — Product Scope
## Product vision
AI Health Scanner is a Tanzania-first, bilingual (Kiswahili/English) digital health assistant designed to improve health literacy, help people organise their health information, support safer care navigation and make clinical conversations more productive. It is not intended to impersonate a doctor or replace health professionals.

The detailed clinical vision and safety model are in [Clinical Product Blueprint](CLINICAL_PRODUCT_BLUEPRINT.md).

## Intended users
- Members of the public and families
- Patients who want to understand and organise their health information
- Doctors, nurses, pharmacists and other qualified health professionals (future professional workflows)
- Medical and pharmacy students (clearly separated educational features)
- Laboratories and healthcare institutions (future integrations)
- Researchers, only under approved research protocols

## Core product capabilities
1. Bilingual health education with reviewed sources and clear update dates.
2. Structured symptom history and clinically governed urgency signposting.
3. User-controlled health profile: allergies, medicines, history and relevant context.
4. Laboratory report upload, draft extraction, human verification and plain-language explanation.
5. Genotype record support sourced only from appropriate laboratory reports or verified laboratory integrations.
6. Vital-sign tracking from suitable validated devices, with source, units and timestamps.
7. Longitudinal health timeline and exportable clinician-ready summary.
8. Later: medication companion, appointment preparation, clinician portal and laboratory partner integrations.
9. Separate fingerprint research workstream, subject to ethics approval, lawful basis, consent and validation.

## Current prototype
- English/Kiswahili language selection
- Optional symptom questions
- Experimental fingertip camera PPG signal collection
- Manual vital-sign, CBC and biochemistry entry
- Basic report summary that repeats entered values only
- Safety notices and measurement limitations

## Not implemented
- Secure user accounts, authentication or cloud patient records
- Backend persistence or PostgreSQL integration
- Report upload, OCR and human verification
- Laboratory partner APIs
- Clinically validated symptom triage or diagnosis
- Validated disease probability models
- Clinical-grade camera measurement
- Fingerprint data collection or fingerprint-to-genotype research
- Medication interaction decision support
- Clinician portal or production deployment

## Clinical safety requirements
1. A clinician-governed red-flag screen must precede routine symptom guidance.
2. Missing or unknown information must never be treated as normal or negative.
3. Every measurement/result must retain source, method, unit, date and verification status.
4. OCR results remain drafts until checked against the original report.
5. Genotype is never inferred from fingerprints, appearance, camera signals or symptoms.
6. Camera PPG remains experimental and non-clinical until validated for a defined intended use.
7. No unsupported diagnosis, disease probability, treatment recommendation or fabricated confidence score.
8. Show uncertainty, limitations, source references and escalation advice.
9. Maintain clinician review, version control, incident reporting and a feature-disable mechanism.
10. Complete clinical, privacy, security, research ethics and applicable regulatory review before clinical deployment.

## Tanzania-first social impact
- Improve understanding of health and laboratory information in Kiswahili and English.
- Support appropriate care-seeking and referral, not replace local services.
- Design for affordable Android devices, low bandwidth and accessibility.
- Co-design with patients, communities and Tanzanian health professionals.
- Measure comprehension, safe escalation, usability, access equity and safety incidents rather than downloads alone.

## Data protection
Health, genetic and biometric data are sensitive. Apply purpose-specific consent, data minimisation, retention limits, encryption, least-privilege access, audit logs, access/correction/export/deletion workflows and legal review under applicable Tanzanian requirements. Research consent must be separate from ordinary product use. Do not commit real patient data, report images, fingerprints, credentials or secrets to GitHub.

## Product positioning
Use the phrase "digital health assistant" or "AI-powered health information and care-navigation assistant". Do not market it as a doctor, diagnostic device or clinically validated scanner unless the relevant intended use has been validated and cleared through the applicable pathway.
