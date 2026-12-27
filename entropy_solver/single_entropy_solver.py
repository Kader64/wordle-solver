import math
import random
import time
from collections import defaultdict

with open("../words/secret-words.txt") as f:
    SECRET_LIST = [w.strip() for w in f if len(w.strip()) == 5]

with open("../words/valid-wordle-words.txt") as f:
    FULL_LIST = [w.strip() for w in f if len(w.strip()) == 5]


POW3 = [3**i for i in range(5)]
feedback_cache = {}

def get_feedback_list(guess: str, answer: str):
    """
    Return Wordle feedback as list of 'G','Y','_' (for printing/logging).
    Correct handling of repeated letters is implemented below.
    """
    fb = ["_"] * 5
    answer_chars = list(answer)

    # First pass: greens
    for i in range(5):
        if guess[i] == answer[i]:
            fb[i] = "G"
            answer_chars[i] = None  # mark used

    # Second pass: yellows (respect remaining counts)
    for i in range(5):
        if fb[i] == "_":
            gch = guess[i]
            # if letter appears in remaining answer_chars -> yellow
            if gch in answer_chars:
                fb[i] = "Y"
                answer_chars[answer_chars.index(gch)] = None

    return fb


def feedback_to_int_from_list(fb_list):
    """Convert ['G','_','Y',...] to int encoding."""
    val = 0
    for i, ch in enumerate(fb_list):
        if ch == "_":
            code = 0
        elif ch == "Y":
            code = 1
        else:  # 'G'
            code = 2
        val += code * POW3[i]
    return val


def fast_feedback_int(guess: str, secret: str):
    """
    Return integer-encoded feedback for (guess, secret).
    Cached for speed.
    """
    key = (guess, secret)
    if key in feedback_cache:
        return feedback_cache[key]

    fb_list = get_feedback_list(guess, secret)
    pat = feedback_to_int_from_list(fb_list)
    feedback_cache[key] = pat
    return pat


def int_to_feedback_str(pat_int):
    """
    For human display: convert int pattern back to string like 'G_Y__'.
    Not used in inner loops, only for printing.
    """
    inv = []
    for i in range(5):
        code = (pat_int // POW3[i]) % 3
        inv.append("_" if code == 0 else ("Y" if code == 1 else "G"))
    return "".join(inv)


def filter_words_by_feedback(candidates, guess, observed_pat_int):
    """Return list of words from candidates consistent with (guess -> observed_pat_int)."""
    new_list = []
    for word in candidates:
        if fast_feedback_int(guess, word) == observed_pat_int:
            new_list.append(word)
    return new_list

def pick_best_entropy_guess(candidates, all_guesses, prefer_candidates=True):
    best_guess = None
    best_entropy = -1.0
    if len(candidates) > 2000:
        search_space = all_guesses
    else:
        search_space = candidates

    total = len(candidates)
    inv_total = 1.0 / total

    fast_fb = fast_feedback_int
    pow_range = range 

    for guess in search_space:
        pattern_counts = {}

        for secret in candidates:
            p = fast_fb(guess, secret)
            pattern_counts[p] = pattern_counts.get(p, 0) + 1

        entropy = 0.0
        for count in pattern_counts.values():
            pprob = count * inv_total
            entropy -= pprob * math.log2(pprob)

        if entropy > best_entropy or (
            entropy == best_entropy and prefer_candidates and best_guess not in candidates and guess in candidates
        ):
            best_entropy = entropy
            best_guess = guess

    return best_guess


# ----------- Solver  -----------
def solve_once(secret,
               all_guesses=FULL_LIST,
               possible_solutions=SECRET_LIST,
               max_attempts=6,
               verbose=False):
    """
    Solve single game for given 'secret' word.
    Returns (solved_bool, attempts_used).
    """
    candidates = list(possible_solutions)  # remaining possible answers
    attempts = 0

    while attempts < max_attempts and len(candidates) > 0:
        attempts += 1

        # If only one candidate left, pick it
        if len(candidates) == 1:
            guess = candidates[0]
        else:
            guess = pick_best_entropy_guess(candidates, all_guesses)

        pat_int = fast_feedback_int(guess, secret)
        if verbose:
            print(f"Attempt {attempts}: {guess} -> {int_to_feedback_str(pat_int)} (remaining {len(candidates)})")

        if guess == secret:
            return True, attempts

        # filter candidates by observed pattern
        candidates = filter_words_by_feedback(candidates, guess, pat_int)

    return False, attempts


# ----------- Simulation ------------
def simulate_all(limit=None, verbose=False):
    """
    Simulate solver over every secret in SECRET_LIST (or first 'limit').
    Prints statistics and returns (wins, fails, avg_attempts, max_attempts_used).
    NOTE: this will take some time but is fast thanks to caching.
    """
    secrets = SECRET_LIST if limit is None else SECRET_LIST[:limit]
    wins = 0
    fails = 0
    attempts_list = []

    start = time.time()
    for i, secret in enumerate(secrets, 1):
        solved, attempts = solve_once(secret, verbose=verbose)
        attempts_list.append(attempts)
        if solved:
            wins += 1
        else:
            fails += 1
        # progress every 100
        if i % 100 == 0:
            elapsed = time.time() - start
            print(f"Simulated {i}/{len(secrets)} (wins: {wins}, fails: {fails}) - elapsed {elapsed:.1f}s")

    elapsed = time.time() - start
    avg = sum(attempts_list) / len(attempts_list)
    print("=== Simulation complete ===")
    print(f"Secrets tested : {len(secrets)}")
    print(f"Wins           : {wins}")
    print(f"Fails          : {fails}")
    print(f"Avg attempts   : {avg:.3f}")
    print(f"Max attempts   : {max(attempts_list)}")
    print(f"Time elapsed   : {elapsed:.1f}s")
    return wins, fails, avg, max(attempts_list)


# ------------ Start ------------

if __name__ == "__main__":
    random_secret = random.choice(SECRET_LIST)
    print("Solving a single random secret:", random_secret)
    solved, attempts = solve_once(random_secret, verbose=True)
    print("Solved?" , solved, "Attempts:", attempts)
    #simulate_all()

