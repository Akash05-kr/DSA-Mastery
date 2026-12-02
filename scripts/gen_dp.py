import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dsa_gen_helpers import finalize_chapter
from dp_part1 import problems as p1
from dp_part2 import problems as p2
from dp_part3 import problems as p3

DP_GUIDE = [
    {
        "clue": "1D recurrence, house robber circular split, or adjacent activity transitions",
        "technique": "Identify `i - 1 / i - 2` (or `day, last`) states -> Memoize -> Tabulate -> Roll `prev/prev2` in `O(1)` space.",
        "seenIn": "#371 - #377",
    },
    {
        "clue": "2D Grid paths, obstacles, triangle apex-to-base, min falling sum, or 2-agent grid walk",
        "technique": "Define fixed-origin or upward `O(M)` / `O(M^2)` rolling row sweeps tracking shared cell overlaps.",
        "seenIn": "#378 - #383",
    },
    {
        "clue": "Subset sums, equal split, partition min-diff, target-sum signs, or unbounded knapsack/coins",
        "technique": "0/1 sweeps capacity backward (`W -> w`); Unbounded/Rod sweeps forward (`w -> W`); wait until `ind == 0` when zeros exist.",
        "seenIn": "#384 - #394",
    },
    {
        "clue": "Strings DP: LCS, printing LCS, substring, LPS, palindrome cuts/insertions, edit distance, globbing",
        "technique": "1-shifted `(n+1) x (m+1)` table (`s1[i-1] == s2[j-1]`); backtrack 2D table for Print LCS/SCS; sweep `j` forward for 1D Distinct Subsequences.",
        "seenIn": "#395 - #404",
    },
    {
        "clue": "Stock trading with max K trades, 1-day cooldown (`ind + 2`), or transaction fees",
        "technique": "Encode `[buy in {0, 1}][cap]` state machine, deduct `fee` once on sell, roll 2x(K+1) or 3 vectors for `O(K)`/`O(1)` space.",
        "seenIn": "#405 - #409",
    },
    {
        "clue": "LIS length in `O(N log N)`, reconstructing LIS, divisible subset, string chain, bitonic, or count LIS",
        "technique": "`lower_bound` minimal tails for length; 1D `dp[i] + prev[i]` (after sorting for subsets/chains) or forward+backward LIS merge.",
        "seenIn": "#410 - #416",
    },
    {
        "clue": "Interval/Partition DP (`MCM`, stick cuts, burst balloons, boolean eval, palindrome cuts, array blocks, matrix squares/rectangles)",
        "technique": "Pad sorted cuts `{0..n}` or `{1..1}` (burst last balloon); try split `k`; sweep increasing lengths or backward `i`; use height histogram for rectangles.",
        "seenIn": "#417 - #425",
    },
]

if __name__ == "__main__":
    assert len(p1) + len(p2) + len(p3) == 55, f"Expected 55 DP problems, got {len(p1)+len(p2)+len(p3)}"
    finalize_chapter(371, 425, "dynamic-programming", DP_GUIDE, "Dynamic Programming")
