from logInService import AuthService
from testingService import TestService
from resultsService import ResultService
from adminModel import Admin
from studentModel import Student

def admin_panel(admin):
    while True:
        admin.menu()
        choice = input(
            "Select action: "
        )
        if choice == "1":
            TestService.create_test(admin)
        
        elif choice == "2":
            ResultService.show_results()

        elif choice == "3":
            break

        else:
            print("Incorrect choice!")

def student_panel(student):
    while True:
        student.menu()
        choice = input(
            "Select action: "
        )
        if choice == "1":
            test = TestService.show_tests()
            if test:
                ResultService.pass_test(
                    student,
                    test
                )

        elif choice == "2":
            ResultService.show_results()

        elif choice == "3":
            break

        else:
            print("Incorrect choice!")

while True:
    print("\nTesting System")
    print("1. Sign up")
    print("2. Sign in")
    print("3. Exit")

    choice = input(
        "Select action: "
    ).strip()

    if choice == "1":
        AuthService.register()

    elif choice == "2":
        user = AuthService.login()
        if user:
            if isinstance(user, Admin):
                admin_panel(user)

            elif isinstance(user, Student):
                student_panel(user)

    elif choice == "3":
        print("Program completed!")
        break

    else:
        print("Incorrect choice!")