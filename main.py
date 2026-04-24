from quiz import Quiz


def get_difficulty():
    print("Choose difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Enter choice: ")

    mapping = {
        "1": "easy",
        "2": "medium",
        "3": "hard"
    }

    return mapping.get(choice, "easy")


def main():
    print("🎮 Welcome to Quiz App")

    username = input("Enter your name: ")
    difficulty = get_difficulty()

    quiz = Quiz(username, difficulty)
    quiz.load_questions()
    quiz.start()


if __name__ == "__main__":
    main()