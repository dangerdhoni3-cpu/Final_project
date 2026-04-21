
class student:
    def __init__(self,roll,name,age):
        self.roll=roll
        self.name=name
        self.age=age

students = []

def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    students.append({"roll": roll, "name": name, "age": age})
    print(" Student added successfully!\n")

def view_students():
    if not students:
        print(" No student records found.\n")
        return
    print("\n--- Student List ---")
    for s in students:
        print(f"Roll: {s['roll']}, Name: {s['name']}, Age: {s['age']}")
    print()

def update_student():
    roll = input("Enter Roll Number to update: ")
    for s in students:
        if s["roll"] == roll:
            s["name"] = input("Enter new name: ")
            s["age"] = input("Enter new age: ")
            print(" Student updated successfully!\n")
            return
    print(" Student not found.\n")
def delete_student():
    roll = input("Enter Roll Number to delete: ")
    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print(" Student deleted successfully!\n")
            return
    print(" Student not found.\n")
def main():
    while True:
        print("===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            update_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            print(" Exiting program...")
            break
        else:
            print("Invalid choice. Try again.\n")
main()
