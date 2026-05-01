def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper().strip()
    if not symbol:
        raise ValueError("Symbol cannot be empty.")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper().strip()
    if side not in ['BUY', 'SELL']:
        raise ValueError(f"Invalid side '{side}'. Must be 'BUY' or 'SELL'.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper().strip()
    if order_type not in ['MARKET', 'LIMIT', 'STOP_MARKET']:
        raise ValueError(f"Invalid order type '{order_type}'. Supported: MARKET, LIMIT, STOP_MARKET.")
    return order_type

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    return quantity

def validate_price(price: float, order_type: str) -> float:
    if order_type in ['LIMIT', 'STOP_MARKET']:
        if price is None or price <= 0:
            raise ValueError(f"Price must be provided and greater than 0 for {order_type} orders.")
    return price
