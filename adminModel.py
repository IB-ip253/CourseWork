from userModel import User

class Admin(User):
    def menu(self):
        print("\nAdministrator menu")
        print("1. Create a test")
        print("2. View results")
        print("3. Exit")