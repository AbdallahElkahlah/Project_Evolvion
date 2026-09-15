from flask import Flask, render_template, request, redirect, abort, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import random
import os
from app import app
from database import get_db

@app.route('/')
def home():
    return render_template('Index.html')

@app.route('/login')
def login():
    return render_template('Login_page.html')

@app.route('/login_attempt_reg', methods=["GET", "POST"])
def login_attempt_reg():
    error = None
    if request.method == "POST":
        reg_username = request.form.get("username")
        reg_password = request.form.get("password")
        
        if not reg_username:
            error = "Missing Username, Please Input Your Username"
            return render_template("Login_page.html", error = error)
        elif not reg_password:
            error = "Missing Password, Please Input Your Password"
            return render_template("Login_page.html", error = error)
        else:

            BASE_DIR = os.path.dirname(os.path.abspath(__file__))

            DB_PATH = os.path.abspath(
                os.path.join(BASE_DIR, "..", "var", "Evolvion.sqlite3")
            )

            conn = get_db()
            cursor = conn.cursor()
            
            BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 
            schema_path = os.path.abspath( os.path.join(BASE_DIR, "..", "..", "SQL", "schema.sql") ) 
            
            user = conn.execute(
                "SELECT * FROM user_db WHERE username = ?",
                (reg_username,)
            ).fetchone()

            conn.close()
            
            if user:
                stored_password = user["password"]

                if check_password_hash(stored_password, reg_password):
                    session['user'] = {
                        "id": user["id"],
                        "username": user["username"],
                        "firstname": user["firstname"],
                        "lastname": user["lastname"],
                        "email": user["email"]
                    }

                    print(dict(session))  

                    return render_template("account.html", error=error)
                else:
                    error = "Invalid password"
            else:
                error = "Invalid username"
            
        
    return render_template("Login_page.html", error = error)

@app.route('/signup')
def signup():
    return render_template('Sign_up.html')

