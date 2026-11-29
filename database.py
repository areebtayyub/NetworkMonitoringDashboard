import sqlite3
from sqlite3 import Connection, Error

def get_connection() -> Connection | None:
    try:
        con = sqlite3.connect("network_monitor.db")
        return con
    except Error as e:
        print(f"Error connecting to the database: {e}")
        return None


def initialize_database() -> None:
    con = get_connection()
    if con is None:
        return 
    
    try:
        cur = con.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS devices(
            device_id INTEGER PRIMARY KEY, 
            device_name TEXT NOT NULL, 
            ip_address TEXT NOT NULL UNIQUE, 
            description TEXT, 
            status TEXT NOT NULL DEFAULT 'Not Checked', 
            latency REAL CHECK ( latency >= 0),
            last_checked TEXT
            )
        """)

        con.commit()
    except Error as e:
        print(f"Database Initialization failed:{e}")
    finally:
        con.close()


if __name__ == "__main__":
    initialize_database()
