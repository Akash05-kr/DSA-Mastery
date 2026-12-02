import json
import os
import re
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(r"c:\Users\akash\OneDrive\Desktop\Project\DSA-Mastery")
HANDBOOK_DIR = ROOT / "source" / "extracted" / "Vol07_Source" / "handbook"
INV_PATH = ROOT / "source" / "extracted" / "Phase1_Inventory.json"

CONTENT_DIR = ROOT / "src" / "content"
PROBLEMS_DIR = CONTENT_DIR / "problems"
CPP_OUT_DIR = ROOT / "cpp"

sys.path.insert(0, str(HANDBOOK_DIR))

TOPIC_MAP = {
    "Basics & Mathematics": ("basics-mathematics-hashing", "Basics, Mathematics and Hashing", "1–24", "Number theory, digit math, basic recursion, and frequency hashing fundamentals."),
    "Sorting": ("sorting", "Sorting", "25–36", "Elementary and divide-and-conquer sorting algorithms with stability and complexity trade-offs."),
    "Arrays": ("arrays", "Arrays", "37–197", "Core array manipulation, two pointers, prefix sums, Kadane's, Boyer-Moore, matrices, and merge-sort counting."),
    "Binary Search": ("binary-search", "Binary Search", "198–324", "1D binary search, bounds, rotated arrays, binary search on answer space, and 2D matrix search."),
    "Strings": ("strings", "Strings", "325–422", "String manipulation, palindromes, sliding window, rolling hash, Z-function, and KMP."),
    "Linked List": ("linked-lists", "Linked Lists", "423–538", "Singly and doubly linked lists, slow/fast pointers, cycle detection, reversal, and deep cloning."),
    "Recursion": ("recursion", "Recursion", "539–657", "Subsequences, combinations, subsets, grid backtracking, N-Queens, and Sudoku Solver."),
    "Bit Manipulation": ("bit-manipulation", "Bit Manipulation", "658–701", "Bitwise operators, bit tricks, XOR properties, prime sieves, and binary exponentiation."),
    "Stack and Queues": ("stack-and-queues", "Stack and Queues", "702–853", "Stack/queue implementations, expression conversions, monotonic stacks, histograms, and LRU/LFU caches."),
    "Sliding Window and Two Pointer": ("sliding-window-two-pointers", "Sliding Window and Two Pointers", "854–934", "Variable and fixed sliding windows, at-most-K trick, and minimum window problems."),
    "Heaps": ("heaps", "Heaps", "935–1034", "Binary heap internals, top-K problems, merge K sorted lists, and two-heap running median."),
    "Greedy Algorithms": ("greedy-algorithms", "Greedy Algorithms", "1035–1104", "Interval scheduling, activity selection, fractional knapsack, railway platforms, and greedy choices."),
    "Binary Trees": ("binary-trees", "Binary Trees", "1105–1275", "Recursive/iterative DFS, BFS, tree views, LCA, burning tree, serialization, and Morris traversal."),
    "Binary Search Tree": ("binary-search-trees", "Binary Search Trees", "1276–1358", "BST search/insert/delete, validation, Kth element, BST iterator, recovery, and largest BST."),
    "Graphs": ("graphs", "Graphs", "1359–1600", "Graph representations, BFS/DFS, cycle detection, topological sort, shortest paths, MST, DSU, Tarjan, and Kosaraju."),
    "Dynamic Programming": ("dynamic-programming", "Dynamic Programming", "1601–1908", "1D/2D/grid DP, subsequences, knapsack, strings DP, stocks DP, LIS, MCM, and partition DP."),
    "Tries": ("tries", "Tries", "1909–1951", "Prefix trees, frequency tries, distinct substrings, and bitwise XOR tries."),
}

TOPIC_ORDER = list(TOPIC_MAP.keys())


