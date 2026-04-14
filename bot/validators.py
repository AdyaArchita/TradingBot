import logging

logger = logging.getLogger("trading_bot.validators")

VALID_SIDES = ["BUY", "SELL"]
VALID_TYPES = ["MARKET", "LIMIT", "BALANCE"]

def validate_symbol(symbol: str) -> str:
    """
    Ensures the symbol is properly formatted for Binance USDT-M Futures.
    Example: btcusdt -> BTCUSDT
    """
    if not symbol:
        raise ValueError("Symbol cannot be empty.")
    
    formatted = symbol.upper().strip()
    if not formatted.endswith("USDT"):
        raise ValueError(f"Invalid symbol '{symbol}'. Symbol must end with 'USDT' (e.g., BTCUSDT).")
    
    return formatted

def validate_side(side: str) -> str:
    """
    Validates the trade side.
    """
    formatted = side.upper().strip()
    if formatted not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Must be one of {VALID_SIDES}.")
    return formatted

def validate_order_type(order_type: str) -> str:
    """
    Validates the order type.
    """
    formatted = order_type.upper().strip()
    if formatted not in VALID_TYPES:
        raise ValueError(f"Invalid order type '{order_type}'. Must be one of {VALID_TYPES}.")
    return formatted

def validate_number(value: float, field_name: str) -> float:
    """
    Validates that a string/number is a positive float.
    """
    try:
        val = float(value)
        if val <= 0:
            raise ValueError(f"{field_name} must be greater than zero.")
        return val
    except (TypeError, ValueError):
        raise ValueError(f"Invalid {field_name}: '{value}'. Must be a valid positive number.")
