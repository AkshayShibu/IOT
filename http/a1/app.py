from flask import Flask, render_template
import requests

app = Flask(__name__)

url = "https://pyvdkdalwwxqgfqeeccy.supabase.co/rest/v1/temp_recorder"
key = "sb_publishable_vwxOlIxzNWwrlbTMRGWpCw_GRwXeaiJ"

headers = {
    "apikey": key,
    "Authorization": "Bearer " + key
}

@app.route("/")
def home():
    response = requests.get(url + "?select=*", headers=headers)

    print(response.status_code)
    print(response.text)

    data = response.json()

    return render_template("index.html", data=data)

app.run(debug=True)