
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Retrieve the Gemini API key.
# It can be None during offline testing.
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


def get_api_key():
    """
    Retrieve the Gemini API key when required.
    """

    api_key = os.getenv("GEMINI_API_KEY") or GEMINI_API_KEY

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY not found. "
            "Please create a .env file with your Gemini API key."
        )

    return api_key
