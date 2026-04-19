from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/square", methods=["GET", "POST"])
def square():
    if request.method == "POST":
        number = int(request.form["number"])

        result = number ** 2

        return render_template("result7.html", result=result)

    return render_template("index7.html")

if __name__ == "__main__":
    app.run(debug=True)
