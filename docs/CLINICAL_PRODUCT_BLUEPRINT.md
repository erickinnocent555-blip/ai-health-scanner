# AI Health Scanner — Clinical Product Blueprint

**Document status:** Product and clinical design proposal. This is not a clinical protocol, regulatory approval, or evidence of clinical validation.

## 1. Vision

Build a trusted, bilingual (Kiswahili/English), mobile-first digital health assistant that helps people understand health information, organise their health history, recognise warning signs, navigate care and communicate better with qualified healthcare professionals.

The product should strengthen access to care in Tanzania, not replace clinicians or existing health services. Its long-term value is continuity, health literacy, earlier appropriate care-seeking, and better-informed conversations between patients, laboratories and providers.

## 2. Product promise and boundaries

### What the product should do
- Explain health information in plain Kiswahili and English.
- Collect a structured health history with clear consent.
- Guide users through symptom questions and identify when urgent or emergency care may be needed.
- Store and explain verified laboratory results, including CBC, biochemistry and haemoglobin genotype reports.
- Help users track trends in measurements taken with appropriate devices.
- Prepare a concise health summary that a user can share with a clinician.
- Support appointment preparation, medication-list organisation and follow-up reminders in later releases.
- Provide clinician-facing review tools only with appropriate provider agreements, access controls and workflow design.

### What it must not claim
- It is not a doctor, emergency service, laboratory or substitute for physical examination.
- It must not claim that a phone camera or fingerprint sensor can perform a full blood test, identify genotype or diagnose disease.
- It must not invent results, reference intervals, disease probabilities or treatment plans.
- It must not delay emergency care or discourage a user from consulting a qualified professional.
- An AI-generated explanation is not a confirmed diagnosis.

## 3. Core product modules

### Module A — Digital health profile
- User-controlled profile, age/date-of-birth where necessary, preferred language and emergency contact if voluntarily provided.
- Medical history, allergies, current medicines, prior conditions and relevant family history, each with source and date.
- Distinguish user-reported, clinician-confirmed, device-measured and laboratory-confirmed information.
- Allow correction, export and deletion requests subject to legal obligations.

### Module B — Symptom navigator and care guidance
- Ask one question at a time using clear, accessible language.
- Capture onset, duration, severity, progression, associated symptoms, relevant history and risk context.
- Support “I don't know”, “not applicable” and “prefer not to answer”.
- Run a clinically governed red-flag screen before general education.
- Present a safe next step: emergency care now, urgent same-day assessment, routine clinical appointment, or self-care information only where approved.
- Show why a level of urgency was suggested, what information is missing, and when to seek help if symptoms worsen.
- Never provide false reassurance from incomplete answers.

### Module C — Laboratory results and genotype
- Upload PDF or image of a laboratory report.
- OCR is only a draft extraction; show the original report beside extracted values.
- Require user or authorised reviewer confirmation before treating extracted values as verified.
- Preserve original test name, result, unit, method, laboratory, sample date and reference interval.
- Genotype results must come from an appropriate laboratory method/report or verified laboratory integration.
- Explain results in accessible language without changing the laboratory's reported finding.
- Flag urgent or critical values only using a clinician-approved, laboratory-aware policy; otherwise advise contacting the issuing laboratory/clinician.

### Module D — Vitals and longitudinal monitoring
- Accept manually entered values or integrations from validated devices where available.
- Capture device/source, unit, date/time, posture/context if relevant, and verification status.
- Show trends over time without treating a single value as a diagnosis.
- Phone-camera PPG remains a separate research experiment until validated for a narrowly defined intended use.
- Never represent camera estimates as clinical-grade heart rate, blood pressure, oxygen saturation or temperature without evidence and required clearance.

### Module E — Medication and care-plan companion
- Maintain a user-entered medication list with dose, route, schedule, reason and prescriber/source.
- Reminders are optional and must not change prescribed instructions.
- Explain medicine information from trusted, reviewed sources; show source and update date.
- Warn users not to start, stop or change prescribed medicines solely because of an AI response.
- Interaction checking requires a maintained, licensed/authoritative drug knowledge source and pharmacist/clinician governance.

### Module F — AI health explainer
- Use retrieval from an approved, versioned clinical knowledge library rather than relying on free-form model memory alone.
- Attach references and last-reviewed dates to health explanations.
- Separate facts from uncertainty and user-specific interpretation.
- Ask clarifying questions when information is insufficient.
- Abstain and refer to a clinician when the request is outside validated scope.
- Log model/version, knowledge-source version, user-visible output category and safety escalation outcome without logging unnecessary sensitive content.

### Module G — Clinician and laboratory collaboration (later phase)
- Patient-authorised sharing links with expiry and revocation.
- Provider verification and role-based accounts.
- Review queue for reports requiring human verification.
- Secure lab integration using partner agreements, authenticated APIs and a sandbox before production.
- Interoperability should be designed around relevant national standards and partner workflows rather than inventing a closed data format.

### Module H — Public health and community value (later phase)
- Health education campaigns reviewed by local professionals.
- Aggregate, de-identified insights only where lawful and methodologically sound.
- No sale of identifiable health, genetic or biometric data.
- Community partnerships with health facilities, universities, pharmacists, clinicians and laboratories.
- Design for low bandwidth, affordable Android devices, accessibility and offline-safe drafts.

