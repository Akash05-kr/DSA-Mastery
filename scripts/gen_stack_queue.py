from dsa_gen_helpers import finalize_chapter
from sq_part1 import build_sq_part1
from sq_part2 import build_sq_part2

SQ_PATTERNS = [
    {"clue": "Implement stack/queue from array, linked list, or each other", "technique": "Circular modulo array for O(1) Queue; lazy `input`/`output` stacks for O(1) amortized Queue.", "seenIn": "#195-#200"},
    {"clue": "Balanced brackets, expression conversions (Infix/Postfix/Prefix)", "technique": "Operator precedence/associativity stack; Postfix scans L->R (`op2, op1`), Prefix scans R->L (`op1, op2`).", "seenIn": "#201, #203-#208"},
    {"clue": "O(1) `getMin()` stack", "technique": "Pair `(val, minSoFar)` or single `long long` stack encoding `2*v - oldMin`.", "seenIn": "#202"},
    {"clue": "Next/Previous Greater or Smaller Element, Stock Span, Histogram", "technique": "Monotonic stack maintaining strictly increasing/decreasing elements (`O(N)` amortized).", "seenIn": "#209-#212, #219, #220, #222"},
    {"clue": "Sum of subarray mins / ranges", "technique": "Contribution `(i - left) * (right - i) * arr[i]` with asymmetric strict/non-strict tie-breaking.", "seenIn": "#215, #217"},
    {"clue": "Sliding window maximum in O(N)", "technique": "Monotonic decreasing index `deque<int>` expiring `front <= i - k`.", "seenIn": "#221"},
    {"clue": "O(1) LRU or LFU Cache", "technique": "HashMap (`key -> Node*`) + Doubly Linked List (`freq -> LRU DLL` buckets for LFU).", "seenIn": "#224, #225"},
]

if __name__ == "__main__":
    build_sq_part1()
    build_sq_part2()
    finalize_chapter(195, 225, "stack-and-queues", SQ_PATTERNS, "Stack and Queues")
