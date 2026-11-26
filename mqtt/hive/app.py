from flask import Flask, render_template
import requests

app = Flask(__name__)

url = "YOUR_FIREBASE_URL/temperature.json"

@app.route("/")
def home():
    data = requests.get(url).json()

    if data is None:
        data = {}

    return render_template("index.html", data=data)

app.run(debug=True)