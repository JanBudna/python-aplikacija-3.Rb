from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html", spr = "Karkoli")
    #return "<p>Hello, World!</p>"

@app.route("/calclove", methods = {"POST"})
def calclove():
    tmp = dict(request.form)
    ime1 = tmp.get("ime1")
    ime2 = tmp.get("ime2")

    if len(ime1) == 0 or len(ime2) == 0:
        return render_template("index.html", rezultat = f"{ime1} + {ime2} = 0%")
    elif ime1 == "Jan" or ime2 == "Jan":
        return render_template("index.html", rezultat = f"{ime1} + {ime2} = {random.randint(90,100)} %")
    elif ime1 == "Maks" or ime2 == "Maks":
        return render_template("index.html", rezultat = f"{ime1} + {ime2} = {random.randint(0,5)} %")
    else:
        r = f"{ime1} + {ime2} = {random.randint(0,100)} %"
        return render_template("index.html", rezultat = r)
        #return f"{ime1} + {ime2} = {random.randint(0,100)} %"

app.run(debug= True)