from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def form_login():
    return render_template("index2.html")

@app.route("/login", methods=["POST"])
def login():
    user = request.form["nama"]
    return render_template("index3.html", name=user)

if __name__ == "__main__":
    app.run(debug=True)