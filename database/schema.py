"""
Database schema.
"""

from database.database import Database


def create_schema():

    db = Database()

    db.execute("""
        CREATE TABLE IF NOT EXISTS applications
        (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            executable TEXT NOT NULL,

            installed INTEGER DEFAULT 1,

            favorite INTEGER DEFAULT 0

        )
        """)

    db.close()
