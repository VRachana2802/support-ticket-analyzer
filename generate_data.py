"""Create a SQLite database of SYNTHETIC support tickets."""
import random, sqlite3
from datetime import datetime, timedelta

SITES = ["Site A", "Site B", "Site C", "Site D"]
CAUSES = ["Data sync delay", "Missing serial number", "API timeout", "Duplicate record", "Access issue"]
SLA_HOURS = {"P1": 4, "P2": 24, "P3": 72}

def build(path="tickets.db", n=600, seed=42):
    r = random.Random(seed)
    db = sqlite3.connect(path)
    db.executescript("""
    DROP TABLE IF EXISTS tickets; DROP TABLE IF EXISTS sla;
    CREATE TABLE sla(priority TEXT PRIMARY KEY, hours INTEGER);
    CREATE TABLE tickets(id INTEGER PRIMARY KEY, site TEXT, priority TEXT REFERENCES sla,
      cause TEXT, opened TEXT, resolve_hours REAL);
    """)
    db.executemany("INSERT INTO sla VALUES (?,?)", SLA_HOURS.items())
    for i in range(1, n + 1):
        p = r.choices(list(SLA_HOURS), weights=[1, 3, 6])[0]
        opened = datetime(2026, 7, 1) + timedelta(hours=r.randrange(24 * 150))
        db.execute("INSERT INTO tickets VALUES (?,?,?,?,?,?)", (
            i, r.choice(SITES), p, r.choices(CAUSES, weights=[5, 3, 4, 2, 2])[0],
            opened.isoformat(sep=" "), round(r.expovariate(1 / (SLA_HOURS[p] * 0.7)), 1)))
    db.commit()
    return db

if __name__ == "__main__":
    build().close()
    print("Created tickets.db")
