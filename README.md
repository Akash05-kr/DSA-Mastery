# DSA Mastery

**An interactive A-to-Z C++17 Data Structures & Algorithms interview prep workspace.**

**Live App:** [dsamastery.up.railway.app](https://dsamastery.up.railway.app)

DSA Mastery brings together **432 structured problems across 17 chapters**, verified C++17 solutions (`g++`), step-by-step dry-run players, interactive algorithm visualizers, timed interview practice, spaced-repetition flashcards, and an optional AI Socratic coach — all in a distraction-free, warm editorial interface with Paper Light and Midnight Navy Dark editions.

---

## What You Can Do

### Browse & Learn Freely
Anyone can open the site and start learning right away — no upfront signup wall:
- **Two-Level Walkthroughs:** Switch between a quick 2-minute **Revision Brief** (pattern, key insight, optimal complexity) and a deep **Interview Walkthrough** (problem breakdown, intuition, brute-to-optimal trade-offs, edge cases, and common traps).
- **Verified C++17 Code + Live Execution:** Toggle between clean interview functions and runnable full programs with custom `stdin`, line-by-line notes, and real `g++ -std=c++17` compilation & runtime timing in the **Playground** and **Interview Mode**.
- **Interactive Dry-Run Player:** Step forward/backward or auto-play through execution variable tables (`0.5x`, `1x`, `2x`) to watch pointers, DP states, and arrays evolve in real time.
- **13 Algorithm Visualizers:** Experiment with custom inputs across arrays, sorting, binary search, linked lists, recursion trees, monotonic stacks/queues, binary trees, graphs, heaps, DP tables, tries, bit operations, and asymptotic growth curves.
- **Pattern Library & STL Reference:** Spot underlying problem patterns quickly from constraint clues, and search C++17 STL containers, algorithms, and reusable templates.
- **Instant Global Search (`Ctrl+K`):** Jump directly to any problem by title, `#ID`, topic, pattern, or source page.

### Simple Sign-In Before Submitting & Saving
When you are ready to **run/submit C++ code**, mark problems **Solved**, rate confidence, or save personal notes:
1. Enter your **Name** and **Phone Number** in the 1-step verification modal.
2. Confirm the **6-digit OTP** (delivered via Twilio SMS or instant fallback verification).
3. Your solved progress, submission history, bookmarks, study streak, daily goal, target track, and personal notes save automatically across sessions and personalize your dashboard.

---

## Curriculum Overview

| # | Chapter | Topics |
|---|---|---|
| 01 | Basics, Mathematics & Hashing | Complexity, math fundamentals, recursion intro, hashing |
| 02 | Sorting Techniques | Selection, bubble, insertion, merge, quick sort |
| 03 | Arrays | Two pointers, prefix sums, Kadane's, intervals, matrices |
| 04 | Binary Search | 1D/2D search space, rotated arrays, binary search on answers |
| 05 | Strings | Anagrams, palindromes, sliding character frequency, parsing |
| 06 | Linked Lists | Fast/slow pointers, reversals, DLLs, deep copy, LRU cache |
| 07 | Recursion & Backtracking | Subsets, permutations, N-Queens, Sudoku solver, M-coloring |
| 08 | Bit Manipulation | Bit masks, power set, XOR properties, primes & sieves |
| 09 | Stacks & Queues | Monotonic stack, next greater element, sliding window max, LFU/LRU |
| 10 | Sliding Window & Two Pointers | Variable/fixed windows, substring frequency constraints |
| 11 | Heaps & Priority Queues | Top-K, merge K sorted lists, median in stream, task scheduler |
| 12 | Greedy Algorithms | Activity selection, jump game, fractional knapsack, Huffman/intervals |
| 13 | Binary Trees | Traversals, views, LCA, Morris traversal, serialize/deserialize |
| 14 | Binary Search Trees | Search, validate, recover BST, Kth smallest, BST iterator |
| 15 | Graphs | BFS/DFS, topological sort, Dijkstra, Bellman-Ford, Floyd-Warshall, DSU, MST |
| 16 | Dynamic Programming | 1D/2D DP, grids, subsequences, LIS, stocks, partitions, MCM, rectangles |
| 17 | Tries | Prefix trees, distinct substrings, maximum XOR queries |

Across the curriculum: **432 problems** · **747 C++17 implementations** · **801 dry-run traces** · **36 active-recall flashcards** · **14 C++ templates**.

---

## Tech Stack

- **Framework:** Next.js 15 (App Router, React 19, TypeScript)
- **Styling & UI:** Tailwind CSS v4, Lucide Icons, Recharts, Editorial Typography (`Barlow Condensed`, `Newsreader`, `DM Mono`)
- **Code Editor & Search:** Monaco Editor (`@monaco-editor/react`), MiniSearch (`Ctrl+K`), Zustand persistence
- **Backend APIs:** Node runtime routes for `g++ -std=c++17` execution (`/api/execute`), HMAC-signed OTP & session cookies (`/api/auth/*`), user progress sync (`/api/user/progress`), OpenAI-compatible AI hints (`/api/ai-hint`), and healthcheck (`/api/health`)

---

## Running Locally

### Prerequisites
- **Node.js 20+** and `npm`
- **GCC / `g++`** on `PATH` (for live C++17 compilation in Playground & Interview Mode)

### Setup

```bash
git clone https://github.com/Akash05-kr/DSA-Mastery.git
cd DSA-Mastery
npm install
cp .env.example .env.local
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

> **Note:** On a local setup with `.env.local` left blank, browsing, built-in progressive nudges, C++17 execution (with `g++` installed), and instant demo OTP login all work out of the box.

---

## Environment Variables

See [`.env.example`](.env.example) for the complete template:

| Variable | Required | Purpose |
|---|---|---|
| `AUTH_SECRET` | Production | Random 32+ char secret for signing OTP & session cookies |
| `CPP_COMPILER_PATH` | Optional | Path to C++ compiler binary (defaults to `g++`) |
| `CPP_EXECUTION_ENABLED` | Optional | Set `false` to disable local C++ execution |
| `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM_NUMBER` | Optional | Send real 6-digit SMS OTPs via Twilio |
| `OTP_WEBHOOK_URL`, `OTP_WEBHOOK_SECRET` | Optional | Custom SMS/WhatsApp OTP webhook alternative |
| `OTP_DEMO_DISABLED` | Optional | Set `true` in production once SMS is upgraded to disallow demo OTP fallback |
| `USER_DATA_DIR` | Optional | Directory for persisted user JSON profiles (defaults to `.data/users`) |
| `UPSTASH_REDIS_REST_URL`, `UPSTASH_REDIS_REST_TOKEN` | Optional | Use Upstash Redis instead of filesystem persistence (ideal for serverless) |
| `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY` | Optional | Use Supabase table `dsa_users` instead of filesystem persistence |
| `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` | Optional | Enable live AI responses in the Doubt-Solver & Hint Coach |

---

## Deployment

### Railway (Recommended — Includes Live `g++` + Persistent Storage)
The repository includes [`Dockerfile`](Dockerfile) and [`railway.toml`](railway.toml) pre-configured with Node 20, Alpine `g++` + `libstdc++`, persistent volume path `/app/.data/users`, and healthcheck `/api/health`:

1. Create a Railway project from GitHub (`Akash05-kr/DSA-Mastery`).
2. Attach a persistent volume mounted at `/app/.data`.
3. Add `AUTH_SECRET` (plus optional Twilio SMS and `LLM_API_KEY` variables).
4. Generate a public domain under **Settings → Networking**.

### Vercel
1. Import `Akash05-kr/DSA-Mastery` into [Vercel](https://vercel.com/new).
2. Add `AUTH_SECRET` and connect **Upstash Redis** (or **Supabase**) for persistent user progress across serverless invocations.
3. Optionally configure `JUDGE0_API_URL` / `JUDGE0_API_KEY` for remote C++ execution and `LLM_API_KEY` for the AI coach.

---

## Scripts

```bash
npm run dev        # Start development server
npm run build      # Build production app (470 routes)
npm run start      # Start production server
npm run test       # Run Vitest unit & content schema suite
npm run validate   # Verify syllabus inventory, topics, and problem JSONs
npm run typecheck  # TypeScript check
npm run lint       # ESLint check
```
