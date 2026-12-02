from dsa_gen_helpers import finalize_chapter
from graph_part1 import build_part1
from graph_part2 import build_part2
from graph_part3 import build_part3


GRAPH_PATTERNS = {
    "overview": "Graphs generalize trees to arbitrary networks `(V, E)`. Almost every graph interview problem maps cleanly to one of seven core toolkits: **BFS/DFS Component Traversal**, **Multi-Source / Implicit Word BFS**, **Cycle Detection (`parent` vs `pathVis`)**, **Kahn's Topological Sort**, **Shortest Path Ladder (BFS / DAG-Topo / Dijkstra / Bellman-Ford / Floyd-Warshall)**, **MST + Disjoint Set Union (Prim / Kruskal / Dynamic Queries)**, or **Tarjan/Kosaraju Connectivity**.",
    "cheatSheet": [
        {"clue": "Connected components, flood fill, surrounded borders, simultaneous spread", "technique": "Multi-component BFS/DFS or multi-source perimeter/seed BFS.", "seenIn": "#322 - #336"},
        {"clue": "Cycle detection (undirected vs directed) & Bipartite 2-coloring", "technique": "Undirected: `nbr != parent`; Bipartite: `1 - col`; Directed: `vis + pathVis` or Kahn `count != V`.", "seenIn": "#329, #330, #337, #338, #341"},
        {"clue": "Prerequisites, dependency ordering, safe states, alien dictionary", "technique": "Kahn's `indegree == 0` queue BFS (or DFS finishing stack; reverse graph for Safe States).", "seenIn": "#339, #340, #342 - #344"},
        {"clue": "Shortest paths (Unit vs DAG vs Non-neg vs K-stops vs Negative vs All-Pairs)", "technique": "Unit->FIFO Queue; DAG->Topo Relax; Non-neg->Min-Heap Dijkstra; K-stops->Stops BFS; Neg->Bellman-Ford; All->Floyd `k-i-j`.", "seenIn": "#345 - #357, #367"},
        {"clue": "Dynamic connectivity, MST, online islands, account/stone merging", "technique": "DSU (`unionBySize` + path compression) and Kruskal/Prim MST.", "seenIn": "#358 - #366"},
        {"clue": "Critical bridges, cut vertices, Strongly Connected Components", "technique": "Tarjan (`low > tin` bridges, `low >= tin` + `tin[back]` cut vertices) & Kosaraju 3-pass SCC.", "seenIn": "#368 - #370"},
    ],
    "keyTakeaway": "Always replace VLAs (`int vis[V]`) with `std::vector`; pick your shortest-path engine from weight constraints FIRST; use `long long` for large path sums and `dis > dist[node]` lazy skips cleanly.",
}


def main():
    build_part1()
    build_part2()
    build_part3()
    finalize_chapter(320, 370, "graphs", GRAPH_PATTERNS, "Graphs")


if __name__ == "__main__":
    main()
