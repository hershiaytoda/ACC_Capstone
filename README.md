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
├── README.md                          <- this file
├── CHARTER.md                         <- team charter
├── NOTEBOOKS/
│   ├── walmart_hurricane_final.ipynb  <- final notebook (the deliverable)
│   └── SCRATCH/
│       ├── _2026-10-23 — Midterm Checkpoint — Lab.ipynb
│       └── _2026_10_30_—_Midterm_Progress_—_Lab.ipynb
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


## How to run

1. Open `notebooks/walmart_hurricane_final.ipynb` in Google Colab. You can use the "Open in Colab" badge, or go to File → Open notebook → GitHub and paste the repo link.
2. Run the first cell, which clones the repo so the notebook can access the `data/` folder.
3. Go to Runtime → **Restart and run all** to run the whole notebook. You'll need internet for the weather API part.
4. You don't need an API key since Open-Meteo is free. We used `pandas`, `matplotlib`, `sqlite3`, and `requests`, which are already available in Colab.

You can also run it on your own computer by cloning the repo, opening the notebook in Jupyter, and running all the cells. The notebook checks for the files in `data/` or `../data/`.

## Key findings

- **Q1 Demand surge:** The sales in the week prior to Hurricane Irma landfall (Sep 19–25) increased by 146% over the Sep 1–15 baseline. Breakfast was the greatest increase in terms of dollars (+414%) followed by Emergency Supplies (+184%), Electronics (+150%), Alcohol (+126%) and Entertainment (+125%).
- **Q2 Pop-Tarts:** There were 45 different SKU codes for 63 different product name spellings for the 20 actual products. Pop-Tarts, for example, had 4 different SKUs. After combining the different SKUs for the Pop-Tarts, sales increased from approximately 73 units per day to 377 units per day, an increase of 414% over the average for the 20 products.
- **Q3 Weather:** Sales for the Orlando store (FL-239) had a correlation of r = 0.46 with wind, r = -0.32 with pressure, and r = -0.26 with rain. There was a very strong relationship between sales and wind 2 days later (r = 0.77). This is only based on 30 days of data for one store.
- **Q4 Stores:** All stores saw sales spikes around the same time period with the largest sales increases occurring between Sep 21 and Sep 24–25. The stores closest to the landfall were Miami (2.7x) and Orlando (2.2x).
- **Q5 Board games:** The increase in entertainment sales was nearly identical to the overall increase in sales of all products of 146%. The sales of Monopoly also remained at roughly 4% of total units sold, so there did not appear to be a separate increase in sales of board games.

## Recommendation

Based on what we found, I think Walmart should start sending extra stock to **all Florida stores** about a week before a hurricane is expected to make landfall, instead of only focusing on stores directly in its path. Extra space on trucks should go toward products that increase more than normal shopping does, like Pop-Tarts, other breakfast foods, water, and emergency supplies.

I wouldn't recommend sending extra board games beyond what stores would normally need for the increase in customers. We also think Walmart should combine duplicate SKUs, like the 4 Pop-Tarts codes and 3 Monopoly codes, before analyzing demand for the next storm. Otherwise, it can look like stores need less of a product than they actually do.

## Reflection

### 1. Data Quality Impact (Angelia)
As i was trying to make sense of the Walmart data, I ran into a few products that had been assigned multiple SKU codes and names. For example, there were 45 SKUs for 20 products, with 63 different spellings of product names. For example, Strawberry Pop-Tarts had 4 SKUs (`PT-12`, `SKU#459812`, `POPTART-STRAW`, and `PT_STRAWBERRY`) and 6 different names. I created a mapping table to link the different names to a single product name and verified that the total number of units for the product was the same before and after the mapping (47,897).

After mapping the products, Pop-Tarts went from being a product that on average sold 20 units a day per SKU to a product that on average sold 73 units a day with peak sales of 377 units in the week before landfall. This is a very different picture than before mapping the products. In fact, Pop-Tarts is one of the top selling products in the stores. If we hadn’t mapped the products, Walmart would have ordered less of the product than stores were actually selling. This also happened with Monopoly which had 3 SKUs and entertainment which had 4 category names.

### 2. ETL Trade-offs (Hershi)

One decision I made was how to handle sales rows with missing timestamps. In our cleaning pipeline, 884 of 25,562 raw rows (about 3.5%) had no timestamp and were dropped because the weather data is daily and a transaction with no timestamp cannot be placed on a day. The alternatives were to keep those rows in an “unknown date” bucket, or to spread them across days in proportion to each day’s sales. The first keeps total sales intact but is no use for a daily weather analysis, since those rows can’t be matched to a weather day. The second keeps the totals but invents precision about which day the sales happened. Dropping the rows is only harmless if the missing timestamps are unrelated to demand. If they were concentrated on the busiest pre-landfall days, we could understate or underrepresent the surge and distort the timing of the sales peak relative to the wind peak. Because these rows have no date, we cannot check that directly. With more time or in a further study, I would test how sensitive the result is by adding the missing rows back onto different days and rerunning the lag analysis to see whether sales still lead the wind.


### 3. Pipeline Trust (Megha)

I agree with the CDO. We didn't use any complicated model in this project as everything was averages, percent changes, and correlations, so our answers depended on whether the cleaned data was right. Our code ran fine on the raw data with no errors, but the numbers it gave would have been wrong. The raw data had 60 spellings of 12 store IDs, 37 spellings of 10 categories, prices stored as text with a $, mixed date formats, and 30 duplicate rows. If we hadn't merged the categories, Q1 would have split each real category into pieces and made every surge look smaller. The most fragile part was the timestamps. About 884 rows had no timestamp and had to be dropped, because a row with no date can't go in the baseline or surge window. We never checked whether those rows were spread evenly across days, and we can't check now because the date is gone. If a lot of them were from the days right before landfall, then all of our surge numbers are too low. We also used hand-made dictionaries for the category and SKU fixes, so a new spelling could slip through without an error. Our unit totals didn't match at first because the cleaning steps were copied into more than one place. If we had more time, I would put the cleaning in one shared function and add checks that stop the code if there is an unmapped category or SKU, or a date outside September.

### 4. Business vs. Data (Angelia)

For the board games question, the data wasn't completely clear. The +250% increase only showed up when looking at the peak day, and the inventory data had missing values and some incorrect SKUs. So we couldn't really say for sure what happened.

I was surprised to see that Monopoly sales were around 4% of total sales before and after the storm (3.9% vs. 4.0%). It seems that the increase in sales was due to more customers being in the store, rather than customers specifically wanting to buy board games.

If we make the wrong decision here and Walmart does not stock up on games, then shelves may be empty but games do not spoil and are not as important as other products such as emergency supplies. On the other hand, if Walmart stocks up on too many games then they are taking up space in trucks and on shelves that could be used for other products such as water, Pop-Tarts, etc. that people need more. Therefore, I would not stock up on extra board games for this hurricane, but only increase sales as normal for other products. If we had more time then we could look at multiple hurricanes and see if there is an increase in sales for board games after landfall as well, because on September 26 there was a small increase in sales that I was not able to explain with the data that we have.

### 5. Team Collaboration
We split up the work based on our team charter. Megha worked on cleaning the data, the decision log, and Q1. Hershi did the weather API, joining the data, and Q3. I worked on Q2, Q4, and Q5.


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
