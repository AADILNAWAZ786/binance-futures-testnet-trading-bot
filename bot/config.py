from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

# Binance Futures Testnet Base URL
BASE_URL = "https://testnet.binancefuture.com"

# Default receive window (milliseconds)
RECV_WINDOW = 5000