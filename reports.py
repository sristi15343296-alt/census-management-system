from databases import get_connection


def get_report_data(report_type):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    reports = {
        "citizens": "SELECT * FROM persons",
        "births": "SELECT * FROM births",
        "deaths": "SELECT * FROM deaths",
        "migrations": "SELECT * FROM migrations",
        "employment": "SELECT * FROM employment",
        "education": "SELECT * FROM education",
        "health": "SELECT * FROM health",
        "land": "SELECT * FROM land",
        "vehicles": "SELECT * FROM vehicles",
    }

    if report_type not in reports:
        cursor.close()
        conn.close()

        return []

    cursor.execute(reports[report_type])

    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return data
