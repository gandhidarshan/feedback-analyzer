import sqlite3

DB_FILE = "feedback.db"

def create_table():
    conn = sqlite3.connect(DB_FILE)
    conn.execute("""create table if not exists review
                      (
                          id INTEGER PRIMARY KEY AUTOINCREMENT,
                          label TEXT,
                          text TEXT,
                          score INTEGER
                      )""")
    conn.commit()
    conn.close()

def save_review(results):
    conn = sqlite3.connect(DB_FILE)
    for review in results:
        conn.execute("insert into review (label,text,score) values(?,?,?)",(review["label"],review["text"],review["score"]))
    conn.commit()
    conn.close()

def load_review():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            "select id, label, text, score from review order by id"
        ).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()
