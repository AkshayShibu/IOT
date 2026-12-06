from flask import Flask,render_template
import requests

url="https://temp-9c699-default-rtdb.europe-west1.firebasedatabase.app/temperature.json"
app=Flask(__name__)
@app.route("/")
def home():
    data=requests.get(url).json()
    return render_template("index.html",data=data)
app.run()