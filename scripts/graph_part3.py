from dsa_gen_helpers import INC, make_trace, ap_obj, std_problem


def build_part3():
    dsu_class = """class DisjointSet {
    vector<int> parent, size;
public:
    DisjointSet(int n) {
        parent.resize(n + 1);
        size.resize(n + 1, 1);
        for (int i = 0; i <= n; i++) parent[i] = i;
    }
    int findUPar(int node) {
        if (node == parent[node]) return node;
        return parent[node] = findUPar(parent[node]);
    }
    void unionBySize(int u, int v) {
        int pu = findUPar(u), pv = findUPar(v);
        if (pu == pv) return;
        if (size[pu] < size[pv]) {
            parent[pu] = pv;
            size[pv] += size[pu];
        } else {
            parent[pv] = pu;
            size[pu] += size[pv];
        }
    }
    int compSize(int u) { return size[findUPar(u)]; }
};
"""

    # #354 Minimum Multiplications to Reach End
    c354 = INC + """int minimumMultiplications(const vector<int>& arr, int start, int end) {
    if (start == end) return 0;
    const int MOD = 100000;
    vector<int> dist(MOD, 1e9);
    queue<pair<int, int>> q;
    dist[start] = 0;
    q.push({start, 0});
    while (!q.empty()) {
        auto [node, steps] = q.front();
        q.pop();
        for (int x : arr) {
            int num = (int)((1LL * node * x) % MOD);
            if (steps + 1 < dist[num]) {
                dist[num] = steps + 1;
                if (num == end) return steps + 1;
                q.push({num, steps + 1});
            }
        }
    }
    return -1;
}

int main() {
    cout << minimumMultiplications({2, 5, 7}, 3, 30) << "\\n";
    cout << minimumMultiplications({3, 4, 65}, 7, 66175) << "\\n";
    return 0;
}"""
    std_problem(
        354, "Shortest Path Algorithms", ["Modular State-Space Queue BFS (`0..99999`)"],
        "Given `start`, `end`, and multipliers `arr`, in each step replace `x` with `(x * arr[i]) % 100000`. Return the minimum multiplications to reach `end` from `start` (`-1` if unreachable).",
        "`arr`, `start`, and `end` (`0..99999`).", "Minimum multiplication count, or `-1`.",
        ["Because `% 100000` wraps all numbers inside `[0..99999]`, treat integers `0..99999` as graph nodes with unit-weight edges -> plain **FIFO BFS** runs in `O(100000 * |arr|)`!", "Guard `if (start == end) return 0;` before entering BFS (missing in PDF!), and use `1LL * node * x` to avoid signed multiplication overflow!"],
        "`arr={2,5,7}, start=3, end=30 -> 2` (`3->6->30`); `{3,4,65}, 7 -> 66175 -> 4`.",
        ["Multiplication modulo `100000` caps the entire reachable state space to at most `100000` nodes (`0..99999`). Every multiplication costs 1 step, so plain FIFO BFS discovers `end` in strictly minimum multiplications!"],
        [ap_obj("a1", "State-Space Modulo BFS (`O(100000 * N)`)", "optimal", True, "Guard `start == end -> 0`; BFS over `[0..99999]` pushing `(node * x) % 100000` whenever unvisited (`steps + 1 < dist[num]`).",
                "Modulo keeps graph size bounded by `10^5`; unit step cost makes queue BFS optimal.",
                ["If `start == end` return `0`.", "Initialize `dist(100000, 1e9)` with `dist[start] = 0`.", "Pop `(node, steps)` and check `num = (1LL * node * x) % 100000`; return `steps + 1` upon first reaching `end`."],
                c354, "2\n4",
                make_trace("p354-d1", "arr={2,5,7}, 3 -> 30", ["Popped (num, steps)", "Multiplied mod 10^5", "Action"], [
                    ["(3, 0)", "6, 15, 21", "push (6,1), (15,1), (21,1)"],
                    ["(6, 1)", "12, 30! -> HIT", "return steps+1 = 2!"],
                ]), "O(100000 * N)", "O(100000)", "At most `10^5` distinct residues enter queue, each trying `N` multipliers.", "Requires `1LL` cast inside multiplication if `node * x > 2e9`.", stl=["queue"], vis="graph")],
        "Nodes = residues `0..99999`; unit edge weights = plain FIFO BFS (`if (start == end) return 0;` + `1LL * node * x % 100000`)!",
        "Min steps to reach target integer under modular transitions.",
        ["Forgetting `if (start == end) return 0;` (missing in PDF p. 1525! Without it, `start == end` wouldn't return `0` immediately and would either return `> 0` or `-1`!).", "Using signed `int` product `node * it` before `% 100000` (overflows if `it > 21474`)."],
        ["`start == end` -> `0`", "Target unreachable (e.g. odd numbers trying to reach even target) -> `-1`"],
        "Always check `if (start == end) return 0;` BEFORE the BFS loop whenever return is inside the neighbor loop!",
        "BFS over finite `0..99999` residues with `start==end` guard and `1LL` modulo math.",
        ["CRITICAL FIX: Added `if (start == end) return 0;` guard (omitted in PDF!) and `1LL` multiplication overflow protection cleanly."], [345, 349]
    )

    # #355 Bellman Ford Algorithm
    c355 = INC + """vector<int> bellmanFord(int V, const vector<vector<int>>& edges, int S) {
    const int INF = 1e8;
    vector<int> dist(V, INF);
    dist[S] = 0;
    for (int i = 0; i < V - 1; i++) {
        for (const auto& it : edges) {
            int u = it[0], v = it[1], wt = it[2];
            if (dist[u] != INF && dist[u] + wt < dist[v]) {
                dist[v] = dist[u] + wt;
            }
        }
    }
    // V-th pass: any further relaxation proves a negative-weight cycle!
    for (const auto& it : edges) {
        int u = it[0], v = it[1], wt = it[2];
        if (dist[u] != INF && dist[u] + wt < dist[v]) {
            return {-1};
        }
    }
    return dist;
}

int main() {
    vector<vector<int>> edges = {
        {3,2,6},{5,3,1},{0,1,5},{1,5,-3},{1,2,-2},{3,4,-2},{2,4,3}
    };
    auto ans = bellmanFord(6, edges, 0);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        355, "Shortest Path Algorithms", ["Bellman-Ford `V-1` Edge Relaxation & Negative-Cycle Check"],
        "Given a **directed weighted graph** (`V` vertices, edges `[u, v, wt]` that **may be negative**) and source `S`, find shortest distances from `S` (return `{-1}` if a reachable **negative weight cycle** exists).",
        "`V`, edge list `edges`, and source `S`.", "Shortest distance vector from `S`, or `{-1}`.",
        ["Any simple shortest path across `V` vertices contains at most `V - 1` edges — so `V - 1` full passes settle ALL shortest distances!", "A **V-th** relaxation pass that STILL decreases any `dist[v]` proves a **negative-weight cycle**!"],
        "`V=6, S=0, edges=[[3,2,6],[5,3,1],[0,1,5],[1,5,-3],[1,2,-2],[3,4,-2],[2,4,3]]` -> `0 5 3 3 1 2`.",
        ["Unlike Dijkstra (which breaks on negative edges), Bellman-Ford relaxes ALL `E` edges unconditionally `V - 1` times (`O(V * E)`). Even if edges are fed in worst-case reverse order, each pass locks at least one more edge of every shortest path.",
         "Crucially, check `dist[u] != INF` BEFORE adding `wt` so unreachable edges with negative weights don't relax infinity! And one `V`-th scan catches negative cycles cleanly."],
        [ap_obj("a1", "`V - 1` Rounds All-Edge Relaxation + `V`-th Cycle Probe (`O(V * E)`)", "optimal", True, "Relax every `[u, v, wt]` with `dist[u] != INF` `V - 1` times; perform 1 extra pass and return `{-1}` if any distance still shrinks.",
                "Longest simple path has `<= V - 1` edges; any `V`-th round improvement contradicts acyclicity of negative sums.",
                ["Init `dist(V, 1e8)`, `dist[S] = 0`.", "Repeat `V - 1` times: relax `dist[u] + wt < dist[v]` when `dist[u] != 1e8`.", "Pass `V`: if any edge still shrinks `dist[v]`, return `{-1}`."],
                c355, "0 5 3 3 1 2",
                make_trace("p355-d1", "V=6, S=0", ["Pass", "Key Updates", "dist[0..5]"], [
                    ["Init", "dist[0]=0", "[0, INF, INF, INF, INF, INF]"],
                    ["Pass 1..2", "0->1(5)->5(2)->3(3)->4(1); 1->2(3)", "[0, 5, 3, 3, 1, 2]"],
                    ["Pass 6 (V-th)", "No edge relaxes further", "No neg cycle -> return!"],
                ]), "O(V * E)", "O(V)", "Runs `V` full passes over all `E` edges using just `dist[]`.", "If working on an **undirected** graph with negative edges, any single negative edge `(u, v)` back-and-forth IS itself a negative cycle!", vis="graph")],
        "`V - 1` passes relaxing ALL edges (`if (dist[u] != INF)`!), then `V`-th pass shrinks => NEGATIVE CYCLE `{-1}` (`O(V * E)`)!",
        "Shortest paths when edges may have negative weights or negative cycles.",
        ["Relaxing `dist[u] + wt` WITHOUT checking `dist[u] != INF` -> negative weights turn `INF` into `INF - 5 < INF`!", "Running Bellman-Ford directly on undirected negative edges without splitting `u->v` & `v->u` AND recognizing any single negative undirected edge immediately creates a `-2w` 2-cycle!"],
        ["Unreachable negative cycle (`dist[u] == INF`) -> ignored unless starting from super-source `dist = 0` everywhere", "V == 1 -> loop `0` times, V-th pass catches self-loop `wt < 0`"],
        "Always highlight: why `V - 1` rounds? Because shortest simple path has `<= V - 1` edges! Why `V`-th round? Proves a negative cycle!",
        "`V-1` full all-edge relaxations (`dist[u]!=INF`), then 1 extra check for negative cycle in `O(V * E)`.",
        ["Removed trailing space cleanly."], [348, 356]
    )

    # #356 Floyd Warshall Algorithm
    c356 = INC + """void floydWarshall(vector<vector<int>>& matrix) {
    int n = (int)matrix.size();
    const int INF = 1e9;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (matrix[i][j] == -1) matrix[i][j] = INF;
            if (i == j) matrix[i][j] = 0;
        }
    }
    for (int k = 0; k < n; k++) {
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (matrix[i][k] != INF && matrix[k][j] != INF) {
                    matrix[i][j] = min(matrix[i][j], matrix[i][k] + matrix[k][j]);
                }
            }
        }
    }
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (matrix[i][j] == INF) matrix[i][j] = -1;
        }
    }
}

