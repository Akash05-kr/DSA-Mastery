# DSA Mastery – A2Z Interview Preparation

A complete, self-contained **Next.js + TypeScript + Tailwind CSS** DSA interview preparation platform covering all **432 topics and problems across 17 chapters** (`#1–#432`, 1,951 source pages), complete with verified C++17 solutions (`g++ 16.2.0`), interactive step-by-step dry runs, domain-specific visualizers, live C++ code execution, spaced-repetition flashcards, interview mode, and source discrepancy logs.

## Coverage Summary
- **Total Syllabus Entries**: **432** across **17 Topics** (`0` pending)
  - **Migrated (`#1–#86`)**: 86 entries (preserved structured modules & verified C++17 code from `source/files.zip`)
  - **Newly Created (`#87–#432`)**: 346 entries spanning Binary Search (`#87–#98`), Strings, Linked Lists, Recursion, Bit Manipulation, Stack & Queues, Sliding Window & Two Pointers, Heaps, Greedy Algorithms, Binary Trees, Binary Search Trees, Graphs, Dynamic Programming, and Tries
- **Source Corrections Logged**: Documented in [`reports/corrections.md`](reports/corrections.md) and inside individual problem `corrections` arrays.
- **Topic Coverage Report**: Tracked in [`reports/coverage.md`](reports/coverage.md) and [`CONTENT_PROGRESS.json`](CONTENT_PROGRESS.json).

## Key Platform Features
- **Interactive Problem Renderer**: Dual **Level 1 (Beginner)** and **Level 2 (Interview Depth)** view toggle, complexity comparison tables, STL notes, edge cases, and common mistakes.
- **Step-by-Step Dry Run Player**: Play, pause, step forward/backward through variable state tables and intermediate transitions.
- **Monaco C++17 Playground (`/api/execute`)**: Compile and run editable C++17 snippets locally via GCC (`g++ -std=c++17`).
- **Complete DSA Sheet & Fuzzy Search (`Ctrl+K`)**: Filterable/sortable 432-problem table plus MiniSearch instant lookup.
- **Revision, Flashcards & Interview Mode**: 36 cross-topic flashcards with spaced-repetition intervals, quick revision sheets, and timed hint-progressive practice.
- **12+ Domain Visualizers**: Interactive step visuals for arrays, binary search, linked lists, stacks/queues, recursion, trees, graphs, heaps, DP tables, tries, bit operations, and tables.

## Getting Started

```bash
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

## Verification & Quality Scripts

```bash
# 1. Validate 432-entry inventory, topics, and problem JSONs
npm run validate

# 2. Typecheck, ESLint, Vitest (validates all 432 ProblemDocumentSchema JSONs)
npm run typecheck
npm run lint
npm run test

# 3. Compile and execute every C++17 approach (#1-#432) with -std=c++17 -O1 -Wall -Wextra -pedantic
python scripts/verify_cpp.py 1 432

# 4. Production build
npm run build
```
