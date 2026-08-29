import mysql.connector


def get_connection():
    return mysql.connector.connect(
        host="localhost", user="root", password="2910", database="census"
    )


def createdatabase():
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS census")
    conn.commit()
    conn.close()


def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("USE census")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS persons (
            id INT AUTO_INCREMENT PRIMARY KEY,
            person_id VARCHAR(20) UNIQUE NOT NULL,
            full_name VARCHAR(255) NOT NULL,
            dob VARCHAR(20),
            age INT(10),
            gender enum('Male', 'Female', 'Other'),
            aadhaar VARCHAR(12) UNIQUE NOT NULL,
            mobile VARCHAR(10) NOT NULL,
            email VARCHAR(255),
            religion enum('Hindu', 'Muslim', 'Christian', 'Sikh', 'Buddhist', 'Jain', 'Other'),
            caste enum('General', 'OBC', 'SC', 'ST', 'Other'),
            education enum('None', 'Primary', 'Secondary', 'Higher Secondary', 'Graduate', 'Postgraduate', 'Doctorate'),
            occupation VARCHAR(255),
            annual_income DECIMAL(15,2) DEFAULT 0,
            marital_status enum('Single', 'Married', 'Divorced', 'Widowed'),
            disability VARCHAR(255),
            district VARCHAR(100),
            state VARCHAR(100))""")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS households (
            id INT AUTO_INCREMENT PRIMARY KEY,
            household_id VARCHAR(20) UNIQUE NOT NULL,
            head_of_household_id INT(10) NOT NULL ,
            FOREIGN KEY(head_of_household_id) REFERENCES persons(id),
            num_members INT NOT NULL,
            address VARCHAR(255),
            district VARCHAR(100),
            state VARCHAR(100),
            pincode VARCHAR(10),
            room_count INT(10) NOT NULL,
            electricity enum('Yes', 'No') NOT NULL,
            water_supply enum('Piped', 'Well', 'River', 'Other') NOT NULL,
            house_type enum('Permanent', 'Semi-Permanent', 'Temporary') NOT NULL,
            family_type enum('Nuclear', 'Joint', 'Extended') NOT NULL,
            children INT(10) NOT NULL,
            elderly INT(10) NOT NULL,
            ownership enum('Owned', 'Rented', 'Other') NOT NULL
            )""")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS births (
            id INT AUTO_INCREMENT PRIMARY KEY,
            father_id INT(10) NOT NULL ,
            FOREIGN KEY(father_id) REFERENCES persons(id),
            mother_id INT(10) NOT NULL ,
            FOREIGN KEY(mother_id) REFERENCES persons(id),
            child_id INT(10) NOT NULL ,
            FOREIGN KEY(child_id) REFERENCES persons(id),
            child_name VARCHAR(255) NOT NULL,
            date_of_birth VARCHAR(20) NOT NULL,
            gender enum('Male','Female','Other') NOT NULL,
            place_of_birth VARCHAR(255) NOT NULL,
            disability enum('Yes', 'No') NOT NULL
            )""")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS deaths(
            id INT AUTO_INCREMENT PRIMARY KEY,
            person_id INT(10) NOT NULL ,
            FOREIGN KEY(person_id) REFERENCES persons(id),
            date_of_death VARCHAR(20) NOT NULL,
            cause_of_death VARCHAR(255) NOT NULL,
            age_of_death INT(10) NOT NULL,
            gender enum('Male','female','Other')not null)""")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS migrations(
            id INT AUTO_INCREMENT PRIMARY KEY,
            person_id INT(10) NOT NULL,
            FOREIGN KEY(person_id) REFERENCES persons(id),
            previous_location VARCHAR(255) NOT NULL,
            new_location VARCHAR(255) NOT NULL,
            status enum('In-migration', 'Out-migration') NOT NULL,
            from_state VARCHAR(100) NOT NULL,
            to_state VARCHAR(100) NOT NULL,
            reason_for_migration enum('Employment', 'Education', 'Marriage', 'Other') NOT NULL
            )""")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS EMPLOYMENT(
            id INT AUTO_INCREMENT PRIMARY KEY,
            person_id INT(10) NOT NULL,
            FOREIGN KEY(person_id) REFERENCES persons(id),
            employment_status enum('Employed', 'Unemployed', 'Student', 'Retired') NOT NULL,
            occupation VARCHAR(255),
            industry VARCHAR(255),
            annual_income DECIMAL(15,2) DEFAULT 0,
            employment_type enum('full time','part time','seasonal','self employed','other'),
            work_location VARCHAR(255),
            work_hours DECIMAL(15,2) DEFAULT 0,
            sector enum('Government', 'Private', 'Self-employed', 'Other')
            )""")

    cursor.execute("""
            CREATE TABLE if not exists education(
                id INT AUTO_INCREMENT PRIMARY KEY,
                person_id INT(10) NOT NULL ,
                FOREIGN KEY(person_id) REFERENCES persons(id),
                degree enum('Primary', 'Secondary', 'Higher Secondary', 'Graduate', 'Postgraduate', 'Doctorate', 'None') NOT NULL,
                institution VARCHAR(255) NOT NULL,
                subject  VARCHAR(255) NOT NULL,
                completion_date VARCHAR(20) NOT NULL,
                languages_accquired VARCHAR(255) NOT NULL
                )""")

    cursor.execute("""
            CREATE TABLE if not exists HEALTH(
            id INT AUTO_INCREMENT PRIMARY KEY,
            health_id VARCHAR(20) UNIQUE NOT NULL,
            person_id int(10) NOT NULL ,
            FOREIGN KEY(person_id) REFERENCES persons(id),
            blood_group VARCHAR(10),
            chronic_diseases enum('yes','no'),
            disabilities enum('yes','no'),
            vaccination_status VARCHAR(100),
            hospital VARCHAR(100),
            insurance_type VARCHAR(100))""")

    cursor.execute("""
            CREATE TABLE if not exists LAND(
            id INT AUTO_INCREMENT PRIMARY KEY,
            person_id int(10) NOT NULL ,
            FOREIGN KEY(person_id) REFERENCES persons(id),
            area_type enum('urban','rural','semi urban'),
            land_size DECIMAL(15,2) DEFAULT 0,
            land_ownership enum('owned','leased'),
            land_use enum('agriculture','commercial','residential'))""")

    cursor.execute("""
            CREATE TABLE if not exists vehicles(
            id INT AUTO_INCREMENT PRIMARY KEY,
            person_id int(10) NOT NULL ,
            FOREIGN KEY(person_id) REFERENCES persons(id),
            vehicle_type enum('electric','petrol','diesel','cng','lpg','hybrid','other'),
            age_of_vehicle DECIMAL(15,2) DEFAULT 0,
            vehicle_make VARCHAR(100),
            vehicle_year INT(10),
            insurance_status enum('yes','no')
            )""")
    conn.commit()
    conn.close()


