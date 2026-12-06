from flask import Flask,render_template
import requests

app=Flask(__name__)
url="https://temperature-mp-default-rtdb.asia-southeast1.firebasedatabase.app/temperature.json"

@app.route("/")
def home():
    data=requests.get(url).json()
    return render_template("index.html",data=data)

app.run()