class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables = []
        self._in_table = False
        self._in_thead = False
        self._in_row = False
        self._in_cell = False
        self._cell_is_th = False
        self._curr_cell = []
        self._curr_row = []
        self._curr_headers = []
        self._curr_rows = []
        self._in_mini = False
        self._curr_mini = []
        self.minis = []

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        cls = attr_dict.get("class", "")
        if tag == "div" and "mini" in cls:
            self._in_mini = True
            self._curr_mini = []
        elif tag == "table":
            self._in_table = True
            self._curr_headers = []
            self._curr_rows = []
        elif self._in_table and tag == "thead":
            self._in_thead = True
        elif self._in_table and tag == "tr":
            self._in_row = True
            self._curr_row = []
        elif self._in_table and tag in ("th", "td"):
            self._in_cell = True
            self._cell_is_th = tag == "th"
            self._curr_cell = []
        elif self._in_cell and tag == "code":
            self._curr_cell.append("`")
        elif self._in_cell and tag in ("b", "strong"):
            self._curr_cell.append("**")

    def handle_endtag(self, tag):
        if tag == "div" and self._in_mini:
            self._in_mini = False
            self.minis.append("".join(self._curr_mini).strip())
        elif tag == "table" and self._in_table:
            self._in_table = False
            self.tables.append((self._curr_headers, self._curr_rows))
        elif self._in_table and tag == "thead":
            self._in_thead = False
        elif self._in_table and tag == "tr" and self._in_row:
            self._in_row = False
            if self._in_thead or (not self._curr_headers and self._cell_is_th):
                self._curr_headers = self._curr_row
            else:
                if self._curr_row:
                    self._curr_rows.append(self._curr_row)
        elif self._in_cell and tag in ("th", "td"):
            self._in_cell = False
            self._curr_row.append("".join(self._curr_cell).strip())
        elif self._in_cell and tag == "code":
            self._curr_cell.append("`")
        elif self._in_cell and tag in ("b", "strong"):
            self._curr_cell.append("**")

    def handle_data(self, data):
        if self._in_mini:
            self._curr_mini.append(data)
        elif self._in_cell:
            self._curr_cell.append(data)


def parse_dry_html(html_str):
    p = TableParser()
    p.feed(html_str or "")
    return p.minis, p.tables


def slugify(text):
    # strip leading numbering like "1. " or "21. "
    cleaned = re.sub(r"^\d+\.\s*", "", text).strip()
    cleaned = cleaned.replace("’", "").replace("'", "")
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", cleaned).strip("-").lower()
    return cleaned or "entry"


def infer_vis_type(topic_slug, title, approaches=None):
    t = title.lower()
    if topic_slug == "sorting":
        return "sorting"
    if topic_slug == "binary-search":
        return "binary-search"
    if topic_slug == "linked-lists":
        return "linked-list"
    if topic_slug == "recursion":
        return "recursion"
    if topic_slug == "stack-and-queues":
        return "stack-queue"
    if topic_slug in ("binary-trees", "binary-search-trees"):
        return "tree"
    if topic_slug == "graphs":
        return "graph"
    if topic_slug == "dynamic-programming":
        return "dp"
    if topic_slug == "heaps":
        return "heap"
    if topic_slug == "tries":
        return "trie"
    if topic_slug == "bit-manipulation":
        return "bit"
    if "fibonacci" in t or "recursion" in t or "factorial" in t or "print 1 to n" in t or "print n to 1" in t or "print name" in t:
        return "recursion"
    if "array" in t or "subarray" in t or "sum" in t or "matrix" in t or "rotate" in t or "permutation" in t or "inversions" in t or "pairs" in t or "leaders" in t or "zeros" in t or "duplicates" in t or "union" in t or "intersection" in t or "stock" in t or "majority" in t or "consecutive" in t or "hashing" in t or "frequency" in t:
        return "array"
    return "table"


def clean_title(raw_title):
    return re.sub(r"^\d+\.\s*", "", raw_title).strip()


