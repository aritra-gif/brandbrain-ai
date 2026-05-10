"""FastAPI backend for BrandBrain AI MVP."""

import os
import tempfile
from typing import Optional

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from pydantic import BaseModel

from app.agent import BrandBrainAgent

app = FastAPI(title="BrandBrain AI API", version="0.1.0")

_cached_agent: Optional[BrandBrainAgent] = None


class AskRequest(BaseModel):
    question: str


@app.get("/")
def health_check() -> dict:
    return {"status": "ok", "service": "BrandBrain AI"}


@app.post("/setup")
async def setup_agent(file: UploadFile = File(...)) -> dict:
    """Upload a brand document and initialize the Foundry agent."""
    global _cached_agent

    try:
        suffix = os.path.splitext(file.filename or "brand_doc.txt")[1]

        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
            temp_file.write(await file.read())
            temp_file_path = temp_file.name

        agent = BrandBrainAgent()
        setup_result = agent.setup_from_file(temp_file_path)
        _cached_agent = agent

        return {
            "message": "Agent setup complete",
            "setup": setup_result,
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/ask")
def ask_agent(request: AskRequest) -> dict:
    """Ask the initialized agent a question."""
    if _cached_agent is None:
        raise HTTPException(
            status_code=400,
            detail="Agent is not initialized. Call /setup with a file first.",
        )

    try:
        answer = _cached_agent.ask(request.question)
        return {"answer": answer}
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/setup-and-ask")
async def setup_and_ask(
    question: str = Form(...),
    file: UploadFile = File(...),
) -> dict:
    """Convenience endpoint: upload file, create agent, and ask one question."""
    try:
        suffix = os.path.splitext(file.filename or "brand_doc.txt")[1]

        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
            temp_file.write(await file.read())
            temp_file_path = temp_file.name

        agent = BrandBrainAgent()
        setup_result = agent.setup_from_file(temp_file_path)
        answer = agent.ask(question)

        return {
            "setup": setup_result,
            "answer": answer,
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
