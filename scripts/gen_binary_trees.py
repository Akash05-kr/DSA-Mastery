from dsa_gen_helpers import finalize_chapter
from bt_part1 import build_part1
from bt_part2 import build_part2


BT_PATTERNS = {
    "overview": "Binary Trees branch recursively at each node (`left`, `right`). Nearly every tree interview problem reduces to picking **DFS (Pre/In/Postorder, `O(H)` stack)**, **BFS Level-Order (`queue<Node*>`)**, **Parent-Pointer Graph Conversion**, **Hashmap Construction**, or **Morris `O(1)` Threading**.",
    "cheatSheet": [
        {"clue": "Tree height, balance check (`-1` sentinel), diameter, or max path sum", "technique": "Postorder bottom-up DFS returning single-arm value up while updating V-shaped turning-point metric.", "seenIn": "#278, #279, #280, #281"},
        {"clue": "Top / Bottom / Vertical / Zigzag / Left-Right Views & Boundaries", "technique": "BFS `(node, hd)` (insert once for Top, overwrite for Bottom, `res.size()==level` DFS for Left/Right).", "seenIn": "#283 - #288"},
        {"clue": "Distance K from node or Minimum Time to Burn Tree", "technique": "Build `parent[child] = parent` map via BFS -> 3-neighbor radial BFS (`left, right, parent`) with `visited`.", "seenIn": "#294, #295"},
        {"clue": "Construct unique tree from traversals or encode/decode", "technique": "Inorder + Pre/Post index bounds with `unordered_map` (`#298, #299`) or BFS `#`-null codec (`#300`).", "seenIn": "#297 - #300"},
        {"clue": "Traversals or flattening in strict O(1) extra space", "technique": "Morris threading from rightmost node of `cur->left` back to `cur`.", "seenIn": "#301 - #303"},
    ],
    "keyTakeaway": "Postorder returns what a parent needs from its subtree; Parent-pointer BFS converts rooted trees into undirected graphs; Morris threading trades temporary pointer links for `O(1)` space.",
}


def main():
    build_part1()
    build_part2()
    finalize_chapter(270, 303, "binary-trees", BT_PATTERNS, "Binary Trees")


if __name__ == "__main__":
    main()
