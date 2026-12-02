from dsa_gen_helpers import INC, make_trace, ap_obj, std_problem


def build_part1():
    # #320 Introduction to Graph (Theory)
    c320 = INC + """int main() {
    // Undirected graph: V = 5 (1..5), E = 6 edges
    int V = 5;
    vector<vector<int>> adj(V + 1);
    vector<pair<int, int>> edges = {{1,2},{1,3},{2,4},{3,4},{3,5},{4,5}};
    for (auto [u, v] : edges) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    int totalDegree = 0;
    for (int u = 1; u <= V; u++) totalDegree += (int)adj[u].size();
    cout << "Vertices=" << V << " Edges=" << edges.size()
         << " TotalDegree=" << totalDegree << " (2*E=" << 2 * edges.size() << ")\\n";
    return 0;
}"""
    std_problem(
        320, "Graph Foundations", ["Vertices, Edges, DAG, & Degree Handshake Law"],
        "Understand the core **Graph** taxonomy: Undirected vs Directed (digraph), Cyclic vs Acyclic (**DAG** — Directed Acyclic Graph), Paths (no repeated vertices), Edge Weights, Degree (`sum of degrees = 2 * E` for undirected), and Indegree/Outdegree for directed graphs.",
        "Graph G = (V, E) with optional edge weights and directionality.", "Structural summary and Handshake Lemma verification (`totalDegree = 2 * E`).",
        ["Trees are strictly connected, acyclic graphs (`E = V - 1`)", "Every undirected edge `(u, v)` adds `1` to `deg(u)` and `1` to `deg(v)`, so `sum(deg) = 2 * E` ALWAYS!"],
        "Undirected graph with 5 vertices and 6 edges `(1,2),(1,3),(2,4),(3,4),(3,5),(4,5)` -> `TotalDegree = 12 = 2 * 6`.",
        ["Graphs generalize linear data structures and trees by allowing arbitrary many-to-many connections (`u - v` undirected or `u -> v` directed, possibly weighted or disconnected).",
         "Knowing graph classification (`Directed vs Undirected`, `Cyclic vs DAG`, `Weighted vs Unweighted`) immediately narrows down the right algorithm family: BFS/DFS, Topo-Sort/Kahn, Dijkstra/Bellman-Ford, or MST/DSU."],
        [ap_obj("a1", "Undirected Graph Handshake Lemma Demo (`sum deg = 2 * E`)", "neutral", True, "Construct an undirected adjacency list and verify that total vertex degrees equal `2 * E`.",
                "Each undirected edge contributes `+1` to both endpoints.",
                ["Build undirected adjacency list of `V = 5, E = 6`.", "Sum `(int)adj[u].size()` across all vertices and compare with `2 * E`."],
                c320, "Vertices=5 Edges=6 TotalDegree=12 (2*E=12)",
                make_trace("p320-d1", "Graph Properties Quick Reference", ["Concept", "Undirected", "Directed"], [
                    ["Edge representation", "{u, v} symmetric (adj[u] & adj[v])", "<u, v> ordered (adj[u] only)"],
                    ["Degree metric", "deg(v); sum = 2 * E", "indegree(v), outdegree(v); sum in = sum out = E"],
                    ["Acyclic special class", "Tree / Forest (no simple cycles)", "DAG (Directed Acyclic Graph -> Topo Sort!)"],
                ]), "O(V + E)", "O(V + E)", "Adjacency list storage scales linearly with vertices and edges.", "Theoretical overview preceding representations and traversals.", vis="graph")],
        "`sum(deg) = 2 * E` (undirected); DAG = Directed Acyclic Graph; Paths never repeat vertices; Trees are connected acyclic graphs.",
        "Graph terminology, directed vs undirected, degree sum, or DAG fundamentals.",
        ["Confusing a Walk (vertices may repeat) with a Simple Path (vertices cannot repeat).", "Thinking disconnected graphs are 'multiple graphs' — a single graph `(V, E)` can have `k >= 1` connected components!"],
        ["Zero-edge graph `(V, 0)`: `V` isolated components, `totalDegree = 0`"],
        "Always check 4 properties FIRST on any graph problem: Directed?, Weighted?, Negative weights?, Disconnected?",
        "Non-linear `(V, E)` model; undirected `sum(deg)=2E`, directed splits indegree/outdegree, acyclic digraphs = DAG.",
        ["Added runnable C++ Handshake Lemma (`TotalDegree = 2 * E`) demo for the PDF's example graph."], [321, 322], kind="theory"
    )

    # #321 Graph Representation in C++
    c321_1 = INC + """int main() {
    int n = 5;
    vector<pair<int, int>> edges = {{1,2},{1,3},{2,4},{3,4},{3,5},{4,5}};
    vector<vector<int>> adj(n + 1, vector<int>(n + 1, 0));
    for (auto [u, v] : edges) {
        adj[u][v] = 1;
        adj[v][u] = 1;
    }
    cout << "edge(1,2)=" << adj[1][2] << " edge(5,1)=" << adj[5][1] << "\\n";
    return 0;
}"""
    c321_2 = INC + """int main() {
    int n = 5;
    vector<pair<int, int>> edges = {{1,2},{1,3},{2,4},{3,4},{3,5},{4,5}};
    vector<vector<int>> adj(n + 1);
    for (auto [u, v] : edges) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    cout << "adj[4]:";
    for (int x : adj[4]) cout << " " << x;
    cout << "\\n";
    return 0;
}"""
    c321_3 = INC + """int main() {
    int n = 5;
    vector<pair<int, int>> edges = {{1,2},{1,3},{2,4},{3,4},{3,5},{4,5}};
    vector<vector<int>> adj(n + 1);
    for (auto [u, v] : edges) adj[u].push_back(v);
    cout << "adj[3]:";
    for (int x : adj[3]) cout << " " << x;
    cout << "\\n";
    return 0;
}"""
    c321_4 = INC + """int main() {
    int n = 5;
    vector<tuple<int, int, int>> edges = {{1,2,4},{1,3,2},{2,4,7},{3,4,1}};
    vector<vector<pair<int, int>>> adj(n + 1);
    for (auto [u, v, wt] : edges) {
        adj[u].push_back({v, wt});
        adj[v].push_back({u, wt});
    }
    cout << "adj[1]:";
    for (auto [nbr, wt] : adj[1]) cout << " (" << nbr << "," << wt << ")";
    cout << "\\n";
    return 0;
}"""
    std_problem(
        321, "Graph Foundations", ["Adjacency Matrix vs Adjacency List (`vec<vec>` / Weighted Pairs)"],
        "Store directed, undirected, and weighted graphs in C++ using both an **Adjacency Matrix** (`(n+1) x (n+1)`) and **Adjacency Lists** (`vector<vector<int>>` / `vector<vector<pair<int,int>>>`), replacing non-standard VLAs and `cin`.",
        "Vertex count `n` and edge list `(u, v [, wt])`.", "Stored graph queried cleanly.",
        ["Adjacency Matrix requires `O(N^2)` memory (only viable for `N <= ~3000`); Adjacency List uses `O(V + 2E)` undirected / `O(V + E)` directed", "Prefer `vector<vector<int>> adj(n + 1)` over VLA `vector<int> adj[n + 1]` for strict ISO C++17 portability!"],
        "`edges = {(1,2),(1,3),(2,4),(3,4),(3,5),(4,5)}`: matrix `edge(1,2)=1, edge(5,1)=0`; undirected `adj[4] = 2 3 5`; directed `adj[3] = 4 5`.",
        ["**Adjacency Matrix** checks whether edge `(u, v)` exists in `O(1)` at the cost of `O(N^2)` space. **Adjacency List** stores only existing neighbors so sparse graphs (`V = 10^5, E = 2*10^5`) fit easily in linear `O(V + E)` space!"],
        [
            ap_obj("a1", "Adjacency Matrix (`O(N^2)` Space)", "brute", True, "Allocate `(n+1) x (n+1)` zero matrix and set `adj[u][v] = 1` (and `adj[v][u] = 1` if undirected).",
                   "`O(1)` edge existence lookup.", ["Initialize `vector<vector<int>> adj(n+1, vector<int>(n+1, 0))`.", "Mark `[u][v]` (and `[v][u]` for undirected)."],
                   c321_1, "edge(1,2)=1 edge(5,1)=0", make_trace("p321-a1-d1", "5x5 Matrix", ["Check", "adj[u][v]"], [["(1, 2)", 1], ["(5, 1)", 0]]),
                   "O(V + E) build / O(1) lookup", "O(N^2)", "Allocates V*V cells even on sparse graphs.", "MLE for N > 10^4!", vis="graph"),
            ap_obj("a2", "Undirected Adjacency List (`O(V + 2E)` Space)", "optimal", True, "Push `v` into `adj[u]` and `u` into `adj[v]`.",
                   "Optimal space for sparse undirected graphs.", ["Allocate `vector<vector<int>> adj(n + 1)`.", "Append both directions."],
                   c321_2, "adj[4]: 2 3 5", make_trace("p321-a2-d1", "Undirected List", ["Node", "adj[node]"], [[4, "[2, 3, 5]"]]),
                   "O(V + E)", "O(V + 2E)", "Each edge appears in two neighbor vectors.", "Checking specific edge `(u, v)` takes `O(deg(u))`.", vis="graph"),
            ap_obj("a3", "Directed Adjacency List (`O(V + E)` Space)", "optimal", True, "Append `v` ONLY into `adj[u]` for directed edge `u -> v`.",
                   "Stores every directed edge exactly once.", ["Allocate `vector<vector<int>> adj(n + 1)`.", "Execute `adj[u].push_back(v)` only."],
                   c321_3, "adj[3]: 4 5", make_trace("p321-a3-d1", "Directed List", ["Node", "adj[node]"], [[3, "[4, 5]"]]),
                   "O(V + E)", "O(V + E)", "Each edge stored once.", "Finding incoming neighbors requires building reverse transpose list `adjRev`.", vis="graph"),
            ap_obj("a4", "Weighted Adjacency List (`pair<neighbor, wt>`)", "optimal", True, "Store `{neighbor, weight}` inside `vector<vector<pair<int,int>>> adj(n + 1)`.",
                   "Directly consumed by Dijkstra (#347/#348), Prim (#359), and DAG Shortest Path (#346).",
                   ["Push `{v, wt}` (and `{u, wt}` if undirected) into `adj`."],
                   c321_4, "adj[1]: (2,4) (3,2)", make_trace("p321-a4-d1", "Weighted List", ["Node", "Neighbors (node, wt)"], [[1, "(2,4), (3,2)"]]),
                   "O(V + E)", "O(V + 2E)", "One pair per directed half-edge.", "In dense graphs, weight matrix `w[u][v]` may be preferred (e.g. Floyd-Warshall).", vis="graph"),
        ],
        "Use `vector<vector<int>>` (`O(V+E)` space) for `N <= 10^5`, and `vector<vector<pair<int,int>>>` for weighted edges — avoid `O(N^2)` matrix on large sparse graphs and avoid C99 VLAs!",
        "Store undirected, directed, or weighted graph in C++.",
        ["Using non-standard VLAs (`int adj[n+1][n+1];`, `vector<int> adj[n+1];`) which fail `-pedantic` / MSVC builds.", "Leaving `cin >>` inside interactive snippets without deterministic data."],
        ["1-based (`1..n`) vs 0-based (`0..n-1`) vertex numbering -> size `(n + 1)` vs `n`"],
        "Always check whether input nodes are 0-indexed or 1-indexed BEFORE sizing `adj` and `vis`!",
        "Adjacency Matrix `O(N^2)` for dense lookup; Adjacency List `vec<vec>` (`O(V+E)`) or `{nbr, wt}` pairs for sparse graphs.",
        ["Replaced PDF's blocking `cin >>` calls and non-ISO VLAs (`int adj[n+1][n+1]`, `vector<int> adj[n+1]`) with portable `std::vector` and self-contained verification output."], [320, 323, 324]
    )

    # #322 Connected Components in Graphs
    c322 = INC + """void dfs(int node, const vector<vector<int>>& adj, vector<int>& vis) {
    vis[node] = 1;
    for (int nbr : adj[node]) {
        if (!vis[nbr]) dfs(nbr, adj, vis);
    }
}

int countComponents(int n, const vector<pair<int, int>>& edges) {
    vector<vector<int>> adj(n + 1);
    for (auto [u, v] : edges) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }
    vector<int> vis(n + 1, 0);
    int components = 0;
    for (int i = 1; i <= n; i++) {
        if (!vis[i]) {
            components++;
            dfs(i, adj, vis);
        }
    }
    return components;
}

int main() {
    // PDF example: 10 nodes (1..10), 8 edges -> 4 components: {1,2,3,4}, {5,6,7}, {8,9}, {10}
    int n = 10;
    vector<pair<int, int>> edges = {{1,2},{1,3},{2,4},{4,3},{5,6},{5,7},{6,7},{8,9}};
    cout << countComponents(n, edges) << "\\n";
    return 0;
}"""
    std_problem(
        322, "Graph Foundations", ["Outer Unvisited Loop Across Components"],
        "Understand why graph traversals MUST loop over ALL vertices `1..V` (or `0..V-1`) with a shared `visited` array to cover **disconnected components**, rather than calling `traversal(start)` only once.",
        "Number of nodes `N` and edge list.", "Connected component count (`4` for PDF's 10-node example).",
        ["A single BFS/DFS only reaches the component containing its start node", "Looping `for (int i = 1; i <= n; i++) if (!vis[i])` visits every component cleanly in `O(V + E)` total time"],
        "10 nodes `(1..10)` with edges `(1,2),(1,3),(2,4),(4,3)`, `(5,6),(5,7),(6,7)`, `(8,9)` and isolated `10` -> `4` components.",
        ["Because a graph may consist of separate islands (plus isolated zero-degree nodes like vertex `10`), running BFS/DFS from vertex `1` leaves `5..10` untouched. Wrapping traversal inside `for (node = 1..n) if (!vis[node])` fires once per component in `O(V + E)` total!"],
        [ap_obj("a1", "Outer `for` Loop + Shared `visited` DFS Driver (`O(V + E)`)", "optimal", True, "Iterate `i = 1..n`: whenever `!vis[i]`, increment `components` and run DFS/BFS marking the entire component.",
                "Each vertex and edge belongs to exactly one component, keeping total complexity `O(V + E)` despite the outer loop.",
                ["Build undirected adjacency list of size `n + 1`.", "Initialize `vis(n + 1, 0)`.", "Loop `i = 1..n`: if `!vis[i]`, `components++`, call `dfs(i, adj, vis)`."],
                c322, "4",
                make_trace("p322-d1", "10 nodes, 8 edges", ["Outer Loop i", "!vis[i]?", "Newly Visited Component"], [
                    [1, "Yes (#1)", "{1, 2, 3, 4}"], ["2..4", "No (skip)", "-"],
                    [5, "Yes (#2)", "{5, 6, 7}"], ["6..7", "No (skip)", "-"],
                    [8, "Yes (#3)", "{8, 9}"], [10, "Yes (#4)", "{10} -> total = 4"],
                ]), "O(V + E)", "O(V + E)", "Outer loop is O(V); inner DFS visits every reachable node & edge once across all calls.", "Works interchangeably with BFS (#323) or DSU (#360).", vis="graph")],
        "NEVER call `bfs(0)`/`dfs(0)` alone when disconnected components are possible — ALWAYS wrap inside `for (i = 0..V-1) if (!vis[i])`!",
        "Handle multiple disconnected components in graph traversal.",
        ["Thinking an outer loop calling DFS makes runtime `O(V * (V + E))` — false! `vis[i]` prevents re-entering any visited node, keeping total work strictly `O(V + E)`."],
        ["Isolated vertex `10` with 0 edges counts as its own component"],
        "Always check whether a problem guarantees a single connected graph BEFORE skipping the outer loop!",
        "Wrap BFS/DFS in `for (i=1..n) if (!vis[i])` with shared `vis[]` so disconnected components take `O(V + E)` total.",
        ["Added runnable C++ solution matching the PDF's exact 10-node, 8-edge disconnected example (`4` components)."], [323, 324, 326]
    )

    # #323 Breadth First Search (BFS)
    c323_1 = INC + """vector<int> bfsOfGraph(int V, const vector<vector<int>>& adj) {
    vector<int> bfs;
    vector<int> vis(V, 0);
    queue<int> q;
    vis[0] = 1;
    q.push(0);
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        bfs.push_back(node);
        for (int it : adj[node]) {
            if (!vis[it]) {
                vis[it] = 1; // Mark visited ON PUSH to prevent duplicates in queue!
                q.push(it);
            }
        }
    }
    return bfs;
}

int main() {
    int V = 5;
    vector<vector<int>> adj(V);
    auto addEdge = [&](int u, int v) { adj[u].push_back(v); adj[v].push_back(u); };
    addEdge(0, 1); addEdge(1, 2); addEdge(1, 3); addEdge(0, 4);
    auto ans = bfsOfGraph(V, adj);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\\n";
    return 0;
}"""
    c323_2 = INC + """vector<int> bfsDisconnected(int V, const vector<vector<int>>& adj) {
    vector<int> bfs;
    vector<int> vis(V, 0);
    queue<int> q;
    for (int i = 0; i < V; i++) {
        if (!vis[i]) {
            vis[i] = 1;
            q.push(i);
            while (!q.empty()) {
                int node = q.front();
                q.pop();
                bfs.push_back(node);
                for (int it : adj[node]) {
                    if (!vis[it]) {
                        vis[it] = 1;
                        q.push(it);
                    }
                }
            }
        }
    }
    return bfs;
}

int main() {
    int V = 6;
    vector<vector<int>> adj(V);
    auto addEdge = [&](int u, int v) { adj[u].push_back(v); adj[v].push_back(u); };
    addEdge(0, 1); addEdge(1, 2); addEdge(4, 5);
    auto ans = bfsDisconnected(V, adj);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        323, "BFS & DFS Traversals", ["Queue Level-Order Graph BFS", "Disconnected Component BFS"],
        "Perform **Breadth First Search (BFS)** on a 0-indexed undirected graph represented by an adjacency list — both starting from node `0` (connected) and across all disconnected components.",
        "Vertex count `V` and adjacency list `adj`.", "BFS traversal order vector.",
        ["ALWAYS set `vis[it] = 1` AT THE MOMENT you `q.push(it)` — marking on `pop()` enqueues shared neighbors multiple times (`O(E)` queue bloat / TLE)!"],
        "`V=5`, edges `(0,1),(1,2),(1,3),(0,4)` -> `0 1 4 2 3`; disconnected `{0-1-2, 3, 4-5}` -> `0 1 2 3 4 5`.",
        ["BFS expands outward in concentric distance rings using a FIFO `queue<int>`: distance-0 (`0`), then distance-1 neighbors (`1, 4`), then distance-2 (`2, 3`).",
         "To handle disconnected components, wrap BFS in `for (int i = 0; i < V; i++) if (!vis[i])` so isolated components aren't missed."],
        [
            ap_obj("a1", "Single-Source BFS from `0` (`O(V + 2E)`)", "optimal", True, "Mark `vis[0] = 1`, enqueue `0`; on pop emit `node` and mark+enqueue all unvisited neighbors.",
                   "FIFO queue ensures distance-k vertices precede distance-(k+1) vertices.",
                   ["Allocate `vis(V, 0)` and `queue<int> q`.", "Set `vis[0] = 1; q.push(0);`.", "While `!q.empty()`: pop `node`, record, push & mark unvisited `adj[node]`."],
                   c323_1, "0 1 4 2 3", make_trace("p323-a1-d1", "0-1-2, 1-3, 0-4", ["Pop", "Marked & Pushed", "Queue"], [
                       [0, "1, 4", "[1, 4]"], [1, "2, 3", "[4, 2, 3]"], [4, "-", "[2, 3]"], ["2 -> 3", "-", "done -> [0,1,4,2,3]"],
                   ]), "O(V + 2E)", "O(V)", "Each node queued once; each edge inspected twice (undirected).", "Only explores vertex 0's connected component.", stl=["queue"], vis="graph"),
            ap_obj("a2", "Multi-Component Disconnected Graph BFS", "optimal", True, "Run BFS starting from every unvisited vertex `0..V-1` sharing one `vis` array.",
                   "Covers disconnected components and isolated nodes cleanly in the same `O(V + 2E)` bound.",
                   ["Loop `i = 0..V-1`: if `!vis[i]` mark, push, and drain BFS."],
                   c323_2, "0 1 2 3 4 5", make_trace("p323-a2-d1", "Components {0,1,2}, {3}, {4,5}", ["i", "BFS Visit", "bfs"], [
                       [0, "0 -> 1 -> 2", "[0,1,2]"], [3, "3", "[0,1,2,3]"], [4, "4 -> 5", "[0,1,2,3,4,5]"],
                   ]), "O(V + 2E)", "O(V)", "Every vertex marked once globally.", "Watch 0-based vs 1-based loop bounds.", stl=["queue"], vis="graph"),
        ],
        "ALWAYS mark `vis[nbr] = 1` BEFORE `q.push(nbr)` (never wait until `q.pop()`!) and loop `0..V-1` if graph may be disconnected.",
        "Level-order Breadth First Search on a graph.",
        ["Setting `vis[node] = 1` AFTER popping `node` from the queue — causes exponential duplicate pushes in dense grids/diamonds!", "Using VLA `int vis[V] = {0};` (non-standard C++; use `vector<int> vis(V, 0)`)."],
        ["V == 0 empty graph guard", "Disconnected vertices (handled by Approach 2)"],
        "Explain WHY marking on push prevents duplicate queue entries on cycles/diamonds!",
        "Queue BFS marking `vis[nbr]=1` upon push (`O(V + 2E)`); wrap in `0..V-1` loop for disconnected graphs.",
        ["Replaced PDF's non-ISO VLA `int vis[V] = {0}` with `std::vector<int>` and removed trailing print space cleanly."], [322, 324, 327]
    )

    # #324 Depth First Search (DFS)
    c324_1 = INC + """void dfs(int v, const vector<vector<int>>& adj, vector<int>& visited, vector<int>& result) {
    visited[v] = 1;
    result.push_back(v);
    for (int u : adj[v]) {
        if (!visited[u]) dfs(u, adj, visited, result);
    }
}

