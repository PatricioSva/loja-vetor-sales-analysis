
"""Generate a reproducible synthetic sales dataset for Loja Vetor."""

from pathlib import Path
import csv
import random
from datetime import date, timedelta


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

PRODUCTS = [
    ("Wireless Mouse", "Peripherals", 79.90, 36.20),
    ("Mechanical Keyboard", "Peripherals", 239.90, 116.00),
    ("Mousepad", "Peripherals", 39.90, 14.50),
    ("USB-C Hub", "Accessories", 129.90, 58.20),
    ("USB-C Cable", "Accessories", 29.90, 9.50),
    ("Laptop Stand", "Accessories", 89.90, 39.00),
    ("500 GB SSD", "Storage", 279.90, 190.00),
    ("64 GB Flash Drive", "Storage", 59.90, 27.50),
    ("Headset", "Audio", 179.90, 88.00),
    ("USB Microphone", "Audio", 249.90, 142.00),
]

CHANNELS = ["Physical Store", "Website", "Marketplace"]

FIELDS = [
    "order_id",
    "date",
    "product",
    "category",
    "channel",
    "quantity",
    "unit_price",
    "unit_cost",
    "status",
]

TARGETS = [
    ("Peripherals", 10000.0),
    ("Accessories", 9000.0),
    ("Storage", 10000.0),
    ("Audio", 8000.0),
]


def generate_data():
    """Generate synthetic sales records and revenue targets."""

    DATA_DIR.mkdir(exist_ok=True)

    rng = random.Random(20261121)

    rows = []
    start_date = date(2026, 9, 1)

    # Generate 210 valid orders across 30 days.
    for day in range(30):
        current_date = (
            start_date + timedelta(days=day)
        ).isoformat()

        for order in range(7):
            product, category, price, cost = rng.choice(PRODUCTS)

            rows.append([
                f"V{day * 7 + order + 1:04d}",
                current_date,
                product,
                category,
                rng.choices(CHANNELS, weights=[5, 3, 2])[0],
                rng.choice([1, 1, 1, 2, 2, 3]),
                f"{price:.2f}",
                f"{cost:.2f}",
                "Completed",
            ])

    # Add intentional data quality issues for cleaning exercises.

    # Duplicate order.
    rows.append(rows[9].copy())

    # Canceled order.
    rows.append([
        "V9991", "2026-09-18", "Mousepad",
        "Peripherals", "Website", 2,
        "39.90", "14.50", "Canceled",
    ])

    # Invalid quantity.
    rows.append([
        "V9992", "2026-09-20", "USB-C Cable",
        "Accessories", "Physical Store", 0,
        "29.90", "9.50", "Completed",
    ])

    # Missing order identifier.
    rows.append([
        "", "2026-09-21", "USB-C Hub",
        "Accessories", "Marketplace", 1,
        "129.90", "58.20", "Completed",
    ])

    # Export raw sales data.
    with (DATA_DIR / "raw_sales.csv").open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.writer(file)
        writer.writerow(FIELDS)
        writer.writerows(rows)

    # Export synthetic revenue targets.
    with (DATA_DIR / "targets.csv").open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.writer(file)
        writer.writerow(["category", "revenue_target"])
        writer.writerows(TARGETS)

    return len(rows)


if __name__ == "__main__":
    print(
        f"{generate_data()} synthetic records generated, "
        "including 4 records for data cleaning."
    )
