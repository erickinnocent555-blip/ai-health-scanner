# Deploy the API on Render

This is a development deployment guide. Do not use it for real patient records or public clinical diagnosis.

1. Sign in to Render and choose **New > Blueprint**.
2. Connect the GitHub repository `erickinnocent555-blip/ai-health-scanner`.
3. Select the repository branch containing `render.yaml`.
4. Render reads the service configuration and asks for `OPENAI_API_KEY`. Add the secret in Render's environment settings. Never put it in GitHub or the website.
5. Deploy and wait for the service to become healthy.
6. Open the generated service URL plus `/health`. It should return JSON with status `ok`.
7. Copy the HTTPS service URL (without `/health`).
8. Open the AI Health Scanner website > AI Assistant > Connect AI service. Paste the URL and save it.
9. Test with a non-sensitive, fictional health question first. Do not enter real patient data.

If deployment fails, check Render build/deploy logs and confirm the repository has `backend/main.py` and `backend/requirements.txt`.

## Important limitations

- The current backend has no patient account system, database, consent workflow, or authentication.
- The genotype endpoint explains text manually entered from a lab report; it does not scan or verify a photo/PDF yet.
- Fingerprint/passkey on the static site is a local device demo and is not linked to a patient identity on the API.
- A free hosting service may sleep when idle; the first request can be delayed.
- Before real patient use, implement authentication and authorization, encryption, rate limiting, audit controls, retention/deletion policies, privacy review, clinician-reviewed content, clinical validation and Tanzanian regulatory assessment.
