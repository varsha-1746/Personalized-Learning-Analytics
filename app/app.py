import os
from flask import Flask, render_template, request

from app.database import load_student_data
from app.model import predict_learning_path

app = Flask(__name__, template_folder="templates", static_folder="static")


@app.route("/")
def index():
    students = load_student_data()
    return render_template("index.html", students=students)


@app.route("/predict", methods=["POST"])
def predict():
    student_id = request.form.get("student_id", "").strip()
    students = load_student_data()
    student = next((item for item in students if str(item["student_id"]) == student_id), None)

    if not student:
        return render_template(
            "index.html",
            students=students,
            error="Student ID not found. Please try another ID.",
        )

    recommendation = predict_learning_path(student)
    return render_template(
        "index.html",
        students=students,
        student=student,
        recommendation=recommendation,
    )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
