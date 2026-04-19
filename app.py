from flask import Flask, request, redirect

app = Flask(__name__)

@app.route('/')
def home():
    return open("index.html").read()

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')

    with open("users.txt", "a") as f:
        f.write(f"{email},{password}\n")

    return redirect('/success')

@app.route('/success')
def success():
    return "<h2>Login Successful</h2>"

app.run(debug=True)