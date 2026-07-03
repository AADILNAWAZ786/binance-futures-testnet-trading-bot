from decimal import Decimal, InvalidOperation


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol.
    """
    if not symbol:
        raise ValueError("Symbol is required.")

    symbol = symbol.strip().upper()

    if len(symbol) < 6:
        raise ValueError("Invalid trading symbol.")

    return symbol


def validate_side(side: str) -> str:
    """
    Validate BUY or SELL.
    """
    if not side:
        raise ValueError("Side is required.")

    side = side.strip().upper()

    if side not in VALID_SIDES:
        raise ValueError("Side must be BUY or SELL.")

    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate MARKET or LIMIT.
    """
    if not order_type:
        raise ValueError("Order type is required.")

    order_type = order_type.strip().upper()

    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("Order type must be MARKET or LIMIT.")

    return order_type


def validate_quantity(quantity) -> str:
    """
    Quantity must be a positive decimal.
    Binance accepts quantity as a string.
    """
    try:
        quantity = Decimal(str(quantity))

        if quantity <= 0:
            raise ValueError

        return str(quantity)

    except (InvalidOperation, ValueError):
        raise ValueError("Quantity must be greater than 0.")


def validate_price(price) -> str:
    """
    Price must be a positive decimal.
    """
    try:
        price = Decimal(str(price))

        if price <= 0:
            raise ValueError

        return str(price)

    except (InvalidOperation, ValueError):
        raise ValueError("Price must be greater than 0.")


def validate_order(
    symbol,
    side,
    order_type,
    quantity,
    price=None,
):
    """
    Validate the complete order request.
    Returns cleaned values.
    """

    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")

        price = validate_price(price)

    return {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
        "price": price,
    }