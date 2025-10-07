from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

DB_NAME = "bunget_manager.db"

def init_db():
    conn = sqlite3.connect(DB_NAME) # Opens a connection to the database file name 'bunget_manager.db'
    cursor = conn.cursor() # Creates a Cursor/Tool that lets us send commands(SELECT, INSERT...) to the database

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUW NOT NULL,
        password TEXT NOT NULL
        )
        """)
    
    conn.commit() # Save changes to the dabase
    conn.close() # Close the connection to the database.


# old way
# @app.route("/api/health", methods=["GET"])
# def health_check():
#     return jsonify({"status": "OK"}), HTTPStatus.OK

# easier way
@app.get("/api/health")
def health_check():
    return jsonify({"status": "OK"}), 200


# =======[ USER ]=========
@app.post("/api/register")
def register():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # INsert a new user into DB
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    conn.commit()
    conn.close()

    return jsonify({"message": "user registered successfully"}), 201


@app.get("/api/users/<int:user_id>")
def get_user(user_id):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row # Allows column values to be retrived by name, row["username"]
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE id=?", (user_id,))
    row = cursor.fetchone()
    conn.close()

    return jsonify({"id": row["id"], "username": row["username"]}), 200


if __name__ == "__main__":
    init_db()
    app.run(debug=True)