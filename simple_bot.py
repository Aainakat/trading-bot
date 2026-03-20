from binance.client import Client
import os

API_KEY = "your_actual_key"
API_SECRET = "your_actual_secret"

client = Client(API_KEY, API_SECRET, testnet=True)

print("Placing test MARKET order...")

try:
    order = client.futures_create_order(
        symbol="BTCUSDT",
        side="BUY",
        type="MARKET",
        quantity=0.001
    )

    print("✅ Order Success!")
    print(order)

except Exception as e:
    print("❌ Error:", e)