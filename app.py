from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Python Flask - CI/CD GitHub Actions</h1>
    <h2>Deploy to Render</h2>
    <p>Version 1.0</p>
    """

if __name__ == "__main__":
    app.run()