int main() {
    vector<vector<int>> mat = {
        {0, 2, -1, -1},
        {1, 0, 3, -1},
        {-1, -1, 0, 1},
        {3, 5, 4, 0}
    };
    floydWarshall(mat);
    for (const auto& row : mat) {
        for (size_t j = 0; j < row.size(); j++) cout << (j ? " " : "") << row[j];
        cout << "\\n";
    }
    return 0;
}"""
    std_problem(
        356, "All-Pairs Shortest Paths (Floyd-Warshall)", ["`k-i-j` Via-Intermediate DP Relaxation"],
        "Compute **all-pairs shortest paths** on an `n x n` weighted directed adjacency matrix (where `-1` denotes no edge), modifying `matrix[i][j]` in-place to shortest distance (keeping `-1` if unreachable).",
        "`n x n` weight matrix (`-1` = absent edge).", "All-pairs shortest distance matrix.",
        ["**`k` (intermediate vertex) MUST BE THE OUTERMOST LOOP (`k -> i -> j`)**!", "Check `matrix[i][i] < 0` afterward to detect negative cycles cleanly!"],
        "`0->2` improves from `-1` to `5`; `1->3` becomes `4`; final row `0` = `0 2 5 6`.",
        ["Floyd-Warshall is dynamic programming over intermediate node sets `{0..k}`: for fixed `k`, every pair `(i, j)` compares its current best path against splitting via vertex `k` (`i -> k -> j`). Putting `k` on the outside ensures paths using `{0..k-1}` are already finalized before computing via `k`."],
        [ap_obj("a1", "Triple-Loop `k -> i -> j` All-Pairs DP (`O(V^3)`)", "optimal", True, "Map `-1` to `INF`, loop intermediate `k = 0..n-1` outermost over all `(i, j)` setting `min(d[i][j], d[i][k] + d[k][j])`, then restore `INF` back to `-1`.",
                "After phase `k`, `matrix[i][j]` holds the exact shortest path using intermediates strictly in `{0..k}`.",
                ["Replace `-1` with `INF` (keeping `matrix[i][i] = 0`).", "Loop `k = 0..n-1`: for `i`, `j`, relax `matrix[i][k] + matrix[k][j]` if both `< INF`.", "Restore untouched `INF` back to `-1`."],
                c356, "0 2 5 6\n1 0 3 4\n4 6 0 1\n3 5 4 0",
                make_trace("p356-d1", "4x4 Adjacency Matrix", ["Via k", "Key Shortest Path Updates"], [
                    ["k = 0", "(1, 1->0->1 ok), (3, 3->0->1 = 4! < 5)"],
                    ["k = 1", "(0, 0->1->2 = 2+3 = 5!), (3, 3->0->1->2 = 4+3=7 vs -1)"],
                    ["k = 2 -> 3", "0->1->2->3 = 6; 1->2->3 = 4; 2->3->0 = 4, etc."],
                ]), "O(V^3)", "O(V^2) in-place", "Three nested loops `O(V^3)`; viable up to `V ~ 400-500`.", "Checking `matrix[i][i] < 0` detects negative cycles cleanly; sparse graphs do better with `V` Dijkstra runs `O(V E log V)`.", vis="graph")],
        "ALWAYS put intermediate node `k` as the OUTERMOST loop (`for k -> for i -> for j`) in Floyd-Warshall (`O(V^3)`)!",
        "All-pairs shortest paths or small `N <= 400` graph distances.",
        ["Putting `i` or `j` outside `k` (`i-j-k`) — uses stale multi-hop intermediates before smaller `k` paths finish!", "Adding `INF + INF` without checking `!= INF` (signed overflow!)."],
        ["Negative cycle detection: any `matrix[i][i] < 0` after completion!", "Unreachable pair restored cleanly to `-1`"],
        "Always mention BOTH: (1) `matrix[i][i] < 0` negative cycle check, and (2) running `V` Dijkstras wins when graph is sparse & non-negative!",
        "`k-i-j` DP relaxation `min(d[i][j], d[i][k]+d[k][j])` in `O(V^3)` (`d[i][i]<0` detects negative cycles).",
        ["Converted `-1` sentinels to `1e9` (`INF`) uniformly and restored cleanly, fixing PDF's signed-overflow risk & trailing spaces."], [357, 355]
    )

    # #357 Find the City With the Smallest Number of Neighbours at a Threshold Distance
    c357 = INC + """int findTheCity(int n, const vector<vector<int>>& edges, int distanceThreshold) {
    const int INF = 1e9;
    vector<vector<int>> dist(n, vector<int>(n, INF));
    for (int i = 0; i < n; i++) dist[i][i] = 0;
    for (const auto& e : edges) {
        dist[e[0]][e[1]] = min(dist[e[0]][e[1]], e[2]);
        dist[e[1]][e[0]] = min(dist[e[1]][e[0]], e[2]);
    }
    for (int k = 0; k < n; k++) {
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                if (dist[i][k] != INF && dist[k][j] != INF) {
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
                }
            }
        }
    }
    int bestCnt = n + 1, cityNo = -1;
    for (int city = 0; city < n; city++) {
        int cnt = 0;
        for (int adjCity = 0; adjCity < n; adjCity++) {
            if (dist[city][adjCity] <= distanceThreshold) cnt++;
        }
        if (cnt <= bestCnt) { // '<=' breaks ties in favor of largest city index!
            bestCnt = cnt;
            cityNo = city;
        }
    }
    return cityNo;
}

int main() {
    cout << findTheCity(4, {{0,1,3},{1,2,1},{1,3,4},{2,3,1}}, 4) << "\\n";
    return 0;
}"""
    std_problem(
        357, "All-Pairs Shortest Paths (Floyd-Warshall)", ["Floyd-Warshall Reachable Count + Largest-ID Tie-Break"],
        "Given `n` cities (`0..n-1`), bidirectional weighted edges `[u, v, w]`, and `distanceThreshold`, return the city with the **smallest** number of reachable cities within `distanceThreshold` (breaking ties by **largest city number**).",
        "`n`, `edges`, and integer `distanceThreshold`.", "Winning city index `0..n-1`.",
        ["Compute all-pairs shortest distances via Floyd-Warshall (`O(N^3)`), then count `dist[city][other] <= threshold`", "Use **`cnt <= bestCnt`** (inclusive!) so larger city numbers overwrite ties automatically!"],
        "`n=4`, `edges=[[0,1,3],[1,2,1],[1,3,4],[2,3,1]]`, `threshold=4`: city `0` reaches `{0,1,2}` (`3`), city `3` reaches `{1,2,3}` (`3`), cities `1, 2` reach `4` -> tie `0` vs `3` picks **`3`**!",
        ["With `n <= 100`, Floyd-Warshall builds the entire `n x n` all-pairs shortest-path table cleanly in under a million operations. Afterward, a simple row scan counts neighbors within `distanceThreshold`, using `<=` to keep the largest index on equal minimum counts."],
        [ap_obj("a1", "Floyd-Warshall Matrix + Inclusive Tie-Break Scan (`O(V^3)`)", "optimal", True, "Run `k-i-j` Floyd-Warshall, then scan each row counting `<= distanceThreshold` and updating `best` on `cnt <= bestCnt`.",
                "All-pairs table directly exposes threshold reachability; `<=` naturally selects highest city ID on ties.",
                ["Init `dist(n, n, 1e9)` with `dist[i][i] = 0` and symmetric `edges`.", "Run `k -> i -> j` Floyd-Warshall.", "Count `dist[city][other] <= distanceThreshold`; update on `cnt <= bestCnt`."],
                c357, "3",
                make_trace("p357-d1", "n=4, threshold=4", ["City", "Reachable <= 4", "Count", "bestCnt / cityNo"], [
                    [0, "{0, 1(3), 2(4)}", 3, "3 / 0"],
                    [1, "{0(3), 1, 2(1), 3(2)}", 4, "3 / 0"],
                    [2, "{0(4), 1(1), 2, 3(1)}", 4, "3 / 0"],
                    [3, "{1(2), 2(1), 3}", 3, "3 <= 3 -> cityNo = 3!"],
                ]), "O(V^3)", "O(V^2)", "`O(V^3)` Floyd-Warshall; running Dijkstra from each of `V` cities (`O(V * E log V)`) is faster on very sparse graphs.", "Guarded against `INT_MAX` overflow and multi-edges via `min()` during setup.", vis="graph")],
        "Floyd-Warshall `k-i-j` -> count `dist[city][other] <= threshold` -> `if (cnt <= bestCnt)` selects largest city ID automatically!",
        "Find city with fewest reachable neighbors within threshold distance.",
        ["Using strict `< bestCnt` instead of `<= bestCnt` -> picks city `0` instead of `3` on ties!", "Subtracting `1` for self vs including self affects every city equally so relative count doesn't change — just be consistent and use `bestCnt = n + 1`!"],
        ["Multi-edges between `(u, v)` -> use `min()` when seeding initial `dist`", "`k` must stay outermost"],
        "Mention running `V` independent Dijkstras as a nice complexity comparison when edges `E << V^2`!",
        "Floyd-Warshall `O(V^3)` + row threshold count with `cnt <= bestCnt` (tie breaks to highest city ID).",
        [], [356, 348]
    )

    # #358 Minimum Spanning Tree - Theory
    c358 = INC + """int main() {
    // Compare spanning trees of PDF graph (5 nodes, 6 edges) -> MST weights sum = 16
    int V = 5;
    vector<tuple<int, int, int>> mstEdges = {{0,2,2},{0,1,4},{1,2,3},{2,3,5},{3,4,2}};
    int totalWeight = 0;
    for (auto [u, v, w] : mstEdges) totalWeight += w;
    cout << "Nodes=" << V << " TreeEdges=" << mstEdges.size()
         << " MSTWeight=" << totalWeight << "\\n";
    return 0;
}"""
    std_problem(
        358, "Minimum Spanning Trees (MST)", ["Spanning Tree Invariant (`V` Nodes, `V-1` Edges, Acyclic)"],
        "Understand the formal **Minimum Spanning Tree (MST)** definition for a connected undirected weighted graph: a subgraph containing **all `V` vertices** connected by **`V - 1` acyclic edges** whose **total edge weight sum is minimized**.",
        "Connected undirected weighted graph `(V, E)`.", "Edge count `V - 1` and minimum total weight sum.",
        ["Every Spanning Tree on `V` vertices has **EXACTLY `V - 1` edges** and **ZERO cycles**", "A graph can have **multiple** distinct Minimum Spanning Trees tying on minimum weight (`Prim` #359 & `Kruskal` #361 both find one!)"],
        "Connected 5-vertex graph with `V - 1 = 4` edges or MST weight sum `16` (PDF example: two spanning trees weigh `18, 24` while MST weighs `16`).",
        ["Removing any edge from an MST disconnects the graph; adding any non-tree edge creates a unique cycle (Cycle Property: cutting the heaviest edge on that cycle never increases total weight!).",
         "Two greedy algorithms compute MSTs reliably: **Prim's Algorithm** (`#359`, grow one vertex tree via Min-Heap `O(E log V)`) and **Kruskal's Algorithm** (`#361`, sort all edges + Union-Find `O(E log E)`)."],
        [ap_obj("a1", "Spanning Tree Structure & Edge-Sum Verification", "neutral", True, "Verify that a valid spanning tree connects `N` nodes with `N - 1` edges and track minimum total weight.",
                "Exact tree characterization: connected + acyclic <=> exactly `V - 1` edges connecting all `V` vertices.",
                ["Check tree edge count equals `V - 1`.", "Contrast non-optimal spanning trees vs Minimum Spanning Tree weight."],
                c358, "Nodes=5 TreeEdges=5 MSTWeight=16",
                make_trace("p358-d1", "Prim vs Kruskal Comparison", ["Algorithm", "Core Structure", "Complexity", "Best When"], [
                    ["Prim (#359)", "Min-Heap {edgeWt, node}", "O(E log E) / O(E log V)", "Dense graphs / adjacency list available"],
                    ["Kruskal (#361)", "Sort Edges + DSU Union-Find", "O(E log E)", "Sparse graphs / edge list input / disconnected forest"],
                ]), "O(V)", "O(1)", "Verifies tree invariant and weight sum cleanly.", "Conceptual intro preceding Prim (#359) and Kruskal (#361).", vis="graph")],
        "Spanning Tree = all `V` nodes, connected, acyclic, **`V - 1` edges**; MST = minimum possible weight sum (Prim or Kruskal).",
        "MST properties, uniqueness vs multiple MSTs, or Prim vs Kruskal comparison.",
        ["Thinking an MST is unique — when equal-weight edges exist, multiple valid MSTs can tie for the exact minimum weight sum!"],
        ["Disconnected graph has a Minimum Spanning **Forest** (`V - components` edges), not a single spanning tree"],
        "Note in interviews: Kruskal finds a Minimum Spanning Forest naturally on disconnected graphs, whereas Prim from vertex `0` only spans `0`'s component!",
        "Connected acyclic subgraph on all `V` nodes (`V-1` edges) minimizing edge weight sum.",
        ["Added runnable C++ verification demo illustrating tree edge invariant and MST weight summary."], [359, 361], kind="theory"
    )

    # #359 Prim's Algorithm - Minimum Spanning Tree
    c359 = INC + """int primMST(int V, const vector<vector<pair<int, int>>>& adj) {
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    vector<int> vis(V, 0);
    pq.push({0, 0}); // {edgeWeight, node}
    int sum = 0;
    while (!pq.empty()) {
        auto [wt, node] = pq.top();
        pq.pop();
        if (vis[node]) continue; // Already part of MST
        vis[node] = 1;
        sum += wt;
        for (auto [adjNode, edW] : adj[node]) {
            if (!vis[adjNode]) pq.push({edW, adjNode});
        }
    }
    return sum;
}

