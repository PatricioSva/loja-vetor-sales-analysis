
"""Reproducible sales data cleaning, analysis, and ML preparation pipeline."""

from pathlib import Path

import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"


def clean_sales(raw_sales: pd.DataFrame):
    """Clean sales records and return an audit of removed records."""

    df = raw_sales.copy()

    df["order_id"] = df["order_id"].fillna("").astype(str).str.strip()
    df["status"] = df["status"].fillna("").astype(str).str.strip()

    df["quantity"] = pd.to_numeric(
        df["quantity"], errors="coerce"
    )

    for column in ("unit_price", "unit_cost"):
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    df["date"] = pd.to_datetime(
        df["date"], errors="coerce"
    )

    removal_reasons = {}

    # Define data validation criteria in priority order.
    criteria = [
        ("missing_order_id", df["order_id"].eq("")),

        ("incomplete_order", df["status"].ne("Completed")),

        (
            "invalid_values",
            df["quantity"].le(0)
            | df["quantity"].isna()
            | df["unit_price"].le(0)
            | df["unit_price"].isna()
            | df["unit_cost"].lt(0)
            | df["unit_cost"].isna()
            | df["date"].isna(),
        ),
    ]

    # Remove invalid records and document each removal.
    for name, condition in criteria:
        mask = condition.loc[df.index]

        removal_reasons[name] = int(mask.sum())

        df = df.loc[~mask].copy()

    # Remove duplicate orders.
    duplicates = df.duplicated(
        subset="order_id", keep="first"
    )

    removal_reasons["duplicate_orders"] = int(
        duplicates.sum()
    )

    df = df.loc[~duplicates].copy()

    if df.empty:
        raise ValueError(
            "No valid sales records remain after cleaning."
        )

    # Calculate financial indicators.
    df["revenue"] = (
        df["quantity"] * df["unit_price"]
    ).round(2)

    df["total_cost"] = (
        df["quantity"] * df["unit_cost"]
    ).round(2)

    df["gross_profit"] = (
        df["revenue"] - df["total_cost"]
    ).round(2)

    df = df.sort_values(
        ["date", "order_id"]
    ).reset_index(drop=True)

    return df, removal_reasons


def analyze_sales(
    sales: pd.DataFrame,
    targets: pd.DataFrame
):
    """Generate sales performance and business analytics reports."""

    # Sales performance by channel.
    channel_summary = sales.groupby(
        "channel", as_index=False
    ).agg(
        orders=("order_id", "nunique"),
        units=("quantity", "sum"),
        revenue=("revenue", "sum"),
        total_cost=("total_cost", "sum"),
        gross_profit=("gross_profit", "sum"),
    )

    # Product performance analysis.
    product_summary = sales.groupby(
        ["category", "product"], as_index=False
    ).agg(
        orders=("order_id", "nunique"),
        units=("quantity", "sum"),
        revenue=("revenue", "sum"),
        total_cost=("total_cost", "sum"),
        gross_profit=("gross_profit", "sum"),
    )

    product_summary["gross_margin_pct"] = (
        product_summary["gross_profit"]
        / product_summary["revenue"]
        * 100
    ).round(2)

    product_summary = product_summary.sort_values(
        ["units", "revenue"],
        ascending=False
    ).reset_index(drop=True)

    product_summary.insert(
        0,
        "rank",
        range(1, len(product_summary) + 1),
    )

    # Sales performance by category.
    category_summary = sales.groupby(
        "category", as_index=False
    ).agg(
        units=("quantity", "sum"),
        revenue=("revenue", "sum"),
        gross_profit=("gross_profit", "sum"),
    )

    targets = targets.copy()

    targets["revenue_target"] = pd.to_numeric(
        targets["revenue_target"],
        errors="raise"
    )

    target_comparison = targets.merge(
        category_summary,
        on="category",
        how="left",
        validate="one_to_one",
    )

    for column in ("units", "revenue", "gross_profit"):
        target_comparison[column] = (
            target_comparison[column].fillna(0)
        )

    target_comparison["target_difference"] = (
        target_comparison["revenue"]
        - target_comparison["revenue_target"]
    ).round(2)

    target_comparison["status"] = (
        target_comparison["target_difference"]
        .ge(0)
        .map({
            True: "Achieved",
            False: "Below Target"
        })
    )

    # Prepare daily aggregated data for future ML experiments.
    daily_summary = sales.groupby(
        "date", as_index=False
    ).agg(
        orders=("order_id", "nunique"),
        units=("quantity", "sum"),
        revenue=("revenue", "sum"),
        gross_profit=("gross_profit", "sum"),
    )

    daily_summary["day_of_month"] = (
        daily_summary["date"].dt.day
    )

    daily_summary["day_of_week"] = (
        daily_summary["date"].dt.dayofweek
    )

    return {
        "channels": channel_summary,
        "products": product_summary,
        "targets": target_comparison,
        "daily_ml": daily_summary,
    }


