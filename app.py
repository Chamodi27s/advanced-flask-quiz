from flask import Flask, render_template, request, redirect, url_for, session
import json, random, os

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Load questions once
with open("questions.json", "r", encoding="utf-8") as f:
    all_questions = json.load(f)

HIGH_SCORE_FILE = "highscore.txt"

def load_high_score():
    if os.path.exists(HIGH_SCORE_FILE):
        with open(HIGH_SCORE_FILE, "r") as f:
            try:
                return int(f.read())
            except:
                return 0
    return 0

def save_high_score(score):
    with open(HIGH_SCORE_FILE, "w") as f:
        f.write(str(score))

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        num_questions = int(request.form["num_questions"])
        num_questions = min(num_questions, len(all_questions))
        session["questions"] = random.sample(all_questions, num_questions)
        session["q_index"] = 0
        session["score"] = 0
        return redirect(url_for("quiz"))
    return render_template("index.html", question=None)

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    q_index = session.get("q_index", 0)
    questions = session.get("questions", [])

    if q_index >= len(questions):
        score = session.get("score", 0)
        high_score = load_high_score()
        message = ""
        if score > high_score:
            save_high_score(score)
            high_score = score
            message = "🎉 Congratulations! You are the Winner! 🎉"
        else:
            message = "😞 Better luck next time! You didn’t beat the high score."
        return render_template("result.html", score=score, high_score=high_score, message=message)

    question = questions[q_index]
    options = question["options"].copy()
    random.shuffle(options)

    if request.method == "POST":
        answer = request.form.get("answer")
        if answer == question["answer"]:
            session["score"] += 1
        session["q_index"] += 1
        return redirect(url_for("quiz"))

    progress = int((q_index / len(questions)) * 100)
    return render_template(
        "index.html",
        question=question["question"],
        options=options,
        progress=progress,
        correct_answer=question["answer"]
    )

if __name__ == "__main__":
    app.run(debug=True)
