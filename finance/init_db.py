import sqlite3

def initdb():
    conn = sqlite3.connect("finance.db")
    cursor = conn.cursor()

    cursor.execute("""
                CREATE TABLE IF NOT EXISTS stocks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    symbol TEXT UNIQUE NOT NULL
                );
            """)
    cursor.execute("""
                   CREATE TABLE IF NOT EXISTS purchases (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   user_id INTEGER NOT NULL,
                   stock_id INTEGER NOT NULL,
                   quantity INTEGER NOT NULL,
                   FOREIGN KEY (user_id) REFERENCES users(id),
                   FOREIGN KEY (stock_id) REFERENCES stocks(id)
                   );
                   """)
    conn.commit()
    conn.close()

initdb()