def table_to_steps(headers, rows):
    steps = []
    for idx, row in enumerate(rows, 1):
        padded = row + [""] * max(0, len(headers) - len(row))
        variables = {}
        for h_idx, h in enumerate(headers):
            if h_idx < len(padded):
                variables[h] = padded[h_idx]
        iteration = str(padded[0]).strip() if padded and str(padded[0]).strip() else str(idx)
        action = padded[-2] if len(padded) >= 2 else (padded[0] if padded else "")
        explanation = padded[-1] if padded else ""
        if len(padded) >= 3:
            action = padded[-2]
            explanation = padded[-1]
        current_result = padded[-1] if padded else ""
        steps.append({
            "stepNumber": idx,
            "iteration": str(iteration),
            "variables": variables,
            "dataStructureState": " | ".join(f"{k}: {v}" for k, v in variables.items()),
            "action": str(action),
            "explanation": str(explanation),
            "currentResult": str(current_result),
        })
    return steps


def extract_function_code(full_code):
    # Remove #include / using namespace / main() to get interview-style snippet if practical
    idx = full_code.find("int main(")
    if idx != -1:
        head = full_code[:idx].strip()
        # Strip leading #include <bits/stdc++.h> and using namespace std;
        lines = [
            ln for ln in head.splitlines()
            if not ln.strip().startswith("#include") and ln.strip() != "using namespace std;"
        ]
        cleaned = "\n".join(lines).strip()
        if cleaned:
            return cleaned
    return full_code.strip()


