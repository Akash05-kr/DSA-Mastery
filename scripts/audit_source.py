import sys
import json
from collections import Counter

HANDBOOK_DIR = r"c:\Users\akash\OneDrive\Desktop\Project\DSA-Mastery\source\extracted\Vol07_Source\handbook"
INV_PATH = r"c:\Users\akash\OneDrive\Desktop\Project\DSA-Mastery\source\extracted\Phase1_Inventory.json"

sys.path.insert(0, HANDBOOK_DIR)

mods = [
    "c1_math", "c2_recursion", "c3_hashing", "c4_sorting",
    "c5_arrays1", "c6_arrays2", "c7_arrays3", "c8_arrays4",
    "c9_bs1", "c10_bs2"
]

probs = []
for m in mods:
    probs.extend(__import__("content." + m, fromlist=["PROBLEMS"]).PROBLEMS)

corr_count = sum(len(p.corrections or []) for p in probs)
src_ap = sum(1 for p in probs for a in p.approaches if a.src)
sup_ap = sum(1 for p in probs for a in p.approaches if not a.src)
print(f"Problems 1..86: {len(probs)}, Approaches: {src_ap + sup_ap} (source: {src_ap}, supplementary: {sup_ap}), Corrections: {corr_count}")

inv = json.load(open(INV_PATH, encoding="utf-8"))
anoms = [e for e in inv if e.get("flag")]
print(f"Inventory anomalies ({len(anoms)}):")
for a in anoms:
    print(f"  #{a['gid']} (p.{a['p_start']}) {a['title']}: {a['flag']}")

# Print chapter breakdown from inventory
chapters_order = []
seen = set()
for e in inv:
    ch = e["chapter"]
    if ch not in seen:
        seen.add(ch)
        chapters_order.append(ch)

print("\nChapters in exact source order:")
for ch in chapters_order:
    items = [e for e in inv if e["chapter"] == ch]
    migrated = sum(1 for e in items if e["gid"] <= 86)
    p_min = min(e["p_start"] for e in items)
    p_max = max(e["p_end"] for e in items)
    theory = sum(1 for e in items if e["kind"] != "Problem")
    print(f"  {ch}: {len(items)} entries (#{items[0]['gid']}-#{items[-1]['gid']}, pp. {p_min}-{p_max}, theory={theory}, migrated={migrated})")
