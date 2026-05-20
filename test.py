from bot.orders import market_order

res = market_order(
    symbol="BTCUSDT",
    side="BUY",
    quantity=0.001
)

print("Order ID: ", res["orderId"])
print("Status: ", res["status"])
print("Executed Quantity: ", res["executedQty"])