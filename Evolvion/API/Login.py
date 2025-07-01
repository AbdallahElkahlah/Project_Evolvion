from flask import Flask, render_template, request, redirect, abort, url_for

app = Flask(__name__, template_folder='../templates')

@app.route('/')
def home():
    return render_template('Index.html')

@app.route('/login')
def login():
    return render_template('Login_page.html')

@app.route('/loginbusiness')
def loginbusiness():
    return render_template('Login_business.html')

@app.route('/signup')
def signup():
    return render_template('Sign_up.html')

@app.route('/signupbusiness')
def signbusiness():
    return render_template('Sign_up_business.html')

if __name__ == '__main__':
    app.run(debug=True)