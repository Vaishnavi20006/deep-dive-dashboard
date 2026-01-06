import pandas as pd

df = pd.read_csv("data.csv")

df["conversion_rate"] = df["orders"] / df["users"]
avg_order_value = df["revenue"].sum() / df["orders"].sum()

print("Average Conversion Rate:", df["conversion_rate"].mean())
print("Average Order Value:", avg_order_value)
