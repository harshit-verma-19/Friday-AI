"""
SQLite database manager for F.R.I.D.A.Y.
"""

import sqlite3
from pathlib import Path


class Database:

    def __init__(self):

        self.path = Path("database/friday.db")

        self.connection = sqlite3.connect(self.path)

        self.cursor = self.connection.cursor()

    def execute(self, query, parameters=()):

        self.cursor.execute(query, parameters)

        self.connection.commit()

    def fetchall(self, query, parameters=()):

        self.cursor.execute(query, parameters)

        return self.cursor.fetchall()

    def fetchone(self, query, parameters=()):

        self.cursor.execute(query, parameters)

        return self.cursor.fetchone()

    def close(self):

        self.connection.close()
