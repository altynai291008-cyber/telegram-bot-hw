CREATE_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    hobby TEXT
)
"""

CREATE_MOVIES_TABLE = """
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    movie_title TEXT,
    genre TEXT
)
"""

INSERT_USER = """
INSERT INTO users (name, age, hobby) VALUES (?, ?, ?)
"""

INSERT_MOVIE = """
INSERT INTO movies (user_id, movie_title, genre) VALUES (?, ?, ?)
"""

SELECT_ALL_INFO = """
SELECT users.name, users.age, users.hobby, movies.movie_title, movies.genre
FROM users
INNER JOIN movies ON users.id = movies.user_id
"""