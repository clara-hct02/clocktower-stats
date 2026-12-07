def allPlayers(conn):
    return conn.execute("""
        SELECT DISTINCT name FROM players
        ORDER BY name ASC
    """).fetchall()

def winRates(conn):
    return conn.execute("""
        SELECT gp.name,
            COUNT(*) AS games,
            SUM(gp.team = g.winner) AS wins,
            ROUND(AVG(gp.team = g.winner), 3) AS win_rate
        FROM players gp
        JOIN games g ON g.id = gp.game_id
        GROUP BY gp.name
        ORDER BY games DESC
    """).fetchall()

def evilWinRates(conn):
    return conn.execute("""
        SELECT gp.name,
            COUNT(*) AS evil_games,
            SUM(gp.team = g.winner) AS evil_wins,
            ROUND(AVG(gp.team = g.winner), 3) AS win_rate
        FROM players gp
        JOIN games g ON g.id = gp.game_id
        WHERE gp.team = 'evil'
        GROUP BY gp.name
        ORDER BY evil_games DESC
    """).fetchall()

def goodWinByGroup(conn):
    goodWins = conn.execute("""
        SELECT games.group_name,
            ROUND(AVG('good' = games.winner), 3) AS win_rate
        FROM games
        GROUP BY games.group_name
    """).fetchall()

    print(goodWins)

def alignmentBreakdown(conn):
    return conn.execute("""
        SELECT gp.name,
            COUNT(*) AS games,
            SUM(gp.team = 'good'),
            SUM (gp.team = 'evil')
        FROM players gp
        JOIN games g ON g.id = gp.game_id
        GROUP BY gp.name
        ORDER BY games DESC
    """).fetchall()

def myWinRates(conn):
    return conn.execute("""
        SELECT g.id
        FROM players gp
        JOIN games g ON g.id = gp.game_id
        WHERE gp.name = 'Kana' AND gp.team = g.winner
    """).fetchall()
