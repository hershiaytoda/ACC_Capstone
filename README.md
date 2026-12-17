# ACC Capstone Project
DS 2002 at UVA Final Project

## Team

| Name    | GitHub                                          | Role                                                                               |
| ------- | ----------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Megha   | [megha-krish](https://github.com/megha-krish)   | Ratings CSV and crosswalk: Bart Torvik ratings pulls and dated snapshots, and the ESPN-to-Torvik team name crosswalk |
| Hershi  | [hershiaytoda](https://github.com/hershiaytoda) | ESPN pulls and box scores; API and PythonAnywhere deployment                                                |
| Angelia | [angeliaanne](https://github.com/angeliaanne)   | SQLite schema and queries                                                                                   |

## Summary & Project Overvview

This project and repo is a data analytics project focused on evaluating the performance of Atlantic Coast Conference (ACC) men's college basketball teams during the 2026–2027 season. The project combines game results collected from ESPN's API with team performance metrics from Bart Torvik to investigate the relationship between statistical team ratings and actual on-court performance. By integrating these data sources, we aim to explore questions about team strength, game outcomes, offensive and defensive efficiency, and the extent to which advanced statistical ratings reflect real game results.

The project uses Python for data collection and preparation, SQLite for relational data storage and SQL analysis, and data visualizations to communicate findings. We also plan to develop a FastAPI application to make selected project data and analytical results accessible through API endpoints.
 

## Repo Structure

```
ACC_Captsone/
├── README.md         <- this file
├── API/
│   ├── main.py
│   ├── requirements.txt
│   ├── acc.db
├── NOTEBOOKS/
│   ├── Data_Collection_Notebook.ipynb 
├── DATA/
│   ├── 2027_team_results.csv
│   ├── torvik_acc_clean.csv
│   ├── torvik_team_crosswalk.csv
│   ├── espn_2026-12-14.json
│   ├── espn_games_clean.csv
│   └── acc_combined_games.csv
```

## Data

| File | Source | Notes |
|------|--------|-------|
| `2027_team_results.csv` | Bart Torvik | Original 2026–2027 college basketball team statistics dataset. Contains advanced performance metrics for Division I teams. |
| `torvik_acc_clean.csv` | Bart Torvik | Cleaned dataset containing the 18 ACC teams. Includes team name, conference, record, adjusted offensive efficiency (`adjoe`), adjusted defensive efficiency (`adjde`), Barthag (`barthag`), and national ranking. |
| `torvik_team_crosswalk.csv` | Bart Torvik / ESPN | Team-name crosswalk used to standardize differences between Torvik and ESPN team names. All 18 ACC teams were successfully matched. |
| `espn_2026-12-14.json` | ESPN API | Raw JSON response retrieved from ESPN's scoreboard API for December 14, 2026. |
| `espn_games_clean.csv` | ESPN API | Cleaned game-level dataset containing 191 games collected between November 3 and December 14, 2026. Includes game dates, home and away teams, scores, ESPN team IDs, abbreviations, and game completion status. |
| `acc_combined_games.csv` | ESPN API / Bart Torvik | Combined dataset joining ESPN game results with Bart Torvik performance metrics for ACC teams. Contains 191 games and 20 columns, with Torvik ratings attached wherever available. |

### Data Collection

We used the **Bart Torvik** website to obtain advanced college basketball statistics for the 2026–2027 season. The original dataset was filtered to include the 18 ACC teams, and selected performance metrics were retained for analysis. A team-name crosswalk was created to standardize naming differences between Bart Torvik and ESPN.

We also used the **ESPN Scoreboard API**: `https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard`.

We collected game data for ACC teams from November 3 through December 14, 2026, using the `groups=2` parameter. This returned ACC games against both conference and nonconference opponents. The API data was cleaned to extract game IDs, dates, home and away teams, scores, ESPN team IDs, abbreviations, and game completion status.

Finally, the ESPN game data was combined with the cleaned Bart Torvik dataset using standardized team names. Torvik performance metrics were attached to ACC teams, while non-ACC opponents were retained with missing Torvik ratings where applicable.

## API Deployment

The ACC Reality Check API is built using **FastAPI** and **SQLite**. It retrieves team ratings, game results, and player statistics from the `acc.db` database, which combines ESPN game data with Bart Torvik ratings for the 2026–27 men's college basketball season.

The API is deployed using PythonAnywhere and is accessible at:


Note: This is the base URL only and does not display API data by itself. Use the specific endpoint URLs listed below to retrieve data.
- **Live API:** https://hershi03.pythonanywhere.com/

  
- **Interactive API Documentation:** https://hershi03.pythonanywhere.com/docs

### API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/teams` | GET | Returns all 18 ACC teams with their records, efficiency margins, average opponent Barthag ratings, and team labels. |
| `/teams/{team}` | GET | Returns a single team's summary and its five most recent games, including opponents and scoring margins. |
| `/games?date=YYYY-MM-DD` | GET | Returns all games stored in the database for a specific date, including both teams and final scores. |
| `/matchup?a={team1}&b={team2}` | GET | Compares two ACC teams using their current ratings, identifies the projected favorite, and reports the efficiency-margin difference. |
| `/leaders?stat={stat}` | GET | Returns ACC player rankings by points, rebounds, assists, steals, or blocks per game. |

### Example Requests

```text
GET /teams
GET /teams/Duke
GET /games?date=2026-12-16
GET /matchup?a=Duke&b=Virginia
GET /leaders?stat=points
```


The /matchup endpoint determines the favorite team by comparing the two teams' Barthag ratings. The team with the higher Barthag is identified as the favorite and the efficiency-margin gap is reported separately.

The `/leaders` endpoint accepts the following statistics: `points`, `rebounds`, `assists`, `steals`, and `blocks`. Invalid statistics return HTTP 400, while requests for unknown teams return HTTP 404.

### Technologies/Tools Used

- **FastAPI:** Builds and serves the REST API.
- **SQLite:** Stores the project data in `acc.db`.
- **Python:** Handles database queries and API logic.
- **PythonAnywhere:** Hosts the publicly accessible API.

Note: The API reads from the existing SQLite database and does not make live requests to ESPN or Bart Torvik when endpoints are accessed.





## How to run

1. Open `notebooks/walmart_hurricane_final.ipynb` in Google Colab. You can use the "Open in Colab" badge, or go to File → Open notebook → GitHub and paste the repo link.
2. Run the first cell, which clones the repo so the notebook can access the `data/` folder.
3. Go to Runtime → **Restart and run all** to run the whole notebook. You'll need internet for the weather API part.
4. You don't need an API key since Open-Meteo is free. We used `pandas`, `matplotlib`, `sqlite3`, and `requests`, which are already available in Colab.

You can also run it on your own computer by cloning the repo, opening the notebook in Jupyter, and running all the cells. The notebook checks for the files in `data/` or `../data/`.

## Key findings



## Recommendation



## Reflection


**Angelia:** 

If we had another week, I think I would've started Q4 and Q5 earlier since they weren't started yet at our first checkpoint. I also think we should've agreed on one cleaning method earlier because some of our numbers didn't match at first. For example, my first Q2 results showed 49,643 units, but after removing duplicates and rows with missing timestamps, it was actually 47,897.

I think my biggest contribution was figuring out the different SKU codes and category names and combining them so the data was more accurate. I also used SQL to check the board game sales against the database instead of only relying on the CSV.

**Megha:** 

I cleaned the data, made the decision log, and did Q1, which made the most sense because the other questions all depended on having clean data first. 

If we had another week, I would have put the cleaning in one shared function at the start and started this earlier, since we ended up with the cleaning steps copied in more than one place and our unit totals didn't match at first. I would also have checked the rows with missing timestamps before dropping them, instead of just assuming they wouldn't change the results. 

I think my most valuable skill was careful cleaning and writing down every decision, with how many rows it affected, so that everyone else could trust the data and explain it. One thing that showed it worked was that my Q1 Breakfast numbers (73 to 377 units/day) matched Angelia's Pop-Tarts numbers from Q2, so our cleaning agreed.


**Hershi:** 


I worked on Question 3, the weather correlation analysis, and the Open-Meteo API integration. This included the daily_weather() function with retries, the daily sales-to-weather join with row-count checks, the category-level correlation heatmap, and the lag analysis. I also standardized the 18 category labels down to 10 and rebuilt the Orlando sales subset so Q3 used the same cleaning rules as Q1.

My biggest contribution was the lag analysis. It showed that Orlando’s sales peaked on Sep 24 and wind peaked on Sep 26. Also I saw that the correlation with wind rises from 0.46 on the same day to 0.77 when sales are compared with wind two days later. This changed the Q3 answer from a weak same-day correlation to a clear timing pattern. Overall, shoppers bought before the storm arrived, not during it.
