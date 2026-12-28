import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

def get_llm(temperature=0):
    provider = os.getenv("LLM_PROVIDER", "ollama").lower()

    if provider == "ollama":
        return ChatOllama(
            model="llama3.2:1b",
            temperature=temperature
        )
    elif provider == "groq":
        return ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=temperature
        )
    else:
        raise ValueError(f"Unknown provider: {provider}")
