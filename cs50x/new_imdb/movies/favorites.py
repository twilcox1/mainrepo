import sqlite3

conn = sqlite3.connect('favorites.db')
conn.row_factory = sqlite3.Row

favorite = input("favorite: ")

conn.execute("SELECT COUNT(*) AS n FROM favorites WHERE language = ?", favorites=favorite)


