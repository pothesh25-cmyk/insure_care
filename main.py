from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import cohere
import os

load_dotenv()

app = FastAPI()

# Required so browser pages (e.g. dynamic (4).html's chat widget) can call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

co = cohere.Client(os.getenv("COHERE_API_KEY"))

class ChatRequest(BaseModel):
    message: str
    preamble: str = ""

@app.post("/chat")
async def chat(req: ChatRequest):

    response = co.chat(
        model="command-r-plus-08-2024",
        message=req.message,
        preamble=req.preamble or None
    )

    return {
        "reply": response.text
    }