int main() {
    int V = 5;
    vector<vector<int>> adj = {{1, 2}, {0, 3}, {0, 4}, {1}, {2}};
    vector<int> visited(V, 0), result;
    dfs(0, adj, visited, result);
    for (size_t i = 0; i < result.size(); i++) cout << (i ? " " : "") << result[i];
    cout << "\\n";
    return 0;
}"""
    c324_2 = INC + """void dfs(int v, const vector<vector<int>>& adj, vector<int>& visited, vector<int>& result) {
    visited[v] = 1;
    result.push_back(v);
    for (int u : adj[v]) {
        if (!visited[u]) dfs(u, adj, visited, result);
    }
}

vector<int> dfsOfGraph(int V, const vector<vector<int>>& adj) {
    vector<int> visited(V, 0), result;
    for (int i = 0; i < V; i++) {
        if (!visited[i]) dfs(i, adj, visited, result);
    }
    return result;
}

int main() {
    int V = 6;
    vector<vector<int>> adj = {{1, 2}, {0}, {0}, {4}, {3}, {}};
    auto ans = dfsOfGraph(V, adj);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        324, "BFS & DFS Traversals", ["Recursive Graph DFS", "Disconnected Component DFS"],
        "Perform **Depth First Search (DFS)** on an undirected graph represented by an adjacency list, exploring each branch completely before backtracking.",
        "Vertex count `V` and adjacency list `adj`.", "DFS preorder sequence of visited nodes.",
        ["Mark `visited[v] = 1` IMMEDIATELY on entering `dfs(v)` before recursing on neighbors to break cycles"],
        "`adj = [[1,2], [0,3], [0,4], [1], [2]]` from `0` -> `0 1 3 2 4`.",
        ["Recursion plunges down the first unvisited neighbor all the way until dead end, then backtracks to take remaining branches. Marking `visited[v] = 1` on entry prevents infinite loops around undirected edges `u <-> v`."],
        [
            ap_obj("a1", "Connected DFS from Node `0` (`O(V + E)`)", "optimal", True, "Mark `visited[v] = 1`, record `v`, recursively DFS each unvisited neighbor in `adj[v]`.",
                   "Recursion stack performs depth-first backtracking cleanly.",
                   ["Set `visited[v] = 1; result.push_back(v);`.", "For `u` in `adj[v]`: if `!visited[u]`, call `dfs(u)`."],
                   c324_1, "0 1 3 2 4", make_trace("p324-a1-d1", "adj=[[1,2],[0,3],[0,4],[1],[2]]", ["Call", "Action", "result"], [
                       ["dfs(0)", "mark 0, enter first nbr 1", "[0]"], ["dfs(1)->dfs(3)", "mark 1,3; 3 dead-end backtrack", "[0, 1, 3]"],
                       ["dfs(2)->dfs(4)", "back at 0 enter 2->4, done", "[0, 1, 3, 2, 4]"],
                   ]), "O(V + 2E)", "O(V)", "Visits each vertex once and traverses every adjacency edge; stack depth `<= V`.", "Deep path graphs `V = 10^5` can hit recursion stack limit -> convert to iterative `stack<int>` if needed.", vis="graph"),
            ap_obj("a2", "All-Components Disconnected Graph DFS", "optimal", True, "Run DFS from every unvisited node `0..V-1`.",
                   "Explores disconnected islands and isolated nodes cleanly in linear time.",
                   ["Loop `i = 0..V-1`: if `!visited[i]`, call `dfs(i, ...)`."],
                   c324_2, "0 1 2 3 4 5", make_trace("p324-a2-d1", "Components {0,1,2}, {3,4}, {5}", ["Start i", "Visited", "result"], [
                       [0, "0,1,2", "[0,1,2]"], [3, "3,4", "[0,1,2,3,4]"], [5, "5", "[0,1,2,3,4,5]"],
                   ]), "O(V + 2E)", "O(V)", "Every vertex visited exactly once.", "Handles isolated components automatically.", vis="graph"),
        ],
        "Mark `visited[v] = 1` on function entry; wrap in `for (i=0..V-1) if (!visited[i])` when disconnected!",
        "Depth First Search traversal of a graph.",
        ["Using VLA `vector<int> adj[V]` -> replaced with portable `vector<vector<int>>`."],
        ["Self-loop or cycle handled safely because `visited[v] = 1` is set BEFORE the neighbor loop"],
        "Mention when to pick DFS vs BFS: DFS for cycle detection (pathVis), SCC/bridges, topo-sort, connected components; BFS for unweighted shortest paths!",
        "Mark `visited[v]=1` on entry and recurse on `!visited[u]` in `O(V + E)`.",
        ["Replaced PDF's non-ISO VLA `vector<int> adj[V]` with `std::vector<vector<int>>` and fixed trailing space in output."], [322, 323, 325]
    )

    # #325 Number of Provinces
    c325 = INC + """void dfs(int node, const vector<vector<int>>& adj, vector<int>& vis) {
    vis[node] = 1;
    for (int it = 0; it < (int)adj.size(); it++) {
        if (adj[node][it] == 1 && !vis[it]) dfs(it, adj, vis);
    }
}

int numProvinces(const vector<vector<int>>& adj) {
    int V = (int)adj.size();
    vector<int> vis(V, 0);
    int count = 0;
    for (int i = 0; i < V; i++) {
        if (!vis[i]) {
            count++;
            dfs(i, adj, vis);
        }
    }
    return count;
}

int main() {
    cout << numProvinces({{1,0,1},{0,1,0},{1,0,1}}) << "\\n";
    cout << numProvinces({{1,0,0,1},{0,1,1,0},{0,1,1,0},{1,0,0,1}}) << "\\n";
    return 0;
}"""
    std_problem(
        325, "Connected Components & Flood Fill", ["Matrix-Direct Component Counting"],
        "Given an `n x n` adjacency matrix `isConnected` (`adj[i][j] = 1` iff city `i` and city `j` are directly connected), return the total number of **provinces** (connected components).",
        "`V x V` binary adjacency matrix `adj`.", "Integer number of provinces.",
        ["Traverse the adjacency matrix row directly during DFS instead of building an extra adjacency list — keeps auxiliary space strictly `O(V)` instead of `O(V^2)`!"],
        "`[[1,0,1],[0,1,0],[1,0,1]]` -> `2`; `[[1,0,0,1],[0,1,1,0],[0,1,1,0],[1,0,0,1]]` -> `2`.",
        ["A province IS just a connected component (#322). Because the input is already given as an `n x n` matrix (`O(V^2)` entries), DFS can simply scan row `adj[node][0..V-1]` directly without allocating an extra `O(V^2)` adjacency list!"],
        [ap_obj("a1", "Direct Adjacency-Matrix Component DFS (`O(V^2)` Time, `O(V)` Aux Space)", "optimal", True, "For each unvisited city `i`, increment `provinces` and run DFS scanning row `adj[node][0..V-1]` directly.",
                "Every row is scanned at most once across the entire run, matching input size `O(V^2)` while saving `O(E)` extra adjacency list memory.",
                ["Allocate `vis(V, 0)` and `count = 0`.", "Loop `i = 0..V-1`: if `!vis[i]`, `count++` and `dfs(i, adj, vis)` scanning `adj[node][it] == 1 && !vis[it]`."],
                c325, "2\n2",
                make_trace("p325-d1", "[[1,0,1],[0,1,0],[1,0,1]]", ["i", "!vis[i]?", "DFS Reach", "count"], [
                    [0, "Yes", "0 -> 2", 1], [1, "Yes", "1 (isolated)", 2], [2, "No", "-", "2"],
                ]), "O(V^2)", "O(V)", "Each of V rows inspected once (`O(V^2)`); DFS uses only `O(V)` visited + stack (PDF converted to adjList unnecessarily using `O(V + E)` extra space).", "Disjoint Set Union (#360) also counts provinces smoothly if edges arrive dynamically.", vis="graph")],
        "Scan `adj[node][j]` directly inside DFS/BFS — NO need to convert the matrix into an adjacency list (`O(V)` extra space, `O(V^2)` time)!",
        "Number of provinces / friend circles from an n x n adjacency matrix.",
        ["Doubly adding edges `(i, j)` AND `(j, i)` while iterating full `0..V-1 x 0..V-1` matrix (PDF did `adjList[i].push_back(j); adjList[j].push_back(i);`, duplicating every edge!)."],
        ["All isolated cities -> `V`", "Single all-1s clique -> `1`"],
        "Always check whether DFS can scan the `V x V` matrix row directly — cleaner code and less memory!",
        "Loop `0..V-1`: DFS directly on `adj[node][j] == 1` unvisited neighbors -> `O(V^2)` time, `O(V)` space.",
        ["Eliminated unnecessary `O(V^2)` matrix-to-list copy (which also added every undirected edge twice in PDF p. 1389) by scanning `adj[node][j]` directly."], [322, 326]
    )

    # #326 Connected Components (Edge List -> Adjacency List + BFS)
    c326 = INC + """int countComponents(int V, const vector<vector<int>>& edges) {
    vector<vector<int>> adj(V);
    for (const auto& e : edges) {
        adj[e[0]].push_back(e[1]);
        adj[e[1]].push_back(e[0]);
    }
    vector<int> visited(V, 0);
    int components = 0;
    for (int i = 0; i < V; i++) {
        if (!visited[i]) {
            components++;
            queue<int> q;
            q.push(i);
            visited[i] = 1;
            while (!q.empty()) {
                int node = q.front();
                q.pop();
                for (int nbr : adj[node]) {
                    if (!visited[nbr]) {
                        visited[nbr] = 1;
                        q.push(nbr);
                    }
                }
            }
        }
    }
    return components;
}

int main() {
    cout << countComponents(5, {{0,1},{1,2},{3,4}}) << "\\n";
    cout << countComponents(7, {{0,1},{1,2},{2,3},{4,5}}) << "\\n";
    return 0;
}"""
    std_problem(
        326, "Connected Components & Flood Fill", ["Edge-List Graph Build + Multi-Component BFS"],
        "Given `V` vertices (`0..V-1`) and an undirected edge list `edges`, return the number of connected components in the graph.",
        "`V` and edge list `edges`.", "Number of connected components.",
        ["Convert edge list into undirected `adj(V)` once, then count distinct BFS starts (`!visited[i]`) across `0..V-1`"],
        "`V=5, [[0,1],[1,2],[3,4]] -> 2`; `V=7, [[0,1],[1,2],[2,3],[4,5]] -> 3` (`{6}` isolated!).",
        ["Vertices with no incident edges (like `6` in Example 2) never appear inside `edges`, so looping `0..V-1` with BFS discovers both edge-connected groups and degree-0 isolated vertices cleanly."],
        [ap_obj("a1", "Undirected Adjacency List + Outer-Loop BFS (`O(V + E)`)", "optimal", True, "Build `adj` from `edges`; iterate `0..V-1` launching BFS on each unvisited node and counting starts.",
                "Iterative BFS avoids recursion stack overflow on skewed chain components of length 10^5.",
                ["Build symmetric `adj(V)` from `edges`.", "Maintain `visited(V, 0)` and `components = 0`.", "Loop `i = 0..V-1`: if `!visited[i]`, `components++` and BFS-mark reachable nodes."],
                c326, "2\n3",
                make_trace("p326-d1", "V=7, [[0,1],[1,2],[2,3],[4,5]]", ["Start i", "BFS Component", "components"], [
                    [0, "{0, 1, 2, 3}", 1], [4, "{4, 5}", 2], [6, "{6}", 3],
                ]), "O(V + E)", "O(V + E)", "Builds `O(E)` adjacency list and visits each node once.", "With DSU (#360), you don't even need the `adj` list (`O(V)` space instead of `O(V + E)`!).", stl=["queue"], vis="graph")],
        "Build `adj(V)` -> loop `0..V-1`: count each `!visited[i]` and BFS-fill its component (or use DSU in `O(V)` space!).",
        "Count connected components given V vertices and an edge list.",
        ["Iterating only over nodes appearing inside `edges` — drops isolated degree-0 vertices completely!"],
        ["Empty edge list `edges = {}` -> `V` components", "Zero vertices `V = 0` -> `0`"],
        "Mention DSU (`components = V` initially, decrement on each successful union) to drop space from `O(V + E)` to `O(V)`!",
        "Symmetric `adj` + `0..V-1` BFS starts = component count in `O(V + E)`.",
        [], [322, 325, 360]
    )

    # #327 Rotten Oranges
    c327 = INC + """int orangesRotting(vector<vector<int>> grid) {
    if (grid.empty() || grid[0].empty()) return 0;
    int m = (int)grid.size(), n = (int)grid[0].size();
    int fresh = 0, minutes = 0;
    queue<pair<int, int>> q;
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < n; j++) {
            if (grid[i][j] == 2) q.push({i, j});
            else if (grid[i][j] == 1) fresh++;
        }
    }
    int dx[4] = {-1, 0, 1, 0}, dy[4] = {0, 1, 0, -1};
    while (!q.empty() && fresh > 0) {
        int k = (int)q.size();
        while (k--) {
            auto [x, y] = q.front();
            q.pop();
            for (int d = 0; d < 4; d++) {
                int nx = x + dx[d], ny = y + dy[d];
                if (nx >= 0 && ny >= 0 && nx < m && ny < n && grid[nx][ny] == 1) {
                    grid[nx][ny] = 2;
                    fresh--;
                    q.push({nx, ny});
                }
            }
        }
        minutes++;
    }
    return fresh == 0 ? minutes : -1;
}

int main() {
    cout << orangesRotting({{2,1,1},{1,1,0},{0,1,1}}) << "\\n";
    cout << orangesRotting({{2,1,1},{0,1,1},{1,0,1}}) << "\\n";
    return 0;
}"""
    std_problem(
        327, "Grid Multi-Source BFS", ["Multi-Source Level-Synchronized Grid BFS"],
        "In an `m x n` grid (`0` empty, `1` fresh, `2` rotten), every minute fresh oranges 4-directionally adjacent to a rotten orange rot simultaneously. Return minimum minutes until ZERO fresh oranges remain, or `-1` if impossible.",
        "`m x n` integer grid.", "Minimum minutes to rot all oranges, or `-1`.",
        ["Enque ALL initial `2`s together BEFORE starting BFS (multi-source simultaneously!)", "Check `while (!q.empty() && fresh > 0)` so no trailing minute is counted after all fresh oranges have rotted (and `fresh == 0` grid initially returns `0` cleanly)!"],
        "`[[2,1,1],[1,1,0],[0,1,1]] -> 4`; `[[2,1,1],[0,1,1],[1,0,1]] -> -1` (`(2,0)` unreachable).",
        ["All initially rotten oranges rot their neighbors **in parallel** each minute — so enqueue ALL `2`s at `t = 0` and process exact level batches (`k = q.size()`).",
         "Mutating `grid[nx][ny] = 2` directly avoids an extra `vis` matrix, and looping `while (!q.empty() && fresh > 0)` prevents counting an extra empty minute at the end!"],
        [ap_obj("a1", "Multi-Source Level-Batched BFS (`O(M * N)`)", "optimal", True, "Enqueue all `2`s and count `fresh` `1`s; expand `q.size()` waves while `fresh > 0`, returning `minutes` iff `fresh == 0`.",
                "Level-synchronized BFS matches simultaneous 1-minute wave propagation and finds minimum time to every cell.",
                ["Scan grid: push every `2` into `q`, count `fresh` (`grid == 1`).", "While `!q.empty() && fresh > 0`: pop `q.size()` cells, rot valid `1` neighbors (`=2`, `fresh--`, push), increment `minutes`.", "Return `fresh == 0 ? minutes : -1`."],
                c327, "4\n-1",
                make_trace("p327-d1", "[[2,1,1],[1,1,0],[0,1,1]] (fresh=6)", ["Minute", "Newly Rotted", "fresh left"], [
                    [1, "(0,1), (1,0)", 4], [2, "(0,2), (1,1)", 2], [3, "(2,1)", 1], [4, "(2,2)", "0 -> STOP (4)!"],
                ]), "O(M * N)", "O(M * N)", "Each cell enters queue at most once (`<= M*N`).", "If grid input shouldn't be mutated, pass by value (copy) or allocate `vis`.", stl=["queue"], vis="graph")],
        "Multi-source BFS: push ALL initial `2`s at t=0, track `fresh`, loop `while (!q.empty() && fresh > 0)` incrementing `minutes` per level!",
        "Simultaneous spread in grid (rotten oranges / fire / infection) finding min time.",
        ["Running DFS instead of BFS (DFS measures single-source path length, not minimum simultaneous parallel spread!).", "Incrementing `minutes` even on the last empty wave (`0` fresh rotted) — `&& fresh > 0` eliminates off-by-one bugs!"],
        ["Zero fresh oranges initially (`[[0]]` or `[[2, 0]]`) -> `0` minutes", "Unreachable fresh orange `(2, 0)` -> `-1`"],
        "Always check empty/no-fresh grid -> `0`! Using `fresh` counter is cleaner and safer than `tot == cnt` + checking `!rotten.empty()`.",
        "Enqueue all initial `2`s; wave-BFS `while (!q.empty() && fresh > 0)` mutating `1->2` -> `fresh == 0 ? minutes : -1`.",
        ["Added unreachable `-1` test case and guarded `fresh > 0` cleanly in loop condition."], [331, 328]
    )

    # #328 Flood Fill Algorithm
    c328 = INC + """void dfs(int row, int col, vector<vector<int>>& ans, const vector<vector<int>>& image,
         int newColor, const int delRow[], const int delCol[], int iniColor) {
    ans[row][col] = newColor;
    int n = (int)image.size(), m = (int)image[0].size();
    for (int i = 0; i < 4; i++) {
        int nrow = row + delRow[i], ncol = col + delCol[i];
        if (nrow >= 0 && nrow < n && ncol >= 0 && ncol < m &&
            image[nrow][ncol] == iniColor && ans[nrow][ncol] != newColor) {
            dfs(nrow, ncol, ans, image, newColor, delRow, delCol, iniColor);
        }
    }
}

vector<vector<int>> floodFill(const vector<vector<int>>& image, int sr, int sc, int newColor) {
    int iniColor = image[sr][sc];
    vector<vector<int>> ans = image;
    if (iniColor == newColor) return ans;
    int delRow[4] = {-1, 0, 1, 0}, delCol[4] = {0, 1, 0, -1};
    dfs(sr, sc, ans, image, newColor, delRow, delCol, iniColor);
    return ans;
}

int main() {
    auto res = floodFill({{1,1,1},{1,1,0},{1,0,1}}, 1, 1, 2);
    for (const auto& row : res) {
        for (size_t j = 0; j < row.size(); j++) cout << (j ? " " : "") << row[j];
        cout << "\\n";
    }
    return 0;
}"""
    std_problem(
        328, "Connected Components & Flood Fill", ["4-Directional Grid Component Recolor"],
        "Given an `n x m` pixel color grid, start cell `(sr, sc)`, and `newColor`, flood-fill all 4-directionally connected cells sharing `image[sr][sc]`'s initial color with `newColor`.",
        "Matrix `image`, coordinates `(sr, sc)`, and integer `newColor`.", "Recolored `image` copy.",
        ["Early exit `if (iniColor == newColor) return ans;` avoids wasted DFS (and prevents infinite loops when mutating in-place without checking `ans != newColor`)!"],
        "`[[1,1,1],[1,1,0],[1,0,1]]` from `(1,1)` with `newColor=2` -> `[[2,2,2],[2,2,0],[2,0,1]]` (`(2,2)` untouched!).",
        ["Start at `(sr, sc)` saving `iniColor = image[sr][sc]`. Paint `ans[row][col] = newColor` before recursing so `ans[nrow][ncol] != newColor` doubles as our `visited` check!"],
        [ap_obj("a1", "Recursive 4-Way Grid DFS (`O(N * M)`)", "optimal", True, "Guard `iniColor == newColor`, copy `image` to `ans`, paint `ans[r][c] = newColor`, and recurse into 4-neighbors matching `iniColor` & uncolored.",
                "Setting color on entry prevents revisiting and isolates the exact connected region.",
                ["Record `iniColor = image[sr][sc]`; return immediately if equal to `newColor`.", "Copy `ans = image`; DFS from `(sr, sc)` setting `newColor` and checking `image[nr][nc] == iniColor && ans[nr][nc] != newColor`."],
                c328, "2 2 2\n2 2 0\n2 0 1",
                make_trace("p328-d1", "(1,1), iniColor=1, newColor=2", ["Cell (r,c)", "Valid 1 Neighbors", "Painted?"], [
                    ["(1,1)", "(0,1), (1,0)", "2"], ["(0,1)->(0,0),(0,2)", "connected 1s", "2"],
                    ["(1,0)->(2,0)", "corner (2,2) blocked by 0s", "Final bottom row: 2 0 1"],
                ]), "O(N * M)", "O(N * M)", "Each pixel painted at most once; recursion stack depth up to `N * M`.", "For huge 1000x1000 grids, iterative BFS queue avoids call stack overflow cleanly.", vis="graph")],
        "ALWAYS guard `if (iniColor == newColor) return ans;` first, paint BEFORE recursing, and check `ans[nr][nc] != newColor`!",
        "Flood fill / paint bucket connected region recolor.",
        ["Omitting `iniColor == newColor` check while omitting `ans != newColor` -> infinite recursion Stack Overflow!"],
        ["`newColor == iniColor` -> return immediately", "Disconnected same-color corner `(2,2)` remains `1`"],
        "Mention why copying `image` avoids mutating caller state vs in-place optimization.",
        "Guard `iniColor==newColor`, paint `ans[r][c]=newColor`, 4-way DFS on matching uncolored neighbors in `O(NM)`.",
        ["Added `if (iniColor == newColor) return ans;` short-circuit and removed trailing spaces."], [327, 332]
    )

    # #329 Detect Cycle in Undirected Graph (BFS)
    c329 = INC + """bool detect(int src, const vector<vector<int>>& adj, vector<int>& vis) {
    vis[src] = 1;
    queue<pair<int, int>> q;
    q.push({src, -1});
    while (!q.empty()) {
        auto [node, parent] = q.front();
        q.pop();
        for (int adjacentNode : adj[node]) {
            if (!vis[adjacentNode]) {
                vis[adjacentNode] = 1;
                q.push({adjacentNode, node});
            } else if (adjacentNode != parent) {
                return true;
            }
        }
    }
    return false;
}

bool isCycleBFS(int V, const vector<vector<int>>& adj) {
    vector<int> vis(V, 0);
    for (int i = 0; i < V; i++) {
        if (!vis[i] && detect(i, adj, vis)) return true;
    }
    return false;
}

int main() {
    vector<vector<int>> treeAdj = {{}, {2}, {1, 3}, {2}};
    vector<vector<int>> cycAdj = {{}, {2, 3}, {1, 3}, {1, 2}};
    cout << boolalpha << isCycleBFS(4, treeAdj) << " " << isCycleBFS(4, cycAdj) << "\\n";
    return 0;
}"""
    std_problem(
        329, "Cycle Detection", ["Undirected Parent-Tracked BFS"],
        "Detect whether an undirected graph with `V` vertices contains any cycle using **Breadth First Search (BFS)**.",
        "Vertex count `V` and adjacency list `adj`.", "`true` if cycle exists, `false` otherwise.",
        ["Store `{node, parent}` inside BFS queue — seeing an already-visited neighbor ONLY proves a cycle when `adjacentNode != parent`!", "Loop over all `0..V-1` unvisited components"],
        "Chain `1-2-3 -> false`; triangle `1-2-3-1 -> true`.",
        ["In an undirected graph every edge `(u, v)` appears in BOTH `adj[u]` and `adj[v]`, so stepping from `parent` to `node` trivially leaves `parent` already visited! Pushing `{node, parent}` distinguishes harmless back-edges to `parent` from true cross-edges (`adjacentNode != parent`) forming a cycle."],
        [ap_obj("a1", "Multi-Component `{node, parent}` Queue BFS (`O(V + 2E)`)", "optimal", True, "Run BFS per unvisited component tracking `{node, parent}`; return `true` if any visited neighbor is NOT `parent`.",
                "If two distinct BFS paths converge on a vertex `v` (`adjacentNode != parent`), their union forms a cycle.",
                ["Loop `i = 0..V-1`: if `!vis[i]`, push `{i, -1}` and set `vis[i] = 1`.", "Pop `{node, parent}`: for `nbr` in `adj[node]`: if unvisited mark+push `{nbr, node}`; else if `nbr != parent` return `true`."],
                c329, "false true",
                make_trace("p329-d1", "Triangle 1-2-3-1 from src=1", ["Pop (node, parent)", "Neighbor check", "Outcome"], [
                    ["(1, -1)", "2, 3 unvisited", "push (2,1), (3,1)"],
                    ["(2, 1)", "1==parent (ok); 3 visited & 3 != 1!", "CYCLE DETECTED -> true!"],
                ]), "O(V + 2E)", "O(V)", "Visits every vertex and edge at most once across components.", "Handles disconnected components cleanly (fixed VLA `int vis[V]`).", stl=["queue"], vis="graph")],
        "Push `{node, parent}` in queue: a visited neighbor means CYCLE **iff** `nbr != parent` (and wrap components in `0..V-1` loop)!",
        "Undirected graph cycle check using BFS.",
        ["Returning `true` for ANY visited neighbor without `adjacentNode != parent` — immediately flags the parent edge `node -> parent` as a false cycle!"],
        ["Tree with no cycles -> `false`", "Cycle hiding in component #2 while component #1 is a tree"],
        "Contrast undirected cycle check (`nbr != parent` sufficient!) vs directed graph (#338/#341 needing `pathVis` / Kahn's!) clearly.",
        "Queue `{node, parent}` over all components: visited neighbor `!= parent` proves cycle in `O(V + 2E)`.",
        ["Replaced PDF's non-ISO VLA `int vis[V] = {0}` with `std::vector<int>` and tested both acyclic and cyclic cases."], [330, 338, 341]
    )

    # #330 Detect Cycle in Undirected Graph (DFS)
    c330 = INC + """bool dfs(int node, int parent, const vector<vector<int>>& adj, vector<int>& visited) {
    visited[node] = 1;
    for (int neighbor : adj[node]) {
        if (!visited[neighbor]) {
            if (dfs(neighbor, node, adj, visited)) return true;
        } else if (neighbor != parent) {
            return true;
        }
    }
    return false;
}

bool isCycleDFS(int V, const vector<vector<int>>& adj) {
    vector<int> visited(V, 0);
    for (int i = 0; i < V; i++) {
        if (!visited[i] && dfs(i, -1, adj, visited)) return true;
    }
    return false;
}

int main() {
    vector<vector<int>> adj(5);
    auto add = [&](int u, int v) { adj[u].push_back(v); adj[v].push_back(u); };
    add(0, 1); add(1, 2); add(2, 3); add(3, 4); add(4, 1);
    cout << boolalpha << isCycleDFS(5, adj) << "\\n";
    return 0;
}"""
    std_problem(
        330, "Cycle Detection", ["Undirected Parent-Tracked DFS"],
        "Detect whether an undirected graph contains any cycle using **Depth First Search (DFS)**.",
        "Vertex count `V` and adjacency list `adj`.", "`true` if cycle exists, `false` otherwise.",
        ["Pass `parent` as DFS parameter (`-1` at root) and return `true` immediately when encountering `visited[nbr] && nbr != parent`"],
        "`0 - 1 - 2 - 3 - 4 - 1` (`1-2-3-4-1` cycle) -> `true`.",
        ["In undirected DFS, you do NOT need a separate `pathVis` array (unlike directed graphs #338) because undirected reachability is symmetric — reaching ANY previously visited vertex other than your immediate `parent` MUST form a cycle!"],
        [ap_obj("a1", "Parent-Parameterized Multi-Component DFS (`O(V + 2E)`)", "optimal", True, "Call `dfs(i, -1)` per unvisited node; return `true` on any `visited[nbr] && nbr != parent`.",
                "Because edges are bidirectional, no cross-component 'diamond without cycle' exists in undirected graphs — any non-parent revisit closes a cycle!",
                ["Loop `i = 0..V-1`: if `!visited[i] && dfs(i, -1)` return `true`.", "Inside `dfs`: mark visited; for unvisited `nbr` recurse `dfs(nbr, node)`; else if `nbr != parent` return `true`."],
                c330, "true",
                make_trace("p330-d1", "0-1-2-3-4-1", ["Call (node, parent)", "Neighbor", "Status"], [
                    ["(0,-1)->(1,0)->(2,1)->(3,2)->(4,3)", "4 sees nbr=1 (visited & 1 != 3!)", "CYCLE -> true!"],
                ]), "O(V + 2E)", "O(V)", "Visits every vertex once and scans all undirected adjacency entries.", "Recursion stack reaches `O(V)` on long paths.", vis="graph")],
        "Undirected DFS needs ONLY `visited[]` + `parent`: `else if (nbr != parent) return true;` across all unvisited components!",
        "Undirected cycle check via DFS.",
        ["Forgetting `return true;` propagation when recursive call `if (dfs(...))` returns `true`!", "Wrongly adding `pathVis` to an undirected graph (unnecessary complexity) OR forgetting `pathVis` in a directed graph (#338)."],
        ["Single-node self-loop `(u, u)`: `parent` is not `u` -> wait! In `dfs(u, parent)`, `u` itself has `nbr == u != parent`, detected cleanly as self-loop cycle!"],
        "Highlight the exact invariant difference between Undirected DFS (`neighbor != parent`) vs Directed DFS (`pathVis[neighbor]` #338)!",
        "DFS passing `(node, parent)`: return `true` whenever `visited[nbr] && nbr != parent` (`O(V + 2E)`).",
        ["Replaced PDF's non-ISO VLA `vector<int> adj[V]` with `std::vector<vector<int>>` cleanly."], [329, 338]
    )

    # #331 Distance of Nearest Cell having 1
    c331 = INC + """vector<vector<int>> nearest(const vector<vector<int>>& grid) {
    int n = (int)grid.size(), m = (int)grid[0].size();
    vector<vector<int>> vis(n, vector<int>(m, 0));
    vector<vector<int>> dist(n, vector<int>(m, 0));
    queue<pair<pair<int, int>, int>> q;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (grid[i][j] == 1) {
                q.push({{i, j}, 0});
                vis[i][j] = 1;
            }
        }
    }
    int delrow[4] = {-1, 0, 1, 0}, delcol[4] = {0, 1, 0, -1};
    while (!q.empty()) {
        auto [cell, steps] = q.front();
        q.pop();
        int r = cell.first, c = cell.second;
        dist[r][c] = steps;
        for (int k = 0; k < 4; k++) {
            int nr = r + delrow[k], nc = c + delcol[k];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m && !vis[nr][nc]) {
                vis[nr][nc] = 1;
                q.push({{nr, nc}, steps + 1});
            }
        }
    }
    return dist;
}

int main() {
    auto ans = nearest({{0,1,1,0},{1,1,0,0},{0,0,1,1}});
    for (const auto& row : ans) {
        for (size_t j = 0; j < row.size(); j++) cout << (j ? " " : "") << row[j];
        cout << "\\n";
    }
    return 0;
}"""
    std_problem(
        331, "Grid Multi-Source BFS", ["All-Ones Simultaneous Multi-Source BFS"],
        "Given an `N x M` binary grid, find for EVERY cell the shortest 4-directional (Manhattan) distance to the nearest cell containing `1` (`0` for cells already containing `1`).",
        "Binary grid of `0`s and `1`s.", "`N x M` distance matrix.",
        ["Start BFS from ALL `1`s simultaneously at distance `0` — running single-source BFS from every `0` would take `O((NM)^2)` and TLE!"],
        "`[[0,1,1,0],[1,1,0,0],[0,0,1,1]]` -> `[[1,0,0,1],[0,0,1,1],[1,1,0,0]]`.",
        ["Invert the question! Instead of asking each `0` 'where is my nearest `1`?', enqueue ALL `1` cells simultaneously with `steps = 0` so waves expand radially; the first wave to touch any `0` cell guarantees its exact shortest distance in single `O(N * M)` pass!"],
        [ap_obj("a1", "Multi-Source Simultaneous BFS from All `1`s (`O(N * M)`)", "optimal", True, "Push all `(r, c)` where `grid[r][c] == 1` with `dist = 0`, mark visited, and spread `steps + 1` to unvisited 4-neighbors.",
                "Multi-source FIFO expansion guarantees each cell is settled by the nearest `1` on first touch.",
                ["Initialize `vis`, `dist`, push all `1` cells `{ {i, j}, 0 }` marking `vis[i][j] = 1`.", "Pop `((r, c), steps)`, assign `dist[r][c] = steps`, push unvisited 4-neighbors with `steps + 1`."],
                c331, "1 0 0 1\n0 0 1 1\n1 1 0 0",
                make_trace("p331-d1", "0-1 Grid", ["Wave Dist", "Settled Cells"], [
                    [0, "All '1' cells"], [1, "(0,0),(0,3),(1,2),(1,3),(2,0),(2,1)"],
                ]), "O(N * M)", "O(N * M)", "Every grid cell is marked visited and queued once.", "Identical to LeetCode 542 (01 Matrix — swapping 0s and 1s!).", stl=["queue"], vis="graph")],
        "Flip perspective: start multi-source BFS simultaneously from ALL `1`s at `steps = 0` -> first arrival sets exact nearest distance in `O(NM)`!",
        "Nearest cell having 1 (or 0 in 01-Matrix) distance grid.",
        ["Launching a fresh BFS from every `0` cell (`O(N^2 * M^2)`) -> always TLE on 500x500 grids!"],
        ["Grid with 0-distance (`1`) everywhere -> all `0`s"],
        "Note 01-Matrix (LC 542) is the exact same algorithm searching from all `0`s instead of all `1`s!",
        "Multi-source BFS seeded with every `1` at step 0 settles all shortest distances in `O(N * M)`.",
        ["Removed trailing space on each output row cleanly."], [327, 333]
    )

    # #332 Surrounded Regions (Replace O's with X's)
    c332 = INC + """void dfs(int r, int c, vector<vector<int>>& vis, const vector<vector<char>>& mat) {
    vis[r][c] = 1;
    int n = (int)mat.size(), m = (int)mat[0].size();
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    for (int k = 0; k < 4; k++) {
        int nr = r + dr[k], nc = c + dc[k];
        if (nr >= 0 && nr < n && nc >= 0 && nc < m && !vis[nr][nc] && mat[nr][nc] == 'O') {
            dfs(nr, nc, vis, mat);
        }
    }
}

vector<vector<char>> solveSurroundedRegions(vector<vector<char>> mat) {
    if (mat.empty() || mat[0].empty()) return mat;
    int n = (int)mat.size(), m = (int)mat[0].size();
    vector<vector<int>> vis(n, vector<int>(m, 0));
    for (int j = 0; j < m; j++) {
        if (mat[0][j] == 'O' && !vis[0][j]) dfs(0, j, vis, mat);
        if (mat[n - 1][j] == 'O' && !vis[n - 1][j]) dfs(n - 1, j, vis, mat);
    }
    for (int i = 0; i < n; i++) {
        if (mat[i][0] == 'O' && !vis[i][0]) dfs(i, 0, vis, mat);
        if (mat[i][m - 1] == 'O' && !vis[i][m - 1]) dfs(i, m - 1, vis, mat);
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (mat[i][j] == 'O' && !vis[i][j]) mat[i][j] = 'X';
        }
    }
    return mat;
}

int main() {
    auto ans = solveSurroundedRegions({
        {'X','X','X','X'},
        {'X','O','X','X'},
        {'X','O','O','X'},
        {'X','O','X','X'},
        {'X','X','O','O'}
    });
    for (const auto& row : ans) {
        for (size_t j = 0; j < row.size(); j++) cout << (j ? " " : "") << row[j];
        cout << "\\n";
    }
    return 0;
}"""
    std_problem(
        332, "Boundary-Anchor Reverse Traversal", ["Boundary `'O'` Preservation DFS"],
        "Given an `N x M` matrix of `'X'` and `'O'`, capture all surrounded regions by flipping every `'O'` **completely enclosed** by `'X'` into `'X'` (leaving border-connected `'O'`s untouched).",
        "`N x M` character grid `mat`.", "Modified character grid.",
        ["Instead of checking interior `'O'` components for border leaks, start DFS directly FROM the 4 borders (`row 0, n-1, col 0, m-1`) on `'O'`s to shield every uncapturable group!"],
        "Middle 4 `'O'`s turn `'X'`, while bottom-right `'O'`s at `(4,2),(4,3)` touch the border and stay `'O'`.",
        ["An `'O'` survives capture IF AND ONLY IF a path of `'O'`s connects it to the outer perimeter! Running DFS/BFS inward from all boundary `'O'`s marks every safe `'O'`, leaving ONLY trapped interior `'O'`s unvisited -> flip them cleanly to `'X'`."],
        [ap_obj("a1", "Perimeter `'O'` Flood-Protect + Interior Flip (`O(N * M)`)", "optimal", True, "DFS from all `'O'`s on first/last row & first/last column marking `vis = 1`; afterward flip every unvisited `'O'` to `'X'`.",
                "Exactly complements boundary-connected safe cells.",
                ["Loop cols `0..m-1` on top & bottom rows (`0, n-1`) launching DFS on unvisited `'O'`.", "Loop rows `0..n-1` on left & right cols (`0, m-1`).", "Flip any cell with `mat[i][j] == 'O' && !vis[i][j]` to `'X'`."],
                c332, "X X X X\nX X X X\nX X X X\nX X X X\nX X O O",
                make_trace("p332-d1", "5x4 Grid", ["Phase", "Cells Visited / Flipped"], [
                    ["Perimeter scan", "(4,3) -> (4,2) marked safe (vis=1)"],
                    ["Interior sweep", "(1,1), (2,1), (2,2), (3,1) unvisited 'O' -> flipped to 'X'"],
                ]), "O(N * M)", "O(N * M)", "Each grid cell visited at most once during boundary DFS.", "In-place `#` temporary marker even eliminates the `vis` matrix!", vis="graph")],
        "Border-anchor trick: DFS inward from ALL perimeter `'O'`s (`row 0/n-1, col 0/m-1`) first -> every unvisited `'O'` gets flipped to `'X'`!",
        "Capture surrounded regions / shield border-connected cells.",
        ["Trying to detect enclosure mid-DFS with return values — much harder on U-shaped pockets touching borders on another side!"],
        ["1x1 or 2x2 grid -> every cell is on the border, so NO `'O'` can ever be flipped!"],
        "Mention Number of Enclaves (#333) immediately as the exact twin problem returning count instead of flipping!",
        "Boundary-`'O'` DFS marks safe components -> flip all remaining unvisited `'O'`s to `'X'` in `O(NM)`.",
        ["Added empty-grid guard and removed trailing spaces."], [333, 328]
    )

    # #333 Number of Enclaves
    c333 = INC + """int numberOfEnclaves(const vector<vector<int>>& grid) {
    if (grid.empty() || grid[0].empty()) return 0;
    int n = (int)grid.size(), m = (int)grid[0].size();
    vector<vector<int>> vis(n, vector<int>(m, 0));
    queue<pair<int, int>> q;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if ((i == 0 || j == 0 || i == n - 1 || j == m - 1) && grid[i][j] == 1) {
                vis[i][j] = 1;
                q.push({i, j});
            }
        }
    }
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    while (!q.empty()) {
        auto [r, c] = q.front();
        q.pop();
        for (int k = 0; k < 4; k++) {
            int nr = r + dr[k], nc = c + dc[k];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m && !vis[nr][nc] && grid[nr][nc] == 1) {
                vis[nr][nc] = 1;
                q.push({nr, nc});
            }
        }
    }
    int cnt = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (grid[i][j] == 1 && !vis[i][j]) cnt++;
        }
    }
    return cnt;
}

int main() {
    cout << numberOfEnclaves({{0,0,0,0},{1,0,1,0},{0,1,1,0},{0,0,0,0}}) << "\\n";
    return 0;
}"""
    std_problem(
        333, "Boundary-Anchor Reverse Traversal", ["Multi-Source Perimeter BFS Count"],
        "Given an `N x M` binary grid (`0` sea, `1` land), return the count of **enclave** land cells from which you CANNOT walk off the grid boundary via 4-directional land moves.",
        "`N x M` binary grid.", "Count of interior land enclaves.",
        ["Exact twin of Surrounded Regions (#332): push all boundary `1`s into BFS queue, mark reachable `1`s, and count remaining unvisited `1`s!"],
        "`[[0,0,0,0],[1,0,1,0],[0,1,1,0],[0,0,0,0]]` -> `3` (`(1,2),(2,1),(2,2)` cannot reach border, whereas `(1,0)` CAN).",
        ["Enqueue all land cells touching row `0`, row `n-1`, col `0`, or col `m-1`. BFS floods all boundary-escaping land, so simply count remaining unvisited `1`s!"],
        [ap_obj("a1", "Boundary Multi-Source Land BFS (`O(N * M)`)", "optimal", True, "Enqueue all perimeter `1` cells, BFS-mark reachable land, then count unvisited `1` cells.",
                "Any land cell not reachable from the perimeter cannot possibly reach the perimeter.",
                ["Push every `(i, j)` on perimeter with `grid[i][j] == 1` into queue + `vis`.", "Drain 4-way BFS over `1` cells.", "Count cells where `grid[i][j] == 1 && !vis[i][j]`."],
                c333, "3",
                make_trace("p333-d1", "4x4 Land/Sea Grid", ["Step", "Marked/Counted Cells"], [
                    ["Border BFS", "(1,0) on left edge marked safe"],
                    ["Count unvisited 1s", "(1,2), (2,1), (2,2) -> count = 3"],
                ]), "O(N * M)", "O(N * M)", "Iterative BFS handles up to 500x500 grids safely without recursion stack risk.", "Exact iterative twin of #332.", stl=["queue"], vis="graph")],
        "Border-anchor BFS: push ALL boundary `1`s -> flood-mark -> count remaining unvisited `1`s (`O(NM)`)!",
        "Count land cells unable to walk off grid boundary.",
        ["Checking border reachability separately from each `1` (`O((NM)^2)`) instead of flooding inward from the borders once!"],
        ["All sea `0`s -> `0`", "All land `1`s -> `0` (all connected to border!)"],
        "BFS here avoids recursive stack overflow on adversarial 500x500 snake paths that might crash DFS!",
        "Multi-source BFS from perimeter `1`s marks escapable land; unvisited `1` count = enclaves.",
        [], [332, 336]
    )

    # #334 Word Ladder - I
    c334 = INC + """int wordLadderLength(const string& startWord, const string& targetWord, const vector<string>& wordList) {
    unordered_set<string> st(wordList.begin(), wordList.end());
    if (!st.count(targetWord)) return 0;
    queue<pair<string, int>> q;
    q.push({startWord, 1});
    st.erase(startWord);
    while (!q.empty()) {
        auto [word, steps] = q.front();
        q.pop();
        if (word == targetWord) return steps;
        for (int i = 0; i < (int)word.size(); i++) {
            char original = word[i];
            for (char ch = 'a'; ch <= 'z'; ch++) {
                word[i] = ch;
                if (st.count(word)) {
                    st.erase(word);
                    q.push({word, steps + 1});
                }
            }
            word[i] = original;
        }
    }
    return 0;
}

int main() {
    cout << wordLadderLength("der", "dfs", {"des","der","dfr","dgt","dfs"}) << "\\n";
    cout << wordLadderLength("gedk", "geek", {"geek","gefk"}) << "\\n";
    return 0;
}"""
    std_problem(
        334, "Word Transformations (Implicit Graph BFS)", ["Implicit 26-Letter Single-Char BFS"],
        "Given `startWord`, `targetWord`, and unique equal-length words `wordList`, find the **minimum word-count length** of a transformation from `startWord` to `targetWord` changing `1` lowercase character per step (all intermediates & target must lie in `wordList`). Return `0` if impossible.",
        "`startWord`, `targetWord`, and `wordList`.", "Minimum sequence length (counting both endpoints), or `0`.",
        ["Delete each visited word from `unordered_set` ON PUSH (acts as `visited`), preventing `O(N)` revisits", "Try `26 * L` character mutations (`L = word.length()`) instead of building an `O(N^2 * L)` explicit graph!"],
        "`\"der\" -> \"dfr\" -> \"dfs\"` = `3`; `\"gedk\" -> \"geek\"` = `2`.",
        ["Model each word as a graph vertex without building an `N x N` edge list: mutating every character `0..L-1` through `'a'..'z'` discovers all 1-edit neighbors in `O(26 * L)` time! Running BFS from `{startWord, 1}` guarantees shortest length upon first popping `targetWord`."],
        [ap_obj("a1", "Implicit BFS + On-Push Set Erase (`O(N * L * 26)`)", "optimal", True, "Hash `wordList` in `unordered_set`, run BFS trying all `26 * L` mutations per popped word, erasing matched words immediately.",
                "Unweighted shortest path in implicit word graph; erasing on push ensures every word is queued at most once.",
                ["Insert `wordList` into `unordered_set st`; early return `0` if `targetWord` missing.", "Erase `startWord` and push `{startWord, 1}`.", "Mutate each index `'a'..'z'`; on hit in `st`, erase and push `{word, steps + 1}`."],
                c334, "3\n2",
                make_trace("p334-d1", "der -> dfs", ["Popped (word, steps)", "Set Hits", "Remaining Set"], [
                    ["(\"der\", 1)", "\"des\", \"dfr\"", "{dgt, dfs}"],
                    ["(\"des\", 2)", "\"dfs\" -> push (\"dfs\", 3)", "{dgt}"],
                    ["(\"dfr\", 2) -> (\"dfs\", 3)", "Match targetWord!", "return 3"],
                ]), "O(N * L * 26)", "O(N * L)", "At most N words enter queue, each trying `26 * L` mutations with `O(L)` hashing.", "When `N` is tiny vs `26*L` (long strings), pairwise `O(N^2 * L)` check is faster; bidirectional BFS cuts search radius further.", stl=["unordered_set", "queue"], vis="graph")],
        "Never build an `O(N^2)` graph — mutate `word[i] = 'a'..'z'` inside BFS (`O(N * L * 26)`) and `st.erase(word)` immediately ON PUSH!",
        "Shortest single-character word transformation chain.",
        ["Forgetting to restore `word[i] = original` after testing `'a'..'z'` -> corrupts subsequent positions!", "Using BFS without erasing from `st` -> infinite ping-pong between two words!"],
        ["targetWord not in wordList -> return `0` early", "startWord absent from wordList is allowed (starts at step 1)"],
        "Bidirectional BFS from both `startWord` and `targetWord` shrinks branching factor dramatically in large dictionaries!",
        "Implicit BFS mutating `'a'..'z'` per char (`26*L`) and erasing set hits on push -> `O(N * L * 26)`.",
        ["Added early exit when `targetWord` is absent from `wordList`."], [335]
    )

    # #335 Word Ladder - II
    c335 = INC + """vector<vector<string>> findSequences(const string& beginWord, const string& endWord, const vector<string>& wordList) {
    unordered_set<string> st(wordList.begin(), wordList.end());
    vector<vector<string>> ans;
    if (!st.count(endWord)) return ans;
    queue<vector<string>> q;
    q.push({beginWord});
    vector<string> usedOnLevel = {beginWord};
    int level = 0;
    while (!q.empty()) {
        vector<string> vec = q.front();
        q.pop();
        if ((int)vec.size() > level) {
            level++;
            for (const string& w : usedOnLevel) st.erase(w);
            usedOnLevel.clear();
        }
        string word = vec.back();
        if (word == endWord) {
            if (ans.empty() || ans[0].size() == vec.size()) ans.push_back(vec);
            continue;
        }
        for (int i = 0; i < (int)word.size(); i++) {
            char original = word[i];
            for (char c = 'a'; c <= 'z'; c++) {
                word[i] = c;
                if (st.count(word)) {
                    vec.push_back(word);
                    q.push(vec);
                    usedOnLevel.push_back(word);
                    vec.pop_back();
                }
            }
            word[i] = original;
        }
    }
    return ans;
}

int main() {
    auto ans = findSequences("der", "dfs", {"des","der","dfr","dgt","dfs"});
    sort(ans.begin(), ans.end());
    for (const auto& seq : ans) {
        for (size_t i = 0; i < seq.size(); i++) cout << (i ? " " : "") << seq[i];
        cout << "\\n";
    }
    return 0;
}"""
    std_problem(
        335, "Word Transformations (Implicit Graph BFS)", ["Level-Deferred Erasure BFS"],
        "Given `beginWord`, `endWord`, and `wordList`, return **ALL shortest transformation sequences** from `beginWord` to `endWord`.",
        "`beginWord`, `endWord`, and `wordList`.", "All shortest transformation sequences.",
        ["CRITICAL: Do NOT erase a word from `st` mid-level (`usedOnLevel` batch-erases ONLY when moving to `level + 1`) — otherwise the second path sharing the same next word gets blocked!"],
        "`der -> dfs`: outputs BOTH `der des dfs` and `der dfr dfs`.",
        ["In Word Ladder I (#334), erasing a neighbor on push was safe because only ONE shortest path length was needed. Here MULTIPLE paths at depth `d` may share the SAME word `\"dfs\"` at depth `d + 1`!",
         "Wait until the queue transitions past the entire current BFS depth (`(int)vec.size() > level`) before erasing all words in `usedOnLevel`."],
        [ap_obj("a1", "Level-Batched Erasure Path-Queue BFS", "optimal", True, "Buffer newly reached words in `usedOnLevel` and erase them from `st` only when advancing to the next depth `level`.",
                "Allows distinct valid shortest prefixes at depth `d` to converge onto the same vertex at depth `d + 1` without admitting longer paths at depth `d + 2`.",
                ["Push `{beginWord}` into `q`, `usedOnLevel = {beginWord}`.", "On pop: if `(int)vec.size() > level`, flush & erase `usedOnLevel` from `st`.", "If `vec.back() == endWord`, record if empty or same shortest length; else mutate chars pushing to `usedOnLevel` (don't erase from `st` immediately!)."],
                c335, "der des dfs\nder dfr dfs",
                make_trace("p335-d1", "der -> dfs", ["Level", "Paths in Queue", "Erased at level transition"], [
                    [1, "[der]", "erase der"],
                    [2, "[der,des], [der,dfr] -> both find dfs!", "dfs stays in st for BOTH paths!"],
                    [3, "[der,des,dfs], [der,dfr,dfs]", "erase dfs, collect both answers!"],
                ]), "O(N * L * 26 + S * L)", "O(N * L + S * L)", "Interview-friendly BFS; for strict LeetCode 126 memory limits, run BFS recording only `{word -> minStep}` then DFS backward from `endWord`!", "Storing full paths in BFS queue uses more memory than reverse-DAG backtracking on huge exponential diamond dictionaries.", stl=["unordered_set", "queue"], vis="graph")],
        "Defer `st.erase(...)` into `usedOnLevel` until `vec.size() > level` so all shortest paths reaching a word at depth `d+1` succeed!",
        "Find ALL shortest word ladder sequences.",
        ["Deleting a matched word immediately inside the `'a'..'z'` loop -> drops alternative shortest paths reaching that same word on that level!"],
        ["endWord absent -> `{}` cleanly", "Once shortest `endWord` paths are found, `continue` skips expanding past `endWord` unnecessarily"],
        "Mention the **Reverse DFS optimization** for LeetCode 126: store ONLY `distMap[word] = steps` during BFS, then backtrack from `endWord -> beginWord` (`steps - 1`) — zero path-vector copying in queue!",
        "Queue paths + `usedOnLevel` delayed set-erasure per depth transition -> all shortest sequences.",
        ["Added `endWord` missing check, `continue` after finding `endWord`, removed Hinglish text & trailing spaces."], [334]
    )

    # #336 Number of Islands
    c336 = INC + """void bfs(int row, int col, vector<vector<int>>& vis, const vector<vector<char>>& grid) {
    queue<pair<int, int>> q;
    q.push({row, col});
    vis[row][col] = 1;
    int n = (int)grid.size(), m = (int)grid[0].size();
    int delRow[8] = {-1, -1, -1, 0, 1, 1, 1, 0};
    int delCol[8] = {-1, 0, 1, 1, 1, 0, -1, -1};
    while (!q.empty()) {
        auto [r, c] = q.front();
        q.pop();
        for (int i = 0; i < 8; i++) {
            int nr = r + delRow[i], nc = c + delCol[i];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m && !vis[nr][nc] && grid[nr][nc] == '1') {
                vis[nr][nc] = 1;
                q.push({nr, nc});
            }
        }
    }
}

int numIslands(const vector<vector<char>>& grid) {
    if (grid.empty() || grid[0].empty()) return 0;
    int n = (int)grid.size(), m = (int)grid[0].size();
    vector<vector<int>> vis(n, vector<int>(m, 0));
    int count = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < m; j++) {
            if (!vis[i][j] && grid[i][j] == '1') {
                count++;
                bfs(i, j, vis, grid);
            }
        }
    }
    return count;
}

int main() {
    cout << numIslands({
        {'1','1','0','0','0'},
        {'1','1','0','0','0'},
        {'0','0','1','0','0'},
        {'0','0','0','1','1'}
    }) << "\\n";
    return 0;
}"""
    std_problem(
        336, "Connected Components & Flood Fill", ["8-Directional Grid Component BFS"],
        "Given an `N x M` grid of `'1'` (land) and `'0'` (water), count the total number of **islands** (connected components of `'1'`s across **all 8 directions**: 4 cardinal + 4 diagonal, per GFG specification).",
        "`N x M` grid of `'1'` / `'0'` characters.", "Total island count.",
        ["Verify problem definition in interviews: GFG uses **8-directional** connectivity (`1` island here!), whereas LeetCode 200 uses **4-directional** connectivity (`3` islands here!)"],
        "Grid `[[1,1,0,0,0],[1,1,0,0,0],[0,0,1,0,0],[0,0,0,1,1]]`: diagonally touching `(1,1)->(2,2)->(3,3)` merges into **`1` island** under 8-way (NOTE: PDF text Example 1 mistakenly printed `3`, which is the 4-directional LeetCode answer, while its own 8-way BFS code outputs `1`!).",
        ["Each cell `'1'` is a node in an implicit grid graph. Scanning row-major for unvisited `'1'`s and flooding its component via BFS/DFS counts total islands in `O(N * M)`!"],
        [ap_obj("a1", "8-Directional Grid Component BFS (`O(N * M)`)", "optimal", True, "Loop over all cells; for each unvisited `'1'`, increment `count` and run 8-neighbor BFS marking the connected island.",
                "Counts connected components of `'1'` cells under 8-connectivity in a single grid pass.",
                ["Check every `(i, j)` in grid.", "When `!vis[i][j] && grid[i][j] == '1'`, `count++` and BFS all 8 directions (`-1..1` offsets)."],
                c336, "1",
                make_trace("p336-d1", "GFG 8-way vs LC 4-way", ["Mode", "Grid Islands Count", "Why"], [
                    ["8-directional (GFG/PDF code)", 1, "(1,1) touches (2,2) diagonally & (2,2) touches (3,3) diagonally!"],
                    ["4-directional (LeetCode 200)", 3, "Diagonals ignored -> 3 separate islands"],
                ]), "O(N * M)", "O(N * M)", "Every grid cell enqueued and visited at most once.", "Always confirm 4-way vs 8-way connectivity with your interviewer!", stl=["queue"], vis="graph")],
        "Grid Connected Components: scan for unvisited `'1'`, increment count, BFS/DFS 8 neighbors (or 4 neighbors on LeetCode 200)!",
        "Count islands of '1's in a 2D land/water grid.",
        ["PDF Example 1 conflict (p. 1432): stated 'Output: 3' right after specifying 8-directional connectivity — for `[[1,1,0,0,0],[1,1,0,0,0],[0,0,1,0,0],[0,0,0,1,1]]`, 8-directional code outputs **`1`** because `(1,1)-(2,2)-(3,3)` connect diagonally! (`3` is for 4-directional!)"],
        ["Empty grid -> `0`", "Diagonal connections clarify 8-way vs 4-way immediately"],
        "Point out the `(1,1)-(2,2)-(3,3)` diagonal chain so you never mix up GFG 8-way (`1`) vs LeetCode 4-way (`3`)!",
        "Unvisited `'1'` starts a BFS component flood across 8 (GFG) or 4 (LC) directions in `O(N * M)`.",
        ["CRITICAL SOURCE DISCREPANCY: PDF Example 1 (p. 1432) printed `Output: 3` (the 4-directional answer) even though its problem rule & 8-directional C++ BFS code connect `(1,1)-(2,2)-(3,3)` diagonally to output `1`; documented honestly and verified `1`!"], [325, 333]
    )
    return list(range(320, 337))
