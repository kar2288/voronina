import sqlite3

db_path = "db/my_app.db"


def get_connection():
    try:
        con = sqlite3.connect(db_path)
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        return con
    except Exception:
        print("Ошибка подключения к базе!")
