# AI Health Scanner Backend

Initial development scaffold using FastAPI. This is not production-ready and must not receive real patient data.

## Local development
1. Create a Python virtual environment.
2. Install dependencies: pip install -r requirements.txt
3. Run: uvicorn app.main:app --reload
4. Open /docs for development API docs and /health for the health check.

## Current scope
- Health check endpoint only.
- No authentication, database, file upload or patient-data storage is implemented yet.
- Use synthetic data only.

## Planned modules
Identity/passkeys, consent, health records, laboratory reports, partner-lab integration, research isolation and audit logging will be implemented in later reviewed steps.

## Security gate
Do not deploy publicly or process real health, genetic or biometric data until authentication, authorization, encryption, audit, retention, threat modelling, privacy impact assessment and applicable Tanzanian legal/regulatory review are complete.

## AI health chat endpoint

`main.py` provides `POST /api/health-chat` and `GET /health`. Install the added OpenAI SDK, set `OPENAI_API_KEY` and `OPENAI_MODEL` in the server environment, then run `uvicorn main:app --host 0.0.0.0 --port 8000`. Configure `ALLOWED_ORIGINS` to the exact website origin. Never put API keys in frontend code or commit them.

This is a development scaffold only. It is not deployed, authenticated, clinically validated, or ready for real patient records. Add identity management, rate limits, security review, clinician-reviewed clinical sources and Tanzania regulatory/privacy review before public clinical use. The model cannot diagnose with guaranteed accuracy.

Fingerprint is for device authentication only. It cannot determine genotype. AA/AS/SS must be read from a valid laboratory result.
