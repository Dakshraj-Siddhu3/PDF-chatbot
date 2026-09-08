from google import genai
from dotenv import load_dotenv
import os
import  streamlit as st

load_dotenv()
key = os.getenv("gemini_key")
if not key:
    key = st.secrets["gemini_key"]

client = genai.Client(api_key = key)

def generate_answer(question,result):
    content = "\n".join(result)
    answer = client.models.generate_content(
        model = "gemini-3.6-flash",
        contents =f"""You are a helpful PDF assistant.

Context from PDF:
{content}

Question: {question}

Instructions:
- For summary / "what is this about" questions, summarize what you see in the Context.
- For specific facts like year, title, author, scan the Context carefully. Year is often in header/footer/table.
- If answer is not directly in Context, try to infer from Context. 
- Only if absolutely nothing relevant is found, say: "I couldn't find the answer in the provided PDF sections."

Answer concisely:
"""
    )
    return answer.text
