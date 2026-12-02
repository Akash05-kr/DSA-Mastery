from dsa_gen_helpers import finalize_chapter
from ll_part1 import build_part1
from ll_part2 import build_part2

LL_PATTERNS = [
    {"clue": "Find middle, cycle existence, cycle entry, or cycle length", "technique": "Tortoise & Hare (slow +1, fast +2); reset `slow = head` at speed 1 for entry.", "seenIn": "#131, #133-#136, #139, #140"},
    {"clue": "Reverse full list or fixed-size segments", "technique": "Iterative 3-pointer (`prev, cur, nxt`) or isolate K-th group (`kth->next = nullptr`) and stitch `prevLast`.", "seenIn": "#130, #132, #148"},
    {"clue": "Delete N-th from end or merge/partition lists cleanly", "technique": "Stack-allocated `dummy` node before `head` removes head special cases.", "seenIn": "#137, #138, #140, #141, #144, #151"},
    {"clue": "Intersection of two merging lists", "technique": "Redirect null cursors to opposite head (`A+B == B+A`) until pointers match or hit null together.", "seenIn": "#142"},
    {"clue": "Two-sum or dedup in Doubly Linked List", "technique": "Walk backward with `prev` in sorted DLL (`right->next != left` stop condition).", "seenIn": "#145-#147"},
    {"clue": "Deep copy list with random pointers in O(1) space", "technique": "Interleave copies (`copy = orig->next`), wire `orig->random->next`, then separate.", "seenIn": "#151"},
]

if __name__ == "__main__":
    build_part1()
    build_part2()
    finalize_chapter(123, 151, "linked-lists", LL_PATTERNS, "Linked Lists")
