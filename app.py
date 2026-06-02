from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    user = "Студент 1-го курсу Мординський Владислав"
    return render_template("index.html", username=user)

@app.route("/about")
def about():
    tech_list = [
        "Git & GitHub",
        "Python",
        "Virtual Environments (venv)",
        "Flask Framework",
        "Jinja2 Templates"
    ]
    return render_template("about.html", technologies=tech_list)

if __name__ == "__main__":
    app.run(debug=True)