
from flask import Flask
import pymysql
import os
import time

app = Flask(__name__)

def get_db():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "db"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE"),
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=True
    )

@app.route("/")
def home():
    connection = None

    for attempt in range(30):
        try:
            connection = get_db()
            break
        except pymysql.MySQLError:
            time.sleep(2)

    if connection is None:
        return "Database connection failed", 503

    try:
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS visits (
                    id INT PRIMARY KEY,
                    count INT NOT NULL
                )
            """)

            cursor.execute("""
                INSERT INTO visits (id, count)
                VALUES (1, 1)
                ON DUPLICATE KEY UPDATE count = count + 1
            """)

            cursor.execute("SELECT count FROM visits WHERE id = 1")
            result = cursor.fetchone()

        return f"""
            <h1>Welcome to My Docker Guestbook!</h1>
            <h2>Total Visits: {result['count']}</h2>
            <p>Built using Flask, MySQL and Docker Compose.</p>
        """

    finally:
        connection.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

