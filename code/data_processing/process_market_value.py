import pandas as pd

df = pd.read_csv("data/raw/player_market_value.csv")

df["date"] = pd.to_datetime(df["date_unix"])

df = df[(df["date"].dt.year >= 2022) & (df["date"].dt.year <= 2024)]

results = []

for player_id in df["player_id"].unique():
    player_df = df[df["player_id"] == player_id].copy()

    for year in [2022, 2023, 2024]:
        target_date = pd.Timestamp(f"{year}-06-30")

        player_df["diff"] = (player_df["date"] - target_date).abs()

        closest_row = player_df.loc[player_df["diff"].idxmin()]

        results.append({
            "player_id": player_id,
            "year": year,
            "value": closest_row["value"]
        })

yearly = pd.DataFrame(results)
yearly.to_csv("data/processed/value_yearly.csv", index=False)

print("Saved: value_yearly.csv")