from flask import Flask, render_template, request, redirect,session, flash
from functools import wraps
from werkzeug.security import generate_password_hash,check_password_hash
from analytics import get_analytics_data
from reports import get_report_data
from databases import (
    create_user,
    get_user_by_username,
    get_dashboard_stats,
    get_all_persons,
    add_person,
    get_person_by_id,
    update_person,
    delete_person,
    get_all_households,
    get_all_persons_for_dropdown,
    insert_household,
    get_all_births,
    get_person_name,
    add_birth,
    get_birth_by_id,
    update_birth,
    delete_birth,
    get_all_deaths,
    add_death,
    get_connection,
    get_death_by_id,
    update_death,
    delete_death,
    get_all_migrations,
    add_migration,
    get_migration_by_id,
    update_migration,
    delete_migration,
    get_all_education,
    add_education,
    get_education_by_id,
    update_education,
    delete_education,
    get_all_employment,
    add_employment,
    delete_employment,
    get_all_health,
    add_health,
    get_health_by_id,
    update_health,
    delete_health,
    get_all_land,
    add_land,
    get_land_by_id,
    update_land,
    delete_land,
    get_all_vehicles,
    add_vehicle,
    get_vehicle_by_id,
    update_vehicle,
    delete_vehicle,
    update_user_password,
)

app = Flask(__name__)
app.secret_key = "your_secret_key"

def login_required(f):

    @wraps(f)
    def decorated_function(*args, **kwargs):

        if "user_id" not in session:
            return redirect("/")

        return f(*args, **kwargs)

    return decorated_function

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = get_user_by_username(username)

        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["username"] = user["username"]

            flash(f"Welcome, {username}!", "success")

            return redirect("/dashboard")

        flash("Invalid username or password.", "error")
        return render_template("login.html")

    return render_template("login.html")




@app.route("/dashboard")
@login_required
def dashboard():
    print("Dashboard route accessed")
    stats = get_dashboard_stats()
    print(stats)

    return render_template("dashboard.html", stats=stats)


@app.route("/citizens")
@login_required
def citizens():
    persons = get_all_persons()
    return render_template("citizens.html", persons=persons)


@app.route("/citizens/add", methods=["GET", "POST"])
@login_required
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
        religion = request.form["religion"]
        caste = request.form["caste"]
        marital_status = request.form["marital_status"]
        disability = request.form["disability"]
        education = request.form["education"]
        occupation = request.form["occupation"]
        annual_income = request.form["annual_income"]

        add_person(
            person_id,
            full_name,
            dob,
            gender,
            age,
            mobile,
            aadhaar,
            email,
            religion,
            caste,
            marital_status,
            disability,
            education,
            occupation,
            annual_income
        )
        flash("Citizen added successfully!", "success")
        return redirect("/citizens")

    return render_template("add_citizen.html")


@app.route("/citizens/edit/<person_id>", methods=["GET", "POST"])
@login_required
def edit_citizen(person_id):
    if request.method == "POST":
        print("Update request received for person ID:", person_id)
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


@app.route("/citizens/delete/<person_id>")
@login_required
def delete_citizen(person_id):
    print("Deleting person with ID:", person_id)
    delete_person(person_id)
    return redirect("/citizens")


@app.route("/households")
@login_required
def households():
    households = get_all_households()
    return render_template("households.html", households=households)


@app.route("/households/add", methods=["GET", "POST"])
@login_required
def add_household_page():

    persons = get_all_persons_for_dropdown()

    if request.method == "POST":
        household_id = request.form["household_id"]
        head_of_household_id = request.form["head_of_household_id"]
        num_members = request.form["num_members"]
        room_count = request.form["room_count"]
        address = request.form["address"]
        district = request.form["district"]
        state = request.form["state"]

        insert_household(
            household_id,
            head_of_household_id,
            num_members,
            room_count,
            address,
            district,
            state,
        )

        return redirect("/households")

    return render_template("add_household.html", persons=persons)

@app.route("/births")
@login_required
def births():
    births = get_all_births()
    return render_template("births.html", births=births)


@app.route("/births/add", methods=["GET", "POST"])
@login_required
def add_birth_page():

    persons = get_all_persons_for_dropdown()

    if request.method == "POST":
        father_id = request.form["father_id"]
        mother_id = request.form["mother_id"]
        child_id = request.form["child_id"]

        date_of_birth = request.form["date_of_birth"]
        gender = request.form["gender"]
        place_of_birth = request.form["place_of_birth"]
        disability = request.form["disability"]

        child_name = get_person_name(child_id)

        add_birth(
            father_id,
            mother_id,
            child_id,
            child_name,
            date_of_birth,
            gender,
            place_of_birth,
            disability,
        )

        return redirect("/births")

    return render_template(
        "add_birth.html",
        persons=persons,
    )


