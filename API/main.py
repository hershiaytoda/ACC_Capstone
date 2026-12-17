
from pathlib import Path
import sqlite3
from datetime import datetime

from fastapi import FastAPI, HTTPException, Query


# Create the FastAPI application
app = FastAPI(
    title="ACC Basketball API",
    description="ACC basketball teams, games, matchups, and player leaders.",
    version="1.0.0"
)

# Find acc.db in the same folder as main.py
DB_PATH = Path(__file__).resolve().parent / "acc.db"


# Connect to the database and execute a SQL query
def run_query(query, params=()):
    if not DB_PATH.exists():
        raise HTTPException(
            status_code=500,
            detail="Database file acc.db was not found."
        )

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    try:
        results = connection.execute(query, params).fetchall()
        return [dict(row) for row in results]
    finally:
        connection.close()


# Get the latest rating snapshot for a team
def get_team_summary(team_name):
    query = """
        WITH latest_rating AS (
            SELECT *
            FROM ratings
            WHERE snapshot_date = (
                SELECT MAX(snapshot_date) FROM ratings
            )
        ),
        opponent_strength AS (
            SELECT
                tg.team_id,
                AVG(r.barthag) AS avg_opponent_barthag
            FROM team_games tg
            JOIN teams opponent
                ON tg.opponent_id = opponent.team_id
            LEFT JOIN latest_rating r
                ON r.torvik_team = opponent.torvik_name
            GROUP BY tg.team_id
        )
        SELECT
            t.team_id,
            t.espn_name AS team,
            r.record,
            r.snapshot_date,
            r.adjoe,
            r.adjde,
            r.adjoe - r.adjde AS efficiency_margin,
            r.barthag,
            r.barthag_rank,
            o.avg_opponent_barthag
        FROM teams t
        JOIN latest_rating r
            ON r.torvik_team = t.torvik_name
        LEFT JOIN opponent_strength o
            ON o.team_id = t.team_id
        WHERE t.is_acc = 1
          AND LOWER(t.espn_name) = LOWER(?)
    """

    results = run_query(query, (team_name,))

    if not results:
        return None

    return results[0]


# Assign a short descriptive label to each team
def get_team_label(team):
    record = team["record"]
    margin = team["efficiency_margin"]
    opponent_barthag = team["avg_opponent_barthag"]

    losses = int(record.split("-")[1])

    if losses == 0:
        return "Unbeaten"
    elif opponent_barthag is not None and opponent_barthag >= 0.600:
        return "Tough schedule"
    elif margin >= 15:
        return "High efficiency margin"
    elif margin > 0:
        return "Positive efficiency margin"
    else:
        return "Negative efficiency margin"


# 1. Return all 18 ACC teams
@app.get("/teams")
def get_teams():
    query = """
        WITH latest_rating AS (
            SELECT *
            FROM ratings
            WHERE snapshot_date = (
                SELECT MAX(snapshot_date) FROM ratings
            )
        ),
        opponent_strength AS (
            SELECT
                tg.team_id,
                AVG(r.barthag) AS avg_opponent_barthag
            FROM team_games tg
            JOIN teams opponent
                ON tg.opponent_id = opponent.team_id
            LEFT JOIN latest_rating r
                ON r.torvik_team = opponent.torvik_name
            GROUP BY tg.team_id
        )
        SELECT
            t.espn_name AS team,
            r.record,
            ROUND(r.adjoe - r.adjde, 2) AS efficiency_margin,
            ROUND(o.avg_opponent_barthag, 4) AS avg_opponent_barthag
        FROM teams t
        JOIN latest_rating r
            ON r.torvik_team = t.torvik_name
        LEFT JOIN opponent_strength o
            ON o.team_id = t.team_id
        WHERE t.is_acc = 1
        ORDER BY efficiency_margin DESC
    """

    teams = run_query(query)

    for team in teams:
        team["label"] = get_team_label(team)

    return teams