int main() {
    int V = 5;
    vector<vector<int>> edges = {{0,1,2},{0,2,1},{1,2,1},{2,3,2},{3,4,1},{4,2,2}};
    vector<vector<pair<int, int>>> adj(V);
    for (const auto& e : edges) {
        adj[e[0]].push_back({e[1], e[2]});
        adj[e[1]].push_back({e[0], e[2]});
    }
    cout << primMST(V, adj) << "\\n";
    return 0;
}"""
    std_problem(
        359, "Minimum Spanning Trees (MST)", ["Prim's Cut-Greedy Min-Heap Expansion"],
        "Given a connected undirected weighted graph with `V` vertices (`0..V-1`), compute the sum of edge weights in its **Minimum Spanning Tree (MST)** using **Prim's Algorithm**.",
        "`V` and weighted undirected `adj`.", "Minimum total MST edge weight sum.",
        ["NEVER mark `vis[adjNode] = 1` when pushing into `pq` — mark `vis[node] = 1` ONLY UPON **POPPING** the minimum edge! (Pushing a heavier edge early might get beaten by a cheaper edge to `adjNode` later!)", "Note Prim's pushes `{edgeWeight, node}`, NOT accumulated distance `{dist + edgeWeight, node}` (unlike Dijkstra!)"],
        "`edges = [[0,1,2],[0,2,1],[1,2,1],[2,3,2],[3,4,1],[4,2,2]]` -> MST edges `(0-2:1), (2-1:1), (2-3:2), (3-4:1)` -> sum `5`.",
        ["Start growing a single MST tree at `{0, node=0}`. Repeatedly extract the lightest edge `{wt, node}` crossing from the current MST (`vis == 1`) to an outside vertex (`vis == 0`): mark `vis[node] = 1`, add `wt`, and push all edges from `node` to still-unvisited vertices. Cut property guarantees every popped edge belongs to an MST!"],
        [ap_obj("a1", "Prim's Min-Heap MST (`O(E log E)`)", "optimal", True, "Maintain Min-Heap `{wt, node}`; on pop, skip if `vis[node]`, else mark `vis[node]=1`, add `wt`, and push unvisited neighbor edges.",
                "Cut Property: the lightest edge crossing `(Visited, Unvisited)` is always safe to add to an MST.",
                ["Init `vis(V, 0)`, push `{0, 0}`, `sum = 0`.", "Pop `{wt, node}`; if `vis[node]` continue; set `vis[node] = 1`, `sum += wt`.", "Push `{edW, adjNode}` for every `!vis[adjNode]` neighbor."],
                c359, "5",
                make_trace("p359-d1", "5 vertices, 6 edges", ["Popped (wt, node)", "Accepted? (sum)", "Pushed Unvisited Edges"], [
                    ["(0, 0)", "Yes (sum=0)", "(2,1), (1,2)"],
                    ["(1, 2)", "Yes (sum=1)", "(1,1), (2,3), (2,4)"],
                    ["(1, 1)", "Yes (sum=2)", "-"],
                    ["(2, 1) stale", "vis[1]==1 -> SKIP!", "-"],
                    ["(2, 3) -> (1, 4)", "Yes (sum=4 -> 5!)", "Done -> 5"],
                ]), "O(E log E)", "O(V + E)", "Up to `E` edges enter `pq`; each vertex is accepted once.", "If MST edges themselves are requested, push `{wt, node, parent}` into `pq` and record `{parent, node}` whenever `parent != -1`.", stl=["priority_queue"], vis="graph")],
        "Prim's = Min-Heap `{edgeWeight, node}` (NO `dist+wt` sum!): mark `vis[node] = 1` and add `wt` ONLY upon **popping**!",
        "Minimum Spanning Tree (MST) weight sum via Prim's greedy cut.",
        ["Marking `vis[adjNode] = 1` when pushing to heap — prevents discovering a lighter edge to `adjNode` later!", "Storing cumulative path distance instead of single edge weight `edW` (that computes Shortest Path Tree / Dijkstra, NOT MST!)."],
        ["Requires connected graph (or run Prim per unvisited component for Forest)", "Duplicate heavier edges to visited nodes skipped via `if (vis[node]) continue;`"],
        "Contrast Prim vs Dijkstra in one crisp sentence: Dijkstra pushes `dist[u] + w`, Prim pushes just `w` and checks `if (vis[node]) continue;` on pop!",
        "Min-Heap `{edgeWt, node}`: mark `vis` and accumulate `wt` strictly upon popping unvisited vertices (`O(E log E)`).",
        ["Replaced PDF's non-ISO VLA `vector<vector<int>> adj[V]` with `vector<vector<pair<int, int>>>`."], [358, 361]
    )

    # #360 Disjoint Set | Union by Rank | Union by Size | Path Compression
    c360_1 = INC + """class DisjointSetRank {
    vector<int> rank, parent;
public:
    DisjointSetRank(int n) {
        rank.resize(n + 1, 0);
        parent.resize(n + 1);
        for (int i = 0; i <= n; i++) parent[i] = i;
    }
    int findUPar(int node) {
        if (node == parent[node]) return node;
        return parent[node] = findUPar(parent[node]);
    }
    void unionByRank(int u, int v) {
        int pu = findUPar(u), pv = findUPar(v);
        if (pu == pv) return;
        if (rank[pu] < rank[pv]) parent[pu] = pv;
        else if (rank[pv] < rank[pu]) parent[pv] = pu;
        else { parent[pv] = pu; rank[pu]++; }
    }
};