@app.route('/signup_attempt_reg', methods=["GET", "POST"])
def signup_attempt_reg():
    error = None

    if request.method == "POST":
        signup_first = request.form.get("firstname")
        signup_last = request.form.get("lastname")
        signup_email = request.form.get("email")
        signup_username = request.form.get("username")
        signup_password = request.form.get("password")

        if not signup_first:
            error = "Missing first name, Please Input Your first name"
        elif not signup_last:
            error = "Missing last name, Please Input Your last name"
        elif not signup_email:
            error = "Missing Email, Please Input Your Email"
        elif not signup_username:
            error = "Missing Username, Please Input Your Username"
        elif not signup_password:
            error = "Missing Password, Please Input Your Password"
        else:
            hashed_password = generate_password_hash(signup_password)

            user_id = random.randint(10**10, 10**11 - 1)

            BASE_DIR = os.path.dirname(os.path.abspath(__file__))

            DB_PATH = os.path.abspath(
                os.path.join(BASE_DIR, "..", "var", "Evolvion.sqlite3")
            )

            conn = get_db()
            cursor = conn.cursor()
            
            BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 
            schema_path = os.path.abspath( os.path.join(BASE_DIR, "..", "..", "SQL", "schema.sql"))
            
            cursor.execute("""
                SELECT * FROM user_db
                WHERE username = ? OR email = ?
            """, (signup_username, signup_email))

            existing_user = cursor.fetchone()

            if existing_user:
                error = "Username or email already exists"
                return render_template("Sign_up.html", error=error) 

            try:
                cursor.execute("""
                    INSERT INTO user_db (id, username, password, email, firstname, lastname)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    user_id,
                    signup_username,
                    hashed_password,
                    signup_email,
                    signup_first,
                    signup_last
                ))

                conn.commit()
                session['user'] = {
                    "id": user_id,
                    "username": signup_username,
                    "email": signup_email,
                    "firstname": signup_first,
                    "lastname": signup_last
                }

            except Exception as e:
                return f"Error: {e}"

            finally:
                conn.close()

    return render_template("account.html", error=error)
    
@app.route('/loginbusiness')
def loginbusiness():
    return render_template('Login_business.html')

@app.route('/login_attempt_business', methods=["GET", "POST"])
def login_attempt_business():
    error = None
    if request.method == "POST":
        bus_username = request.form.get("username")
        bus_password = request.form.get("password")
        
        if not bus_username:
            error = "Missing Username, Please Input Your Username"
            return render_template("Login_business.html", error = error)
        elif not bus_password:
            error = "Missing Password, Please Input Your Password"
            return render_template("Login_business.html", error = error)
        else:
            BASE_DIR = os.path.dirname(os.path.abspath(__file__))

            DB_PATH = os.path.abspath(
                os.path.join(BASE_DIR, "..", "var", "Evolvion.sqlite3")
            )

            conn = get_db()
            cursor = conn.cursor()
            
            BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 
            schema_path = os.path.abspath( os.path.join(BASE_DIR, "..", "..", "SQL", "schema.sql") ) 
            
            user = conn.execute(
                "SELECT * FROM bus_db WHERE username_bus = ?",
                (bus_username,)
            ).fetchone()

            conn.close()
            
            if user:
                stored_password = user["password_bus"]

                if check_password_hash(stored_password, bus_password):
                    session["user"] = user
                    return render_template("accountbusiness.html", error = error)
                else:
                    error = "Invalid password"
            else:
                error = "Invalid username"
        
    return render_template("Login_business.html", error = error)

@app.route('/signupbusiness')
def signbusiness():
    return render_template('Sign_up_business.html')

@app.route('/signup_attempt_bus', methods=["GET", "POST"])
def signup_attempt_bus():
    error = None
    if request.method == "POST":
        signbus_first = request.form.get("firstname")
        signbus_last = request.form.get("lastname")
        signbus_email = request.form.get("email")
        signbus_username = request.form.get("username")
        signbus_password = request.form.get("password")
        
        if not signbus_first:
            error = "Missing first name, Please Input Your first name"
            return render_template("Sign_up_business.html", error = error)  
        elif not signbus_last:
            error = "Missing Username, Please Input Your Username"
            return render_template("Sign_up_business.html", error = error)  
        elif not signbus_email:
            error = "Missing Email, Please Input Your Email"
            return render_template("Sign_up_business.html", error = error)  
        elif not signbus_username:
            error = "Missing Username, Please Input Your Username"
            return render_template("Sign_up_business.html", error = error)  
        elif not signbus_password:
            error = "Missing Password, Please Input Your Password"
            return render_template("Sign_up_business.html", error = error)
        else:
            hashed_password = generate_password_hash(signbus_password)

            user_id = random.randint(10**10, 10**11 - 1)

            BASE_DIR = os.path.dirname(os.path.abspath(__file__))

            DB_PATH = os.path.abspath(
                os.path.join(BASE_DIR, "..", "var", "Evolvion.sqlite3")
            )

            conn = get_db()
            cursor = conn.cursor()
            
            BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 
            schema_path = os.path.abspath( os.path.join(BASE_DIR, "..", "..", "SQL", "schema.sql") ) 
            
            cursor.execute("""
                SELECT * FROM bus_db
                WHERE username_bus = ? OR email_bus = ?
            """, (signbus_username, signbus_email))

            existing_user_bus = cursor.fetchone()

            if existing_user_bus:
                error = "Username or email already exists"
                return render_template("Sign_up_business.html", error = error) 
            

            try:
                cursor.execute("""
                    INSERT INTO bus_db (id_bus, username_bus, password_bus, email_bus, firstname_bus, lastname_bus)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    user_id,
                    signbus_username,
                    hashed_password,
                    signbus_email,
                    signbus_first,
                    signbus_last
                ))
                
                session["user"] = [user_id, signbus_username, hashed_password, signbus_email, signbus_first, signbus_last]

                conn.commit()

            except Exception as e:
                return f"Error: {e}"

            finally:
                conn.close()

    return render_template("accountbusiness.html", error=error)
