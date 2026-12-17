from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    result = None

    if request.method == "POST":
        question = request.form.get("question", "")

        result = {
            "answer": "You asked: " + question,
            "mode": "reply",
            "source": ""
        }

    return render_template(
        "index.html",
        question=question,
        result=result
    )


@app.route("/about")
def about():
    return "<h1>About</h1><p>This is a simple FAQ helper for college students.</p><p>builts by Josphine.</p>"


@app.route("/welcome")
def welcome():
    return "<h1>Welcome</h1><p>Welcome to the College FAQ Helper!</p>"


if __name__ == "__main__":
    app.run(debug=True)