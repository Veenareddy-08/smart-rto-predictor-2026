from flask import (
    Flask,
    render_template,
    request,
    jsonify
)

import sqlite3

from utils.risk_engine import (
    calculate_risk
)

app = Flask(__name__)

DATABASE = "instance/database.db"


def init_db():

    conn = sqlite3.connect(DATABASE)

    cur = conn.cursor()

    cur.execute("""

        CREATE TABLE IF NOT EXISTS orders (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            pincode TEXT,

            payment TEXT,

            orders INTEGER,

            previous_rto INTEGER,

            address TEXT,

            risk_score INTEGER,

            risk_level TEXT

        )

    """)

    conn.commit()

    conn.close()


init_db()


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect(DATABASE)

    cur = conn.cursor()

    cur.execute(
        """
        SELECT risk_level,
               COUNT(*)
        FROM orders
        GROUP BY risk_level
        """
    )

    data = cur.fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        chart_data=data
    )


@app.route("/history")
def history():

    conn = sqlite3.connect(DATABASE)

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM orders
        ORDER BY id DESC
        """
    )

    rows = cur.fetchall()

    conn.close()

    return render_template(
        "history.html",
        orders=rows
    )


@app.route(
    "/predict",
    methods=["POST"]
)
def predict():

    data = request.json

    result = calculate_risk(

        data["pincode"],

        data["payment"],

        int(data["orders"]),

        int(data["rto"]),

        data["address"]

    )

    conn = sqlite3.connect(
        DATABASE
    )

    cur = conn.cursor()

    cur.execute(

        """

        INSERT INTO orders (

            pincode,

            payment,

            orders,

            previous_rto,

            address,

            risk_score,

            risk_level

        )

        VALUES (

            ?, ?, ?, ?, ?, ?, ?

        )

        """,

        (

            data["pincode"],

            data["payment"],

            int(data["orders"]),

            int(data["rto"]),

            data["address"],

            result["score"],

            result["level"]

        )

    )

    conn.commit()

    conn.close()

    return jsonify(result)


if __name__ == "__main__":

    app.run(
        debug=True
    )