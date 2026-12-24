import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from prompts.rag_prompt import get_prompt


PROJECT_ROOT = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_ROOT / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise RuntimeError("Check your Groq API key")

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    api_key=api_key
)


def generate_answer(query, context):

    prompt = get_prompt(query, context)

    response = model.invoke(prompt)

    return response.content