def save_score(username, score):
    with open("scores.txt", "a") as file:
        file.write(f"{username}: {score}\n")