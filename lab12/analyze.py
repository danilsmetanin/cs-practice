from pathlib import Path

import pandas as pd

CSV = Path(__file__).with_name("StudentsPerformance.csv")
df = pd.read_csv(CSV)

print(f"rows: {len(df)}")
print("\nMath by parental education (desc):")
by_edu = (
    df.groupby("parental level of education")["math score"]
    .mean()
    .sort_values(ascending=False)
)
print(by_edu.round(2).to_string())

print("\nGender counts:")
counts = df["gender"].value_counts()
print(counts.to_string())
print((counts / len(df) * 100).round(1).to_string())

print("\nMath by test preparation course:")
by_prep = df.groupby("test preparation course")["math score"].mean()
print(by_prep.round(2).to_string())
print(f"diff (completed - none): {by_prep['completed'] - by_prep['none']:.2f}")

print("\nReading overall:")
overall_reading = df["reading score"].mean()
print(f"{overall_reading:.2f}")
print("\nReading by race/ethnicity (desc):")
by_race = (
    df.groupby("race/ethnicity")["reading score"]
    .mean()
    .sort_values(ascending=False)
)
print(by_race.round(2).to_string())
print("\nReading delta vs overall when selecting one group:")
print((by_race - overall_reading).round(2).to_string())

print("\nRace/ethnicity counts:")
print(df["race/ethnicity"].value_counts().sort_index().to_string())

print("\nLunch counts:")
print(df["lunch"].value_counts().to_string())
