def calculate_shipping_cost(weight: float, rate: float) -> float:
    return weight * rate


def calculate_total(amount: float, shipping: float) -> float:
    return amount + shipping