from flask import Flask, render_template, request

app = Flask(__name__)
donations = []

@app.route("/")
def index():
    return render_template("index.html", donations=donations)

@app.route("/donate", methods=["GET", "POST"])
def donate():
    if request.method == "POST":
        name = request.form["name"]
        item = request.form["item"]
        donations.append({"name": name, "item": item})
        return render_template("index.html", donations=donations)
    return render_template("donate.html")

if __name__ == "__main__":
    app.run(debug=True)
