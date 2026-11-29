import unittest
from unittest.mock import patch
from google.genai import errors
from app import create_app


class AnalyzeTests(unittest.TestCase):

    def setUp(self):
        app = create_app()
        app.config["TESTING"] = True
        self.client = app.test_client()

    @patch("app.routes.analyze_feedback")
    def test_returns_503_when_gemini_fails(self, mock_analyze):
        # Simulates an API error without contacting Gemini
        mock_analyze.side_effect = errors.APIError(
            503,
            {"error": {"message": "Simulated API failure"}}
        )

        # Submits feedback to our endpoint
        response = self.client.post(
            "/analyze",
            data={"feedback": "Great service"}
        )

        # Checks the status code and error message
        self.assertEqual(response.status_code, 503)
        self.assertEqual(
            response.get_json(),
            {
                "error": "AI analysis is currently unavailable. Please try again later."
            }
        )