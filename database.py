import sqlite3


def create_tables():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    # users table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username TEXT PRIMARY KEY,
        password TEXT,
        role TEXT
    )
    """)

    conn.commit()
    conn.close()


def create_logs_table():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    # clipboard logs
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS paste_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        datatype TEXT,
        data TEXT,
        time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def create_default_admin():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username='admin'")

    if cursor.fetchone() is None:
        cursor.execute(
            "INSERT INTO users VALUES (?,?,?)",
            ("admin", "admin123", "admin")
        )

    conn.commit()
    conn.close()


# required for clipboard
def insert_log(username, datatype, data):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO paste_logs(username, datatype, data) VALUES(?,?,?)",
        (username, datatype, data)
    )

    conn.commit()
    conn.close()