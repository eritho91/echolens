import os
import json
from google import genai

# Analyzes customer feedback using Gemini
def analyze_feedback(feedback):
    client = genai.Client(
        api_key=os.environ["GEMINI_API_KEY"],
        http_options={"timeout": 60000},
    )

    print("Gemini client created, sending request", flush=True)

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=(
            "Summarize the following customer feedback. "
            "Identify recurring positives and problems. "
            "Use only information present in the feedback.\n\n"
            f"{feedback}"
        ),
        config={
            "response_mime_type": "application/json",
            "response_schema": {
        "type": "OBJECT",
        "properties": {
                "summary": {
                    "type": "STRING"
                },
                "positive": {
                    "type": "INTEGER"
                },
                "neutral": {
                    "type": "INTEGER"
                },
                "negative": {
                    "type": "INTEGER"
                }
            },
            "required": ["summary", "positive", "neutral", "negative"]
            }
        }
    )

    analysis = json.loads(response.text)
    return analysis