import json
import sys
from pathlib import Path
import pymupdf

ROOT = Path(r"c:\Users\akash\OneDrive\Desktop\Project\DSA-Mastery")
PDF_PATH = ROOT / "source" / "Striver A2Z Full Notes - all approaches included, Prepared by Vinay kajla IG- Vinay.Kajla_.pdf"
INV_PATH = ROOT / "src" / "content" / "inventory.json"
OUT_DIR = ROOT / "source" / "extracted" / "batches"


def extract_range(start_id: int, end_id: int):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(str(PDF_PATH))
    inv = json.load(open(INV_PATH, encoding="utf-8"))
    items = [e for e in inv if start_id <= e["id"] <= end_id]

    chunks = []
    for e in items:
        chunks.append(f"================ #{e['id']} | {e['originalTitle']} | pp. {e['sourcePageStart']}-{e['sourcePageEnd']} ================")
        for pno in range(e["sourcePageStart"], e["sourcePageEnd"] + 1):
            if 1 <= pno <= len(doc):
                chunks.append(f"--- PAGE {pno} ---")
                chunks.append(doc[pno - 1].get_text("text").strip())
        chunks.append("")

    out_file = OUT_DIR / f"batch_{start_id:03d}_{end_id:03d}.txt"
    out_file.write_text("\n".join(chunks), encoding="utf-8")
    print(f"Extracted #{start_id}-#{end_id} ({len(items)} entries) to {out_file} ({out_file.stat().st_size} bytes)")


if __name__ == "__main__":
    s = int(sys.argv[1])
    e = int(sys.argv[2])
    extract_range(s, e)
