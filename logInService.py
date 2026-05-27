from adminModel import Admin
from studentModel import Student
from fileManager import FileManager


class AuthService:
    USERS_FILE = "testingPlatform/db/users.json"

    @classmethod
    def register(cls):
        username = input("Login: ")
        password = input("Password: ")
        role = input("Enter your role: (admin/student): ")

        users = FileManager.load_data(cls.USERS_FILE)

        for user in users:
            if user["username"] == username:
                print("This user already exists!")
                return None

        users.append({
            "username": username,
            "password": password,
            "role": role
        })

        FileManager.save_data(cls.USERS_FILE, users)

        print("The registration was successful!")

    @classmethod
    def login(cls):
        username = input("Your login: ")
        password = input("Your password: ")

        users = FileManager.load_data(cls.USERS_FILE)

        for user in users:
            if user["username"] == username and user["password"] == password:
                if user["role"] == "admin":
                    return Admin(username, password)
                return Student(username, password)

        print("Incorrect login/password!")
        return None