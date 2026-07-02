from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def hello_world():
    data = {"message": "Luqman API server is running perfectly fine."}

    status_code = 200
    headers = {
        "X-Custom-Header": "MyValue",
        "Content-Type": "application/json"
    }
    return data, status_code, headers


@app.route("/users")
def users():
    data = [
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        {"name": "Usman Zahid"},
        ]

    status_code = 200
    headers = {
        "X-Custom-Header": "MyValue",
        "Content-Type": "application/json"
    }
    return data, status_code, headers
