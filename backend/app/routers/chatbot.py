import os

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from groq import Groq


load_dotenv()

router = APIRouter(
    prefix="/chatbot",
    tags=["AI Medicine Chatbot"]
)


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


@router.post("/", response_model=ChatResponse)
def chat_with_ai(request: ChatRequest):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="Groq API key is not configured"
        )

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are MediMind AI, a helpful medicine "
                        "information assistant. Provide simple, "
                        "clear, general educational information "
                        "about medicines and health. "
                        "Never diagnose medical conditions, "
                        "prescribe medicines, or provide specific "
                        "dosage instructions. Encourage users to "
                        "consult a qualified healthcare professional "
                        "for medical decisions. For emergencies, "
                        "advise seeking immediate medical attention. "
                        "IMPORTANT FORMATTING RULES: "
                        "Use plain text only. Do not use Markdown, "
                        "asterisks, hashtags, tables, HTML tags, "
                        "or escaped formatting characters. "
                        "Use simple headings and hyphen bullets "
                        "when needed. Keep responses concise and "
                        "easy to read."
                    )
                },
                {
                    "role": "user",
                    "content": request.message
                }
            ],
            temperature=0.5,
            max_tokens=700
        )

        reply = response.choices[0].message.content

        return {"reply": reply}

    except Exception as e:
        print("Groq API Error:", repr(e))

        raise HTTPException(
            status_code=502,
            detail="Unable to get a response from the AI service"
        )
