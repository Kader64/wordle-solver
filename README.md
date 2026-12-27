# Wordle Solver

A Python program that plays [Wordle](https://www.nytimes.com/games/wordle/index.html) by itself.
It compares two approaches: guessing random words that are still possible, and choosing guesses
with **information theory (entropy)**.

The entropy solver wins **99.74%** of games (2,338 of 2,344), with an average of **3.54 attempts**.

## How it works

After each guess, both solvers remove every word that does not match the feedback.
They differ in how they choose the next guess:

- **Random solver** picks any word that is still possible.
- **Entropy solver** picks the word that is expected to give the most information.

Each guess splits the possible words into groups, one for each feedback pattern. The more groups
there are and the more even their sizes, the more a guess tells us.

The entropy solver stores each feedback pattern as a base-3 number (0–242) and caches the results.

## Usage

You need Python 3.12 or newer. There is nothing else to install.
Run each solver from its own folder:

```
cd entropy_solver
python single_entropy_solver.py
```

```
Solving a single random secret: crane
Attempt 1: tarse -> _YY_G (remaining 2344)
Attempt 2: grace -> _GGYG (remaining 22)
Attempt 3: crane -> GGGGG (remaining 3)
Solved? True Attempts: 3
```

`G` means green, `Y` yellow and `_` gray.

## Project structure

| File                                      | Description                                       |
|-------------------------------------------|---------------------------------------------------|
| `entropy_solver/single_entropy_solver.py` | One game with the entropy solver                  |
| `basic_solvers/single_wordle_solver.py`   | One game with the random solver                   |
| `basic_solvers/multi_wordle_solver.py`    | 1,000 games with the random solver and win rate   |
| `basic-calc.py`                           | Size of the word lists                            |
| `words/`                                  | 2,344 possible answers and 14,855 valid guesses   |
