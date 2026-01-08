import os
import json

def create_data_file_if_missing(filename="data.txt"):
    if not os.path.exists(filename):
        sample_data = [
            "Alice,Keyboard,2,4.5",
            "Bob,Mouse,1,3.2",
            "Alice,Monitor,1,120",
            "Charlie,USB Cable,5,1.5",
            "Bob,Keyboard,3,4.5",
            "Diana,Headphones,1,89.99",
            "Alice,USB Cable,10,1.2"
        ]
        with open(filename, "w", encoding="utf-8") as f:
            for line in sample_data:
                f.write(line + "\n")


def read_sales(filename="data.txt"):
    sales = []

    with open(filename, "r", encoding="utf-8") as f:
        print("data.txt content:")
        for line in f:
            line = line.strip()
            if not line:
                continue

            print(line)

            user, product, amount, price = line.split(",")
            amount = float(amount)
            price = float(price)

            sales.append({
                "user": user,
                "product": product,
                "amount": amount,
                "total": amount * price
            })

    return sales


def build_stats(sales):
    max_amount = max(s["amount"] for s in sales)
    max_amount_users = list({s["user"] for s in sales if s["amount"] == max_amount})

    total_by_user = {}
    for s in sales:
        total_by_user[s["user"]] = total_by_user.get(s["user"], 0) + s["total"]

    max_spent = max(total_by_user.values())
    max_spent_users = [u for u, v in total_by_user.items() if v == max_spent]

    avg_value = sum(s["total"] for s in sales) / len(sales)

    avg_amount = sum(s["amount"] for s in sales) / len(sales)

    amount_by_product = {}
    for s in sales:
        amount_by_product[s["product"]] = amount_by_product.get(s["product"], 0) + s["amount"]

    max_product_amount = max(amount_by_product.values())
    top_products = [p for p, a in amount_by_product.items() if a == max_product_amount]

    stats = {
        "max_single_purchase_by_amount": {
            "max_amount": max_amount,
            "users": max_amount_users
        },
        "max_total_spent": {
            "max_spent": max_spent,
            "users": max_spent_users
        },
        "average_purchase_value": avg_value,
        "average_purchase_amount": avg_amount,
        "top_sold_products_by_amount": {
            "max_total_amount": max_product_amount,
            "products": top_products
        }
    }

    return stats


if __name__ == "__main__":
    create_data_file_if_missing("data.txt")
    sales = read_sales("data.txt")

    stats = build_stats(sales)

    print("\n Calculated statistics:")
    for key, value in stats.items():
        print(f"{key}: {value}")

    with open("stats.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=4)

    print("\n stats.json file created successfully")
