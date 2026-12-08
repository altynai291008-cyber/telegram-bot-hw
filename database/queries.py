CREATE_TABLE_MOVIES = """
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    genre TEXT,
    rating INTEGER
)
"""

INSERT_MOVIE = """
INSERT INTO movies (title, genre, rating)
VALUES (?, ?, ?)
"""