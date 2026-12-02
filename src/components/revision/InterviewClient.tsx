"use client";

import React, { useEffect, useMemo, useState } from "react";
import dynamic from "next/dynamic";
import {
  Brain,
  CheckCircle2,
  Clock,
  Lightbulb,
  Play,
  RotateCcw,
  Shuffle,
} from "lucide-react";
import type { InventoryEntry, ProblemDocument, TopicMeta } from "@/types/dsa";
import { useProgressStore } from "@/store/progressStore";
import { MarkdownText } from "@/components/ui/MarkdownText";
import { CppCodeBlock } from "@/components/code-editor/CppCodeBlock";
import { AiDoubtPanel } from "@/components/problem/AiDoubtPanel";
import { EyebrowRule } from "@/components/ui/EditorialMarks";

const MonacoEditor = dynamic(() => import("@monaco-editor/react"), {
  ssr: false,
});

const INTERVIEW_TEMPLATE = `#include <bits/stdc++.h>
using namespace std;

// Write your C++17 interview solution here

int main() {
    return 0;
}
`;

export function InterviewClient({
  inventory,
  topics,
}: {
  inventory: InventoryEntry[];
  topics: TopicMeta[];
}) {
  const readyProblems = useMemo(
    () =>
      inventory.filter(
        (e) => e.contentStatus !== "pending" && e.kind === "problem"
      ),
    [inventory]
  );

  const [topicSlug, setTopicSlug] = useState("all");
  const [selectedId, setSelectedId] = useState<number>(
    readyProblems[0]?.id ?? 1
  );
  const [doc, setDoc] = useState<ProblemDocument | null>(null);
  const [hintLevel, setHintLevel] = useState(0);
  const [seconds, setSeconds] = useState(0);
  const [timerRunning, setTimerRunning] = useState(false);
  const [code, setCode] = useState(INTERVIEW_TEMPLATE);
  const [runOut, setRunOut] = useState<string | null>(null);
  const [running, setRunning] = useState(false);

  const setProblemStatus = useProgressStore((s) => s.setProblemStatus);
  const theme = useProgressStore((s) => s.theme);
  const requireAuth = useProgressStore((s) => s.requireAuth);
  const syncToServer = useProgressStore((s) => s.syncToServer);
  const user = useProgressStore((s) => s.user);

  useEffect(() => {
    if (typeof window !== "undefined") {
      const p = Number(new URLSearchParams(window.location.search).get("problem"));
      if (p && readyProblems.some((e) => e.id === p)) {
        setSelectedId(p);
      }
    }
  }, [readyProblems]);

  useEffect(() => {
    fetch(`/api/problems/${selectedId}`)
      .then((r) => (r.ok ? r.json() : null))
      .then((d: ProblemDocument | null) => {
        setDoc(d);
        setHintLevel(0);
        setSeconds(0);
        setTimerRunning(true);
        setCode(INTERVIEW_TEMPLATE);
        setRunOut(null);
      })
      .catch(() => {});
  }, [selectedId]);

  useEffect(() => {
    if (!timerRunning) return;
    const id = setInterval(() => setSeconds((s) => s + 1), 1000);
    return () => clearInterval(id);
  }, [timerRunning]);

  const pool = useMemo(
    () =>
      topicSlug === "all"
        ? readyProblems
        : readyProblems.filter((e) => e.topicSlug === topicSlug),
    [readyProblems, topicSlug]
  );

  const pickRandom = () => {
    if (!pool.length) return;
    const next = pool[Math.floor(Math.random() * pool.length)];
    setSelectedId(next.id);
  };

  const executeInterviewRun = async () => {
    setRunning(true);
    try {
      const res = await fetch("/api/execute", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ code, stdin: "" }),
      });
      const data = await res.json();
      setRunOut(
        data.compileError ||
          data.error ||
          data.stdout ||
          "(executed with empty stdout)"
      );
      if (doc) {
        await syncToServer({
          problemId: doc.id,
          mode: "interview",
          passed: Boolean(res.ok && !data.compileError && !data.error),
          runtimeMs: data.elapsedMs ?? null,
        });
      }
    } catch (err) {
      setRunOut(err instanceof Error ? err.message : "Failed");
    } finally {
      setRunning(false);
    }
  };

  const handleRun = () => {
    requireAuth(
      "Verify your Name, Phone & OTP before submitting interview code so we can save your attempt.",
      () => {
        void executeInterviewRun();
      }
    );
  };

  const mm = String(Math.floor(seconds / 60)).padStart(2, "0");
  const ss = String(seconds % 60).padStart(2, "0");

  const optimal = doc?.approaches?.[doc.approaches.length - 1];

  return (
    <div className="flex flex-col min-h-[calc(100vh-3.5rem)]">
      {/* Top Bar */}
      <div className="border-b-2 border-[var(--border-strong)] bg-[var(--bg-secondary)] px-4 py-2.5 flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-2.5 text-xs">
          <span className="inline-flex items-center gap-1.5 font-display text-lg uppercase font-bold tracking-tight">
            <Brain className="h-4 w-4 text-[var(--accent)]" />
            Interview Mode
          </span>
          <select
            value={topicSlug}
            onChange={(e) => setTopicSlug(e.target.value)}
            aria-label="Filter topic"
            className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono text-xs"
          >
            <option value="all">All Ready Topics</option>
            {topics.map((t) => (
              <option key={t.slug} value={t.slug}>
                {t.name}
              </option>
            ))}
          </select>
          <select
            value={selectedId}
            onChange={(e) => setSelectedId(Number(e.target.value))}
            aria-label="Select interview problem"
            className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono text-xs max-w-[260px]"
          >
            {pool.map((e) => (
              <option key={e.id} value={e.id}>
                #{e.id} {e.title}
              </option>
            ))}
          </select>
          <button
            onClick={pickRandom}
            className="inline-flex items-center gap-1.5 rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono text-[11px] uppercase tracking-wider hover:border-[var(--accent)]"
          >
            <Shuffle className="h-3.5 w-3.5" />
            Random
          </button>
        </div>

        <div className="flex items-center gap-2 text-xs">
          <button
            onClick={() => setTimerRunning((t) => !t)}
            className="inline-flex items-center gap-1.5 rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono"
          >
            <Clock className="h-3.5 w-3.5 text-[var(--accent)]" />
            {mm}:{ss} {timerRunning ? "(Pause)" : "(Resume)"}
          </button>
          <button
            onClick={() => setSeconds(0)}
            className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] p-1.5 hover:border-[var(--accent)]"
            title="Reset timer"
          >
            <RotateCcw className="h-3.5 w-3.5" />
          </button>
        </div>
      </div>

      {/* Main Split */}
      <div className="flex-1 grid grid-cols-1 lg:grid-cols-12">
        <div className="lg:col-span-6 border-b lg:border-b-0 lg:border-r border-[var(--border-strong)] p-5 space-y-5 overflow-y-auto">
          {doc ? (
            <>
              <div>
                <EyebrowRule
                  index={`PS-${String(doc.id).padStart(3, "0")}`}
                  label={doc.topic}
                />
                <h1 className="font-display text-3xl font-extrabold uppercase tracking-tight mt-2">
                  {doc.title}
                </h1>
              </div>

              <p className="text-sm leading-relaxed">
                <MarkdownText text={doc.problemStatement} />
              </p>

              <div className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-3 text-xs space-y-1">
                <div>
                  <strong>Input: </strong>
                  <MarkdownText text={doc.inputFormat} />
                </div>
                <div>
                  <strong>Output: </strong>
                  <MarkdownText text={doc.outputFormat} />
                </div>
              </div>

              {doc.constraints.length > 0 && (
                <ul className="list-disc pl-5 text-xs text-[var(--text-secondary)] space-y-1">
                  {doc.constraints.map((c, i) => (
                    <li key={i}>
                      <MarkdownText text={c} />
                    </li>
                  ))}
                </ul>
              )}

              {doc.examples.length > 0 && (
                <div className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-3 text-xs">
                  <strong>Example: </strong>
                  <MarkdownText
                    text={
                      doc.examples[0].explanation || doc.examples[0].output
                    }
                  />
                </div>
              )}

              {/* Progressive Hints */}
              <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-4 space-y-3">
                <div className="flex items-center justify-between">
                  <span className="inline-flex items-center gap-1.5 font-mono text-[11px] uppercase tracking-wider font-bold">
                    <Lightbulb className="h-4 w-4 text-[var(--better-fg)]" />
                    Progressive Hints ({hintLevel}/5)
                  </span>
                  {hintLevel < 5 && (
                    <button
                      onClick={() => setHintLevel((h) => Math.min(5, h + 1))}
                      className="ananta-btn text-[10px] py-1 px-2.5"
                    >
                      Reveal Hint {hintLevel + 1}
                    </button>
                  )}
                </div>

                {hintLevel >= 1 && (
                  <div className="rounded-[1px] bg-[var(--bg-primary)] p-2.5 text-xs border border-[var(--border-subtle)]">
                    <strong>1. General Observation: </strong>
                    <MarkdownText text={doc.intuition[0] || doc.keyTakeaway} />
                  </div>
                )}
                {hintLevel >= 2 && (
                  <div className="rounded-[1px] bg-[var(--bg-primary)] p-2.5 text-xs border border-[var(--border-subtle)]">
                    <strong>2. DSA Pattern: </strong>
                    <MarkdownText text={doc.quickRevision.pattern} /> (
                    <MarkdownText text={doc.patternClues} />)
                  </div>
                )}
                {hintLevel >= 3 && (
                  <div className="rounded-[1px] bg-[var(--bg-primary)] p-2.5 text-xs border border-[var(--border-subtle)]">
                    <strong>3. Key Insight: </strong>
                    <MarkdownText text={doc.quickRevision.keyObservation} />
                  </div>
                )}
                {hintLevel >= 4 && optimal && (
                  <div className="rounded-[1px] bg-[var(--bg-primary)] p-2.5 text-xs border border-[var(--border-subtle)]">
                    <strong>4. High-Level Algorithm: </strong>
                    <ol className="list-decimal pl-4 mt-1 space-y-0.5">
                      {optimal.algorithmSteps.map((s, i) => (
                        <li key={i}>
                          <MarkdownText text={s} />
                        </li>
                      ))}
                    </ol>
                  </div>
                )}
                {hintLevel >= 5 && optimal && (
                  <div className="space-y-3 pt-2 border-t border-[var(--border-subtle)]">
                    <div className="text-xs space-y-1">
                      <div>
                        <strong>Expected Interview Explanation: </strong>
                        <MarkdownText text={doc.interviewTips.join(" ")} />
                      </div>
                      <div>
                        <strong>Complexity: </strong>
                        {optimal.timeComplexity} time ·{" "}
                        {optimal.spaceComplexity} space
                      </div>
                      <div>
                        <strong>Edge Cases: </strong>
                        {doc.edgeCases.join(" · ")}
                      </div>
                    </div>
                    <CppCodeBlock
                      code={optimal.cppCode}
                      executableCode={optimal.executableCppCode}
                      title="Optimal C++17 Solution"
                      compact
                    />
                    <div className="flex flex-wrap items-center gap-2 pt-2 text-xs">
                      <span className="text-[var(--text-secondary)]">
                        Self-assessment:
                      </span>
                      <button
                        onClick={() =>
                          requireAuth(
                            "Sign in with Name, Phone & OTP to record solved status.",
                            () => setProblemStatus(doc.id, "solved")
                          )
                        }
                        className="inline-flex items-center gap-1 rounded-[1px] bg-[var(--optimal-bg)] border border-[var(--optimal-border)] px-2.5 py-1 text-[var(--optimal-fg)]"
                      >
                        <CheckCircle2 className="h-3 w-3" />
                        Solved Independently
                      </button>
                      <button
                        onClick={() =>
                          requireAuth(
                            "Sign in with Name, Phone & OTP to save revision status.",
                            () => setProblemStatus(doc.id, "needs-revision")
                          )
                        }
                        className="rounded-[1px] bg-[var(--brute-bg)] border border-[var(--brute-border)] px-2.5 py-1 text-[var(--brute-fg)]"
                      >
                        Needs Revision
                      </button>
                    </div>
                  </div>
                )}
              </div>

              <AiDoubtPanel problem={doc} codeContext={code} compact />
            </>
          ) : (
            <div className="text-xs text-[var(--text-muted)]">Loading...</div>
          )}
        </div>

        {/* Right: Code Editor */}
        <div className="lg:col-span-6 flex flex-col min-h-[420px]">
          <div className="border-b border-[var(--border-strong)] bg-[var(--bg-secondary)] px-3 py-2 flex items-center justify-between text-xs">
            <span className="font-mono text-[var(--text-secondary)]">
              interview_solution.cpp{" "}
              <span className="text-[10px] text-[var(--text-muted)] ml-2">
                {user ? `(${user.name.split(/\s+/)[0]})` : "(OTP login on submit)"}
              </span>
            </span>
            <button
              onClick={handleRun}
              disabled={running}
              className="ananta-btn py-1 px-3 text-[11px]"
            >
              <Play className="h-3 w-3" />
              {running ? "Running..." : "Submit & Run"}
            </button>
          </div>
          <div className="flex-1 min-h-[300px]">
            <MonacoEditor
              key={theme}
              height="100%"
              language="cpp"
              theme={theme === "dark" ? "vs-dark" : "light"}
              value={code}
              onChange={(v) => setCode(v || "")}
              options={{
                minimap: { enabled: false },
                fontSize: 13,
                automaticLayout: true,
              }}
            />
          </div>
          {runOut !== null && (
            <div className="h-40 border-t border-[var(--border-strong)] bg-[var(--code-bg)] text-[var(--code-fg)] p-3 font-mono text-xs overflow-auto whitespace-pre-wrap">
              {runOut}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
