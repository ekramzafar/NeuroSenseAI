from dotenv import load_dotenv
import os
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError(
        "OPENROUTER_API_KEY not found. Check .env file."
    )

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)

def analyze_with_gemma(text):

    try:

        completion = client.chat.completions.create(

            model="google/gemma-3-27b-it",

            messages=[

                {
                    "role":"system",
                    "content":
                    """
You are an emotional analysis assistant.

Return:

Stress Level:
Emotion:
Explanation:
Recommendations:
"""
                },

                {
                    "role":"user",
                    "content":text
                }

            ]

        )

        return completion.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"