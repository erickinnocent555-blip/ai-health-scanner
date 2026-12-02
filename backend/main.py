import os
import logging
from typing import Literal
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from openai import OpenAI

logger = logging.getLogger("uvicorn.error")
app = FastAPI(title="AI Health Scanner API", version="0.2.1")
origins = os.getenv("ALLOWED_ORIGINS", "https://erickinnocent555-blip.github.io").split(",")
app.add_middleware(CORSMiddleware, allow_origins=[x.strip() for x in origins if x.strip()], allow_methods=["GET","POST"], allow_headers=["Content-Type","Authorization"])

class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=5000)

class ChatRequest(BaseModel):
    language: Literal["en", "sw"] = "sw"
    messages: list[Message] = Field(min_length=1, max_length=20)
    age: int | None = Field(default=None, ge=0, le=120)
    allergies: str | None = Field(default=None, max_length=1000)
    medicines: str | None = Field(default=None, max_length=1000)

@app.get("/health")
def health():
    return {"status":"ok","service":"AI Health Scanner"}

@app.post("/api/health-chat")
def health_chat(body: ChatRequest):
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise HTTPException(status_code=503, detail="AI medical assistant is not configured. Add OPENAI_API_KEY to the server environment.")
    lang = "Kiswahili" if body.language == "sw" else "English"
    instructions = f"""You are AI Health Scanner, a careful health information and care-navigation assistant. Reply in {lang}.
Ask one clear follow-up question at a time and adapt it to the patient's previous answers.
Check emergency symptoms first. For severe difficulty breathing, chest pain, stroke signs, unconsciousness, severe bleeding, seizures or immediate danger, advise urgent emergency care now.
Explain possible causes as possibilities, never as a certain diagnosis. Do not invent probabilities, promise 100% accuracy, prescribe prescription medicines, or replace a clinician.
Give clear practical next steps and explain when an in-person clinician is needed.
Never infer genotype, blood group, DNA, HIV status, glucose or haemoglobin from fingerprints, face images or appearance.
Genotype AA/AS/SS must come from a valid haemoglobin genotype laboratory report. Explain only what the report actually states and advise confirmation with an accredited laboratory if unclear.
Avoid collecting names, national ID numbers, phone numbers or unnecessary identifying information.
This is health information, not emergency care."""
    if body.age is not None: instructions += f" Patient age: {body.age}."
    if body.allergies: instructions += f" Patient-reported allergies: {body.allergies}."
    if body.medicines: instructions += f" Patient-reported medicines: {body.medicines}."
    try:
        client = OpenAI(api_key=key)
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1"),
            instructions=instructions,
            input=[{"role":m.role,"content":m.content} for m in body.messages],
            max_output_tokens=900,
            store=False
        )
        return {"reply":response.output_text,"notice":"AI health information only; not a diagnosis."}
    except Exception as exc:
        logger.exception("OpenAI health-chat request failed (%s)", type(exc).__name__)
        raise HTTPException(status_code=502, detail="The assistant is temporarily unavailable. Please try again.")


class GenotypeRequest(BaseModel):
    language: Literal["en", "sw"] = "sw"
    reported_result: str = Field(min_length=1, max_length=1000)
    test_name: str | None = Field(default=None, max_length=300)
    lab_comment: str | None = Field(default=None, max_length=1500)

@app.post("/api/genotype-explain")
def genotype_explain(body: GenotypeRequest):
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise HTTPException(status_code=503, detail="AI assistant is not configured.")
    lang = "Kiswahili" if body.language == "sw" else "English"
    instructions = f"""Reply in {lang}. You explain haemoglobin genotype laboratory reports for health education.
Use only the result and details supplied. Do not infer a genotype from fingerprint, appearance, symptoms, ancestry or family assumptions.
Explain that common haemoglobin genotype labels include AA, AS and SS, but variants and reporting formats can differ. Do not silently convert an unclear result into AA/AS/SS.
If the supplied result is not clearly one of the stated lab findings, say it is unclear and recommend contacting the testing laboratory or a qualified clinician for confirmation.
For a clearly reported AA, AS or SS, explain the usual meaning cautiously: AA typically indicates HbA without HbS detected; AS usually indicates sickle cell trait; SS usually indicates sickle cell disease. Stress that interpretation depends on the actual method/report and other haemoglobin variants, and this explanation is not a diagnosis.
For AS, explain that genetic counselling is useful when planning children; do not make assumptions about a partner's result.
Do not prescribe treatment. Keep the answer clear and practical."""
    supplied = "Reported result: " + body.reported_result
    if body.test_name: supplied += "\\nTest name: " + body.test_name
    if body.lab_comment: supplied += "\\nLab comment: " + body.lab_comment
    try:
        client = OpenAI(api_key=key)
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4.1"),
            instructions=instructions,
            input=supplied,
            max_output_tokens=650,
            store=False
        )
        return {"explanation": response.output_text, "notice": "Interpretation based only on the information entered; confirm unclear results with the testing laboratory."}
    except Exception as exc:
        logger.exception("OpenAI genotype-explain request failed (%s)", type(exc).__name__)
        raise HTTPException(status_code=502, detail="Could not explain this result right now. Please try again.")
