from dsa_gen_helpers import INC, make_trace, ap_obj, std_problem


def build_part2():
    # #337 Bipartite Graph | DFS Implementation
    c337 = INC + """bool dfs(int node, int col, vector<int>& color, const vector<vector<int>>& adj) {
    color[node] = col;
    for (int it : adj[node]) {
        if (color[it] == -1) {
            if (!dfs(it, 1 - col, color, adj)) return false;
        } else if (color[it] == col) {
            return false;
        }
    }
    return true;
}

bool isBipartite(int V, const vector<vector<int>>& adj) {
    vector<int> color(V, -1);
    for (int i = 0; i < V; i++) {
        if (color[i] == -1 && !dfs(i, 0, color, adj)) return false;
    }
    return true;
}

int main() {
    vector<vector<int>> nonBip = {{2, 3}, {3}, {0, 3}, {0, 2, 1}}; // odd cycle 0-2-3-0
    vector<vector<int>> bip = {{1, 2}, {0, 3}, {0, 3}, {1, 2}};   // 4-cycle 0-1-3-2-0
    cout << boolalpha << isBipartite(4, nonBip) << " " << isBipartite(4, bip) << "\\n";
    return 0;
}"""
    std_problem(
        337, "Cycle Detection & Coloring", ["Two-Color DFS Odd-Cycle Check"],
        "Check whether an undirected graph is **bipartite** (vertices can be partitioned into 2 sets / colored with 2 colors `{0, 1}` such that no edge joins same-colored endpoints).",
        "Vertex count `V` and undirected adjacency list `adj`.", "`true` if bipartite, `false` otherwise.",
        ["A graph is bipartite IF AND ONLY IF it contains **no odd-length cycle**", "Maintain `color(V, -1)` and run 2-coloring DFS (`1 - col`) across ALL components"],
        "Odd cycle `(0,2,3)` -> `false`; even 4-cycle `(0,1,3,2)` -> `true`.",
        ["Assigning color `0` to the start vertex forces every neighbor to take color `1`, their neighbors `0`, etc. If any visited neighbor already carries the SAME color `col`, an odd-length cycle exists and bipartite 2-coloring is impossible!"],
        [ap_obj("a1", "Multi-Component 2-Coloring DFS (`O(V + 2E)`)", "optimal", True, "Initialize `color(V, -1)`; DFS each uncolored vertex with `0`, flipping `1 - col` across edges and returning `false` on any same-color collision.",
                "Even cycles alternate cleanly `0-1-0-1`, while any odd cycle forces an adjacent `(col, col)` conflict.",
                ["Create `vector<int> color(V, -1)`.", "Loop `i = 0..V-1`: if `color[i] == -1`, run `dfs(i, 0, color, adj)`.", "Inside `dfs`: color node, recurse `1 - col` on uncolored neighbors, reject `color[nbr] == col`."],
                c337, "false true",
                make_trace("p337-d1", "Triangle 0-2-3-0", ["Call (node, col)", "Neighbor Check", "Result"], [
                    ["(0, 0) -> (2, 1)", "2 uncolored -> 1", "color=[0,-1,1,-1]"],
                    ["(3, 0)", "from 2: color[3]=0; checks edge (3,0): BOTH color 0!", "CONFLICT -> false!"],
                ]), "O(V + 2E)", "O(V)", "Every vertex colored once; BFS level-parity coloring works identically iteratively.", "Disconnected components are checked independently (a graph is bipartite iff ALL its components are bipartite).", vis="graph")],
        "A graph is bipartite <=> ZERO odd-length cycles! Run 2-color DFS (`color[V] = -1`, flip `1 - col`) across all uncolored vertices.",
        "Check bipartite / 2-colorability / no odd cycles in graph.",
        ["Forgetting the `for (i = 0..V-1)` component loop (misses odd cycles in disconnected components).", "Using VLA `int color[V];` instead of `vector<int> color(V, -1)`."],
        ["Acyclic trees and linear chains are ALWAYS bipartite (`0-1-0-1...`)", "Isolated node (no edges) -> trivially bipartite (`true`)"],
        "BFS coloring works identically (`q.push(nbr)` with `color[nbr] = 1 - color[node]`) and avoids recursion depth issues.",
        "2-color DFS (`color=-1`, flip `1-col`) across components detects odd cycles in `O(V + 2E)`.",
        ["Replaced PDF's non-ISO VLA `int color[V]` with `vector<int>` and tested both bipartite & odd-cycle graphs."], [329, 330]
    )

    # #338 Detect cycle in a directed graph (using DFS)
    c338 = INC + """bool dfsCheck(int node, const vector<vector<int>>& adj, vector<int>& vis, vector<int>& pathVis) {
    vis[node] = 1;
    pathVis[node] = 1;
    for (int it : adj[node]) {
        if (!vis[it]) {
            if (dfsCheck(it, adj, vis, pathVis)) return true;
        } else if (pathVis[it]) {
            return true;
        }
    }
    pathVis[node] = 0; // Backtrack off active recursion path!
    return false;
}

bool isCyclicDFS(int V, const vector<vector<int>>& adj) {
    vector<int> vis(V, 0), pathVis(V, 0);
    for (int i = 0; i < V; i++) {
        if (!vis[i] && dfsCheck(i, adj, vis, pathVis)) return true;
    }
    return false;
}

int main() {
    vector<vector<int>> adjCyc = {{},{2},{3},{4,7},{5},{6},{},{5},{9},{10},{8}};
    vector<vector<int>> adjDag = {{},{2},{3},{4},{}};
    cout << boolalpha << isCyclicDFS(11, adjCyc) << " " << isCyclicDFS(5, adjDag) << "\\n";
    return 0;
}"""
    std_problem(
        338, "Cycle Detection & Coloring", ["Directed `vis[] + pathVis[]` Backtracking DFS"],
        "Detect whether a **directed graph** with `V` vertices contains any directed cycle using DFS.",
        "Vertex count `V` and directed adjacency list `adj`.", "`true` if directed cycle exists, `false` if DAG.",
        ["Track TWO states: `vis[node]` (globally visited) AND `pathVis[node]` (currently on the active recursion stack)", "A back-edge proves a directed cycle ONLY when `pathVis[it]` is `1` — reaching a previously finished diamond branch (`vis=1, pathVis=0`) is NOT a cycle!"],
        "Directed graph containing `8 -> 9 -> 10 -> 8 -> true`; straight DAG `1->2->3->4 -> false`.",
        ["In a directed diamond (`1->2->4` and `1->3->4`), `4` is reached twice along different paths without any cycle! Using `pathVis[node] = 1` on entry and clearing `pathVis[node] = 0` on unwind precisely marks ancestors currently on the call stack, detecting true cycles iff an edge hits `pathVis[it] == 1`."],
        [ap_obj("a1", "Dual-Flag Directed Cycle DFS (`vis + pathVis`, `O(V + E)`)", "optimal", True, "Maintain `vis` and active recursion `pathVis`; return `true` when an outgoing edge hits `pathVis[nbr] == 1`, clearing `pathVis[node] = 0` before return.",
                "Directed DFS back-edge exists iff an ancestor still on the current recursion path is revisited.",
                ["Init `vis(V, 0)` and `pathVis(V, 0)`.", "Per unvisited vertex `i`, run `dfsCheck`: set `vis[node] = pathVis[node] = 1`.", "For `it`: if `!vis[it]` recurse; else if `pathVis[it]` return `true`.", "Reset `pathVis[node] = 0` before returning `false`."],
                c338, "true false",
                make_trace("p338-d1", "1->2->3->{4,7}->5->6 & 8->9->10->8", ["Node / Branch", "vis / pathVis", "Verdict"], [
                    ["3 -> 4 -> 5 -> 6", "6 backtracks (pathVis[5,6]=0)", "Not on stack!"],
                    ["7 -> 5", "vis[5]==1, pathVis[5]==0!", "Diamond join -> NO cycle"],
                    ["8 -> 9 -> 10 -> 8", "pathVis[8]==1 on stack!", "CYCLE DETECTED -> true!"],
                ]), "O(V + E)", "O(V)", "Every node enters/leaves recursion stack once across `vis[]`.", "Can also use a single 3-state array (`0 = unvisited`, `1 = visiting`, `2 = done`) to halve visited memory!", vis="graph")],
        "Directed cycle != Undirected cycle! Need BOTH `vis[]` AND `pathVis[]` (backtrack `pathVis[node]=0` on exit) — cycle exists iff edge hits `pathVis[nbr]==1`!",
        "Directed graph cycle check using DFS.",
        ["Checking `else if (vis[it])` instead of `else if (pathVis[it])` — treats DAG diamonds (`1->2->4, 1->3->4`) as fake cycles!", "Forgetting `pathVis[node] = 0` on backtracking!"],
        ["Self-loop `u -> u`: `vis[u]` & `pathVis[u]` are both `1`, detected immediately!"],
        "Mention Kahn's BFS alternative (`topo.size() != V` -> #341) AND single 3-state array (`0, 1, 2`) cleanly!",
        "Directed DFS tracking `vis` + `pathVis` (`=0` on unwind): hit `pathVis[nbr]` => cycle in `O(V + E)`.",
        ["Replaced PDF's non-ISO VLAs `int vis[V], pathVis[V]` with `std::vector<int>` and tested both cyclic & DAG graphs."], [330, 341]
    )

    # #339 Topological Sort Algorithm (DFS + Kahn's BFS)
    c339_1 = INC + """void dfs(int node, const vector<vector<int>>& adj, vector<int>& vis, stack<int>& st) {
    vis[node] = 1;
    for (int it : adj[node]) {
        if (!vis[it]) dfs(it, adj, vis, st);
    }
    st.push(node); // Push AFTER all descendants finish!
}

vector<int> topoSortDFS(int V, const vector<vector<int>>& adj) {
    vector<int> vis(V, 0);
    stack<int> st;
    for (int i = 0; i < V; i++) {
        if (!vis[i]) dfs(i, adj, vis, st);
    }
    vector<int> ans;
    while (!st.empty()) {
        ans.push_back(st.top());
        st.pop();
    }
    return ans;
}

int main() {
    vector<vector<int>> adj = {{}, {}, {3}, {1}, {0, 1}, {0, 2}};
    auto res = topoSortDFS(6, adj);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    c339_2 = INC + """vector<int> topoSortKahn(int V, const vector<vector<int>>& adj) {
    vector<int> indegree(V, 0);
    for (int i = 0; i < V; i++) {
        for (int it : adj[i]) indegree[it]++;
    }
    queue<int> q;
    for (int i = 0; i < V; i++) {
        if (indegree[i] == 0) q.push(i);
    }
    vector<int> topo;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        topo.push_back(node);
        for (int it : adj[node]) {
            if (--indegree[it] == 0) q.push(it);
        }
    }
    return topo;
}

