from flask import Flask
import sqlite3
import os

app = Flask(__name__)


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

app.config["DATABASE_FILENAME"] = os.path.join(
    BASE_DIR,
    "var",
    "Evolvion.sqlite3"
)

SCHEMA_PATH = os.path.join(
    BASE_DIR,
    "SQL",
    "schema.sql"
)

conn = sqlite3.connect(app.config["DATABASE_FILENAME"])

with open(SCHEMA_PATH, "r") as file:
    conn.executescript(file.read())

conn.commit()
conn.close()


app.secret_key = os.urandom(24)


from View.Account import *
from View.Login import *

if __name__ == "__main__":
    app.run(debug=True)