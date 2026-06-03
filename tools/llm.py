import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

_client = None

def get_client():
    global _client
    if _client is None:
        api_key = os.getenv("GROQ_API_KEY")
        _client = Groq(api_key=api_key)
    return _client

def invoke_llm(prompt):
    client = get_client()
    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],

        temperature=0.3

    )

    return response.choices[0].message.content