@app.route("/births/edit/<int:id>", methods=["GET", "POST"])
@login_required
def edit_birth_page(id):

    birth = get_birth_by_id(id)
    persons = get_all_persons_for_dropdown()

    if request.method == "POST":
        father_id = request.form["father_id"]
        mother_id = request.form["mother_id"]
        child_id = request.form["child_id"]

        child_name = get_person_name(child_id)

        date_of_birth = request.form["date_of_birth"]
        gender = request.form["gender"]
        place_of_birth = request.form["place_of_birth"]
        disability = request.form["disability"]

        update_birth(
            id,
            father_id,
            mother_id,
            child_id,
            child_name,
            date_of_birth,
            gender,
            place_of_birth,
            disability,
        )

        return redirect("/births")

    return render_template(
        "edit_birth.html",
        birth=birth,
        persons=persons,
    )

@app.route("/births/delete/<int:birth_id>")
@login_required
def delete_birth_page(birth_id):
    delete_birth(birth_id)
    return redirect("/births")

@app.route("/deaths")
@login_required
def deaths():
    deaths = get_all_deaths()
    return render_template("deaths.html", deaths=deaths)

@app.route("/deaths/add", methods=["GET", "POST"])
@login_required
def add_death_page():
    if request.method == "POST":
        person_id = request.form["person_id"]
        date_of_death = request.form["date_of_death"]
        cause_of_death = request.form["cause_of_death"]
        age_of_death = request.form["age_of_death"]
        gender = request.form["gender"]

        add_death(
            person_id,
            date_of_death,
            cause_of_death,
            age_of_death,
            gender,
        )

        return redirect("/deaths")

    persons = get_all_persons_for_dropdown()
    return render_template("add_death.html", persons=persons)



@app.route("/deaths/edit/<int:death_id>", methods=["GET", "POST"])
@login_required
def edit_death_page(death_id):

    if request.method == "POST":
        person_id = request.form["person_id"]
        date_of_death = request.form["date_of_death"]
        cause_of_death = request.form["cause_of_death"]
        age_of_death = request.form["age_of_death"]
        gender = request.form["gender"]

        update_death(
            death_id,
            person_id,
            date_of_death,
            cause_of_death,
            age_of_death,
            gender,
        )

        return redirect("/deaths")
    
    death = get_death_by_id(death_id)
    persons = get_all_persons_for_dropdown()
    return render_template(
        "edit_death.html",
        death=death,
        persons=persons,
    )

@app.route("/deaths/delete/<int:death_id>")
@login_required
def delete_death_page(death_id):
    delete_death(death_id)
    return redirect("/deaths")

@app.route("/migration")
@login_required
def migration():
    migrations = get_all_migrations()
    return render_template("migration.html", migrations=migrations)

@app.route("/migration/add", methods=["GET", "POST"])
@login_required
def add_migration_page():

    if request.method == "POST":
        person_id = request.form["person_id"]
        previous_location = request.form["previous_location"]
        new_location = request.form["new_location"]
        status = request.form["status"]
        from_state = request.form["from_state"]
        to_state = request.form["to_state"]
        reason_for_migration = request.form["reason_for_migration"]

        add_migration(
            person_id,
            previous_location,
            new_location,
            status,
            from_state,
            to_state,
            reason_for_migration,
        )

        return redirect("/migration")

    persons = get_all_persons_for_dropdown()

    return render_template(
        "add_migration.html",
        persons=persons,
    )

@app.route("/migration/edit/<int:migration_id>", methods=["GET", "POST"])
@login_required
def edit_migration_page(migration_id):

    if request.method == "POST":
        person_id = request.form["person_id"]
        previous_location = request.form["previous_location"]
        new_location = request.form["new_location"]
        status = request.form["status"]
        from_state = request.form["from_state"]
        to_state = request.form["to_state"]
        reason_for_migration = request.form["reason_for_migration"]

        update_migration(
            migration_id,
            person_id,
            previous_location,
            new_location,
            status,
            from_state,
            to_state,
            reason_for_migration,
        )

        return redirect("/migration")

    migration = get_migration_by_id(migration_id)
    persons = get_all_persons_for_dropdown()

    return render_template(
        "edit_migration.html",
        migration=migration,
        persons=persons,
    )

@app.route("/migration/delete/<int:migration_id>")
@login_required
def delete_migration_page(migration_id):

    delete_migration(migration_id)

    return redirect("/migration")

