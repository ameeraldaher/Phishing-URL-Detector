from flask import Flask, render_template, request
from analyzer import analyze

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    url = ""
    score = None
    reasons = []
    level = ""

    if request.method == "POST":
        url = request.form["url"]
        score, reasons = analyze(url)

        if score <= 30:
            level = "Low Risk"
        elif score <= 60:
            level = "Medium Risk"
        else:
            level = "High Risk"

    return render_template(
        "index.html",
        url=url,
        score=score,
        reasons=reasons,
        level=level
    )

if __name__ == "__main__":
    app.run(debug=True)