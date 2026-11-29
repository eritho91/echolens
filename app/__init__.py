from flask import Flask
from dotenv import load_dotenv
from app.routes import main

# Creates Flask application
def create_app():
    # Loads environment variables from .env
    load_dotenv()

    app = Flask(__name__)
    # Connects the endpoint group to the application
    app.register_blueprint(main)

    return app