import mysql.connector

try:
    connection = mysql.connector.connect(
        host="127.0.0.1",
        user="pythonuser",
        password="python123",
        database="flight_game",
        port=3306
    )

    print("Connected successfully!")
    connection.close()

except Exception as e:
    print("Error:", e)