"use client";

import React, { useEffect, useMemo, useState } from "react";
import dynamic from "next/dynamic";
import {
  AlertTriangle,
  CheckCircle2,
  Loader2,
  Play,
  RotateCcw,
  Terminal,
  XCircle,
} from "lucide-react";
import type { InventoryEntry, ProblemDocument } from "@/types/dsa";
import { MarkdownText } from "@/components/ui/MarkdownText";
import { useProgressStore } from "@/store/progressStore";

const MonacoEditor = dynamic(() => import("@monaco-editor/react"), {
  ssr: false,
  loading: () => (
    <div className="h-full flex items-center justify-center text-xs text-[var(--text-muted)]">
      Loading Monaco C++17 Editor...
    </div>
  ),
});

const DEFAULT_STARTER = `#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    vector<int> nums = {2, 7, 11, 15};
    cout << "DSA Mastery C++17 Playground Ready! Size = " << nums.size() << "\\n";
    return 0;
}
`;

export function PlaygroundClient({
  inventory,
}: {
  inventory: InventoryEntry[];
}) {
  const readyProblems = useMemo(
    () => inventory.filter((e) => e.contentStatus !== "pending"),
    [inventory]
  );
  const theme = useProgressStore((s) => s.theme);
  const user = useProgressStore((s) => s.user);
  const requireAuth = useProgressStore((s) => s.requireAuth);
  const syncToServer = useProgressStore((s) => s.syncToServer);
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
  }, []);

  const [selectedId, setSelectedId] = useState<number>(
    readyProblems[0]?.id ?? 1
  );
  const [problemDoc, setProblemDoc] = useState<ProblemDocument | null>(null);
  const [selectedApproachIdx, setSelectedApproachIdx] = useState(0);
  const [code, setCode] = useState(DEFAULT_STARTER);
  const [stdin, setStdin] = useState("");
  const [running, setRunning] = useState(false);
  const [execCap, setExecCap] = useState<{
    available: boolean;
    mode: string;
    message: string;
  } | null>(null);
  const [result, setResult] = useState<{
    compileError?: string | null;
    stdout?: string;
    stderr?: string;
    exitCode?: number | null;
    timedOut?: boolean;
    elapsedMs?: number | null;
    error?: string;
  } | null>(null);
  const [activeBottomTab, setActiveBottomTab] = useState<
    "output" | "stdin" | "tests"
  >("output");

  useEffect(() => {
    if (typeof window !== "undefined") {
      const p = Number(new URLSearchParams(window.location.search).get("problem"));
      if (p && inventory.some((e) => e.id === p)) {
        setSelectedId(p);
      }
    }
    fetch("/api/execute")
      .then((r) => r.json())
      .then(setExecCap)
      .catch(() => {});
  }, [inventory]);

  useEffect(() => {
    fetch(`/api/problems/${selectedId}`)
      .then((r) => (r.ok ? r.json() : null))
      .then((doc: ProblemDocument | null) => {
        setProblemDoc(doc);
        setSelectedApproachIdx(0);
        setResult(null);
        const firstAp = doc?.approaches?.[0];
        if (firstAp?.executableCppCode) {
          setCode(firstAp.executableCppCode);
        }
      })
      .catch(() => {});
  }, [selectedId]);

  const activeApproach = problemDoc?.approaches?.[selectedApproachIdx];

  const handleSelectApproach = (idx: number) => {
    setSelectedApproachIdx(idx);
    const ap = problemDoc?.approaches?.[idx];
    if (ap?.executableCppCode) {
      setCode(ap.executableCppCode);
      setResult(null);
    }
  };

  const handleReset = () => {
    if (activeApproach?.executableCppCode) {
      setCode(activeApproach.executableCppCode);
    } else {
      setCode(DEFAULT_STARTER);
    }
    setResult(null);
  };

  const executeSubmission = async () => {
    setRunning(true);
    setActiveBottomTab("output");
    try {
      const res = await fetch("/api/execute", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ code, stdin }),
      });
      const data = await res.json();
      setResult(data);
      const passed = Boolean(
        res.ok &&
          !data.compileError &&
          !data.error &&
          (!activeApproach?.expectedOutput ||
            (data.stdout || "").trim() ===
              activeApproach.expectedOutput.trim())
      );
      await syncToServer({
        problemId: selectedId,
        mode: "playground",
        passed,
        runtimeMs: data.elapsedMs ?? null,
      });
    } catch (err) {
      setResult({
        error: err instanceof Error ? err.message : "Execution failed",
      });
    } finally {
      setRunning(false);
    }
  };

  const handleRun = () => {
    requireAuth(
      "Verify your Name, Phone Number & OTP once before submitting C++ code so we can save your runs & progress.",
      () => {
        void executeSubmission();
      }
    );
  };

  const matchesExpected =
    Boolean(result && !result.compileError && !result.error) &&
    Boolean(activeApproach?.expectedOutput) &&
    (result?.stdout || "").trim() ===
      (activeApproach?.expectedOutput || "").trim();

  return (
    <div className="flex flex-col h-[calc(100vh-3.5rem)]">
      {/* Top Toolbar */}
      <div className="border-b-2 border-[var(--border-strong)] bg-[var(--bg-secondary)] px-4 py-2.5 flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-2.5">
          <div className="flex items-center gap-1.5 font-display text-lg uppercase font-bold tracking-tight">
            <Terminal className="h-4 w-4 text-[var(--accent)]" />
            <span>C++17 Playground</span>
          </div>

          <select
            value={selectedId}
            onChange={(e) => setSelectedId(Number(e.target.value))}
            aria-label="Select problem"
            className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono text-xs max-w-[280px]"
          >
            {readyProblems.map((e) => (
              <option key={e.id} value={e.id}>
                #{e.id} {e.title} ({e.topic.split(",")[0]})
              </option>
            ))}
          </select>

          {problemDoc && problemDoc.approaches.length > 0 && (
            <select
              value={selectedApproachIdx}
              onChange={(e) => handleSelectApproach(Number(e.target.value))}
              aria-label="Select approach template"
              className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono text-xs max-w-[220px]"
            >
              {problemDoc.approaches.map((ap, i) => (
                <option key={ap.id} value={i}>
                  Approach {i + 1}: {ap.name}
                </option>
              ))}
            </select>
          )}
        </div>

        <div className="flex items-center gap-2">
          {execCap && !execCap.available && (
            <span className="hidden md:inline-flex items-center gap-1 rounded-[1px] bg-[var(--better-bg)] border border-[var(--better-border)] px-2 py-1 font-mono text-[10px] uppercase text-[var(--better-fg)]">
              <AlertTriangle className="h-3 w-3" />
              Compiler disabled
            </span>
          )}
          {mounted && (
            <span className="hidden md:inline-block font-mono text-[10px] uppercase tracking-wider text-[var(--text-muted)]">
              {user ? `Saving as ${user.name.split(/\s+/)[0]}` : "OTP Login on Submit"}
            </span>
          )}
          <button
            onClick={handleReset}
            className="ananta-btn-outline py-1 px-2.5 text-[11px]"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            <span>Reset</span>
          </button>
          <button
            onClick={handleRun}
            disabled={running || (execCap !== null && !execCap.available)}
            className="ananta-btn py-1 px-3 text-[11px] disabled:opacity-40"
          >
            {running ? (
              <Loader2 className="h-3.5 w-3.5 animate-spin" />
            ) : (
              <Play className="h-3.5 w-3.5" />
            )}
            <span>Submit &amp; Run C++17</span>
          </button>
        </div>
      </div>

      {/* Split Screen */}
      <div className="flex-1 min-h-0 grid grid-cols-1 lg:grid-cols-12">
        {/* Left: Problem Statement */}
        <div className="lg:col-span-5 border-b lg:border-b-0 lg:border-r border-[var(--border-strong)] overflow-y-auto p-5 space-y-4 bg-[var(--bg-primary)]">
          {problemDoc ? (
            <>
              <div>
                <div className="text-[11px] font-mono text-[var(--accent)]">
                  #{problemDoc.id} · {problemDoc.topic} · pp.{" "}
                  {problemDoc.sourcePageStart}–{problemDoc.sourcePageEnd}
                </div>
                <h2 className="font-display text-2xl font-extrabold uppercase tracking-tight mt-1">
                  {problemDoc.title}
                </h2>
              </div>
              <p className="text-xs leading-relaxed text-[var(--text-primary)]">
                <MarkdownText text={problemDoc.problemStatement} />
              </p>
              <div className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-3 text-xs space-y-1">
                <div>
                  <strong>Input: </strong>
                  <MarkdownText text={problemDoc.inputFormat} />
                </div>
                <div>
                  <strong>Output: </strong>
                  <MarkdownText text={problemDoc.outputFormat} />
                </div>
              </div>
              {problemDoc.constraints.length > 0 && (
                <div className="space-y-1 text-xs">
                  <div className="font-mono text-[11px] uppercase tracking-wider font-semibold text-[var(--text-secondary)]">
                    Constraints &amp; Notes
                  </div>
                  <ul className="list-disc pl-4 space-y-1 text-[var(--text-secondary)]">
                    {problemDoc.constraints.map((c, i) => (
                      <li key={i}>
                        <MarkdownText text={c} />
                      </li>
                    ))}
                  </ul>
                </div>
              )}
              {problemDoc.examples.length > 0 && (
                <div className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-3 text-xs">
                  <div className="font-mono text-[11px] uppercase tracking-wider font-semibold mb-1">
                    Example
                  </div>
                  <MarkdownText
                    text={
                      problemDoc.examples[0].explanation ||
                      problemDoc.examples[0].output
                    }
                  />
                </div>
              )}
            </>
          ) : (
            <div className="text-xs text-[var(--text-muted)]">
              Loading problem...
            </div>
          )}
        </div>

        {/* Right: Monaco Editor + Bottom Panel */}
        <div className="lg:col-span-7 flex flex-col min-h-0">
          <div className="flex-1 min-h-[260px]">
            <MonacoEditor
              key={theme}
              height="100%"
              language="cpp"
              theme={theme === "dark" ? "vs-dark" : "light"}
              value={code}
              onChange={(val) => setCode(val || "")}
              options={{
                minimap: { enabled: false },
                fontSize: 13,
                scrollBeyondLastLine: false,
                automaticLayout: true,
                tabSize: 4,
              }}
            />
          </div>

          {/* Bottom Execution & Test Cases Panel */}
          <div className="h-56 border-t-2 border-[var(--border-strong)] bg-[var(--bg-secondary)] flex flex-col">
            <div className="flex items-center justify-between border-b border-[var(--border-subtle)] px-3 py-1.5 text-xs">
              <div className="flex gap-2">
                {(["output", "stdin", "tests"] as const).map((t) => (
                  <button
                    key={t}
                    onClick={() => setActiveBottomTab(t)}
                    className={`rounded-[1px] px-2.5 py-1 font-mono text-[11px] uppercase tracking-wider font-medium ${
                      activeBottomTab === t
                        ? "bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                        : "text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
                    }`}
                  >
                    {t === "stdin"
                      ? "Custom Input"
                      : t === "tests"
                        ? "Expected Output"
                        : "Execution Output"}
                  </button>
                ))}
              </div>
              {result?.elapsedMs != null && (
                <span className="font-mono text-[11px] text-[var(--text-muted)]">
                  Runtime: {result.elapsedMs} ms
                </span>
              )}
            </div>

            <div className="flex-1 overflow-auto p-3 text-xs font-mono">
              {activeBottomTab === "stdin" && (
                <textarea
                  value={stdin}
                  onChange={(e) => setStdin(e.target.value)}
                  placeholder="Enter custom stdin here (optional; migrated solutions include self-contained test suites in main())..."
                  className="w-full h-full bg-[var(--bg-primary)] border border-[var(--border-subtle)] rounded p-2 text-xs focus:outline-none resize-none"
                />
              )}

              {activeBottomTab === "tests" && (
                <div className="space-y-2">
                  <div className="font-sans text-[11px] font-semibold text-[var(--text-secondary)]">
                    Expected Verified Output
                  </div>
                  <pre className="whitespace-pre-wrap text-[var(--text-primary)]">
                    {activeApproach?.expectedOutput || "No predefined test suite."}
                  </pre>
                </div>
              )}

              {activeBottomTab === "output" && (
                <div className="space-y-2">
                  {execCap && !execCap.available && (
                    <div className="font-sans rounded-lg border border-[var(--better-border)] bg-[var(--better-bg)] p-3 text-xs text-[var(--better-fg)]">
                      {execCap.message}
                    </div>
                  )}

                  {!result ? (
                    <div className="font-sans text-[var(--text-muted)]">
                      Click &ldquo;Run C++17&rdquo; to compile with{" "}
                      <code>g++ -std=c++17</code> and execute your code.
                    </div>
                  ) : result.error ? (
                    <pre className="text-[var(--brute-fg)] whitespace-pre-wrap">
                      {result.error}
                    </pre>
                  ) : result.compileError ? (
                    <div className="space-y-1">
                      <div className="flex items-center gap-1.5 text-[var(--brute-fg)] font-sans font-semibold">
                        <XCircle className="h-3.5 w-3.5" />
                        Compilation Error
                      </div>
                      <pre className="text-[var(--brute-fg)] whitespace-pre-wrap">
                        {result.compileError}
                      </pre>
                    </div>
                  ) : (
                    <div className="space-y-2">
                      {activeApproach?.expectedOutput && (
                        <div
                          className={`inline-flex items-center gap-1.5 rounded px-2 py-0.5 font-sans text-[11px] font-semibold ${
                            matchesExpected
                              ? "bg-[var(--optimal-bg)] text-[var(--optimal-fg)]"
                              : "bg-[var(--better-bg)] text-[var(--better-fg)]"
                          }`}
                        >
                          {matchesExpected ? (
                            <>
                              <CheckCircle2 className="h-3.5 w-3.5" />
                              Matches Verified Expected Output
                            </>
                          ) : (
                            <>
                              <AlertTriangle className="h-3.5 w-3.5" />
                              Differs from Default Suite Output (check Expected
                              Output tab)
                            </>
                          )}
                        </div>
                      )}
                      {result.timedOut && (
                        <div className="text-[var(--brute-fg)]">
                          Execution timed out.
                        </div>
                      )}
                      <pre className="text-[var(--optimal-fg)] whitespace-pre-wrap">
                        {result.stdout || "(no stdout)"}
                      </pre>
                      {result.stderr && (
                        <pre className="text-[var(--better-fg)] whitespace-pre-wrap">
                          {result.stderr}
                        </pre>
                      )}
                    </div>
                  )}
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
