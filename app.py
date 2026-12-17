from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Python Flask - CI/CD GitHub Actions</h1>
    <h2>Deploy to Render</h2>
    <p>Version 2.0</p>
    <p>This is a simple Flask application deployed using CI/CD GitHub Actions.</p>
    """

if __name__ == "__main__":
    app.run()