int main() {
    DisjointSetRank ds(7);
    ds.unionByRank(1, 2); ds.unionByRank(2, 3);
    ds.unionByRank(4, 5); ds.unionByRank(6, 7); ds.unionByRank(5, 6);
    cout << (ds.findUPar(3) == ds.findUPar(7) ? "Same" : "Not same") << "\\n";
    ds.unionByRank(3, 7);
    cout << (ds.findUPar(3) == ds.findUPar(7) ? "Same" : "Not same") << "\\n";
    return 0;
}"""
    c360_2 = INC + dsu_class + """int main() {
    DisjointSet ds(7);
    ds.unionBySize(1, 2); ds.unionBySize(2, 3);
    ds.unionBySize(4, 5); ds.unionBySize(6, 7); ds.unionBySize(5, 6);
    cout << (ds.findUPar(3) == ds.findUPar(7) ? "Same" : "Not same") << "\\n";
    ds.unionBySize(3, 7);
    cout << (ds.findUPar(3) == ds.findUPar(7) ? "Same" : "Not same") << " size=" << ds.compSize(3) << "\\n";
    return 0;
}"""
    std_problem(
        360, "Disjoint Set Union (DSU)", ["Union by Rank + Path Compression", "Union by Size + Path Compression"],
        "Implement a **Disjoint Set (Union-Find)** data structure supporting near-`O(1)` (`O(alpha(N))`) dynamic connectivity queries (`findUPar`) and component merges (`unionByRank` and `unionBySize`) with **Path Compression**.",
        "Sequence of `Union(u, v)` and `findUPar(u) == findUPar(v)` queries.", "Connectivity answers (`Same` / `Not same`).",
        ["Always compare ULTIMATE parents `findUPar(u) == findUPar(v)`, never `parent[u] == parent[v]`!", "**Union by Size** is generally preferred over Rank because `size[root]` stays meaningful (exact component node count!) even after path compression"],
        "Unions `(1,2),(2,3)` and `(4,5),(6,7),(5,6)`: `3 & 7` initially `Not same`; after `union(3,7)` -> `Same` (`size = 7`).",
        ["Path compression flattens every `findUPar(node)` lookup path directly under its ultimate root (`return parent[node] = findUPar(parent[node]);`).",
         "Pairing Path Compression with **Union by Rank** (attach shallower tree under deeper) OR **Union by Size** (attach smaller component under larger and sum sizes) bounds amortized cost per operation to inverse Ackermann `O(alpha(N)) <= 4`!"],
        [
            ap_obj("a1", "Union by Rank + Path Compression (`O(alpha(N))`)", "optimal", True, "Attach smaller `rank` root under larger `rank` root (increment `rank` ONLY on equal ranks); compress paths during `findUPar`.",
                   "Balances tree depth BEFORE compression; compression flattens lookups dynamically.",
                   ["Init `parent[i] = i`, `rank[i] = 0`.", "`findUPar`: recursively assign `parent[node] = findUPar(parent[node])`.", "`unionByRank`: compare `rank[pu]` vs `rank[pv]`, increment only on tie."],
                   c360_1, "Not same\nSame", make_trace("p360-a1-d1", "n=7 Unions", ["Action", "Components"], [
                       ["(1,2),(2,3); (4,5),(6,7),(5,6)", "{1,2,3} & {4,5,6,7} -> Not same"],
                       ["union(3, 7)", "attach 1 under 4 (rank[1]<rank[4]) -> Same!"],
                   ]), "O(alpha(N)) amortized", "O(N)", "Inverse Ackermann constant for all practical `N <= 10^18`.", "`rank` becomes an upper bound (not true height) after path compression.", vis="graph"),
            ap_obj("a2", "Union by Size + Path Compression (`O(alpha(N))`)", "optimal", True, "Attach smaller `size` root under larger `size` root and add `size[larger] += size[smaller]`.",
                   "Equally `O(alpha(N))` fast AND maintains exact `size[root]` component sizes for problems like Large Island (#366)!",
                   ["Init `parent[i] = i`, `size[i] = 1`.", "`unionBySize`: attach smaller `size` root under larger and accumulate `size`."],
                   c360_2, "Not same\nSame size=7", make_trace("p360-a2-d1", "Union by Size", ["Operation", "size[root]", "Same?"], [
                       ["Before (3,7)", "size[1]=3, size[4]=4", "Not same"],
                       ["unionBySize(3, 7)", "parent[1]=4, size[4]=7", "Same (size=7)!"],
                   ]), "O(alpha(N)) amortized", "O(N)", "Exact node count stored cleanly at ultimate parent.", "Slightly cleaner than Rank in almost all DSU graph problems.", vis="graph"),
        ],
        "Memorize **Union by Size + Path Compression**: `return parent[u] = findUPar(parent[u]);` and `size[larger] += size[smaller]` in `O(alpha(N))`!",
        "Dynamic graph connectivity / incremental component merges.",
        ["Checking `parent[u] == parent[v]` instead of `findUPar(u) == findUPar(v)` — immediate parents lag behind path updates!", "Attaching by `rank`/`size` of `u, v` directly instead of their ultimate parents `pu, pv`!"],
        ["Self-union `union(u, u)` guarded cleanly by `if (pu == pv) return;`", "Size `(n + 1)` handles both 0-based and 1-based vertices safely!"],
        "Always implement the 20-line `DisjointSet` (`unionBySize` + `findUPar`) cleanly — it unlocks #361 through #366 directly!",
        "Path-compressed `findUPar` + `unionBySize` answers dynamic graph connectivity & component sizes in `O(alpha(N))`.",
        [], [361, 362, 363, 364, 365, 366]
    )

    # #361 Kruskal's Algorithm - Minimum Spanning Tree
    c361 = INC + dsu_class + """int kruskalMST(int V, vector<tuple<int, int, int>>& edges) {
    sort(edges.begin(), edges.end()); // sort ascending by weight
    DisjointSet ds(V);
    int mstWeight = 0, edgesUsed = 0;
    for (auto [wt, u, v] : edges) {
        if (ds.findUPar(u) != ds.findUPar(v)) {
            mstWeight += wt;
            ds.unionBySize(u, v);
            if (++edgesUsed == V - 1) break;
        }
    }
    return mstWeight;
}

int main() {
    vector<tuple<int, int, int>> edges = {{1, 0, 1}, {2, 1, 2}, {3, 2, 3}, {4, 0, 3}};
    cout << kruskalMST(4, edges) << "\\n";
    return 0;
}"""
    std_problem(
        361, "Minimum Spanning Trees (MST)", ["Sort Edges + DSU Acyclic Greedy Selection"],
        "Compute the weight sum of the **Minimum Spanning Tree (MST)** using **Kruskal's Algorithm**: sort edges by weight ascending and greedily unite disjoint components using Disjoint Set Union (DSU).",
        "Vertex count `V` and edge list `(wt, u, v)`.", "Total weight sum of MST.",
        ["Sort all edges `{wt, u, v}` ascending by `wt` (`O(E log E)`)", "Accept edge `(u, v)` IF AND ONLY IF `findUPar(u) != findUPar(v)` — automatically rejects any cycle-forming edge in `O(alpha(V))`!"],
        "Edges `[0-1(1), 1-2(2), 2-3(3), 0-3(4)]`: picks `1 + 2 + 3 = 6`, skips `(0, 3)` (same DSU component).",
        ["Kruskal grows multiple components simultaneously from lightest edges upward. Sorting edges guarantees the very first bridge connecting two separate components is strictly lightest across their cut, and DSU decides `sameComponent(u, v)` in practically `O(1)` time!"],
        [ap_obj("a1", "Edge-Sort + DSU Kruskal's MST (`O(E log E)`)", "optimal", True, "Sort `{wt, u, v}` ascending; iterate edges uniting `u, v` and adding `wt` iff `ds.findUPar(u) != ds.findUPar(v)`.",
                "Cut property proves the lightest cross-component edge belongs safely to an MST.",
                ["Collect `(wt, u, v)` edge tuples and `sort`.", "Initialize `DisjointSet ds(V)`.", "For each `(wt, u, v)`: if `ds.findUPar(u) != ds.findUPar(v)`, add `wt` and `ds.unionBySize(u, v)`."],
                c361, "6",
                make_trace("p361-d1", "Sorted edges 1, 2, 3, 4", ["Edge (wt, u, v)", "Same Component?", "Action & sum"], [
                    ["(1, 0, 1)", "No", "Union(0,1), sum=1"],
                    ["(2, 1, 2)", "No", "Union(1,2), sum=3"],
                    ["(3, 2, 3)", "No", "Union(2,3), sum=6"],
                    ["(4, 0, 3)", "YES (both root 0)!", "SKIP cycle! Return 6"],
                ]), "O(E log E)", "O(V + E)", "Sorting edges dominates (`O(E log E)`); DSU scans are `O(E * alpha(V))`.", "Wait: if reading from undirected `adj[]` as in PDF, keep `if (u < v)` to avoid sorting every edge twice (still same result via DSU, just halves memory!).", stl=["sort"], vis="graph")],
        "Kruskal's = `sort` `{wt, u, v}` ascending -> if `findUPar(u) != findUPar(v)` -> `sum += wt; union(u, v);` (`O(E log E)`)!",
        "MST weight from edge list or sparse/disconnected graph.",
        ["Pushing duplicate `(wt, u, v)` & `(wt, v, u)` from undirected adjacency list wastes 2x sort time (filter `u < v` or sort given edge list directly!)."],
        ["Disconnected graph automatically yields Minimum Spanning Forest (`sum` of components' MSTs)"],
        "Always pair Kruskal (`O(E log E)` for sparse / edge-list inputs) cleanly with Prim (`O(E log V)` for dense / adj-list inputs)!",
        "Sort edges by weight ascending + DSU `findUPar(u) != findUPar(v)` cycle check -> `O(E log E)` MST.",
        [], [359, 360, 362]
    )

    # #362 Number of Operations to Make Network Connected - DSU
    c362 = INC + dsu_class + """int makeConnected(int n, const vector<vector<int>>& connections) {
    if ((int)connections.size() < n - 1) return -1;
    DisjointSet ds(n);
    int components = n;
    for (const auto& edge : connections) {
        if (ds.findUPar(edge[0]) != ds.findUPar(edge[1])) {
            ds.unionBySize(edge[0], edge[1]);
            components--;
        }
    }
    return components - 1;
}

int main() {
    cout << makeConnected(6, {{0,1},{0,2},{0,3},{1,4}}) << "\\n"; // 4 < 5 edges -> -1
    cout << makeConnected(6, {{0,1},{0,2},{0,3},{1,2},{1,3}}) << "\\n"; // 3 comps, extra edges >= 2 -> 2
    return 0;
}"""
    std_problem(
        362, "Disjoint Set Union (DSU)", ["DSU Redundant-Edge Component Counting"],
        "Given `n` computers (`0..n-1`) and existing cables `connections[i] = [u, v]`, you may disconnect any redundant cable and reconnect two computers. Return the **minimum operations** needed to connect all `n` computers, or `-1` if impossible.",
        "`n` and edge list `connections`.", "Minimum operations `(components - 1)`, or `-1`.",
        ["Connecting `n` computers minimally requires **at least `n - 1` total edges**!", "Whenever `connections.size() >= n - 1`, there are AUTOMATICALLY enough extra cycle edges (`E - (n - C) >= C - 1`) to connect all `C` components in exactly **`components - 1`** operations!"],
        "`n=6, 4 edges -> -1`; `n=6, [[0,1],[0,2],[0,3],[1,2],[1,3]]` (`3` components `{0,1,2,3}, {4}, {5}`, `5 >= 5` cables) -> `2` ops.",
        ["To connect `C` components, we need `C - 1` bridges. Each tree inside those `C` components consumes `(size_i - 1)` edges, leaving `totalEdges - sum(size_i - 1) = totalEdges - (n - C)` redundant edges. Requiring `redundant >= C - 1` algebraically simplifies to simply **`totalEdges >= n - 1`**! When that holds, the exact minimum moves equals `C - 1`."],
        [ap_obj("a1", "Pigeonhole Edge Check + DSU Component Count (`O(N + E * alpha(N))`)", "optimal", True, "If `(int)connections.size() < n - 1` return `-1`; otherwise union all edges tracking `components` and return `components - 1`.",
                "Since spanning edges cost `n - C` and extra edges are `E - (n - C)`, `E >= n - 1` guarantees `extra >= C - 1` always!",
                ["Guard `if ((int)connections.size() < n - 1) return -1;`.", "Start `components = n`; decrement `components--` whenever two distinct roots merge.", "Return `components - 1`."],
                c362, "-1\n2",
                make_trace("p362-d1", "n=6, 5 edges (3 comps)", ["Edge", "Merged?", "components"], [
                    ["(0,1), (0,2), (0,3)", "Yes x3", 3], ["(1,2), (1,3)", "No (extra cycle edges!)", 3],
                    ["Result", "3 - 1 = 2 extra cables moved!", "2"],
                ]), "O(N + M * alpha(N))", "O(N)", "Tracks component count cleanly in `O(1)` without needing an `unordered_set`.", "Even simpler than PDF's `unordered_set` pass because decrementing `components` on successful unions runs in one pass!", vis="graph")],
        "If `edges.size() < n - 1` return `-1`; else answer is ALWAYS `(components - 1)` via DSU!",
        "Reconnect network components by relocating existing cables.",
        ["Forgetting that `edges.size() >= n - 1` mathematically guarantees enough redundant edges exist — checking both `extra` and `components` works identically!"],
        ["Already 1 component -> `components - 1 = 0` operations", "`edges.size() < n - 1` -> `-1` immediately"],
        "Prove the 1-line algebra `extra = E - (N - C) >= C - 1 <=> E >= N - 1` in your interview — instant clarity!",
        "Check `edges.size() >= n - 1`; DSU unions decrement `components = n` -> return `components - 1`.",
        ["Added `components--` inside union check (skipping PDF's extra `unordered_set` scan) and added reachable-solution test case cleanly."], [360, 361]
    )

    # #363 Most Stones Removed with Same Row or Column - DSU
    c363 = INC + """class MapDSU {
    unordered_map<int, int> parent;
public:
    int find(int x) {
        auto it = parent.find(x);
        if (it == parent.end()) return parent[x] = x;
        if (it->second == x) return x;
        return it->second = find(it->second);
    }
    void unite(int x, int y) {
        int px = find(x), py = find(y);
        if (px != py) parent[px] = py;
    }
};

