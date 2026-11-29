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
    # Reads feedback from the submitted form
    feedback = request.form.get("feedback", "")
    uploaded_file = request.files.get("file")

    if uploaded_file and uploaded_file.filename:
        # Reads the uploaded CSV file
        content = uploaded_file.read().decode("utf-8-sig")
        rows = csv.DictReader(io.StringIO(content))

        # Combines CSV comments with textarea content
        comments = [
            row["comment"]
            for row in rows
            if row.get("comment")
        ]

        feedback = "\n".join([feedback, *comments])

    print("Starting Gemini request", flush=True)

    try:
        # Sends feedback to Gemini
        analysis = analyze_feedback(feedback)

        # Calculates total number of comments
        total = (
            analysis["positive"]
            + analysis["neutral"]
            + analysis["negative"]
        )

        # Calculates sentiment percentages
        if total > 0:
            analysis["positive_percent"] = round(
                analysis["positive"] / total * 100
            )

            analysis["neutral_percent"] = round(
                analysis["neutral"] / total * 100
            )

            analysis["negative_percent"] = round(
                analysis["negative"] / total * 100
            )

        else:
            analysis["positive_percent"] = 0
            analysis["neutral_percent"] = 0
            analysis["negative_percent"] = 0

        # Converts Markdown to sanitized HTML
        analysis["summary"] = nh3.clean(
            markdown.markdown(analysis["summary"])
        )

        return render_template("index.html", analysis=analysis)

    except errors.APIError:
        return {
            "error": "AI analysis is currently unavailable. Please try again later."
        }, 503