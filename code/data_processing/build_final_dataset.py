import pandas as pd

# Load datasets
perf = pd.read_csv("data/processed/performance_clean.csv")
delta = pd.read_csv("data/processed/value_delta.csv")

# Map season to correct delta
perf["target"] = perf["season"].map({
    "21/22": "delta_22_23",
    "22/23": "delta_23_24"
})

# Reshape delta data
delta_melt = delta.melt(
    id_vars="player_id",
    value_vars=["delta_22_23", "delta_23_24"],
    var_name="target",
    value_name="delta_value"
)

# Merge
final = perf.merge(
    delta_melt,
    on=["player_id", "target"],
    how="inner"
)

# Drop missing values
final = final.dropna()

# Save
final.to_csv("data/processed/final_dataset.csv", index=False)

print("Saved: final_dataset.csv")
print("Rows:", len(final))
print("Columns:", final.columns.tolist())