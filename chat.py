from openai import OpenAI
from memory import update_memory

client = OpenAI()

def chat_response(user_input, context=""):
    history = update_memory("user", user_input)

    prompt = f"""
You are a helpful study assistant.

Conversation history:
{history}

Context from documents (if any):
{context}

Answer clearly and concisely.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    answer = response.choices[0].message.content
    update_memory("assistant", answer)
    return answer
