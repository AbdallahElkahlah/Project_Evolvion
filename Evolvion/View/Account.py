from flask import Flask, render_template, request, redirect, abort, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import random
from app import app
from database import get_db

@app.route('/account')
def account():
    return render_template("account.html")

@app.route('/Logout', methods=["GET", "POST"])
def logout():
    return render_template("Logout.html")

@app.route('/settings', methods=["GET", "POST"])
def settings():
    return render_template("Settings.html")

@app.route('/profile_info', methods=["GET", "POST"])
def profile_info():
    print(dict(session))
    conn = get_db()
    print(session.keys())
    user = conn.execute("""
        SELECT username, email, firstname, lastname    
        FROM user_db
        WHERE id = ?       
    """, (session['user']['id'],)).fetchone()
    
    print(user)
    return render_template("Profile_info.html", user=user)

@app.route("/update_profile", methods=["POST"])
def update_profile():
    
    if "user" not in session:
        return redirect("/login")

    conn = get_db()
    
    users = []
    
    temp = conn.execute("""
        SELECT * FROM user_db
    """).fetchall()

    for t in temp:
        print(t)

    username = request.form["username"]
    firstname = request.form["firstname"]
    lastname = request.form["lastname"]
    email = request.form["email"]
    
    error = ""
    reg_email = ""
    reg_username = ""
    
    email_exists = conn.execute("""
        SELECT email 
        FROM user_db
        WHERE email = ?
    """, (reg_email,)).fetchone()
    
    if email_exists:
        error = "Email already exists"
        flash(error)
        return render_template("register.html")
    
    username_exists = conn.execute("""
        SELECT username 
        FROM user_db
        WHERE username = ?
    """, (reg_username,)).fetchone()
    
    if username_exists:
        error = "Username already exists"
        flash(error)
        return render_template("register.html")

    conn.execute("""
        UPDATE user_db
        SET username = ?,
            firstname = ?,
            lastname = ?,
            email = ?
        WHERE id = ?
    """, (
        username,
        firstname,
        lastname,
        email,
        session["user"]["id"]
    ))

    conn.commit()

    return redirect("/profile_info")