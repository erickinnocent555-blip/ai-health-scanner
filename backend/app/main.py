from fastapi import FastAPI

app = FastAPI(
    title="AI Health Scanner API",
    version="0.1.0",
    description=(
        "Development scaffold only. No patient data, authentication, "
        "diagnostic decisions or laboratory integrations are implemented."
    ),
)


@app.get("/health", tags=["system"])
async def health_check() -> dict[str, str]:
    """Return a basic process health status; this is not a clinical check."""
    return {"status": "ok", "service": "ai-health-scanner-api", "version": "0.1.0"}
