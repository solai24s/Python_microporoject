import json
import os

# ensure data folder exists
os.makedirs("data", exist_ok=True)

def save_data(students):
    with open("data/students.txt", "w") as file:
        json.dump(students, file, indent=4)

def main():
    try:
        with open("data/students.txt", "r") as file:
            students = json.load(file)
    except FileNotFoundError:
        students = []

    while True:
        print("\n===== STUDENT RECORD SYSTEM =====")
        print("1. Add Record")
        print("2. Search Record")
        print("3. Update Record")
        print("4. Exit")
        
        choice = input("Select an option (1-4): ")  

        if choice == '1':
            print("\n--- Enter New Student Details ---")
            sid = input("Student ID: ")
            name = input("Full Name: ")
            age = input("Age: ")
            
            print("Gender: 1. Male | 2. Female | 3. Rather not say")
            g_choice = input("Select Gender (1-3): ")
            if g_choice == '1':
                gender = "Male"
            elif g_choice == '2':
                gender = "Female"
            else:
                gender = "Rather not say"
                
            phone = input("Phone Number: ")
            grade = input("Academic Grade/Marks: ")
        
            students.append({
                "id": sid, 
                "name": name, 
                "age": age, 
                "gender": gender, 
                "phone": phone, 
                "grade": grade
            })

            save_data(students)
            print("\n>> Record added successfully!")

        elif choice == '2':
            print("\n--- Search Student Records ---")
            search_id = input("Enter Student ID to find: ")
            found = False

            for s in students:
                if s["id"] == search_id:
                    print(f"\n[ RECORD FOUND ]")
                    print(f"ID: {s['id']}")
                    print(f"Name: {s['name']} ({s['gender']}, Age: {s['age']})")
                    print(f"Phone: {s['phone']}")
                    print(f"Current Grade: {s['grade']}")
                    found = True
                    break

            if not found:
                print(">> Error: Student ID not found.")

        elif choice == '3':
            print("\n--- Update Student Records ---")
            up_id = input("Enter Student ID to update: ")
            found = False

            for s in students:
                if s["id"] == up_id:
                    print(f"Updating data for: {s['name']}")
                    s["name"] = input(f"New Name (Current: {s['name']}): ") or s["name"]
                    s["age"] = input(f"New Age (Current: {s['age']}): ") or s["age"]
                    s["phone"] = input(f"New Phone (Current: {s['phone']}): ") or s["phone"]
                    s["grade"] = input(f"New Grade (Current: {s['grade']}): ") or s["grade"]

                    save_data(students)
                    print(">> Record updated successfully.")
                    found = True
                    break

            if not found:
                print(">> Error: Student ID not found.")

        elif choice == '4':
            print("Exiting system. Goodbye!")
            break
        
        else:
            print("Invalid selection. Please choose 1-4.")

if __name__ == "__main__":
    main()