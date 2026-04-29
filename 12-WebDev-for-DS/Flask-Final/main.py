from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def gret():
    # some ML Model
    data = {"Output": 45, "Accuracy": 98.45}
    return jsonify(data), 200
# jsonify(dict), status_code

app.run(debug=True)