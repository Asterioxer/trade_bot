from typing import Any, Optional

def validate_symbol(symbol: str) -> None:
    """
    Validates that the symbol is uppercase, ends with 'USDT', and has a minimum length of 6 characters.
    """
    if not isinstance(symbol, str):
        raise ValueError("Symbol must be a string.")
    if symbol != symbol.upper():
        raise ValueError("Symbol must be uppercase (e.g., BTCUSDT).")
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end in USDT (e.g., BTCUSDT).")
    if len(symbol) < 6:
        raise ValueError("Symbol must be at least 6 characters long.")

def validate_side(side: str) -> None:
    """
    Validates that the side is either 'BUY' or 'SELL'.
    """
    if side not in ("BUY", "SELL"):
        raise ValueError("Side must be BUY or SELL.")

def validate_order_type(order_type: str) -> None:
    """
    Validates that the order type is MARKET, LIMIT, or STOP_MARKET.
    """
    if order_type not in ("MARKET", "LIMIT", "STOP_MARKET"):
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_MARKET.")

def validate_quantity(quantity: Any) -> None:
    """
    Validates that quantity is a positive float.
    """
    try:
        val = float(quantity)
    except (TypeError, ValueError):
        raise ValueError("Quantity must be a valid float.")
    if val <= 0:
        raise ValueError("Quantity must be a positive float.")

def validate_price(price: Any, order_type: str) -> None:
    """
    Validates price: required and positive float if LIMIT, None if MARKET.
    """
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        try:
            val = float(price)
        except (TypeError, ValueError):
            raise ValueError("Price must be a valid float.")
        if val <= 0:
            raise ValueError("Price must be a positive float for LIMIT orders.")
    elif order_type == "MARKET":
        if price is not None:
            raise ValueError("Price must be None for MARKET orders.")

def validate_stop_price(stop_price: Any, order_type: str) -> None:
    """
    Validates stop_price: required and positive float if STOP_MARKET, None otherwise.
    """
    if order_type == "STOP_MARKET":
        if stop_price is None:
            raise ValueError("Stop price is required for STOP_MARKET orders.")
        try:
            val = float(stop_price)
        except (TypeError, ValueError):
            raise ValueError("Stop price must be a valid float.")
        if val <= 0:
            raise ValueError("Stop price must be a positive float for STOP_MARKET orders.")
    else:
        if stop_price is not None:
            raise ValueError(f"Stop price must be None for {order_type} orders.")