# 2. Return one team's summary and its last five games
@app.get("/teams/{team}")
def get_team(team: str):
    summary = get_team_summary(team)

    if summary is None:
        raise HTTPException(
            status_code=404,
            detail="Team not found."
        )

    query = """
        SELECT
            tg.game_date,
            opponent.espn_name AS opponent,
            tg.site,
            tg.pts_for,
            tg.pts_against,
            tg.margin
        FROM team_games tg
        JOIN teams t
            ON tg.team_id = t.team_id
        JOIN teams opponent
            ON tg.opponent_id = opponent.team_id
        WHERE t.team_id = ?
        ORDER BY tg.game_date DESC, tg.game_id DESC
        LIMIT 5
    """

    last_five = run_query(query, (summary["team_id"],))

    summary["label"] = get_team_label(summary)

    return {
        "team_summary": summary,
        "last_five_games": last_five
    }


# 3. Return every game on a specified date
@app.get("/games")
def get_games(
    date: str = Query(...)
):
    # Check that the date is valid and follows YYYY-MM-DD
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Date must use YYYY-MM-DD format."
        )

    query = """
        SELECT
            g.game_id,
            g.game_date,
            home.espn_name AS home_team,
            away.espn_name AS away_team,
            g.home_score,
            g.away_score,
            g.neutral_site
        FROM games g
        JOIN teams home
            ON g.home_id = home.team_id
        JOIN teams away
            ON g.away_id = away.team_id
        WHERE g.game_date = ?
        ORDER BY g.start_utc
    """

    return run_query(query, (date,))



# 4. Compare two ACC teams
@app.get("/matchup")
def get_matchup(
    a: str = Query(...),
    b: str = Query(...)
):
    if a.strip().lower() == b.strip().lower():
        raise HTTPException(
            status_code=400,
            detail="Please provide two different teams."
        )

    team_a = get_team_summary(a)
    team_b = get_team_summary(b)

    if team_a is None or team_b is None:
        raise HTTPException(
            status_code=404,
            detail="One or both teams were not found."
        )

    # Calculate the efficiency-margin difference
    margin_a = team_a["efficiency_margin"]
    margin_b = team_b["efficiency_margin"]

    difference = margin_a - margin_b

    # Determine the favorite using the higher Barthag rating
    if team_a["barthag"] > team_b["barthag"]:
        favorite = team_a["team"]
    elif team_b["barthag"] > team_a["barthag"]:
        favorite = team_b["team"]
    else:
        favorite = "Even"

    return {
        "team_a": team_a,
        "team_b": team_b,
        "favorite": favorite,
        "efficiency_margin_gap": round(abs(difference), 2),
        "team_a_minus_team_b": round(difference, 2)
    }



# 5. Return ACC player leaders by per-game average
@app.get("/leaders")
def get_leaders(
    stat: str = Query(...)
):
    # Only allow the five statistics required by the project
    stat_columns = {
        "points": "pts",
        "rebounds": "reb",
        "assists": "ast",
        "steals": "stl",
        "blocks": "blk"
    }

    stat = stat.lower().strip()

    if stat not in stat_columns:
        raise HTTPException(
            status_code=400,
            detail="Stat must be points, rebounds, assists, steals, or blocks."
        )

    # The SQL column comes from our approved mapping,
    # never directly from the user's input.
    column = stat_columns[stat]

    query = f"""
        SELECT
            p.player,
            t.espn_name AS team,
            COUNT(*) AS games_played,
            ROUND(AVG(p.{column}), 2) AS per_game
        FROM player_games p
        JOIN teams t
            ON p.team_id = t.team_id
        WHERE t.is_acc = 1
        GROUP BY p.player_id, p.player, t.team_id, t.espn_name
        ORDER BY per_game DESC
        LIMIT 25
    """

    return {
        "stat": stat,
        "leaders": run_query(query)
    }
