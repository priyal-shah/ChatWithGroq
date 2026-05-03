import os
from llama_index.core.llms import ChatMessage, MessageRole
from llama_index.llms.groq import Groq
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.environ["GROQ_API_KEY"] =os.getenv("GROQ_API_KEY")

class ChatRequest(BaseModel):
    user_input: str


llm = Groq(
    model="llama-3.3-70b-versatile",
    temperature=2
)

@app.post("/chat")
def chat(request: ChatRequest):
    history = [
        ChatMessage(role=MessageRole.SYSTEM, content="You are a helpful assistant. Be concise and accurate.")
    ]

    # add user message
    history.append(ChatMessage(role=MessageRole.USER, content=request.user_input))

    # call LLM with full history
    resp = llm.chat(messages=history)  # ChatResponse
    answer = resp.message.content

    # add assistant message
    history.append(ChatMessage(role=MessageRole.ASSISTANT, content=answer))

    return {"response": answer}

