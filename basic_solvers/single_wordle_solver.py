import math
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

def solve_wordle(word_list):
    attempts = 0
    answer = random.choice(secret_list)

    print("----------- Wordle Solver -----------")
    print(f'Current answer: "{answer}", word list length: {len(word_list)}\n')
    while attempts < max_attempts and len(word_list) > 0:
        guess = random.choice(word_list)  # This method chooses random word as guess
        attempts += 1

        feedback = get_feedback(guess, answer)
        print(f"Attempt {attempts}: {guess} = {''.join(feedback)}")

        if guess == answer:
            print(f"Solved in {attempts} attempts!")
            break

        word_list = filter_words(word_list, guess, feedback)  # Removes invalid words
        print(f"Remaining words: {len(word_list)}")
    else:
        print("Failed to solve!")


# ----------- Parameters ------------
current_list = secret_list
max_attempts = 6

solve_wordle(current_list)
