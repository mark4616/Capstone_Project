import os
import sqlite3
from typing import Optional

DEFAULT_DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "countries.db")


class CountryDatabaseManager:
    """CRUD access to the countries table, keyed by the country name."""

    def __init__(self, db_path: str = DEFAULT_DB_PATH):
        self.db_path = db_path

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def create_table(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS countries (
                    name TEXT PRIMARY KEY,
                    capital TEXT NOT NULL,
                    population INTEGER NOT NULL,
                    area REAL NOT NULL
                )
                """
            )
        conn.close()

    def create(self, country: dict) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO countries (name, capital, population, area) VALUES (?, ?, ?, ?)",
                (country["name"], country["capital"], country["population"], country["area"]),
            )
        conn.close()

    def upsert(self, country: dict) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO countries (name, capital, population, area) VALUES (?, ?, ?, ?)
                ON CONFLICT(name) DO UPDATE SET
                    capital = excluded.capital,
                    population = excluded.population,
                    area = excluded.area
                """,
                (country["name"], country["capital"], country["population"], country["area"]),
            )
        conn.close()

    def read_all(self) -> list[dict]:
        with self._connect() as conn:
            rows = conn.execute("SELECT name, capital, population, area FROM countries ORDER BY name").fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def read_one(self, name: str) -> Optional[dict]:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT name, capital, population, area FROM countries WHERE name = ?", (name,)
            ).fetchone()
        conn.close()
        return dict(row) if row else None

    def update(self, name: str, fields: dict) -> bool:
        allowed = {"capital", "population", "area"}
        updates = {key: value for key, value in fields.items() if key in allowed and value is not None}
        if not updates:
            return self.read_one(name) is not None
        assignments = ", ".join(f"{column} = ?" for column in updates)
        with self._connect() as conn:
            cursor = conn.execute(
                f"UPDATE countries SET {assignments} WHERE name = ?", (*updates.values(), name)
            )
            changed = cursor.rowcount > 0
        conn.close()
        return changed

    def delete(self, name: str) -> bool:
        with self._connect() as conn:
            cursor = conn.execute("DELETE FROM countries WHERE name = ?", (name,))
            deleted = cursor.rowcount > 0
        conn.close()
        return deleted
