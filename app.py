from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, Codex!"

@app.route("/about")
def about():
    return "This is the About page."

if __name__ == "__main__":
    app.run(debug=True, port=5001)