import sqlite3

def get_connection(db_path: str = "pantrypilot.db") -> sqlite3.Connection:
    conn = sqlite3.connect(db_path,check_same_thread=False)
    conn.row_factory = sqlite3.Row 
    return conn

def init_db(conn: sqlite3.Connection) -> None:
    with conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name STRING UNIQUE NOT NULL,
            category STRING NOT NULL,
            quantity INTEGER NOT NULL,
            unit TEXT NOT NULL,
            expiry_date TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)