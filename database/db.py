import sqlite3


def create_database():
    connection = sqlite3.connect("requests.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS request_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            method TEXT,
            url TEXT,
            status_code INTEGER
        )
    """)

    connection.commit()
    connection.close()


def save_request(method, url, status_code):
    connection = sqlite3.connect("requests.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO request_history (method, url, status_code)
        VALUES (?, ?, ?)
        """,
        (method, url, status_code)
    )

    connection.commit()
    connection.close()


def get_request_history():
    connection = sqlite3.connect("requests.db")
    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, method, url, status_code
        FROM request_history
        ORDER BY id DESC
    """)

    history = cursor.fetchall()

    connection.close()

    return history