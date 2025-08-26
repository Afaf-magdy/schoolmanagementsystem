students = {}
teachers = {}
grades = {}
attendance = {}
admin_system = {}
teacher_count = 1

# main menu
def main_menu():
    print("School Management System")
    print("1 - Student Management")
    print("2 - Teacher Management")
    print("3 - Grades Management")
    print("4 - Attendance Management")
    print("5 - Admin System")
    print("0 - Exit")

    choice = input("Enter your choice: ")
    return choice
# students management
def student_management():
    print("Student Management:")
    print("1 - Add Student")
    print("2 - Show Students")
    print("3 - Edit Student")
    print("4 - Delete Student")
    print("5 - Return to Main Menu")
    
    choice = input("Enter your choice: ")
    return choice

# add student
def add_student():
    while True:
        students_id = input("Enter student ID: ")
        if students_id in students:
            print("Student already exists, please enter a different ID")
        else:
            break
    student = {
        "name": input("Enter student name: "),
        "age": input("Enter student age: "),
        "class": input("Enter student class: "),
        "gender": input("Enter student gender: "),
        "address": input("Enter student address: "),
    }
    students[students_id] = student
    print("Student added successfully")

# show data form
def show_student():
    if not students:
        print(" No students found")
    else:
        print(" Student List:")
        for id, data in students.items():
            print(f"ID: {id}")
            for key, value in data.items():
                print(f"{key}: {value}")

# edit_student
def edit_student():
    students_id = input("Enter student ID to edit: ")
    if students_id not in students:
        print("Student not found")
        return
    
    student = students[students_id]
    print(" Edit Student:")
    print("1 - Name")
    print("2 - Age")
    print("3 - Class")
    print("4 - Gender")
    print("5 - Address")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        student["name"] = input("Enter new name: ")
    elif choice == "2":
        student["age"] = input("Enter new age: ")
    elif choice == "3":
        student["class"] = input("Enter new class: ")
    elif choice == "4":
        student["gender"] = input("Enter new gender: ")
    elif choice == "5":
        student["address"] = input("Enter new address: ")
    else:
        print("Invalid choice")
        return
    
    print(" Student updated successfully")

# delete student
def delete_student():
    student_id = input("Enter the student ID you want to delete: ")
    if student_id in students:
        del students[student_id]
        print("Student has been deleted successfully")
    else:
        print(" Student not found")

# teachers_management
def teacher_management():
    print(" Teacher Management:")
    print("1 - Add Teacher")
    print("2 - Show Teachers")
    print("3 - Edit Teacher")
    print("4 - Delete Teacher")
    print("5 - Return to Main Menu")
    
    choice = input("Enter your choice: ")
    return choice

# add teachers
def add_teachers():
    global teacher_count
    
    teacher = {
        "name": input("Enter teacher name: "),
        "subject": input("Enter subject: "),
        "phone_number": input("Enter phone number: "),
        "rank": input("Enter rank: "),
        "salary": input("Enter salary: ")
    }
    
    teachers[teacher_count] = teacher
    print(f"Teacher added successfully with ID: {teacher_count}")
    teacher_count += 1

# show teachers
def show_teachers():
    if not teachers:
        print(" No teachers found")
    else:
        print("Teacher List:")
        for id, data in teachers.items():
            print(f"ID: {id}")
            print(f"Name: {data['name']}")
            print(f"Subject: {data['subject']}")
            print(f"Phone: {data['phone_number']}")
            print(f"Rank: {data['rank']}")
            print(f"Salary: {data['salary']}")

# edit teachers
def edit_teachers():
    teacher_id = int(input("Enter teacher ID: "))
    if teacher_id not in teachers:
        print("Teacher not found")
        return
    
    teacher = teachers[teacher_id]
    print(" Edit Teacher:")
    print("1 - Name")
    print("2 - Subject")
    print("3 - Phone Number")
    print("4 - Rank")
    print("5 - Salary")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        teacher["name"] = input("Enter new name: ")
    elif choice == "2":
        teacher["subject"] = input("Enter new subject: ")
    elif choice == "3":
        teacher["phone_number"] = input("Enter new phone number: ")
    elif choice == "4":
        teacher["rank"] = input("Enter new rank: ")
    elif choice == "5":
        teacher["salary"] = input("Enter new salary: ")
    else:
        print("Invalid choice")
        return
    
    print("Teacher updated successfully")

# delete Teacher
def delete_Teacher():
    teacher_id = int(input("Enter teacher ID: "))
    if teacher_id in teachers:
        del teachers[teacher_id]
        print("Teacher deleted successfully")
    else:
        print(" Teacher not found")

# grade management
def grade_management():
    print(" Grade Management:")
    print("1 - Add Grade")
    print("2 - Show Grades")
    print("3 - Return to Main Menu")
    
    choice = input("Enter your choice: ")
    return choice

# add grade
def add_grade():
    student_id = input("Enter student ID: ")
    if student_id not in students:
        print(" Student not found")
        return
    
    subject = input("Enter subject: ")
    exam_type = input("Enter type of exam (quiz/midterm/final): ")
    grade = float(input("Enter grade: "))
    max_grade = float(input("Enter max grade: "))

    if student_id not in grades:
        grades[student_id] = {}
    
    if subject not in grades[student_id]:
        grades[student_id][subject] = {}
    
    grades[student_id][subject][exam_type] = {
        "grade": grade,
        "max_grade": max_grade,
        "percentage": (grade / max_grade) * 100
    }
    
    print(" Grade added successfully")

