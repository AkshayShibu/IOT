from flask import Flask,render_template
import json,requests

app=Flask(__name__)
url="https://temp-humid-ee660-default-rtdb.firebaseio.com/temperature.json"

@app.route("/")
def home():
    data=requests.get(url).json()
    return render_template("index.html",data=data)

app.run(debug=True)
