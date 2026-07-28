import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
matric TEXT,
email TEXT,
department TEXT,
age INTEGER,
faculty TEXT
)
""")

conn.commit()

while True:

    print("\n===== STUDENT RECORD =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    
    if choice == "1":
        matric = input("Enter Matric Number: ")
        email = input("Enter Email: ")
        department = input("Enter Department: ")
        age = input("Enter Age: ")
        faculty = input("Enter Faculty: ")

        cursor.execute(
            "INSERT INTO students VALUES (?, ?, ?, ?, ?)",
            (matric, email, department, age, faculty)
        )

        conn.commit()
        print("Student added successfully.")

    
    elif choice == "2":
        cursor.execute("SELECT * FROM students")
        records = cursor.fetchall()

        for row in records:
            print("-----------------------")
            print("Matric:", row[0])
            print("Email:", row[1])
            print("Department:", row[2])
            print("Age:", row[3])
            print("Faculty:", row[4])

    
    elif choice == "3":
        matric = input("Enter Matric Number to update: ")
        new_email = input("New Email: ")

        cursor.execute(
            "UPDATE students SET email=? WHERE matric=?",
            (new_email, matric)
        )

        conn.commit()
        print("Student updated.")

    
    elif choice == "4":
        matric = input("Enter Matric Number to delete: ")

        cursor.execute(
            "DELETE FROM students WHERE matric=?",
            (matric,)
        )

        conn.commit()
        print("Student deleted.")

    
    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")

conn.close()