# show grade
def show_grades():
    student_id = input("Enter student ID: ")
    if student_id not in grades:
        print(" No grades found for this student")
        return
    
    print(f"\Grades for Student: {students[student_id]['name']}")
    for subject, exams in grades[student_id].items():
        print(f" Subject: {subject}")
        for exam_type, data in exams.items():
            print(f"   {exam_type}: {data['grade']}/{data['max_grade']} ({data['percentage']:.1f}%)")

# attendance management
def attendance_management():
    print(" Attendance Management:")
    print("1 - Mark Attendance")
    print("2 - Show Attendance")
    print("3 - Return to Main Menu")
    
    choice = input("Enter your choice: ")
    return choice
#mark attendance
def mark_attendance():
    student_id = input("Enter student ID: ")
    if student_id not in students:
        print("❌ Student not found")
        return
    
    date = input("Enter date (YYYY-MM-DD): ")
    status = input("Attendance (present/absent): ").lower()
    
    if student_id not in attendance:
        attendance[student_id] = {}
    
    attendance[student_id][date] = status
    print("✅ Attendance marked successfully")
#show attendance
def show_attendance():
    student_id = input("Enter student ID: ")
    if student_id not in attendance:
        print(" No attendance record found")
        return
    
    print(f" Attendance for {students[student_id]['name']}:")
    for date, status in attendance[student_id].items():
        print(f"{date}: {status}")

# admin management
def admin_management():
    print(" Admini System:")
    print("1 - Add Admin Staff")
    print("2 - Show Admini Staff")
    print("3 - Edit Staff Member")
    print("4 - Delete Staff Member")
    print("5 - General Statistics")
    print("6 - Return to Main Menu")
    
    choice = input("Enter your choice: ")
    return choice

def add_admin_staff():
    staff_id = input("Enter staff ID: ")
    
    staff = {
        "name": input("Enter staff name: "),
        "position": input("Enter position: "),
        "department": input("Enter department: "),
        "phone": input("Enter phone number: "),
        "salary": input("Enter salary: ")
    }
    
    admin_system[staff_id] = staff
    print("Staff member added successfully")
#show admin staff
def show_admin_staff():
    if not admin_system:
        print("No administrative staff found")
    else:
        print(" Administrative Staff List:")
        for id, data in admin_system.items():
            print(f"\nStaff ID: {id}")
            print(f"Name: {data['name']}")
            print(f"Position: {data['position']}")
            print(f"Department: {data['department']}")
            print(f"Phone: {data['phone']}")
            print(f"Salary: {data['salary']}")
#edit admin 
def edit_admin_staff():
    staff_id = input("Enter staff ID to edit: ")
    if staff_id not in admin_system:
        print("Staff member not found")
        return
    
    staff = admin_system[staff_id]
    print(" Edit Staff Member:")
    print("1 - Name")
    print("2 - Position")
    print("3 - Department")
    print("4 - Phone")
    print("5 - Salary")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        staff["name"] = input("Enter new name: ")
    elif choice == "2":
        staff["position"] = input("Enter new position: ")
    elif choice == "3":
        staff["department"] = input("Enter new department: ")
    elif choice == "4":
        staff["phone"] = input("Enter new phone: ")
    elif choice == "5":
        staff["salary"] = input("Enter new salary: ")
    else:
        print("Invalid choice")
        return
    
    print("Staff member updated successfully")
#delete admin
def delete_admin_staff():
    staff_id = input("Enter staff ID to delete: ")
    if staff_id in admin_system:
        del admin_system[staff_id]
        print("Staff member deleted successfully")
    else:
        print("Staff member not found")

def show_statistics():
    print(" General Statistics:")
    print(f"Number of Students: {len(students)}")
    print(f"Number of Teachers: {len(teachers)}")
    print(f"Number of Administrative Staff: {len(admin_system)}")
    
    if students:
        classes = set(student['class'] for student in students.values())
        print(f"Number of Classes: {len(classes)}")

# Main program loop
while True:
    main_choice = main_menu()
    
    if main_choice == "1":
        while True:
            student_choice = student_management()
            if student_choice == "1":
                add_student()
            elif student_choice == "2":
                show_student()
            elif student_choice == "3":
                edit_student()
            elif student_choice == "4":
                delete_student()
            elif student_choice == "5":
                break
            else:
                print("Invalid choice in student menu")
    
    elif main_choice == "2":
        while True:
            teacher_choice = teacher_management()
            if teacher_choice == "1":
                add_teachers()
            elif teacher_choice == "2":
                show_teachers()
            elif teacher_choice == "3":
                edit_teachers()
            elif teacher_choice == "4":
                delete_Teacher()
            elif teacher_choice == "5":
                break
            else:
                print("Invalid choice in teacher menu")
    
    elif main_choice == "3":
        while True:
            grade_choice = grade_management()
            if grade_choice == "1":
                add_grade()
            elif grade_choice == "2":
                show_grades()
            elif grade_choice == "3":
                break
            else:
                print("Invalid choice in grades menu")
    
    elif main_choice == "4":
        while True:
            attendance_choice = attendance_management()
            if attendance_choice == "1":
                mark_attendance()
            elif attendance_choice == "2":
                show_attendance()
            elif attendance_choice == "3":
                break
            else:
                print(" Invalid choice in attendance menu")
    
    elif main_choice == "5":
        while True:
            admin_choice = admin_management()
            if admin_choice == "1":
                add_admin_staff()
            elif admin_choice == "2":
                show_admin_staff()
            elif admin_choice == "3":
                edit_admin_staff()
            elif admin_choice == "4":
                delete_admin_staff()
            elif admin_choice == "5":
                show_statistics()
            elif admin_choice == "6":
                break
            else:
                print(" Invalid choice in admin menu")
    
    elif main_choice == "0":
        print(" exit system")
        break
    
    else:
        print("Invalid choice in main menu")