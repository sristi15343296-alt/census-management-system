import matplotlib.pyplot as plt
from databases import get_connection
def analytics():
    conn = get_connection()
    cursor = conn.cursor()
    while True:
        print()
        print("--" * 50)
        print("ANALYTICS")
        print("--" * 50)
        print()
        print("1. Gender Distribution")
        print("2. Age Distribution")
        print("3. Education Distribution")
        print("4. Occupation Distribution")
        print("5. Marital Status Distribution")
        print("6. Disability Distribution")
        print("7. Income Distribution")
        print("8. Religion Distribution")
        print("9. Caste Distribution")
        print("10. Exit")
        print()
        choice = int(input("enter your choice: "))
        if choice == 1:
            cursor.execute("SELECT gender, COUNT(*) FROM persons GROUP BY gender")
            data = cursor.fetchall()
            labels = [str(r[0]) for r in data]
            values = [r[1] for r in data]
            plt.figure()
            plt.pie(values, labels=labels, autopct="%1.1f%%")
            plt.title("Gender Distribution")
            plt.show()
            print("\n" + "--" * 50)
        elif choice == 2:
            cursor.execute("SELECT age FROM persons")
            data = cursor.fetchall()
            d1 = d2 = d3 = d4 = d5 = d6 = 0
            for row in data:
                age = row[0]
                if age is not None:
                    if 0 <= age <= 10:
                        d1 += 1
                    elif 11 <= age <= 18:
                        d2 += 1
                    elif 19 <= age <= 30:
                        d3 += 1
                    elif 31 <= age <= 60:
                        d4 += 1
                    elif 61 <= age <= 75:
                        d5 += 1
                    elif 76 <= age <= 100:
                        d6 += 1
            plt.figure()
            plt.bar(
                ["0-10", "11-18", "19-30", "31-60", "61-75", "76-100"],
                [d1, d2, d3, d4, d5, d6],
            )
            plt.title("Age Distribution")
            plt.show()
            print("\n" + "--" * 50)
        elif choice == 3:
            cursor.execute("SELECT degree, COUNT(*) FROM education GROUP BY degree")
            data = cursor.fetchall()
            labels = [str(r[0]) for r in data]
            values = [r[1] for r in data]
            plt.figure()
            plt.pie(values, labels=labels, autopct="%1.1f%%")
            plt.title("Education Distribution")
            plt.show()
            print("\n" + "--" * 50)
        elif choice == 4:
            cursor.execute(
                "SELECT employment_status, COUNT(*) FROM EMPLOYMENT GROUP BY employment_status"
            )
            data = cursor.fetchall()
            labels = [str(r[0]) for r in data]
            values = [r[1] for r in data]
            plt.figure()
            plt.pie(values, labels=labels, autopct="%1.1f%%")
            plt.title("Occupation Distribution")
            plt.show()
            print("\n" + "--" * 50)
        elif choice == 5:
            cursor.execute(
                "SELECT marital_status, COUNT(*) FROM persons GROUP BY marital_status"
            )
            data = cursor.fetchall()
            labels = [str(r[0]) for r in data]
            values = [r[1] for r in data]
            plt.figure()
            plt.pie(values, labels=labels, autopct="%1.1f%%")
            plt.title("Marital Status Distribution")
            plt.show()
            print("\n" + "--" * 50)
        elif choice == 6:
            cursor.execute(
                "SELECT disability, COUNT(*) FROM persons GROUP BY disability"
            )
            data = cursor.fetchall()
            labels = [str(r[0]) for r in data]
            values = [r[1] for r in data]
            plt.figure()
            plt.pie(values, labels=labels, autopct="%1.1f%%")
            plt.title("Disability Distribution")
            plt.show()
            print("\n" + "--" * 50)
        elif choice == 7:
            cursor.execute("SELECT annual_income FROM EMPLOYMENT")
            data = cursor.fetchall()
            d1 = d2 = d3 = d4 = 0
            for row in data:
                income = float(row[0])
                if 0 <= income <= 100000:
                    d1 += 1
                elif 100001 <= income <= 1000000:
                    d2 += 1
                elif 1000001 <= income <= 5000000:
                    d3 += 1
                elif 5000001 <= income <= 10000000:
                    d4 += 1
            plt.figure()
            plt.bar(
                ["0-1lakh", "1lakh-10lakh", "10lakh-50lakh", "50lakh-1cr"],
                [d1, d2, d3, d4],
            )
            plt.title("Income Distribution")
            plt.show()
            print("\n" + "--" * 50)
        elif choice == 8:
            cursor.execute("SELECT religion, COUNT(*) FROM persons GROUP BY religion")
            data = cursor.fetchall()
            labels = [str(r[0]) if r[0] else "Unknown" for r in data]
            values = [r[1] for r in data]
            plt.figure()
            plt.pie(values, labels=labels, autopct="%1.1f%%")
            plt.title("Religion Distribution")
            plt.show()
            print("\n" + "--" * 50)
        elif choice == 9:
            cursor.execute("SELECT caste, COUNT(*) FROM persons GROUP BY caste")
            data = cursor.fetchall()
            labels = [str(r[0]) for r in data]
            values = [r[1] for r in data]
            plt.figure()
            plt.pie(values, labels=labels, autopct="%1.1f%%")
            plt.title("Caste Distribution")
            plt.show()
            print("\n" + "--" * 50)
        elif choice == 10:
            conn.close()
            break
        else:
            print("Invalid Choice")