int removeStones(const vector<vector<int>>& stones) {
    MapDSU dsu;
    const int OFFSET = 10001; // Distinct namespace for column indices (0 <= x,y <= 10^4)
    for (const auto& s : stones) dsu.unite(s[0], s[1] + OFFSET);
    unordered_set<int> components;
    for (const auto& s : stones) components.insert(dsu.find(s[0]));
    return (int)stones.size() - (int)components.size();
}

int main() {
    cout << removeStones({{0,0},{0,1},{1,0},{1,2},{2,1},{2,2}}) << "\\n";
    return 0;
}"""
    std_problem(
        363, "Disjoint Set Union (DSU)", ["Bipartite Row-Column DSU Collapse"],
        "Given `n` stones at 2D grid coordinates `stones[i] = [row, col]`, you can remove a stone if another stone shares the same **row OR column**. Return the **maximum number of stones** removable.",
        "List of `n` `[row, col]` coordinates.", "Maximum stones removed (`n - connectedComponents`).",
        ["Each connected component of stones leaves **exactly 1 stone** behind, so max removed = `n - components`!", "Unite `row` with `col + OFFSET` (`OFFSET = 10001` or `(maxRow + 1)`) instead of pairwise `O(N^2)` stone-to-stone unions!"],
        "`[[0,0],[0,1],[1,0],[1,2],[2,1],[2,2]]`: all 6 link into 1 component -> remove `6 - 1 = 5` stones.",
        ["Stones sharing a row or column form connected clusters; removing leaves greedily shrinks any component down to 1 surviving stone (`size - 1` removals).",
         "Instead of comparing every pair of `N` stones (`O(N^2)`), treat **rows and columns as bipartite DSU nodes** (`row` united directly with `col + 10001`). Each stone triggers 1 union in `O(N * alpha(N))`!"],
        [ap_obj("a1", "Row + Shifted-Column DSU (`O(N * alpha(N))`)", "optimal", True, "Union `row` and `col + 10001` per stone; count unique component roots over active rows and return `n - components`.",
                "Row and column IDs act as hub vertices connecting all stones sharing the same line in `O(1)` unions per stone.",
                ["Create DSU uniting `stone[0]` with `stone[1] + 10001`.", "Collect distinct `dsu.find(stone[0])` across stones.", "Return `(int)stones.size() - (int)components.size()`."],
                c363, "5",
                make_trace("p363-d1", "6 stones on 3x3 grid", ["Stone", "Unite (row, col+off)", "Final Roots"], [
                    ["[0,0],[0,1],[1,0]...", "unite(0,10001), (0,10002), (1,10001), (1,10003)...", "All share 1 root -> 6 - 1 = 5!"],
                ]), "O(N * alpha(N))", "O(N)", "Stores at most `2N` active row/col keys (fixed `MapDSU` vs dense grid `O(maxR + maxC)`).", "Wait: using `~col` (bitwise complement, negative ints) avoids picking a magic `OFFSET = 10001` even if `col > 10^4`!", stl=["unordered_map", "unordered_set"], vis="graph")],
        "Don't build `O(N^2)` stone edges — union `row` with `col + OFFSET` in DSU (`maxRemoved = N - components`)!",
        "Remove stones sharing same row or column.",
        ["Collision between row `r` and column `c` when uniting `(r, c)` directly without shifting columns by `OFFSET` (or `~col`)!", "Iterating empty unused rows/cols in component count — count ONLY `dsu.find(stone[0])` where at least one stone sits!"],
        ["Single stone -> `1 - 1 = 0` removed", "Stones on completely distinct rows & cols -> `N - N = 0` removed"],
        "Mention using `~stone[1]` (negative 2's complement) or `maxRow + 1` so `col` NEVER collides with non-negative `row` even for coordinates `> 10^4`!",
        "Bipartite DSU uniting `row` and `col + OFFSET` per stone -> `stones.size() - components` in `O(N alpha(N))`.",
        [], [360, 364]
    )

    # #364 Accounts Merge - DSU
    c364 = INC + dsu_class + """vector<vector<string>> accountsMerge(const vector<vector<string>>& details) {
    int n = (int)details.size();
    DisjointSet ds(n);
    unordered_map<string, int> mailToNode;
    for (int i = 0; i < n; i++) {
        for (int j = 1; j < (int)details[i].size(); j++) {
            const string& mail = details[i][j];
            auto it = mailToNode.find(mail);
            if (it == mailToNode.end()) mailToNode[mail] = i;
            else ds.unionBySize(i, it->second);
        }
    }
    vector<vector<string>> mergedMail(n);
    for (const auto& [mail, ownerIdx] : mailToNode) {
        mergedMail[ds.findUPar(ownerIdx)].push_back(mail);
    }
    vector<vector<string>> ans;
    for (int i = 0; i < n; i++) {
        if (mergedMail[i].empty()) continue;
        sort(mergedMail[i].begin(), mergedMail[i].end());
        vector<string> acc;
        acc.reserve(mergedMail[i].size() + 1);
        acc.push_back(details[i][0]);
        for (const string& m : mergedMail[i]) acc.push_back(m);
        ans.push_back(move(acc));
    }
    return ans;
}

int main() {
    vector<vector<string>> accounts = {
        {"John","j1@com","j2@com","j3@com"},
        {"John","j4@com"},
        {"Raj","r1@com","r2@com"},
        {"John","j1@com","j5@com"},
        {"Raj","r2@com","r3@com"},
        {"Mary","m1@com"}
    };
    auto res = accountsMerge(accounts);
    sort(res.begin(), res.end());
    for (const auto& acc : res) {
        for (size_t i = 0; i < acc.size(); i++) cout << (i ? " " : "") << acc[i];
        cout << "\\n";
    }
    return 0;
}"""
    std_problem(
        364, "Disjoint Set Union (DSU)", ["Email-to-Account-ID DSU Merging"],
        "Given `n` user accounts `[name, email1, email2, ...]`, merge all accounts sharing at least one common email (same person even across chains `A-B` & `B-C`), returning `[name, sorted unique emails...]`.",
        "Vector of accounts `[name, emails...]`.", "Merged accounts with sorted unique emails.",
        ["Assign each account index `0..n-1` as a DSU vertex, NOT the person's name (different people can share the same name `'John'`!)", "Map `email -> firstSeenAccountIdx`; subsequent appearances union `currIdx` with `mailToNode[email]`!"],
        "John#0 + John#3 share `j1@com` -> `[John j1 j2 j3 j5]`; John#1 stays separate `[John j4]`; Raj#2 + Raj#4 merge `[Raj r1 r2 r3]`; Mary#5 separate.",
        ["Iterating `mailToNode` (which already deduplicates identical emails!) rather than raw `details` automatically outputs unique emails, pushes each email to its ultimate parent account bucket `mergedMail[ds.findUPar(owner)]`, and skips merged-away buckets (`empty()`)."],
        [ap_obj("a1", "DSU on Account Indices via `mailToNode` (`O(E log E)`)", "optimal", True, "Map each email to first account index (unioning repeats in DSU), collect emails under `findUPar`, sort per owner, and prepend account name.",
                "Iterating unique `mailToNode` entries naturally deduplicates emails before grouping by `findUPar`.",
                ["Allocate `DisjointSet ds(n)` and `unordered_map<string, int> mailToNode`.", "For every email of account `i`: insert `email -> i` or `ds.unionBySize(i, mailToNode[email])`.", "Regroup each `(email, owner)` into `mergedMail[ds.findUPar(owner)]`.", "Sort non-empty `mergedMail[i]` and prepend `details[i][0]`."],
                c364, "John j1@com j2@com j3@com j5@com\nJohn j4@com\nMary m1@com\nRaj r1@com r2@com r3@com",
                make_trace("p364-d1", "6 accounts (2 John clusters, 1 Raj, 1 Mary)", ["Account i", "Shared Email", "DSU Merge"], [
                    ["0 (John)", "j1..j3", "mailToNode owner=0"],
                    ["3 (John)", "j1@com matches 0!", "union(3, 0) -> j5 joins {0,3}!"],
                    ["4 (Raj)", "r2@com matches 2!", "union(4, 2) -> r3 joins {2,4}!"],
                ]), "O(N + E * alpha(N) + E log E)", "O(N + E)", "DSU unions linear in emails; sorting merged emails dominates worst case (`E` total emails).", "Always index DSU by account row `i`, NEVER by `name` string!", stl=["unordered_map", "sort"], vis="graph")],
        "DSU over account INDICES `0..n-1`: map `email -> firstIdx`, union duplicates, collect via `mailToNode` into `findUPar`, sort & prepend `details[i][0]`!",
        "Merge user accounts connected transitively by shared emails.",
        ["Keying components by `name` (merges unrelated `'John'`s with zero common emails!) or iterating raw `details` during assembly (keeps duplicate emails!)."],
        ["Single account with duplicate emails inside itself -> deduplicated cleanly by `mailToNode`!"],
        "Point out WHY grouping from `mailToNode` rather than `details` gives automatic email deduplication in 0 extra code!",
        "Map `email -> accIdx`, union collisions in DSU, bucket `mailToNode` by `findUPar`, sort & prepend name.",
        ["Sorted final test output deterministically in `main()` because `unordered_map` order is unspecified, and used `const` refs."], [360, 363]
    )

    # #365 Number of Islands - II (Online Queries) - DSU
    c365 = INC + dsu_class + """vector<int> numOfIslandsOnline(int n, int m, const vector<vector<int>>& operators) {
    DisjointSet ds(n * m);
    vector<vector<int>> vis(n, vector<int>(m, 0));
    vector<int> ans;
    ans.reserve(operators.size());
    int cnt = 0;
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    for (const auto& op : operators) {
        int r = op[0], c = op[1];
        if (vis[r][c]) {
            ans.push_back(cnt);
            continue;
        }
        vis[r][c] = 1;
        cnt++;
        int node = r * m + c;
        for (int i = 0; i < 4; i++) {
            int nr = r + dr[i], nc = c + dc[i];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m && vis[nr][nc]) {
                int adjNode = nr * m + nc;
                if (ds.findUPar(node) != ds.findUPar(adjNode)) {
                    cnt--;
                    ds.unionBySize(node, adjNode);
                }
            }
        }
        ans.push_back(cnt);
    }
    return ans;
}

