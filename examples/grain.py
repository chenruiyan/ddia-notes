"""Tag membership can multiply rows. Count each qualifying event once."""
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE clicks (
    id INTEGER PRIMARY KEY, campaign INTEGER, cost INTEGER
);
CREATE TABLE tags (
    campaign INTEGER, tag TEXT, PRIMARY KEY(campaign, tag)
);
INSERT INTO clicks VALUES (1, 7, 50), (2, 8, 50), (3, 9, 80);
INSERT INTO tags VALUES (7, 'A'), (7, 'B'), (8, 'A'), (9, 'C');
""")
joined = """
FROM clicks AS c JOIN tags AS t ON c.campaign = t.campaign
WHERE t.tag IN ('A', 'B')
"""
correct = """
SELECT SUM(c.cost) FROM clicks AS c
WHERE EXISTS (
    SELECT 1 FROM tags AS t
    WHERE t.campaign = c.campaign
      AND t.tag IN ('A', 'B')
)
"""


def total(sql):
    return db.execute(sql).fetchone()[0]


if __name__ == "__main__":
    totals = (total("SELECT SUM(c.cost) " + joined),
              total("SELECT SUM(DISTINCT c.cost) " + joined),
              total(correct))
    for name, value in zip(("JOIN", "DISTINCT cost", "EXISTS"), totals):
        print(f"{name} -> {value} cents")
    assert totals == (150, 50, 100)
    db.close()
