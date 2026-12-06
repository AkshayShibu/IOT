from flask import Flask,render_template
import requests

app=Flask(__name__)

url="https://edwrexucndcbatkvvvwe.supabase.co/rest/v1/temp recorder"
key="sb_publishable_VjB12zHFK2ATNz00CQp1Gw_xZIhOvT9"

@app.route("/")
def home():
    data=requests.get(url,headers={"apikey":key}).json()
    return render_template("index.html",data=data)

app.run()