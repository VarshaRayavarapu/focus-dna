from flask import Flask, render_template, request, redirect, url_for
from focus_dna import score_answers
from database import save_result, log_distraction, get_dashboard_data

app = Flask(__name__)

# -------------------------
# HOME
# -------------------------
@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")

# -------------------------
# RESULT
# -------------------------
@app.route("/result", methods=["POST"])
def result_page():
    answers = request.form.to_dict()
    result = score_answers(answers)  # returns a Result object

    # ✅ use attributes (dot notation)
    save_result(
        dna=result.dna,
        scores=result.scores
    )

    return render_template("result.html", result=result)

# -------------------------
# LOG DISTRACTION
# -------------------------
@app.route("/log_distraction", methods=["POST"])
def log_distraction_page():
    dna = request.form.get("dna")
    distraction = request.form.get("distraction")

    if dna and distraction:
        log_distraction(dna, distraction)

    return redirect(url_for("dashboard"))

# -------------------------
# DASHBOARD
# -------------------------
@app.route("/dashboard")
def dashboard():
    top_overall, by_dna, recent = get_dashboard_data()
    return render_template(
        "dashboard.html",
        top_overall=top_overall,
        by_dna=by_dna,
        recent=recent
    )

# -------------------------
# RUN
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)