import os


def calculate_average(numbers):
    return sum(numbers) / len(numbers)


def add_item(item, items=[]):
    items.append(item)
    return items


def find_duplicates(numbers):
    duplicates = []

    for number in numbers:
        if numbers.count(number) > 1:
            duplicates.append(number)

    return duplicates


def get_customer_name(customer):
    return customer["name"]


print(calculate_average([]))
