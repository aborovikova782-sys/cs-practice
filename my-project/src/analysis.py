from collections import defaultdict
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from load_data import load_sales_csv

BASE_DIR = Path(__file__).resolve().parent.parent
MONTH_ORDER = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь"]


def count_rows(rows):
    return len(rows)


def add_revenue(rows):
    for item in rows:
        item["revenue"] = item["price"] * item["quantity"]
    return rows


def total_revenue(rows):
    return sum(item["revenue"] for item in rows)


def average_price(rows):
    if not rows:
        return 0.0
    return sum(item["price"] for item in rows) / len(rows)


def group_sum(rows, key_field, value_field="revenue"):
    totals = defaultdict(float)
    for item in rows:
        totals[item[key_field]] += item[value_field]
    return dict(totals)


def top_category(category_totals):
    return max(category_totals.items(), key=lambda pair: pair[1])


def compare_two_cities(city_totals, city_a, city_b):
    return city_totals.get(city_a, 0.0), city_totals.get(city_b, 0.0)


def run_numpy_block(rows):
    prices = np.array([item["price"] for item in rows], dtype=float)
    quantities = np.array([item["quantity"] for item in rows], dtype=float)

    print("=== NumPy ===")
    print("prices.shape:", prices.shape)
    print("mean:", round(float(prices.mean()), 2), "max:", float(prices.max()))

    above_average = prices[prices > prices.mean()]
    print("above average count:", len(above_average))

    table = np.column_stack((prices, quantities))
    print("table.shape:", table.shape)
    print("table[:3, :2]:\n", table[:3, :2])


def save_charts(rows, category_totals, month_totals):
    charts_dir = BASE_DIR / "charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    months_sorted = [m for m in MONTH_ORDER if m in month_totals]
    month_values = [month_totals[m] for m in months_sorted]

    fig, ax = plt.subplots()
    ax.plot(months_sorted, month_values, marker="o")
    ax.set_title("Выручка по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Выручка, руб.")
    fig.savefig(charts_dir / "line_by_time.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    categories = list(category_totals.keys())
    cat_values = [category_totals[c] for c in categories]

    fig, ax = plt.subplots()
    ax.bar(categories, cat_values)
    ax.set_ylim(bottom=0)
    ax.set_title("Выручка по категориям")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка, руб.")
    fig.savefig(charts_dir / "bar_by_category.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    prices = [item["price"] for item in rows]
    fig, ax = plt.subplots()
    ax.hist(prices, bins=12)
    ax.set_title("Распределение цен товаров")
    ax.set_xlabel("Цена, руб.")
    ax.set_ylabel("Количество записей")
    fig.savefig(charts_dir / "hist_distribution.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    quantities = [item["quantity"] for item in rows]
    fig, ax = plt.subplots()
    ax.scatter(prices, quantities)
    ax.set_title("Связь цены и количества")
    ax.set_xlabel("Цена, руб.")
    ax.set_ylabel("Количество, шт.")
    fig.savefig(charts_dir / "scatter_two_cols.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


def main():
    csv_path = BASE_DIR / "data" / "source.csv"
    rows = add_revenue(load_sales_csv(csv_path))
    total_rows = count_rows(rows)
    total_rev = total_revenue(rows)
    avg_price = average_price(rows)
    cat_totals = group_sum(rows, "category", "revenue")
    month_totals = group_sum(rows, "month", "revenue")
    city_totals = group_sum(rows, "city", "revenue")
    best_cat, best_cat_val = top_category(cat_totals)
    msk_val, spb_val = compare_two_cities(city_totals, "Москва", "Санкт-Петербург")
    avg_check = total_rev / total_rows if total_rows else 0.0

    lines = [
        f"Строк в файле: {total_rows}",
        f"Общая выручка: {total_rev:.0f} руб.",
        f"Средняя цена товара: {avg_price:.2f} руб.",
        f"Самая доходная категория: {best_cat} ({best_cat_val:.0f} руб.)",
        f"Выручка в Москве: {msk_val:.0f} руб.",
        f"Выручка в Санкт-Петербурге: {spb_val:.0f} руб.",
        f"Средняя выручка на строку: {avg_check:.2f} руб.",
        "Выручка по месяцам: "
        + ", ".join(f"{m}: {month_totals.get(m, 0):.0f} руб." for m in MONTH_ORDER),
    ]

    report_text = "\n".join(lines)
    print(report_text)

    results_dir = BASE_DIR / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    with open(results_dir / "answers.txt", mode="w", encoding="utf-8") as out:
        out.write(report_text + "\n")

    run_numpy_block(rows)
    save_charts(rows, cat_totals, month_totals)


if __name__ == "__main__":
    main()
