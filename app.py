from flask import Flask, render_template, request, redirect
from databases import (
    get_dashboard_stats,
    get_all_persons,
    add_person,
    get_person_by_id,
    update_person,
)

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    print("Dashboard route accessed")
    stats = get_dashboard_stats()
    print(stats)

    return render_template("dashboard.html", stats=stats)


@app.route("/citizens")
def citizens():
    persons = get_all_persons()
    return render_template("citizens.html", persons=persons)


@app.route("/citizens/add", methods=["GET", "POST"])
def add_citizen():
    if request.method == "POST":
        person_id = request.form["person_id"]
        full_name = request.form["full_name"]
        dob = request.form["dob"]
        gender = request.form["gender"]
        age = request.form["age"]
        aadhaar = request.form["aadhaar"]
        mobile = request.form["mobile"]
        email = request.form["email"]

        add_person(
            person_id,
            full_name,
            dob,
            gender,
            age,
            mobile,
            aadhaar,
            email,
        )
        return redirect("/citizens")

    return render_template("add_citizen.html")


@app.route("/citizens/edit/<person_id>", methods=["GET", "POST"])
def edit_citizen(person_id):
    if request.method == "POST":
        full_name = request.form["full_name"]
        dob = request.form["dob"]
        gender = request.form["gender"]
        age = request.form["age"]
        aadhaar = request.form["aadhaar"]
        mobile = request.form["mobile"]
        email = request.form["email"]

        update_person(
            person_id,
            full_name,
            dob,
            gender,
            age,
            aadhaar,
            mobile,
            email,
        )
        return redirect("/citizens")
    person = get_person_by_id(person_id)
    return render_template("edit_citizen.html", person=person)


if __name__ == "__main__":
    app.run(debug=True)
