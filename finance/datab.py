import sqlite3
from flask import g

DATABASE = "finance.db"

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON;")
    return g.db

def close_db(e=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def get_purchase(id):
    g = get_db()
    rows = g.execute("""
                     SELECT stocks.symbol, purchases.quantity
                     FROM purchases
                     JOIN stocks ON purchases.stock_id = stocks.id
                     WHERE purchases.user_id = ?
                     """, (id,)).fetchall()
    return rows
