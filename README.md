# ACC Capstone Project
DS 2002 at UVA Final Project

**Our question:** Which ACC men's basketball teams are as good as their records, and which ones built their records on easy opponents?

- **Live API:** https://hershi03.pythonanywhere.com/teams
- **API docs:** https://hershi03.pythonanywhere.com/docs
- **Presentation video:** https://docs.google.com/videos/d/1n4_Y0TbGPgYDOLuKwrqyKvphXOY2KeLjlfbsw0P-PXw/play?usp=sharing
- **Slides:** [DS 2002 Final Presentation Slides (PDF)](https://github.com/hershiaytoda/ACC_Capstone/blob/main/DS%202002%20Final%20Presentation.pdf).

## Team

| Name | GitHub | Role |
|------|--------|------|
| Megha | [megha-krish](https://github.com/megha-krish) | Ratings CSV and crosswalk: Bart Torvik ratings pulls and dated snapshots, and the ESPN-to-Torvik team name crosswalk |
| Hershi | [hershiaytoda](https://github.com/hershiaytoda) | ESPN pulls and box scores; API and PythonAnywhere deployment |
| Angelia | [angeliaanne](https://github.com/angeliaanne) | SQLite schema and queries |

## Summary

This project looks at the 18 ACC men's basketball teams during the 2026-27 season. We combined game results and box scores from ESPN with team ratings from Bart Torvik, compiled everything together in a SQLite database, and used SQL to answer insights about records, schedules, close games, efficiency, scoring, and how well the ratings predict winners. The results are also available through an API we built with FastAPI. For this project, we used a Claude Agent to help with issues such as debugging and data uploading, but also to check over our work to ensure accuracy. 

## Repo Structure

```
ACC_Capstone/
├── README.md                              <- project documentation
├── NOTEBOOKS/
│   ├── ACC_Capstone_Final.ipynb           <- final notebook: pipeline, Q1-Q6, charts, reflection
│   └── SCRATCH/
│       ├── Data_Collection_Notebook.ipynb  <- initial data pulls and ACC crosswalk
│       └── [other scratch folders/files]  <- supporting work and intermediate files
├── API/
│   ├── api.py                             <- FastAPI app with the five routes
│   ├── acc.db                             <- SQLite database
│   └── requirements.txt                   <- API dependencies
└── DATA/
    ├── torvik_2026-*.csv                  <- ratings snapshots, one per date
    ├── archive_check_2026-12-14.csv       <- used to check the archive ratings
    ├── 2027_team_results.csv
    ├── torvik_acc_clean.csv
    ├── torvik_team_crosswalk.csv
    ├── espn_2026-12-14.json
    ├── espn_games_clean.csv
    └── acc_combined_games.csv

```

## Data

### Sources

| Source | URL | Dates pulled |
|--------|-----|--------------|
| Bart Torvik ratings | https://barttorvik.com/2027_team_results.csv | December 15 and 16, 2026 |
| Bart Torvik Time Machine | https://barttorvik.com/trank-time-machine.php | December 17, 2026 (TODO Hershi: confirm the source and date) |
| ESPN API | https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball | December 17, 2026 |

### Files

| File | Source | Notes |
|------|--------|-------|
| `torvik_2026-*.csv` | Bart Torvik | Ratings for all 365 Division I teams on the date in the file name. We saved the ones from December 15 on ourselves. The earlier ones are from the Time Machine archive. |
| `archive_check_2026-12-14.csv` | Bart Torvik Time Machine | One archive day, only used to compare the archive to our own file. |
| `2027_team_results.csv` | Bart Torvik | Our first ratings download. Same data as `torvik_2026-12-15.csv`. |
| `torvik_acc_clean.csv` | Bart Torvik | Ratings for just the 18 ACC teams. |
| `torvik_team_crosswalk.csv` | Torvik / ESPN | Matches ESPN and Torvik names for the 18 ACC teams. |
| `espn_2026-12-14.json` | ESPN API | Raw scoreboard response for December 14, 2026. |
| `espn_games_clean.csv` | ESPN API | 191 games from our first pull, November 3 to December 14, 2026. |
| `acc_combined_games.csv` | ESPN / Torvik | The same 191 games with Torvik ratings added. |

### How we collected it

Our first pull covered ACC games from November 3 to December 14. We later found that it missed 14 games from November 1 and 2, so the final notebook pulls everything again starting on November 1. It also adds the box score for every game and matches the non-ACC opponents to their Torvik ratings.

### Checking the Time Machine ratings

To get a better understanding and answer for Q6, our earlier ratings for Q6 come from Torvik's Time Machine archive. To see if the archive was reliable, we cross-referenced one day of it with data we pulled ourselves at that time. All 365 teams had the same record, and the ratings were very similar, only off by a few decimal points. Adjusted offense and defense were off by less than 0.01 on average (0.16 at most), and Barthag was never off by more than 0.001. We therefore believe this was a reliable tool to enhance our analysis. 

## Database

`acc.db` has six tables. The notebook uses `INSERT OR REPLACE`, so loading the data twice does not add duplicates.

| Table | One row per | Primary key | Rows |
|-------|-------------|-------------|------|
| `teams` | team | `team_id` | 170 |
| `team_crosswalk` | team name from each source | `source`, `source_name` | 339 |
| `ratings` | team on each snapshot date | `snapshot_date`, `torvik_team` | 1,825 |
| `games` | game | `game_id` | 214 |
| `team_games` | team in each game | `game_id`, `team_id` | 428 |
| `player_games` | player in each game | `game_id`, `player_id` | 4,644 |

There is also a small helper table, `q6_games`, with the favorite and winner for each game in Q6.

## API

The API is built with FastAPI and hosted on PythonAnywhere. It only reads `acc.db`, so it never contacts ESPN or Torvik. The base URL does not show any data by itself, so use one of these routes:

| Route | What it returns |
|-------|-----------------|
| [`/teams`](https://hershi03.pythonanywhere.com/teams) | All 18 ACC teams with their record, efficiency margin, average opponent Barthag, and a label |
| [`/teams/{team}`](https://hershi03.pythonanywhere.com/teams/Duke) | One team's summary and its last five games |
| [`/games?date=YYYY-MM-DD`](https://hershi03.pythonanywhere.com/games?date=2026-12-16) | Every game on that date with both scores |
| [`/matchup?a={team}&b={team}`](https://hershi03.pythonanywhere.com/matchup?a=Duke&b=Virginia) | Both teams' ratings, the favorite (the higher Barthag), and the efficiency margin gap (ACC teams only) |
| [`/leaders?stat={stat}`](https://hershi03.pythonanywhere.com/leaders?stat=points) | Top 25 ACC players per game in `points`, `rebounds`, `assists`, `steals`, or `blocks` |

The records in the API come from Torvik's file. It has Louisville at 7-4 instead of 8-4 because we saved it before their December 16 game was over.

Example Requests:

GET /teams

GET /teams/Duke

GET /games?date=2026-12-16

GET /matchup?a=Duke&b=Virginia

GET /leaders?stat=points

An unknown team returns a 404 error. A bad date or stat returns a 400 error.

**Team labels:** A team gets the first label that fits: "Unbeaten" (no losses), "Tough schedule" (average opponent Barthag of 0.600 or higher), "High efficiency margin" (15 or higher), "Positive efficiency margin" (above 0), or "Negative efficiency margin".

## How to run

**Notebook**

1. Open `NOTEBOOKS/ACC_Capstone_Final.ipynb` in Google Colab (File > Open notebook > GitHub, then paste the repo link).
2. Click Runtime > **Restart and run all**. The first cell clones the repo so the notebook can read the `DATA/` folder.
3. The first run takes a few minutes because it downloads a box score for every game. You don't need an API key.
4. The notebook downloads `acc.db` when it finishes building it.

To add a new day of ratings, save the Torvik CSV as `DATA/torvik_YYYY-MM-DD.csv`, push it, change `LAST_DAY` in the first cell to that date, and run the notebook again in a new Colab session.

**Creating the API on your own computer**

1. Go to the `API/` folder and run `pip install -r requirements.txt`.
2. Run `uvicorn main:app --reload` and open http://127.0.0.1:8000/docs.

To update the live site, upload the new `acc.db` next to `main.py` on PythonAnywhere and reload it.

## Key findings

These use 214 games from November 1 to December 16, 2026.

- **Q1, record vs. rating:** Pittsburgh's record looks better than its rating. It is 11-1 but only 13th in the ACC in efficiency margin. Louisville is the opposite, at 8-4 but 4th.
- **Q2, schedules:** Louisville has played the hardest schedule (average opponent Barthag of 0.688) and Syracuse the easiest (0.394). Pittsburgh's schedule is the 4th hardest, so its record is not just from easy opponents.
- **Q3, close games:** Notre Dame and SMU have the most close wins, with 3 of their 10 wins each.
- **Q4, efficiency:** Syracuse looks a lot better in raw efficiency margin (+27.5) than in Torvik's adjusted margin (+14.5). It has also played the easiest schedule.
- **Q5, scoring:** NC State depends on one player the most. Paul McNeil Jr. has 24.4% of the team's points.
- **Q6, predicting winners:** The team with the higher Barthag won 77 of 96 games (80.2%), but only 24 of 38 when the two ratings were within 0.10.

## Reflection

Our answers to the five reflection questions are in section 7 of `NOTEBOOKS/ACC_Capstone_Final.ipynb`.
