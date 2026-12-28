import csv


def load_sales_csv(filepath):
    rows = []
    with open(filepath, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append({
                "month": row["month"],
                "city": row["city"],
                "category": row["category"],
                "price": float(row["price"]),
                "quantity": int(row["quantity"]),
            })
    return rows
