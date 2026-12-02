import concurrent.futures
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(r"c:\Users\akash\OneDrive\Desktop\Project\DSA-Mastery")
PROBLEMS_DIR = ROOT / "src" / "content" / "problems"


def compile_and_run_one(task):
    pid, ap_id, code, stdin_data, expected, tmpdir = task
    src_path = Path(tmpdir) / f"p{pid}_{ap_id}.cpp"
    exe_path = Path(tmpdir) / f"p{pid}_{ap_id}.exe"
    src_path.write_text(code + "\n", encoding="utf-8")

    comp = subprocess.run(
        [
            "g++", "-std=c++17", "-O1", "-Wall", "-Wextra", "-pedantic",
            str(src_path), "-o", str(exe_path),
        ],
        capture_output=True,
        text=True,
        timeout=60,
    )
    if comp.returncode != 0:
        return (False, pid, ap_id, "COMPILE_ERROR", comp.stderr)
    if comp.stderr.strip():
        return (False, pid, ap_id, "WARNINGS", comp.stderr)

    run = subprocess.run(
        [str(exe_path)],
        input=stdin_data if stdin_data else "",
        capture_output=True,
        text=True,
        timeout=20,
    )
    if run.returncode != 0:
        return (False, pid, ap_id, "RUNTIME_ERROR", run.stderr)

    got = run.stdout.strip()
    if expected and got != expected:
        return (
            False,
            pid,
            ap_id,
            "OUTPUT_MISMATCH",
            f"Expected:\n{expected[:200]}\nGot:\n{got[:200]}",
        )
    return (True, pid, ap_id, "OK", "")


def verify_range(start_id=1, end_id=432):
    tasks = []
    skipped = 0

    with tempfile.TemporaryDirectory() as tmpdir:
        for pid in range(start_id, end_id + 1):
            pfile = PROBLEMS_DIR / f"p{pid:03d}.json"
            if not pfile.exists():
                continue
            doc = json.loads(pfile.read_text(encoding="utf-8"))
            if doc["contentStatus"] == "pending":
                skipped += 1
                continue
            for ap in doc.get("approaches", []):
                code = ap.get("executableCppCode", "").strip()
                if not code:
                    continue
                tc = (ap.get("testCases") or [{}])[0]
                stdin_data = tc.get("input", "") or ""
                expected = (ap.get("expectedOutput") or "").strip()
                tasks.append((pid, ap["id"], code, stdin_data, expected, tmpdir))

        print(f"Running {len(tasks)} C++17 programs across 4 workers (skipped {skipped} pending)...", flush=True)
        passed = 0
        failed = []

        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            for idx, res in enumerate(pool.map(compile_and_run_one, tasks), 1):
                ok, pid, ap_id, kind, msg = res
                if ok:
                    passed += 1
                else:
                    failed.append((pid, ap_id, kind, msg))
                if idx % 30 == 0 or idx == len(tasks):
                    print(f"  Progress: {idx}/{len(tasks)} (passed={passed}, failed={len(failed)})", flush=True)

    print(f"C++ Verification DONE: {passed} passed, {len(failed)} failed, {skipped} pending skipped.", flush=True)
    for item in failed[:10]:
        print("FAIL:", item[0], item[1], item[2], "\n", item[3][:300], flush=True)
    return 0 if not failed else 1


if __name__ == "__main__":
    s = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    e = int(sys.argv[2]) if len(sys.argv) > 2 else 432
    raise SystemExit(verify_range(s, e))