int main() {
    vector<vector<int>> adj = {{}, {}, {3}, {1}, {0, 1}, {0, 2}};
    auto res = topoSortKahn(6, adj);
    for (size_t i = 0; i < res.size(); i++) cout << (i ? " " : "") << res[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        339, "Topological Sort & DAG Ordering", ["DFS Postorder Finishing Stack", "Kahn's Indegree-0 Queue BFS"],
        "Given a **Directed Acyclic Graph (DAG)** with `V` vertices (`0..V-1`), return any valid **Topological Sort** — a linear ordering where for every directed edge `u -> v`, `u` appears before `v`.",
        "Vertex count `V` and directed DAG `adj`.", "Valid topological ordering of all `V` vertices.",
        ["Topological sorting exists IF AND ONLY IF the directed graph is acyclic (**DAG**)", "DFS pushes `node` onto `stack` AFTER visiting all outgoing edges; popping the stack reverses finishing times into valid topo order!"],
        "`adj = [[], [], [3], [1], [0,1], [0,2]]`: DFS gives `5 4 2 3 1 0`; Kahn's BFS gives `4 5 0 2 3 1` (both valid!).",
        ["In DFS, a vertex `u` finishes strictly AFTER all nodes reachable from `u`, so pushing `u` onto a LIFO stack upon DFS exit guarantees `u` pops BEFORE all its descendants `v`.",
         "In Kahn's BFS (#340), repeatedly peel vertices with `indegree == 0`, decrementing neighbor indegrees — automatically detecting cycles too if `< V` nodes are emitted!"],
        [
            ap_obj("a1", "DFS Postorder Finishing Stack (`O(V + E)`)", "optimal", True, "Run DFS over all components, pushing each `node` onto `stack` AFTER all its outgoing edges finish; pop stack into output.",
                   "Finishing time of `u` strictly exceeds every reachable `v`, so reversing postorder puts every `u` before `v`.",
                   ["Loop `i = 0..V-1`: call `dfs(i)` if unvisited.", "Inside `dfs`: recurse unvisited neighbors, then `st.push(node)`.", "Pop all elements of `st` into `ans`."],
                   c339_1, "5 4 2 3 1 0", make_trace("p339-a1-d1", "DAG 5->{0,2}, 4->{0,1}, 2->3->1", ["Finish Order", "Stack Push", "Popped Topo"], [
                       ["0 -> 1 -> 3 -> 2 -> 4 -> 5", "[0, 1, 3, 2, 4, 5]", "5 4 2 3 1 0"],
                   ]), "O(V + E)", "O(V)", "Each node pushed/popped once.", "Unlike Kahn's BFS, raw DFS topo-sort does NOT warn you if input unexpectedly contains a cycle unless paired with `pathVis`.", stl=["stack"], vis="graph"),
            ap_obj("a2", "Kahn's Indegree-0 Queue BFS (`O(V + E)`)", "optimal", True, "Compute `indegree[]`; enqueue all `0`-indegree vertices, peel & decrement neighbor indegrees to `0`.",
                   "Any `0`-indegree vertex has all prerequisites already satisfied.",
                   ["Count `indegree[v]++` for all edges `u -> v`.", "Enqueue `indegree == 0` vertices.", "Pop `node` into `topo`; `--indegree[nbr] == 0 -> push`."],
                   c339_2, "4 5 0 2 3 1", make_trace("p339-a2-d1", "Kahn BFS on same DAG", ["indegree==0 Queue", "Popped", "Decremented to 0"], [
                       ["[4, 5]", "4, 5", "0, 2 (from 4, 5)"], ["[0, 2]", "0, 2", "3 (from 2) -> 1 (from 3)"],
                   ]), "O(V + E)", "O(V)", "Iterative linear BFS; swap `queue` for `priority_queue` when asked for lexicographically smallest topo order!", "Fails to emit all V vertices automatically if cycle exists (`#341`).", stl=["queue"], vis="graph"),
        ],
        "DFS: `st.push(node)` AFTER exploring all `adj[node]`, then pop stack! Or Kahn's BFS: peel `indegree == 0` nodes.",
        "Topological ordering of a DAG.",
        ["Assuming topological sort is unique — a DAG often admits multiple valid orderings (both `5 4 2 3 1 0` and `4 5 0 2 3 1` pass!).", "Pushing `node` onto `st` BEFORE recursing on neighbors (yields wrong preorder instead of reversed postorder!)."],
        ["Disconnected DAG components still appear completely in output", "Cyclic graph cannot be topologically sorted"],
        "Always check whether problem asks for **lexicographically smallest** topo order -> swap `queue` for Min-Heap `priority_queue` in Kahn's!",
        "Postorder `st.push(node)` reversed (DFS) OR `indegree==0` peeling (Kahn BFS) in `O(V + E)`.",
        ["Replaced PDF's non-ISO VLAs `vector<int> adj[V]` with `std::vector<vector<int>>` and fixed trailing space."], [340, 341, 342]
    )

    # #340 Kahn's Algorithm (Dedicated BFS Topological Sort)
    c340 = INC + """vector<int> topoSortKahn(int V, const vector<vector<int>>& adj) {
    vector<int> inDegree(V, 0), ans;
    for (int i = 0; i < V; i++) {
        for (int it : adj[i]) inDegree[it]++;
    }
    queue<int> q;
    for (int i = 0; i < V; i++) {
        if (inDegree[i] == 0) q.push(i);
    }
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        ans.push_back(node);
        for (int it : adj[node]) {
            if (--inDegree[it] == 0) q.push(it);
        }
    }
    return ans;
}

int main() {
    vector<vector<int>> adj = {{}, {}, {3}, {1}, {0, 1}, {0, 2}};
    auto ans = topoSortKahn(6, adj);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        340, "Topological Sort & DAG Ordering", ["Kahn's Indegree-Peeling Queue BFS"],
        "Implement **Kahn's Algorithm** (BFS using vertex in-degrees) to produce a valid Topological Sort of a Directed Acyclic Graph.",
        "Vertex count `V` and adjacency list `adj`.", "Valid topological ordering vector.",
        ["At least one vertex in every non-empty DAG MUST have `indegree == 0`", "Decrementing `inDegree[it]` simulates deleting `node` and its outgoing edges from the DAG"],
        "`V=6`, `adj=[[],[],[3],[1],[0,1],[0,2]]` -> `4 5 0 2 3 1`.",
        ["Compute initial incoming edge count `inDegree[v]` for every vertex `v`. Push all dependency-free sources (`inDegree[i] == 0`) into a FIFO queue. Each time we pop `u` and decrement `inDegree[v]--`, any neighbor `v` whose remaining prerequisites drop to `0` unlocks immediately!"],
        [ap_obj("a1", "Kahn's BFS Topological Sort (`O(V + E)`)", "optimal", True, "Count indegrees, push `indegree == 0` nodes to queue, pop & decrement neighbors pushing newly unlocked `0`-indegree nodes.",
                "Nodes enter output strictly after every prerequisite edge `p -> node` has been relaxed once.",
                ["Count `inDegree[it]++` across all `adj[i]`.", "Push all `i` with `inDegree[i] == 0`.", "Pop `node`, push `node` to `ans`, decrement `inDegree[it]` and enqueue when `0`."],
                c340, "4 5 0 2 3 1",
                make_trace("p340-d1", "DAG [5->0,2; 4->0,1; 2->3->1]", ["Step Queue", "Popped", "Updated Indegrees -> 0"], [
                    ["[4, 5]", 4, "inDeg[0]=1, inDeg[1]=1 (neither 0)"],
                    ["[5]", 5, "inDeg[0]=0 -> q! inDeg[2]=0 -> q!"],
                    ["[0, 2]", "0 -> 2", "inDeg[3]=0 -> q!"],
                    ["[3] -> [1]", "3 -> 1", "Order: [4, 5, 0, 2, 3, 1]"],
                ]), "O(V + E)", "O(V)", "Iterative BFS; touches every node & edge once.", "Becomes Cycle Detection (#341) trivially by checking `ans.size() != V`!", stl=["queue"], vis="graph")],
        "3 steps: `indegree[v]++` -> enqueue `0`s -> BFS peel (`if (--indegree[it] == 0) q.push(it)`)!",
        "BFS Topological Sort / dependency scheduling via Kahn's Algorithm.",
        ["Note PDF Complexity Space listed `O(V)` while `adj` itself occupies `O(V + E)`; auxiliary BFS structures take `O(V)`."],
        ["All vertices already have `indegree > 0` (cycle) -> queue starts empty, returns `{}`"],
        "Mention how Kahn's BFS naturally computes longest path in a DAG or layer-by-layer parallel semester count too!",
        "Kahn's BFS peels `inDegree==0` nodes iteratively unlocking neighbors in `O(V + E)`.",
        ["Replaced PDF's non-ISO VLA `vector<int> adj[V]` with `std::vector<vector<int>>` and fixed trailing space."], [339, 341, 342]
    )

    # #341 Detect a Cycle in a Directed Graph (BFS Kahn's)
    c341 = INC + """bool isCyclicBFS(int V, const vector<vector<int>>& adj) {
    vector<int> indegree(V, 0);
    for (int i = 0; i < V; i++) {
        for (int it : adj[i]) indegree[it]++;
    }
    queue<int> q;
    for (int i = 0; i < V; i++) {
        if (indegree[i] == 0) q.push(i);
    }
    int count = 0;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        count++;
        for (int it : adj[node]) {
            if (--indegree[it] == 0) q.push(it);
        }
    }
    return count != V;
}

