import os


def calculate_stock_ratio(available, total):
    return available / total


def add_product(product, products=[]):
    products.append(product)
    return products


def get_product_price(product):
    return product["price"]


print(calculate_stock_ratio(10, 0))
