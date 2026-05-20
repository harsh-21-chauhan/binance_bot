import argparse

from bot.orders import (
    market_order,
    limit_order
)

from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)


parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()


try:

    symbol = args.symbol.upper()
    side = args.side.upper()
    order_type = args.type.upper()
    quantity = args.quantity
    price = args.price

    validate_side(side)
    validate_order_type(order_type)
    validate_quantity(quantity)

    if order_type == "LIMIT":

        if price is None:
            raise ValueError("LIMIT order requires price")

        price(price)

        response = limit_order(
            symbol,
            side,
            quantity,
            price
        )

    else:

        response = market_order(
            symbol,
            side,
            quantity
        )

    print("\nOrder placed successfully\n")
    print(f"Symbol: {response['symbol']}")
    print(f"Order ID: {response['orderId']}")
    print(f"Status: {response['status']}")
    print(f"Side: {response['side']}")
    print(f"Quantity: {response['executedQty']}")
    if "avgPrice" in response:
     print(f"Average Price: {response['avgPrice']}")
   



except Exception as e:
    print("Error:", e)