@app.route("/education")
@login_required
def education():
    education = get_all_education()

    return render_template(
        "education.html",
        education=education,
    )

@app.route("/education/add", methods=["GET", "POST"])
@login_required
def add_education_page():

    if request.method == "POST":
        person_id = request.form["person_id"]
        degree = request.form["degree"]
        institution = request.form["institution"]
        subject = request.form["subject"]
        completion_date = request.form["completion_date"]
        languages_accquired = request.form["languages_accquired"]

        add_education(
            person_id,
            degree,
            institution,
            subject,
            completion_date,
            languages_accquired,
        )

        return redirect("/education")

    persons = get_all_persons_for_dropdown()

    return render_template(
        "add_education.html",
        persons=persons,
    )

@app.route("/education/edit/<int:education_id>", methods=["GET", "POST"])
@login_required
def edit_education_page(education_id):

    if request.method == "POST":
        person_id = request.form["person_id"]
        degree = request.form["degree"]
        institution = request.form["institution"]
        subject = request.form["subject"]
        completion_date = request.form["completion_date"]
        languages_accquired = request.form["languages_accquired"]

        update_education(
            education_id,
            person_id,
            degree,
            institution,
            subject,
            completion_date,
            languages_accquired,
        )

        return redirect("/education")

    education = get_education_by_id(education_id)
    persons = get_all_persons_for_dropdown()

    return render_template(
        "edit_education.html",
        education=education,
        persons=persons,
    )

@app.route("/education/delete/<int:education_id>")
@login_required
def delete_education_page(education_id):

    delete_education(education_id)

    return redirect("/education")

@app.route("/employment")
@login_required
def employment():

    employment = get_all_employment()

    return render_template(
        "employment.html",
        employment=employment,
    )


@app.route("/employment/add", methods=["GET", "POST"])
@login_required
def add_employment_page():

    if request.method == "POST":
        person_id = request.form["person_id"]
        employment_status = request.form["employment_status"]
        occupation = request.form["occupation"]
        industry = request.form["industry"]
        annual_income = request.form["annual_income"]
        employment_type = request.form["employment_type"]
        work_location = request.form["work_location"]
        work_hours = request.form["work_hours"]
        sector = request.form["sector"]

        print(repr(sector))
        print(repr(employment_type) )

        add_employment(
            person_id,
            employment_status,
            occupation,
            industry,
            annual_income,
            employment_type,
            work_location,
            work_hours,
            sector,
        )

        return redirect("/employment")

    persons = get_all_persons_for_dropdown()

    return render_template(
        "add_employment.html",
        persons=persons,
    )

@app.route("/employment/delete/<int:employment_id>")
@login_required
def delete_employment_page(employment_id):

    delete_employment(employment_id)

    return redirect("/employment")

@app.route("/health")
def health():

    health = get_all_health()

    return render_template(
        "health.html",
        health=health,
    )

@app.route("/health/add", methods=["GET", "POST"])
@login_required
def add_health_page():

    if request.method == "POST":
        health_id = request.form["health_id"]
        person_id = request.form["person_id"]
        blood_group = request.form["blood_group"]
        chronic_diseases = request.form["chronic_diseases"]
        disabilities = request.form["disabilities"]
        vaccination_status = request.form["vaccination_status"]
        hospital = request.form["hospital"]
        insurance_type = request.form["insurance_type"]

        add_health(
            health_id,
            person_id,
            blood_group,
            chronic_diseases,
            disabilities,
            vaccination_status,
            hospital,
            insurance_type,
        )

        return redirect("/health")

    persons = get_all_persons_for_dropdown()

    return render_template(
        "add_health.html",
        persons=persons,
    )

@app.route("/health/delete/<int:health_id>")
@login_required
def delete_health_page(health_id):

    delete_health(health_id)

    return redirect("/health")

@app.route("/health/edit/<int:health_id>", methods=["GET", "POST"])
@login_required
def edit_health_page(health_id):

    if request.method == "POST":
        health_id_value = request.form["health_id"]
        person_id = request.form["person_id"]
        blood_group = request.form["blood_group"]
        chronic_diseases = request.form["chronic_diseases"]
        disabilities = request.form["disabilities"]
        vaccination_status = request.form["vaccination_status"]
        hospital = request.form["hospital"]
        insurance_type = request.form["insurance_type"]

        update_health(
            health_id,
            health_id_value,
            person_id,
            blood_group,
            chronic_diseases,
            disabilities,
            vaccination_status,
            hospital,
            insurance_type,
        )

        return redirect("/health")

    health = get_health_by_id(health_id)
    persons = get_all_persons_for_dropdown()

    return render_template(
        "edit_health.html",
        health=health,
        persons=persons,
    )

