"""
Generates a synthetic e-commerce session-level dataset covering
website visits, funnel stages (view -> cart -> checkout -> purchase),
across traffic sources, device types, and 12 months of activity.
"""

import pandas as pd
import numpy as np

np.random.seed(11)

start_date = "2024-01-01"
end_date = "2024-12-31"
dates = pd.date_range(start_date, end_date, freq="D")

traffic_sources = ["Organic Search", "Paid Search", "Social Media", "Email", "Direct", "Referral"]
source_probs = [0.28, 0.20, 0.18, 0.12, 0.14, 0.08]

devices = ["Mobile", "Desktop", "Tablet"]
device_probs = [0.58, 0.34, 0.08]

# baseline conversion behavior per source (probability of moving to next funnel stage)
source_funnel = {
    "Organic Search": {"cart": 0.32, "checkout": 0.55, "purchase": 0.68},
    "Paid Search":    {"cart": 0.38, "checkout": 0.58, "purchase": 0.70},
    "Social Media":   {"cart": 0.22, "checkout": 0.45, "purchase": 0.55},
    "Email":          {"cart": 0.42, "checkout": 0.65, "purchase": 0.78},
    "Direct":         {"cart": 0.36, "checkout": 0.60, "purchase": 0.74},
    "Referral":       {"cart": 0.30, "checkout": 0.52, "purchase": 0.66},
}

device_funnel_mult = {"Mobile": 0.85, "Desktop": 1.15, "Tablet": 0.95}

rows = []
session_id = 1

for date in dates:
    month = date.month
    weekday_factor = 1.2 if date.dayofweek >= 5 else 1.0
    seasonal_factor = 1.5 if month in [11, 12] else (0.9 if month == 2 else 1.0)

    n_sessions = int(np.random.poisson(140) * weekday_factor * seasonal_factor)

    for _ in range(n_sessions):
        source = np.random.choice(traffic_sources, p=source_probs)
        device = np.random.choice(devices, p=device_probs)

        funnel = source_funnel[source]
        dmult = device_funnel_mult[device]

        # Stage 1: product view (always true, this is the session)
        viewed = True

        # Stage 2: added to cart
        cart_prob = min(funnel["cart"] * dmult * np.random.uniform(0.85, 1.15), 0.95)
        added_to_cart = np.random.rand() < cart_prob

        # Stage 3: reached checkout
        reached_checkout = False
        if added_to_cart:
            checkout_prob = min(funnel["checkout"] * dmult * np.random.uniform(0.85, 1.15), 0.95)
            reached_checkout = np.random.rand() < checkout_prob

        # Stage 4: completed purchase
        purchased = False
        order_value = 0.0
        if reached_checkout:
            purchase_prob = min(funnel["purchase"] * dmult * np.random.uniform(0.85, 1.15), 0.97)
            purchased = np.random.rand() < purchase_prob
            if purchased:
                order_value = round(np.random.uniform(15, 25) * np.random.lognormal(0.6, 0.5) * seasonal_factor, 2)

        rows.append({
            "SessionID": f"SESS{session_id:07d}",
            "Date": date,
            "TrafficSource": source,
            "Device": device,
            "Viewed": int(viewed),
            "AddedToCart": int(added_to_cart),
            "ReachedCheckout": int(reached_checkout),
            "Purchased": int(purchased),
            "OrderValue": order_value,
        })
        session_id += 1

df = pd.DataFrame(rows)
df.to_csv("data/ecommerce_sessions.csv", index=False)
print(df.shape)
print(df.head())
print("\nOverall conversion rate:", round(df['Purchased'].mean() * 100, 2), "%")
