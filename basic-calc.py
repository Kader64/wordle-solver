secret_words_path = "words/secret-words.txt"
valid_words_path = "words/valid-wordle-words.txt"

def count_words(input_path):
    line_count = 0
    with open(input_path, 'r', encoding='utf-8') as f:
        for line in f:
            line_count += 1
    return line_count


print(f"(Secret Database) Number of words: {count_words(secret_words_path)}")
print(f"(Official Database) Number of words: {count_words(valid_words_path)}")
