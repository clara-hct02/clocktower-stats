from fastapi import APIRouter
import queries
from db import connect

router = APIRouter(prefix="/stats")

@router.get("/win-rates")
def win_rates():
    conn = connect()
    rows = queries.winRates(conn)
    conn.close()
    return [dict(zip(["name", "games", "wins", "win_rate"], r)) for r in rows]

@router.get("/players")
def get_players():
    conn = connect()
    rows = queries.allPlayers(conn)
    conn.close()
    return [dict(zip(["name"], r)) for r in rows]