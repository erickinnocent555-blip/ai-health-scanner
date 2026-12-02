# AI Health Scanner — Professional MVP and User Experience Design

**Status:** Product specification for the first responsible MVP. This is a design proposal, not a claim that the listed functions are already implemented or clinically validated.

## 1. Product direction

AI Health Scanner is a Tanzania-first, bilingual (Kiswahili/English) digital health platform for everyone: members of the public, families, people managing health conditions, and qualified healthcare professionals.

Product promise: help people understand health information, organise health records, monitor trends, recognise when they should seek care, and communicate more effectively with healthcare professionals.

The platform is a digital health assistant, not a replacement for a doctor, nurse, pharmacist, laboratory or emergency service.

## 2. MVP principles

1. Public-first: useful educational and navigation features are available to the general public.
2. Role-based access: each account receives only the permissions required for its role.
3. Patient ownership: users control sharing of their health records and can revoke access where legally possible.
4. Bilingual by design: Kiswahili and English across onboarding, navigation, content and AI explanations.
5. Evidence before claims: distinguish educational guidance, user-entered data, device readings, verified laboratory results and clinician-confirmed information.
6. Safety before automation: urgent warning signs and uncertainty are handled before routine AI explanations.
7. Low-bandwidth and Android-first usability, while maintaining a responsive website.
8. Privacy by default: collect the minimum data required and do not use real patient data in development.

## 3. User roles and permissions

### A. Guest / public visitor
Purpose: learn and explore without creating an account.
- Browse reviewed public health education.
- Use general health explainers.
- View how the service works and its limitations.
- See emergency guidance.
- Cannot save personal health records or access another person's information.

### B. Registered individual
Purpose: personal health literacy and record organisation.
- Maintain their own profile and health timeline.
- Enter symptoms, allergies, medicines and relevant health history.
- Enter measurements with source, units and date.
- Upload their own laboratory report when secure upload is released.
- View AI explanations and uncertainty notices.
- Export a clinician-ready summary.
- Control consent and authorised sharing.

### C. Family caregiver / delegate
Purpose: support another person with their permission.
- Manage a linked dependent profile only with appropriate authority and consent.
- Access only the specific records and actions granted.
- See when access was granted and revoke it where permitted.
- Special safeguards for children and adults who cannot provide consent; legal authority and local requirements must be checked.
- No automatic access merely because two people share a device, phone number or family relationship.

### D. Healthcare professional
Purpose: support a professional relationship, not browse public users.
- Professional account verification and role-specific approval before access.
- View a patient's shared summary only after valid patient authorisation or another lawful basis.
- Review submitted symptom history and verified records.
- Add a professional note or correction with author, timestamp and provenance.
- Provide follow-up instructions within professional scope.
- No unrestricted search of patient records and no silent alteration of patient-entered data.

### E. Laboratory professional / laboratory organisation
Purpose: return authentic laboratory results securely.
- Organisation and staff verification.
- Submit results through a partner API or approved portal.
- Preserve original test names, codes, units, method, specimen date and report identifier.
- Amend or correct results with a traceable audit history.
- Cannot view unrelated patient records.

### F. Platform administrator / clinical safety reviewer
Purpose: operate the service safely.
- Manage accounts, roles, content versions and security incidents.
- Clinical content reviewers approve health education and triage content.
- Administrators cannot casually browse patient records; exceptional support access requires a documented purpose, restricted permission and audit event.
- Separate technical administration from clinical decision-making.

### G. Research participant (future, optional)
Purpose: participate in an approved research study.
- Separate information sheet and explicit study-specific consent.
- Separate research identifier and data store.
- Participation is optional and not required to use the health assistant.
- Fingerprint research remains disabled until ethics approval, legal review and protocol-specific safeguards exist.
- Authentication biometrics are never exposed to the research module.

## 4. Dashboard design

### Public landing dashboard
Primary actions:
- Ask a general health question.
- Explore health topics.
- Learn when to seek urgent help.
- Select Kiswahili or English.
- Sign in or create an account.

Do not require registration to read basic health education.

