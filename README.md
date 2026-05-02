# Capstone Soccer Market Value Dataset

This repository contains a data-processing pipeline for a capstone project about soccer player performance and market value changes. The current work builds a supervised dataset that combines Top 5 European league player performance statistics with player market-value deltas.

The main output is `data/processed/final_dataset.csv`, which is intended for later modeling or analysis.

## Project Goal

Build a clean player-season dataset that can be used to study or predict how player performance relates to future market value movement.

At the current stage, the project focuses on data collection, cleaning, ID matching, market-value delta creation, and final dataset assembly. Modeling, evaluation, reporting, and visualization work are still missing.

## Repository Structure

| Path | Purpose | Current status |
| --- | --- | --- |
| `code/data_processing/` | Python scripts for cleaning, transforming, checking, and merging datasets. | Present |
| `data/raw/` | Raw player profile, market value, and Top 5 league Excel performance files. | Present |
| `data/intermediate/` | Cleaned per-season performance CSVs and combined performance data. | Present |
| `data/processed/` | Processed outputs used by the final modeling dataset. | Present |
| `figures/` | Expected location for generated charts and visual outputs. | Empty |
| `notebooks/` | Expected location for exploratory notebooks or modeling notebooks. | Empty |
| `paper/` | Expected location for written report files. | Empty |
| `poster/` | Expected location for presentation/poster files. | Empty |

## Data Pipeline

| Step | Inputs | Script or file | Output | Notes |
| --- | --- | --- | --- | --- |
| Raw player identities | `data/raw/player_profiles.csv` | Used by `clean_performance.py` | Player IDs matched to performance rows | Matching currently uses cleaned player names. |
| Raw market values | `data/raw/player_market_value.csv` | `code/data_processing/process_market_value.py` | `data/processed/value_yearly.csv` | Samples the closest market value to June 30 for 2022, 2023, and 2024. |
| Market value deltas | `data/processed/value_yearly.csv` | `code/data_processing/create_delta.py` | `data/processed/value_delta.csv` | Creates `delta_22_23` and `delta_23_24`. |
| Raw performance files | `data/raw/*_Top5_*.xlsx` | Missing reproducible script | `data/intermediate/2122_clean.csv`, `2223_clean.csv`, `2324_clean.csv` | Intermediate files already exist, but the raw Excel-to-intermediate script is not in the repo. |
| Combined performance | `data/intermediate/all_performance.csv`, `data/raw/player_profiles.csv` | `code/data_processing/clean_performance.py` | `data/processed/performance_clean.csv` | Standardizes names, matches player IDs, removes ambiguous duplicate-name matches, and keeps seasons 2021/22 through 2023/24. |
| Final supervised dataset | `data/processed/performance_clean.csv`, `data/processed/value_delta.csv` | `code/data_processing/build_final_dataset.py` | `data/processed/final_dataset.csv` | Maps 2021/22 rows to `delta_22_23` and 2022/23 rows to `delta_23_24`. |

## Current Processed Datasets

| Dataset | Rows | Columns | Purpose |
| --- | ---: | ---: | --- |
| `data/processed/value_yearly.csv` | 143,829 | 3 | Yearly market value snapshots by player ID. |
| `data/processed/value_delta.csv` | 47,943 | 3 | Year-over-year market value deltas by player ID. |
| `data/processed/performance_clean.csv` | 6,912 | 24 | Cleaned player-season performance rows matched to player IDs. |
| `data/processed/final_dataset.csv` | 4,648 | 26 | Final dataset for later modeling or analysis. |

`final_dataset.csv` currently contains 2,882 unique players, no missing values, and no duplicate rows.

## How to Run the Current Pipeline

Run commands from the repository root:

```powershell
python code/data_processing/process_market_value.py
python code/data_processing/create_delta.py
python code/data_processing/clean_performance.py
python code/data_processing/build_final_dataset.py
```

The current pipeline assumes these files already exist:

| Required input | Why it is needed |
| --- | --- |
| `data/raw/player_market_value.csv` | Source for yearly market values and value deltas. |
| `data/raw/player_profiles.csv` | Source for player IDs and player names. |
| `data/intermediate/all_performance.csv` | Source for combined player performance data. |

## What's Accomplished

| Area | Completed work |
| --- | --- |
| Raw data | Player profiles, player market values, and Top 5 league performance Excel files are present. |
| Intermediate data | Per-season clean CSVs and combined performance data are present. |
| Performance cleaning | Performance columns are standardized, player positions are renamed, player names are cleaned, and seasons are filtered. |
| Player matching | Performance rows are matched to profile player IDs using cleaned player names. |
| Duplicate handling | Ambiguous player-name matches with multiple player IDs are removed. |
| Market value processing | Market values are sampled near June 30 for 2022, 2023, and 2024. |
| Target creation | Year-over-year market value deltas are calculated for 2022 to 2023 and 2023 to 2024. |
| Final dataset | `final_dataset.csv` is built with 4,648 rows, 26 columns, 2,882 unique players, no missing values, and no duplicate rows. |

## What's Missing / Next Steps

| Area | Missing work |
| --- | --- |
| Dependencies | Add a dependency file such as `requirements.txt` or `environment.yml`. |
| Raw Excel processing | Add a reproducible script that converts `data/raw/*_Top5_*.xlsx` into `data/intermediate/*_clean.csv` and `all_performance.csv`. |
| Modeling | Add model training, validation, evaluation metrics, and saved outputs. |
| Testing | Add automated tests for cleaning, matching, delta calculation, and final dataset assembly. |
| Documentation | Add data source citations, licensing notes, and any usage restrictions for the raw datasets. |
| Analysis artifacts | Add notebooks, figures, paper, and poster content once analysis and reporting are complete. |
| Script cleanup | Rename or remove helper scripts such as `test.py`, `testdupes.py`, and `check_profiles.py`, or document their purpose clearly. |

## Known Limitations

| Limitation | Impact |
| --- | --- |
| Player matching uses cleaned names, not robust entity resolution. | Players with similar names, accents, suffixes, or naming conflicts may be matched incorrectly or excluded. |
| Ambiguous duplicate player names are removed instead of resolved. | The final dataset favors safer matches but may lose valid players. |
| 2023/24 performance rows do not appear in `final_dataset.csv`. | There is no later market-value delta target available in the current data, so only 2021/22 and 2022/23 rows are used for the final supervised dataset. |
| Processed files depend on existing intermediate CSVs. | A new user cannot fully rebuild the project from raw Excel files using only the current scripts. |
| No dependency file is present. | Reproducing the environment requires manually installing packages such as `pandas` and any Excel-reading dependencies. |

## Notes for Future Development

The next major milestone is to make the pipeline fully reproducible from raw files, then add a modeling workflow that uses `final_dataset.csv`. A practical next step is to create a single pipeline entrypoint or Makefile-style command after the missing raw Excel processing script and dependency file are added.
