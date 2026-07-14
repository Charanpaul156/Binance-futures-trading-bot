import argparse
import sys
from typing import Optional

from bot.orders import OrderManager
from bot.validators import (
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
    validate_order_type,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading pair symbol, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument("--type", required=True, help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity")
    parser.add_argument("--price", required=False, help="Limit price (required for LIMIT orders)")
    return parser


def main(argv: Optional[list[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    symbol = validate_symbol(args.symbol)
    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    quantity = validate_quantity(args.quantity)

    price = None
    if order_type == "LIMIT":
        price = validate_price(args.price)

    print("\n========== ORDER REQUEST ==========")
    print(f"Symbol     : {symbol}")
    print(f"Side       : {side}")
    print(f"Type       : {order_type}")
    print(f"Quantity   : {quantity}")
    if price is not None:
        print(f"Price      : {price}")

    print("\nSubmitting order...\n")

    manager = OrderManager()
    try:
        response = manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )
    except Exception as exc:  # keep behavior: surface failure to user
        print("\n❌ Order Failed")
        print(exc)
        return 1

    print("========== ORDER RESPONSE ==========")
    # Keep keys consistent with python-binance response.
    print(f"Order ID      : {response.get('orderId')}")
    print(f"Status        : {response.get('status')}")
    print(f"Executed Qty  : {response.get('executedQty')}")
    print(f"Original Qty  : {response.get('origQty')}")
    print(f"Side          : {response.get('side')}")
    print(f"Order Type    : {response.get('type')}")
    print(f"Price         : {response.get('price')}")
    print(f"Average Price : {response.get('avgPrice', 'N/A')}")

    print("\n✅ Order placed successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

