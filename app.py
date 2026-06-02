from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return "Головна працює"

@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
        name = request.form.get("user_name")
        message = request.form.get("user_message")

        return render_template(
            "success.html",
            name=name,
            message=message
        )

    return render_template("feedback.html")

if __name__ == "__main__":
    app.run(debug=True)