@app.route("/land")
@login_required
def land():

    land= get_all_land()

    return render_template(
        "land.html",
        land=land,
    )

@app.route("/land/add", methods=["GET", "POST"])
@login_required
def add_land_page():

    if request.method == "POST":
        person_id = request.form["person_id"]
        area_type = request.form["area_type"]
        land_size = request.form["land_size"]
        land_ownership = request.form["land_ownership"]
        land_use = request.form["land_use"]

        add_land(person_id, area_type, land_size, land_ownership, land_use)

        return redirect("/land")

    persons = get_all_persons_for_dropdown()

    return render_template("add_land.html", persons=persons)

@app.route("/land/edit/<int:land_id>", methods=["GET", "POST"])
@login_required
def edit_land_page(land_id):

    if request.method == "POST":
        person_id = request.form["person_id"]
        area_type = request.form["area_type"]
        land_size = request.form["land_size"]
        land_ownership = request.form["land_ownership"]
        land_use = request.form["land_use"]

        update_land(land_id, person_id, area_type, land_size, land_ownership, land_use)

        return redirect("/land")

    land = get_land_by_id(land_id)
    persons = get_all_persons_for_dropdown()

    return render_template("edit_land.html", land=land, persons=persons)

@app.route("/land/delete/<int:land_id>")
@login_required
def delete_land_page(land_id):

    delete_land(land_id)

    return redirect("/land")

@app.route("/vehicles/add", methods=["GET", "POST"])
@login_required
def add_vehicle_page():

    if request.method == "POST":
        person_id = request.form["person_id"]
        vehicle_type = request.form["vehicle_type"]
        age_of_vehicle = request.form["age_of_vehicle"]
        vehicle_make = request.form["vehicle_make"]
        vehicle_year = request.form["vehicle_year"]
        insurance_status = request.form["insurance_status"]

        add_vehicle(
            person_id,
            vehicle_type,
            age_of_vehicle,
            vehicle_make,
            vehicle_year,
            insurance_status,
        )

        return redirect("/vehicles")

    persons = get_all_persons_for_dropdown()

    return render_template("add_vehicle.html", persons=persons)

@app.route("/vehicles")
@login_required
def vehicles():
    vehicles = get_all_vehicles()

    return render_template("vehicles.html", vehicles=vehicles)


@app.route("/vehicles/edit/<int:vehicle_id>", methods=["GET", "POST"])
@login_required
def edit_vehicle_page(vehicle_id):

    if request.method == "POST":
        person_id = request.form["person_id"]
        vehicle_type = request.form["vehicle_type"]
        age_of_vehicle = request.form["age_of_vehicle"]
        vehicle_make = request.form["vehicle_make"]
        vehicle_year = request.form["vehicle_year"]
        insurance_status = request.form["insurance_status"]

        update_vehicle(
            vehicle_id,
            person_id,
            vehicle_type,
            age_of_vehicle,
            vehicle_make,
            vehicle_year,
            insurance_status,
        )

        return redirect("/vehicles")

    vehicle = get_vehicle_by_id(vehicle_id)
    persons = get_all_persons_for_dropdown()

    return render_template("edit_vehicle.html", vehicle=vehicle, persons=persons)

@app.route("/vehicles/delete/<int:vehicle_id>")
@login_required
def delete_vehicle_page(vehicle_id):

    delete_vehicle(vehicle_id)

    return redirect("/vehicles")

@app.route("/analytics")
@login_required
def analytics_page():

    analytics_data = get_analytics_data()

    return render_template("analytics.html", analytics_data=analytics_data)

@app.route("/reports")
@login_required
def reports_page():

    report_type = request.args.get("type", "citizens")

    report_data = get_report_data(report_type)

    return render_template(
        "reports.html", report_data=report_data, report_type=report_type
    )

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            return render_template("register.html", error="Passwords do not match")

        existing_user = get_user_by_username(username)

        if existing_user:
            return render_template("register.html", error="Username already exists")

        password_hash = generate_password_hash(password)

        create_user(username, email, password_hash)

        flash("Registration successful! Please log in.", "success")
        return redirect("/")

    return render_template("register.html")

@app.route("/logout")

def logout():

    session.clear()

    return redirect("/")

@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():

    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            return render_template(
                "forgot_password.html", error="Passwords do not match"
            )

        password_hash = generate_password_hash(password)

        rows = update_user_password(username, email, password_hash)

        if rows == 0:
            return render_template(
                "forgot_password.html", error="Invalid username or email"
            )

        return redirect("/")

    return render_template("forgot_password.html")


if __name__ == "__main__":
    app.run(debug=True)   