import json


# تحميل بيانات الطلاب

def load_students():
    try:
        with open("students.json", "r") as file:
            return json.load(file)
    except:
        return []


# حفظ بيانات الطلاب

def save_students(students):
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


# التحقق من وجود ID

def is_id_exists(students, student_id):
    for s in students:
        if s["id"] == student_id:
            return True
    return False


# إضافة طالب

def add_student(students):
    name = input("Enter student name: ").strip()
    age = input("Enter student age: ").strip()
    student_id = input("Enter student ID: ").strip()

    # Validation
    if not name:
        print("⚠️ Name cannot be empty.")
        return

    if not age.isdigit():
        print("⚠️ Age must be a number.")
        return

    if not student_id:
        print("⚠️ ID cannot be empty.")
        return

    if is_id_exists(students, student_id):
        print("❌ Student ID already exists.")
        return

    students.append({
        "id": student_id,
        "name": name,
        "age": int(age)
    })

    save_students(students)
    print("✅ Student added successfully.")


# عرض الطلاب

def show_students(students):
    if not students:
        print("⚠️ No students found.")
        return

    print("\n--- Students List ---")
    for s in students:
        print(f"ID: {s['id']} | Name: {s['name']} | Age: {s['age']}")


# البحث عن طالب

def search_student(students):
    search_id = input("Enter student ID to search: ").strip()

    for s in students:
        if s["id"] == search_id:
            print("\n🎯 Student Found:")
            print(f"ID: {s['id']} | Name: {s['name']} | Age: {s['age']}")
            return

    print("❌ Student not found.")


# حذف طالب

def delete_student(students):
    delete_id = input("Enter student ID to delete: ").strip()

    for s in students:
        if s["id"] == delete_id:
            students.remove(s)
            save_students(students)
            print("🗑️ Student deleted successfully.")
            return

    print("❌ Student not found.")


# القائمة الرئيسية

def main():
    students = load_students()

    while True:
        print("\n===============================")
        print(" Student Management System ")
        print("===============================")
        print("1. Add Student")
        print("2. Show Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Please try again.")

# تشغيل البرنامج
main()
