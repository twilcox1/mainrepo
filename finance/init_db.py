import sqlite3

def initdb():
    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()

    cursor.execute("""
                    id INTEGER AUTOINCREMENT,
                    userid PRIMARY KEY TEXT NOT NULL,
                    

            )
