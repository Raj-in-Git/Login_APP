from flask import Flask, render_template, request, redirect, url_for, session
import pyodbc
import re

conn_str = ('DRIVER={ODBC Driver 17 for SQL Server};SERVER=BAND-C-00164\\SQLEXPRESS;DATABASE=login;UID=raj;PWD=#@Raj270598$')

app = Flask(__name__)
app.secret_key = '7305180516'

@app.route('/')
@app.route('/login', methods=['GET', 'POST'])
def login():
    msg = ''
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form:
        username = request.form['username']
        password = request.form['password']
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()
        try:
            cursor.execute('SELECT * FROM accounts WHERE username = ? AND password = ?', (username, password))
            account = cursor.fetchone()
            cursor.close()
            conn.close()
        except pyodbc.Error as ex:
            msg = 'Incorrect username/password!'
            return render_template('login.html', msg=msg)
        if account:
            session['loggedin'] = True
            session['id'] = account[0]
            session['username'] = account[1]
            return render_template('index.html', msg='Logged in successfully!')
        else:
            msg = 'Incorrect username/password!'
    return render_template('login.html', msg=msg)

@app.route('/logout')
def logout():
    session.pop('loggedin', None)
    session.pop('id', None)
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    msg = ''
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form and 'email' in request.form:
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']
        # print(username,password,email)
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM accounts WHERE username = ?', (username,))
        account = cursor.fetchone()
        if account:
            msg = 'Account already exists!'
        elif not re.match(r'[^@]+@[^@]+\.[^@]+', email):
            msg = 'Invalid email address!'
        elif not re.match(r'[A-Za-z0-9]+', username):
            msg = 'Username must contain only letters and numbers!'
        elif not username or not password or not email:
            msg = 'Please fill out the form!'
        else:
            try:
                cursor.execute('INSERT INTO accounts (username, password, email) VALUES (?,?,?);', (username, password, email))
                conn.commit()
                cursor.close()
                conn.close()
                msg = 'You have successfully registered!'
            except pyodbc.Error as ex:
                return render_template('register.html', msg="Re-Register Again")

    return render_template('register.html', msg=msg)

if __name__ == '__main__':
    app.run(debug=True)