int main() {
    vector<vector<int>> cyc = {{1}, {2, 5}, {3}, {4}, {1}, {}};
    vector<vector<int>> dag = {{1, 2}, {2}, {}, {0, 2}};
    cout << boolalpha << isCyclicBFS(6, cyc) << " " << isCyclicBFS(4, dag) << "\\n";
    return 0;
}"""
    std_problem(
        341, "Cycle Detection & Coloring", ["Kahn's Incomplete-Peel Cycle Detection"],
        "Detect whether a **directed graph** contains a cycle using **BFS (Kahn's Algorithm)**.",
        "Vertex count `V` and directed `adj`.", "`true` if cycle exists, `false` otherwise.",
        ["A directed graph is acyclic (DAG) IF AND ONLY IF Kahn's BFS processes all `V` vertices (`count == V`)", "So `count != V` proves a cycle!"],
        "`adj = [[1],[2,5],[3],[4],[1],[]]` (cycle `1->2->3->4->1`) -> `true`; `[[1,2],[2],[],[0,2]]` -> `false`.",
        ["No vertex sitting inside or downstream of a directed cycle can EVER drop to `indegree == 0` during Kahn's peeling! So simply counting popped nodes avoids recursion completely: `return count != V;`."],
        [ap_obj("a1", "Kahn's BFS `count != V` Check (`O(V + E)`)", "optimal", True, "Run Kahn's topological peel counting emitted nodes `count`; return `count != V`.",
                "Every cycle keeps at least one in-edge locked forever, starving those nodes from reaching `indegree == 0`.",
                ["Compute `indegree[0..V-1]`.", "Push all `indegree == 0` into queue and count popped nodes (`count++`).", "Return `count != V`."],
                c341, "true false",
                make_trace("p341-d1", "V=6, 0->1->2->3->4->1", ["Processed", "Stuck in Cycle", "count vs V"], [
                    ["0, then 5? Wait: 0->1 blocked by 4->1!", "1,2,3,4,5 (count=1 after 0)", "1 != 6 -> CYCLE (true)!"],
                ]), "O(V + E)", "O(V)", "Queue & indegree array take `O(V)` auxiliary space without recursion stack.", "Best iterative alternative to DFS `vis + pathVis` (#338) when graph depth could overflow stack.", stl=["queue"], vis="graph")],
        "Run Kahn's BFS counting processed nodes `count`: `return count != V;` (`true` = cycle exists!)",
        "Detect cycle in a directed graph using BFS / Kahn's.",
        ["Checking `queue.empty()` for cycle without comparing `count != V` — every BFS ends with an empty queue whether cyclic or acyclic!"],
        ["Isolated cycle `0->1->0` (`indegree=[1,1]` -> queue never receives any vertex, `count=0 != 2 -> true`)"],
        "Keep both directed cycle tools ready: **DFS (`pathVis`)** when you need the actual cycle nodes, and **Kahn BFS (`count != V`)** when iterative / course-ordering!",
        "Kahn's BFS counting popped vertices: `count != V` immediately proves a directed cycle in `O(V + E)`.",
        ["Added both cyclic & acyclic verification cases cleanly."], [338, 340, 342]
    )

    # #342 Course Schedule I and II
    c342_1 = INC + """bool canFinish(int numCourses, const vector<vector<int>>& prerequisites) {
    vector<vector<int>> adj(numCourses);
    vector<int> inDegree(numCourses, 0);
    for (const auto& p : prerequisites) {
        int a = p[0], b = p[1];
        adj[b].push_back(a); // b must precede a
        inDegree[a]++;
    }
    queue<int> q;
    for (int i = 0; i < numCourses; i++) {
        if (inDegree[i] == 0) q.push(i);
    }
    int cnt = 0;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        cnt++;
        for (int nei : adj[node]) {
            if (--inDegree[nei] == 0) q.push(nei);
        }
    }
    return cnt == numCourses;
}

int main() {
    cout << boolalpha << canFinish(4, {{1,0},{2,1},{3,2}}) << "\\n";
    cout << boolalpha << canFinish(2, {{1,0},{0,1}}) << "\\n";
    return 0;
}"""
    c342_2 = INC + """vector<int> findOrder(int numCourses, const vector<vector<int>>& prerequisites) {
    vector<vector<int>> adj(numCourses);
    vector<int> inDegree(numCourses, 0);
    for (const auto& p : prerequisites) {
        int a = p[0], b = p[1];
        adj[b].push_back(a);
        inDegree[a]++;
    }
    queue<int> q;
    for (int i = 0; i < numCourses; i++) {
        if (inDegree[i] == 0) q.push(i);
    }
    vector<int> order;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        order.push_back(node);
        for (int nei : adj[node]) {
            if (--inDegree[nei] == 0) q.push(nei);
        }
    }
    if ((int)order.size() == numCourses) return order;
    return {};
}

int main() {
    auto ord1 = findOrder(4, {{1,0},{2,0},{3,1},{3,2}});
    for (size_t i = 0; i < ord1.size(); i++) cout << (i ? " " : "") << ord1[i];
    cout << "\\n";
    auto ord2 = findOrder(2, {{1,0},{0,1}});
    cout << "cyc_size=" << ord2.size() << "\\n";
    return 0;
}"""
    std_problem(
        342, "Topological Sort & DAG Ordering", ["Kahn's Feasibility Check (`canFinish`)", "Kahn's Schedule Order (`findOrder`)"],
        "Given `numCourses` (`0..N-1`) and prerequisite pairs `[a, b]` meaning **complete `b` before `a`**, implement both **Course Schedule I** (check if all courses can be finished) and **Course Schedule II** (return a valid completion ordering or `{}` if cyclic).",
        "`numCourses` and `prerequisites` pairs `[a, b]`.", "Boolean feasibility (I) and valid topological order vector (II).",
        ["Check edge direction carefully! `[a, b]` means `b -> a` (`adj[b].push_back(a)`, `inDegree[a]++`)", "Return `{}` in Course Schedule II when `(int)order.size() != numCourses` (cycle detected!)"],
        "I: `{{1,0},{2,1},{3,2}} -> true`; `{{1,0},{0,1}} -> false`. II: `{{1,0},{2,0},{3,1},{3,2}} -> 0 1 2 3`.",
        ["Model each prerequisite `[a, b]` as a directed dependency edge `b -> a`. Finishing every course reduces directly to testing whether the graph is a DAG via Kahn's BFS (`cnt == numCourses`), while collecting popped nodes yields Course Schedule II!"],
        [
            ap_obj("a1", "Course Schedule I: Kahn Feasibility (`cnt == N`)", "optimal", True, "Build `b -> a` edges and run Kahn's BFS; return `cnt == numCourses`.",
                   "All courses complete iff zero circular prerequisite cycles exist.",
                   ["Build `adj[b].push_back(a)` and `inDegree[a]++`.", "BFS from `inDegree == 0` counting popped nodes.", "Return `cnt == numCourses`."],
                   c342_1, "true\nfalse", make_trace("p342-a1-d1", "N=4, {{1,0},{2,1},{3,2}}", ["Chain", "cnt == N?"], [["0 -> 1 -> 2 -> 3", "4 == 4 -> true"]]),
                   "O(V + E)", "O(V + E)", "Builds dependency graph and peels once.", "Edge direction reversal (`a -> b` instead of `b -> a`) reverses Course Schedule II output (`3 2 1 0` instead of `0 1 2 3`).", stl=["queue"], vis="graph"),
            ap_obj("a2", "Course Schedule II: Return Order or `{}` (`findOrder`)", "optimal", True, "Collect popped Kahn vertices into `order`; return `order` iff `(int)order.size() == numCourses`, else `{}`.",
                   "Every dependency `b` enters `order` strictly before dependent course `a`.",
                   ["Peel `inDegree == 0` nodes appending to `order`.", "Return `(int)order.size() == numCourses ? order : {}`."],
                   c342_2, "0 1 2 3\ncyc_size=0", make_trace("p342-a2-d1", "{{1,0},{2,0},{3,1},{3,2}}", ["Queue", "order", "Unlocked"], [
                       ["[0]", "[0]", "1, 2 (from 0)"], ["[1, 2]", "[0, 1, 2]", "3 (inDegree 2->1->0!)"], ["[3]", "[0, 1, 2, 3]", "size == 4 -> return!"],
                   ]), "O(V + E)", "O(V + E)", "Linear in tasks and prerequisites.", "NOTE: PDF Example 1 printed order `3 2 1 0` for `0->1->2->3`, which was reversed (valid order is `0 1 2 3`!).", stl=["queue"], vis="graph"),
        ],
        "Prerequisite `[a, b]` adds directed edge `b -> a` (`adj[b].push_back(a)`): Course I checks `cnt == N`; Course II returns `order` or `{}`!",
        "Task scheduling / course prerequisites / dependency ordering.",
        ["PDF Example 1 typo (p. 1464): listed `3 2 1 0` as valid order for `{{1,0},{2,1},{3,2}}` (`0` before `1` before `2` before `3`), which is backwards — valid order is `0 1 2 3`!", "Building `a -> b` instead of `b -> a` produces valid tasks only for feasibility (I) while outputting reversed schedule in (II)!"],
        ["Empty `prerequisites = {}` -> any order `0..N-1` valid -> `true`", "Self-dependency `[0, 0]` -> `inDegree[0]=1 -> false / {}`"],
        "Point out immediately that `[a, b]` in LeetCode means `b` precedes `a` whereas some GFG variants state `[u, v]` means `u` before `v` — clarify direction first!",
        "Directed `b -> a` Kahn's BFS: `cnt == N` checks feasibility (I) and collects `order` (II) in `O(V + E)`.",
        ["Documented PDF Example 1's reversed schedule typo (`3 2 1 0` instead of `0 1 2 3`) cleanly and added cyclic test in Approach 2."], [339, 341]
    )

    # #343 Find Eventual Safe States (BFS Reverse Topological Sort)
    c343 = INC + """vector<int> eventualSafeNodes(int V, const vector<vector<int>>& adj) {
    vector<vector<int>> adjRev(V);
    vector<int> indegree(V, 0);
    for (int i = 0; i < V; i++) {
        for (int it : adj[i]) {
            adjRev[it].push_back(i);
            indegree[i]++; // outdegree in original == indegree in reversed!
        }
    }
    queue<int> q;
    for (int i = 0; i < V; i++) {
        if (indegree[i] == 0) q.push(i);
    }
    vector<int> safeNodes;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        safeNodes.push_back(node);
        for (int it : adjRev[node]) {
            if (--indegree[it] == 0) q.push(it);
        }
    }
    sort(safeNodes.begin(), safeNodes.end());
    return safeNodes;
}

