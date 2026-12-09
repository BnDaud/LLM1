from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

# Load the .env file from the project root (parent directory of instances/)
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

openrouter_model = ChatOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("key"),
    model="meta-llama/llama-3.3-70b-instruct:free",  # your top pick, tried first
    temperature=0,
    extra_body={
        "models": [
            "meta-llama/llama-3.3-70b-instruct:free",
            "qwen/qwen3-coder:free",           # your second choice
            "openrouter/free"                  # last-resort random fallback
        ]
    },
)