class Question:
    def __init__(self, question, options, answer, difficulty):
        self.question = question
        self.options = options
        self.answer = answer
        self.difficulty = difficulty

    def display(self):
        print("\n" + self.question)
        for i, option in enumerate(self.options, 1):
            print(f"{i}. {option}")

    def check_answer(self, user_choice):
        try:
            return self.options[user_choice - 1] == self.answer
        except:
            return False