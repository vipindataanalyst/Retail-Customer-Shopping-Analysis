# Customer Shopping Behavior & Spend Analysis (Python / Pandas)

An exploratory data analysis (EDA) project built with **Python (Pandas, NumPy, Matplotlib)** examining **3,900 customer shopping transactions** (`customer_shopping_behavior.csv`) to uncover category revenue drivers, age-group spending power, seasonal trends, subscription impact, and digital payment adoption.

## Analytics Preview
![Customer Shopping Behavior & Spend Analysis Dashboard](customer_shopping_python_dashboard.png)

## Key Performance Indicators
| Metric | Value |
| :--- | :--- |
| **Total Transactions** | 3,900 |
| **Total Revenue** | ₹127.32 Lakhs |
| **Average Purchase Value (AOV)** | ₹3,265 |
| **Subscription Rate** | 27.1% (1,057 Subscribers) |
| **Discount-Driven Orders** | 41.3% |
| **Average Review Rating** | 3.81 / 5.0 |

## Key Analytical Insights
- **Leading Product Categories:** **Clothing** dominated revenue at **₹56.82 L (1,715 orders)**, followed by **Accessories (₹31.94 L | 1,270 orders)**, **Footwear (₹23.97 L | 612 orders)**, and **Outerwear (₹14.59 L | 303 orders)**.
- **Core Spending Demographics:** Shoppers aged **26–35 (₹37.97 L)** and **36–45 (₹30.67 L)** generated **53.9%** of total revenue, outpacing both **18–25 (₹21.35 L)** and **56+ (₹16.11 L)** cohorts.
- **Subscription Value Lift:** Active subscribers spent an average of **₹3,431 per order**, compared to **₹3,203** for non-subscribers—a **7.1% higher AOV**.
- **Balanced Seasonal Demand:** Revenue stayed consistent across all four quarters—**Fall (₹32.13 L | 25.2%)**, **Winter (₹31.85 L | 25.0%)**, **Spring (₹31.76 L | 24.9%)**, and **Summer (₹31.59 L | 24.8%)**.
- **Payment Preferences:** **UPI (33.2%)** and **Credit Card (25.4%)** led checkout volume, while **Cash** accounted for just **11.1%** of total revenue.

## Repository Files
- `README.md` – Project overview, KPIs, and consumer behavior insights
- `customer_shopping_python_dashboard.png` – High-resolution Python EDA dashboard visual
- `customer_shopping_analysis.py` – End-to-end Pandas data cleaning, aggregation, and KPI pipeline
- `customer_shopping_summary.csv` – Aggregated category, age group, season, and payment summary dataset

## Tools & Libraries Used
- **Python 3** (`pandas`, `numpy`, `matplotlib`)
