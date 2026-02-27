import os
from pathlib import Path
from dotenv import load_dotenv
from binance.client import Client

# Force load .env from project root
BASE_DIR = Path(__file__).resolve().parent.parent
env_path = BASE_DIR / ".env"

print("Looking for .env at:", env_path)

load_dotenv(dotenv_path=env_path, override=True)

print("Loaded API_KEY:", os.getenv("API_KEY"))
print("Loaded API_SECRET:", os.getenv("API_SECRET"))

class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("API_KEY")
        api_secret = os.getenv("API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("API credentials not found.")

        self.client = Client(api_key, api_secret, testnet=True)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    def get_client(self):
        return self.client