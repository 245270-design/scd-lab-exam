RATES = {
    "standard": 100,
    "priority": 150,
    "express": 200
}
def calculate_fee(kind: str, quantity: int) -> int:
    if quantity < 1:
        raise ValueError("Invalid quantity")
    if kind not in RATES:
        raise ValueError("Unknown delivery type")
    return quantity * RATES[kind]