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



    return render_template(
        "Settings.html",
        user=user,
        error=error,
        success=success
    )