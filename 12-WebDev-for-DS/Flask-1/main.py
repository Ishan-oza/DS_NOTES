from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods = ["GET", "POST"])
def index():
    if request.method == "POST":
        print(request.form)
        name = request.form["email"]
        password = request.form["password"]     # We have to keep the name and password same as in the html file.

        user = "Ishan"
        lang = "Python"
        lucky_nos = [24, 36, 72, 12]

        footer = "<p>Here we are injucting HTML via Python</p>"

        print(f"The name is {name} and the password is {password}")
        return render_template("jinja.html", name = user, language = lang, numbers = lucky_nos, foot = footer)   # This line will render user and lang to the jinja.html page, where name and language is written.
    return render_template("index.html")

app.run(debug=True)