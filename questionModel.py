class Question:
    def __init__(self, text, options, correct_answer):
        self.text = text
        self.options = options
        self.correct_answer = correct_answer

    def to_dict(self):
        return {
            "text": self.text,
            "options": self.options,
            "correct_answer": self.correct_answer
        }