## 4. Clinical safety operating model

### Risk tiers
- **Tier 0 — General education:** explain common health concepts; no personal diagnosis.
- **Tier 1 — Personal record organisation:** display user-entered or verified data with provenance.
- **Tier 2 — Symptom navigation:** provide validated urgency guidance within a defined scope and with clinical oversight.
- **Tier 3 — Clinical decision support:** only after intended-use definition, quality management, clinical validation, regulatory assessment and post-market monitoring.
- **Tier 4 — Autonomous diagnosis/treatment:** not in the current product scope.

### Mandatory safety controls
1. Red-flag triage precedes routine advice.
2. Every measurement has provenance, unit, time and verification status.
3. Unknown is not normal; missing data is not negative data.
4. No unsupported disease probability or fabricated confidence score.
5. Display uncertainty and escalation instructions.
6. Maintain clinician-reviewed content, version history and review dates.
7. Monitor errors, near misses, complaints, bias and subgroup performance.
8. Have a process to disable a faulty model or feature quickly.
9. Do not use a general-purpose chatbot as the sole clinical safety mechanism.
10. Maintain human oversight for high-risk workflows.

## 5. AI architecture

### Recommended pattern
- A deterministic safety and workflow layer controls question order, emergency triggers, permissions and allowed outputs.
- A retrieval layer searches only an approved clinical knowledge base.
- A language model translates and explains approved information in Kiswahili or English.
- A rules/clinical decision-support layer is versioned and tested independently.
- A monitoring layer records appropriate safety events, model versions and audit metadata.

The language model must not independently invent a diagnosis, prescribe medication, infer a genotype or convert an experimental camera signal into a clinical result.

### Evidence and evaluation
For every clinical feature define:
- Intended population, setting, user, input, output and excluded use.
- Reference standard and ground-truth source.
- Prospective or otherwise appropriate validation design.
- Sensitivity, specificity, predictive values, calibration, uncertainty and subgroup performance as appropriate.
- Local language comprehension and usability testing.
- Independent clinical review and post-deployment monitoring plan.

## 6. Tanzania-first delivery strategy

1. Begin with Kiswahili/English health literacy, symptom-history capture, record organisation and verified lab-report explanation.
2. Engage Tanzanian doctors, nurses, pharmacists, laboratory scientists, patients and community representatives in co-design.
3. Map referral pathways and emergency instructions with local health authorities/providers; do not invent facility availability.
4. Review the current national digital health architecture and interoperability requirements before connecting to health facilities.
5. Obtain Tanzanian legal, privacy, research ethics and TMDA regulatory advice before any clinical deployment.
6. Expand to other African countries only after country-specific clinical, language, regulatory and data-protection adaptation.

## 7. Privacy, consent and trust

- Health, genetic and biometric data require heightened protection.
- Use purpose-specific consent, data minimisation and clear retention periods.
- Separate core service consent from optional research consent.
- Separate authentication credentials from research fingerprint samples.
- Keep research records separated from clinical/user records.
- Use encryption in transit and at rest, least privilege, access logs, incident response, backup and recovery testing.
- Assess controller/processor registration, cross-border transfers and other obligations under applicable Tanzanian law with qualified counsel.
- Do not use patient data to train models by default; any secondary use requires a lawful basis, transparent notice and appropriate approvals.
- Never commit real user data, secrets or sample reports to source control.

## 8. Social impact measures

Measure benefit, not just downloads:
- Percentage of users who correctly understand their lab report after using the product.
- Appropriate escalation and referral completion for defined red-flag scenarios.
- Time taken to prepare a useful clinical history for a visit.
- User comprehension in Kiswahili and English.
- Accessibility and task completion on low-cost Android devices and low bandwidth.
- Safety incidents, false reassurance, unnecessary alarm and clinician override rates.
- Differences in performance and access across age, sex, language, disability and geography where lawful and ethically collected.

## 9. First release definition

The first responsible public release should include:
- Bilingual health education with reviewed sources.
- Structured symptom-history collection and safe signposting, initially non-diagnostic.
- User-controlled health profile and records.
- Lab report upload/reading as a draft, with user confirmation.
- Verified-result summaries with provenance and limitations.
- Exportable health summary for a clinician.
- Clear emergency guidance and a visible statement that the service is not an emergency provider.

It should not include unvalidated camera diagnosis, fingerprint-based genotype prediction, autonomous treatment, or disease probability percentages.

## 10. Regulatory and professional workstream

TMDA has published guidance for software medical devices and AI medical devices. The product's intended purpose and claims determine the regulatory pathway; seek a formal regulatory assessment before marketing clinical functions. Build software lifecycle controls, risk management, verification/validation, change management, traceability and quality management into development from the start. Also assess the Personal Data Protection Act, Human Biomedical Research Act and Healthcare Services Act with Tanzanian specialists.

---
**Principle:** Build trust before building claims. The product succeeds when it helps people reach the right care with better information, not when it imitates a doctor.
