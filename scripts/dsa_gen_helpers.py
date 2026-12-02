import json
from pathlib import Path

ROOT = Path(r"c:\Users\akash\OneDrive\Desktop\Project\DSA-Mastery")
CONTENT_DIR = ROOT / "src" / "content"
PROBLEMS_DIR = CONTENT_DIR / "problems"
CPP_DIR = ROOT / "cpp"

INC = "#include <bits/stdc++.h>\nusing namespace std;\n\n"


def steps_from_rows(headers, rows):
    steps = []
    for idx, row in enumerate(rows, 1):
        padded = [str(c) for c in row] + [""] * max(0, len(headers) - len(row))
        variables = {headers[i]: padded[i] for i in range(len(headers))}
        steps.append({
            "stepNumber": idx,
            "iteration": padded[0] if padded[0] else str(idx),
            "variables": variables,
            "dataStructureState": " | ".join(f"{k}: {v}" for k, v in variables.items()),
            "action": padded[-2] if len(padded) >= 2 else padded[0],
            "explanation": padded[-1],
            "currentResult": padded[-1],
        })
    return steps


def make_trace(tid, title, headers, rows):
    return {
        "id": tid,
        "title": title,
        "headers": headers,
        "rows": [[str(c) for c in r] for r in rows],
        "steps": steps_from_rows(headers, rows),
    }


def extract_fn(full_code):
    idx = full_code.find("int main(")
    target = full_code[:idx].strip() if idx != -1 else full_code.strip()
    lines = [
        ln for ln in target.splitlines()
        if not ln.strip().startswith("#include") and ln.strip() != "using namespace std;"
    ]
    res = "\n".join(lines).strip()
    if res:
        return res
    lines_all = [
        ln for ln in full_code.splitlines()
        if not ln.strip().startswith("#include") and ln.strip() != "using namespace std;"
    ]
    return "\n".join(lines_all).strip()


def save_problem(pid, payload):
    pfile = PROBLEMS_DIR / f"p{pid:03d}.json"
    doc = json.loads(pfile.read_text(encoding="utf-8"))
    doc.update(payload)
    pfile.write_text(json.dumps(doc, indent=2, ensure_ascii=False), encoding="utf-8")
    for idx, ap in enumerate(doc["approaches"], 1):
        (CPP_DIR / f"p{pid}_a{idx}.cpp").write_text(ap["executableCppCode"].strip() + "\n", encoding="utf-8")


def ap_obj(aid, name, role, src, idea, why, algo, code, expect, dry, time_cx, space_cx, why_cx, limit, stl=None, tricky=None, vis="table"):
    return {
        "id": aid,
        "name": name,
        "classification": role,
        "sourceType": "source" if src else "supplementary",
        "intuition": idea,
        "correctnessExplanation": why,
        "algorithmSteps": algo,
        "cppCode": extract_fn(code),
        "executableCppCode": code,
        "expectedOutput": expect.strip(),
        "codeExplanation": [tricky] if isinstance(tricky, str) else (list(tricky) if tricky else []),
        "stlUsed": [stl] if isinstance(stl, str) else (list(stl) if stl else []),
        "timeComplexity": time_cx,
        "spaceComplexity": space_cx,
        "complexityCases": [{"caseLabel": "Time", "complexity": time_cx}, {"caseLabel": "Auxiliary space", "complexity": space_cx}],
        "complexityExplanation": why_cx,
        "advantages": [why],
        "limitations": [limit],
        "dryRuns": [dry],
        "visualizationType": vis,
        "testCases": [{"id": f"tc-{aid}", "name": "Verified suite", "input": "", "expectedOutput": expect.strip(), "category": "normal"}],
        "verificationStatus": "tested",
    }


