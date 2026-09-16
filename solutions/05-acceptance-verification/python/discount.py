def calculate_tiered_discount(subtotal: float) -> float:
    """
    Production-grade Tiered Discount Calculator:
    - Over or equal to $200: 20% discount
    - Over or equal to $100: 10% discount
    - Under $100: No discount
    - Boundary and edge case handling:
      * Negative subtotal raises ValueError
      * Zero subtotal returns 0.0
      * Result rounded to 2 decimal places
    """
    if subtotal < 0:
        raise ValueError(f"Subtotal cannot be negative: {subtotal}")
    if subtotal == 0:
        return 0.0

    if subtotal >= 200.0:
        discounted = subtotal * 0.8
    elif subtotal >= 100.0:
        discounted = subtotal * 0.9
    else:
        discounted = subtotal

    return round(discounted, 2)
