import os

import psycopg
from psycopg.rows import dict_row

from settings import Settings


class DBHelper:
    def get_connection(self):
        return psycopg.connect(
            host=Settings.db_host,
            port=5432,
            dbname=Settings.db_name,
            user=Settings.db_user,
            password=Settings.db_password,
            row_factory=dict_row
        )

    def initialize(self):
        with self.get_connection() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS entities (
                    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                    date DATE NOT NULL,
                    name TEXT NOT NULL,
                    description TEXT
                )
                """
            )
            conn.execute("CREATE INDEX IF NOT EXISTS idx_entities_date ON entities(date)")

    def insert_entities(self, date, name, description):
        with self.get_connection() as conn:
            conn.execute(
                """
                INSERT INTO entities (date, name, description)
                VALUES (%s, %s, %s)
                """,
                (date, name, description)
            )
    
    def get_entries_between(self, start_date, end_date):
        with self.get_connection() as conn:
            return conn.execute(
                """
                SELECT *
                FROM entities
                WHERE date BETWEEN %s AND %s
                ORDER BY date, id
                """,
                (start_date, end_date)
            ).fetchall()
    
    def get_all_reminders(self, start_date):
            with self.get_connection() as conn:
                return conn.execute(
                    """
                    SELECT *
                    FROM entities
                    WHERE date > %s
                    ORDER BY date, id
                    """,
                    (start_date,)
                ).fetchall()


pg_helper = DBHelper()