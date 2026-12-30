
# Import the os module to access environment variables
import os

# Import load_dotenv to read the .env file
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

#Open AI API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Read the Gemini API key from the environment

# Check whether the API key is available
if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY not found. Please check your .env file."
    )
