from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to Cloud CI/CD Pipeline!</h1>
    <p>Application: My First Cloud App</p>
    <p>Status: Successfully Deployed</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
