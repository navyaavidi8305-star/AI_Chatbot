from fastapi import FastAPI
from groq import Groq
import os
fastapi_obj = FastAPI()

groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

@fastapi_obj.post("/question_route")

def question_route__(incoming_payload : dict):
    print(incoming_payload["question"])


    response = groq_client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role":"user", "content": incoming_payload["question"]}]
    )
    print(response.choices[0].message.content)
    return {
        "answer ": response.choices[0].message.content
    }
