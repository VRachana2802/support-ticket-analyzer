from generate_data import build
from queries import QUERIES

def rows(db, name):
    return db.execute(QUERIES[name]).fetchall()

def test_totals_match():
    db = build(":memory:", n=200)
    assert sum(r[1] for r in rows(db, "SLA by site")) == 200
    assert sum(r[1] for r in rows(db, "Top causes")) == 200
    assert rows(db, "Top causes")[-1][3] == 100.0

def test_breach_rule():
    db = build(":memory:", n=0)
    db.executemany("INSERT INTO tickets VALUES (?,?,?,?,?,?)", [
        (1, "Site A", "P1", "API timeout", "2026-07-01", 4.0),   # exactly on SLA
        (2, "Site A", "P1", "API timeout", "2026-07-02", 4.1)])  # breached
    assert rows(db, "SLA by site") == [("Site A", 2, 1, 50.0)]
