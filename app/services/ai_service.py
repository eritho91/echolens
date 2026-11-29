import os
from google import genai

# Analyzes customer feedback using Gemini
def analyze_feedback(feedback):
    client = genai.Client(
        api_key=os.environ["GEMINI_API_KEY"],
        http_options={"timeout": 60000},
    )

    print("Gemini client created, sending request", flush=True)

    # Selects the Gemini model and sends the prompt
    response = client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents=(
        "Summarize the following customer feedback. "
        "Identify recurring positives and problems. "
        "Use only information present in the feedback.\n\n"
        f"{feedback}"
        ),
    )

    return response.text