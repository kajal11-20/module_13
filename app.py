from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)

DB_CONFIG = {
    "host": "127.0.0.1",
    "user": "pythonuser",
    "password": "python123",
    "database": "flight_game",
    "port": 3306,
}


def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def is_prime(number):
    if number < 2:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True


@app.route("/prime_number/<int:number>", methods=["GET"])
def prime_number(number):
    response = {
        "Number": number,
        "isPrime": is_prime(number)
    }
    return jsonify(response)


@app.route("/airport/<icao>", methods=["GET"])
def airport_info(icao):
    connection = get_connection()
    cursor = connection.cursor()

    sql = "SELECT name, municipality FROM airport WHERE ident = %s"
    cursor.execute(sql, (icao.upper(),))
    result = cursor.fetchone()

    cursor.close()
    connection.close()

    if result:
        response = {
            "ICAO": icao.upper(),
            "Name": result[0],
            "Location": result[1]
        }
    else:
        response = {
            "error": "Airport not found"
        }

    return jsonify(response)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)