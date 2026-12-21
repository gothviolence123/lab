products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8}
}

top_sold_item = max(products, key=lambda k: products[k]["sold"])
all_income = sum(products[k]["price"] * products[k]["sold"] for k in products)
top_income_item = max(products, key=lambda k: products[k]["price"] * products[k]["sold"])

print("Самый продаваемый товар:", top_sold_item)
print("Общая выручка магазина:", all_income)
print("Товар с наибольшей выручкой:", top_income_item)
