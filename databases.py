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
            aadhaar VARCHAR(15) UNIQUE NOT NULL,
            mobile VARCHAR(15) NOT NULL,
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
):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO persons(person_id,full_name,dob,gender,age,aadhaar,mobile, email)
    VALUES(%s, %s,%s, %s, %s, %s, %s,%s)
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
