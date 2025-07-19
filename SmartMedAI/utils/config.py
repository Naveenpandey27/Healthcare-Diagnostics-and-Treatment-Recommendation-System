import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

def load_config():
    load_dotenv()
    os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
    os.environ["SERPER_API_KEY"] = os.getenv('SERPER_API_KEY')

def get_llm():
    return ChatOpenAI(
        model="gpt-4o-mini", 
        temperature=0.1, 
        max_tokens=8192
    )