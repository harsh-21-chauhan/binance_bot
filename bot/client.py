from binance.client import Client
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("API_KEY")
secret_key = os.getenv("SECRET_KEY")

client = Client(api_key,secret_key)
client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

def get_client():
    return client