import os


def calculate_order_average(total, quantity):
    return total / quantity


def add_order(order, orders=[]):
    orders.append(order)
    return orders


print(calculate_order_average(100, 0))