### Individual / patient dashboard
Top area:
- Greeting and language switch.
- Clear safety notice and emergency help access.
- Health profile completeness indicator, without shaming or pressuring users.

Main cards:
1. Ask AI Health Assistant.
2. Check symptoms / prepare a symptom history.
3. My health records.
4. Laboratory results.
5. Vitals and health trends.
6. Medicines and allergies.
7. Prepare a visit / share health summary.

Recent activity:
- Recent user-entered readings.
- Recent uploaded reports and their verification state.
- Shared-access activity.
- Upcoming user-created reminders, when that feature is released.

### Caregiver dashboard
- List of profiles the caregiver is authorised to support.
- Clear indication of whose record is currently open.
- Permission scope and expiry.
- Recent updates only for linked profiles.
- No cross-profile mixing.

### Healthcare professional workspace
- Patient-shared cases and pending review queue.
- Patient identity and consent context.
- Timeline of user-reported history and verified results.
- Review and annotate submitted information.
- Generate a professional summary.
- Escalation and follow-up workflow.
- Access log and role status.

### Laboratory workspace
- Incoming test requests only where a partner workflow exists.
- Results awaiting submission or correction.
- Patient matching and consent status.
- Submission acknowledgement and audit trail.
- No browsing of general patient accounts.

### Administration and clinical governance workspace
- Account/role verification queue.
- Health content review and expiry dates.
- Safety incident and feedback queue.
- Model/content version controls.
- Audit and security event review.
- Feature kill-switch and incident response controls.
- No routine access to full clinical records.

## 5. First MVP feature set

### Release 1A — Public information and safe navigation
Build first:
- English/Kiswahili language choice.
- Professional public landing page.
- Searchable health education library with author/reviewer, source and last-reviewed date.
- General AI health explainer grounded in approved content.
- Structured symptom-history builder that records answers and unknowns.
- Clinician-reviewed emergency warning-sign content and safe signposting.
- Clear explanation of what the assistant can and cannot do.

Limitations:
- Do not label symptom output as a diagnosis.
- Do not provide unsupported disease probabilities.
- Do not claim that an AI chat can rule out serious illness.

### Release 1B — Personal health profile
- Account registration and secure recovery.
- Profile and language preferences.
- Allergies, medicines, conditions and relevant history.
- User-entered measurements with unit, source, time and context.
- Personal health timeline.
- Consent and privacy controls.
- Exportable health summary.

### Release 1C — Laboratory understanding
- Secure PDF/image report upload.
- OCR extraction as an unverified draft.
- Side-by-side review against original report.
- User or authorised professional confirmation.
- Preserve laboratory, specimen date, test method, result, unit and reference interval.
- Plain-language explanation using clinician-reviewed content.
- Genotype results accepted only from an appropriate laboratory report or verified laboratory integration.

### Release 1D — Professional collaboration
- Verified professional accounts.
- Patient-authorised record sharing with scope and expiry.
- Clinician review and annotations.
- Secure referral/visit summary.
- Audit log of every access and change.

### Later releases
- Medication reminders and reviewed medicine information.
- Validated device integrations and trend alerts.
- Laboratory partner APIs.
- Clinically validated symptom navigation.
- Fingerprint research under separate ethics approval.
- Advanced clinical decision support only after validation and regulatory assessment.

## 6. Information architecture / navigation

### Public navigation
- Home
- Health Library
- Ask AI
- Symptom Guide
- About and Safety
- Sign in

### Individual navigation
- Dashboard
- AI Assistant
- Symptoms
- My Health
- Lab Results
- Vitals
- Medicines
- Share / Export
- Settings and Consent

### Professional navigation
- Workspace
- Shared Patients
- Review Queue
- Notes and Summaries
- Referrals
- Audit / Account

Role-specific navigation must be generated from server-side permissions, not just hidden in the user interface.

## 7. Core user journeys

### Journey 1: A person wants to understand a health concern
1. Select Kiswahili or English.
2. Open symptom guide or ask a general health question.
3. The assistant checks emergency warning signs first.
4. Ask structured follow-up questions, including unknown/not answered.
5. Show a safe next step, the reason and limitations.
6. Offer a concise history the user can take to a healthcare professional.

