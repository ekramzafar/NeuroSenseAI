from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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"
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