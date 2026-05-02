import pandas as pd
import re

# Load data
perf = pd.read_csv("data/intermediate/all_performance.csv")
profiles = pd.read_csv("data/raw/player_profiles.csv")

# Standardize columns
perf.columns = perf.columns.str.lower()
profiles.columns = profiles.columns.str.lower()

# Rename
perf = perf.rename(columns={"pos": "position"})
profiles = profiles.rename(columns={"player_name": "player"})

# Clean names
def clean_name(name):
    name = str(name).lower()
    name = re.sub(r"[^a-z\s]", "", name)
    name = re.sub(r"\s+", " ", name)
    return name.strip()

perf["player_clean"] = perf["player"].apply(clean_name)
profiles["player_clean"] = profiles["player"].apply(clean_name)

# Merge using cleaned names
merged = perf.merge(
    profiles[["player_id", "player_clean"]],
    on="player_clean",
    how="inner"
)

# Merge using cleaned names
merged = perf.merge(
    profiles[["player_id", "player_clean"]],
    on="player_clean",
    how="inner"
)

# --- ADD THIS BLOCK HERE ---

# Identify players with multiple IDs
dup_counts = merged.groupby("player_clean")["player_id"].nunique()
problem_players = dup_counts[dup_counts > 1].index

print("Removing ambiguous players:", len(problem_players))

# Remove them
merged = merged[~merged["player_clean"].isin(problem_players)]
# Keep relevant seasons
merged = merged[merged["season"].isin(["21/22", "22/23", "23/24"])]

# Drop missing
merged = merged.dropna()

# Save
merged.to_csv("data/processed/performance_clean.csv", index=False)

print("Saved: performance_clean.csv")
print("Rows:", len(merged))
print("Columns:", merged.columns.tolist())
