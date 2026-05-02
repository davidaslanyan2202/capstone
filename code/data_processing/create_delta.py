import pandas as pd

df = pd.read_csv("data/processed/value_yearly.csv")

pivot = df.pivot(index="player_id", columns="year", values="value").reset_index()

pivot["delta_22_23"] = pivot[2023] - pivot[2022]
pivot["delta_23_24"] = pivot[2024] - pivot[2023]

delta = pivot[["player_id", "delta_22_23", "delta_23_24"]]

delta.to_csv("data/processed/value_delta.csv", index=False)

print("Saved: value_delta.csv")