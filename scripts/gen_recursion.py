from dsa_gen_helpers import finalize_chapter
from rec_part1 import build_rec_part1
from rec_part2 import build_rec_part2

REC_PATTERNS = [
    {"clue": "Compute powers `x^n` or modular powers for huge exponents", "technique": "Binary Exponentiation in `O(log n)` promoting exponent to `long long` first.", "seenIn": "#153, #154"},
    {"clue": "Generate all subsets / subsequences / check or count sum = K", "technique": "Pick / Not-Pick recursion (`void` = all, `bool ||` = exists, `l + r` = count).", "seenIn": "#159-#162, #165"},
    {"clue": "Unlimited element reuse summing to target", "technique": "Pick stays on `idx`, Not-Pick moves to `idx + 1`.", "seenIn": "#163"},
    {"clue": "Unique subsets / combinations with duplicates (use at most once)", "technique": "Sort first, loop `i = start..n-1`, skip horizontal duplicates (`i > start && a[i] == a[i-1]`).", "seenIn": "#164, #166"},
    {"clue": "Grid search, N-Queens, M-Coloring, Sudoku constraint solving", "technique": "Choose -> check safety (diagonal/neighbor/row-col-box hashes) -> recurse -> undo choice.", "seenIn": "#170-#172, #174, #175"},
    {"clue": "Operator insertion with precedence", "technique": "Track signed `lastOp` so `*` computes `cur - lastOp + lastOp * val`.", "seenIn": "#176"},
]

if __name__ == "__main__":
    build_rec_part1()
    build_rec_part2()
    finalize_chapter(152, 176, "recursion", REC_PATTERNS, "Recursion")