int main() {
    vector<vector<int>> adj = {
        {1}, {2}, {3, 4}, {4, 5}, {6}, {6}, {7}, {}, {1, 9}, {10}, {8}, {9}
    };
    auto ans = eventualSafeNodes(12, adj);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        343, "Topological Sort & DAG Ordering", ["Reversed-Graph Kahn Safe-Node Peeling"],
        "In a directed graph (`0..V-1`), a vertex is **eventually safe** if every path starting at it reaches a terminal node (outdegree `0`) in finite steps (never entering or getting trapped in a cycle). Return all safe nodes sorted ascending.",
        "Vertex count `V` and directed `adj`.", "Sorted ascending list of safe nodes.",
        ["Reverse all edges `u -> v` into `v -> u`! Now original **outdegree = 0 terminal nodes** become **indegree = 0 sources** for Kahn's BFS!"],
        "12-node Striver graph (cycle `8->9->10->8` and `11->9`) -> safe nodes `0 1 2 3 4 5 6 7`.",
        ["A node is safe iff ALL nodes it can reach are safe — i.e., NO outgoing edge leads into a cycle! Reversing every edge (`v -> u`) turns terminal sinks (`outdegree == 0`) into sources (`indegree == 0`) for Kahn's BFS: only nodes completely free of cycle dependencies ever peel down to `indegree == 0`!"],
        [ap_obj("a1", "Edge-Reversed Kahn's BFS + Sort (`O(V + E + V log V)`)", "optimal", True, "Reverse every edge `u -> v` to `v -> u`, run Kahn's BFS from original outdegree-0 terminals, and sort safe nodes ascending.",
                "In reversed edges, only nodes with zero paths leading to any cycle can drain all dependencies cleanly.",
                ["Build `adjRev[v].push_back(u)` while counting `indegree[u]++` (original outdegree).", "Push all `indegree == 0` nodes and run Kahn's BFS on `adjRev`.", "Sort `safeNodes` ascending (or skip sort using a `vector<bool> isSafe(V)` scan in `O(V + E)`!)."],
                c343, "0 1 2 3 4 5 6 7",
                make_trace("p343-d1", "12-node directed graph", ["Reversed BFS Wave", "Unlocked Safe Nodes", "Cycles Stuck"], [
                    ["Terminal indeg=0: [7]", "7 -> 6 -> 4,5 -> 2,3 -> 1 -> 0", "{8,9,10} cycle & {11->9} never hit 0!"],
                ]), "O(V + E + V log V)", "O(V + E)", "Reversed graph + BFS (`O(V + E)`) + output sort (`O(V log V)`, or `O(V + E)` total using boolean mask `safe[node] = 1`!).", "Alternative 3-color DFS (#338 `pathVis`) solves it WITHOUT building `adjRev` (`O(V)` space without reverse list!) and doesn't need sorting.", stl=["queue", "sort"], vis="graph")],
        "Reverse edges (`adjRev[v].push_back(u)`) -> terminals become `indegree == 0` sources -> Kahn's BFS collects ALL safe nodes -> sort ascending!",
        "Find all eventual safe states in a directed graph.",
        ["Sorting at `O(V log V)` when marking `safe[node] = 1` and scanning `0..V-1` gives true linear `O(V + E)`.", "Running Kahn on forward edges (`outdegree` vs `indegree` mixed up) — sinks aren't sources until edges are reversed!"],
        ["All vertices in a cycle -> returns `{}` cleanly", "Original graph is already a DAG -> returns `0..V-1`"],
        "Mention the `safe[node] = true` linear scan trick to shave `O(V log V)` down to `O(V + E)`, AND mention DFS `pathVis` doesn't even need `adjRev`!",
        "Reverse edges `v->u` turning terminals into `indegree=0` sources -> Kahn BFS -> sort ascending.",
        ["Replaced PDF's non-ISO VLA `vector<int> adjRev[V]` with `std::vector<vector<int>>` and fixed trailing space."], [338, 340]
    )

    # #344 Alien Dictionary
    c344 = INC + """string findOrder(const vector<string>& dict, int K) {
    int N = (int)dict.size();
    vector<vector<int>> adj(K);
    for (int i = 0; i < N - 1; i++) {
        const string& s1 = dict[i];
        const string& s2 = dict[i + 1];
        int len = (int)min(s1.size(), s2.size());
        bool foundDiff = false;
        for (int j = 0; j < len; j++) {
            if (s1[j] != s2[j]) {
                adj[s1[j] - 'a'].push_back(s2[j] - 'a');
                foundDiff = true;
                break;
            }
        }
        // Prefix impossibility: longer string cannot precede its own strict prefix ("abc" before "ab")!
        if (!foundDiff && s1.size() > s2.size()) return "";
    }
    vector<int> indegree(K, 0);
    for (int u = 0; u < K; u++) {
        for (int v : adj[u]) indegree[v]++;
    }
    queue<int> q;
    for (int i = 0; i < K; i++) {
        if (indegree[i] == 0) q.push(i);
    }
    string ans;
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        ans += char(node + 'a');
        for (int nbr : adj[node]) {
            if (--indegree[nbr] == 0) q.push(nbr);
        }
    }
    return (int)ans.size() == K ? ans : "";
}

int main() {
    cout << findOrder({"baa","abcd","abca","cab","cad"}, 4) << "\\n";
    cout << findOrder({"caa","aaa","aab"}, 3) << "\\n";
    cout << (findOrder({"abc","ab"}, 3).empty() ? "INVALID" : "OK") << "\\n";
    return 0;
}"""
    std_problem(
        344, "Topological Sort & DAG Ordering", ["Adjacent-Word Pairwise Constraint DAG + Kahn"],
        "Given `N` words sorted in an unknown alien language using the first `K` lowercase letters (`'a' .. 'a'+K-1`), deduce any valid character order (or `\"\"` if invalid due to a prefix contradiction or cycle).",
        "Sorted word array `dict` and alphabet size `K`.", "Valid `K`-letter ordering string (or `\"\"` if contradictory).",
        ["Only compare consecutive pairs `(dict[i], dict[i+1])`, adding edge `s1[j] -> s2[j]` at the **first mismatching character** and immediately `break`ing", "Guard BOTH invalid-order cases (missing in PDF!): (1) cycle (`ans.size() < K`), and (2) invalid prefix (`s1.size() > s2.size()` with all prefix chars matching, e.g. `[\"abc\", \"ab\"]`)!"],
        "`{\"baa\",\"abcd\",\"abca\",\"cab\",\"cad\"}, K=4 -> \"bdac\"`; `{\"caa\",\"aaa\",\"aab\"}, K=3 -> \"cab\"`; `{\"abc\",\"ab\"} -> \"\"`.",
        ["Just like English dictionary alphabetical sorting, the very first column `j` where `dict[i][j] != dict[i+1][j]` dictates `dict[i][j] < dict[i+1][j]`, i.e., directed edge `s1[j] -> s2[j]`. Running Kahn's Topological Sort over the `K` letters outputs a valid alien alphabet!"],
        [ap_obj("a1", "Mismatch-Edge DAG + Prefix/Cycle Guarded Kahn (`O(N * L + K + E)`)", "optimal", True, "Compare adjacent words to add `s1[j] -> s2[j]` on first mismatch (rejecting longer prefix predecessors), then run Kahn's BFS over `K` letters.",
                "Because the dictionary is sorted, transitive ordering across adjacent pairs captures every precedence rule.",
                ["For each `dict[i]` vs `dict[i+1]`: find first `j` with `s1[j] != s2[j]`, add `s1[j]-'a' -> s2[j]-'a'` and break; if none & `s1.size() > s2.size()` return `\"\"`.", "Run Kahn's BFS on `K` nodes.", "Return `(int)ans.size() == K ? ans : \"\"`."],
                c344, "bdac\ncab\nINVALID",
                make_trace("p344-d1", "{\"baa\",\"abcd\",\"abca\",\"cab\",\"cad\"}", ["Word Pair", "First Mismatch", "Edge Added"], [
                    ["baa vs abcd", "b vs a", "b -> a"], ["abcd vs abca", "d vs a", "d -> a"],
                    ["abca vs cab", "a vs c", "a -> c"], ["cab vs cad", "b vs d", "b -> d => topo: b d a c"],
                ]), "O(N * L + K + E)", "O(K + E)", "Scans min lengths across `N-1` adjacent pairs (`<= total chars`) plus Kahn's BFS on `K` letters.", "When arbitrary non-contiguous letters appear (LeetCode 269 Alien Dictionary), initialize only characters actually present in `dict` (`unordered_map<char, vector<char>>`).", stl=["queue", "string"], vis="graph")],
        "Compare `dict[i]` & `dict[i+1]`: first mismatch gives edge `s1[j] -> s2[j]` + `break`; ALWAYS guard prefix (`\"abc\" < \"ab\"`) and cycle (`ans.size() < K`)!",
        "Deduce character ordering from a sorted alien dictionary.",
        ["PDF omitted BOTH LeetCode-required impossibility checks: `s1.size() > s2.size()` when `!foundDiff` (`\"abc\", \"ab\"`) AND cycle check `ans.size() < K` (`\"a\",\"b\",\"a\"`)!"],
        ["`{\"abc\", \"ab\"}` -> invalid dictionary (`\"\"`)", "Cycle in deduced edges -> `ans.size() < K -> \"\"`"],
        "Bring up BOTH failure conditions (`\"abc\"` before `\"ab\"`, and cyclic contradictions) proactively in interviews — guarantees top marks on LC 269!",
        "Adjacent word first-mismatch creates `s1[j]->s2[j]` DAG; guard prefix & cycle, then Kahn's BFS -> alien order.",
        ["Added missing prefix-contradiction (`\"abc\", \"ab\"`) and cycle (`ans.size() < K`) validation missing from PDF, and replaced VLA `vector<int> adj[K]`."], [340, 342]
    )

    # #345 Shortest Path in Undirected Graph with Unit Distance
    c345 = INC + """vector<int> shortestPathUnitUndirected(int N, const vector<vector<int>>& edges, int src) {
    vector<vector<int>> adj(N);
    for (const auto& e : edges) {
        adj[e[0]].push_back(e[1]);
        adj[e[1]].push_back(e[0]);
    }
    const int INF = 1e9;
    vector<int> dist(N, INF);
    dist[src] = 0;
    queue<int> q;
    q.push(src);
    while (!q.empty()) {
        int node = q.front();
        q.pop();
        for (int it : adj[node]) {
            if (dist[node] + 1 < dist[it]) {
                dist[it] = dist[node] + 1;
                q.push(it);
            }
        }
    }
    for (int i = 0; i < N; i++) {
        if (dist[i] == INF) dist[i] = -1;
    }
    return dist;
}

int main() {
    auto ans = shortestPathUnitUndirected(9, {{0,1},{0,3},{3,4},{4,5},{5,6},{1,2},{2,6},{6,7},{7,8},{6,8}}, 0);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        345, "Shortest Path Algorithms", ["Unweighted Unit-Edge Queue BFS"],
        "Given an unweighted (unit-weight = 1) undirected graph with `N` vertices (`0..N-1`), edge list `edges`, and source `src`, find the shortest distance from `src` to every node (`-1` if unreachable).",
        "`N`, edge list `edges`, and source `src`.", "Vector of `N` shortest distances (`-1` if unreachable).",
        ["All edges cost `1`, so a plain FIFO `queue<int>` keeps distances monotonically sorted — NO `priority_queue` (`O(E log V)`) needed!"],
        "`N=9, edges=[[0,1],[0,3],[3,4],[4,5],[5,6],[1,2],[2,6],[6,7],[7,8],[6,8]], src=0` -> `0 1 2 1 2 3 3 4 4`.",
        ["Because every edge has unit weight `1`, a plain queue automatically visits vertices in strictly non-decreasing distance from `src`. The moment `dist[node] + 1 < dist[it]` triggers (actually the first time `it` is ever reached!), its shortest path is final in `O(N + M)`!"],
        [ap_obj("a1", "Plain FIFO Queue BFS (`O(N + M)`)", "optimal", True, "Initialize `dist(N, INF)` with `dist[src] = 0`; push `src` to FIFO queue, relax `dist[node] + 1 < dist[it]`, and convert remaining `INF` to `-1`.",
                "Monotonic wave expansion guarantees optimal distances without priority-queue `log V` overhead.",
                ["Build undirected `adj(N)`.", "Set `dist[src] = 0` and push `src`.", "Pop `node`: relax neighbors with `dist[node] + 1 < dist[it]` and push.", "Replace untouched `INF` entries with `-1`."],
                c345, "0 1 2 1 2 3 3 4 4",
                make_trace("p345-d1", "src=0 on 9-node graph", ["Queue Wave Dist", "Nodes Reached"], [
                    [0, "0"], [1, "1, 3"], [2, "2, 4"], [3, "5, 6 (via 0->1->2->6!)"], [4, "7, 8 -> [0,1,2,1,2,3,3,4,4]"],
                ]), "O(N + M)", "O(N + M)", "Each vertex relaxed and queued once; beats Dijkstra's `O(E log V)` cleanly.", "Only valid when all edge weights equal 1 (use 0-1 deque BFS for `{0, 1}` weights and Dijkstra for arbitrary `>= 0` weights!).", stl=["queue"], vis="graph")],
        "Unit edges = plain FIFO `queue` BFS (`O(V + E)`), NO heap needed! Convert untouched `1e9` to `-1` at the end.",
        "Shortest distance from source in unweighted/unit-weight graph.",
        ["Using Dijkstra `priority_queue` (`O((V+E) log V)`) when unit weights allow simple `O(V + E)` BFS!", "Using VLA `vector<int> adj[N]` instead of `vector<vector<int>> adj(N)`."],
        ["Disconnected vertices cleanly become `-1`", "Parallel edges or cycles handled cleanly by strict `< dist[it]`"],
        "Map the shortest-path ladder quickly: **Unit -> Queue (`O(V+E)`)**, **0/1 -> Deque (`O(V+E)`)**, **DAG -> Topo (`O(V+E)`)**, **Non-neg -> Dijkstra**, **Neg -> Bellman-Ford**!",
        "FIFO BFS relaxing `dist[u] + 1 < dist[v]` finds all unit-edge shortest paths in `O(V + E)`.",
        ["Replaced PDF's non-ISO VLA `vector<int> adj[N]` and removed trailing print space."], [346, 348]
    )

    # #346 Shortest Path in DAG using Topological Sort
    c346 = INC + """void topoSort(int node, const vector<vector<pair<int, int>>>& adj, vector<int>& vis, stack<int>& st) {
    vis[node] = 1;
    for (auto [v, wt] : adj[node]) {
        if (!vis[v]) topoSort(v, adj, vis, st);
    }
    st.push(node);
}

