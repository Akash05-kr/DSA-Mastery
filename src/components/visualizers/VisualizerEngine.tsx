"use client";

import React, { useEffect, useMemo, useState } from "react";
import {
  ChevronLeft,
  ChevronRight,
  Pause,
  Play,
  RotateCcw,
} from "lucide-react";
import {
  CartesianGrid,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { EyebrowRule } from "@/components/ui/EditorialMarks";

type VisDomain =
  | "arrays"
  | "sorting"
  | "binary-search"
  | "linked-list"
  | "recursion"
  | "stack-queue"
  | "trees"
  | "graphs"
  | "dp"
  | "heaps"
  | "tries"
  | "bits"
  | "complexity";

interface VisStep {
  desc: string;
  data: Record<string, unknown>;
}

function parseIntList(raw: string, fallback: number[], maxLen = 14): number[] {
  const nums = raw
    .split(/[\s,]+/)
    .map((s) => Number(s.trim()))
    .filter((n) => Number.isFinite(n))
    .slice(0, maxLen);
  return nums.length ? nums : fallback;
}

function genSortingSteps(
  input: number[],
  algo: "bubble" | "selection" | "insertion" | "quick"
): VisStep[] {
  const a = [...input];
  const n = a.length;
  const steps: VisStep[] = [
    { desc: `Initial array (${algo} sort)`, data: { arr: [...a], cmp: [], sorted: [] } },
  ];
  const sorted: number[] = [];

  if (algo === "bubble") {
    for (let i = 0; i < n; i++) {
      let swapped = false;
      for (let j = 0; j < n - 1 - i; j++) {
        steps.push({
          desc: `Compare a[${j}]=${a[j]} and a[${j + 1}]=${a[j + 1]}`,
          data: { arr: [...a], cmp: [j, j + 1], sorted: [...sorted] },
        });
        if (a[j] > a[j + 1]) {
          [a[j], a[j + 1]] = [a[j + 1], a[j]];
          swapped = true;
          steps.push({
            desc: `Swap indices ${j} and ${j + 1}`,
            data: { arr: [...a], cmp: [j, j + 1], swap: true, sorted: [...sorted] },
          });
        }
      }
      sorted.push(n - 1 - i);
      if (!swapped) {
        for (let k = 0; k < n - 1 - i; k++) sorted.push(k);
        break;
      }
    }
  } else if (algo === "selection") {
    for (let i = 0; i < n; i++) {
      let minIdx = i;
      for (let j = i + 1; j < n; j++) {
        steps.push({
          desc: `Compare a[${j}]=${a[j]} with min a[${minIdx}]=${a[minIdx]}`,
          data: { arr: [...a], cmp: [j, minIdx], sorted: [...sorted] },
        });
        if (a[j] < a[minIdx]) minIdx = j;
      }
      if (minIdx !== i) {
        [a[i], a[minIdx]] = [a[minIdx], a[i]];
        steps.push({
          desc: `Place minimum ${a[i]} at index ${i}`,
          data: { arr: [...a], cmp: [i, minIdx], swap: true, sorted: [...sorted] },
        });
      }
      sorted.push(i);
    }
  } else if (algo === "insertion") {
    sorted.push(0);
    for (let i = 1; i < n; i++) {
      const key = a[i];
      let j = i - 1;
      steps.push({
        desc: `Insert key a[${i}]=${key} into sorted prefix [0..${i - 1}]`,
        data: { arr: [...a], cmp: [i], sorted: [...sorted] },
      });
      while (j >= 0 && a[j] > key) {
        a[j + 1] = a[j];
        steps.push({
          desc: `Shift a[${j}]=${a[j]} right`,
          data: { arr: [...a], cmp: [j, j + 1], sorted: [...sorted] },
        });
        j--;
      }
      a[j + 1] = key;
      sorted.push(i);
    }
  } else {
    function qsort(lo: number, hi: number) {
      if (lo >= hi) {
        if (lo === hi) sorted.push(lo);
        return;
      }
      const pivot = a[hi];
      let i = lo;
      for (let j = lo; j < hi; j++) {
        steps.push({
          desc: `Partition [${lo}..${hi}], pivot=${pivot}: test a[${j}]=${a[j]}`,
          data: { arr: [...a], cmp: [j, hi], pivot: hi, sorted: [...sorted] },
        });
        if (a[j] <= pivot) {
          [a[i], a[j]] = [a[j], a[i]];
          i++;
        }
      }
      [a[i], a[hi]] = [a[hi], a[i]];
      sorted.push(i);
      steps.push({
        desc: `Pivot ${pivot} settled at index ${i}`,
        data: { arr: [...a], cmp: [i], pivot: i, sorted: [...sorted] },
      });
      qsort(lo, i - 1);
      qsort(i + 1, hi);
    }
    qsort(0, n - 1);
  }

  steps.push({
    desc: `Sorting complete: [${a.join(", ")}]`,
    data: { arr: [...a], cmp: [], sorted: Array.from({ length: n }, (_, i) => i) },
  });
  return steps;
}

function genBinarySearchSteps(raw: number[], target: number): VisStep[] {
  const a = [...raw].sort((x, y) => x - y);
  const steps: VisStep[] = [];
  let lo = 0;
  let hi = a.length - 1;
  while (lo <= hi) {
    const mid = Math.floor(lo + (hi - lo) / 2);
    steps.push({
      desc: `Search [${lo}..${hi}], mid=${mid} (a[mid]=${a[mid]}) vs target=${target}`,
      data: { arr: a, lo, hi, mid, found: a[mid] === target ? mid : -1 },
    });
    if (a[mid] === target) {
      steps.push({
        desc: `Found target ${target} at index ${mid}!`,
        data: { arr: a, lo, hi, mid, found: mid },
      });
      return steps;
    }
    if (a[mid] < target) lo = mid + 1;
    else hi = mid - 1;
  }
  steps.push({
    desc: `Target ${target} not found (lo=${lo} > hi=${hi}).`,
    data: { arr: a, lo, hi, mid: -1, found: -1 },
  });
  return steps;
}

function genSlidingWindowSteps(a: number[], k: number): VisStep[] {
  const steps: VisStep[] = [];
  let left = 0;
  let sum = 0;
  let best = 0;
  for (let right = 0; right < a.length; right++) {
    sum += a[right];
    steps.push({
      desc: `Expand right=${right} (add ${a[right]}), window sum = ${sum}`,
      data: { arr: a, left, right, sum, best },
    });
    while (left <= right && sum > k) {
      sum -= a[left];
      steps.push({
        desc: `Sum > ${k}, shrink left=${left} (remove ${a[left]}), new sum = ${sum}`,
        data: { arr: a, left: left + 1, right, sum, best },
      });
      left++;
    }
    if (sum === k) {
      best = Math.max(best, right - left + 1);
      steps.push({
        desc: `Window [${left}..${right}] sums to ${k}! Best length = ${best}`,
        data: { arr: a, left, right, sum, best, hit: true },
      });
    }
  }
  return steps;
}

export function VisualizerEngine() {
  const [domain, setDomain] = useState<VisDomain>("arrays");
  const [stepIdx, setStepIdx] = useState(0);
  const [playing, setPlaying] = useState(false);

  // Domain-specific custom inputs
  const [arrInput, setArrInput] = useState("1, 2, 3, 1, 1, 1, 1, 4, 2, 3");
  const [targetInput, setTargetInput] = useState("3");
  const [sortAlgo, setSortAlgo] = useState<"bubble" | "selection" | "insertion" | "quick">("bubble");
  const [bsInput, setBsInput] = useState("2, 5, 8, 12, 16, 23, 38, 56, 72, 91");
  const [bsTarget, setBsTarget] = useState("23");
  const [fibN, setFibN] = useState(5);
  const [bitA, setBitA] = useState(29);
  const [bitB, setBitB] = useState(15);
  const [bitOp, setBitOp] = useState<"AND" | "OR" | "XOR" | "LSHIFT" | "RSHIFT">("XOR");
  const [stackInput, setStackInput] = useState("4, 5, 2, 10, 8");
  const [treeMode, setTreeMode] = useState<"inorder" | "preorder" | "postorder" | "bfs">("inorder");
  const [graphMode, setGraphMode] = useState<"bfs" | "dfs">("bfs");
  const [trieWord, setTrieWord] = useState("apple, app, bat");
  const [growthN, setGrowthN] = useState(16);

  // Build steps for current domain
  const steps: VisStep[] = useMemo(() => {
    if (domain === "arrays") {
      const a = parseIntList(arrInput, [1, 2, 3, 1, 1, 1, 4, 2, 3]);
      const k = Number(targetInput) || 3;
      return genSlidingWindowSteps(a, k);
    }
    if (domain === "sorting") {
      const a = parseIntList(arrInput, [64, 34, 25, 12, 22, 11, 90], 12);
      return genSortingSteps(a, sortAlgo);
    }
    if (domain === "binary-search") {
      const a = parseIntList(bsInput, [2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 14);
      const t = Number(bsTarget) || 23;
      return genBinarySearchSteps(a, t);
    }
    if (domain === "linked-list") {
      const nodes = parseIntList(arrInput, [10, 20, 30, 40, 50], 8);
      const out: VisStep[] = [];
      for (let i = 0; i <= nodes.length; i++) {
        out.push({
          desc:
            i === nodes.length
              ? `Reversal complete: head -> ${[...nodes].reverse().join(" -> ")} -> NULL`
              : `Reverse link at node[${i}]=${nodes[i]} (prev=${i === 0 ? "NULL" : nodes[i - 1]})`,
          data: { nodes, revCount: i },
        });
      }
      return out;
    }
    if (domain === "recursion") {
      const n = Math.max(1, Math.min(6, fibN));
      const out: VisStep[] = [];
      const stack: string[] = [];
      function fib(k: number): number {
        stack.push(`fib(${k})`);
        out.push({
          desc: `Call fib(${k}) — stack depth ${stack.length}`,
          data: { stack: [...stack], k, phase: "call" },
        });
        if (k <= 1) {
          out.push({
            desc: `Base case fib(${k}) returns ${k}`,
            data: { stack: [...stack], k, ret: k, phase: "return" },
          });
          stack.pop();
          return k;
        }
        const res = fib(k - 1) + fib(k - 2);
        out.push({
          desc: `Return fib(${k}) = ${res}`,
          data: { stack: [...stack], k, ret: res, phase: "return" },
        });
        stack.pop();
        return res;
      }
      fib(n);
      return out;
    }
    if (domain === "stack-queue") {
      const a = parseIntList(stackInput, [4, 5, 2, 10, 8], 10);
      const st: number[] = [];
      const out: VisStep[] = [];
      for (let i = a.length - 1; i >= 0; i--) {
        while (st.length && st[st.length - 1] <= a[i]) {
          const popped = st.pop();
          out.push({
            desc: `Pop ${popped} (<= ${a[i]}) from monotonic stack`,
            data: { arr: a, idx: i, stack: [...st], nge: st[st.length - 1] ?? -1 },
          });
        }
        const nge = st.length ? st[st.length - 1] : -1;
        out.push({
          desc: `Next Greater for a[${i}]=${a[i]} is ${nge}; push ${a[i]}`,
          data: { arr: a, idx: i, stack: [...st, a[i]], nge },
        });
        st.push(a[i]);
      }
      return out;
    }
    if (domain === "trees") {
      // Fixed clean 7-node BST/tree [10, 5, 15, 2, 7, 12, 20]
      const nodes = [10, 5, 15, 2, 7, 12, 20];
      const order: number[] = [];
      const out: VisStep[] = [];
      function visit(i: number) {
        if (i >= nodes.length) return;
        if (treeMode === "preorder") {
          order.push(nodes[i]);
          out.push({ desc: `Preorder visit ${nodes[i]}`, data: { active: i, order: [...order] } });
        }
        visit(2 * i + 1);
        if (treeMode === "inorder") {
          order.push(nodes[i]);
          out.push({ desc: `Inorder visit ${nodes[i]}`, data: { active: i, order: [...order] } });
        }
        visit(2 * i + 2);
        if (treeMode === "postorder") {
          order.push(nodes[i]);
          out.push({ desc: `Postorder visit ${nodes[i]}`, data: { active: i, order: [...order] } });
        }
      }
      if (treeMode === "bfs") {
        const q = [0];
        while (q.length) {
          const cur = q.shift()!;
          order.push(nodes[cur]);
          out.push({ desc: `BFS dequeue ${nodes[cur]}`, data: { active: cur, order: [...order] } });
          if (2 * cur + 1 < nodes.length) q.push(2 * cur + 1);
          if (2 * cur + 2 < nodes.length) q.push(2 * cur + 2);
        }
      } else {
        visit(0);
      }
      return out;
    }
    if (domain === "graphs") {
      const adj: Record<number, number[]> = {
        0: [1, 2],
        1: [0, 3, 4],
        2: [0, 4],
        3: [1, 5],
        4: [1, 2, 5],
        5: [3, 4],
      };
      const out: VisStep[] = [];
      const visited = new Set<number>();
      const order: number[] = [];
      if (graphMode === "bfs") {
        const q = [0];
        visited.add(0);
        while (q.length) {
          const u = q.shift()!;
          order.push(u);
          out.push({
            desc: `BFS pop node ${u}, explore neighbors [${adj[u].join(", ")}]`,
            data: { active: u, visited: Array.from(visited), frontier: [...q], order: [...order] },
          });
          for (const v of adj[u]) {
            if (!visited.has(v)) {
              visited.add(v);
              q.push(v);
            }
          }
        }
      } else {
        function dfs(u: number) {
          visited.add(u);
          order.push(u);
          out.push({
            desc: `DFS visit node ${u}`,
            data: { active: u, visited: Array.from(visited), frontier: [], order: [...order] },
          });
          for (const v of adj[u]) {
            if (!visited.has(v)) dfs(v);
          }
        }
        dfs(0);
      }
      return out;
    }
    if (domain === "dp") {
      const n = 7;
      const dp = Array(n + 1).fill(0);
      dp[1] = 1;
      const out: VisStep[] = [
        { desc: "Base cases: dp[0] = 0, dp[1] = 1", data: { dp: [...dp], active: 1, deps: [0] } },
      ];
      for (let i = 2; i <= n; i++) {
        dp[i] = dp[i - 1] + dp[i - 2];
        out.push({
          desc: `dp[${i}] = dp[${i - 1}] (${dp[i - 1]}) + dp[${i - 2}] (${dp[i - 2]}) = ${dp[i]}`,
          data: { dp: [...dp], active: i, deps: [i - 1, i - 2] },
        });
      }
      return out;
    }
    if (domain === "heaps") {
      const vals = parseIntList(arrInput, [20, 15, 30, 5, 10, 25], 7);
      const heap: number[] = [];
      const out: VisStep[] = [];
      for (const v of vals) {
        heap.push(v);
        let idx = heap.length - 1;
        out.push({
          desc: `Insert ${v} at heap[${idx}]`,
          data: { heap: [...heap], active: idx },
        });
        while (idx > 0) {
          const p = Math.floor((idx - 1) / 2);
          if (heap[p] <= heap[idx]) break;
          [heap[p], heap[idx]] = [heap[idx], heap[p]];
          out.push({
            desc: `Sift up: swap child ${heap[p]} with parent ${heap[idx]}`,
            data: { heap: [...heap], active: p },
          });
          idx = p;
        }
      }
      return out;
    }
    if (domain === "tries") {
      const words = trieWord
        .split(",")
        .map((s) => s.trim().toLowerCase().replace(/[^a-z]/g, ""))
        .filter(Boolean)
        .slice(0, 6);
      const out: VisStep[] = [];
      const inserted: string[] = [];
      for (const w of words) {
        inserted.push(w);
        out.push({
          desc: `Insert "${w}" character-by-character and mark end-of-word on '${w[w.length - 1]}'`,
          data: { words: [...inserted], current: w },
        });
      }
      return out.length ? out : [{ desc: "Enter comma-separated words", data: { words: [], current: "" } }];
    }
    if (domain === "bits") {
      const res =
        bitOp === "AND"
          ? bitA & bitB
          : bitOp === "OR"
            ? bitA | bitB
            : bitOp === "XOR"
              ? bitA ^ bitB
              : bitOp === "LSHIFT"
                ? bitA << (bitB & 7)
                : bitA >> (bitB & 7);
      return [
        {
          desc: `${bitA} ${bitOp} ${bitB} = ${res}`,
          data: { bitA, bitB, res, bitOp },
        },
      ];
    }
    return [{ desc: "Complexity comparison chart", data: {} }];
  }, [
    domain,
    arrInput,
    targetInput,
    sortAlgo,
    bsInput,
    bsTarget,
    fibN,
    bitA,
    bitB,
    bitOp,
    stackInput,
    treeMode,
    graphMode,
    trieWord,
  ]);

  useEffect(() => {
    setStepIdx(0);
    setPlaying(false);
  }, [domain, sortAlgo, treeMode, graphMode]);

  useEffect(() => {
    if (!playing || steps.length <= 1) return;
    const t = setInterval(() => {
      setStepIdx((p) => {
        if (p + 1 >= steps.length) {
          setPlaying(false);
          return p;
        }
        return p + 1;
      });
    }, 850);
    return () => clearInterval(t);
  }, [playing, steps.length]);

  const current = steps[Math.min(stepIdx, Math.max(0, steps.length - 1))];

  const complexityData = useMemo(() => {
    const pts = [];
    const maxN = Math.max(4, growthN);
    const step = Math.max(1, Math.floor(maxN / 8));
    for (let n = 1; n <= maxN; n += step) {
      pts.push({
        n,
        "O(1)": 1,
        "O(log N)": Number(Math.log2(n).toFixed(2)),
        "O(N)": n,
        "O(N log N)": Number((n * Math.log2(n)).toFixed(1)),
        "O(N²)": n * n,
        "O(N³)": n * n * n,
        "O(2^N)": n <= 20 ? Math.pow(2, n) : null,
      });
    }
    return pts;
  }, [growthN]);

  const domains: { id: VisDomain; label: string }[] = [
    { id: "arrays", label: "Arrays & Window" },
    { id: "sorting", label: "Sorting Bars" },
    { id: "binary-search", label: "Binary Search" },
    { id: "linked-list", label: "Linked List" },
    { id: "recursion", label: "Recursion Stack" },
    { id: "stack-queue", label: "Monotonic Stack" },
    { id: "trees", label: "Trees (DFS/BFS)" },
    { id: "graphs", label: "Graphs (BFS/DFS)" },
    { id: "dp", label: "DP Table" },
    { id: "heaps", label: "Min Heap" },
    { id: "tries", label: "Trie Prefix" },
    { id: "bits", label: "Bit Manipulation" },
    { id: "complexity", label: "Complexity Growth" },
  ];

  return (
    <div className="mx-auto max-w-7xl px-4 sm:px-6 py-8 space-y-6">
      <EyebrowRule
        index="06"
        label="Interactive Lab"
        rightText="13 VISUALIZERS"
      />
      <div className="border-b-2 border-[var(--border-strong)] pb-4">
        <h1 className="font-display text-4xl font-extrabold uppercase tracking-tight">
          Algorithm Visualizers &amp; Complexity Lab
        </h1>
        <p className="text-xs text-[var(--text-secondary)] mt-1">
          Provide custom inputs and step through data structures, pointers,
          recursion frames, and asymptotic growth curves.
        </p>
      </div>

      {/* Domain Tabs */}
      <div className="flex flex-wrap gap-1.5">
        {domains.map((d) => (
          <button
            key={d.id}
            onClick={() => setDomain(d.id)}
            className={`rounded-[1px] border px-3 py-1.5 font-mono text-[11px] uppercase tracking-wider font-medium transition-colors ${
              domain === d.id
                ? "border-[var(--accent)] bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                : "border-[var(--border-subtle)] bg-[var(--bg-secondary)] text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
            }`}
          >
            {d.label}
          </button>
        ))}
      </div>

      {/* Controls & Custom Input */}
      <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-4 space-y-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="flex flex-wrap items-center gap-2 text-xs">
            {(domain === "arrays" || domain === "sorting" || domain === "linked-list" || domain === "heaps") && (
              <label className="flex items-center gap-2">
                <span className="text-[var(--text-secondary)]">Array:</span>
                <input
                  value={arrInput}
                  onChange={(e) => setArrInput(e.target.value)}
                  className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono text-xs w-56"
                />
              </label>
            )}
            {domain === "arrays" && (
              <label className="flex items-center gap-2">
                <span className="text-[var(--text-secondary)]">Target K:</span>
                <input
                  value={targetInput}
                  onChange={(e) => setTargetInput(e.target.value)}
                  className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 font-mono text-xs w-16"
                />
              </label>
            )}
            {domain === "sorting" && (
              <select
                value={sortAlgo}
                onChange={(e) => setSortAlgo(e.target.value as typeof sortAlgo)}
                className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 text-xs"
              >
                <option value="bubble">Bubble Sort</option>
                <option value="selection">Selection Sort</option>
                <option value="insertion">Insertion Sort</option>
                <option value="quick">Quick Sort</option>
              </select>
            )}
            {domain === "binary-search" && (
              <>
                <label className="flex items-center gap-2">
                  <span className="text-[var(--text-secondary)]">Sorted Array:</span>
                  <input
                    value={bsInput}
                    onChange={(e) => setBsInput(e.target.value)}
                    className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono text-xs w-56"
                  />
                </label>
                <label className="flex items-center gap-2">
                  <span className="text-[var(--text-secondary)]">Target:</span>
                  <input
                    value={bsTarget}
                    onChange={(e) => setBsTarget(e.target.value)}
                    className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 font-mono text-xs w-16"
                  />
                </label>
              </>
            )}
            {domain === "recursion" && (
              <label className="flex items-center gap-2">
                <span className="text-[var(--text-secondary)]">fib(N), N=1..6:</span>
                <input
                  type="number"
                  min={1}
                  max={6}
                  value={fibN}
                  onChange={(e) => setFibN(Number(e.target.value))}
                  className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 font-mono text-xs w-16"
                />
              </label>
            )}
            {domain === "stack-queue" && (
              <label className="flex items-center gap-2">
                <span className="text-[var(--text-secondary)]">Array (NGE):</span>
                <input
                  value={stackInput}
                  onChange={(e) => setStackInput(e.target.value)}
                  className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono text-xs w-48"
                />
              </label>
            )}
            {domain === "trees" && (
              <select
                value={treeMode}
                onChange={(e) => setTreeMode(e.target.value as typeof treeMode)}
                className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 text-xs"
              >
                <option value="inorder">Inorder DFS</option>
                <option value="preorder">Preorder DFS</option>
                <option value="postorder">Postorder DFS</option>
                <option value="bfs">Level Order BFS</option>
              </select>
            )}
            {domain === "graphs" && (
              <select
                value={graphMode}
                onChange={(e) => setGraphMode(e.target.value as typeof graphMode)}
                className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 text-xs"
              >
                <option value="bfs">BFS Traversal</option>
                <option value="dfs">DFS Traversal</option>
              </select>
            )}
            {domain === "tries" && (
              <label className="flex items-center gap-2">
                <span className="text-[var(--text-secondary)]">Words:</span>
                <input
                  value={trieWord}
                  onChange={(e) => setTrieWord(e.target.value)}
                  className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono text-xs w-56"
                />
              </label>
            )}
            {domain === "bits" && (
              <div className="flex flex-wrap items-center gap-2">
                <input
                  type="number"
                  value={bitA}
                  onChange={(e) => setBitA(Number(e.target.value))}
                  className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 font-mono text-xs w-20"
                />
                <select
                  value={bitOp}
                  onChange={(e) => setBitOp(e.target.value as typeof bitOp)}
                  className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 font-mono text-xs"
                >
                  <option value="AND">&amp; (AND)</option>
                  <option value="OR">| (OR)</option>
                  <option value="XOR">^ (XOR)</option>
                  <option value="LSHIFT">&lt;&lt; (Left Shift)</option>
                  <option value="RSHIFT">&gt;&gt; (Right Shift)</option>
                </select>
                <input
                  type="number"
                  value={bitB}
                  onChange={(e) => setBitB(Number(e.target.value))}
                  className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 font-mono text-xs w-20"
                />
              </div>
            )}
            {domain === "complexity" && (
              <label className="flex items-center gap-3">
                <span className="text-[var(--text-secondary)]">
                  Max Input N = {growthN}:
                </span>
                <input
                  type="range"
                  min={6}
                  max={24}
                  value={growthN}
                  onChange={(e) => setGrowthN(Number(e.target.value))}
                />
              </label>
            )}
          </div>

          {steps.length > 1 && domain !== "complexity" && (
            <div className="flex items-center gap-1.5 text-xs">
              <button
                onClick={() => {
                  setPlaying(false);
                  setStepIdx(0);
                }}
                className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-1.5"
              >
                <RotateCcw className="h-3.5 w-3.5" />
              </button>
              <button
                onClick={() => {
                  setPlaying(false);
                  setStepIdx((s) => Math.max(0, s - 1));
                }}
                disabled={stepIdx === 0}
                className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 disabled:opacity-40"
              >
                <ChevronLeft className="h-3.5 w-3.5" />
              </button>
              <button
                onClick={() => setPlaying((p) => !p)}
                className="rounded bg-[var(--accent)] px-3 py-1 font-semibold text-white inline-flex items-center gap-1"
              >
                {playing ? <Pause className="h-3.5 w-3.5" /> : <Play className="h-3.5 w-3.5" />}
                {playing ? "Pause" : "Play"}
              </button>
              <button
                onClick={() => {
                  setPlaying(false);
                  setStepIdx((s) => Math.min(steps.length - 1, s + 1));
                }}
                disabled={stepIdx >= steps.length - 1}
                className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 disabled:opacity-40"
              >
                <ChevronRight className="h-3.5 w-3.5" />
              </button>
              <span className="font-mono text-[var(--text-muted)] ml-1">
                {stepIdx + 1}/{steps.length}
              </span>
            </div>
          )}
        </div>

        {/* Step description */}
        {current && domain !== "complexity" && (
          <div className="rounded-lg bg-[var(--accent-soft)] border border-[var(--accent)]/30 px-3 py-2 text-xs font-medium text-[var(--accent)]">
            {current.desc}
          </div>
        )}

        {/* Visualization Canvas */}
        <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-5 min-h-[260px]">
          {domain === "arrays" && current && (
            <div className="space-y-4">
              <div className="flex flex-wrap gap-2">
                {((current.data.arr as number[]) || []).map((val, i) => {
                  const l = current.data.left as number;
                  const r = current.data.right as number;
                  const inWin = i >= l && i <= r;
                  return (
                    <div key={i} className="flex flex-col items-center gap-1">
                      <div
                        className={`h-12 w-12 rounded-lg border flex items-center justify-center font-mono text-sm font-bold transition-all ${
                          current.data.hit && inWin
                            ? "border-[var(--optimal-fg)] bg-[var(--optimal-bg)] text-[var(--optimal-fg)]"
                            : inWin
                              ? "border-[var(--accent)] bg-[var(--accent-soft)] text-[var(--accent)]"
                              : "border-[var(--border-subtle)] bg-[var(--bg-secondary)]"
                        }`}
                      >
                        {val}
                      </div>
                      <span className="font-mono text-[10px] text-[var(--text-muted)]">
                        {i}
                        {i === l ? " L" : ""}
                        {i === r ? " R" : ""}
                      </span>
                    </div>
                  );
                })}
              </div>
              <div className="text-xs font-mono text-[var(--text-secondary)]">
                Window Sum = {String(current.data.sum)} · Best Length ={" "}
                {String(current.data.best)}
              </div>
            </div>
          )}

          {domain === "sorting" && current && (() => {
            const arr = (current.data.arr as number[]) || [];
            const maxVal = Math.max(1, ...arr.map((x) => Math.abs(x)));
            const cmp = new Set((current.data.cmp as number[]) || []);
            const sorted = new Set((current.data.sorted as number[]) || []);
            return (
              <div className="h-56 flex items-end justify-center gap-2 pt-4">
                {arr.map((v, i) => {
                  const hPct = Math.max(12, Math.round((Math.abs(v) / maxVal) * 100));
                  const cls = cmp.has(i)
                    ? "bg-[var(--brute-fg)]"
                    : sorted.has(i)
                      ? "bg-[var(--optimal-fg)]"
                      : "bg-[var(--accent)]";
                  return (
                    <div key={i} className="flex flex-col items-center gap-1 flex-1 max-w-12 h-full justify-end">
                      <span className="font-mono text-[11px]">{v}</span>
                      <div
                        className={`w-full rounded-t transition-all ${cls}`}
                        style={{ height: `${hPct}%` }}
                      />
                      <span className="font-mono text-[10px] text-[var(--text-muted)]">
                        {i}
                      </span>
                    </div>
                  );
                })}
              </div>
            );
          })()}

          {domain === "binary-search" && current && (
            <div className="flex flex-wrap gap-2">
              {((current.data.arr as number[]) || []).map((val, i) => {
                const lo = current.data.lo as number;
                const hi = current.data.hi as number;
                const mid = current.data.mid as number;
                const found = current.data.found as number;
                const active = i >= lo && i <= hi;
                return (
                  <div key={i} className="flex flex-col items-center gap-1">
                    <div
                      className={`h-12 w-12 rounded-lg border flex items-center justify-center font-mono text-sm font-bold ${
                        i === found
                          ? "border-[var(--optimal-fg)] bg-[var(--optimal-bg)] text-[var(--optimal-fg)]"
                          : i === mid
                            ? "border-[var(--better-fg)] bg-[var(--better-bg)] text-[var(--better-fg)]"
                            : active
                              ? "border-[var(--accent)] bg-[var(--accent-soft)]"
                              : "border-[var(--border-subtle)] opacity-35"
                      }`}
                    >
                      {val}
                    </div>
                    <span className="font-mono text-[10px] text-[var(--text-muted)]">
                      {i === lo ? "L " : ""}
                      {i === mid ? "M " : ""}
                      {i === hi ? "H" : ""}
                      {i !== lo && i !== mid && i !== hi ? i : ""}
                    </span>
                  </div>
                );
              })}
            </div>
          )}

          {domain === "linked-list" && current && (() => {
            const nodes = (current.data.nodes as number[]) || [];
            const revCount = (current.data.revCount as number) || 0;
            return (
              <div className="flex flex-wrap items-center gap-2 py-6">
                {nodes.map((v, i) => (
                  <React.Fragment key={i}>
                    <div
                      className={`rounded-lg border px-4 py-2 font-mono text-sm font-bold ${
                        i < revCount
                          ? "border-[var(--optimal-fg)] bg-[var(--optimal-bg)] text-[var(--optimal-fg)]"
                          : "border-[var(--accent)] bg-[var(--accent-soft)]"
                      }`}
                    >
                      {v}
                    </div>
                    <span className="font-mono text-sm text-[var(--text-muted)]">
                      {i < revCount ? "←" : "→"}
                    </span>
                  </React.Fragment>
                ))}
                <span className="font-mono text-xs text-[var(--text-muted)]">
                  NULL
                </span>
              </div>
            );
          })()}

          {domain === "recursion" && current && (
            <div className="space-y-3">
              <div className="text-xs font-semibold text-[var(--text-secondary)]">
                Active Call Stack (Top at bottom)
              </div>
              <div className="space-y-1.5 max-w-xs">
                {((current.data.stack as string[]) || []).map((frame, i) => (
                  <div
                    key={i}
                    className="rounded-lg border border-[var(--accent)]/40 bg-[var(--accent-soft)] px-3 py-2 font-mono text-xs font-semibold"
                  >
                    {frame}
                  </div>
                ))}
              </div>
            </div>
          )}

          {domain === "stack-queue" && current && (
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
              <div>
                <div className="text-xs font-semibold mb-2">Input Array</div>
                <div className="flex flex-wrap gap-2">
                  {((current.data.arr as number[]) || []).map((v, i) => (
                    <div
                      key={i}
                      className={`h-10 w-10 rounded border flex items-center justify-center font-mono text-xs font-bold ${
                        i === current.data.idx
                          ? "border-[var(--accent)] bg-[var(--accent-soft)] text-[var(--accent)]"
                          : "border-[var(--border-subtle)] bg-[var(--bg-secondary)]"
                      }`}
                    >
                      {v}
                    </div>
                  ))}
                </div>
              </div>
              <div>
                <div className="text-xs font-semibold mb-2">
                  Monotonic Stack (Top on right)
                </div>
                <div className="flex flex-wrap gap-2">
                  {((current.data.stack as number[]) || []).map((v, i) => (
                    <div
                      key={i}
                      className="h-10 px-3 rounded border border-[var(--optimal-border)] bg-[var(--optimal-bg)] text-[var(--optimal-fg)] flex items-center font-mono text-xs font-bold"
                    >
                      {v}
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}

          {domain === "trees" && current && (() => {
            const coords = [
              { x: 200, y: 30, v: 10 },
              { x: 110, y: 95, v: 5 },
              { x: 290, y: 95, v: 15 },
              { x: 65, y: 165, v: 2 },
              { x: 155, y: 165, v: 7 },
              { x: 245, y: 165, v: 12 },
              { x: 335, y: 165, v: 20 },
            ];
            const edges = [
              [0, 1],
              [0, 2],
              [1, 3],
              [1, 4],
              [2, 5],
              [2, 6],
            ];
            return (
              <div className="flex flex-col items-center gap-3">
                <svg viewBox="0 0 400 205" className="w-full max-w-md h-52">
                  {edges.map(([u, v], i) => (
                    <line
                      key={i}
                      x1={coords[u].x}
                      y1={coords[u].y}
                      x2={coords[v].x}
                      y2={coords[v].y}
                      stroke="var(--border-strong)"
                      strokeWidth="2"
                    />
                  ))}
                  {coords.map((c, i) => (
                    <g key={i}>
                      <circle
                        cx={c.x}
                        cy={c.y}
                        r={18}
                        fill={
                          current.data.active === i
                            ? "var(--accent)"
                            : "var(--bg-secondary)"
                        }
                        stroke="var(--border-strong)"
                        strokeWidth="2"
                      />
                      <text
                        x={c.x}
                        y={c.y + 4}
                        textAnchor="middle"
                        fontSize="12"
                        fontFamily="monospace"
                        fill={
                          current.data.active === i
                            ? "#fff"
                            : "var(--text-primary)"
                        }
                      >
                        {c.v}
                      </text>
                    </g>
                  ))}
                </svg>
                <div className="font-mono text-xs">
                  Traversal Order: [
                  {((current.data.order as number[]) || []).join(", ")}]
                </div>
              </div>
            );
          })()}

          {domain === "graphs" && current && (() => {
            const pos = [
              { x: 80, y: 100 },
              { x: 180, y: 40 },
              { x: 180, y: 160 },
              { x: 290, y: 40 },
              { x: 290, y: 160 },
              { x: 370, y: 100 },
            ];
            const edges = [
              [0, 1],
              [0, 2],
              [1, 3],
              [1, 4],
              [2, 4],
              [3, 5],
              [4, 5],
            ];
            const vis = new Set((current.data.visited as number[]) || []);
            return (
              <div className="flex flex-col items-center gap-3">
                <svg viewBox="0 0 440 200" className="w-full max-w-md h-48">
                  {edges.map(([u, v], i) => (
                    <line
                      key={i}
                      x1={pos[u].x}
                      y1={pos[u].y}
                      x2={pos[v].x}
                      y2={pos[v].y}
                      stroke="var(--border-strong)"
                      strokeWidth="2"
                    />
                  ))}
                  {pos.map((p, i) => (
                    <g key={i}>
                      <circle
                        cx={p.x}
                        cy={p.y}
                        r={18}
                        fill={
                          current.data.active === i
                            ? "var(--accent)"
                            : vis.has(i)
                              ? "var(--optimal-bg)"
                              : "var(--bg-secondary)"
                        }
                        stroke={
                          vis.has(i) ? "var(--optimal-fg)" : "var(--border-strong)"
                        }
                        strokeWidth="2"
                      />
                      <text
                        x={p.x}
                        y={p.y + 4}
                        textAnchor="middle"
                        fontSize="12"
                        fontFamily="monospace"
                        fill={
                          current.data.active === i
                            ? "#fff"
                            : "var(--text-primary)"
                        }
                      >
                        {i}
                      </text>
                    </g>
                  ))}
                </svg>
                <div className="font-mono text-xs">
                  Visited Order: [
                  {((current.data.order as number[]) || []).join(", ")}]
                </div>
              </div>
            );
          })()}

          {domain === "dp" && current && (
            <div className="flex flex-wrap gap-2 py-4">
              {((current.data.dp as number[]) || []).map((v, i) => {
                const deps = (current.data.deps as number[]) || [];
                const isActive = current.data.active === i;
                const isDep = deps.includes(i);
                return (
                  <div key={i} className="flex flex-col items-center gap-1">
                    <div
                      className={`h-12 w-12 rounded-lg border flex items-center justify-center font-mono text-sm font-bold ${
                        isActive
                          ? "border-[var(--optimal-fg)] bg-[var(--optimal-bg)] text-[var(--optimal-fg)]"
                          : isDep
                            ? "border-[var(--better-fg)] bg-[var(--better-bg)] text-[var(--better-fg)]"
                            : "border-[var(--border-subtle)] bg-[var(--bg-secondary)]"
                      }`}
                    >
                      {v}
                    </div>
                    <span className="font-mono text-[10px] text-[var(--text-muted)]">
                      dp[{i}]
                    </span>
                  </div>
                );
              })}
            </div>
          )}

          {domain === "heaps" && current && (
            <div className="space-y-4">
              <div className="text-xs font-semibold text-[var(--text-secondary)]">
                Min-Heap Array Representation (parent = (i-1)/2, left = 2i+1,
                right = 2i+2)
              </div>
              <div className="flex flex-wrap gap-2">
                {((current.data.heap as number[]) || []).map((v, i) => (
                  <div key={i} className="flex flex-col items-center gap-1">
                    <div
                      className={`h-12 w-12 rounded-lg border flex items-center justify-center font-mono text-sm font-bold ${
                        current.data.active === i
                          ? "border-[var(--optimal-fg)] bg-[var(--optimal-bg)] text-[var(--optimal-fg)]"
                          : "border-[var(--accent)] bg-[var(--accent-soft)]"
                      }`}
                    >
                      {v}
                    </div>
                    <span className="font-mono text-[10px] text-[var(--text-muted)]">
                      [{i}]
                    </span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {domain === "tries" && current && (
            <div className="space-y-3">
              <div className="text-xs font-semibold text-[var(--text-secondary)]">
                Inserted Words in Prefix Trie
              </div>
              <div className="flex flex-wrap gap-2">
                {((current.data.words as string[]) || []).map((w, i) => (
                  <div
                    key={i}
                    className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-secondary)] px-3 py-2 font-mono text-xs flex items-center gap-1"
                  >
                    <span>root</span>
                    {w.split("").map((ch, j) => (
                      <React.Fragment key={j}>
                        <span className="text-[var(--text-muted)]">→</span>
                        <span
                          className={`rounded px-1.5 py-0.5 ${
                            j === w.length - 1
                              ? "bg-[var(--optimal-bg)] text-[var(--optimal-fg)] font-bold"
                              : "bg-[var(--bg-primary)]"
                          }`}
                        >
                          {ch}
                        </span>
                      </React.Fragment>
                    ))}
                  </div>
                ))}
              </div>
            </div>
          )}

          {domain === "bits" && current && (() => {
            const toBits = (n: number) =>
              (n >>> 0).toString(2).padStart(16, "0").slice(-16).split("");
            const aBits = toBits(bitA);
            const bBits = toBits(bitB);
            const rBits = toBits((current.data.res as number) || 0);
            return (
              <div className="space-y-3 font-mono text-xs overflow-x-auto">
                {[
                  { label: `A = ${bitA}`, bits: aBits },
                  { label: `B = ${bitB}`, bits: bBits },
                  { label: `${bitOp} = ${current.data.res}`, bits: rBits },
                ].map((row, rIdx) => (
                  <div key={rIdx} className="flex items-center gap-2">
                    <span className="w-28 shrink-0 text-[var(--text-secondary)]">
                      {row.label}
                    </span>
                    <div className="flex gap-1">
                      {row.bits.map((b, i) => (
                        <span
                          key={i}
                          className={`h-7 w-7 rounded border flex items-center justify-center ${
                            b === "1"
                              ? "border-[var(--optimal-border)] bg-[var(--optimal-bg)] text-[var(--optimal-fg)] font-bold"
                              : "border-[var(--border-subtle)] bg-[var(--bg-secondary)] text-[var(--text-muted)]"
                          }`}
                        >
                          {b}
                        </span>
                      ))}
                    </div>
                  </div>
                ))}
              </div>
            );
          })()}

          {domain === "complexity" && (
            <div className="space-y-3">
              <div className="text-xs text-[var(--text-secondary)]">
                Theoretical Asymptotic Growth Curves (operations vs input size N;
                not measured runtime benchmarks).
              </div>
              <div className="h-72 w-full">
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={complexityData}>
                    <CartesianGrid
                      strokeDasharray="3 3"
                      stroke="var(--border-subtle)"
                    />
                    <XAxis
                      dataKey="n"
                      tick={{ fill: "var(--text-secondary)", fontSize: 11 }}
                    />
                    <YAxis
                      tick={{ fill: "var(--text-secondary)", fontSize: 11 }}
                    />
                    <Tooltip
                      contentStyle={{
                        backgroundColor: "var(--bg-secondary)",
                        borderColor: "var(--border-subtle)",
                        fontSize: "12px",
                      }}
                    />
                    <Legend wrapperStyle={{ fontSize: "11px" }} />
                    <Line type="monotone" dataKey="O(1)" stroke="#3fb950" dot={false} />
                    <Line type="monotone" dataKey="O(log N)" stroke="#58a6ff" dot={false} />
                    <Line type="monotone" dataKey="O(N)" stroke="#bc8cff" dot={false} />
                    <Line type="monotone" dataKey="O(N log N)" stroke="#d29922" dot={false} />
                    <Line type="monotone" dataKey="O(N²)" stroke="#ff7b72" dot={false} />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