def migrate():
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    PROBLEMS_DIR.mkdir(parents=True, exist_ok=True)
    CPP_OUT_DIR.mkdir(parents=True, exist_ok=True)

    inv = json.load(open(INV_PATH, encoding="utf-8"))

    mods = [
        "c1_math", "c2_recursion", "c3_hashing", "c4_sorting",
        "c5_arrays1", "c6_arrays2", "c7_arrays3", "c8_arrays4",
        "c9_bs1", "c10_bs2"
    ]
    migrated_map = {}
    for m in mods:
        mod = __import__("content." + m, fromlist=["PROBLEMS"])
        for p in mod.PROBLEMS:
            migrated_map[p.pid] = p

    seen_slugs = {}
    inventory_out = []
    all_corrections = []
    topic_subtopics = {TOPIC_MAP[ch][0]: set() for ch in TOPIC_ORDER}

    for entry in inv:
        gid = entry["gid"]
        ch_raw = entry["chapter"]
        topic_slug, topic_name, _, _ = TOPIC_MAP[ch_raw]

        base_slug = slugify(entry["title"])
        key = f"{topic_slug}/{base_slug}"
        if key in seen_slugs:
            seen_slugs[key] += 1
            slug = f"{base_slug}-{seen_slugs[key]}"
        else:
            seen_slugs[key] = 1
            slug = base_slug

        is_theory = entry["kind"] != "Problem"
        kind = "theory" if is_theory else "problem"

        if gid in migrated_map:
            p = migrated_map[gid]
            subtopic = getattr(p, "part", topic_name) or topic_name
            topic_subtopics[topic_slug].add(subtopic)
            vis_type = infer_vis_type(topic_slug, p.title)

            approaches_out = []
            cmp_rows = []
            for a_idx, a in enumerate(p.approaches, 1):
                cpp_file = HANDBOOK_DIR / "cpp" / f"p{gid}_a{a_idx}.cpp"
                full_code = cpp_file.read_text(encoding="utf-8") if cpp_file.exists() else a.code.strip() + "\n"
                if gid == 43 and a_idx == 2:
                    full_code = full_code.replace(
                        "for (int i = cnt0 + cnt1; i < n; i++) arr[i] = 2;",
                        "for (int i = cnt0 + cnt1; i < cnt0 + cnt1 + cnt2 && i < n; i++) arr[i] = 2;",
                    )
                (CPP_OUT_DIR / f"p{gid}_a{a_idx}.cpp").write_text(full_code, encoding="utf-8")

                dry_traces = []
                _, tables1 = parse_dry_html(a.dry)
                for t_idx, (headers, rows) in enumerate(tables1, 1):
                    dry_traces.append({
                        "id": f"p{gid}-a{a_idx}-dry{t_idx}",
                        "title": a.dry_title or f"Dry Run {t_idx}",
                        "headers": headers,
                        "rows": rows,
                        "steps": table_to_steps(headers, rows),
                    })
                if getattr(a, "dry2", None):
                    minis2, tables2 = parse_dry_html(a.dry2)
                    for t_idx, (headers, rows) in enumerate(tables2, 1):
                        t_title = minis2[t_idx - 1] if t_idx - 1 < len(minis2) else f"Additional Trace {t_idx}"
                        dry_traces.append({
                            "id": f"p{gid}-a{a_idx}-dry2-{t_idx}",
                            "title": t_title,
                            "headers": headers,
                            "rows": rows,
                            "steps": table_to_steps(headers, rows),
                        })

                cases = [{"caseLabel": str(c[0]), "complexity": str(c[1])} for c in (a.cases or [["Time", a.time], ["Auxiliary Space", a.space]])]
                role_label = {"brute": "Brute Force", "better": "Better", "optimal": "Optimal", "neutral": "Standard"}[a.role]
                if not a.src:
                    role_label += " (Supp.)"

                # Build sample test case from expected output
                test_cases = [{
                    "id": f"tc-{gid}-{a_idx}-1",
                    "name": "Verified suite",
                    "input": "",
                    "expectedOutput": (a.expect or "").strip(),
                    "category": "normal",
                }]

                ap_dict = {
                    "id": f"a{a_idx}",
                    "name": a.name,
                    "classification": a.role,
                    "sourceType": "source" if a.src else "supplementary",
                    "intuition": a.idea,
                    "correctnessExplanation": getattr(a, "why", None) or a.idea,
                    "algorithmSteps": list(a.algo or []),
                    "cppCode": extract_function_code(full_code),
                    "executableCppCode": full_code,
                    "expectedOutput": (a.expect or "").strip(),
                    "codeExplanation": list(getattr(a, "tricky", None) or []),
                    "stlUsed": list(getattr(a, "stl", None) or []),
                    "timeComplexity": a.time,
                    "spaceComplexity": a.space,
                    "complexityCases": cases,
                    "complexityExplanation": a.why_cx,
                    "advantages": [a.why] if getattr(a, "why", None) else [],
                    "limitations": [a.limit] if a.limit else [],
                    "dryRuns": dry_traces,
                    "visualizationType": vis_type,
                    "testCases": test_cases,
                    "verificationStatus": "tested",
                }
                if getattr(a, "note", None):
                    ap_dict["note"] = a.note
                approaches_out.append(ap_dict)

                cmp_rows.append({
                    "approach": role_label,
                    "technique": a.name,
                    "time": a.time,
                    "space": a.space,
                    "advantage": (getattr(a, "why", None) or a.idea).split(". ")[0].rstrip("."),
                    "limitation": a.limit.split(". ")[0].rstrip("."),
                })

            io_dict = {str(k).lower(): str(v) for k, v in (p.io or [])}
            opt = [a for a in approaches_out if a["classification"] == "optimal"] or approaches_out[-1:]
            best = opt[-1]
            corrs = list(getattr(p, "corrections", None) or [])
            for c in corrs:
                all_corrections.append((gid, p.title, c))

            intuition_list = []
            for item in (p.intuition or []):
                if isinstance(item, list):
                    intuition_list.extend(str(x) for x in item)
                else:
                    intuition_list.append(str(item))

            patterns = [p.pattern] if p.pattern else [topic_name]

            prob_doc = {
                "id": gid,
                "sourceNo": str(p.no),
                "slug": slug,
                "title": p.title,
                "originalTitle": entry["title"],
                "topic": topic_name,
                "topicSlug": topic_slug,
                "subtopic": subtopic,
                "kind": kind,
                "difficulty": "Theory" if is_theory else "Unverified",
                "patterns": patterns,
                "sourcePageStart": entry["p_start"],
                "sourcePageEnd": entry["p_end"],
                "sourceAttribution": f"Striver A2Z Full Notes (Vinay Kajla), pp. {entry['p_start']}–{entry['p_end']}; migrated from verified C++17 Handbook Vols 1–7",
                "contentStatus": "migrated",
                "verificationStatus": "tested",
                "problemStatement": p.statement,
                "whatToCalculate": io_dict.get("output", "Compute the required result described in the statement."),
                "inputFormat": io_dict.get("input", "See problem statement."),
                "outputFormat": io_dict.get("output", "See problem statement."),
                "constraints": list(p.constraints or []),
                "observations": [p.key] if p.key else [],
                "examples": [{"input": "See worked example", "output": p.example, "explanation": p.example}],
                "intuition": intuition_list,
                "approaches": approaches_out,
                "comparison": cmp_rows,
                "keyTakeaway": p.key,
                "patternClues": p.clues,
                "edgeCases": list(p.edges or []),
                "commonMistakes": list(p.mistakes or []),
                "interviewTips": [p.tip] if p.tip else [],
                "interviewFollowUps": [],
                "stlFunctions": sorted({s for a in approaches_out for s in a["stlUsed"]}),
                "quickRevision": {
                    "pattern": p.pattern,
                    "oneLineStatement": p.statement,
                    "keyObservation": p.key,
                    "bestApproach": best["name"],
                    "shortAlgorithm": " -> ".join(best["algorithmSteps"][:4]),
                    "importantCode": (p.qcode or best["cppCode"]).strip(),
                    "timeComplexity": best["timeComplexity"],
                    "spaceComplexity": best["spaceComplexity"],
                    "edgeCases": list((p.edges or [])[:4]),
                    "commonMistake": (p.mistakes[0] if p.mistakes else "Check edge cases and overflow."),
                    "oneLineTakeaway": p.one,
                },
                "relatedProblems": [gid - 1] if gid > 1 else [gid + 1],
                "externalLinks": [],
                "corrections": corrs,
                "flag": entry.get("flag") or None,
            }
            if getattr(p, "notes", None):
                prob_doc["notes"] = p.notes
            if not prob_doc["flag"]:
                del prob_doc["flag"]

            inv_entry = {
                "id": gid,
                "slug": slug,
                "title": p.title,
                "originalTitle": entry["title"],
                "topic": topic_name,
                "topicSlug": topic_slug,
                "subtopic": subtopic,
                "kind": kind,
                "difficulty": "Theory" if is_theory else "Unverified",
                "patterns": patterns,
                "sourcePageStart": entry["p_start"],
                "sourcePageEnd": entry["p_end"],
                "sourceNo": str(p.no),
                "approachesCount": len(approaches_out),
                "hasSourceCode": bool(entry.get("code")),
                "hasSourceDryRun": bool(entry.get("dry")),
                "contentStatus": "migrated",
                "verificationStatus": "tested",
                "visualizationType": vis_type,
                "oneLineTakeaway": p.one,
                "keywords": sorted({w.lower() for w in re.findall(r"[a-zA-Z]{3,}", f"{p.title} {p.pattern} {p.clues} {topic_name}")})[:18],
            }
            if entry.get("flag"):
                inv_entry["flag"] = entry["flag"]

        else:
            # Pending entry (#87-#432) — honest placeholder, zero fabricated explanation
            title = clean_title(entry["title"])
            subtopic = topic_name
            topic_subtopics[topic_slug].add(subtopic)
            vis_type = infer_vis_type(topic_slug, title)
            src_labels = entry.get("approaches") or []

            prob_doc = {
                "id": gid,
                "sourceNo": str(entry.get("seq", gid)),
                "slug": slug,
                "title": title,
                "originalTitle": entry["title"],
                "topic": topic_name,
                "topicSlug": topic_slug,
                "subtopic": subtopic,
                "kind": kind,
                "difficulty": "Theory" if is_theory else "Unverified",
                "patterns": [topic_name],
                "sourcePageStart": entry["p_start"],
                "sourcePageEnd": entry["p_end"],
                "sourceAttribution": f"Striver A2Z Full Notes (Vinay Kajla), pp. {entry['p_start']}–{entry['p_end']}",
                "contentStatus": "pending",
                "verificationStatus": "pending",
                "problemStatement": f"Pending educational content for entry #{gid} ({entry['title']}), located on source pages {entry['p_start']}–{entry['p_end']}.",
                "whatToCalculate": "Pending source extraction and explanation.",
                "inputFormat": "Pending source extraction.",
                "outputFormat": "Pending source extraction.",
                "constraints": [],
                "observations": src_labels[:3] if src_labels else [],
                "examples": [],
                "intuition": [],
                "approaches": [],
                "comparison": [],
                "keyTakeaway": "Pending content generation.",
                "patternClues": "",
                "edgeCases": [],
                "commonMistakes": [],
                "interviewTips": [],
                "interviewFollowUps": [],
                "stlFunctions": [],
                "quickRevision": {
                    "pattern": topic_name,
                    "oneLineStatement": f"Pending entry #{gid}: {title} (pp. {entry['p_start']}–{entry['p_end']}).",
                    "keyObservation": "Pending content generation.",
                    "bestApproach": entry.get("approach_str", "Pending"),
                    "shortAlgorithm": "Pending",
                    "importantCode": "// Pending verified C++17 implementation",
                    "timeComplexity": "Pending",
                    "spaceComplexity": "Pending",
                    "edgeCases": [],
                    "commonMistake": "Pending",
                    "oneLineTakeaway": f"Pending: {title}",
                },
                "relatedProblems": [],
                "externalLinks": [],
                "corrections": [],
            }
            if entry.get("flag"):
                prob_doc["flag"] = entry["flag"]

            inv_entry = {
                "id": gid,
                "slug": slug,
                "title": title,
                "originalTitle": entry["title"],
                "topic": topic_name,
                "topicSlug": topic_slug,
                "subtopic": subtopic,
                "kind": kind,
                "difficulty": "Theory" if is_theory else "Unverified",
                "patterns": [topic_name],
                "sourcePageStart": entry["p_start"],
                "sourcePageEnd": entry["p_end"],
                "sourceNo": str(entry.get("seq", gid)),
                "approachesCount": len(src_labels),
                "hasSourceCode": bool(entry.get("code")),
                "hasSourceDryRun": bool(entry.get("dry")),
                "contentStatus": "pending",
                "verificationStatus": "pending",
                "visualizationType": vis_type,
                "oneLineTakeaway": f"Source pp. {entry['p_start']}–{entry['p_end']} · Pending",
                "keywords": sorted({w.lower() for w in re.findall(r"[a-zA-Z]{3,}", f"{title} {topic_name} {entry.get('approach_str', '')}")})[:15],
            }
            if entry.get("flag"):
                inv_entry["flag"] = entry["flag"]

        inventory_out.append(inv_entry)
        (PROBLEMS_DIR / f"p{gid:03d}.json").write_text(
            json.dumps(prob_doc, indent=2, ensure_ascii=False), encoding="utf-8"
        )

    (CONTENT_DIR / "inventory.json").write_text(
        json.dumps(inventory_out, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Extract pattern guides safely via AST (avoids importing weasyprint / running build.py top-level)
    import ast

    def extract_list_literal(py_path, var_name):
        tree = ast.parse(py_path.read_text(encoding="utf-8"))
        for node in tree.body:
            if isinstance(node, ast.Assign):
                for tgt in node.targets:
                    if isinstance(tgt, ast.Name) and tgt.id == var_name:
                        return ast.literal_eval(node.value)
        return []

    pat_basics = extract_list_literal(HANDBOOK_DIR / "build.py", "PAT_BASICS")
    pat_sort = extract_list_literal(HANDBOOK_DIR / "build.py", "PAT_SORT")
    pat_arrays = extract_list_literal(HANDBOOK_DIR / "vol5.py", "PAT")
    pat_bs = extract_list_literal(HANDBOOK_DIR / "vol6.py", "PAT") + extract_list_literal(HANDBOOK_DIR / "vol7.py", "PAT")

    topic_guides = {
        "basics-mathematics-hashing": [
            {"clue": r[0], "technique": r[1], "seenIn": r[2]} for r in pat_basics
        ],
        "sorting": [
            {"clue": r[0], "technique": r[1], "seenIn": r[2]} for r in pat_sort
        ],
        "arrays": [
            {"clue": r[0], "technique": r[1], "seenIn": r[2]} for r in pat_arrays
        ],
        "binary-search": [
            {"clue": r[0], "technique": r[1], "seenIn": r[2]} for r in pat_bs
        ],
    }

    topics_out = []
    for order_idx, ch_raw in enumerate(TOPIC_ORDER, 1):
        t_slug, t_name, pages, desc = TOPIC_MAP[ch_raw]
        entries = [e for e in inventory_out if e["topicSlug"] == t_slug]
        topics_out.append({
            "id": t_slug,
            "slug": t_slug,
            "name": t_name,
            "order": order_idx,
            "sourcePages": pages,
            "description": desc,
            "totalEntries": len(entries),
            "problemCount": sum(1 for e in entries if e["kind"] == "problem"),
            "theoryCount": sum(1 for e in entries if e["kind"] == "theory"),
            "subtopics": sorted(topic_subtopics[t_slug]),
            "patternGuide": topic_guides.get(t_slug, []),
            "templates": [],
            "edgeCaseChecklist": [],
        })

    (CONTENT_DIR / "topics.json").write_text(
        json.dumps(topics_out, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    # Update reports/corrections.md with all 176 corrections from Vols 1-7
    corr_lines = [
        "# Source Corrections Log",
        "",
        f"Total documented source corrections from migrated entries (#1–#86): **{len(all_corrections)}**.",
        "",
        "| ID | Problem | Source Issue & Correction |",
        "|---:|---|---|",
    ]
    for gid, title, corr in all_corrections:
        safe = corr.replace("|", "\\|").replace("\n", " ")
        corr_lines.append(f"| #{gid} | {title} | {safe} |")
    (ROOT / "reports" / "corrections.md").write_text("\n".join(corr_lines) + "\n", encoding="utf-8")

    # Update CONTENT_PROGRESS.json
    progress = {
        "schemaVersion": 1,
        "lastUpdated": "2026-12-01",
        "totalEntries": len(inventory_out),
        "migratedEntries": sum(1 for e in inventory_out if e["contentStatus"] == "migrated"),
        "newlyCreatedEntries": sum(1 for e in inventory_out if e["contentStatus"] in ("created", "reviewed", "verified")),
        "verifiedEntries": sum(1 for e in inventory_out if e["verificationStatus"] == "tested"),
        "pendingEntries": sum(1 for e in inventory_out if e["contentStatus"] == "pending"),
        "nextPendingId": 87,
        "nextPendingTitle": "21. Aggressive Cows",
        "topics": [],
    }
    for t in topics_out:
        entries = [e for e in inventory_out if e["topicSlug"] == t["slug"]]
        mig = sum(1 for e in entries if e["contentStatus"] == "migrated")
        new_c = sum(1 for e in entries if e["contentStatus"] in ("created", "reviewed", "verified"))
        ver = sum(1 for e in entries if e["verificationStatus"] == "tested")
        pend = sum(1 for e in entries if e["contentStatus"] == "pending")
        status = "Complete" if pend == 0 else ("In Progress" if mig + new_c > 0 else "Pending")
        progress["topics"].append({
            "id": t["slug"],
            "name": t["name"],
            "total": len(entries),
            "migrated": mig,
            "newlyCreated": new_c,
            "verified": ver,
            "pending": pend,
            "status": status,
        })
    (ROOT / "CONTENT_PROGRESS.json").write_text(
        json.dumps(progress, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print(f"Migrated {progress['migratedEntries']} problems, created {progress['pendingEntries']} pending stubs, total {progress['totalEntries']} entries.")
    print(f"Copied {len(list(CPP_OUT_DIR.glob('*.cpp')))} C++ files to {CPP_OUT_DIR}")
    print(f"Logged {len(all_corrections)} corrections to reports/corrections.md")


if __name__ == "__main__":
    migrate()
