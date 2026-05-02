import pandas as pd
import re

perf = pd.read_csv("data/intermediate/all_performance.csv")
profiles = pd.read_csv("data/raw/player_profiles.csv")

perf.columns = perf.columns.str.lower()
profiles.columns = profiles.columns.str.lower()

perf = perf.rename(columns={"pos": "position"})
profiles = profiles.rename(columns={"player_name": "player"})

# --- CLEAN FUNCTION ---
def clean_name(name):
    name = str(name).lower()
    name = re.sub(r"[^a-z\s]", "", name)  # remove non letters
    name = re.sub(r"\s+", " ", name)      # remove extra spaces
    return name.strip()

perf["player_clean"] = perf["player"].apply(clean_name)
profiles["player_clean"] = profiles["player"].apply(clean_name)

# Check matches again
common = set(perf["player_clean"]).intersection(set(profiles["player_clean"]))

print("Matching players after cleaning:", len(common))