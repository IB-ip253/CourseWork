from userModel import User

class Student(User):
    def menu(self):
        print("\nStudent menu")
        print("1. Pass the test")
        print("2. View results")
        print("3. Exit")