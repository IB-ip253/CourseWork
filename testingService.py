from testingModel import Test
from questionModel import Question
from fileManager import FileManager

class TestService:
    TESTS_FILE = "testingPlatform/db/questions.json"
    @classmethod
    def create_test(cls, user):
        if user.__class__.__name__ != 'Admin':
            print("Only the administrator can create tests!")
            return
        title = input("Enter the test name: ")
        test = Test(title)
        question_count = int(input("How many questions to add?: "))

        for i in range(question_count):
            print(f"\nQuestion {i + 1}")
            text = input("Question text: ")

            options = []
            for j in range(4):
                option = input(f"Option {j + 1}: ")
                options.append(option)

            correct_answer = int(input("Correct asnwer number: "))

            question = Question(text, options, correct_answer)
            test.add_question(question)

        tests = FileManager.load_data(cls.TESTS_FILE)
        tests.append(test.to_dict())

        FileManager.save_data(cls.TESTS_FILE, tests)
        print("The test was successfully created!")

    @classmethod
    def show_tests(cls):
        tests = FileManager.load_data(cls.TESTS_FILE)

        if not tests:
            print("There are no tests!")
            return None

        print("\nAvailable tests:")

        for index, test in enumerate(tests, start=1):
            print(f"{index}. {test["title"]}")

        choice = int(input("Choose a test: ")) - 1

        return tests[choice]