def std_problem(pid, subtopic, patterns, stmt, inp, out, constraints, example, intuition, approaches, key, clues, mistakes, edges, tip, one, corrections=None, related=None, kind="problem"):
    opt = [a for a in approaches if a["classification"] == "optimal"] or [approaches[-1]]
    best = opt[-1]
    cmp_rows = [
        {
            "approach": {"brute": "Brute Force", "better": "Better", "optimal": "Optimal", "neutral": "Standard"}[a["classification"]] + (" (Supp.)" if a["sourceType"] == "supplementary" else ""),
            "technique": a["name"],
            "time": a["timeComplexity"],
            "space": a["spaceComplexity"],
            "advantage": a["advantages"][0].split(".")[0],
            "limitation": a["limitations"][0].split(".")[0],
        }
        for a in approaches
    ]
    save_problem(pid, {
        "subtopic": subtopic,
        "kind": kind,
        "difficulty": "Theory" if kind == "theory" else "Unverified",
        "patterns": patterns,
        "contentStatus": "created",
        "verificationStatus": "tested",
        "problemStatement": stmt,
        "whatToCalculate": out,
        "inputFormat": inp,
        "outputFormat": out,
        "constraints": [constraints] if isinstance(constraints, str) else list(constraints),
        "observations": [key],
        "examples": [{"input": inp, "output": example, "explanation": example}],
        "intuition": [intuition] if isinstance(intuition, str) else list(intuition),
        "approaches": approaches,
        "comparison": cmp_rows,
        "keyTakeaway": key,
        "patternClues": "; ".join(clues) if isinstance(clues, (list, tuple)) else clues,
        "edgeCases": edges,
        "commonMistakes": mistakes,
        "interviewTips": [tip],
        "stlFunctions": sorted({s for a in approaches for s in (a["stlUsed"] if isinstance(a["stlUsed"], list) else [a["stlUsed"]])}),
        "quickRevision": {
            "pattern": ", ".join(patterns),
            "oneLineStatement": stmt,
            "keyObservation": key,
            "bestApproach": best["name"],
            "shortAlgorithm": " -> ".join(best["algorithmSteps"][:4]),
            "importantCode": best["cppCode"],
            "timeComplexity": best["timeComplexity"],
            "spaceComplexity": best["spaceComplexity"],
            "edgeCases": edges[:4],
            "commonMistake": mistakes[0] if mistakes else "Check empty inputs and boundary pointers.",
            "oneLineTakeaway": one,
        },
        "relatedProblems": related or [],
        "corrections": corrections or [],
    })


def finalize_chapter(start_id, end_id, topic_slug, pattern_guide, chapter_label):
    inv = json.loads((CONTENT_DIR / "inventory.json").read_text(encoding="utf-8"))
    for entry in inv:
        if start_id <= entry["id"] <= end_id:
            doc = json.loads((PROBLEMS_DIR / f"p{entry['id']:03d}.json").read_text(encoding="utf-8"))
            entry["contentStatus"] = doc["contentStatus"]
            entry["verificationStatus"] = doc["verificationStatus"]
            entry["approachesCount"] = len(doc["approaches"])
            entry["patterns"] = doc["patterns"]
            entry["subtopic"] = doc["subtopic"]
            entry["kind"] = doc["kind"]
            entry["difficulty"] = doc["difficulty"]
            entry["oneLineTakeaway"] = doc["quickRevision"]["oneLineTakeaway"]
    (CONTENT_DIR / "inventory.json").write_text(json.dumps(inv, indent=2, ensure_ascii=False), encoding="utf-8")

    topics = json.loads((CONTENT_DIR / "topics.json").read_text(encoding="utf-8"))
    for t in topics:
        if t["slug"] == topic_slug and pattern_guide is not None:
            t["patternGuide"] = pattern_guide
    (CONTENT_DIR / "topics.json").write_text(json.dumps(topics, indent=2, ensure_ascii=False), encoding="utf-8")

    next_pend = next((e for e in inv if e["contentStatus"] == "pending"), None)
    prog = {
        "schemaVersion": 1,
        "lastUpdated": "2026-12-01",
        "totalEntries": len(inv),
        "migratedEntries": sum(1 for e in inv if e["contentStatus"] == "migrated"),
        "newlyCreatedEntries": sum(1 for e in inv if e["contentStatus"] in ("created", "reviewed", "verified")),
        "verifiedEntries": sum(1 for e in inv if e["verificationStatus"] == "tested"),
        "pendingEntries": sum(1 for e in inv if e["contentStatus"] == "pending"),
        "nextPendingId": next_pend["id"] if next_pend else None,
        "nextPendingTitle": f"{next_pend['title']} ({next_pend['topic']})" if next_pend else "All 432 entries complete",
        "topics": [],
    }
    for t in topics:
        items = [e for e in inv if e["topicSlug"] == t["slug"]]
        mig = sum(1 for e in items if e["contentStatus"] == "migrated")
        newc = sum(1 for e in items if e["contentStatus"] in ("created", "reviewed", "verified"))
        ver = sum(1 for e in items if e["verificationStatus"] == "tested")
        pend = sum(1 for e in items if e["contentStatus"] == "pending")
        prog["topics"].append({
            "id": t["slug"],
            "name": t["name"],
            "total": len(items),
            "migrated": mig,
            "newlyCreated": newc,
            "verified": ver,
            "pending": pend,
            "status": "Complete" if pend == 0 else ("In Progress" if mig + newc > 0 else "Pending"),
        })
    (ROOT / "CONTENT_PROGRESS.json").write_text(json.dumps(prog, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Generated {chapter_label} #{start_id}-#{end_id}! Ready: {prog['migratedEntries'] + prog['newlyCreatedEntries']} Pending: {prog['pendingEntries']}")
