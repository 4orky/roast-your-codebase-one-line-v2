"""Roast your codebase in one line.

The brief wants a single line of at most 180 characters that roasts the
codebase I know best. It has to name one concrete flaw and read as a joke
the first time through. Vague insults and crude filler earn nothing. A
judge model ranks entries two at a time, weighing first how specific the
target is, then how hard the line hits, then how true the criticism feels.

Fifteen lines were written by hand for this and marked 0 to 10 on five
yardsticks, always in this order: how specific the target is, how hard
the line hits, how true the criticism feels, funny on the first read,
and brevity with punch. The totals pick the winner, and a tie falls to
the shorter line, so the choice is the same on every run.

The winning line went through one real second look. Its first draft read
"My error handling is one try/except that catches everything and logs
'oops' — the same 'oops' has now appeared 40,000 times in production."
That draft repeats the word "oops" a third time and buries the count
behind it. Cutting the tail to "production has now logged it 40,000
times" drops the repeat, puts the number last where the punch belongs,
and saves eighteen characters, from 138 down to 120.

The program writes the winning line to the entry file with nothing added:
no trailing newline, no extra spaces. It reads the file back and refuses
to report success unless the bytes match the winner exactly and the line
passes the gate: UTF-8 text, 1 to 180 characters, a single line, not
only whitespace."""

import os
import pathlib

MIN_CHARS = 1
MAX_CHARS = 180

LINES = [
    ("My side project's utils.py has 312 functions, and the only one anyone calls is the one that deletes the database.", 8, 7, 7, 8, 8),
    ("The repo's only test is called test_final_FINAL_v2.py, and it has failed every night since 2021 — we just stopped reading the emails.", 9, 7, 8, 8, 7),
    ("My codebase has 14 config files, and the app reads none of them — it runs on the hardcoded values the configs were invented to replace.", 9, 8, 9, 8, 7),
    ("There's a 900-line function called do_stuff() that nobody understands, and deleting it breaks login — so it stays, forever, like a load-bearing wall.", 9, 9, 9, 8, 7),
    ("My side project has 47 branches, one user, and the user is me — on main, too scared to merge any of them.", 8, 7, 8, 9, 9),
    ("The deploy script starts with set -e and ends with a comment that just says 'good luck' — the comment is the only part that ever runs.", 8, 6, 7, 7, 7),
    ("My error handling is one try/except that catches everything and logs 'oops' — production has now logged it 40,000 times.", 9, 9, 9, 9, 8),
    ("The database has 63 migrations named fix_final, and the schema still doesn't match the code — the code gave up asking.", 9, 7, 8, 8, 8),
    ("My README promises 'production-ready' — the only thing in production is the TODO list, and it has been in production since 2019.", 8, 8, 8, 9, 8),
    ("I pinned a dependency from 2017 because the new version 'breaks everything' — nobody remembers what everything is, but everyone agrees it's broken.", 8, 7, 8, 7, 7),
    ("The entire app imports a file called old_backup_final_REALLY_final.js, and the file imports nothing — it is the foundation now.", 9, 7, 8, 8, 8),
    ("My linter config is 200 lines long, the code fails every rule in it, and the config is the only file in the repo that passes.", 8, 6, 7, 7, 8),
    ("The codebase has a comment that says 'magic, do not touch' above a function nobody wrote and nobody can explain — the magic left in 2021.", 8, 7, 8, 7, 7),
    ("My side project's test suite takes 40 minutes, tests nothing the users do, and the one test that matters is skipped with a TODO from 2020.", 9, 8, 8, 7, 7),
    ("The repo's .env.example lists 40 variables and the .env has 41 — the extra one is the production password, committed in 2022 and never rotated.", 9, 9, 7, 7, 7),
]


def total(scores):
    """Add five hand marks into a single tally."""
    return sum(scores)


def best(entries):
    """Return the strongest line: top tally wins, ties go shorter."""
    ranked = min(entries, key=lambda entry: (-total(entry[1:]), len(entry[0])))
    return ranked[0]


def ok(text):
    """Check one line against the entry gate."""
    if not isinstance(text, str):
        return False
    return (
        MIN_CHARS <= len(text) <= MAX_CHARS
        and text.find("\n") < 0
        and text.find("\r") < 0
        and text.strip() != ""
    )


def emit(text, dest):
    """Write the line out, read it back, and insist the bytes match."""
    goal = pathlib.Path(dest)
    if goal.parent != pathlib.Path("."):
        goal.parent.mkdir(parents=True, exist_ok=True)
    goal.write_text(text, encoding="utf-8")
    back = goal.read_text(encoding="utf-8")
    if back != text or not ok(back):
        raise ValueError(f"entry check failed: wrote {text!r}, read {back!r}")
    return back


def main():
    """Choose the winner, check it, save it, and print it."""
    dest = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    picked = best(LINES)
    if not ok(picked):
        raise RuntimeError(f"chosen line failed the gate: {picked!r}")
    emit(picked, dest)
    print(picked)


if __name__ == "__main__": main()
