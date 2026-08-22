import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

api_key = os.getenv("api_key")

SECRET_KEY = os.getenv("SECRET_KEY")

if not SECRET_KEY:
	raise RuntimeError("SECRET_KEY must be set in the environment")