vector<int> shortestPathDAG(int N, const vector<vector<int>>& edges, int src = 0) {
    vector<vector<pair<int, int>>> adj(N);
    for (const auto& e : edges) adj[e[0]].push_back({e[1], e[2]});
    vector<int> vis(N, 0);
    stack<int> st;
    for (int i = 0; i < N; i++) {
        if (!vis[i]) topoSort(i, adj, vis, st);
    }
    const int INF = 1e9;
    vector<int> dist(N, INF);
    dist[src] = 0;
    while (!st.empty()) {
        int node = st.top();
        st.pop();
        if (dist[node] != INF) {
            for (auto [v, wt] : adj[node]) {
                if (dist[node] + wt < dist[v]) dist[v] = dist[node] + wt;
            }
        }
    }
    for (int i = 0; i < N; i++) {
        if (dist[i] == INF) dist[i] = -1;
    }
    return dist;
}

int main() {
    auto a1 = shortestPathDAG(6, {{0,1,2},{0,4,1},{4,5,4},{4,2,2},{1,2,3},{2,3,6},{5,3,1}});
    for (size_t i = 0; i < a1.size(); i++) cout << (i ? " " : "") << a1[i];
    cout << "\\n";
    auto a2 = shortestPathDAG(7, {{0,4,2},{0,5,3},{5,4,1},{4,6,3},{4,2,1},{6,1,2},{2,3,3},{1,3,1}});
    for (size_t i = 0; i < a2.size(); i++) cout << (i ? " " : "") << a2[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        346, "Shortest Path Algorithms", ["Topological-Order One-Pass DAG Relaxation"],
        "Given a weighted **Directed Acyclic Graph (DAG)** with `N` vertices (`0..N-1`) and `M` directed weighted edges `(u, v, w)`, find shortest distances from source `0` to all vertices (`-1` if unreachable). Works even with **negative** edge weights!",
        "`N`, weighted edge list `edges`, and source `src`.", "Shortest distances vector (`-1` if unreachable).",
        ["In a DAG, Topological Order processes every incoming predecessor `u` BEFORE `v` — so relaxing edges in topo order takes **strictly linear `O(N + M)` time** (faster than Dijkstra!) AND handles **negative weights** cleanly!", "Guard `if (dist[node] != INF)` before relaxing so unreachable nodes ahead of `src` in topo order don't overflow/poison `dist[v]`!"],
        "N=6 -> `0 2 3 6 1 5`; N=7 -> `0 7 3 6 2 3 5`.",
        ["Because a DAG has no cycles, ordering vertices topologically lets each node receive its FINAL shortest distance BEFORE relaxing its outgoing edges — no priority queue needed (`O(N + M)` instead of `O((N+M) log N)`), and negative edge weights work naturally because no negative cycle exists!"],
        [ap_obj("a1", "Topological Sort + Single-Pass Relaxation (`O(N + M)`)", "optimal", True, "Compute DFS topological stack, set `dist[src] = 0`, pop nodes in topo order relaxing `dist[u] + wt < dist[v]` when reachable.",
                "Every predecessor `u` of `v` precedes `v` in topological order, so single-pass relaxation settles optimal shortest paths.",
                ["Build weighted directed `adj(N)`.", "Run DFS topo sort pushing onto stack `st`.", "Set `dist(N, INF)`, `dist[src] = 0`.", "Pop `node`: if `dist[node] != INF`, relax all `(v, wt)` edges; replace `INF` with `-1`."],
                c346, "0 2 3 6 1 5\n0 7 3 6 2 3 5",
                make_trace("p346-d1", "N=6, src=0", ["Popped Topo Node", "dist[node]", "Relaxed Edges"], [
                    [0, 0, "1->2, 4->1"], [4, 1, "5->5, 2->3"], ["1 -> 2 -> 5 -> 3", "2, 3, 5, 6", "3->6 (via 5->3)! => [0,2,3,6,1,5]"],
                ]), "O(N + M)", "O(N + M)", "Linear topological sort + single pass edge relaxation (no heap needed!).", "Even faster than Dijkstra on weighted DAGs AND tolerates negative edge weights (`-w`) since cycles don't exist.", stl=["stack"], vis="graph")],
        "DAG shortest path = Topo Sort + relax once in topo order (`O(V+E)`, no PQ!) — just remember `if (dist[u] != INF)` before relaxing!",
        "Single-source shortest path in weighted DAG (or negative edges in acyclic graph).",
        ["Forgetting `if (dist[node] != INF)` — unreachable nodes appearing BEFORE `src` in topo order would relax `INF + (-w)` < `INF` on negative edges!", "Running Dijkstra on DAG with negative weights (breaks!) instead of Topo-Sort + Relax."],
        ["Nodes ahead of `src` in topo order remain `INF -> -1`", "Negative weights allowed cleanly in DAGs"],
        "Always point out WHY Topo Sort beats Dijkstra here: BOTH faster (`O(V+E)` vs `O(E log V)`) AND supports negative edges in DAGs!",
        "Topo-sort DAG + single-pass relax reachable nodes in `O(V + E)` (works with negative weights too!).",
        ["Replaced PDF's non-ISO VLA `vector<pair<int,int>> adj[N]` and verified both PDF examples cleanly."], [339, 345, 348]
    )

    # #347 Dijkstra's Algorithm (Using Set)
    c347 = INC + """vector<int> dijkstraSet(int V, const vector<vector<pair<int, int>>>& adj, int S) {
    set<pair<int, int>> st; // {dist, node}
    const int INF = 1e9;
    vector<int> dist(V, INF);
    dist[S] = 0;
    st.insert({0, S});
    while (!st.empty()) {
        auto [currDist, node] = *st.begin();
        st.erase(st.begin());
        for (auto [adjNode, wt] : adj[node]) {
            if (currDist + wt < dist[adjNode]) {
                if (dist[adjNode] != INF) st.erase({dist[adjNode], adjNode});
                dist[adjNode] = currDist + wt;
                st.insert({dist[adjNode], adjNode});
            }
        }
    }
    return dist;
}

int main() {
    vector<vector<pair<int, int>>> adj = {
        {{1, 1}, {2, 6}},
        {{2, 3}, {0, 1}},
        {{1, 3}, {0, 6}}
    };
    auto ans = dijkstraSet(3, adj, 2);
    for (size_t i = 0; i < ans.size(); i++) cout << (i ? " " : "") << ans[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        347, "Shortest Path Algorithms", ["Dijkstra via Ordered `std::set` (Stale-Entry Erase)"],
        "Implement **Dijkstra's Algorithm** using `std::set<pair<int, int>>` (`{dist, node}`) on a weighted graph with non-negative weights, erasing outdated distance entries immediately upon relaxation.",
        "Vertex count `V`, weighted `adj` (`{nbr, wt}`), and source `S`.", "Shortest distance vector from `S`.",
        ["Fails if ANY edge weight is negative (use Bellman-Ford #355!)", "`std::set` supports `st.erase({oldDist, adjNode})` before re-inserting `{newDist, adjNode}` — avoiding duplicate heap copies"],
        "`V=3, S=2` with edges `(0-1:1), (1-2:3), (0-2:6)` -> `4 3 0` (`2 -> 1 -> 0` = `4`).",
        ["Greedily extracting the closest unsettled vertex from a min-ordered container (`*st.begin()`) locks its shortest distance permanently whenever all edges are non-negative. Using `std::set` lets us prune obsolete pairs immediately (`O(log V)` erase) instead of skipping stale entries later as in `priority_queue`."],
        [ap_obj("a1", "Dijkstra with `std::set` Active-Entry Pruning (`O(E log V)`)", "optimal", True, "Maintain sorted `set` of `{dist, node}`; pop `*st.begin()` and on relaxing `currDist + wt < dist[v]`, erase old `{dist[v], v}` before inserting `{newDist, v}`.",
                "Strict greedy invariant holds whenever edge weights >= 0, while erasing keeps container size `<= V`.",
                ["Init `dist(V, INF)`, `dist[S] = 0`, `st.insert({0, S})`.", "Extract `*st.begin()` and erase.", "Relax neighbors: if `currDist + wt < dist[v]`, erase old `{dist[v], v}` if `!= INF`, update & insert."],
                c347, "4 3 0",
                make_trace("p347-d1", "V=3, S=2", ["Pop *begin()", "Relaxations", "Set State"], [
                    ["(0, 2)", "1->3, 0->6", "{(3,1), (6,0)}"],
                    ["(3, 1)", "0 improved 6 -> 3+1=4 (erase (6,0)!)", "{(4,0)}"],
                    ["(4, 0)", "none", "dist = [4, 3, 0]"],
                ]), "O(E log V)", "O(V + E)", "Set operations take `O(log V)` each; size bounded by `V`.", "In practice `priority_queue` (#348) often beats balanced BST `std::set` on cache locality despite keeping stale copies.", stl=["set"], vis="graph")],
        "`std::set<{dist, node}>`: pop `*st.begin()`, erase stale `{dist[v], v}` if `!= INF`, insert `{curr + wt, v}` — non-negative weights ONLY!",
        "Dijkstra shortest paths using std::set (decrease-key simulation).",
        ["Running Dijkstra on negative edge weights -> falls into wrong greedy commit or infinite loop on negative cycles!", "Using VLA `vector<vector<int>> adj[V]`."],
        ["Graph with unreachable nodes (leave `-1` if required)", "0-weight edges allowed cleanly in Dijkstra"],
        "Compare `std::set` (can `erase` outdated entry at `log V` RB-tree pointer cost) vs `priority_queue` (#348: fast array heap + `if (curr > dist[u]) continue;` lazy delete) cleanly!",
        "Dijkstra via `set<{dist, node}>` erasing `{oldDist, v}` on improvement -> `O(E log V)` (non-negative weights only).",
        ["Replaced PDF's non-ISO VLA `vector<vector<int>> adj[V]` with `vector<vector<pair<int, int>>>` and removed trailing space."], [348, 355]
    )

    # #348 Dijkstra's Algorithm - Using Priority Queue
    c348 = INC + """vector<int> dijkstraPQ(int V, const vector<vector<pair<int, int>>>& adj, int src) {
    const int INF = 1e9;
    vector<int> dist(V, INF);
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    dist[src] = 0;
    pq.push({0, src});
    while (!pq.empty()) {
        auto [currDist, node] = pq.top();
        pq.pop();
        if (currDist > dist[node]) continue; // Skip outdated lazy duplicate
        for (auto [next, wt] : adj[node]) {
            if (dist[node] + wt < dist[next]) {
                dist[next] = dist[node] + wt;
                pq.push({dist[next], next});
            }
        }
    }
    return dist;
}

int main() {
    int V = 5;
    vector<vector<pair<int, int>>> adj(V);
    adj[0].push_back({1, 2}); adj[0].push_back({2, 4});
    adj[1].push_back({2, 1}); adj[1].push_back({3, 7});
    adj[2].push_back({4, 3}); adj[3].push_back({4, 2});
    auto dist = dijkstraPQ(V, adj, 0);
    for (size_t i = 0; i < dist.size(); i++) cout << (i ? " " : "") << dist[i];
    cout << "\\n";
    return 0;
}"""
    std_problem(
        348, "Shortest Path Algorithms", ["Dijkstra via Min-Heap `priority_queue` (Lazy Deletion)"],
        "Implement standard **Dijkstra's Algorithm** using a Min-Heap `priority_queue` (`greater<pair<int,int>>`) with lazy duplicate skipping (`if (currDist > dist[node]) continue;`).",
        "`V`, non-negative weighted `adj`, and `src`.", "Shortest distance vector from `src`.",
        ["ALWAYS include `if (currDist > dist[node]) continue;` right after `pq.pop()` — otherwise stale entries re-relax edges (`O(E^2)` slowdowns in dense graphs!)", "Never use plain FIFO `queue` for weighted graphs — Dijkstra needs Min-Heap!"],
        "5-node DAG/digraph from `0` -> `0 2 3 9 6`.",
        ["Since `priority_queue` doesn't support `erase` on arbitrary pairs, simply push `{newDist, next}` on every relaxation and lazily skip any popped pair whose `currDist > dist[node]` because a better path has already settled `node`!"],
        [ap_obj("a1", "Min-Heap `priority_queue` Dijkstra (`O((V + E) log V)`)", "optimal", True, "Pop `{currDist, node}` from Min-Heap; skip if `currDist > dist[node]`; relax neighbors pushing `{dist[next], next}`.",
                "Contiguous `vector`-backed binary heap outperforms `std::set` in practice with the same `O(E log V)` asymptotic bound.",
                ["Init `dist(V, 1e9)`, `dist[src] = 0`, `pq.push({0, src})`.", "Pop `{currDist, node}`; `if (currDist > dist[node]) continue;`.", "Relax `dist[node] + wt < dist[next]` and push `{dist[next], next}`."],
                c348, "0 2 3 9 6",
                make_trace("p348-d1", "5 vertices from 0", ["Popped (d, node)", "dist[] Update", "pq Push"], [
                    ["(0, 0)", "dist[1]=2, dist[2]=4", "(2,1), (4,2)"],
                    ["(2, 1)", "dist[2]=3!, dist[3]=9", "(3,2), (9,3)"],
                    ["(3, 2)", "dist[4]=6", "(6,4)"],
                    ["(4, 2)", "4 > dist[2](3) -> SKIP stale!", "-"],
                    ["(6, 4) -> (9, 3)", "final", "[0, 2, 3, 9, 6]"],
                ]), "O((V + E) log V)", "O(V + E)", "At most `O(E)` entries enter `pq`, each costing `O(log E) = O(log V)`.", "Use `long long` (`LLONG_MAX`) whenever summed edge weights could exceed `2e9`.", stl=["priority_queue"], vis="graph")],
        "Min-Heap `{dist, node}` + lazy skip `if (currDist > dist[node]) continue;` + `long long` if sums > 2e9!",
        "Weighted non-negative single-source shortest path.",
        ["Omitting `if (currDist > dist[node]) continue;` -> causes `O(V * E)` redundant relaxations on dense updates!", "Note PDF Example 2 (p. 1502) had edge weights swapped between table/text (`2--1` wt `1`, `1--3` vs `0`); PDF C++ code cleanly tests the 5-node digraph outputting `0 2 3 9 6`."],
        ["Disconnected vertex remains `INF` (`1e9` or `-1`)", "Large sums -> promote `dist` to `long long`"],
        "Interviewers almost always prefer asking WHY `priority_queue` is faster than plain `queue` AND why Dijkstra fails on negative weights!",
        "Min-Heap `{dist, node}` with `currDist > dist[node]` lazy skip gives `O((V+E) log V)` shortest paths.",
        ["Removed trailing space on output cleanly."], [347, 349, 350, 353]
    )

    # #349 Shortest Distance in a Binary Maze
    c349 = INC + """int shortestPathMaze(const vector<vector<int>>& grid, pair<int, int> source, pair<int, int> destination) {
    if (grid.empty() || grid[0].empty()) return -1;
    int n = (int)grid.size(), m = (int)grid[0].size();
    if (grid[source.first][source.second] == 0 || grid[destination.first][destination.second] == 0) return -1;
    if (source == destination) return 0;
    vector<vector<int>> dist(n, vector<int>(m, 1e9));
    queue<pair<int, pair<int, int>>> q;
    dist[source.first][source.second] = 0;
    q.push({0, source});
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    while (!q.empty()) {
        auto [dis, cell] = q.front();
        q.pop();
        auto [r, c] = cell;
        for (int i = 0; i < 4; i++) {
            int nr = r + dr[i], nc = c + dc[i];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m && grid[nr][nc] == 1 && dis + 1 < dist[nr][nc]) {
                dist[nr][nc] = dis + 1;
                if (nr == destination.first && nc == destination.second) return dis + 1;
                q.push({dis + 1, {nr, nc}});
            }
        }
    }
    return -1;
}

