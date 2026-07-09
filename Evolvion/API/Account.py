from flask import Flask, render_template, request, redirect, abort, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
import API
import sqlite3
import random
import os

app = Flask(__name__, template_folder='../templates')

@app.route('/account')
def account():
    return render_template("account.html")

@app.route('/Logout', methods=["GET", "POST"])
def logout():
    return render_template("Logout.html")
