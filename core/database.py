import sqlite3
from pathlib import Path
import sys


def project_root():
    """
    Trả về thư mục gốc của project hoặc ứng dụng đóng gói.
    """

    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent

    return Path(__file__).resolve().parent.parent


def storage_dir():

    path = project_root() / "storage" / "database"

    path.mkdir(
        parents=True,
        exist_ok=True
    )

    return path


def database_path():

    return storage_dir() / "vietlott.db"


def get_connection():

    return sqlite3.connect(database_path())


def create_tables():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS draws (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            draw_id INTEGER UNIQUE,
            draw_date TEXT,

            n1 INTEGER,
            n2 INTEGER,
            n3 INTEGER,
            n4 INTEGER,
            n5 INTEGER,
            n6 INTEGER,

            special INTEGER

        )
    """)

    conn.commit()
    conn.close()