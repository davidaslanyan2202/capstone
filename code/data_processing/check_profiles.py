import pandas as pd

df = pd.read_csv("data/raw/player_profiles.csv")

print(df.head())
print("\nColumns:", df.columns)