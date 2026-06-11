import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get credentials from environment variables
API_ID = os.environ.get("API_ID")
API_HASH = os.environ.get("API_HASH")
BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = os.environ.get("ADMIN_ID")
PORT = os.environ.get("PORT", "8000")

# Validate all required variables are set
if not all([API_ID, API_HASH, BOT_TOKEN, ADMIN_ID]):
    raise ValueError(
        "Missing required environment variables!\n"
        "Please set: API_ID, API_HASH, BOT_TOKEN, ADMIN_ID"
    )

# Try to convert numeric values
try:
    API_ID = int(API_ID)
    ADMIN_ID = int(ADMIN_ID)
    PORT = int(PORT)
except (ValueError, TypeError) as e:
    raise ValueError(f"Invalid numeric value: {e}")

# Configuration
BOT_NAME = "Broadcast Bot"
BOT_VERSION = "1.0"
