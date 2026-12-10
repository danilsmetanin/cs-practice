import pandas as pd

df = pd.read_csv("StudentsPerformance.csv")

print("Всего строк:", len(df))

print("\nМатематика по образованию родителей:")
print(df.groupby("parental level of education")["math score"].mean().sort_values(ascending=False).round(2))

print("\nСтуденты по полу:")
print(df["gender"].value_counts())

print("\nДоля по полу, %:")
print((df["gender"].value_counts(normalize=True) * 100).round(1))

print("\nМатематика и подготовка к тесту:")
print(df.groupby("test preparation course")["math score"].mean().round(2))

prep = df.groupby("test preparation course")["math score"].mean()
print("\nРазница из-за подготовки:")
print(round(prep["completed"] - prep["none"], 2))

print("\nСредний балл по чтению:")
print(round(df["reading score"].mean(), 2))

print("\nЧтение по race/ethnicity:")
print(df.groupby("race/ethnicity")["reading score"].mean().sort_values(ascending=False).round(2))
