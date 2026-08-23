from dotenv import load_dotenv
import os
import json
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)


def analyze_with_gemma(text):

    completion = client.chat.completions.create(

        model="google/gemma-3-27b-it",

        messages=[
            {
                "role": "system",
                "content": """
You are an emotional analysis assistant.

Analyze the user's message.

Return ONLY valid JSON in exactly this format:

{
  "stress_level": "Low",
  "emotion": "Calm",
  "explanation": "Short explanation",
  "recommendations": "Short recommendations"
}

stress_level MUST be exactly one of:
Low
Moderate
High

Do not include markdown.
Do not include ```json.
"""
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    content = completion.choices[0].message.content

    result = json.loads(content)

    required_fields = [
        "stress_level",
        "emotion",
        "explanation",
        "recommendations"
    ]

    for field in required_fields:
        if field not in result:
            raise ValueError(
                f"Missing field in AI response: {field}"
            )

    if result["stress_level"] not in [
        "Low",
        "Moderate",
        "High"
    ]:
        raise ValueError(
            "Invalid stress level returned by AI"
        )

    return result