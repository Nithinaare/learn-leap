from flask import Flask, send_from_directory
from pathlib import Path

app = Flask(__name__)

@app.route("/")
def home():
    return send_from_directory(Path(__file__).parent, "index.html")
