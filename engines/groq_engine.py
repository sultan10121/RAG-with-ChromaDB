import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def choose_source(query):

    system_prompt = """
You are an AI router.

The user query was NOT answered by uploaded documents.

Decide the best source:

WIKIPEDIA → factual/general knowledge
LLM → reasoning, explanation, coding, analysis

Return ONLY one word:
WIKIPEDIA
LLM
"""

    chat = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": query}
        ]
    )

    return chat.choices[0].message.content.strip()


def ask_llm(query):

    chat = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": query}
        ]
    )

    return chat.choices[0].message.content