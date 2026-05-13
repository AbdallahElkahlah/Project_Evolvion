from flask import Flask, render_template, request, redirect, abort, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import random
import os

app = Flask(__name__, template_folder='../templates')
app.secret_key = os.urandom(24)

@app.route('/account')
def account():
    render_template("account.html")

@app.route('deleteaccount', methods=["GET", "POST", "DELETE"])
def delete_account():
    return 


if __name__ == '__main__':
    app.run(debug=True)