from fileManager import FileManager

class ResultService:
    RESULTS_FILE = "testingPlatform/db/results.json"
    @classmethod
    def pass_test(cls, user, test):
        score = 0
        questions = test["questions"]

        for question in questions:
            print(f"\n{question["text"]}")
            for index, option in enumerate(question["options"], start=1):
                print(f'{index}. {option}')

            answer = int(input("Enter your answer: "))
            if answer == question["correct_answer"]:
                score += 1

        result = {
            "username": user.username,
            "test_title": test["title"],
            "score": score,
            "total": len(questions)
        }

        results = FileManager.load_data(cls.RESULTS_FILE)
        results.append(result)

        FileManager.save_data(cls.RESULTS_FILE, results)

        print(f"\nYour score: {score}/{len(questions)}")

    @classmethod
    def show_results(cls):
        results = FileManager.load_data(cls.RESULTS_FILE)
        if not results:
            print("There are no tests!")
            return

        print("\nTest results:")
        for result in results:
            print(
                f"User: {result["username"]} | "
                f"Test: {result["test_title"]} | "
                f"Result: {result["score"]}/{result["total"]}"
            )