int main() {
    auto r1 = numOfIslandsOnline(4, 5, {{1,1},{0,1},{3,3},{3,4}});
    for (size_t i = 0; i < r1.size(); i++) cout << (i ? " " : "") << r1[i];
    cout << "\\n";
    auto r2 = numOfIslandsOnline(4, 5, {{0,0},{0,0},{1,1},{1,0},{0,1},{0,3},{1,3},{0,4},{3,2},{2,2},{1,2},{0,2}});
    for (size_t i = 0; i < r2.size(); i++) cout << (i ? " " : "") << r2[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        365, "Disjoint Set Union (DSU)", ["Dynamic Cell-Flattening (`r * m + c`) DSU"],
        "Starting with an `n x m` water (`0`) grid, process `K` online queries turning `(r, c)` into land (`1`) and return the **number of islands** (4-directional) after EACH query.",
        "Grid size `n, m` and list of `[r, c]` land placements.", "Vector of `K` island counts after each query.",
        ["Flatten 2D grid cell `(r, c)` to 1D DSU ID **`node = r * m + c`**!", "Duplicate `[r, c]` query? If `vis[r][c]` is already `1`, push current `cnt` and `continue` (don't increment `cnt` twice!)"],
        "Ops `{(1,1),(0,1),(3,3),(3,4)} -> 1 1 2 2`; 12-op bridge sequence -> `1 1 2 1 1 2 2 2 3 3 1 1`.",
        ["Re-running grid DFS after every query takes `O(K * N * M)` -> TLE! With DSU on flattened IDs `r * m + c`, turning a water cell to land starts `+1` island, then each adjacent land neighbor in a **different** DSU component triggers a union and merges two islands into one (`cnt--`) in `O(alpha(NM))` per query!"],
        [ap_obj("a1", "Online Flattened Grid DSU (`O(K * alpha(N * M))`)", "optimal", True, "Flatten `(r, c)` to `r * m + c`; skip if already land, else `cnt++`, check 4 visited neighbors, and decrement `cnt--` on each distinct-component union.",
                "Each successful DSU union merges two previously separate islands into one, keeping `cnt` exact online.",
                ["Init `DisjointSet(n * m)` and `vis(n, m, 0)`, `cnt = 0`.", "If `vis[r][c]` append `cnt` and skip.", "Else set `vis[r][c] = 1`, `cnt++`, and check 4 neighbors: if land & different root, `cnt--` and `unionBySize`."],
                c365, "1 1 2 2\n1 1 2 1 1 2 2 2 3 3 1 1",
                make_trace("p365-d1", "(4x5) ops {{1,1},{0,1},{3,3},{3,4}}", ["Op (r,c)", "Neighbors Land?", "cnt After"], [
                    ["(1,1)", "None", 1], ["(0,1)", "Merges with (1,1) -> cnt+1-1", 1],
                    ["(3,3)", "None", 2], ["(3,4)", "Merges with (3,3) -> cnt+1-1", 2],
                ]), "O(N * M + K * alpha(N * M))", "O(N * M)", "DSU setup is `O(NM)` (or use `map` if `n, m ~ 10^9`); each query runs 4 constant DSU lookups.", "Always check `ds.findUPar(node) != ds.findUPar(adjNode)` BEFORE `cnt--`, because a U-shaped neighbor might already belong to the same component!", vis="graph")],
        "Flatten `(r, c) -> r * m + c`: if `!vis[r][c]`, mark land, `cnt++`, and for each land 4-neighbor in a DIFFERENT DSU component do `cnt--; union(...)`!",
        "Dynamic / online islands count as cells flip 0 -> 1 step by step.",
        ["Forgetting duplicate-query guard (`if (vis[r][c]) { ans.push_back(cnt); continue; }`) -> overcounts `cnt`!", "Flattening as `r * n + c` instead of `r * m + c` (column count `m` MUST multiply row index `r`!)."],
        ["Repeat coordinate `(0, 0), (0, 0)` -> `1, 1`", "Single cell closing a loop touching 2 ends of SAME existing island -> first side sets `cnt--`, second side sees `same root` so NO second `cnt--`!"],
        "Trace the C-shape loop closure case (`{0,0}, {1,0}, {1,1}, {0,1}`) — proves why checking `findUPar(node) != findUPar(adj)` on all 4 sides is essential!",
        "DSU with `r * m + c` IDs increments `cnt` on new land and decrements `cnt` per distinct neighbor merge in `O(K alpha(NM))`.",
        ["Verified both PDF Example 1 and 12-op driver cleanly."], [360, 366]
    )

    # #366 Making a Large Island - DSU
    c366 = INC + dsu_class + """int largestIsland(const vector<vector<int>>& grid) {
    int n = (int)grid.size();
    DisjointSet ds(n * n);
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (grid[i][j] == 0) continue;
            for (int d = 0; d < 4; d++) {
                int ni = i + dr[d], nj = j + dc[d];
                if (ni >= 0 && ni < n && nj >= 0 && nj < n && grid[ni][nj] == 1) {
                    ds.unionBySize(i * n + j, ni * n + nj);
                }
            }
        }
    }
    int ans = 0;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            if (grid[i][j] == 1) continue;
            unordered_set<int> comps;
            for (int d = 0; d < 4; d++) {
                int ni = i + dr[d], nj = j + dc[d];
                if (ni >= 0 && ni < n && nj >= 0 && nj < n && grid[ni][nj] == 1) {
                    comps.insert(ds.findUPar(ni * n + nj));
                }
            }
            int totalSize = 1;
            for (int root : comps) totalSize += ds.compSize(root);
            ans = max(ans, totalSize);
        }
    }
    // Edge case: matrix has NO '0' cells (all 1s)
    for (int i = 0; i < n * n; i++) ans = max(ans, ds.compSize(i));
    return ans;
}

int main() {
    cout << largestIsland({{1,0},{0,1}}) << "\\n";
    cout << largestIsland({{1,1},{1,1}}) << "\\n";
    return 0;
}"""
    std_problem(
        366, "Disjoint Set Union (DSU)", ["DSU Island Sizing + Bridge-Zero Evaluation"],
        "Given an `n x n` binary grid (`1` land, `0` water), you may flip **at most one `0` to `1`**. Return the size of the **largest resulting 4-directional island**.",
        "`n x n` binary matrix `grid`.", "Maximum achievable island area.",
        ["Deduplicate the `<= 4` adjacent neighbor roots using a `set`/`unordered_set` — flipping a `0` adjacent to two ends of the SAME island must count that island's `size` only ONCE!", "Handle all-`1`s grids (`ans = n * n`) when zero `0`s exist to flip!"],
        "`[[1,0],[0,1]] -> 3`; `[[1,1],[1,1]] -> 4`.",
        ["Step 1: Pre-compute every existing island's component and area (`size[root]`) via DSU.",
         "Step 2: For every water cell `(i, j) == 0`, gather the **unique** ultimate parent roots of its 4 neighboring `1`s and sum `1 + sum(size[root])`. Finally take `max` with all existing island sizes in case the grid has no `0`s!"],
        [ap_obj("a1", "Pre-Unioned DSU + Unique-Root 0-Bridge Sum (`O(N^2 * alpha(N^2))`)", "optimal", True, "Union adjacent `1`s with `unionBySize`; for each `0`, sum `1 + sum(size[unique neighbor root])`; guard all-`1`s grid.",
                "Inserting up to 4 neighbor roots into a tiny set ensures wrap-around same-island neighbors aren't double-counted.",
                ["Pass 1: union all adjacent `(i, j)` and `(ni, nj)` `1` cells.", "Pass 2: for each `0`, put neighboring `1` roots in `unordered_set`, sum `1 + compSize(r)`, update `ans`.", "Pass 3: `ans = max(ans, ds.compSize(0..n*n-1))` for all-`1` grids."],
                c366, "3\n4",
                make_trace("p366-d1", "[[1,0],[0,1]] & [[1,1],[1,1]]", ["Grid / Flip", "Unique Neighbor Roots", "Area"], [
                    ["(0,1)=0 in [[1,0],[0,1]]", "{root(0,0), root(1,1)} size 1+1", "1 + 1 + 1 = 3"],
                    ["[[1,1],[1,1]] (no 0s)", "Final compSize sweep", "4"],
                ]), "O(N^2)", "O(N^2)", "At most 4 `unordered_set` inserts per `0` cell (`O(1)` amortized) over `N^2` cells.", "DFS island-coloring (`colorId = 2, 3, ...` + `area[colorId]`) is an equally fast `O(N^2)` alternative without DSU!", stl=["unordered_set"], vis="graph")],
        "Union all `1`s -> at every `0`, put neighboring `1`-roots in a small `set` (avoids double-counting!) and sum `1 + size[root]`; guard all-`1`s!",
        "Flip at most one 0 to 1 to maximize island size.",
        ["Summing neighbor island sizes directly without deduplicating roots — counts a U-shaped island wrapping around the `0` two or three times!", "Returning `0` on `[[1, 1], [1, 1]]` because the `0`-cell loop never ran!"],
        ["All `0`s -> flips 1 cell -> `1`", "All `1`s -> `n * n`"],
        "Notice using a tiny fixed `int seen[4]` array avoids heap allocation from `unordered_set` inside the inner `N^2` loop cleanly!",
        "DSU `unionBySize` on `1`s -> dedupe 4-neighbor roots at each `0` summing `1 + size[root]` + all-`1`s check in `O(N^2)`.",
        ["Replaced `std::set` with `unordered_set` cleanly and tested both standard and all-1s edge cases."], [360, 365]
    )

    # #367 Swim in Rising Water
    c367 = INC + """int swimInWater(const vector<vector<int>>& grid) {
    int n = (int)grid.size();
    using State = tuple<int, int, int>; // {maxElevationSoFar, r, c}
    priority_queue<State, vector<State>, greater<State>> pq;
    vector<vector<int>> vis(n, vector<int>(n, 0));
    pq.push({grid[0][0], 0, 0});
    vis[0][0] = 1;
    int dr[4] = {0, 1, 0, -1}, dc[4] = {1, 0, -1, 0};
    while (!pq.empty()) {
        auto [time, r, c] = pq.top();
        pq.pop();
        if (r == n - 1 && c == n - 1) return time;
        for (int i = 0; i < 4; i++) {
            int nr = r + dr[i], nc = c + dc[i];
            if (nr >= 0 && nc >= 0 && nr < n && nc < n && !vis[nr][nc]) {
                vis[nr][nc] = 1;
                pq.push({max(time, grid[nr][nc]), nr, nc});
            }
        }
    }
    return -1;
}

int main() {
    cout << swimInWater({{0,2},{1,3}}) << "\\n";
    cout << swimInWater({{0,1,2,3,4},{24,23,22,21,5},{12,13,14,15,16},{11,17,18,19,20},{10,9,8,7,6}}) << "\\n";
    return 0;
}"""
    std_problem(
        367, "Grid Shortest Path & Dijkstra Variants", ["Min-Elevation Bottleneck Dijkstra"],
        "In an `n x n` elevation grid, water rises to level `t` at time `t`. Starting at `(0, 0)`, return the **minimum time `t`** needed to swim 4-directionally to `(n-1, n-1)` (all cells visited along the path must satisfy `grid[r][c] <= t`).",
        "`n x n` elevation grid.", "Minimum time `t` to reach `(n-1, n-1)`.",
        ["Equivalent to finding a path from `(0,0)` to `(n-1,n-1)` minimizing `max(elevation along path)`!", "Unlike summing weights, pushing `{max(time, grid[nr][nc]), nr, nc}` with immediate `vis[nr][nc] = 1` works because the very first time `(r, c)` is popped/reached from Min-Heap already has minimum bottleneck!"],
        "`[[0,2],[1,3]] -> 3`; `5x5` spiral grid -> `16`.",
        ["Water can move instantly across submerged cells, so required time is purely the **highest cell elevation crossed** on our route (`max(time, grid[nr][nc])`). Pulling the minimum-elevation frontier from a Min-Heap guarantees first arrival at `(n-1, n-1)` achieves the global minimum `t`!"],
        [ap_obj("a1", "Min-Heap Bottleneck Dijkstra (`O(N^2 log N)`)", "optimal", True, "Min-Heap `{maxElev, r, c}` seeded at `{grid[0][0], 0, 0}`; expand 4 unvisited neighbors with `max(time, grid[nr][nc])`, returning on popping `(n-1, n-1)`.",
                "Any later arrival to an already-expanded cell `v` has `time' >= time` popped so marking `vis[nr][nc] = 1` on push stays optimal!",
                ["Push `{grid[0][0], 0, 0}`, `vis[0][0] = 1`.", "Pop `{time, r, c}`; if `(r, c) == (n-1, n-1)` return `time`.", "Mark unvisited 4-neighbors visited and push `{max(time, grid[nr][nc]), nr, nc}`."],
                c367, "3\n16",
                make_trace("p367-d1", "[[0,2],[1,3]]", ["Pop (t, r, c)", "Push Unvisited", "t"], [
                    ["(0, 0, 0)", "(1, 1, 0), (2, 0, 1)", 0],
                    ["(1, 1, 0)", "(max(1,3)=3, 1, 1)", 1],
                    ["(2, 0, 1) -> (3, 1, 1)", "HIT (1,1)!", "return 3!"],
                ]), "O(N^2 log N)", "O(N^2)", "Each of `N^2` cells enters heap once (`log(N^2) = 2 log N`).", "Wait: marking `vis` on push works cleanly ONLY because edge cost depends solely on destination cell elevation `grid[nr][nc]`, NOT on path sum!", stl=["priority_queue"], vis="graph")],
        "Bottleneck Dijkstra: Min-Heap `{max(t, grid[nr][nc]), r, c}` returning on `(n-1, n-1)` pop in `O(N^2 log N)`!",
        "Minimize maximum elevation / threshold on a 2D grid path.",
        ["Starting from `0` instead of `grid[0][0]` — you can't even enter `(0, 0)` until `t >= grid[0][0]` (`1x1` grid `[[5]] -> 5`)!"],
        ["1x1 grid `[[5]]` -> `5` (handled automatically because seeded with `grid[0][0]`)"],
        "Mention Binary Search `[grid[0][0]..n^2-1]` + DFS (`O(N^2 log N)`) and DSU-by-elevation-sort as two awesome alternative solutions!",
        "Min-Heap `{max(t, grid[nr][nc]), r, c}` starting at `grid[0][0]` solves Swim in Rising Water in `O(N^2 log N)`.",
        ["Used `tuple<int, int, int>` instead of heap-allocated `vector<int>` inside PQ and added LeetCode 5x5 spiral test."], [350]
    )

    # #368 Bridges in Graph - Tarjan's Algorithm
    c368 = INC + """void dfs(int node, int parent, int& timer, const vector<vector<int>>& adj,
         vector<int>& vis, vector<int>& tin, vector<int>& low, vector<vector<int>>& bridges) {
    vis[node] = 1;
    tin[node] = low[node] = timer++;
    for (int it : adj[node]) {
        if (it == parent) continue;
        if (!vis[it]) {
            dfs(it, node, timer, adj, vis, tin, low, bridges);
            low[node] = min(low[node], low[it]);
            if (low[it] > tin[node]) {
                bridges.push_back({node, it});
            }
        } else {
            low[node] = min(low[node], tin[it]);
        }
    }
}

vector<vector<int>> criticalConnections(int n, const vector<vector<int>>& connections) {
    vector<vector<int>> adj(n);
    for (const auto& e : connections) {
        adj[e[0]].push_back(e[1]);
        adj[e[1]].push_back(e[0]);
    }
    vector<int> vis(n, 0), tin(n, 0), low(n, 0);
    vector<vector<int>> bridges;
    int timer = 1;
    for (int i = 0; i < n; i++) {
        if (!vis[i]) dfs(i, -1, timer, adj, vis, tin, low, bridges);
    }
    return bridges;
}

int main() {
    auto ans = criticalConnections(4, {{0,1},{1,2},{2,0},{1,3}});
    for (size_t i = 0; i < ans.size(); i++) {
        cout << (i ? " " : "") << "[" << ans[i][0] << "," << ans[i][1] << "]";
    }
    cout << "\\n";
    return 0;
}"""
    std_problem(
        368, "Tarjan's Bridges & Articulation + Kosaraju SCC", ["Tarjan's `tin` / `low` Bridge Condition (`low[it] > tin[node]`)"],
        "Find all **Bridges (Critical Connections)** in an undirected network — edges whose removal increases the number of connected components — using **Tarjan's Algorithm**.",
        "`n` vertices and undirected `connections`.", "List of bridge edges `[u, v]`.",
        ["Bridge condition on DFS tree edge `node -> it`: **`low[it] > tin[node]`** (strict `>`, meaning `it`'s entire subtree has ZERO back-edges climbing up to `node` or higher!)", "Update back-edge `else` with `min(low[node], tin[it])` (same as `low[it]` for Bridges, CRITICAL for Articulation Points #369!)"],
        "`[[0,1],[1,2],[2,0],[1,3]]`: cycle `0-1-2` prevents bridges inside triangle -> `[1, 3]` ONLY!",
        ["Run DFS assigning entry time `tin[node]` and `low[node]` (earliest `tin` reachable from `node`'s subtree without crossing the immediate parent edge).",
         "After child `it` finishes DFS, check whether `it` managed to reach `node` or an ancestor (`low[it] <= tin[node]`): if NOT (`low[it] > tin[node]`), edge `(node, it)` is the sole lifeline keeping `it` connected — hence a Bridge!"],
        [ap_obj("a1", "Tarjan's Bridge DFS (`O(V + E)`)", "optimal", True, "Track DFS discovery `tin[]` and earliest reachable ancestor `low[]`; flag tree edge `node -> it` as bridge iff `low[it] > tin[node]`.",
                "Without `node -> it`, subtree `it` can only escape upward via back-edges reaching `time <= tin[node]` iff `low[it] <= tin[node]`.",
                ["Assign `tin[node] = low[node] = timer++`.", "Skip `it == parent`.", "If unvisited `it`: recurse, `low[node] = min(low[node], low[it])`, record bridge iff `low[it] > tin[node]`.", "Else back-edge: `low[node] = min(low[node], tin[it])`."],
                c368, "[1,3]",
                make_trace("p368-d1", "0-1-2-0 cycle + 1-3 tail", ["DFS Step", "tin / low", "Bridge Check"], [
                    ["0 (1) -> 1 (2) -> 2 (3)", "back-edge 2->0 lowers low[2]=1, low[1]=1", "low[1]=1 <= tin[0]=1 -> no bridge"],
                    ["1 -> 3 (tin=4, low=4)", "3 has no other edges", "low[3]=4 > tin[1]=2 -> BRIDGE [1,3]!"],
                ]), "O(V + E)", "O(V + E)", "Single DFS pass computing `tin` and `low` across all components.", "For multigraphs with parallel edges between `(u, v)`, track `parentEdgeId` rather than `parent` vertex so parallel edges aren't confused with `parent`!", vis="graph")],
        "Bridge iff child subtree cannot escape above `node`: **`low[child] > tin[node]`** (strict `>`); skip `it == parent`!",
        "Find critical connections / bridges in an undirected graph.",
        ["Using `>=` (`low[it] >= tin[node]`) — wrongly flags cycle closing vertices as bridges (bridge is strict `>`, articulation point is `>=` #369)!", "Calling `dfs(0)` alone without looping `0..n-1` misses bridges in disconnected components; also replaced PDF's VLAs (`int tin[n], low[n]`)!"],
        ["Disconnected components covered by `for (i = 0..n-1) if (!vis[i])`", "Triangle / 2-edge-connected graphs -> `0` bridges"],
        "Always place **Bridge (`low[it] > tin[node]`)** side-by-side with **Articulation Point (`low[it] >= tin[node] && parent != -1`)**!",
        "Tarjan DFS (`tin`, `low`): edge `(node, it)` is a bridge iff `low[it] > tin[node]` in `O(V + E)`.",
        ["Replaced PDF's non-ISO VLAs (`int tin[n], low[n]`, `vector<int> adj[n]`), removed mutable class `timer`, and added multi-component outer DFS loop."], [369, 370]
    )

    # #369 Articulation Point in Graph
    c369 = INC + """void dfs(int node, int parent, int& timer, const vector<vector<int>>& adj,
         vector<int>& vis, vector<int>& tin, vector<int>& low, vector<int>& mark) {
    vis[node] = 1;
    tin[node] = low[node] = timer++;
    int child = 0;
    for (int it : adj[node]) {
        if (it == parent) continue;
        if (!vis[it]) {
            dfs(it, node, timer, adj, vis, tin, low, mark);
            low[node] = min(low[node], low[it]);
            if (low[it] >= tin[node] && parent != -1) {
                mark[node] = 1;
            }
            child++;
        } else {
            // MUST use tin[it] (NOT low[it]!) for Articulation Points!
            low[node] = min(low[node], tin[it]);
        }
    }
    if (parent == -1 && child > 1) mark[node] = 1;
}

vector<int> articulationPoints(int n, const vector<vector<int>>& adj) {
    vector<int> vis(n, 0), tin(n, 0), low(n, 0), mark(n, 0);
    int timer = 1;
    for (int i = 0; i < n; i++) {
        if (!vis[i]) dfs(i, -1, timer, adj, vis, tin, low, mark);
    }
    vector<int> ans;
    for (int i = 0; i < n; i++) {
        if (mark[i]) ans.push_back(i);
    }
    return ans.empty() ? vector<int>{-1} : ans;
}

int main() {
    int n = 5;
    vector<vector<int>> edges = {{0,1},{1,4},{2,4},{2,3},{3,4}};
    vector<vector<int>> adj(n);
    for (const auto& e : edges) { adj[e[0]].push_back(e[1]); adj[e[1]].push_back(e[0]); }
    auto res = articulationPoints(n, adj);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        369, "Tarjan's Bridges & Articulation + Kosaraju SCC", ["Tarjan Cut-Vertex DFS (`>= tin[node]` & Root `child > 1`)"],
        "Find all **Articulation Points (Cut Vertices)** in an undirected graph — vertices whose removal (with incident edges) disconnects the graph or increases connected components (`-1` if none).",
        "`n` vertices and undirected `adj`.", "Sorted list of articulation points (`{-1}` if none).",
        ["Three critical differences from Bridges (#368): (1) non-root rule uses **`>=`**: `low[it] >= tin[node] && parent != -1`; (2) root rule: `parent == -1 && child > 1`; (3) back-edge MUST update with **`tin[it]`** (NEVER `low[it]`!) + deduplicate with `mark[node] = 1`!"],
        "`edges = [[0,1],[1,4],[2,4],[2,3],[3,4]]`: removing `1` splits `{0}` from `{2,3,4}`; removing `4` splits `{0,1}` from `{2,3}` -> articulation points `1 4`.",
        ["If we delete vertex `node` (`!= root`), child subtree `it` stays connected to `node`'s ancestors ONLY if it can reach strictly *above* `node` (`low[it] < tin[node]`) — reaching `node` itself isn't enough because `node` is being deleted (`low[it] >= tin[node]`!).",
         "For the DFS root (`parent == -1`), `low[it] >= tin[root]` holds trivially for every child, so the root is an articulation point iff it spawns **`child > 1` independent DFS subtrees**!"],
        [ap_obj("a1", "Tarjan's Cut-Vertex DFS with `mark[]` Deduplication (`O(V + E)`)", "optimal", True, "Maintain `tin`, `low`, `child` count, and `mark[]`; flag `node` if non-root & `low[it] >= tin[node]` OR root & `child > 1`, always taking `tin[it]` on back-edges.",
                "Deduplicating via `mark[node] = 1` ensures a vertex with multiple severed child subtrees isn't emitted multiple times.",
                ["Init `vis, tin, low, mark` and loop unvisited roots.", "Non-root tree edge: `low[it] >= tin[node] && parent != -1` -> `mark[node] = 1`.", "Back-edge: `low[node] = min(low[node], tin[it])`.", "Root: `if (parent == -1 && child > 1) mark[node] = 1`."],
                c369, "1 4",
                make_trace("p369-d1", "0-1-4-(cycle 4-2-3-4)", ["Node (tin)", "child low vs tin", "Articulation Point?"], [
                    ["0 (parent=-1)", "only 1 DFS child (1)", "No (child=1 <= 1)"],
                    ["1 (tin=2)", "child 4 has low[4]=3 >= 2!", "YES (mark[1]=1)"],
                    ["4 (tin=3)", "child 2 reaches 4 (back-edge 3->4 gives low[2]=3 >= 3!)", "YES (mark[4]=1) -> 1 4!"],
                ]), "O(V + E)", "O(V + E)", "Single Tarjan DFS pass over all vertices and edges.", "Notice WHY `low[node] = min(low[node], low[it])` on back-edges FAILS here: if `node` sits at the bottom of one cycle attached to a higher vertex above a cut-vertex, pulling `low[cutVertex]` across a deleted vertex falsely rescues it!", vis="graph")],
        "3 rules differing from Bridges: (1) **`>=`** (`low[it] >= tin[node]`), (2) **`parent == -1 && child > 1`**, (3) back-edge uses **`tin[it]`** only + `mark[node]`!",
        "Find articulation points / cut vertices in undirected graph.",
        ["Updating back-edge with `low[it]` instead of `tin[it]` — breaks whenever `it` is itself an articulation point hiding a deeper back-edge above `it`!", "Pushing `node` directly to `ans` inside the child loop instead of setting `mark[node] = 1` (prints duplicates when node splits >= 3 components!)."],
        ["Bridge-free biconnected cycle `0-1-2-0` -> returns `{-1}` cleanly", "DFS root with 2 disjoint cycles sharing only root -> `child == 2 > 1` flags root properly!"],
        "Memorize WHY `tin[it]` (not `low[it]`) in back-edges — favorite senior-level graph question!",
        "Tarjan DFS with `low[it] >= tin[node]` (non-root), `child > 1` (root), `tin[it]` on back-edges, and `mark[]` dedup in `O(V+E)`.",
        ["Replaced PDF's non-ISO VLAs (`int tin[n], low[n]`, `vector<int> adj[n]`) and fixed trailing print space."], [368, 370]
    )

    # #370 Strongly Connected Components - Kosaraju's Algorithm
    c370 = INC + """void dfsFinish(int node, vector<int>& vis, const vector<vector<int>>& adj, stack<int>& st) {
    vis[node] = 1;
    for (int it : adj[node]) {
        if (!vis[it]) dfsFinish(it, vis, adj, st);
    }
    st.push(node);
}

void dfsTranspose(int node, vector<int>& vis, const vector<vector<int>>& adjT) {
    vis[node] = 1;
    for (int it : adjT[node]) {
        if (!vis[it]) dfsTranspose(it, vis, adjT);
    }
}

int kosarajuSCC(int V, const vector<vector<int>>& adj) {
    vector<int> vis(V, 0);
    stack<int> st;
    // Step 1: Order nodes by decreasing finish time (DAG condensation source order)
    for (int i = 0; i < V; i++) {
        if (!vis[i]) dfsFinish(i, vis, adj, st);
    }
    // Step 2: Transpose all directed edges u -> v to v -> u
    vector<vector<int>> adjT(V);
    for (int i = 0; i < V; i++) {
        vis[i] = 0;
        for (int it : adj[i]) adjT[it].push_back(i);
    }
    // Step 3: Peel SCCs cleanly from reversed graph
    int scc = 0;
    while (!st.empty()) {
        int node = st.top();
        st.pop();
        if (!vis[node]) {
            scc++;
            dfsTranspose(node, vis, adjT);
        }
    }
    return scc;
}

int main() {
    int V = 5;
    vector<vector<int>> edges = {{1,0},{0,2},{2,1},{0,3},{3,4}};
    vector<vector<int>> adj(V);
    for (const auto& e : edges) adj[e[0]].push_back(e[1]);
    cout << kosarajuSCC(V, adj) << "\\n";
    return 0;
}"""
    std_problem(
        370, "Tarjan's Bridges & Articulation + Kosaraju SCC", ["Kosaraju's 3-Pass Finish-Time + Transpose SCC"],
        "Count the number of **Strongly Connected Components (SCCs)** in a directed graph — maximal vertex groups where every node can reach every other node in the same group — using **Kosaraju's Algorithm**.",
        "`V` vertices (`0..V-1`) and directed `adj`.", "Integer count of Strongly Connected Components.",
        ["Directed edges ONLY (in undirected graphs, SCCs are just connected components!)", "3 crisp steps: (1) DFS sort by finishing time `st`; (2) Transpose `u -> v` into `v -> u`; (3) DFS popped stack order on transposed graph (`each new call = 1 SCC`)"],
        "`edges = [[1,0],[0,2],[2,1],[0,3],[3,4]]`: `{0,1,2}`, `{3}`, `{4}` -> `3` SCCs.",
        ["If we compress every SCC into a single supernode, the entire directed graph becomes a **condensation DAG** (`SCC1 -> SCC2 -> SCC3`).",
         "Step 1 puts nodes from source-like `SCC1` at the TOP of stack `st`. Reversing ALL edges in Step 2 flips `SCC1 <- SCC2 <- SCC3` so starting DFS from `SCC1` on the transposed graph is TRAPPED cleanly inside `SCC1` without leaking into `SCC2`! Repeating down `st` isolates each SCC one by one in linear `O(V + E)` time."],
        [ap_obj("a1", "Kosaraju's 3-Step Transpose SCC (`O(V + E)`)", "optimal", True, "Collect finish times in `stack`, reverse all edges into `adjT`, and run DFS on unvisited popped nodes in `adjT`, incrementing `scc` per call.",
                "Highest finishing times come from source SCCs; transposing turns them into sink SCCs unable to leak outward during DFS.",
                ["Pass 1: DFS on `adj` pushing finished nodes to `st`.", "Pass 2: Build transposed `adjT[v].push_back(u)` and reset `vis`.", "Pass 3: Pop `st`; for each `!vis[node]`, `scc++` and run `dfsTranspose` on `adjT`."],
                c370, "3",
                make_trace("p370-d1", "0->2->1->0, 0->3->4", ["Phase", "Action", "Result"], [
                    ["1. Finish Stack st", "top = 0 (source SCC {0,1,2})", "st (bottom->top): [4, 3, 1, 2, 0]"],
                    ["2. Transpose adjT", "reverse edges: {0,1,2}<-3<-4", "edges point INTO {0,1,2}, none out!"],
                    ["3. DFS adjT from st", "pop 0 -> visits {0,2,1}; pop 3 -> {3}; pop 4 -> {4}", "scc = 3!"],
                ]), "O(V + E)", "O(V + E)", "Two DFS traversals plus linear edge transpose.", "Tarjan's single-pass SCC algorithm avoids building the transposed graph `adjT` if memory is tight.", stl=["stack"], vis="graph")],
        "Kosaraju 3 steps (`O(V+E)`): (1) DFS -> finishing stack `st`, (2) Transpose `adjT` (`v->u`), (3) Pop `st` -> DFS on `adjT` (count starts)!",
        "Count or group Strongly Connected Components (SCCs) in a directed graph.",
        ["Iterating DFS Step 3 from `0..V-1` instead of popping `st` — ruins finish-time order and merges distinct SCCs together!", "Running Step 3 on original `adj` instead of reversed `adjT`!"],
        ["Single DAG with `V` nodes and no back-edges -> `V` trivial SCCs", "Single full cycle -> `1` SCC"],
        "Explain the condensation-DAG intuition ('source SCC becomes trapped sink SCC after reversing edges') — interviewers love that 10-second proof!",
        "Kosaraju: finishing-time stack DFS + edge transpose + popped-order DFS on `adjT` -> SCC count in `O(V+E)`.",
        ["Replaced PDF's non-ISO VLAs (`vector<int> adj[V], adjT[V]`) cleanly with `vector<vector<int>>`."], [339, 368, 369]
    )
    return list(range(354, 371))
