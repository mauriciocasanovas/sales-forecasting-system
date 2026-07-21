import os
import sqlite3

import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing


def load_sales_data():
    """Load historical sales data from the SQLite database."""

    conn = sqlite3.connect("../data/ecommerce_sales.db")

    query = """
    SELECT
        date,
        total_sales,
        AVG(total_sales) OVER (
            ORDER BY date
            ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ) AS moving_average_7d
    FROM historical_sales
    """

    df = pd.read_sql(query, conn, parse_dates=["date"])
    conn.close()

    return df


def generate_forecast(df):
    """Generate a 180-day sales forecast using the Holt-Winters model."""

    df = df.set_index("date").resample("D").sum()

    model = ExponentialSmoothing(
        df["total_sales"],
        trend="add",
        seasonal="add",
        seasonal_periods=7,
    ).fit()

    return model.forecast(180)


if __name__ == "__main__":

    print("Starting Sales Forecast Engine...")

    os.makedirs("../results", exist_ok=True)
    os.makedirs("../images", exist_ok=True)

    sales_data = load_sales_data()

    forecast = generate_forecast(sales_data)

    forecast_df = forecast.reset_index()
    forecast_df.columns = ["Fecha", "Venta_Proyectada"]

    excel_path = "../results/Sales_Forecast_2026.xlsx"
    forecast_df.to_excel(excel_path, index=False)

    plt.figure(figsize=(12, 6))

    plt.plot(
        sales_data["date"],
        sales_data["total_sales"],
        label="Historical Sales",
        alpha=0.4,
    )

    plt.plot(
        forecast.index,
        forecast.values,
        label="Sales Forecast (Next 6 Months)",
        linewidth=2,
    )

    plt.title("Historical Sales vs Forecast (Holt-Winters)")
    plt.xlabel("Date")
    plt.ylabel("Sales Amount ($)")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.7)

    image_path = "../images/sales_trend.png"
    plt.savefig(image_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Forecast saved successfully: {excel_path}")
    print(f"Chart saved successfully: {image_path}")