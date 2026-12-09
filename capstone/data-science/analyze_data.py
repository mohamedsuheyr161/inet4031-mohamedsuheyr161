from pathlib import Path
import sys
import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from scipy.stats import linregress

BASE = Path(__file__).resolve().parent
OUTPUT = BASE / "output"
OUTPUT.mkdir(exist_ok=True)

# Load incident data
source = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE / "data/incidents.csv"
df = pd.read_csv(source, parse_dates=["created_at"])

closed = df[df["status"] == "Closed"].copy()

# Validate data quality
days = (df["created_at"].max().date() -
        df["created_at"].min().date()).days + 1

checks = [
    ("total_records", len(df), ">=10000", len(df) >= 10000),
    ("days_covered", days, ">=90", days >= 90),
    ("missing_categories", df["category"].isna().sum(), "0",
     df["category"].isna().sum() == 0),
    ("closed_missing_resolution", closed["resolution_hours"].isna().sum(), "0",
     closed["resolution_hours"].isna().sum() == 0),
    ("duplicate_ticket_ids", df["ticket_id"].duplicated().sum(), "0",
     df["ticket_id"].duplicated().sum() == 0),
]

quality = pd.DataFrame(
    checks, columns=["check", "value", "expected", "passed"]
)

quality["status"] = quality["passed"].map(
    {True: "PASS", False: "FAIL"}
)

print(quality.drop(columns="passed").to_string(index=False))

if not quality["passed"].all():
    raise SystemExit("Data quality checks failed")

quality.drop(columns="passed").to_csv(
    OUTPUT / "data_quality.csv", index=False
)

# Analysis 1: Weekly incident volume
# Group into seven-day periods from the dataset start
start = df["created_at"].min().normalize()
df["week"] = ((df["created_at"] - start).dt.days // 7) + 1

weekly = df.groupby("week").size().reset_index(
    name="incident_count"
)

weekly.to_csv(
    OUTPUT / "weekly_volume.csv", index=False
)

# Analysis 2: Resolution times by category
resolution = closed.groupby("category")["resolution_hours"].agg(
    median_hours="median",
    p90_hours=lambda x: x.quantile(0.90)
).round(2)

resolution.to_csv(
    OUTPUT / "resolution_by_category.csv"
)

# Analysis 3: Ranked incident categories
categories = df["category"].value_counts().rename_axis(
    "category"
).reset_index(name="incident_count")

categories.to_csv(
    OUTPUT / "category_counts.csv", index=False
)

# Chart 1: Weekly incident volume
plt.figure(figsize=(10, 5))
plt.plot(weekly["week"], weekly["incident_count"], marker="o")
plt.title("Weekly Incident Volume")
plt.xlabel("Week (final week contains 6 days)")
plt.ylabel("Number of incidents")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(OUTPUT / "volume_trend.png", dpi=150)
plt.close()

# Chart 2: Resolution time distribution
plt.figure(figsize=(10, 5))
plt.hist(closed["resolution_hours"], bins=40, edgecolor="black")
plt.title("Resolution Time Distribution")
plt.xlabel("Resolution time (hours)")
plt.ylabel("Number of closed incidents")
plt.tight_layout()
plt.savefig(OUTPUT / "resolution_distribution.png", dpi=150)
plt.close()

# Chart 3: Busiest categories
plt.figure(figsize=(10, 5))
plt.bar(categories["category"], categories["incident_count"])
plt.title("Busiest Incident Categories")
plt.xlabel("Incident category")
plt.ylabel("Number of incidents")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT / "busiest_categories.png", dpi=150)
plt.close()

# Statistical check using complete seven-day weeks
complete = weekly[weekly["week"] <= days // 7]

result = linregress(
    complete["week"], complete["incident_count"]
)

if result.pvalue < 0.05:
    direction = "increased" if result.slope > 0 else "decreased"
    interpretation = (
        f"Synthetic weekly incident volume significantly {direction} over time."
    )
else:
    interpretation = (
        "There is insufficient statistical evidence of a weekly volume trend."
    )

stats = (
    "Weekly Incident Volume Statistical Check\n"
    f"Slope: {result.slope:.2f} incidents per week\n"
    f"P-value: {result.pvalue:.6g}\n"
    f"R-squared: {result.rvalue ** 2:.4f}\n"
    f"Interpretation: {interpretation}\n"
    "Only complete seven-day weeks were tested.\n"
    "The data is synthetic and does not establish a real business trend.\n"
)

(OUTPUT / "stats.txt").write_text(stats)

print("\nWeekly Incident Volume:")
print(weekly.to_string(index=False))

print("\nResolution Times:")
print(resolution)

print("\nRanked Categories:")
print(categories.to_string(index=False))

print("\n" + stats)
print("Analysis completed successfully.")
