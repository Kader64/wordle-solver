import random

with open("../words/secret-words.txt") as f:
    secret_list = [w.strip() for w in f if len(w.strip()) == 5]

with open("../words/valid-wordle-words.txt") as f:
    full_list = [w.strip() for w in f if len(w.strip()) == 5]

def get_feedback(guess, answer):
    feedback = []
    for i in range(len(guess)):
        if guess[i] == answer[i]:
            feedback.append("G")  # Green
        elif guess[i] in answer:
            feedback.append("Y")  # Yellow
        else:
            feedback.append("_")  # Gray
    return feedback

def filter_words(word_list, guess, feedback):
    new_list = []
    for word in word_list:
        valid = True
        for i in range(len(feedback)):
            fb = feedback[i]

            if fb == "G" and word[i] != guess[i]:
                valid = False
            elif fb == "Y" and (guess[i] not in word or word[i] == guess[i]):
                valid = False
            elif fb == "_" and guess[i] in word:
                valid = False

        if valid:
            new_list.append(word)

    return new_list

def solve_wordle(word_list, answer, i):
    attempts = 0

    while attempts < max_attempts and len(word_list) > 0:
        guess = random.choice(word_list)  # This method chooses random word as guess
        attempts += 1
        feedback = get_feedback(guess, answer)
        if guess == answer:
            print(f"Wordle {i} solved!")
            return True

        word_list = filter_words(word_list, guess, feedback)  # Removes invalid words
    else:
        print(f"FAILED-----")
        return False


def solve_multi_wordle(max_games, word_list):
    i = 0
    solved = 0
    while i < max_games:
        answer = random.choice(secret_list)
        if solve_wordle(word_list, answer, i):
            solved += 1
        i += 1

    print("-------------- Result: --------------")
    print(f"Succesfully solved {solved} games, failed: {max_games - solved}")
    print(f"Winrate {solved / max_games * 100}%")


# ----------- Parameters ------------
numberOfGames = 1000
current_list = full_list
max_attempts = 6

solve_multi_wordle(numberOfGames, current_list)
