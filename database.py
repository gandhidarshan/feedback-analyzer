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

