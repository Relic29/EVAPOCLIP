import sqlite3


def connect_db():
    conn = sqlite3.connect("database.db", timeout=20, check_same_thread=False)
    return conn


# USERS TABLE
def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT,
        role TEXT
    )
    """)

    conn.commit()
    conn.close()


# LOGIN LOGS
def create_login_logs():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS login_logs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


# CLIPBOARD LOGS
def create_logs_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS paste_logs(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        datatype TEXT,
        data TEXT,
        time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


# SECURITY ALERTS
def create_alerts_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS security_alerts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        alert_type TEXT,
        time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


# INSERT CLIPBOARD LOG
def insert_log(username, datatype, data):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO paste_logs(username,datatype,data) VALUES(?,?,?)",
        (username, datatype, data)
    )

    conn.commit()
    conn.close()


# INSERT SECURITY ALERT
def insert_alert(username, alert):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO security_alerts(username,alert_type) VALUES(?,?)",
        (username, alert)
    )

    conn.commit()
    conn.close()


# DEFAULT ADMIN
def create_default_admin():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE role='admin'")
    admin = cursor.fetchone()

    if not admin:
        cursor.execute(
            "INSERT INTO users(username,password,role) VALUES(?,?,?)",
            ("admin", "admin123", "admin")
        )

    conn.commit()
    conn.close()

def clear_logs():

    import sqlite3

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM paste_logs")

    conn.commit()
    conn.close()