def calculate_discount(amount, discount):
    return amount - (amount * discount / 100)


def add_payment(payment, payments=[]):
    payments.append(payment)
    return payments


def calculate_ratio(amount, total):
    return amount / total


print(calculate_ratio(100, 0))