### Journey 2: A person wants to understand a lab report
1. Sign in and open Lab Results.
2. Upload the report through secure storage.
3. OCR proposes candidate values.
4. User compares extraction to the original and confirms or corrects it.
5. Verified values are saved with provenance.
6. Assistant explains what the report says, what is uncertain and what to ask the clinician.
7. User can export a summary.

### Journey 3: A patient shares information with a clinician
1. Patient chooses a verified professional or secure sharing workflow.
2. Patient selects records and access duration.
3. Professional authenticates and views only the authorised scope.
4. Professional adds a signed note or correction without overwriting the original user entry.
5. Patient can review access history and revoke future access where permitted.

### Journey 4: A laboratory submits a result
1. Partner organisation and staff authenticate.
2. Match the patient using an agreed, consented workflow.
3. Submit the result with laboratory and specimen metadata.
4. Validate payload and acknowledge receipt.
5. Preserve amendments as new traceable versions.
6. Notify the patient according to consent and notification preferences.

## 8. Dashboard design language

- Professional, calm, accessible and trustworthy.
- Avoid alarmist colours for ordinary health information.
- Use clear status labels: Draft, User-entered, Awaiting verification, Verified by laboratory, Reviewed by professional.
- Never use a green tick to imply a person is healthy.
- Use plain language and explain medical terminology on demand.
- High contrast, readable type, large touch targets and screen-reader labels.
- Design for small Android screens and intermittent connectivity.
- Display dates, units and sources next to health values.

## 9. MVP data and permission model

Core entities:
- User and AccountRole
- ProfessionalCredential
- Delegation / CaregiverPermission
- ConsentRecord
- HealthProfile
- SymptomSession and SymptomAnswer
- HealthRecord and Measurement
- LabReport and LabResult
- ShareGrant
- ProfessionalNote
- Organisation and LaboratorySubmission
- ContentArticle and ContentReview
- AuditEvent
- ResearchStudy and ResearchConsent (future, isolated)

Security:
- Server-side role and resource-level authorization.
- Least privilege and deny-by-default.
- Patient consent scoped to records, purpose, recipient and expiry.
- Immutable audit trail for access, amendments and sharing.
- Encryption in transit and at rest.
- Separate research and operational data.
- Secure account recovery and session revocation.
- No real patient data in development fixtures or public repository.

## 10. MVP success measures

### User value
- Users can explain in their own words what a laboratory report says after using the service.
- Users can produce a useful health summary for a consultation.
- Users can complete the key journeys on an affordable Android phone.

### Safety and quality
- Correct handling of emergency red flags in clinician-authored test scenarios.
- Rate of false reassurance and unnecessary escalation in validation.
- AI factual accuracy and source support in Kiswahili and English.
- OCR correction rate and report verification errors.
- Zero unauthorised cross-account or cross-role access in security testing.

### Social impact
- Comprehension improvement.
- Appropriate care-seeking and referral completion where measurable.
- Accessibility and completion rates across languages and connectivity levels.
- User trust, complaints and safety incidents.

Downloads, registrations and time spent are secondary measures, not proof of health impact.

## 11. Release gates and exclusions

The MVP is not production-ready for clinical use until:
- Clinical content and symptom pathways have accountable professional review.
- Privacy impact assessment and threat model are complete.
- Applicable Tanzanian data-protection, research and medical-device requirements are assessed.
- Security testing, backup/restore and incident response are tested.
- Any clinical decision-support claim has appropriate evidence and regulatory review.

Explicitly excluded from the first MVP:
- Fingerprint-to-genotype or fingerprint-to-disease inference.
- Camera-based full blood count, glucose, blood pressure, oxygen or temperature claims.
- Autonomous diagnosis or prescribing.
- Uncalibrated disease probability percentages.
- Publicly searchable patient or clinician records.
- Unverified OCR values presented as confirmed laboratory results.

**Guiding principle:** Everyone can access trustworthy health information; personal records remain private; professionals see only what they are authorised to see; clinical claims must earn trust through evidence.
