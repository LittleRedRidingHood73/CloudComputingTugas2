from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)

@app.route('/')
def hello():
    db_status = "Not Connected"
    try:
        connection = mysql.connector.connect(
            host='db',
            user=os.environ.get('MYSQL_USER'),
            password=os.environ.get('MYSQL_PASSWORD'),
            database=os.environ.get('MYSQL_DATABASE')
        )
        if connection.is_connected():
            db_status = "Connected to MySQL!"
            connection.close()
    except Exception as e:
        db_status = f"Connection Failed: {str(e)}"

    return f"<h1>Hello from Case 5!</h1><p>Database Status: {db_status}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
