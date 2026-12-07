import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from huggingface_hub import InferenceClient

app = FastAPI(title="SAYU AI API")

HF_TOKEN = os.getenv("HF_TOKEN")
MODEL = "HuggingFaceTB/SmolLM2-360M-Instruct"

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "SAYU AI API is running"}

@app.get("/health")
def health():
    return {"status": "online"}

@app.post("/chat")
def chat(data: ChatRequest):
    if not HF_TOKEN:
        raise HTTPException(500, "HF_TOKEN is not configured")

    try:
        client = InferenceClient(
            model=MODEL,
            token=HF_TOKEN
        )

        response = client.chat_completion(
            messages=[
                {"role": "user", "content": data.message}
            ],
            max_tokens=200
        )

        return {
            "reply": response.choices[0].message.content
        }

    except Exception as e:
        raise HTTPException(500, str(e))
