def calculate_tiered_discount(subtotal: float) -> float:
    """
    Calculates final discounted price based on tiers:
    - Over $200: 20% discount
    - Over $100: 10% discount
    - Otherwise: No discount

    WARNING: This naive implementation was written without edge-case verification!
    It contains boundary, negative value, and precision bugs.
    """
    if subtotal > 200:
        return subtotal * 0.8
    elif subtotal > 100:
        return subtotal * 0.9
    else:
        return subtotal
