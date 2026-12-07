import glob
import json
import os

from db import connect, init_db

def load_roles(conn, path="data/roles.json"):
    with open(path, encoding="utf-8") as f:
        for role in json.load(f):
            conn.execute("""
                INSERT INTO roles (name, team) VALUES (?, ?)
                ON CONFLICT(name) DO UPDATE SET team = excluded.team
            """, (role["name"], role["team"]))

def load_game(conn, game):
    conn.execute("""
        INSERT INTO games (id, script, date, storyteller, group_name, winner,
                           player_count, traveller_count, loric)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(id) DO UPDATE SET
            script = excluded.script,
            date = excluded.date,
            storyteller = excluded.storyteller,
            group_name = excluded.group_name,
            winner = excluded.winner,
            player_count = excluded.player_count,
            traveller_count = excluded.traveller_count,
            loric = excluded.loric
    """, (game["id"], game["script"], game["date"], game["storyteller"],
          game["group_name"], game["winner"], game["player_count"],
          game.get("traveller_count", 0), game.get("loric", False)))

    for p in game["players"]:
        conn.execute("""
            INSERT OR IGNORE INTO players (game_id, name, role, secondary_role, team)
            VALUES (?, ?, ?, ?, ?)
        """, (game["id"], p["name"], p["role"], p.get("secondary_role"), p["team"]))

def load_folder(conn):
    for root, dirs, files in os.walk('data/games/'):
        for n in files:
            with open(os.path.join(root, n), encoding="utf-8") as f:
                load_game(conn, json.load(f))

def load_all(conn):
    load_roles(conn)
    load_folder(conn)

if __name__ == "__main__":
    conn = connect()
    init_db(conn)
    load_all(conn)
    conn.commit()
    conn.close()