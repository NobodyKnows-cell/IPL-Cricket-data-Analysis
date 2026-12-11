"""
IPL Cricket Data Analysis - Beginner Mini Project
Run: python ipl_analysis.py
Input files: data/matches.csv and data/deliveries.csv
The included CSVs are small illustrative sample data, not official IPL statistics.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

matches = pd.read_csv(DATA / "matches.csv")
balls = pd.read_csv(DATA / "deliveries.csv")

# Support common column-name variations found in public IPL datasets.
if "id" not in matches.columns and "match_id" in matches.columns:
    matches = matches.rename(columns={"match_id": "id"})
if "batter" not in balls.columns and "batsman" in balls.columns:
    balls = balls.rename(columns={"batsman": "batter"})
if "batsman_runs" not in balls.columns and "batter_runs" in balls.columns:
    balls = balls.rename(columns={"batter_runs": "batsman_runs"})
if "is_wicket" not in balls.columns and "is_wicket_delivery" in balls.columns:
    balls = balls.rename(columns={"is_wicket_delivery": "is_wicket"})

required_matches = {"id", "season", "team1", "team2", "winner"}
required_balls = {"match_id", "batter", "bowler", "batsman_runs", "is_wicket"}
missing_m = required_matches - set(matches.columns)
missing_b = required_balls - set(balls.columns)
if missing_m or missing_b:
    raise ValueError(f"Missing columns. matches.csv: {missing_m}; deliveries.csv: {missing_b}")

# Basic cleaning
matches = matches.drop_duplicates(subset=["id"]).copy()
balls = balls.dropna(subset=["match_id", "batter", "bowler"]).copy()
balls["batsman_runs"] = pd.to_numeric(balls["batsman_runs"], errors="coerce").fillna(0)
balls["is_wicket"] = pd.to_numeric(balls["is_wicket"], errors="coerce").fillna(0)

print("\\n===== IPL CRICKET DATA ANALYSIS =====")
print("Matches in dataset:", len(matches))
print("Delivery records:", len(balls))
print("\\nMatches by season:")
print(matches.groupby("season")["id"].nunique())

# Team wins
wins = matches["winner"].dropna().value_counts()
print("\\nMost match wins in this dataset:")
print(wins.head(10))

# Toss decision summary
if "toss_decision" in matches.columns:
    print("\\nToss decisions:")
    print(matches["toss_decision"].value_counts())

# Top run scorers
top_batters = (balls.groupby("batter")["batsman_runs"]
               .sum().sort_values(ascending=False).head(10))
print("\\nTop run scorers:")
print(top_batters)

# Top wicket-taking bowlers (simple count of wicket deliveries;
# full IPL datasets may require excluding run-outs and other non-bowler dismissals)
top_bowlers = (balls.groupby("bowler")["is_wicket"]
               .sum().sort_values(ascending=False).head(10))
print("\\nTop wicket-taking bowlers (sample wicket count):")
print(top_bowlers)

# Save charts
plt.figure(figsize=(10, 5))
wins.sort_values().plot(kind="barh")
plt.title("Matches Won by Team")
plt.xlabel("Number of wins")
plt.ylabel("Team")
plt.tight_layout()
plt.savefig(OUT / "team_wins.png", dpi=150)
plt.close()

plt.figure(figsize=(10, 5))
top_batters.sort_values().plot(kind="barh")
plt.title("Top Run Scorers")
plt.xlabel("Runs")
plt.ylabel("Batter")
plt.tight_layout()
plt.savefig(OUT / "top_batters.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
matches["season"].value_counts().sort_index().plot(kind="bar")
plt.title("Matches by Season")
plt.xlabel("Season")
plt.ylabel("Matches")
plt.tight_layout()
plt.savefig(OUT / "matches_by_season.png", dpi=150)
plt.close()

# Save tables for report/use
wins.rename_axis("team").reset_index(name="wins").to_csv(OUT / "team_wins.csv", index=False)
top_batters.rename_axis("batter").reset_index(name="runs").to_csv(OUT / "top_batters.csv", index=False)
top_bowlers.rename_axis("bowler").reset_index(name="wickets_in_dataset").to_csv(OUT / "top_bowlers.csv", index=False)

print(f"\\nAnalysis complete. Charts and result tables are saved in: {OUT}")
