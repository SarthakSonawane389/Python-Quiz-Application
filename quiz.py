import json
from question import Question
from utils import save_score


class Quiz:
    def __init__(self, username, difficulty):
        self.username = username
        self.difficulty = difficulty
        self.questions = []
        self.score = 0

    def load_questions(self):
        with open("data/questions.json", "r") as file:
            data = json.load(file)

        for q in data:
            if q["difficulty"] == self.difficulty:
                self.questions.append(
                    Question(q["question"], q["options"], q["answer"], q["difficulty"])
                )

    def start(self):
        print(f"\nStarting quiz for {self.username}...\n")

        for q in self.questions:
            q.display()
            try:
                user_input = int(input("Enter your answer (1-4): "))
                if q.check_answer(user_input):
                    print("✅ Correct!")
                    self.score += 1
                else:
                    print("❌ Wrong!")
            except ValueError:
                print("⚠ Invalid input! Skipping...")

        print(f"\n🎯 Final Score: {self.score}/{len(self.questions)}")
        save_score(self.username, self.score)