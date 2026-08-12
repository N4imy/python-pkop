import sqlite3

def create_db():
    dbconnect = sqlite3.connect('my_database.db')
    cursor = dbconnect.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            mass_start REAL,
            mass_end REAL,
            difference REAL,
            user TEXT NOT NULL
        )
    """)
    dbconnect.commit()
    dbconnect.close()

def log_add(operation):
    dbconnect = sqlite3.connect('my_database.db')
    cursor = dbconnect.cursor()
    cursor.execute("""
        INSERT INTO logs (
            start_time,
            end_time,
            mass_start,
            mass_end,
            difference,
            user
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            operation[0],
            operation[1],
            operation[2],
            operation[3],
            operation[4],
            operation[5]
        )
    )
    dbconnect.commit()
    dbconnect.close()

def log_find(start_date, end_date):
    dbconnect = sqlite3.connect('my_database.db')
    cursor = dbconnect.cursor()
    cursor.execute("""
        SELECT
            start_time,
            end_time,
            mass_start,
            mass_end,
            difference,
            user
        FROM logs
        WHERE start_time <= ?
        AND end_time >= ?
        """,
        (
            end_date,
            start_date
        )
    )
    values = cursor.fetchall()
    dbconnect.close()
    return values

def log_list():
    dbconnect = sqlite3.connect('my_database.db')
    cursor = dbconnect.cursor()
    cursor.execute("""
        SELECT
            start_time,
            end_time,
            mass_start,
            mass_end,
            difference,
            user
        FROM logs
    """)
    values = cursor.fetchall()
    dbconnect.close()
    return values

def log_delete(start_date):
    dbconnect = sqlite3.connect('my_database.db')
    cursor = dbconnect.cursor()
    cursor.execute("""
        DELETE FROM logs
        WHERE start_time = ?
        """,
        (
            start_date,
        )
    )
    dbconnect.commit()
    dbconnect.close()

def log_edit(start_date, new_entry):
    dbconnect = sqlite3.connect('my_database.db')
    cursor = dbconnect.cursor()
    cursor.execute("""
        UPDATE logs
        SET
            start_time = ?,
            end_time = ?,
            mass_start = ?,
            mass_end = ?,
            difference = ?,
            user = ?
        WHERE start_time = ?
        """,
        (
            new_entry[0],
            new_entry[1],
            new_entry[2],
            new_entry[3],
            new_entry[4],
            new_entry[5],
            start_date
        )
    )
    dbconnect.commit()
    dbconnect.close()