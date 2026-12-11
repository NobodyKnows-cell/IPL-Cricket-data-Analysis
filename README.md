# IPL Cricket Data Analysis (Beginner Mini Project)

## Objective
Explore IPL match and ball-by-ball data with Python. The project calculates team wins, top run scorers, a simple wicket count, toss decisions and matches by season, then saves charts.

## Tools
- Python 3
- pandas
- matplotlib

## Setup
1. Install Python 3.
2. Open a terminal in this project folder.
3. Install packages: `pip install -r requirements.txt`
4. Run: `python ipl_analysis.py`

## Included data
`data/matches.csv` and `data/deliveries.csv` are small illustrative sample files so the project runs immediately. They are NOT official or complete IPL statistics. Replace them with a compatible public IPL dataset for a real season-wise study.

## Public dataset sources
- Kaggle IPL datasets: https://www.kaggle.com/search?q=IPL+matches+deliveries+dataset
- Cricsheet downloadable cricket data: https://cricsheet.org/downloads/

For Kaggle-style files, use a matches CSV with fields such as `id`, `season`, `team1`, `team2`, `winner`, and a deliveries CSV with `match_id`, `batter` (or `batsman`), `bowler`, `batsman_runs`, and `is_wicket`.

## Important limitation
The included wicket count is a simple count of rows marked as wickets. For a formal bowling analysis, exclude dismissals that are not credited to the bowler (for example, run-outs) if the dataset provides dismissal types.