def get_dashboard_stats():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    stats = {}

    tables = ["persons", "households", "births", "deaths"]

    for table in tables:
        cursor.execute(f"SELECT COUNT(*) AS total FROM {table}")
        stats[table] = cursor.fetchone()["total"]

    cursor.close()
    conn.close()

    return stats


def get_all_persons():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM persons")
    persons = cursor.fetchall()

    cursor.close()
    conn.close()

    return persons


def add_person(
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
    annual_income,
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO persons
        (
            person_id,
            full_name,
            dob,
            gender,
            age,
            aadhaar,
            mobile,
            email,
            religion,
            caste,
            marital_status,
            disability,
            education,
            occupation,
            annual_income
        )
        VALUES (
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s,
            %s, %s, %s, %s, %s
        )
    """

    values = (
        person_id,
        full_name,
        dob,
        gender,
        age,
        aadhaar,
        mobile,
        email,
        religion,
        caste,
        marital_status,
        disability,
        education,
        occupation,
        annual_income,
    )

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()

def get_person_by_id(person_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = "SELECT * FROM persons WHERE person_id = %s"
    cursor.execute(query, (person_id,))
    person = cursor.fetchone()
    cursor.close()
    conn.close()
    return person


def update_person(
    person_id,
    full_name,
    dob,
    gender,
    age,
    aadhaar,
    mobile,
    email,
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE persons
        SET full_name = %s, 
        dob = %s, 
        gender = %s, 
        age = %s, 
        aadhaar = %s, 
        mobile = %s, 
        email = %s
    WHERE person_id = %s
    """

    values = (
        full_name,
        dob,
        gender,
        age,
        aadhaar,
        mobile,
        email,
        person_id,
    )
    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()


def delete_person(person_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM persons WHERE person_id = %s", (person_id,))
    row = cursor.fetchone()

    if not row:
        print("Person not found")
        return
    person_db_id = row[0]

    print("Deleting education")
    cursor.execute("DELETE FROM education WHERE person_id = %s", (person_db_id,))

    print("Deleting employment")
    cursor.execute("DELETE FROM employment WHERE person_id = %s", (person_db_id,))

    print("Deleting health")
    cursor.execute("DELETE FROM health WHERE person_id = %s", (person_db_id,))

    print
    cursor.execute("DELETE FROM deaths WHERE person_id = %s", (person_db_id,))

    print("Deleting migrations")
    cursor.execute("DELETE FROM migrations WHERE person_id = %s", (person_db_id,))

    print("Deleting land")
    cursor.execute("DELETE FROM land WHERE person_id = %s", (person_db_id,))

    print("Deleting vehicles")
    cursor.execute("DELETE FROM vehicles WHERE person_id = %s", (person_db_id,))

    print("Deleting births")
    cursor.execute("DELETE FROM births WHERE father_id = %s", (person_db_id,))
    cursor.execute("DELETE FROM births WHERE mother_id = %s", (person_db_id,))
    cursor.execute("DELETE FROM births WHERE child_id = %s", (person_db_id,))

    print("Deleting households")
    cursor.execute(
        "DELETE FROM households WHERE head_of_household_id = %s", (person_db_id,)
    )

    print("Deleting person")
    cursor.execute("DELETE FROM persons WHERE person_id = %s", (person_id,))
    conn.commit()

    print("Rows deleted:", cursor.rowcount)
    cursor.close()
    conn.close()


def get_all_households():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        h.household_id,
        p.person_id,
        p.full_name,
        h.num_members,
        h.address,
        h.district,
        h.state
    FROM households h
    JOIN persons p
        ON h.head_of_household_id = p.id
    """

    cursor.execute(query)
    households = cursor.fetchall()

    cursor.close()
    conn.close()

    return households


def get_all_persons_for_dropdown():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT id, person_id, full_name
    FROM persons
    ORDER BY full_name
    """

    cursor.execute(query)
    persons = cursor.fetchall()

    cursor.close()
    conn.close()

    return persons


def insert_household(
    household_id,
    head_of_household_id,
    num_members,
    room_count,
    address,
    district,
    state,
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO households
    (
        household_id,
        head_of_household_id,
        num_members,
        room_count,
        address,
        district,
        state
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        household_id,
        head_of_household_id,
        num_members,
        room_count,
        address,
        district,
        state,
    )

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()
def get_all_births():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        b.id,
        father.full_name AS father_name,
        mother.full_name AS mother_name,
        child.full_name AS child_name,
        b.date_of_birth,
        b.place_of_birth
    FROM births b

    JOIN persons father
        ON b.father_id = father.id

    JOIN persons mother
        ON b.mother_id = mother.id

    JOIN persons child
        ON b.child_id = child.id
    """

    cursor.execute(query)

    births = cursor.fetchall()

    cursor.close()
    conn.close()

    return births


def get_person_name(person_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT full_name FROM persons WHERE id = %s", (person_id,))

    person = cursor.fetchone()

    cursor.close()
    conn.close()

    return person["full_name"]


def add_birth(
    father_id,
    mother_id,
    child_id,
    child_name,
    date_of_birth,
    gender,
    place_of_birth,
    disability,
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO births
    (
        father_id,
        mother_id,
        child_id,
        child_name,
        date_of_birth,
        gender,
        place_of_birth,
        disability
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        father_id,
        mother_id,
        child_id,
        child_name,
        date_of_birth,
        gender,
        place_of_birth,
        disability,
    )

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()


def get_birth_by_id(id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM births
    WHERE id = %s
    """

    cursor.execute(query, (id,))
    birth = cursor.fetchone()

    cursor.close()
    conn.close()

    return birth


def update_birth(
    id,
    father_id,
    mother_id,
    child_id,
    child_name,
    date_of_birth,
    gender,
    place_of_birth,
    disability,
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE births
    SET
        father_id=%s,
        mother_id=%s,
        child_id=%s,
        child_name=%s,
        date_of_birth=%s,
        gender=%s,
        place_of_birth=%s,
        disability=%s
    WHERE id=%s
    """

    values = (
        father_id,
        mother_id,
        child_id,
        child_name,
        date_of_birth,
        gender,
        place_of_birth,
        disability,
        id,
    )



    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()

def delete_birth(birth_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = "DELETE FROM births WHERE id = %s"

    cursor.execute(query, (birth_id,))
    conn.commit()

    cursor.close()
    conn.close()

def get_all_deaths():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        d.id,
        p.full_name,
        d.date_of_death,
        d.cause_of_death,
        d.age_of_death,
        d.gender
    FROM deaths d
    JOIN persons p
        ON d.person_id = p.id
    """

    cursor.execute(query)
    deaths = cursor.fetchall()

    cursor.close()
    conn.close()

    return deaths

def get_death_by_id(death_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM deaths
    WHERE id = %s
    """

    cursor.execute(query, (death_id,))
    death = cursor.fetchone()

    cursor.close()
    conn.close()

    return death

def add_death(person_id, date_of_death, cause_of_death, age_of_death, gender):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO deaths
    (person_id, date_of_death, cause_of_death, age_of_death, gender)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        person_id,
        date_of_death,
        cause_of_death,
        age_of_death,
        gender,
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

def update_death(
    death_id,
    person_id,
    date_of_death,
    cause_of_death,
    age_of_death,
    gender,
):
    conn = get_connection()
    cursor = conn.cursor()
        
    query = """
    UPDATE deaths
    SET
        person_id=%s,
        date_of_death=%s,
        cause_of_death=%s,
        age_of_death=%s,
        gender=%s
    WHERE id=%s
    """
        
    cursor.execute(
        query,
        (person_id,
        date_of_death,
        cause_of_death,
        age_of_death,
        gender,
        death_id,),
    )
        
    conn.commit()
        
    cursor.close()
    conn.close()

def delete_death(death_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = "DELETE FROM deaths WHERE id = %s"

    cursor.execute(query, (death_id,))
    conn.commit()

    cursor.close()
    conn.close()

def get_all_migrations():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        m.id,
        p.full_name,
        p.person_id,
        m.previous_location,
        m.new_location,
        m.status,
        m.from_state,
        m.to_state,
        m.reason_for_migration
    FROM migrations m
    JOIN persons p
        ON m.person_id = p.id
    """

    cursor.execute(query)
    migrations = cursor.fetchall()

    cursor.close()
    conn.close()

    return migrations

def add_migration(
    person_id,
    previous_location,
    new_location,
    status,
    from_state,
    to_state,
    reason_for_migration,
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO migrations
    (
        person_id,
        previous_location,
        new_location,
        status,
        from_state,
        to_state,
        reason_for_migration
    )
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    cursor.execute(
        query,
        (
            person_id,
            previous_location,
            new_location,
            status,
            from_state,
            to_state,
            reason_for_migration,
        ),
    )

    conn.commit()

    cursor.close()
    conn.close()

def get_migration_by_id(migration_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM migrations
    WHERE id = %s
    """

    cursor.execute(query, (migration_id,))
    migration = cursor.fetchone()

    cursor.close()
    conn.close()

    return migration

def update_migration(
    migration_id,
    person_id,
    previous_location,
    new_location,
    status,
    from_state,
    to_state,
    reason_for_migration,
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE migrations
    SET
        person_id=%s,
        previous_location=%s,
        new_location=%s,
        status=%s,
        from_state=%s,
        to_state=%s,
        reason_for_migration=%s
    WHERE id=%s
    """

    cursor.execute(
        query,
        (
            person_id,
            previous_location,
            new_location,
            status,
            from_state,
            to_state,
            reason_for_migration,
            migration_id,
        ),
    )

    conn.commit()

    cursor.close()
    conn.close()

def delete_migration(migration_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = "DELETE FROM migrations WHERE id = %s"

    cursor.execute(query, (migration_id,))
    conn.commit()

    cursor.close()
    conn.close()

def get_all_education():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        e.id,
        p.full_name,
        p.person_id,
        e.degree,
        e.institution,
        e.subject,
        e.completion_date,
        e.languages_accquired
    FROM education e
    JOIN persons p
        ON e.person_id = p.id
    """

    cursor.execute(query)
    education = cursor.fetchall()

    cursor.close()
    conn.close()

    return education

def add_education(
    person_id,
    degree,
    institution,
    subject,
    completion_date,
    languages_accquired,
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO education
    (
        person_id,
        degree,
        institution,
        subject,
        completion_date,
        languages_accquired
    )
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(
        query,
        (
            person_id,
            degree,
            institution,
            subject,
            completion_date,
            languages_accquired,
        ),
    )

    conn.commit()

    cursor.close()
    conn.close()

def get_education_by_id(education_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM education
    WHERE id = %s
    """

    cursor.execute(query, (education_id,))
    education = cursor.fetchone()

    cursor.close()
    conn.close()

    return education

def update_education(
    education_id,
    person_id,
    degree,
    institution,
    subject,
    completion_date,
    languages_accquired,
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE education
    SET
        person_id=%s,
        degree=%s,
        institution=%s,
        subject=%s,
        completion_date=%s,
        languages_accquired=%s
    WHERE id=%s
    """

    cursor.execute(
        query,
        (
            person_id,
            degree,
            institution,
            subject,
            completion_date,
            languages_accquired,
            education_id,
        ),
    )

    conn.commit()

    cursor.close()
    conn.close()

def delete_education(education_id):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    DELETE FROM education
    WHERE id=%s
    """

    cursor.execute(query, (education_id,))
    conn.commit()

    cursor.close()
    conn.close()

def get_all_employment():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        e.id,
        p.full_name,
        p.person_id,
        e.employment_status,
        e.occupation,
        e.industry,
        e.annual_income,
        e.employment_type,
        e.work_location,
        e.work_hours,
        e.sector
    FROM employment e
    JOIN persons p
        ON e.person_id = p.id
    """

    cursor.execute(query)
    employment = cursor.fetchall()

    cursor.close()
    conn.close()

    return employment

def add_employment(
    person_id,
    employment_status,
    occupation,
    industry,
    annual_income,
    employment_type,
    work_location,
    work_hours,
    sector,
):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO employment
    (
        person_id,
        employment_status,
        occupation,
        industry,
        annual_income,
        employment_type,
        work_location,
        work_hours,
        sector
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(
        query,
        (
            person_id,
            employment_status,
            occupation,
            industry,
            annual_income,
            employment_type,
            work_location,
            work_hours,
            sector,
        ),
    )

    conn.commit()

    cursor.close()
    conn.close()

def get_employment_by_id(employment_id):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM employment
    WHERE id=%s
    """

    cursor.execute(query, (employment_id,))
    employment = cursor.fetchone()

    cursor.close()
    conn.close()

    return employment

def update_employment(
    employment_id,
    person_id,
    employment_status,
    occupation,
    industry,
    annual_income,
    employment_type,
    work_location,
    work_hours,
    sector,
):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE employment
    SET
        person_id=%s,
        employment_status=%s,
        occupation=%s,
        industry=%s,
        annual_income=%s,
        employment_type=%s,
        work_location=%s,
        work_hours=%s,
        sector=%s
    WHERE id=%s
    """

    cursor.execute(
        query,
        (
            person_id,
            employment_status,
            occupation,
            industry,
            annual_income,
            employment_type,
            work_location,
            work_hours,
            sector,
            employment_id,
        ),
    )

    conn.commit()

    cursor.close()
    conn.close()

def delete_employment(employment_id):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    DELETE FROM employment
    WHERE id=%s
    """

    cursor.execute(query, (employment_id,))
    conn.commit()

    cursor.close()
    conn.close()

def get_all_health():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        h.id,
        h.health_id,
        p.person_id,
        p.full_name,
        h.blood_group,
        h.chronic_diseases,
        h.disabilities,
        h.vaccination_status,
        h.hospital,
        h.insurance_type
    FROM health h
    JOIN persons p
        ON h.person_id = p.id
    """

    cursor.execute(query)
    health = cursor.fetchall()

    cursor.close()
    conn.close()

    return health

def add_health(
    health_id,
    person_id,
    blood_group,
    chronic_diseases,
    disabilities,
    vaccination_status,
    hospital,
    insurance_type,
):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO health
    (
        health_id,
        person_id,
        blood_group,
        chronic_diseases,
        disabilities,
        vaccination_status,
        hospital,
        insurance_type
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """

    cursor.execute(
        query,
        (
            health_id,
            person_id,
            blood_group,
            chronic_diseases,
            disabilities,
            vaccination_status,
            hospital,
            insurance_type,
        ),
    )

    conn.commit()

    cursor.close()
    conn.close()

def get_health_by_id(health_id):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT *
    FROM health
    WHERE id=%s
    """

    cursor.execute(query, (health_id,))
    health = cursor.fetchone()

    cursor.close()
    conn.close()

    return health

def update_health(
    id,
    health_id,
    person_id,
    blood_group,
    chronic_diseases,
    disabilities,
    vaccination_status,
    hospital,
    insurance_type,
):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE health
    SET
        health_id=%s,
        person_id=%s,
        blood_group=%s,
        chronic_diseases=%s,
        disabilities=%s,
        vaccination_status=%s,
        hospital=%s,
        insurance_type=%s
    WHERE id=%s
    """

    cursor.execute(
        query,
        (
            health_id,
            person_id,
            blood_group,
            chronic_diseases,
            disabilities,
            vaccination_status,
            hospital,
            insurance_type,
            id,
        ),
    )

    conn.commit()

    cursor.close()
    conn.close()

def delete_health(health_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM health WHERE id=%s",
        (health_id,),
    )

    conn.commit()

    cursor.close()
    conn.close()

def get_all_land():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        l.id,
        p.full_name,
        p.person_id,
        l.area_type,
        l.land_size,
        l.land_ownership,
        l.land_use
    FROM land l
    JOIN persons p
        ON l.person_id = p.id
    """

    cursor.execute(query)

    land = cursor.fetchall()

    cursor.close()
    conn.close()

    return land

def add_land(person_id, area_type, land_size, land_ownership, land_use):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO land
        (person_id, area_type, land_size, land_ownership, land_use)
        VALUES (%s, %s, %s, %s, %s)
    """

    values = (person_id, area_type, land_size, land_ownership, land_use)

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()

def get_land_by_id(land_id):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM land WHERE id = %s"

    cursor.execute(query, (land_id,))

    land = cursor.fetchone()

    cursor.close()
    conn.close()

    return land

def update_land(land_id, person_id, area_type, land_size, land_ownership, land_use):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        UPDATE land
        SET
            person_id = %s,
            area_type = %s,
            land_size = %s,
            land_ownership = %s,
            land_use = %s
        WHERE id = %s
    """

    values = (person_id, area_type, land_size, land_ownership, land_use, land_id)

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()

def delete_land(land_id):

    conn = get_connection()
    cursor = conn.cursor()

    query = "DELETE FROM land WHERE id = %s"

    cursor.execute(query, (land_id,))

    conn.commit()

    cursor.close()
    conn.close()

def get_all_vehicles():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            vehicles.*,
            persons.person_id AS citizen_id,
            persons.full_name
        FROM vehicles
        JOIN persons
        ON vehicles.person_id = persons.id
    """)

    vehicles = cursor.fetchall()

    cursor.close()
    conn.close()

    return vehicles

def add_vehicle(
    person_id,
    vehicle_type,
    age_of_vehicle,
    vehicle_make,
    vehicle_year,
    insurance_status,
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO vehicles
        (
            person_id,
            vehicle_type,
            age_of_vehicle,
            vehicle_make,
            vehicle_year,
            insurance_status
        )
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    values = (
        person_id,
        vehicle_type,
        age_of_vehicle,
        vehicle_make,
        vehicle_year,
        insurance_status,
    )

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()

def get_vehicle_by_id(vehicle_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT *
        FROM vehicles
        WHERE id = %s
    """

    cursor.execute(query, (vehicle_id,))

    vehicle = cursor.fetchone()

    cursor.close()
    conn.close()

    return vehicle

def update_vehicle(
    vehicle_id,
    person_id,
    vehicle_type,
    age_of_vehicle,
    vehicle_make,
    vehicle_year,
    insurance_status,
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        UPDATE vehicles
        SET
            person_id = %s,
            vehicle_type = %s,
            age_of_vehicle = %s,
            vehicle_make = %s,
            vehicle_year = %s,
            insurance_status = %s
        WHERE id = %s
    """

    values = (
        person_id,
        vehicle_type,
        age_of_vehicle,
        vehicle_make,
        vehicle_year,
        insurance_status,
        vehicle_id,
    )

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()

def delete_vehicle(vehicle_id):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        DELETE FROM vehicles
        WHERE id = %s
    """

    cursor.execute(query, (vehicle_id,))

    conn.commit()

    cursor.close()
    conn.close()

def get_vehicle_by_id(vehicle_id):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT *
        FROM vehicles
        WHERE id = %s
    """

    cursor.execute(query, (vehicle_id,))

    vehicle = cursor.fetchone()

    cursor.close()
    conn.close()

    return vehicle

def update_vehicle(
    vehicle_id,
    person_id,
    vehicle_type,
    age_of_vehicle,
    vehicle_make,
    vehicle_year,
    insurance_status,
):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        UPDATE vehicles
        SET
            person_id = %s,
            vehicle_type = %s,
            age_of_vehicle = %s,
            vehicle_make = %s,
            vehicle_year = %s,
            insurance_status = %s
        WHERE id = %s
    """

    values = (
        person_id,
        vehicle_type,
        age_of_vehicle,
        vehicle_make,
        vehicle_year,
        insurance_status,
        vehicle_id,
    )

    cursor.execute(query, values)

    conn.commit()

    cursor.close()
    conn.close()

def create_user(username, email, password_hash):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO users
        (username, email, password_hash)
        VALUES (%s, %s, %s)
    """

    cursor.execute(query, (username, email, password_hash))

    conn.commit()

    cursor.close()
    conn.close()

def get_user_by_username(username):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
        SELECT *
        FROM users
        WHERE username = %s
    """

    cursor.execute(query, (username,))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    return user

def update_user_password(username, email, password_hash):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
        UPDATE users
        SET password_hash = %s
        WHERE username = %s
        AND email = %s
    """

    cursor.execute(query, (password_hash, username, email))

    conn.commit()

    rows = cursor.rowcount

    cursor.close()
    conn.close()

    return rows
