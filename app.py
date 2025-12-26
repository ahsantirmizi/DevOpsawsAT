from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! Your Python Web App is running successfully."

@app.route("/health")
def health():
    return {"status": "OK"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8083)
