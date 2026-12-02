# DSA Mastery – A2Z Interview Preparation: Implementation Plan

## Objective
Build a complete, production-quality, interactive DSA learning, visualization, and C++17 interview revision platform (**DSA Mastery – A2Z Interview Preparation**) covering all 432 syllabus entries from the uploaded Striver A2Z Full Notes PDF (1,951 pages), reusing and migrating the 86 already completed structured entries (#1–#86, 195 verified C++17 approaches) from `source/files.zip` (`Striver_A2Z_Handbook_Source_Vol07.zip`), and completing the remaining 346 entries (#87–#432) topic by topic.

## Verified Source Baseline
- **Primary PDF**: `source/Striver A2Z Full Notes - all approaches included, Prepared by Vinay kajla IG- Vinay.Kajla_.pdf` (1,951 pages).
- **Inventory**: `Phase1_Inventory.json` — 432 entries across 17 chapters (420 Problem entries + 12 Theory/Intro entries), covering every content page (remaining 16 pages are chapter title dividers).
- **Reusable Structured Content**: `handbook/content/c1_math.py` through `c10_bs2.py` — 86 entries (#1–#86), 195 approaches (163 source-based, 32 supplementary), 195 `.cpp` files in `handbook/cpp/`, 176 source corrections documented in `Coverage_Report_Vol01.md`–`Vol07.md`.
- **First Unfinished Problem**: `#87 – 21. Aggressive Cows` (Binary Search, source pp. 265–267).

## Technology Stack
- **Framework**: Next.js (App Router) + React + TypeScript (strict mode)
- **Styling & UI**: Tailwind CSS v4 + clean GitHub-dark-first design tokens + Light mode toggle + Lucide React + Framer Motion
- **Code & Search**: Monaco Editor (`@monaco-editor/react`, lazy-loaded), Shiki / custom C++17 syntax highlighter, MiniSearch (`minisearch`) for fast Ctrl+K / Cmd+K global search
- **Visualization & Analytics**: Reusable SVG/HTML step-by-step visualization engine (Arrays, Sorting bars, Binary Search pointers, Linked List nodes, Recursion tree/stack, Stack/Queue, Trees/BST, Graphs, DP table, Heaps, Tries, Bit Manipulation) + Recharts for dashboard & complexity growth analytics
- **Validation & State**: Zod schema validation for all JSON content, Zustand + `localStorage` versioned store for local-first personal learning progress, spaced repetition, bookmarks, flashcards, and notes
- **C++ Execution**: Real sandboxed local `g++ -std=c++17` runner via `/api/execute` (with strict timeout, memory/output bounds, temp-dir cleanup, and rate limiting), plus optional Judge0 endpoint support and graceful disabled state when no compiler is available in serverless deployment.

## Architecture Overview
```
DSA-Mastery/
├── src/
│   ├── app/
│   │   ├── page.tsx                  # Redirect/Dashboard home
│   │   ├── dashboard/                # Real stats, streak, weak topics, continue learning
│   │   ├── sheet/                    # Complete 432-entry filterable/sortable DSA Sheet
│   │   ├── topics/[topic]/           # Topic overview, subtopics, pattern guide
│   │   ├── problems/[topic]/[slug]/  # Dedicated problem page (Level 1 + Level 2 + Dry Run + Visualizer)
│   │   ├── patterns/                 # Pattern Recognition Library (25+ patterns + templates)
│   │   ├── revision/                 # Quick Revision Mode + Flashcards (SM-2/interval recall)
│   │   ├── visualizers/              # Interactive Algorithm Visualizers Lab (custom input)
│   │   ├── playground/               # Split-screen Monaco C++17 Playground + test cases
│   │   ├── interview/                # Timed Interview Mode + Progressive Hints
│   │   ├── bookmarks/                # Bookmarked problems & Revision Queue
│   │   ├── cheatsheets/              # Searchable C++ STL Reference + Templates + Cheat Sheets
│   │   ├── coverage/                 # Live data-driven Content Coverage & Corrections Report
│   │   └── settings/                 # Theme, export/import JSON, backup/restore, reset
│   ├── content/
│   │   ├── inventory.json            # 432-entry master index (lightweight)
│   │   ├── topics.json               # 17 chapters metadata + pattern guides
│   │   ├── patterns.json             # 25+ DSA patterns
│   │   ├── stl-reference.json        # C++17 STL containers & algorithms
│   │   ├── templates.json            # Reusable C++17 templates & cheat sheets
│   │   ├── flashcards.json           # Active-recall flashcards
│   │   └── problems/p001.json..p432.json # Per-problem full content files
├── scripts/
│   ├── audit_source.py               # Inventory & PDF verification
│   ├── migrate_existing.py           # Migrate #1-#86 from Python modules & cpp/ to JSON
│   ├── extract_pdf_batch.py          # Extract PDF pages by problem ID/chapter
│   ├── validate_content.mjs          # Zod + link + completeness validation
│   └── verify_cpp.py                 # Compile & run C++17 solutions with g++ -std=c++17
├── cpp/                              # Verified standalone C++17 programs
├── reports/                          # Source analysis, coverage, corrections
└── tests/                            # Unit & integration tests
```

## Phased Delivery Plan
1. **Phase 1 (Complete)**: Source & PDF audit, environment setup (Python 3.12, PyMuPDF, GCC 16.2.0, Node 24), persistent trackers.
2. **Phase 2**: Scaffold Next.js App Router application, core UI shell (Header, collapsible Left Syllabus Sidebar, Sticky Right TOC, Mobile Drawers, Ctrl+K Search, Theme Toggle), TypeScript/Zod content schemas, Zustand local-first store, and all core routes.
3. **Phase 3**: Automated migration of all 86 completed entries (#1–#86, 195 approaches, dry runs, corrections, C++17 code) + schema & C++ verification.
4. **Phase 4**: Reusable Interactive Dry-Run Step Player, Topic-Specific Algorithm Visualizers with custom input, Monaco C++17 Playground with sandboxed g++ execution, Flashcards & Spaced Repetition, Interview Mode, and Coverage dashboard.
5. **Phase 5**: Topic-by-topic educational content generation & C++17 verification for #87–#432 (Binary Search #87–#98, Strings, Linked List, Recursion, Bit Manipulation, Stack & Queues, Sliding Window, Heaps, Greedy, Binary Trees, BST, Graphs, DP, Tries).
6. **Phase 6**: Pattern Library, STL Reference, Cheat Sheets, and Flashcards enrichment across all 17 chapters.
7. **Phase 7**: Full schema validation, C++ compilation/execution suite, unit/integration tests, and production `npm run build` verification.
