import pandas as pd

# Load the dataset you just created
merged = pd.read_csv("data/processed/performance_clean.csv")

# Check duplicates: same player name → multiple IDs
dup_counts = merged.groupby("player_clean")["player_id"].nunique()

problem_players = dup_counts[dup_counts > 1]

print("Players with multiple IDs:", len(problem_players))
print(problem_players.head(10))