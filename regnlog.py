import sqlite3

def userdb():
    dbconnect = sqlite3.connect('users.db')
    cursor = dbconnect.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL
        )
    """)
    dbconnect.commit()
    dbconnect.close()

def register(username, password):
    dbconnect = sqlite3.connect('users.db')
    cursor = dbconnect.cursor()
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )
    dbconnect.commit()
    dbconnect.close()

def log_in(username, password):
    dbconnect = sqlite3.connect('users.db')
    cursor = dbconnect.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password)
    )
    user = cursor.fetchone()
    dbconnect.close()
    if user == None:
        return False
    else:
        return True