int main() {
    vector<vector<int>> grid = {
        {1,1,1,1},
        {1,1,0,1},
        {1,1,1,1},
        {1,1,0,0},
        {1,0,0,1}
    };
    cout << shortestPathMaze(grid, {0, 1}, {2, 2}) << "\\n";
    cout << shortestPathMaze(grid, {0, 1}, {4, 3}) << "\\n";
    return 0;
}"""
    std_problem(
        349, "Grid Shortest Path & Dijkstra Variants", ["Unit-Step Grid Queue BFS"],
        "Given an `n x m` binary matrix (`1` passable, `0` blocked), `source`, and `destination`, find the shortest 4-directional step count from `source` to `destination` (`-1` if impossible).",
        "Binary grid, `source`, `destination`.", "Minimum step count or `-1`.",
        ["Because every grid step costs `1`, plain FIFO `queue` suffices (`O(N * M)`) — skip `priority_queue` overhead!", "Check `source == destination -> 0` (if `grid[source] == 1`) before entering BFS"],
        "`source=(0,1), dest=(2,2) -> 3`; `dest=(4,3)` isolated -> `-1`.",
        ["Grid cells with unit transition cost form an unweighted graph (`#345`). Simply run 4-way FIFO BFS from `source` and return `dis + 1` the instant `destination` is generated!"],
        [ap_obj("a1", "Plain Queue 4-Way Maze BFS (`O(N * M)`)", "optimal", True, "Guard `source == destination`, run 4-directional FIFO BFS updating `dist` on valid `1` cells, and return `dis + 1` immediately on reaching `destination`.",
                "Every step adds `+1`, so queue entries strictly advance by distance, settling `destination` optimally on first hit.",
                ["Guard `grid[src] == 0` -> `-1` and `src == dst` -> `0`.", "Enqueue `{0, source}`.", "Check 4 neighbors: if `1` and `dis + 1 < dist`, update `dist`, return if destination, else push."],
                c349, "3\n-1",
                make_trace("p349-d1", "src=(0,1) -> dst=(2,2)", ["Steps", "Explored Cells", "Hit?"], [
                    [0, "(0,1)", "No"], [1, "(1,1), (0,0), (0,2)", "No"], [2, "(2,1), (1,0), (0,3)", "No"], [3, "(2,2) reached from (2,1)", "YES -> return 3!"],
                ]), "O(N * M)", "O(N * M)", "Every passable cell enters queue at most once (`<= N * M`).", "When diagonal steps are allowed (LeetCode 1091 Shortest Path in Binary Matrix — passing on `0`s!), expand 8 directions instead of 4.", stl=["queue"], vis="graph")],
        "Grid with equal step cost `1` = plain FIFO BFS (`O(NM)`), NO heap! Check `src==dst` & `grid[src]==1` up front!",
        "Shortest path between two cells in a 0/1 grid maze.",
        ["Forgetting `grid[src] == 0` guard when `src == dst` or forgetting `source == destination -> 0` before BFS!"],
        ["`source == destination` with passable cell -> `0`", "Unreachable island `1` -> `-1`"],
        "Always check GFG (`1` passable, 4 directions) vs LC 1091 (`0` passable, 8 directions) carefully!",
        "FIFO 4-way BFS over `1` cells returns `dis + 1` on hitting `destination` in `O(NM)`.",
        ["Added blocked `source`/`destination` guard (`grid == 0 -> -1`) and unreachable test case."], [345, 350]
    )

    # #350 Path With Minimum Effort
    c350 = INC + """int minimumEffortPath(const vector<vector<int>>& heights) {
    int n = (int)heights.size(), m = (int)heights[0].size();
    using State = pair<int, pair<int, int>>; // {maxDiffSoFar, {r, c}}
    priority_queue<State, vector<State>, greater<State>> pq;
    vector<vector<int>> dist(n, vector<int>(m, 1e9));
    dist[0][0] = 0;
    pq.push({0, {0, 0}});
    int dr[4] = {-1, 0, 1, 0}, dc[4] = {0, 1, 0, -1};
    while (!pq.empty()) {
        auto [diff, cell] = pq.top();
        pq.pop();
        auto [r, c] = cell;
        if (diff > dist[r][c]) continue;
        if (r == n - 1 && c == m - 1) return diff;
        for (int i = 0; i < 4; i++) {
            int nr = r + dr[i], nc = c + dc[i];
            if (nr >= 0 && nr < n && nc >= 0 && nc < m) {
                int newEffort = max(diff, abs(heights[r][c] - heights[nr][nc]));
                if (newEffort < dist[nr][nc]) {
                    dist[nr][nc] = newEffort;
                    pq.push({newEffort, {nr, nc}});
                }
            }
        }
    }
    return 0;
}

