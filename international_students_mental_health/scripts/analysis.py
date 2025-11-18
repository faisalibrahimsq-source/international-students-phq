import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Dataset stu.csv")

df["stay"] = pd.to_numeric(df["stay"], errors="coerce")
df["average_phq"] = pd.to_numeric(df["average_phq"], errors="coerce")

df = df.dropna(subset=["stay", "average_phq"])

max_row = df.loc[df["average_phq"].idxmax()]
min_row = df.loc[df["average_phq"].idxmin()]

insight_text = f"""
--- Insight Summary ---
- Highest PHQ score ({max_row['average_phq']}) occurs at {max_row['stay']} years abroad.
- Lowest PHQ score ({min_row['average_phq']}) occurs at {min_row['stay']} years abroad.
"""

print(insight_text)

plt.plot(df["stay"], df["average_phq"], marker='o')
plt.xlabel("Years Abroad")
plt.ylabel("Depression Score (PHQ)")
plt.title("Depression vs Years Abroad")
plt.grid(True)
plt.show()

