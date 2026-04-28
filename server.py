from flask import Flask, request
import time

app = Flask(__name__)

@app.route("/")
def home():
    return "Server is running"

@app.route("/login")
def login():
    time.sleep(0.1)  # simulate processing delay
    return "Login page"

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, threaded=True)