import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
USERNAME = os.getenv("APP_USER")
PASSWORD = os.getenv("APP_PASS")
CARD_ID = os.getenv("CARD_ID")
