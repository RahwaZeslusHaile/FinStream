
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ALPACA_API_KEY")
API_SECRET = os.getenv("ALPACA_API_SECRET")
BASE_URL = os.getenv("ALPACA_BASE_URL")

if not all([API_KEY, API_SECRET, BASE_URL]):
    raise ValueError("Missing Alpaca configuration")

headers = {
    "APCA-API-KEY-ID": API_KEY,
    "APCA-API-SECRET-KEY": API_SECRET,
}

response = httpx.get(
    f"{BASE_URL}/positions",  
    headers=headers,            
    timeout=10.0,              
)


print("Status:", response.status_code)

response.raise_for_status()

positions = response.json()

for position in positions:
    print({
        "symbol": position["symbol"],
        "quantity": position["qty"],
        "market_value": position["market_value"],
    })
 