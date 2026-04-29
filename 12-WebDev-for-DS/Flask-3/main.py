from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def greet():
    name = request.args.get("name", default="Unnamed")
    lang = request.args.get("lang", default="Unknown")
    print(name, lang)
    return render_template("index.html", name=name, lang=lang)

app.run(debug=True)