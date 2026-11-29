from flask import Blueprint, render_template, request
from google.genai import errors
from app.services.ai_service import analyze_feedback
import csv
import io
import markdown
import nh3

# Creates a group of endpoints
main = Blueprint("main", __name__)

@main.get("/")
def home():
    return render_template("index.html")

@main.post("/analyze")
def analyze():
    # Reads the feedback field from the submitted form
    feedback = request.form.get("feedback", "")
    uploaded_file = request.files.get("file")

    if uploaded_file and uploaded_file.filename:
        # Reads the uploaded CSV file
        content = uploaded_file.read().decode("utf-8-sig")
        rows = csv.DictReader(io.StringIO(content))

        # Combines comments from the CSV with the textarea content
        comments = [
            row["comment"]
            for row in rows
            if row.get("comment")
        ]
        feedback = "\n".join([feedback, *comments])
    
        print("Starting Gemini request", flush=True)

        # Sends the feedback to the AI model for analysis
    try:
        analysis = analyze_feedback(feedback)
        analysis = nh3.clean(markdown.markdown(analysis))
        return render_template("index.html", analysis=analysis)

    except errors.APIError:
        return {
            "error": "AI analysis is currently unavailable. Please try again later."
        }, 503