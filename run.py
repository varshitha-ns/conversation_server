from app import create_app
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Verify that the API key is loaded
if not os.getenv('GROQ_API_KEY'):
    print("Warning: GROQ_API_KEY not found in environment variables.")
    print("Please make sure you have a .env file with GROQ_API_KEY set.")

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
