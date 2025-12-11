from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.models import phi2
import numpy as np

app = FastAPI(title="NLP Service with Phi-2")

class EmbeddingRequest(BaseModel):
    text: str
    organization_id: int  # Để multi-org, nhưng logic filter ở .NET

class EmbeddingResponse(BaseModel):
    embedding: list[float]  # Vector as list

class GenerationRequest(BaseModel):
    query: str
    context: str  # Các chunks liên quan nối lại
    organization_id: int

class GenerationResponse(BaseModel):
    response: str

@app.post("/embed", response_model=EmbeddingResponse)
async def embed(request: EmbeddingRequest):
    try:
        embedding = phi2.get_embedding(request.text)
        return {"embedding": embedding.tolist()}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/generate", response_model=GenerationResponse)
async def generate(request: GenerationRequest):
    try:
        response = phi2.generate_response(request.query, request.context)
        return {"response": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "healthy", "model": phi2.model_name}