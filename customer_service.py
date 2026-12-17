
import os


def calculate_average(numbers):
    return sum(numbers) / len(numbers)


def get_customer_name(customer):
    return customer["name"]


def add_product(product, products=[]):
    products.append(product)
    return products


def find_duplicates(numbers):
    duplicates = []

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j]:
                duplicates.append(numbers[i])

    return duplicates


print(calculate_average([]))
print(get_customer_name({}))
