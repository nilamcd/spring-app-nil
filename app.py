from flask import Flask
app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello World! from Nilam !!!!! Welcome to GitOps World !!!!"
