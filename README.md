## 📈 Sales Forecasting System

<p align="center">

![Python](https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite)
![Statsmodels](https://img.shields.io/badge/Statsmodels-Holt--Winters-0C55A5?style=for-the-badge)
![Power BI](https://img.shields.io/badge/Power_BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi)

</p>

---

## 🚀 Project Overview

Sales Forecasting System is an end-to-end Data Analytics project that simulates a real-world sales forecasting workflow.

The project generates historical sales data, stores it in a SQLite database, performs time series forecasting using the Holt-Winters Exponential Smoothing algorithm, exports forecast results to Excel, and visualizes business insights through an interactive Power BI dashboard.

The objective is to demonstrate a complete forecasting pipeline, from automated data generation and database management to predictive analytics and business-oriented visualization.

---

## ✨ Key Features

- End-to-End Sales Forecasting Pipeline
- Historical Sales Data Generation
- SQLite Database Integration
- Holt-Winters Time Series Forecasting
- Excel Forecast Export
- Interactive Power BI Dashboard
- Business KPI Visualization
- Production-ready Project Structure

---

## 💼 Business Problem

Sales forecasting plays a critical role in business planning, inventory management, budgeting, and resource allocation.

Organizations need reliable demand predictions to reduce operational costs, avoid stock shortages, and optimize production planning.

This project simulates that scenario by generating historical sales records, forecasting future demand using statistical time series methods, and presenting the results through an executive dashboard suitable for business decision-making.

---

## 🛠 Technology Stack

| Category | Technologies |
|-----------|--------------|
| Programming Language | Python 3.14.6 |
| Database | SQLite |
| Data Processing | Pandas, NumPy |
| Time Series Forecasting | Holt-Winters Exponential Smoothing |
| Statistical Library | Statsmodels |
| Visualization | Microsoft Power BI |
| Reports | Excel |
| Version Control | Git & GitHub |

---

## 📊 Dataset

Instead of relying on an external dataset, this project automatically generates a synthetic historical sales database representing daily business revenue.

The generated dataset contains one full year of historical sales observations stored inside a SQLite database.

##### Dataset Features

| Feature | Description |
|----------|-------------|
| Date | Sales date |
| Revenue | Daily sales revenue |

The generated data includes realistic daily fluctuations, seasonal behavior, and random variability, providing an appropriate time series for forecasting analysis.

---

## 🔮 Forecasting Model

The project uses the **Holt-Winters Exponential Smoothing** algorithm implemented through the Statsmodels library.

Holt-Winters is a classical forecasting technique specifically designed for time series containing trend and seasonal patterns.

The model analyzes historical observations and projects future sales for the next **180 days**, providing businesses with medium-term demand estimates suitable for operational planning.

---

## 📈 Power BI Dashboard

<div align="center">

##### Dashboard Overview

<img src="images/sales_forecasting_report.png" width="100%">

</div>

The dashboard summarizes forecasted sales through executive KPIs and interactive visualizations.

It includes:

- Projected Revenue KPI
- Average Daily Revenue KPI
- Peak Daily Revenue KPI
- Forecast Horizon KPI
- Sales Forecast Trend
- Interactive filtering capabilities

Project files:

- `sales_forecasting_dashboard.pbix`

---

## 📄 Generated Reports

After running the forecasting pipeline, the following output is automatically generated:

| File | Description |
|------|-------------|
| Sales_Forecast_2026.xlsx | Forecasted sales for the next 180 days |
| sales_trend.png | Historical sales and forecast visualization |

---

## 📁 Project Structure

```text
sales-forecasting-system/
│
├── data/
│   └── historical_sales.db
│
├── images/
│   └── sales_trend.png
│
├── reports/
│   └── sales_forecast_dashboard.pbix
│
├── results/
│   └── Sales_Forecast_2026.xlsx
│
├── src/
│   ├── data_generator.py
│   └── analytics_engine.py
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## 🔬 Forecasting Pipeline

The project follows a complete Data Analytics workflow for time series forecasting.

##### 1. Historical Data Generation

Synthetic daily sales data is automatically generated using Python, simulating realistic business revenue over one year.

The generated dataset includes:

- Daily variability
- Trend behavior
- Seasonal patterns
- Random fluctuations

---

##### 2. Database Storage

The generated sales data is stored in a SQLite database, providing a lightweight and portable relational database solution suitable for analytical applications.

---

##### 3. Data Loading

Historical sales records are retrieved directly from the SQLite database using SQL queries and loaded into Pandas for analysis.

---

##### 4. Time Series Forecasting

The forecasting model is built using the **Holt-Winters Exponential Smoothing** algorithm from the Statsmodels library.

The model captures trend and seasonal components to estimate future sales performance.

---

##### 5. Forecast Generation

After training the forecasting model, predictions are generated for the next **180 days**.

The resulting forecast is exported as an Excel file for further business analysis.

---

##### 6. Dashboard Visualization

Forecast results are presented through an interactive Power BI dashboard designed for business users.

The dashboard transforms statistical predictions into executive KPIs and visual insights that support strategic decision-making.

---

## 📈 Dashboard KPIs

The Power BI dashboard includes the following business indicators:

| KPI | Description |
|------|-------------|
| Projected Revenue | Total forecasted revenue over the prediction horizon |
| Average Daily Revenue | Mean projected daily revenue |
| Peak Daily Revenue | Highest projected daily sales value |
| Forecast Horizon | Number of forecasted days (180) |

These indicators allow decision-makers to quickly evaluate expected business performance.

---

## 📉 Sales Forecast Trend

The dashboard also includes a line chart displaying projected sales over time.

This visualization allows users to:

- Identify overall demand trends
- Observe seasonal behavior
- Detect expected peaks and valleys
- Analyze future business performance

The chart provides a clear representation of forecasted revenue across the complete prediction horizon.

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/mauriciocasanovas/sales-forecasting-system.git
```

Navigate to the project directory:

```bash
cd sales-forecasting-system
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

Run the complete forecasting pipeline:

```bash
python src/data_generator.py
python src/analytics_engine.py
```

The execution will automatically:

- Generate one year of historical sales data
- Store the data in a SQLite database
- Load the historical dataset
- Train the Holt-Winters forecasting model
- Generate a 180-day sales forecast
- Export the forecast to Excel
- Create the sales trend visualization
- Produce data ready for the Power BI dashboard

Open the Power BI dashboard to explore the forecast results interactively.

---

## 📈 Results

This project demonstrates how statistical forecasting techniques can support business planning by predicting future sales using historical data.

The combination of Python, SQLite, Holt-Winters forecasting, and Power BI provides a complete analytical workflow that transforms raw sales data into actionable business insights.

The dashboard provides an executive overview of:

- Forecasted sales trend
- Projected revenue
- Average daily revenue
- Peak daily revenue
- Forecast horizon
- Business performance indicators

---

## 📌 Conclusion

This project demonstrates the complete lifecycle of a sales forecasting solution, from historical data generation and database storage to predictive analytics and business visualization.

It combines Data Analytics, time series forecasting, SQL databases, and Business Intelligence tools to simulate a real-world sales planning environment.

**The result is a complete end-to-end forecasting project that reflects practical business analytics and decision-support workflows.**

---

## 👨‍💻 Author

**Mauricio Javier Casanovas Juárez**

GitHub: https://github.com/mauriciocasanovas

---