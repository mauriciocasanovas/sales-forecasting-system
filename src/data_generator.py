import sqlite3
from datetime import datetime, timedelta

import numpy as np
import pandas as pd


def generate_data(db_path="../data/ecommerce_sales.db"):
    """Generate a synthetic sales dataset and store it in a SQLite database."""

    start_date = datetime(2024, 1, 1)
    days = 730

    dates = [start_date + timedelta(days=i) for i in range(days)]

    np.random.seed(42)

    base_sales = 500
    daily_growth = 0.8
    noise = np.random.normal(0, 40, days)

    data = {
        "date": dates,
        "total_sales": [
            int(
                base_sales
                + (i * daily_growth)
                + (120 if date.weekday() >= 5 else 0)
                + random_noise
            )
            for i, (date, random_noise) in enumerate(zip(dates, noise))
        ],
        "transactions": np.random.randint(45, 110, days),
        "category": np.random.choice(
            ["Electronics", "Home", "Fashion", "Sports"],
            days,
        ),
    }

    df = pd.DataFrame(data)

    conn = sqlite3.connect(db_path)
    df.to_sql("historical_sales", conn, if_exists="replace", index=False)
    conn.close()

    print(f"Database created successfully: {db_path}")
    print(f"Total records: {len(df)}")


if __name__ == "__main__":
    generate_data()