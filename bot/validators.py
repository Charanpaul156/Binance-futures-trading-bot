from __future__ import annotations

SUPPORTED_TYPES: list[str] = ["MARKET", "LIMIT"]
SUPPORTED_SIDES: list[str] = ["BUY", "SELL"]


def validate_symbol(symbol: str) -> str:
    if not symbol:
        raise ValueError("Symbol cannot be empty.")
    return symbol.upper()


def validate_side(side: str) -> str:
    side_u = side.upper()
    if side_u not in SUPPORTED_SIDES:
        raise ValueError("Side must be BUY or SELL.")
    return side_u


def validate_order_type(order_type: str) -> str:
    type_u = order_type.upper()
    if type_u not in SUPPORTED_TYPES:
        raise ValueError("Order type must be MARKET or LIMIT.")
    return type_u


def validate_quantity(quantity: str | float) -> float:
    try:
        qty = float(quantity)
    except (TypeError, ValueError) as exc:
        raise ValueError("Quantity must be a number.") from exc

    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")
    return qty


def validate_price(price: str | float | None) -> float:
    if price is None:
        raise ValueError("LIMIT order requires price.")

    try:
        price_f = float(price)
    except (TypeError, ValueError) as exc:
        raise ValueError("Price must be a number.") from exc

    if price_f <= 0:
        raise ValueError("Price must be positive.")
    return price_f

