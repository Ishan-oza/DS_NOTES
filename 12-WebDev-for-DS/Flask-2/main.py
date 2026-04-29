from flask import Flask, request, render_template, flash

app = Flask(__name__)

app.secret_key = "2005"

@app.route("/")
def home():
    flash("Thank you")
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("base.htnl")

app.run(debug=True)