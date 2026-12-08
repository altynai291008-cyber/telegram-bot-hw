import sqlite3
from database import queries

DB_NAME = "movies.db"


def create_table():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(queries.CREATE_TABLE_MOVIES)
        conn.commit()


def add_movie(title: str, genre: str, rating: int):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(queries.INSERT_MOVIE, (title, genre, rating))
        conn.commit()