from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

LANGSMITH_TRACING = "true"
LANGSMITH_API_KEY = "Test"
LANGSMITH_PROJECT = "Gks Tracing Project"

api_key = os.environ.get("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError("OPENAI_API_KEY was not loaded")

llm = ChatOpenAI(model="gpt-4o-mini", api_key = api_key)

prompts = [
    "Say hello.",
    "What is 2 + 2?",
    "Name one color.",
]

for p in prompts:
 print(llm.invoke(p).content)