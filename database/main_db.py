import sqlite3
from database import queries

DB_NAME = "movies.db"


def create_table():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(queries.CREATE_USERS_TABLE)
        cursor.execute(queries.CREATE_MOVIES_TABLE)
        conn.commit()


import sqlite3
from database import queries

DB_NAME = "movies.db"


def create_table():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(queries.CREATE_USERS_TABLE)
        cursor.execute(queries.CREATE_MOVIES_TABLE)
        conn.commit()


def add_user(name: str, age: int, hobby: str) -> int:
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(queries.INSERT_USER, (name, age, hobby))
        conn.commit()
        return cursor.lastrowid


def add_movie(user_id: int, movie_title: str, genre: str):
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(queries.INSERT_MOVIE, (user_id, movie_title, genre))
        conn.commit()


def get_all_info():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(queries.SELECT_ALL_INFO)
        return cursor.fetchall()