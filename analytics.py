from databases import get_connection


def get_analytics_data():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    analytics = {}

    # 1. Gender Distribution
    cursor.execute("""
        SELECT gender AS label, COUNT(*) AS value
        FROM persons
        GROUP BY gender
    """)

    analytics["gender"] = cursor.fetchall()

    # 2. Age Distribution
    cursor.execute("""
        SELECT age
        FROM persons
        WHERE age IS NOT NULL
    """)

    ages = cursor.fetchall()

    age_distribution = {
        "0-10": 0,
        "11-18": 0,
        "19-30": 0,
        "31-60": 0,
        "61-75": 0,
        "76-100": 0,
    }

    for row in ages:
        age = row["age"]

        if 0 <= age <= 10:
            age_distribution["0-10"] += 1

        elif 11 <= age <= 18:
            age_distribution["11-18"] += 1

        elif 19 <= age <= 30:
            age_distribution["19-30"] += 1

        elif 31 <= age <= 60:
            age_distribution["31-60"] += 1

        elif 61 <= age <= 75:
            age_distribution["61-75"] += 1

        elif 76 <= age <= 100:
            age_distribution["76-100"] += 1

    analytics["age"] = age_distribution

    # 3. Education Distribution
    cursor.execute("""
        SELECT degree AS label, COUNT(*) AS value
        FROM education
        GROUP BY degree
    """)

    analytics["education"] = cursor.fetchall()

    # 4. Employment Status
    cursor.execute("""
        SELECT employment_status AS label, COUNT(*) AS value
        FROM employment
        GROUP BY employment_status
    """)

    analytics["employment"] = cursor.fetchall()

    # 5. Marital Status
    cursor.execute("""
        SELECT marital_status AS label, COUNT(*) AS value
        FROM persons
        GROUP BY marital_status
    """)

    analytics["marital_status"] = cursor.fetchall()

    # 6. Disability
    cursor.execute("""
        SELECT disability AS label, COUNT(*) AS value
        FROM persons
        GROUP BY disability
    """)

    analytics["disability"] = cursor.fetchall()

    # 7. Income Distribution
    cursor.execute("""
        SELECT annual_income
        FROM employment
        WHERE annual_income IS NOT NULL
    """)

    incomes = cursor.fetchall()

    income_distribution = {
        "0-1 Lakh": 0,
        "1-10 Lakh": 0,
        "10-50 Lakh": 0,
        "50 Lakh-1 Crore": 0,
    }

    for row in incomes:
        income = float(row["annual_income"])

        if 0 <= income <= 100000:
            income_distribution["0-1 Lakh"] += 1

        elif 100001 <= income <= 1000000:
            income_distribution["1-10 Lakh"] += 1

        elif 1000001 <= income <= 5000000:
            income_distribution["10-50 Lakh"] += 1

        elif 5000001 <= income <= 10000000:
            income_distribution["50 Lakh-1 Crore"] += 1

    analytics["income"] = income_distribution

    # 8. Religion
    cursor.execute("""
        SELECT religion AS label, COUNT(*) AS value
        FROM persons
        GROUP BY religion
    """)

    analytics["religion"] = cursor.fetchall()

    # 9. Caste
    cursor.execute("""
        SELECT caste AS label, COUNT(*) AS value
        FROM persons
        GROUP BY caste
    """)

    analytics["caste"] = cursor.fetchall()

    cursor.close()
    conn.close()

    return analytics