def save_results(
    sales: pd.DataFrame,
    reports: dict,
    removal_reasons: dict,
    destination=OUTPUT_DIR,
):
    """Export analytical reports, cleaning audit, and visualizations."""

    destination.mkdir(
        exist_ok=True, parents=True
    )

    # Export cleaned sales records.
    sales.to_csv(
        destination / "clean_sales.csv",
        index=False
    )

    # Export analytical reports.
    for name, dataframe in reports.items():
        dataframe.to_csv(
            destination / f"{name}.csv",
            index=False
        )

    # Export the data cleaning audit.
    audit = pd.DataFrame([
        {
            "reason": reason,
            "removed_records": count
        }
        for reason, count in removal_reasons.items()
    ])

    audit.to_csv(
        destination / "cleaning_audit.csv",
        index=False
    )

    # Revenue by sales channel.
    channels = reports["channels"].sort_values(
        "revenue", ascending=False
    )

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.bar(
        channels["channel"],
        channels["revenue"]
    )

    ax.set_ylabel("Revenue (BRL)")

    ax.set_title(
        "Loja Vetor | Revenue by Channel - September 2026 (Synthetic)"
    )

    fig.tight_layout()

    fig.savefig(
        destination / "revenue_by_channel.png",
        dpi=150
    )

    plt.close(fig)

    # Gross profit of the seven highest-volume products.
    top_products = reports["products"].head(7).iloc[::-1]

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.barh(
        top_products["product"],
        top_products["gross_profit"]
    )

    ax.set_xlabel("Gross Profit (BRL)")

    ax.set_title(
        "Loja Vetor | Gross Profit of Top 7 Products by Units Sold"
    )

    fig.tight_layout()

    fig.savefig(
        destination / "product_profit.png",
        dpi=150
    )

    plt.close(fig)


def run():
    """Execute the complete sales data analysis pipeline."""

    raw_sales = pd.read_csv(
        DATA_DIR / "raw_sales.csv",
        dtype={"order_id": "string"}
    )

    targets = pd.read_csv(
        DATA_DIR / "targets.csv"
    )

    sales, removal_reasons = clean_sales(raw_sales)

    reports = analyze_sales(sales, targets)

    save_results(sales, reports, removal_reasons)

    print(
        f"Loja Vetor | Synthetic data | "
        f"Raw records: {len(raw_sales)} | "
        f"Valid records: {len(sales)} | "
        f"Removed: {sum(removal_reasons.values())}"
    )

    print(
        f"Revenue: BRL {sales.revenue.sum():,.2f} | "
        f"Gross profit: BRL {sales.gross_profit.sum():,.2f}"
    )

    print(
        f"Units sold: {int(sales.quantity.sum())} | "
        f"Orders: {sales.order_id.nunique()}"
    )

    print(
        "CSV reports and charts are available in output/."
    )

    return sales, reports, removal_reasons


if __name__ == "__main__":
    run()
