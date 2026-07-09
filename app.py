from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Server is running!"

@app.route("/collector")
def collector():
    print("Received request")
    print(request.args)
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