int main() {
    cout << minimumEffortPath({{1,2,2},{3,8,2},{5,3,5}}) << "\\n";
    return 0;
}"""
    std_problem(
        350, "Grid Shortest Path & Dijkstra Variants", ["Min-Max Bottleneck Path Dijkstra"],
        "Given an `n x m` height matrix, travel from `(0, 0)` to `(n-1, m-1)` (4-directionally) minimizing the **path effort**, defined as the **maximum absolute difference in heights** `|h[u] - h[v]|` along any single step on the path.",
        "`n x m` integer matrix `heights`.", "Minimum possible maximum-edge effort.",
        ["Dijkstra generalizes seamlessly to ANY monotonically non-decreasing path cost — replace sum `dist[u] + wt` with bottleneck `max(diff, abs(h[r][c] - h[nr][nc]))`!", "Can return `diff` immediately upon POPPING `(n-1, m-1)` (because Min-Heap pops lowest-effort paths first!), NOT upon pushing!"],
        "`[[1,2,2],[3,8,2],[5,3,5]]`: path `1 -> 3 -> 5 -> 3 -> 5` has max step diff `2` -> `2`.",
        ["Because taking `max(currentEffort, edgeDiff)` can never decrease along a path, Dijkstra's greedy extract-min property STILL holds! Popping `(n-1, m-1)` from the Min-Heap guarantees no other path can reach `(n-1, m-1)` with smaller maximum jump."],
        [ap_obj("a1", "Min-Max Bottleneck Dijkstra on Grid (`O(NM log(NM))`)", "optimal", True, "Min-Heap `{effort, {r, c}}` relaxes `newEffort = max(diff, |h[r][c] - h[nr][nc]|)`, returning immediately upon popping `(n-1, m-1)`.",
                "Path cost is non-decreasing (`max`), preserving Dijkstra optimality; popping from Min-Heap certifies minimum bottleneck.",
                ["Init `dist(n, m, INF)`, `dist[0][0] = 0`, push `{0, {0,0}}`.", "Pop `{diff, (r,c)}`; skip stale; return `diff` iff `(n-1, m-1)`.", "For 4 neighbors: compute `newEffort = max(diff, absDiff)`; update & push if `< dist[nr][nc]`."],
                c350, "2",
                make_trace("p350-d1", "[[1,2,2],[3,8,2],[5,3,5]]", ["Popped (effort, cell)", "Relaxed Neighbors", "Best Effort"], [
                    ["(0, (0,0))", "(0,1):1, (1,0):2", "pq: (1,(0,1)), (2,(1,0))"],
                    ["(1, (0,1)) -> (1, (0,2))", "(1,2):1, (1,1):6", "reaches (1,2) with 1!"],
                    ["(2, (2,2)) via (0,2)->(1,2)->(2,2) or 1-3-5-3-5", "max(|2-5|=3) vs 1-3-5-3-5=2", "POP (2, (2,2)) -> 2!"],
                ]), "O(N * M * log(N * M))", "O(N * M)", "Each grid cell updated at most once per lower effort.", "Binary Search on effort + BFS (`O(NM log(maxH))`) is an alternative that avoids priority queue completely!", stl=["priority_queue"], vis="graph")],
        "Swap `+ wt` in Dijkstra for `max(diff, abs(h1 - h2))`, and ALWAYS return ONLY when `(n-1, m-1)` is **popped** (never on push)!",
        "Minimize the maximum step weight (bottleneck path) in a grid.",
        ["Returning `newEffort` early on PUSH instead of POP — another unpopped path may later push a strictly smaller effort to `(n-1, m-1)`!", "Mixing up Dijkstra (`pq`) with plain BFS (`queue`), which fails whenever effort jumps non-uniformly!"],
        ["1x1 grid -> returns `0` immediately upon popping `(0, 0)`", "Equal-height cells -> effort `0`"],
        "Always mention Binary Search on Answer (`0..10^6`) + BFS (`O(NM log maxH)`) as a cool dual solution (`#367` Swim in Rising Water uses exact same bottleneck logic!).",
        "Bottleneck Dijkstra: Min-Heap minimizing `max(effort, |dh|)` returns on popping `(n-1, m-1)` in `O(NM log(NM))`.",
        ["Added `if (diff > dist[r][c]) continue;` guard against stale duplicate pops cleanly."], [348, 367]
    )

    # #351 Cheapest Flights Within K Stops
    c351 = INC + """int findCheapestPrice(int n, const vector<vector<int>>& flights, int src, int dst, int K) {
    vector<vector<pair<int, int>>> adj(n);
    for (const auto& f : flights) adj[f[0]].push_back({f[1], f[2]});
    queue<tuple<int, int, int>> q; // {stops, node, cost}
    q.push({0, src, 0});
    const int INF = 1e9;
    vector<int> dist(n, INF);
    dist[src] = 0;
    while (!q.empty()) {
        auto [stops, node, cost] = q.front();
        q.pop();
        if (stops > K) continue;
        for (auto [adjNode, edW] : adj[node]) {
            if (cost + edW < dist[adjNode]) {
                dist[adjNode] = cost + edW;
                q.push({stops + 1, adjNode, dist[adjNode]});
            }
        }
    }
    return dist[dst] == INF ? -1 : dist[dst];
}

int main() {
    cout << findCheapestPrice(4, {{0,1,100},{1,2,100},{2,0,100},{1,3,600},{2,3,200}}, 0, 3, 1) << "\\n";
    return 0;
}"""
    std_problem(
        351, "Shortest Path Algorithms", ["Stops-Ordered FIFO BFS (Not Cost-PQ!)"],
        "Given `n` cities and flights `[from, to, price]`, find the **cheapest price** from `src` to `dst` using **at most `K` intermediate stops** (`<= K + 1` edges), or `-1` if impossible.",
        "`n`, `flights`, `src`, `dst`, `K`.", "Minimum cost within `K` stops, or `-1`.",
        ["DO NOT sort the queue greedily by `cost` (plain Dijkstra)! Instead advance strictly by `stops` using a plain **FIFO `queue`** so a slightly pricier 1-stop route isn't prematurely overwritten by a cheaper route that runs out of stops before `dst`!"],
        "`n=4`, `src=0, dst=3, K=1`: `0->1->2 (200)` cannot reach `3` in `<=1` stop (`2` stops needed!), whereas `0->1->3 (700)` uses `1` stop -> `700`.",
        ["Standard cost-ordered Dijkstra fails when constrained by stop count `K`, because it only stores `dist[node]` (minimum cost regardless of stops): a cheaper multi-stop path reaching an intermediate city `u` could overwrite `dist[u]` and drop a slightly costlier path with FEWER stops left to reach `dst`!",
         "Ordering states monotonically by `stops` (`0, 1, ..., K`) using a plain **BFS queue** visits every level-by-level stop budget cleanly (`stops <= K`), making `dist[adjNode]` always safe across equal stop levels (Bellman-Ford over `K+1` rounds with `temp` copy works equivalently too!)."],
        [ap_obj("a1", "Stop-Level Ordered Queue BFS (`O((V + E) * K)`)", "optimal", True, "Enqueue `{0, src, 0}` sorted naturally by `stops` in a FIFO `queue`; stop expanding when `stops > K` and relax `cost + edW < dist[adjNode]`.",
                "Because `stops` increases by `+1` along every edge, FIFO BFS evaluates all 0-stop paths, then 1-stop paths, ..., up to `K+1` flights without pruning future valid stop budgets.",
                ["Build directed weighted `adj(n)`.", "Push `{0, src, 0}` into queue; set `dist(n, INF), dist[src] = 0`.", "Pop `{stops, node, cost}`: if `stops > K` skip; relax `cost + edW < dist[adjNode]` and push `{stops + 1, adjNode, cost + edW}`."],
                c351, "700",
                make_trace("p351-d1", "0->1(100), 1->3(600), 1->2(100), 2->3(200), K=1", ["stops", "Popped (node, cost)", "Updated dist & Next"], [
                    [0, "(0, 0)", "dist[1]=100 -> push(stops=1, 1, 100)"],
                    [1, "(1, 100)", "dist[2]=200 -> push(2,2,200); dist[3]=700 -> push(2,3,700)"],
                    [2, "(2,200) & (2,700)", "stops > K(1) -> STOP! dist[3] = 700"],
                ]), "O(K * E)", "O(V + K * E)", "Stops grow `0..K`, so at most `(K+1)` rounds relax edges (`PDF claimed O(E)`, which undercounts multi-stop updates).", "Wait: notice within the SAME `stops` round `cost` uses current queue snapshot; Bellman-Ford with `prevDist` array copy over `K+1` rounds is another rock-solid textbook way!", stl=["queue"], vis="graph")],
        "Sort queue by **STOPS** (`queue<{stops, node, cost}>`), NEVER by cost alone! Or run `K + 1` copied-array Bellman-Ford rounds!",
        "Shortest/cheapest path with at most K intermediate stops / edges.",
        ["Using plain Dijkstra ordered by `cost` without `(stops, node)` state dimension — breaks whenever cheaper long paths crowd out higher-cost short-stop paths!", "PDF listed Complexity as `O(E)` — actually a vertex's `dist` can improve multiple times at later stop counts via other routes, so runtime is `O(K * E)`."],
        ["K == 0 allows direct flight `src -> dst` only", "Note `dist` updates use `cost` carried inside queue tuple rather than `dist[node]`, preventing within-round leakage!"],
        "Mention **Bellman-Ford `K+1` iterations** (using `vector<int> nextDist = dist;`) as an equally crisp `O(K * E)` alternative — super easy to trace!",
        "FIFO queue ordered by `stops <= K` (or `K+1`-round Bellman-Ford) finds cheapest flight in `O(K * E)`.",
        ["Corrected PDF time complexity claim from `O(E)` to exact `O(K * E)` and used C++17 `tuple` cleanly."], [348, 355]
    )

    # #352 Network Delay Time
    c352 = INC + """int networkDelayTime(const vector<vector<int>>& times, int n, int k) {
    vector<vector<pair<int, int>>> adj(n + 1);
    for (const auto& t : times) adj[t[0]].push_back({t[1], t[2]});
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
    vector<int> dist(n + 1, INT_MAX);
    dist[k] = 0;
    pq.push({0, k});
    while (!pq.empty()) {
        auto [time, node] = pq.top();
        pq.pop();
        if (time > dist[node]) continue;
        for (auto [v, wt] : adj[node]) {
            if (time + wt < dist[v]) {
                dist[v] = time + wt;
                pq.push({dist[v], v});
            }
        }
    }
    int ans = *max_element(dist.begin() + 1, dist.end());
    return ans == INT_MAX ? -1 : ans;
}

