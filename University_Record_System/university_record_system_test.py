from unittest import TestCase
from school_record_system import add_student, add_course, display_student_information, get_student_information, get_courses, view_courses, update_course, remove_course, update_student_information, total_students

class TestSchoolRecordSystem(TestCase):
    def setUp(self):
        global student_information, list_of_courses
        student_information = {}
        list_of_courses = []
    
    def test_add_student(self):
        result = add_student("john_doe", "John Doe", 20, "New York", "10001", ["Math", "Science"])
        self.assertEqual(result, "Student added successfully.")

    
    def test_add_course(self):
        result = add_course("Math")
        self.assertEqual(result, "Course added successfully.")

    
    def test_view_courses(self):
        add_course("Math")
        add_course("Science")
        view_courses()
    
    # def test_get_student_information(self):
    #     add_student("john_doe", "John Doe", 20, "New York", "10001", ["Math", "Science"])
    #     info = get_student_information("john_doe")
    #     self.assertEqual(info['name'], "John Doe")
    
    # def test_get_courses(self):
    #     add_course("Math")
    #     add_course("Science")
    #     courses = get_courses()
    #     self.assertIn("Math", courses)
    #     self.assertIn("Science", courses)
    
    # def test_remove_course(self):
    #     add_course("Math")
    #     result = remove_course("Math")
    #     self.assertEqual(result, "Course removed successfully.")
    #     self.assertNotIn("Math", list_of_courses)
    
    # def test_update_course(self):
    #     add_student("john_doe", "John Doe", 20, "New York", "10001", ["Math"])
    #     result = update_course("john_doe", "Math", "Science")
    #     self.assertEqual(result, "Course updated successfully.")
    
    # def test_update_student_information(self):
    #     add_student("john_doe", "John Doe", 20, "New York", "10001", ["Math"])
    #     result = update_student_information("john_doe", name="Jonathan Doe")
    #     self.assertEqual(result, "Student information updated successfully.")
    #     info = get_student_information("john_doe")
    #     self.assertEqual(info['name'], "Jonathan Doe")