# 🛒 E-Commerce Conversion Rate Analysis

A data analytics project that analyzes session-level e-commerce data to understand the customer conversion funnel and how conversion rate varies by traffic source, device, and time. Built as part of a Data Analytics internship project submission for **CodeTech IT Solutions**.

---

## 📌 Project Overview

This project explores a simulated dataset of ~58,000 e-commerce website sessions across 2024, tracking each session through the funnel stages: **Product View → Add to Cart → Reach Checkout → Purchase**. The goal is to demonstrate core data analytics skills: funnel analysis, segmentation, and visualization using Python.

**Key questions answered:**
- What is the overall conversion rate, and where do users drop off in the funnel?
- How does conversion rate trend across the year?
- Which traffic source converts best (Organic, Paid, Social, Email, Direct, Referral)?
- Which device type (Mobile, Desktop, Tablet) converts best?
- How does traffic source interact with device to affect conversion?
- Which traffic source drives the highest average order value?

---

## 🗂️ Project Structure

```
ecommerce_conversion_rate/
│
├── data/
│   └── ecommerce_sessions.csv          # Session-level funnel dataset
│
├── outputs/
│   ├── 01_conversion_funnel.png
│   ├── 02_monthly_conversion_trend.png
│   ├── 03_conversion_by_source.png
│   ├── 04_conversion_by_device.png
│   ├── 05_sessions_by_source.png
│   ├── 06_source_device_heatmap.png
│   ├── 07_aov_by_source.png
│   ├── 08_funnel_dropoff.png
│   └── summary_report.txt              # Auto-generated text summary
│
├── generate_data.py                    # Script to generate the synthetic dataset
├── ecommerce_conversion_analysis.py    # Main analysis & visualization script
├── requirements.txt
└── README.md
```

---

## 🧰 Tech Stack

- **Python 3**
- **Pandas** — data manipulation & aggregation
- **Matplotlib** — chart rendering
- **Seaborn** — statistical visualization styling

---

## 📊 Dataset

The dataset (`data/ecommerce_sessions.csv`) contains ~58,000 session records with the following fields:

| Column | Description |
|---|---|
| `SessionID` | Unique session identifier |
| `Date` | Date of the session |
| `TrafficSource` | Organic Search, Paid Search, Social Media, Email, Direct, or Referral |
| `Device` | Mobile, Desktop, or Tablet |
| `Viewed` | 1 if the user viewed a product (always 1, defines the session) |
| `AddedToCart` | 1 if the user added an item to cart |
| `ReachedCheckout` | 1 if the user proceeded to checkout |
| `Purchased` | 1 if the user completed the purchase |
| `OrderValue` | Order value in $ (0 if no purchase) |

> Note: The dataset is synthetically generated with realistic funnel drop-off behavior (e.g. Email and Direct traffic convert best, Mobile underperforms Desktop, holiday months see higher conversion and order values) to simulate real-world e-commerce analytics. You can replace `data/ecommerce_sessions.csv` with exported data from Google Analytics, Shopify, or your own backend — just match the column names.

---

## ▶️ How to Run

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/ecommerce-conversion-rate.git
   cd ecommerce-conversion-rate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **(Optional) Regenerate the dataset**
   ```bash
   python generate_data.py
   ```

4. **Run the analysis**
   ```bash
   python ecommerce_conversion_analysis.py
   ```

5. Check the `outputs/` folder for all generated charts and the summary report.

---

## 📈 Sample Visualizations

| Chart | Insight |
|---|---|
| Conversion Funnel | Visualizes session volume at each funnel stage |
| Monthly Conversion Trend | Tracks how conversion rate moves across the year |
| Conversion by Traffic Source | Identifies which channel converts best |
| Conversion by Device | Shows device-level conversion performance |
| Sessions by Traffic Source (Pie) | Shows where traffic volume comes from |
| Source × Device Heatmap | Pinpoints the best source-device combinations |
| Average Order Value by Source | Reveals which channel brings higher-value customers |
| Funnel Drop-off Rate | Highlights the biggest leak point in the funnel |

---

## 🔍 Key Insights (from this dataset)

- Overall conversion rate is approximately **12%**, with the largest drop-off occurring between **product view and cart addition**.
- **Email** and **Direct** traffic convert significantly better than Social Media, suggesting high purchase intent from these channels.
- **Desktop** sessions convert better than Mobile, despite Mobile driving the majority of traffic volume — a strong optimization opportunity.
- **November–December** shows the highest conversion rates and order values, consistent with holiday shopping behavior.
- **Social Media** drives high traffic volume but the lowest conversion rate, indicating a need for better landing page alignment or retargeting.

---

## 🚀 Future Improvements

- Add cohort and retention analysis
- Build an A/B testing framework for funnel optimization experiments
- Add a customer-level (not just session-level) view to study repeat purchase behavior
- Build an interactive dashboard (Plotly Dash / Power BI / Tableau)
- Apply funnel drop-off prediction using logistic regression / ML models

---

## 👤 Author

Submitted as part of a Data Analytics Internship project at **CodeTech IT Solutions**.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
