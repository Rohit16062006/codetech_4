"""
E-Commerce Conversion Rate Analysis
--------------------------------------
Analyzes session-level e-commerce data to understand the conversion funnel
(View -> Add to Cart -> Checkout -> Purchase) and how conversion varies by
traffic source, device type, and time.

Output charts are saved as PNG files in the 'outputs' folder.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
plt.rcParams["figure.dpi"] = 110

DATA_PATH = "data/ecommerce_sessions.csv"
OUT_DIR = "outputs"

# ---------------------------------------------------------
# 1. Load and prepare data
# ---------------------------------------------------------
df = pd.read_csv(DATA_PATH, parse_dates=["Date"])
df["Month"] = df["Date"].dt.to_period("M").astype(str)

print("Dataset shape:", df.shape)
print(df.head())

overall_conversion = df["Purchased"].mean() * 100
print(f"\nOverall conversion rate: {overall_conversion:.2f}%")

# ---------------------------------------------------------
# 2. Overall Funnel (Funnel-style Bar Chart)
# ---------------------------------------------------------
funnel_counts = {
    "Viewed": df["Viewed"].sum(),
    "Added to Cart": df["AddedToCart"].sum(),
    "Reached Checkout": df["ReachedCheckout"].sum(),
    "Purchased": df["Purchased"].sum(),
}
funnel_df = pd.DataFrame(list(funnel_counts.items()), columns=["Stage", "Sessions"])
funnel_df["DropOffRate"] = (1 - funnel_df["Sessions"] / funnel_df["Sessions"].shift(1)) * 100

plt.figure(figsize=(9, 6))
colors = sns.color_palette("Blues_r", n_colors=4)
bars = plt.barh(funnel_df["Stage"][::-1], funnel_df["Sessions"][::-1], color=colors[::-1])
for bar, val in zip(bars, funnel_df["Sessions"][::-1]):
    plt.text(bar.get_width() + max(funnel_df["Sessions"]) * 0.01, bar.get_y() + bar.get_height()/2,
              f"{val:,}", va="center", fontsize=10)
plt.title("E-Commerce Conversion Funnel", fontsize=14, fontweight="bold")
plt.xlabel("Number of Sessions")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/01_conversion_funnel.png")
plt.close()

# ---------------------------------------------------------
# 3. Monthly Conversion Rate Trend (Line Chart)
# ---------------------------------------------------------
monthly_conv = df.groupby("Month")["Purchased"].mean().reset_index()
monthly_conv["Purchased"] = monthly_conv["Purchased"] * 100

plt.figure(figsize=(12, 5))
plt.plot(monthly_conv["Month"], monthly_conv["Purchased"], marker="o", color="#D62828")
plt.title("Monthly Conversion Rate Trend (2024)", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Conversion Rate (%)")
plt.xticks(rotation=60, fontsize=8)
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/02_monthly_conversion_trend.png")
plt.close()

# ---------------------------------------------------------
# 4. Conversion Rate by Traffic Source (Bar Chart)
# ---------------------------------------------------------
source_conv = df.groupby("TrafficSource")["Purchased"].mean().sort_values(ascending=False).reset_index()
source_conv["Purchased"] = source_conv["Purchased"] * 100

plt.figure(figsize=(9, 5))
sns.barplot(data=source_conv, x="Purchased", y="TrafficSource", hue="TrafficSource", palette="viridis", legend=False)
plt.title("Conversion Rate by Traffic Source", fontsize=14, fontweight="bold")
plt.xlabel("Conversion Rate (%)")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/03_conversion_by_source.png")
plt.close()

# ---------------------------------------------------------
# 5. Conversion Rate by Device (Bar Chart)
# ---------------------------------------------------------
device_conv = df.groupby("Device")["Purchased"].mean().sort_values(ascending=False).reset_index()
device_conv["Purchased"] = device_conv["Purchased"] * 100

plt.figure(figsize=(7, 5))
sns.barplot(data=device_conv, x="Device", y="Purchased", hue="Device", palette="crest", legend=False)
plt.title("Conversion Rate by Device Type", fontsize=14, fontweight="bold")
plt.ylabel("Conversion Rate (%)")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/04_conversion_by_device.png")
plt.close()

# ---------------------------------------------------------
# 6. Sessions by Traffic Source (Pie Chart)
# ---------------------------------------------------------
source_sessions = df["TrafficSource"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(source_sessions, labels=source_sessions.index, autopct="%1.1f%%",
        startangle=90, colors=sns.color_palette("pastel"))
plt.title("Session Share by Traffic Source", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/05_sessions_by_source.png")
plt.close()

# ---------------------------------------------------------
# 7. Traffic Source vs Device Conversion Heatmap
# ---------------------------------------------------------
heat_data = df.pivot_table(values="Purchased", index="TrafficSource", columns="Device", aggfunc="mean") * 100

plt.figure(figsize=(8, 6))
sns.heatmap(heat_data, annot=True, fmt=".1f", cmap="YlGnBu", linewidths=0.5)
plt.title("Conversion Rate (%) Heatmap: Traffic Source vs Device", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/06_source_device_heatmap.png")
plt.close()

# ---------------------------------------------------------
# 8. Average Order Value by Traffic Source (Bar Chart, purchased sessions only)
# ---------------------------------------------------------
purchased_df = df[df["Purchased"] == 1]
aov_by_source = purchased_df.groupby("TrafficSource")["OrderValue"].mean().sort_values(ascending=False).reset_index()

plt.figure(figsize=(9, 5))
sns.barplot(data=aov_by_source, x="OrderValue", y="TrafficSource", hue="TrafficSource", palette="flare", legend=False)
plt.title("Average Order Value by Traffic Source", fontsize=14, fontweight="bold")
plt.xlabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/07_aov_by_source.png")
plt.close()

# ---------------------------------------------------------
# 9. Funnel Drop-off by Stage (Bar Chart)
# ---------------------------------------------------------
plt.figure(figsize=(9, 5))
stages_dropoff = funnel_df.dropna()
sns.barplot(data=stages_dropoff, x="Stage", y="DropOffRate", hue="Stage", palette="rocket", legend=False)
plt.title("Drop-off Rate at Each Funnel Stage", fontsize=14, fontweight="bold")
plt.ylabel("Drop-off Rate (%)")
plt.tight_layout()
plt.savefig(f"{OUT_DIR}/08_funnel_dropoff.png")
plt.close()

# ---------------------------------------------------------
# 10. Save summary report (text)
# ---------------------------------------------------------
with open(f"{OUT_DIR}/summary_report.txt", "w") as f:
    f.write("E-COMMERCE CONVERSION RATE ANALYSIS - SUMMARY REPORT\n")
    f.write("=" * 55 + "\n\n")
    f.write(f"Total sessions analyzed: {len(df):,}\n")
    f.write(f"Date range: {df['Date'].min().date()} to {df['Date'].max().date()}\n")
    f.write(f"Overall conversion rate: {overall_conversion:.2f}%\n")
    f.write(f"Total purchases: {df['Purchased'].sum():,}\n")
    f.write(f"Total revenue: ${purchased_df['OrderValue'].sum():,.2f}\n")
    f.write(f"Average order value: ${purchased_df['OrderValue'].mean():,.2f}\n\n")

    f.write("Funnel Stage Counts:\n")
    f.write(funnel_df.to_string(index=False) + "\n\n")

    f.write("Conversion Rate by Traffic Source (%):\n")
    f.write(source_conv.to_string(index=False) + "\n\n")

    f.write("Conversion Rate by Device (%):\n")
    f.write(device_conv.to_string(index=False) + "\n\n")

    f.write("Average Order Value by Traffic Source ($):\n")
    f.write(aov_by_source.to_string(index=False) + "\n\n")

    best_month = monthly_conv.loc[monthly_conv["Purchased"].idxmax()]
    f.write(f"Best converting month: {best_month['Month']} ({best_month['Purchased']:.2f}%)\n")

    best_source = source_conv.iloc[0]
    f.write(f"Top converting traffic source: {best_source['TrafficSource']} ({best_source['Purchased']:.2f}%)\n")

    best_device = device_conv.iloc[0]
    f.write(f"Top converting device: {best_device['Device']} ({best_device['Purchased']:.2f}%)\n")

print("\nAll charts and summary report saved to the 'outputs' folder.")