int main() {
    cout << networkDelayTime({{2,1,1},{2,3,1},{3,4,1}}, 4, 2) << "\\n";
    return 0;
}"""
    std_problem(
        352, "Shortest Path Algorithms", ["Directed Dijkstra + Max Arrival Sweep"],
        "In a directed weighted network of `n` nodes (`1..n`), a signal leaves node `k` at time `0` along edges `[u, v, w]`. Return the minimum time until **all `n` nodes** receive the signal, or `-1` if any node is unreachable.",
        "Edge list `times`, node count `n`, start `k`.", "Max shortest time across `1..n`, or `-1`.",
        ["Total time until ALL receive = `max_{v = 1..n} shortestDist(k, v)`", "Notice nodes are **1-indexed** (`dist` size `n + 1`, check `dist.begin() + 1` to `dist.end()`, NOT index `0`!)"],
        "`times=[[2,1,1],[2,3,1],[3,4,1]], n=4, k=2` -> `dist = [-, 1, 0, 1, 2]` -> max = `2`.",
        ["Because signal broadcasts concurrently along all outgoing paths, every vertex receives the signal at the exact length of its shortest directed path from `k`. Running Dijkstra from `k` computes all arrival times, and the bottleneck slowest vertex `*max_element(dist.begin()+1, dist.end())` determines when the whole network finishes!"],
        [ap_obj("a1", "1-Indexed Directed Dijkstra + Bottleneck Max (`O((V + E) log V)`)", "optimal", True, "Run Min-Heap Dijkstra from `k`, then return the max over `dist[1..n]` (or `-1` if any `INT_MAX`).",
                "Signal propagation equals single-source shortest path delay; global completion is the maximum shortest delay.",
                ["Build `adj(n + 1)` for `1..n` nodes.", "Run Min-Heap Dijkstra with lazy-skip `if (time > dist[node]) continue;`.", "Return max of `dist[1..n]`, or `-1` if unreachable (`INT_MAX`)."],
                c352, "2",
                make_trace("p352-d1", "n=4, k=2", ["Popped (t, node)", "Updated Arrivals", "dist[1..4]"], [
                    ["(0, 2)", "1->1, 3->1", "[1, 0, 1, INF]"],
                    ["(1, 3)", "4->1+1=2", "[1, 0, 1, 2] -> max = 2!"],
                ]), "O((V + E) log V)", "O(V + E)", "Standard Dijkstra heap complexity across `n` vertices and `E` directed edges.", "All weights are non-negative in Network Delay Time.", stl=["priority_queue"], vis="graph")],
        "1-indexed Dijkstra from `k`, then take `*max_element(dist.begin() + 1, dist.end())` (`-1` if `INT_MAX`)!",
        "Minimum time for broadcast/signal to reach ALL nodes in directed weighted network.",
        ["Including `dist[0]` in `max_element(dist.begin(), dist.end())` — `dist[0]` stays `INT_MAX` and makes answer ALWAYS `-1`!"],
        ["Single node `n=1, k=1` -> `0`", "Disconnected vertex -> `ans == INT_MAX -> -1`"],
        "Check 1-indexing immediately (`dist.begin() + 1`) — classic LeetCode 743 pitfall!",
        "Directed 1-based Dijkstra from `k`; max of `dist[1..n]` (`-1` if `INT_MAX`) in `O((V+E) log V)`.",
        ["Added `if (time > dist[node]) continue;` lazy skip to avoid redundant relaxations cleanly."], [348]
    )

    # #353 Number of Ways to Arrive at Destination
    c353 = INC + """int countPaths(int n, const vector<vector<int>>& roads) {
    vector<vector<pair<int, int>>> adj(n);
    for (const auto& it : roads) {
        adj[it[0]].push_back({it[1], it[2]});
        adj[it[1]].push_back({it[0], it[2]});
    }
    using State = pair<long long, int>;
    priority_queue<State, vector<State>, greater<State>> pq;
    vector<long long> dist(n, LLONG_MAX);
    vector<int> ways(n, 0);
    dist[0] = 0;
    ways[0] = 1;
    pq.push({0, 0});
    const int MOD = 1e9 + 7;
    while (!pq.empty()) {
        auto [dis, node] = pq.top();
        pq.pop();
        if (dis > dist[node]) continue;
        for (auto [adjNode, edW] : adj[node]) {
            long long nd = dis + edW;
            if (nd < dist[adjNode]) {
                dist[adjNode] = nd;
                ways[adjNode] = ways[node];
                pq.push({nd, adjNode});
            } else if (nd == dist[adjNode]) {
                ways[adjNode] = (ways[adjNode] + ways[node]) % MOD;
            }
        }
    }
    return ways[n - 1] % MOD;
}

int main() {
    vector<vector<int>> roads = {
        {0,6,7},{0,1,2},{1,2,3},{1,3,3},{6,3,3},
        {3,5,1},{6,5,1},{2,5,1},{0,4,5},{4,6,2}
    };
    cout << countPaths(7, roads) << "\\n";
    return 0;
}"""
    std_problem(
        353, "Shortest Path Algorithms", ["Dijkstra Shortest-Path DAG Counting DP"],
        "Given `n` intersections (`0..n-1`) connected by bidirectional weighted roads, return the **number of distinct paths** from `0` to `n - 1` achieving the **minimum travel time** modulo `10^9 + 7`.",
        "`n` and bidirectional `[u, v, time]` roads.", "Count of shortest paths modulo `10^9 + 7`.",
        ["MUST use `long long` (`LLONG_MAX`) for `dist` — accumulated path times exceed 32-bit `INT_MAX`!", "MUST guard `if (dis > dist[node]) continue;` — otherwise a stale duplicate pop hits `dis + edW == dist[adjNode]` or delays and **double-counts `ways[adjNode]`**!"],
        "7-node road network -> `4` shortest paths from `0` to `6` (total weight `7`).",
        ["Maintains two parallel arrays in Dijkstra: `dist[v]` (shortest time) and `ways[v]` (how many ways achieve `dist[v]`). When finding a STRICTLY shorter time (`nd < dist[v]`), inherit `ways[v] = ways[u]` and push `{nd, v}`. When finding an EQUAL shortest time (`nd == dist[v]`), ADD `ways[v] = (ways[v] + ways[u]) % MOD` (do NOT push to `pq` again — `v` is already queued once!)."],
        [ap_obj("a1", "64-Bit Dijkstra + Path-Count Accumulation (`O((V + E) log V)`)", "optimal", True, "Use `long long` distances and track `ways[v]`: reset `ways[v] = ways[u]` on improvement, add `ways[u]` mod `10^9+7` on exact tie, skipping stale heap pops.",
                "Because all weights > 0, Dijkstra extracts nodes in strictly non-decreasing shortest time, ensuring `ways[node]` is 100% finalized before relaxing `node`'s outgoing edges.",
                ["Init `dist(n, LLONG_MAX)`, `ways(n, 0)`, `dist[0] = 0`, `ways[0] = 1`.", "On pop: `if (dis > dist[node]) continue;`.", "If `dis + edW < dist[v]`: update `dist`, copy `ways[v] = ways[node]`, push.", "Else if `dis + edW == dist[v]`: `ways[v] = (ways[v] + ways[node]) % MOD`."],
                c353, "4",
                make_trace("p353-d1", "7-node network (min time to 6 = 7)", ["Route to 6", "Total Time", "ways[6]"], [
                    ["0 -> 6", 7, 1], ["0 -> 4 -> 6", 7, 2], ["0->1->2->5->6 & 0->1->3->5->6", "7 each", "4 ways total!"],
                ]), "O((V + E) log V)", "O(V + E)", "Standard 64-bit Dijkstra; handles `w <= 10^9` sums up to `10^14`.", "CRITICAL FIX: PDF omitted `if (dis > dist[node]) continue;` AND used VLA `adj[n]`; also note PDF claimed `O(E log V)` instead of `O((V+E) log V)`.", stl=["priority_queue"], vis="graph")],
        "64-bit Dijkstra with `ways[]`: `< dist` -> overwrite `ways[v]=ways[u]` & push; `== dist` -> `ways[v]=(ways[v]+ways[u])%MOD` (don't push!) + `if (dis > dist[u]) continue;`!",
        "Count number of shortest-time paths in weighted graph.",
        ["Omitting `if (dis > dist[node]) continue;` (missing in PDF p. 1522!) — causes stale duplicate pops to double-add or corrupt `ways[adjNode]` when `dist[node]` improved earlier!", "Pushing to `pq` inside the `else if (nd == dist[adjNode])` branch — blows up time to exponential duplicates!"],
        ["32-bit overflow if `dist` uses `int` instead of `long long`", "Guaranteed non-zero positive weights prevent 0-weight tie loops"],
        "Explicitly warn why `if (dis > dist[node]) continue;` is MANDATORY in Path-Counting Dijkstra — otherwise a later stale pop corrupts `ways`!",
        "64-bit Dijkstra tracking `ways[v]`: reset on `<`, add modulo `1e9+7` on `==` without re-pushing, guarded by stale pop skip.",
        ["CRITICAL FIX: Added missing `if (dis > dist[node]) continue;` (prevents stale heap pops from double-counting `ways[adjNode]`), replaced VLA `adj[n]`, and corrected Complexity to `O((V+E) log V)`."], [348, 352]
    )
    return list(range(337, 354))
