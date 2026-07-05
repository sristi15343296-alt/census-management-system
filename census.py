from tabulate import tabulate
from databases import get_connection


def person_records():
    while True:
        print("\n===== PERSON RECORDS =====")
        print("1. Add New")
        print("2. View All")
        print("3. Search")
        print("4. View by ID")
        print("5. Update")
        print("6. Delete")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            print("\n-- Add New Person --")
            id = input("Person ID: ")
            name = input("Full Name: ")
            dob = input("Date of Birth (YYYY-MM-DD): ")
            age = input("Age: ")
            gender = input("Gender (Male/Female/Other): ")
            adhaar = input("Aadhaar Number: ")
            mobile = input("Mobile Number: ")
            email = input("Email: ")
            religion = input(
                "Religion('Hindu', 'Muslim', 'Christian', 'Sikh', 'Buddhist', 'Jain', 'Other'): "
            )
            caste = input("Caste('General', 'OBC', 'SC', 'ST', 'Other'): ")
            education = input(
                "Education Level('None', 'Primary', 'Secondary', 'Higher Secondary', 'Graduate', 'Postgraduate', 'Doctorate'): "
            )
            occupation = input("Occupation: ")
            annual_income = input("Annual Income: ")
            marital_status = input("Marital Status (Single/Married/Divorced/Widowed): ")
            disability = input("Disability (Yes/No): ")
            district = input("District: ")
            state = input("State: ")

            conn = get_connection()
            cursor = conn.cursor()
            query = "INSERT INTO persons (person_id,full_name,dob,gender,age,aadhaar,mobile,email,religion,caste,education,occupation,annual_income,marital_status,disability,district,state) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
            value = (
                id,
                name,
                dob,
                gender,
                age,
                adhaar,
                mobile,
                email,
                religion,
                caste,
                education,
                occupation,
                annual_income,
                marital_status,
                disability,
                district,
                state,
            )
            cursor.execute(query, value)

            conn.commit()
            id = cursor.lastrowid
            cursor = conn.cursor(dictionary=True)
            print()
            print("--" * 50)
            print(" person record is inserted successfully ")
            cursor.execute("select * from persons where id=%s", (id,))
            record = cursor.fetchall()
            print("person record inserted is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "2":
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM persons")
            records = cursor.fetchall()
            print("\n-- All Persons --")
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "3":
            name = input("Enter name to search: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM persons WHERE full_name LIKE %s", ("%" + name + "%",)
            )
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "4":
            id = input("Enter Person census ID: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM persons WHERE id = %s", (id,))
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "5":
            id = input("enter the census ID to update: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("select * from persons where id=%s", (id,))
            prev = cursor.fetchall()
            print("previous record is ")
            print(tabulate(prev, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            print("enter the no of field you want to update")
            print(
                "1=name, 2=dob, 3=gender, 4=aadhaar, 5=mobile, 6=email, 7=religion, 8=caste, 9=education, 10=occupation, 11=annual_income, 12=marital_status, 13=disability, 14=district, 15=state, 16=age"
            )
            print()
            choice = int(input("enter the choice: "))
            update = "update persons set "
            if choice == 1:
                name = input("enter the new name: ")
                update = update + "full_name=%s where id=%s"
                val = (name, id)
            elif choice == 2:
                dob = input("enter the new DOB (YYYY-MM-DD): ")
                update = update + "dob=%s where id=%s"
                val = (dob, id)
            elif choice == 3:
                gender = input("enter the new gender: ")
                update = update + "gender=%s where id=%s"
                val = (gender, id)
            elif choice == 4:
                aadhaar = input("enter the new aadhaar number: ")
                update = update + "aadhaar=%s where id=%s"
                val = (aadhaar, id)
            elif choice == 5:
                mobile = input("enter the new mobile: ")
                update = update + "mobile=%s where id=%s"
                val = (mobile, id)
            elif choice == 6:
                email = input("enter the new email: ")
                update = update + "email=%s where id=%s"
                val = (email, id)
            elif choice == 7:
                religion = input("enter new religion: ")
                update = update + "religion=%s where id=%s"
                val = (religion, id)
            elif choice == 8:
                caste = input("enter new caste: ")
                update = update + "caste=%s where id=%s"
                val = (caste, id)
            elif choice == 9:
                education_lvl = input("enter new education: ")
                update = update + "education=%s where id=%s"
                val = (education_lvl, id)
            elif choice == 10:
                occupation = input("enter new occupation: ")
                update = update + "occupation=%s where id=%s"
                val = (occupation, id)
            elif choice == 11:
                income = input("enter new income: ")
                update = update + "annual_income=%s where id=%s"
                val = (income, id)
            elif choice == 12:
                status = input("enter new marital status: ")
                update = update + "marital_status=%s where id=%s"
                val = (status, id)
            elif choice == 13:
                disability = input("enter new disability: ")
                update = update + "disability=%s where id=%s"
                val = (disability, id)
            elif choice == 14:
                district = input("enter new district: ")
                update = update + "district=%s where id=%s"
                val = (district, id)
            elif choice == 15:
                state = input("enter new state: ")
                update = update + "state=%s where id=%s"
                val = (state, id)
            elif choice == 16:
                age = int(input("enter the age "))
                update = update + "age=%s where id=%s"
                val = (age, id)
            else:
                print("invalid response")
                continue

            cursor.execute(update, val)
            conn.commit()
            print()
            print("--" * 50)
            print(" person record is updated successfully ")
            cursor.execute("select * from persons where id=%s", (id,))
            record = cursor.fetchall()
            print("person record updated is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "6":
            id = input("Enter Person  census ID to delete: ")
            confirm = input("Are you sure? (yes/no): ")
            if confirm == "yes":
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM persons WHERE id = %s", (id,))
                conn.commit()
                print("Record deleted.")
                conn.close()

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def household_records():
    while True:
        print("\n===== HOUSEHOLD RECORDS =====")
        print("1. Add New")
        print("2. View All")
        print("3. Search")
        print("4. View by ID")
        print("5. Update")
        print("6. Delete")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            print("\n-- Add New Household --")
            id = input("Household ID: ")
            head_id = input("Head of Household census ID: ")
            num_members = input("Number of Members: ")
            address = input("Address: ")
            district = input("District: ")
            state = input("State: ")
            pincode = input("Pincode: ")
            room_count = input("Number of Rooms: ")
            electricity = input("Electricity (Yes/No): ")
            water_supply = input("Water Supply ('Piped', 'Well', 'River', 'Other'): ")
            house_type = input(
                "House Type ('Permanent', 'Semi-Permanent', 'Temporary'): "
            )
            family_type = input("Family Type (Nuclear/Joint/Extended): ")
            no_of_children = input("Number of Children: ")
            no_of_elderly = input("Number of Elderly: ")
            ownership_status = input("Ownership Status (Owned/Rented/other): ")

            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            query = "INSERT INTO households(household_id,head_of_household_id,num_members,address,district,state,pincode,room_count,electricity,water_supply,house_type,family_type,children,elderly,ownership) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
            cursor.execute(
                query,
                (
                    id,
                    head_id,
                    num_members,
                    address,
                    district,
                    state,
                    pincode,
                    room_count,
                    electricity,
                    water_supply,
                    house_type,
                    family_type,
                    no_of_children,
                    no_of_elderly,
                    ownership_status,
                ),
            )
            conn.commit()
            print()
            print("--" * 50)
            print(" household record is inserted successfully ")
            cursor.execute("select * from households where id=%s", (cursor.lastrowid,))
            record = cursor.fetchall()
            print(
                "household record inserted is ",
            )
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "2":
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM households")
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "3":
            address = input("Enter address to search: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM households WHERE address LIKE %s", ("%" + address + "%",)
            )
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "4":
            id = input("Enter Household census ID(id): ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM households WHERE id = %s", (id,))
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "5":
            id = int(input("enter the household census record ID to update: "))
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("select * from households where id=%s", (id,))
            prev = cursor.fetchall()
            print("previous record is ")
            print(tabulate(prev, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            print("enter the no of field you want to update")
            print(
                "1=head_id, 2=members, 3=address, 4=district, 5=state, 6=pincode, 7=rooms, 8=electricity, 9=water, 10=house_type, 11=family_type, 12=children, 13=elderly, 14=ownership"
            )
            print()
            choice = int(input("enter the choice: "))
            update = "update households set "
            if choice == 1:
                val_input = input("enter new head ID: ")
                update = update + "head_of_household_id=%s where id=%s"
                val = (val_input, id)
            elif choice == 2:
                val_input = input("enter new number of members: ")
                update = update + "num_members=%s where id=%s"
                val = (val_input, id)
            elif choice == 3:
                val_input = input("enter new address: ")
                update = update + "address=%s where id=%s"
                val = (val_input, id)
            elif choice == 4:
                val_input = input("enter new district: ")
                update = update + "district=%s where id=%s"
                val = (val_input, id)
            elif choice == 5:
                val_input = input("enter new state: ")
                update = update + "state=%s where id=%s"
                val = (val_input, id)
            elif choice == 6:
                val_input = input("enter new pincode: ")
                update = update + "pincode=%s where id=%s"
                val = (val_input, id)
            elif choice == 7:
                val_input = input("enter new room count: ")
                update = update + "room_count=%s where id=%s"
                val = (val_input, id)
            elif choice == 8:
                val_input = input("enter new electricity status (Yes/No): ")
                update = update + "electricity=%s where id=%s"
                val = (val_input, id)
            elif choice == 9:
                val_input = input("enter new water supply: ")
                update = update + "water_supply=%s where id=%s"
                val = (val_input, id)
            elif choice == 10:
                val_input = input("enter new house type: ")
                update = update + "house_type=%s where id=%s"
                val = (val_input, id)
            elif choice == 11:
                val_input = input("enter new family type: ")
                update = update + "family_type=%s where id=%s"
                val = (val_input, id)
            elif choice == 12:
                val_input = input("enter new children count: ")
                update = update + "children=%s where id=%s"
                val = (val_input, id)
            elif choice == 13:
                val_input = input("enter new elderly count: ")
                update = update + "elderly=%s where id=%s"
                val = (val_input, id)
            elif choice == 14:
                val_input = input("enter new ownership status: ")
                update = update + "ownership=%s where id=%s"
                val = (val_input, id)

            cursor.execute(update, val)
            conn.commit()
            print()
            print("--" * 50)
            print(" household record is updated successfully ")
            cursor.execute("select * from households where id=%s", (id,))
            record = cursor.fetchall()
            print("household record updated is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "6":
            id = input("Enter Household census ID to delete: ")
            confirm = input("Are you sure? (yes/no): ")
            if confirm == "yes":
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM households WHERE id = %s", (id,))
                conn.commit()
                print("Record deleted.")
                conn.close()

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def birth_records():
    while True:
        print("\n===== BIRTH RECORDS =====")
        print("1. Add New")
        print("2. View All")
        print("3. Search")
        print("4. View by ID")
        print("5. Update")
        print("6. Delete")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            print("\n-- Add New Birth Record --")
            father_id = input("Father Person ID: ")
            mother_id = input("Mother Person ID: ")
            child_id = input("Child ID:")
            child_name = input("Child name")
            date_of_birth = input("Birth Date (YYYY-MM-DD): ")
            gender = input("Gender (Male/Female/Other): ")
            place_of_birth = input("Birth Place: ")
            disability = input("Disability (Yes/No): ")

            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            query = "INSERT INTO births(father_id,mother_id,child_id,child_name,date_of_birth,gender,place_of_birth,disability) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)"
            cursor.execute(
                query,
                (
                    father_id,
                    mother_id,
                    child_id,
                    child_name,
                    date_of_birth,
                    gender,
                    place_of_birth,
                    disability,
                ),
            )
            conn.commit()
            print()
            print("--" * 50)
            print(" birth record is inserted successfully ")
            cursor.execute("select * from births where id=%s", (cursor.lastrowid,))
            record = cursor.fetchall()
            print("birth record inserted is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "2":
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM births")
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "3":
            child_name = input("Enter child name to search: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM births WHERE child_name LIKE %s",
                ("%" + child_name + "%",),
            )
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "4":
            id = input("Enter Birth Record ID: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM births WHERE id = %s", (id,))
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "5":
            id = int(input("enter the birth record ID to update: "))
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("select * from births where id=%s", (id,))
            prev = cursor.fetchall()
            print("previous record is ")
            print(tabulate(prev, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            print("enter the no of field you want to update")
            print("1=child_id, 2=child_name, 3=dob, 4=gender, 5=place, 6=disability")
            print()
            choice = int(input("enter the choice: "))
            update = "update births set "
            if choice == 1:
                val_input = input("enter new child person ID: ")
                update = update + "child_id=%s where id=%s"
                val = (val_input, id)
            elif choice == 2:
                val_input = input("enter new child name: ")
                update = update + "child_name=%s where id=%s"
                val = (val_input, id)
            elif choice == 3:
                val_input = input("enter new DOB: ")
                update = update + "date_of_birth=%s where id=%s"
                val = (val_input, id)
            elif choice == 4:
                val_input = input("enter new gender: ")
                update = update + "gender=%s where id=%s"
                val = (val_input, id)
            elif choice == 5:
                val_input = input("enter new birth place: ")
                update = update + "place_of_birth=%s where id=%s"
                val = (val_input, id)
            elif choice == 6:
                val_input = input("enter new disability status (Yes/No): ")
                update = update + "disability=%s where id=%s"
                val = (val_input, id)

            cursor.execute(update, val)
            conn.commit()
            print()
            print("--" * 50)
            print(" birth record is updated successfully ")
            cursor.execute("select * from births where id=%s", (id,))
            record = cursor.fetchall()
            print("birth record updated is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "6":
            id = input("Enter Birth Record ID to delete: ")
            confirm = input("Are you sure? (yes/no): ")
            if confirm == "yes":
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM births WHERE id = %s", (id,))
                conn.commit()
                print("Record deleted.")
                conn.close()

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def death_records():
    while True:
        print("\n===== DEATH RECORDS =====")
        print("1. Add New")
        print("2. View All")
        print("3. Search")
        print("4. View by ID")
        print("5. Update")
        print("6. Delete")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            print("\n-- Add New Death Record --")
            person_id = input("Person ID: ")
            death_date = input("Death Date (YYYY-MM-DD): ")
            cause = input("Cause of Death: ")
            age = input("Age at Death: ")
            gender = input("Gender: ")

            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            query = "INSERT INTO deaths (person_id,date_of_death,cause_of_death,age_of_death,gender) VALUES (%s,%s,%s,%s,%s)"
            cursor.execute(query, (person_id, death_date, cause, age, gender))
            conn.commit()
            print()
            print("--" * 50)
            print(" death record is inserted successfully ")
            cursor.execute("select * from deaths where id=%s", (cursor.lastrowid,))
            record = cursor.fetchall()
            print("death record inserted is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "2":
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM deaths")
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "3":
            term = input("Enter cause of death to search: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM deaths WHERE cause_of_death LIKE %s",
                ("%" + term + "%",),
            )
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "4":
            id = input("Enter Death Record ID: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM deaths WHERE id = %s", (id,))
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "5":
            id = int(input("enter the death record ID to update: "))
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("select * from deaths where id=%s", (id,))
            prev = cursor.fetchall()
            print("previous record is ")
            print(tabulate(prev, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            print("enter the no of field you want to update")
            print("1=person_id, 2=date_of_death, 3=cause, 4=age_at_death, 5=gender")
            print()
            choice = int(input("enter the choice: "))
            update = "update deaths set "
            if choice == 1:
                val_input = input("enter new person ID: ")
                update = update + "person_id=%s where id=%s"
                val = (val_input, id)
            elif choice == 2:
                val_input = input("enter new death date: ")
                update = update + "date_of_death=%s where id=%s"
                val = (val_input, id)
            elif choice == 3:
                val_input = input("enter new cause of death: ")
                update = update + "cause_of_death=%s where id=%s"
                val = (val_input, id)
            elif choice == 4:
                val_input = input("enter new age of death: ")
                update = update + "age_of_death=%s where id=%s"
                val = (val_input, id)
            elif choice == 5:
                val_input = input("enter new gender: ")
                update = update + "gender=%s where id=%s"
                val = (val_input, id)

            cursor.execute(update, val)
            conn.commit()
            print()
            print("--" * 50)
            print(" death record is updated successfully ")
            cursor.execute("select * from deaths where id=%s", (id,))
            record = cursor.fetchall()
            print("death record updated is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "6":
            id = input("Enter Death Record ID to delete: ")
            confirm = input("Are you sure? (yes/no): ")
            if confirm == "yes":
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM deaths WHERE id = %s", (id,))
                conn.commit()
                print("Record deleted.")
                conn.close()

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def migration_records():
    while True:
        print("\n===== MIGRATION RECORDS =====")
        print("1. Add New")
        print("2. View All")
        print("3. Search")
        print("4. View by ID")
        print("5. Update")
        print("6. Delete")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            print("\n-- Add New Migration Record --")
            person_id = input("Person ID: ")
            previous_location = input("Previous Location: ")
            new_location = input("New Location: ")
            status = input("Migration Type ('In-migration', 'Out-migration'): ")
            from_state = input("From State: ")
            to_state = input("To State: ")
            reason = input("Reason ('Employment', 'Education', 'Marriage', 'Other'): ")

            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            query = "INSERT INTO migrations (person_id, previous_location, new_location, status, from_state, to_state, reason_for_migration) VALUES (%s,%s,%s,%s,%s,%s,%s)"
            cursor.execute(
                query,
                (
                    person_id,
                    previous_location,
                    new_location,
                    status,
                    from_state,
                    to_state,
                    reason,
                ),
            )
            conn.commit()
            print()
            print("--" * 50)
            print(" migration record is inserted successfully ")
            cursor.execute("select * from migrations where id=%s", (cursor.lastrowid,))
            record = cursor.fetchall()
            print("migration record inserted is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "2":
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM migrations")
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "3":
            term = input("Enter state or reason to search: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM migrations WHERE from_state LIKE %s OR to_state LIKE %s OR reason_for_migration LIKE %s",
                ("%" + term + "%", "%" + term + "%", "%" + term + "%"),
            )
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "4":
            id = input("Enter Migration Record ID: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM migrations WHERE id = %s", (id,))
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "5":
            id = int(input("enter the migration record ID to update: "))
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("select * from migrations where id=%s", (id,))
            prev = cursor.fetchall()
            print("previous record is ")
            print(tabulate(prev, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            print("enter the no of field you want to update")
            print("1=person_id, 2=from_state, 3=to_state, 4=status, 5=reason")
            print()
            choice = int(input("enter the choice: "))
            update = "update migrations set "
            if choice == 1:
                val_input = input("enter new person ID: ")
                update = update + "person_id=%s where id=%s"
                val = (val_input, id)
            elif choice == 2:
                val_input = input("enter new from state: ")
                update = update + "from_state=%s where id=%s"
                val = (val_input, id)
            elif choice == 3:
                val_input = input("enter new to state: ")
                update = update + "to_state=%s where id=%s"
                val = (val_input, id)
            elif choice == 4:
                val_input = input("enter new status: ")
                update = update + "status=%s where id=%s"
                val = (val_input, id)
            elif choice == 5:
                val_input = input("enter new reason: ")
                update = update + "reason_for_migration=%s where id=%s"
                val = (val_input, id)

            cursor.execute(update, val)
            conn.commit()
            print()
            print("--" * 50)
            print(" migration record is updated successfully ")
            cursor.execute("select * from migrations where id=%s", (id,))
            record = cursor.fetchall()
            print("migration record updated is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "6":
            id = input("Enter Migration Record ID to delete: ")
            confirm = input("Are you sure? (yes/no): ")
            if confirm == "yes":
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM migrations WHERE id = %s", (id,))
                conn.commit()
                print("Record deleted.")
                conn.close()

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def employment_records():
    while True:
        print("\n===== EMPLOYMENT RECORDS =====")
        print("1. Add New")
        print("2. View All")
        print("3. Search")
        print("4. View by ID")
        print("5. Update")
        print("6. Delete")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            print("\n-- Add New Employment Record --")
            person_id = input("Person ID: ")
            employment_status = input("Status (Active/Inactive): ")
            occupation = input("Occupation/Job Title: ")
            industry = input("Industry: ")
            annual_income = input("Annual Income: ")
            employment_type = input("Employment Type (Full-Time/Part-Time/Contract): ")
            work_location = input("Work Location: ")
            work_hours = input("Work Hours per Week: ")
            sector = input("Sector (Govt/Private/Self-Employed/Unemployed): ")

            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            query = "INSERT INTO EMPLOYMENT(person_id, employment_status, occupation, industry, annual_income, employment_type, work_location, work_hours, sector) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"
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
            print()
            print("--" * 50)
            print(" employment record is inserted successfully ")
            cursor.execute("select * from employment where id=%s", (cursor.lastrowid,))
            record = cursor.fetchall()
            print("employment record inserted is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "2":
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM employment")
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "3":
            term = input("Enter occupation or industry to search: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM EMPLOYMENT WHERE occupation LIKE %s OR industry LIKE %s",
                ("%" + term + "%", "%" + term + "%"),
            )
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "4":
            id = input("Enter Employment Record ID: ")
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM employment WHERE id = %s", (id,))
            records = cursor.fetchall()
            if records:
                print(tabulate(records, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "5":
            id = int(input("enter the employment record ID to update: "))
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            cursor.execute("select * from employment where id=%s", (id,))
            prev = cursor.fetchall()
            print("previous record is ")
            print(tabulate(prev, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            print("enter the no of field you want to update")
            print(
                "1=status, 2=occupation, 3=industry, 4=income, 5=type, 6=location, 7=hours, 8=sector, 9=person_id"
            )
            print()
            choice = int(input("enter the choice: "))
            update = "update employment set "
            if choice == 1:
                val_input = input("enter new status: ")
                update = update + "employment_status=%s where id=%s"
                val = (val_input, id)
            elif choice == 2:
                val_input = input("enter new occupation: ")
                update = update + "occupation=%s where id=%s"
                val = (val_input, id)
            elif choice == 3:
                val_input = input("enter new industry: ")
                update = update + "industry=%s where id=%s"
                val = (val_input, id)
            elif choice == 4:
                val_input = input("enter new annual income: ")
                update = update + "annual_income=%s where id=%s"
                val = (val_input, id)
            elif choice == 5:
                val_input = input("enter new employment type: ")
                update = update + "employment_type=%s where id=%s"
                val = (val_input, id)
            elif choice == 6:
                val_input = input("enter new work location: ")
                update = update + "work_location=%s where id=%s"
                val = (val_input, id)
            elif choice == 7:
                val_input = input("enter new work hours: ")
                update = update + "work_hours=%s where id=%s"
                val = (val_input, id)
            elif choice == 8:
                val_input = input("enter new sector: ")
                update = update + "sector=%s where id=%s"
                val = (val_input, id)
            elif choice == 9:
                val_input = input("enter new person ID: ")
                update = update + "person_id=%s where id=%s"
                val = (val_input, id)

            cursor.execute(update, val)
            conn.commit()
            print()
            print("--" * 50)
            print(" employment record is updated successfully ")
            cursor.execute("select * from employment where id=%s", (id,))
            record = cursor.fetchall()
            print("employment record updated is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "6":
            id = input("Enter Employment Record ID to delete: ")
            confirm = input("Are you sure? (yes/no): ")
            if confirm == "yes":
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM employment WHERE id = %s", (id,))
                conn.commit()
                print("Record deleted.")
                conn.close()

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def education():
    while True:
        print()
        print("--" * 50)
        print("EDUCATION RECORDS")
        print("--" * 50)
        print()
        print("1.insert new record")
        print("2.update record")
        print("3.delete record")
        print("4.view record")
        print("5.exit")
        print()
        choice = int(input("enter your choice: "))
        if choice == 1:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            Person_id = int(input("enter the person id: "))
            degree = input(
                "enter degree (Primary, Secondary, Higher Secondary, Graduate, Postgraduate, Doctorate, None): "
            )
            institution = input("enter the institution name:- ")
            subject = input("enter the subject you are studying :- ")
            completion_date = input("enter the completion date (YYYY-MM-DD):- ")
            languages_accquired = input("enter the languages accquired: ")
            sql = "insert into education(person_id,degree,institution,subject,completion_date,languages_accquired) values(%s,%s,%s,%s,%s,%s)"
            val = (
                Person_id,
                degree,
                institution,
                subject,
                completion_date,
                languages_accquired,
            )
            cursor.execute(sql, val)
            conn.commit()
            print()
            print("--" * 50)
            print(" education record is inserted successfully ")
            cursor.execute("select * from education where id=%s", (cursor.lastrowid,))
            education = cursor.fetchall()
            print("education record inserted is ")
            print(tabulate(education, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()
        elif choice == 2:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            id = int(input("enter the educational record id: "))
            cursor.execute("select * from education where id=%s", (id,))
            prev = cursor.fetchall()
            print("previous record is ")
            print(tabulate(prev, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            print("enter the no of field you want to update")
            print(
                "1=degree,2=institution,3=subject,4=completion_date,5=languages_accquired"
            )
            print()
            choice = int(input("enter the choice: "))
            update = "update education set "
            if choice == 1:
                degree = input(
                    "enter degree (Primary, Secondary, Higher Secondary, Graduate, Postgraduate, Doctorate, None): "
                )
                update = update + "degree=%s where id=%s"
                val = (degree, id)
            elif choice == 2:
                institution = input("enter the institution name: ")
                update = update + "institution=%s where id=%s"
                val = (institution, id)
            elif choice == 3:
                subject = input("enter the subject you are studying :- ")
                update = update + "subject=%s where id=%s"
                val = (subject, id)
            elif choice == 4:
                completion_date = input("enter the completion date (YYYY-MM-DD): ")
                update = update + "completion_date=%s where id=%s"
                val = (completion_date, id)
            elif choice == 5:
                languages_accquired = input("enter the languages accquired: ")
                update = update + "languages_accquired=%s where id=%s"
                val = (languages_accquired, id)
            cursor.execute(update, val)
            conn.commit()
            print()
            print("--" * 50)
            print(" education record is updated successfully ")
            cursor.execute("select * from education where id=%s", (id,))
            education = cursor.fetchall()
            print("education record updated is ")
            print(tabulate(education, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()
            print()
        elif choice == 3:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            id = int(input("enter the educational record id: "))
            cursor.execute("delete from education where id=%s", (id,))
            conn.commit()
            print()
            print("--" * 50)
            print(" education record is deleted successfully ")
            print("--" * 50)
            conn.close()
            print()
        elif choice == 4:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)
            id = int(input("enter the educational record id: "))
            cursor.execute("select * from education where id=%s", (id,))
            education = cursor.fetchall()
            print("eduction record is ")
            print(tabulate(education, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()
            print()
        elif choice == 5:
            break
        else:
            print("invalid choice")
            print()
            print("--" * 50)
            print()
            print()


def health_records():
    while True:
        print("\n===== HEALTH RECORDS =====")
        print()
        print("1. Add New")
        print("2. View by Person")
        print("3. Search")
        print("4. View by ID")
        print("5. Update")
        print("6. Delete")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            print("\n-- Add New Health Record --")
            id = input("Health Record ID: ")
            census_id = input("Person census record ID: ")
            blood_group = input("Blood Group: ")
            chronic_disease = input("Chronic Disease (Yes/No): ")
            disability = input("Disability (Yes/No): ")
            vaccination_status = input("Vaccination Status: ")
            insurance = input("Health Insurance (Yes/No): ")
            hospital = input("Hospital/Clinic: ")

            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            query = "INSERT INTO HEALTH ( health_id, person_id, blood_group, chronic_diseases, disabilities, vaccination_status, insurance_type, hospital) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)"
            mycursor.execute(
                query,
                (
                    id,
                    census_id,
                    blood_group,
                    chronic_disease,
                    disability,
                    vaccination_status,
                    insurance,
                    hospital,
                ),
            )
            conn.commit()
            print()
            print("--" * 50)
            print(" health record is inserted successfully ")
            mycursor.execute("select * from HEALTH where id=%s", (mycursor.lastrowid,))
            record = mycursor.fetchall()
            print("health record inserted is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "2":
            pid = input("Enter Person ID: ")
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute("SELECT * FROM health WHERE person_id = %s", (pid,))
            rows = mycursor.fetchall()
            if rows:
                print(tabulate(rows, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "3":
            term = input("Enter hospital to search: ")
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute(
                "SELECT * FROM HEALTH WHERE hospital LIKE %s", ("%" + term + "%",)
            )
            rows = mycursor.fetchall()
            if rows:
                print(tabulate(rows, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "4":
            id = input("Enter Health  ID: ")
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute("SELECT * FROM health WHERE id = %s", (id,))
            row = mycursor.fetchone()
            if row:
                print(tabulate([row], headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "5":
            id = int(input("enter the health record ID to update: "))
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute("select * from HEALTH where id=%s", (id,))
            prev = mycursor.fetchall()
            print("previous record is ")
            print(tabulate(prev, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            print("enter the no of field you want to update")
            print(
                "1=blood_group, 2=chronic_diseases, 3=disabilities, 4=vaccination, 5=hospital, 6=insurance, 7=person_id"
            )
            print()
            choice = int(input("enter the choice: "))
            update = "update HEALTH set "
            if choice == 1:
                val_input = input("enter new blood group: ")
                update = update + "blood_group=%s where id=%s"
                val = (val_input, id)
            elif choice == 2:
                val_input = input("enter new chronic diseases status (yes/no): ")
                update = update + "chronic_diseases=%s where id=%s"
                val = (val_input, id)
            elif choice == 3:
                val_input = input("enter new disabilities status (yes/no): ")
                update = update + "disabilities=%s where id=%s"
                val = (val_input, id)
            elif choice == 4:
                val_input = input("enter new vaccination status: ")
                update = update + "vaccination_status=%s where id=%s"
                val = (val_input, id)
            elif choice == 5:
                val_input = input("enter new hospital: ")
                update = update + "hospital=%s where id=%s"
                val = (val_input, id)
            elif choice == 6:
                val_input = input("enter new insurance type: ")
                update = update + "insurance_type=%s where id=%s"
                val = (val_input, id)
            elif choice == 7:
                val_input = input("enter new person ID: ")
                update = update + "person_id=%s where id=%s"
                val = (val_input, id)

            mycursor.execute(update, val)
            conn.commit()
            print()
            print("--" * 50)
            print(" health record is updated successfully ")
            mycursor.execute("select * from HEALTH where id=%s", (id,))
            record = mycursor.fetchall()
            print("health record updated is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "6":
            id = input("Enter Health  ID to delete: ")
            confirm = input("Are you sure? (yes/no): ")
            if confirm == "yes":
                conn = get_connection()
                mycursor = conn.cursor()
                mycursor.execute("DELETE FROM health WHERE id = %s", (id,))
                conn.commit()
                print("Record deleted.")
                conn.close()

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def land_records():
    while True:
        print("\n===== LAND RECORDS =====")
        print("1. Add New")
        print("2. View All")
        print("3. Search")
        print("4. View by ID")
        print("5. Update")
        print("6. Delete")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            print("\n-- Add New Land Record --")
            owner_id = input("Owner Person ID: ")
            area_type = input("Area Type (urban/rural/semi-urban): ")
            land_size = input("Land Size (in acres): ")
            land_ownership = input("Land Ownership Type (owned/leased): ")
            land_use = input("Land Use Type (agriculture/commercial/residential): ")

            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            query = "INSERT INTO LAND ( person_id, area_type, land_size, land_ownership, land_use) VALUES (%s,%s,%s,%s,%s)"
            mycursor.execute(
                query,
                (
                    owner_id,
                    area_type,
                    land_size,
                    land_ownership,
                    land_use,
                ),
            )
            conn.commit()
            print()
            print("--" * 50)
            print(" land record is inserted successfully ")
            mycursor.execute("select * from LAND where id=%s", (mycursor.lastrowid,))
            record = mycursor.fetchall()
            print("land record inserted is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "2":
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute("SELECT * FROM land")
            rows = mycursor.fetchall()
            if rows:
                print(tabulate(rows, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "3":
            term = input("Enter person_id to search: ")
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute("SELECT * FROM LAND WHERE person_id = %s", (term,))
            rows = mycursor.fetchall()
            if rows:
                print(tabulate(rows, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "4":
            id = input("Enter Land Record ID: ")
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute("SELECT * FROM land WHERE id = %s", (id,))
            row = mycursor.fetchone()
            if row:
                print(tabulate([row], headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "5":
            id = int(input("enter the land record ID to update: "))
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute("select * from LAND where id=%s", (id,))
            prev = mycursor.fetchall()
            print("previous record is ")
            print(tabulate(prev, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            print("enter the no of field you want to update")
            print("1=area_type, 2=land_size, 3=land_ownership, 4=land_use, 5=person_id")
            print()
            choice = int(input("enter the choice: "))
            update = "update LAND set "
            if choice == 1:
                val_input = input("enter new area type: ")
                update = update + "area_type=%s where id=%s"
                val = (val_input, id)
            elif choice == 2:
                val_input = input("enter new land size: ")
                update = update + "land_size=%s where id=%s"
                val = (val_input, id)
            elif choice == 3:
                val_input = input("enter new land ownership: ")
                update = update + "land_ownership=%s where id=%s"
                val = (val_input, id)
            elif choice == 4:
                val_input = input("enter new land use: ")
                update = update + "land_use=%s where id=%s"
                val = (val_input, id)
            elif choice == 5:
                val_input = input("enter new person ID: ")
                update = update + "person_id=%s where id=%s"
                val = (val_input, id)

            mycursor.execute(update, val)
            conn.commit()
            print()
            print("--" * 50)
            print(" land record is updated successfully ")
            mycursor.execute("select * from LAND where id=%s", (id,))
            record = mycursor.fetchall()
            print("land record updated is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "6":
            id = input("Enter Land Record ID to delete: ")
            confirm = input("Are you sure? (yes/no): ")
            if confirm == "yes":
                conn = get_connection()
                mycursor = conn.cursor()
                mycursor.execute("DELETE FROM land WHERE id = %s", (id,))
                conn.commit()
                print("Record deleted.")
                conn.close()

        elif choice == "0":
            break
        else:
            print("Invalid choice.")


def vehicle_records():
    while True:
        print("\n===== VEHICLE RECORDS =====")
        print("1. Add New")
        print("2. View All")
        print("3. Search")
        print("4. View by ID")
        print("5. Update")
        print("6. Delete")
        print("0. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            print("\n-- Add New Vehicle Record --")
            owner_id = input("Owner Person ID: ")
            vehicle_type = input(
                "Fuel Type (electric/petrol/diesel/cng/lpg/hybrid/other): "
            )
            age_of_vehicle = input("Age of Vehicle (in years): ")
            vehicle_maker = input("Vehicle Maker: ")
            vehicle_year = input("Vehicle Year: ")
            insurance_status = input("Insurance Status (Yes/No): ")

            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            query = "INSERT INTO vehicles (person_id, vehicle_type, age_of_vehicle, vehicle_make, vehicle_year, insurance_status) VALUES (%s,%s,%s,%s,%s,%s)"
            mycursor.execute(
                query,
                (
                    owner_id,
                    vehicle_type,
                    age_of_vehicle,
                    vehicle_maker,
                    vehicle_year,
                    insurance_status,
                ),
            )
            conn.commit()
            print()
            print("--" * 50)
            print(" vehicle record is inserted successfully ")
            mycursor.execute(
                "select * from vehicles where id=%s", (mycursor.lastrowid,)
            )
            record = mycursor.fetchall()
            print("vehicle record inserted is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "2":
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute("SELECT * FROM vehicles")
            rows = mycursor.fetchall()
            if rows:
                print(tabulate(rows, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "3":
            term = input("Enter person id to search: ")
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute("SELECT * FROM vehicles WHERE person_id = %s", (term,))
            rows = mycursor.fetchall()
            if rows:
                print(tabulate(rows, headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "4":
            id = input("Enter Vehicle Record ID: ")
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute("SELECT * FROM vehicles WHERE id = %s", (id,))
            row = mycursor.fetchone()
            if row:
                print(tabulate([row], headers="keys", tablefmt="fancy_grid"))
            else:
                print("No record found.")
            conn.close()

        elif choice == "5":
            id = int(input("enter the vehicle record ID to update: "))
            conn = get_connection()
            mycursor = conn.cursor(dictionary=True)
            mycursor.execute("select * from vehicles where id=%s", (id,))
            prev = mycursor.fetchall()
            print("previous record is ")
            print(tabulate(prev, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            print("enter the no of field you want to update")
            print("1=type, 2=age, 3=make, 4=year, 5=insurance, 6=person_id")
            print()
            choice = int(input("enter the choice: "))
            update = "update vehicles set "
            if choice == 1:
                val_input = input("enter new vehicle type: ")
                update = update + "vehicle_type=%s where id=%s"
                val = (val_input, id)
            elif choice == 2:
                val_input = input("enter new age of vehicle: ")
                update = update + "age_of_vehicle=%s where id=%s"
                val = (val_input, id)
            elif choice == 3:
                val_input = input("enter new vehicle make: ")
                update = update + "vehicle_make=%s where id=%s"
                val = (val_input, id)
            elif choice == 4:
                val_input = input("enter new vehicle year: ")
                update = update + "vehicle_year=%s where id=%s"
                val = (val_input, id)
            elif choice == 5:
                val_input = input("enter new insurance status (yes/no): ")
                update = update + "insurance_status=%s where id=%s"
                val = (val_input, id)
            elif choice == 6:
                val_input = input("enter new person ID: ")
                update = update + "person_id=%s where id=%s"
                val = (val_input, id)

            mycursor.execute(update, val)
            conn.commit()
            print()
            print("--" * 50)
            print(" vehicle record is updated successfully ")
            mycursor.execute("select * from vehicles where id=%s", (id,))
            record = mycursor.fetchall()
            print("vehicle record updated is ")
            print(tabulate(record, headers="keys", tablefmt="fancy_grid"))
            print("--" * 50)
            conn.close()

        elif choice == "6":
            id = input("Enter Vehicle Record ID to delete: ")
            confirm = input("Are you sure? (yes/no): ")
            if confirm == "yes":
                conn = get_connection()
                mycursor = conn.cursor()
                mycursor.execute("DELETE FROM vehicles WHERE id = %s", (id,))
                conn.commit()
                print("Record deleted.")
                conn.close()

        elif choice == "0":
            break
        else:
            print("Invalid choice.")
