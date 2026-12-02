# AI Health Scanner — Product Scope
## Purpose
A mobile-first bilingual (English/Kiswahili) health-information and research platform. Initial market: Tanzania; later expansion is conditional on evidence, resources and regulatory compliance.

## Intended user groups
- Individuals
- Pharmacy and medical students (educational use)
- Healthcare professionals
- Laboratories and healthcare institutions (future integrations)

## Current prototype (v0.2)
- Language selection before entering the demo
- Optional, skippable symptom questions
- Experimental fingertip camera PPG signal collection
- Manual input fields for selected laboratory values (interface testing only)
- Safety notices and explicit measurement limitations

## Not implemented
- Accounts, authentication or cloud patient records
- PDF/image OCR or automatic laboratory report interpretation
- Clinically validated blood pressure, SpO2, glucose, haemoglobin or blood-cell measurement from a phone camera
- Disease diagnosis, calibrated disease probabilities or treatment prescribing
- Backend, analytics or server-side storage

## Clinical safety requirements
1. Never fabricate missing measurements.
2. Distinguish symptoms not collected from symptoms denied.
3. Label camera-derived outputs as experimental and non-clinical.
4. Do not show disease probabilities until models are appropriately calibrated and independently validated on representative data.
5. Include emergency escalation guidance for warning signs.
6. Complete privacy, security, clinical and regulatory review before clinical deployment.

## Data protection
Do not commit identifiable patient information, medical records, API keys, passwords or secrets. The current prototype processes camera frames locally in the browser and does not upload them.
