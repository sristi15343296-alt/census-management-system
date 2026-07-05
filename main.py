from databases import createdatabase, create_table
from analytics import analytics
from reports import reports
from census import (
    person_records,
    household_records,
    birth_records,
    death_records,
    migration_records,
    employment_records,
    education,
    health_records,
    land_records,
    vehicle_records,
)
createdatabase()
create_table()
def menu():
    while True:
        print()
        print("————" * 20)
        print("CENSUS MANAGEMENT SYSTEM")
        print("MAIN MENU")
        print("————" * 20)
        print()
        print("1. PERSON RECORDS")
        print("2. HOUSEHOLD RECORDS")
        print("3. BIRTH RECORDS")
        print("4. DEATH RECORDS")
        print("5. MIGRATION RECORDS")
        print("6. EMPLOYMENT RECORDS")
        print("7. EDUCATION RECORDS")
        print("8. HEALTH RECORDS")
        print("9. LAND RECORDS")
        print("10. VEHICLE RECORDS")
        print("11. ANALYTICS")
        print("12. REPORTS")
        print("13. EXIT")
        print("————" * 20)
        print()
        choice = int(input("ENTER YOUR CHOICE: "))
        if choice == 1:
            person_records()
        elif choice == 2:
            household_records()
        elif choice == 3:
            birth_records()
        elif choice == 4:
            death_records()
        elif choice == 5:
            migration_records()
        elif choice == 6:
            employment_records()
        elif choice == 7:
            education()
        elif choice == 8:
            health_records()
        elif choice == 9:
            land_records()
        elif choice == 10:
            vehicle_records()
        elif choice == 11:
            analytics()
        elif choice == 12:
            reports()
        elif choice == 13:
            break
        else:
            print("INVALID CHOICE")
menu()
