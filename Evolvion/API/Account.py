from flask import Flask, render_template, request, redirect, abort, url_for, session, flash, jsonify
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
    

    if "user" not in session:
        return redirect("/login")

    conn = get_db()

    error = None
    success = None


    if request.method == "POST":
        
        username = request.form["username"]
        firstname = request.form["firstname"]
        lastname = request.form["lastname"]
        email = request.form["email"]


        # Check email
        email_exists = conn.execute("""
            SELECT email
            FROM user_db
            WHERE email = ?
            AND id != ?
        """, (
            email,
            session["user"]["id"]
        )).fetchone()


        if email_exists:

            error = "Email already exists"


        else:

            # Check username
            username_exists = conn.execute("""
                SELECT username
                FROM user_db
                WHERE username = ?
                AND id != ?
            """, (
                username,
                session["user"]["id"]
            )).fetchone()


            if username_exists:

                error = "Username already exists"



            else:

                conn.execute("""
                    UPDATE user_db
                    SET username = ?,
                        firstname = ?,
                        lastname = ?,
                        email = ?
                    WHERE id = ?
                """,
                (
                    username,
                    firstname,
                    lastname,
                    email,
                    session["user"]["id"]
                ))

                conn.commit()


                # Update session
                session["user"]["username"] = username
                session["user"]["firstname"] = firstname
                session["user"]["lastname"] = lastname
                session["user"]["email"] = email


                success = "Profile updated successfully"



    # Always load current user data
    user = conn.execute("""
        SELECT username, email, firstname, lastname
        FROM user_db
        WHERE id = ?
    """,
    (
        session["user"]["id"],
    )).fetchone()

    return render_template("Settings.html", error=error, success=success, user=user)

@app.route('/accountbusiness')
def account_business():
    return render_template("accountbusiness.html")

@app.route('/Logoutbusiness', methods=["GET", "POST"])
def logout_business():
    return render_template("Logout_business.html")

@app.route('/settingsbusiness', methods=["GET", "POST"])
def settings_business():
    

    if "user" not in session:
        return redirect("/loginbusiness")

    conn = get_db()

    error = None
    success = None


    if request.method == "POST":
        
        username = request.form["username"]
        firstname = request.form["firstname"]
        lastname = request.form["lastname"]
        email = request.form["email"]


        # Check email
        email_exists = conn.execute("""
            SELECT email_bus
            FROM bus_db
            WHERE email_bus = ?
            AND id_bus != ?
        """, (
            email,
            session["user"]["id_bus"]
        )).fetchone()


        if email_exists:

            error = "Email already exists"


        else:

            # Check username
            username_exists = conn.execute("""
                SELECT username_bus
                FROM bus_db
                WHERE username_bus = ?
                AND id_bus != ?
            """, (
                username,
                session["user"]["id_bus"]
            )).fetchone()


            if username_exists:

                error = "Username already exists"



            else:

                conn.execute("""
                    UPDATE bus_db
                    SET username_bus = ?,
                        firstname_bus = ?,
                        lastname_bus = ?,
                        email_bus = ?
                    WHERE id_bus = ?
                """,
                (
                    username,
                    firstname,
                    lastname,
                    email,
                    session["user"]["id_bus"]
                ))

                conn.commit()


                # Update session
                session["user"]["username"] = username
                session["user"]["firstname"] = firstname
                session["user"]["lastname"] = lastname
                session["user"]["email"] = email


                success = "Profile updated successfully"



    # Always load current user data
    user = conn.execute("""
        SELECT username_bus, email_bus, firstname_bus, lastname_bus
        FROM bus_db
        WHERE id_bus = ?
    """,
    (
        session["user"]["id_bus"],
    )).fetchone()

    return render_template("Settingsbusiness.html", error=error, success=success, user=user)

