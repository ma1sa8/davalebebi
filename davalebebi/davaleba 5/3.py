from functools import reduce

products = [
    ("Keyboard", 49.99, 3),
    ("Mouse", 19.99, 0),
    ("Monitor", 159.99, 2),
    ("USB Cable", 4.99, 10),
    ("Headphones", 89.99, 1)
]

available_products = list(filter(lambda p: p[2] > 0, products))

product_totals = list(map(lambda p: p[1] * p[2], available_products))

total_value = reduce(
    lambda acc, p: acc + p[1] * p[2],
    available_products,
    0
)

print(available_products)
print(product_totals)
print(total_value)
