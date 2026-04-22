
list_of_courses = ["Math", "Physics", "Computer Science", "Biology", "Chemistry",
                "Statistics", "English", "Economics", "History", "Philosophy",
                "Sociology", "Political Science", "Geography", "Psychology", "Art",
                "Music", "Engineering", "Law", "Medicine", "Business"
                
                ]

student_information = {}


def add_student(username, name, age, city, zip_code, courses):

    if username in student_information:
        return "Username already exists. Please choose a different username."
    
    if not courses:
        return "Courses cannot be empty. Please provide at least one course."
    
    if not username.strip():
        return "Username cannot be empty. Please provide a valid username."

    student_information[username] = {
        "name": name,
        "age": age,
        "courses": courses,
        "address": {
            "city": city,
            "zip_code": zip_code
        }
    }
    return "Student added successfully."

def display_student_information(username):
    if username in student_information:
        print(f"Name: {student_information[username]['name']}")
        print(f"Age: {student_information[username]['age']}")
        print(f"City: {student_information[username]['address']['city']}")
        print(f"Zip Code: {student_information[username]['address']['zip_code']}")
        print("Courses:")
        for course in student_information[username]['courses']:
            print(f"- {course}")
    else:
        print("Student not found.")

def view_courses():
    print("Available Courses:")
    for course in list_of_courses:
        print(f"- {course}")

def add_course(course):
    if course in list_of_courses:
        return "Course already exists. Please choose a different course."
    
    if not course.strip():
        return "Course name cannot be empty. Please provide a valid course name."

    list_of_courses.append(course)
    return "Course added successfully."

def get_student_information(username):
    if username in student_information:
        return student_information[username]
    else:
        return "Student not found."
    
def get_courses():
    return list_of_courses

def remove_course(course):
    if course in list_of_courses:
        list_of_courses.remove(course)
        return "Course removed successfully."
    else:
        return "Course not found. Please provide a valid course name."
    

def update_course(username, old_course, new_course):
    if username in student_information:
        if old_course in student_information[username]['courses']:
            student_information[username]['courses'].remove(old_course)
            student_information[username]['courses'].append(new_course)
            return "Course updated successfully."
        else:
            return "Old course not found."
    else:
        return "Student not found."
    

def update_student_information(username, name=None, age=None, city=None, zip_code=None):
    if username in student_information:
        if name:
            student_information[username]['name'] = name
        if age:
            student_information[username]['age'] = age
        if city:
            student_information[username]['address']['city'] = city
        if zip_code:
            student_information[username]['address']['zip_code'] = zip_code
        return "Student information updated successfully."
    else:
        return "Student not found."


def total_students():
    return len(student_information)




def main():
    print ("Welcome To Bright Future University")
    while True:
        print("\nMenu:")
        print("1. Add Student")
        print("2. Display Student Information")
        print("3. View Courses")
        print("4. Add Course")
        print("5. Total Students")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            username = input("Enter username: ")
            name = input("Enter name: ")
            age = int(input("Enter age: "))
            city = input("Enter city: ")
            zip_code = input("Enter zip code: ")
            courses = input("Enter courses (comma separated): ").split(',')

            result = add_student(username, name, age, city, zip_code, courses)
            print(result)


        elif choice == '2':
            username = input("Enter username: ")
            display_student_information(username)

        elif choice == '3':
            view_courses()

        elif choice == '4':
            course = input("Enter course name: ")
            result = add_course(course)
            print(result)

        elif choice == '5':
            print(f"Total Students: {total_students()}")

        elif choice == '6':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


main()