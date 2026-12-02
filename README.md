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

## Public Login, Data Persistence & Deployment

The platform is **open for public browsing** (problems, dry runs, flashcards, pattern guides, and AI hints) and asks learners for a **1-step Name + Phone + 6-digit OTP verification** before submitting code or saving progress, personalizing the dashboard and syncing their solved status, notes, confidence ratings, and submission runs.

### Option A: Deploy with Live `g++` + Persistent Storage (Recommended — Railway)
Using the included [`Dockerfile`](Dockerfile), [`railway.toml`](railway.toml), and `/api/health`, your public site deploys on Railway with **native `g++` (C++17 execution)** AND **persistent JSON user storage** without needing external databases:
1. Create a new project in [Railway](https://railway.app/new) from GitHub repo **`Akash05-kr/DSA-Mastery`** (`railway.toml` configures the Dockerfile builder and `/api/health` check automatically).
2. Add a persistent volume mounted at `/app/.data` so saved user accounts & progress survive redeploys.
3. Add environment variable `AUTH_SECRET` (any 32+ char random string).
4. Optional env vars: `LLM_API_KEY` / `LLM_BASE_URL` / `LLM_MODEL` for AI hints, and `TWILIO_*` or `OTP_WEBHOOK_URL` for live SMS OTPs (without Twilio/Webhook, Instant Demo OTP works automatically so anyone can sign in).
5. In Railway **Settings → Networking**, click **Generate Domain** to publish your public HTTPS URL.

### Option B: Deploy to Vercel (Global CDN)
1. Import `Akash05-kr/DSA-Mastery` in [Vercel](https://vercel.com/new) and click **Deploy**.
2. Set **`AUTH_SECRET`** in Project Settings → Environment Variables.
3. Add **Upstash Redis** (`UPSTASH_REDIS_REST_URL`, `UPSTASH_REDIS_REST_TOKEN`) from Vercel Integrations (free tier) so user progress persists across serverless invocations.
4. Optionally add `JUDGE0_API_URL` + `JUDGE0_API_KEY` (if you want live remote C++ execution on serverless Vercel), `LLM_API_KEY` for AI hints, and `TWILIO_*` / `OTP_WEBHOOK_URL` for SMS OTP.
