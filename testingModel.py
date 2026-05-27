class Test:
    def __init__(self, title):
        self.title = title
        self.questions = []

    def add_question(self, question):
        self.questions.append(question)

    def to_dict(self):
        return {
            "title": self.title,
            "questions": [question.to_dict() for question in self.questions]
        }