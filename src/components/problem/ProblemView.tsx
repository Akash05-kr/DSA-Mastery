"use client";

import React, { useEffect, useState } from "react";
import Link from "next/link";
import {
  AlertTriangle,
  ArrowLeft,
  ArrowRight,
  Bookmark,
  Clock,
  Columns2,
  Eye,
  EyeOff,
  Flame,
  Lightbulb,
  Maximize2,
  Minimize2,
  RotateCcw,
  StickyNote,
} from "lucide-react";
import type {
  Approach,
  ApproachClassification,
  InventoryEntry,
  LearningStatus,
  ProblemDocument,
} from "@/types/dsa";
import { useProgressStore } from "@/store/progressStore";
import { CppCodeBlock } from "@/components/code-editor/CppCodeBlock";
import { DryRunPlayer } from "@/components/dry-run/DryRunPlayer";
import { MarkdownText } from "@/components/ui/MarkdownText";
import { AiDoubtPanel } from "@/components/problem/AiDoubtPanel";
import {
  CircuitDivider,
  EyebrowRule,
  TiltedStrip,
} from "@/components/ui/EditorialMarks";

interface ProblemViewProps {
  problem: ProblemDocument;
  prevEntry?: InventoryEntry;
  nextEntry?: InventoryEntry;
  relatedEntries?: InventoryEntry[];
}

const ROLE_STYLES: Record<
  ApproachClassification,
  { label: string; badgeClass: string; borderClass: string }
> = {
  brute: {
    label: "Brute Force",
    badgeClass:
      "bg-[var(--brute-bg)] text-[var(--brute-fg)] border-[var(--brute-border)]",
    borderClass: "border-l-[var(--brute-fg)]",
  },
  better: {
    label: "Better",
    badgeClass:
      "bg-[var(--better-bg)] text-[var(--better-fg)] border-[var(--better-border)]",
    borderClass: "border-l-[var(--better-fg)]",
  },
  optimal: {
    label: "Optimal",
    badgeClass:
      "bg-[var(--optimal-bg)] text-[var(--optimal-fg)] border-[var(--optimal-border)]",
    borderClass: "border-l-[var(--optimal-fg)]",
  },
  neutral: {
    label: "Standard",
    badgeClass:
      "bg-[var(--neutral-bg)] text-[var(--neutral-fg)] border-[var(--neutral-border)]",
    borderClass: "border-l-[var(--neutral-fg)]",
  },
};

export function ProblemView({
  problem,
  prevEntry,
  nextEntry,
  relatedEntries = [],
}: ProblemViewProps) {
  const [mounted, setMounted] = useState(false);
  const [activeApproachIdx, setActiveApproachIdx] = useState(0);
  const [sideBySide, setSideBySide] = useState(false);
  const [showNotes, setShowNotes] = useState(false);
  const [recallMode, setRecallMode] = useState(false);
  const [revealedRecall, setRevealedRecall] = useState(false);

  const progressMap = useProgressStore((s) => s.problems);
  const setProblemStatus = useProgressStore((s) => s.setProblemStatus);
  const toggleBookmark = useProgressStore((s) => s.toggleBookmark);
  const toggleRevisionFlag = useProgressStore((s) => s.toggleRevisionFlag);
  const setProblemNotes = useProgressStore((s) => s.setProblemNotes);
  const setConfidence = useProgressStore((s) => s.setConfidence);
  const markApproachStudied = useProgressStore((s) => s.markApproachStudied);
  const recordStudyVisit = useProgressStore((s) => s.recordStudyVisit);
  const distractionFree = useProgressStore((s) => s.distractionFree);
  const setDistractionFree = useProgressStore((s) => s.setDistractionFree);
  const requireAuth = useProgressStore((s) => s.requireAuth);
  const user = useProgressStore((s) => s.user);

  useEffect(() => {
    setMounted(true);
    recordStudyVisit(problem.id);
  }, [problem.id, recordStudyVisit]);

  const progress = mounted ? progressMap[problem.id] : undefined;
  const status: LearningStatus = progress?.status ?? "not-started";
  const isBookmarked = progress?.bookmarked ?? false;
  const isRevision = progress?.markedForRevision ?? false;
  const confidence = progress?.confidence ?? 3;
  const notes = progress?.notes ?? "";

  const activeApproach: Approach | undefined =
    problem.approaches[activeApproachIdx];

  useEffect(() => {
    if (mounted && activeApproach) {
      markApproachStudied(problem.id, activeApproach.id);
    }
  }, [mounted, problem.id, activeApproach, markApproachStudied]);

  const tocSections =
    problem.contentStatus === "pending"
      ? [
          { id: "pending-notice", label: "Content Status" },
          { id: "personal-notes", label: "Personal Notes" },
        ]
      : [
          { id: "quick-revision", label: "Quick Revision" },
          { id: "problem-understanding", label: "Problem Understanding" },
          { id: "core-intuition", label: "Core Intuition" },
          { id: "approaches", label: `Approaches (${problem.approaches.length})` },
          { id: "approach-comparison", label: "Comparison" },
          { id: "interview-insights", label: "Interview Insights" },
          { id: "ai-coach", label: "AI Doubt-Solver" },
          { id: "personal-notes", label: "Personal Notes" },
        ];

  return (
    <div className="mx-auto max-w-7xl px-4 sm:px-6 py-6 flex gap-8">
      {/* Main reading column */}
      <div className="flex-1 min-w-0 max-w-4xl space-y-6">
        {/* Top breadcrumb & controls */}
        <div className="flex flex-wrap items-end justify-between gap-4 border-b border-[var(--border-strong)] pb-5">
          <div className="space-y-2">
            <div className="flex items-center gap-2 font-mono text-[11px] uppercase tracking-[0.08em] text-[var(--text-secondary)] flex-wrap">
              <Link
                href={`/topics/${problem.topicSlug}`}
                className="ananta-link"
              >
                {problem.topic}
              </Link>
              <span>/</span>
              <span className="text-[var(--saffron-text)] font-semibold">
                PS-{String(problem.id).padStart(3, "0")}
              </span>
              <span className="text-[var(--text-muted)]">
                · pp. {problem.sourcePageStart}–{problem.sourcePageEnd}
              </span>
              {problem.contentStatus !== "pending" ? (
                <TiltedStrip tone="green">
                  {problem.contentStatus} · {problem.verificationStatus}
                </TiltedStrip>
              ) : (
                <TiltedStrip tone="saffron">Pending Content</TiltedStrip>
              )}
            </div>
            <h1 className="font-display text-3xl sm:text-5xl font-extrabold uppercase tracking-[-0.03em] leading-[0.94]">
              {problem.title}
            </h1>
            <p className="font-mono text-[11px] uppercase tracking-[0.06em] text-[var(--text-muted)]">
              {problem.sourceAttribution} · {problem.subtopic}
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            <select
              value={status}
              onChange={(e) => {
                const nextStatus = e.target.value as LearningStatus;
                requireAuth(
                  "Verify your Name, Phone Number & OTP once to save your solved progress.",
                  () => setProblemStatus(problem.id, nextStatus)
                );
              }}
              aria-label="Learning status"
              className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] px-2.5 py-1.5 font-mono text-xs font-medium text-[var(--text-primary)]"
            >
              <option value="not-started">Not Started</option>
              <option value="learning">Learning</option>
              <option value="solved">Solved</option>
              <option value="needs-revision">Needs Revision</option>
              <option value="mastered">Mastered</option>
            </select>

            <button
              onClick={() =>
                requireAuth(
                  "Sign in with Name, Phone & OTP to save bookmarks to your profile.",
                  () => toggleBookmark(problem.id)
                )
              }
              className={`inline-flex items-center gap-1.5 rounded-[1px] border px-2.5 py-1.5 font-mono text-[11px] uppercase tracking-wider font-medium transition-colors ${
                isBookmarked
                  ? "border-[var(--better-border)] bg-[var(--better-bg)] text-[var(--better-fg)]"
                  : "border-[var(--border-strong)] bg-[var(--bg-secondary)] text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
              }`}
              title="Bookmark problem"
            >
              <Bookmark className="h-3.5 w-3.5" />
              <span className="hidden sm:inline">
                {isBookmarked ? "Bookmarked" : "Bookmark"}
              </span>
            </button>

            <button
              onClick={() =>
                requireAuth(
                  "Sign in with Name, Phone & OTP to add problems to your revision queue.",
                  () => toggleRevisionFlag(problem.id)
                )
              }
              className={`inline-flex items-center gap-1.5 rounded-[1px] border px-2.5 py-1.5 font-mono text-[11px] uppercase tracking-wider font-medium transition-colors ${
                isRevision
                  ? "border-[var(--brute-border)] bg-[var(--brute-bg)] text-[var(--brute-fg)]"
                  : "border-[var(--border-strong)] bg-[var(--bg-secondary)] text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
              }`}
              title="Mark for revision queue"
            >
              <RotateCcw className="h-3.5 w-3.5" />
              <span className="hidden sm:inline">Revise</span>
            </button>

            <button
              onClick={() => setDistractionFree(!distractionFree)}
              className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-1.5 text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
              title={
                distractionFree
                  ? "Exit distraction-free mode"
                  : "Distraction-free reading mode"
              }
            >
              {distractionFree ? (
                <Minimize2 className="h-3.5 w-3.5" />
              ) : (
                <Maximize2 className="h-3.5 w-3.5" />
              )}
            </button>
          </div>
        </div>

        {/* Pending content honest state */}
        {problem.contentStatus === "pending" ? (
          <section
            id="pending-notice"
            className="rounded-xl border border-[var(--better-border)] bg-[var(--better-bg)] p-6 space-y-4"
          >
            <div className="flex items-start gap-3">
              <Clock className="h-5 w-5 text-[var(--better-fg)] shrink-0 mt-0.5" />
              <div className="space-y-2">
                <h2 className="text-base font-bold text-[var(--better-fg)]">
                  Educational Content Pending (Phase 5 Queue)
                </h2>
                <p className="text-sm text-[var(--text-primary)]">
                  Entry <strong>#{problem.id} — {problem.originalTitle}</strong>{" "}
                  is indexed from source pages{" "}
                  <span className="font-mono">
                    {problem.sourcePageStart}–{problem.sourcePageEnd}
                  </span>{" "}
                  and is scheduled for full explanation, verified C++17
                  solutions, and interactive dry runs in the topic-wise content
                  pipeline.
                </p>
                {problem.observations.length > 0 && (
                  <div className="text-xs text-[var(--text-secondary)]">
                    <span className="font-semibold">
                      Detected source approach labels:
                    </span>{" "}
                    {problem.observations.join(" · ")}
                  </div>
                )}
                {problem.flag && (
                  <div className="text-xs text-[var(--brute-fg)]">
                    <strong>Source Flag:</strong> {problem.flag}
                  </div>
                )}
                <div className="pt-2 flex flex-wrap gap-2">
                  <Link
                    href="/sheet"
                    className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-3 py-1.5 text-xs font-medium hover:border-[var(--accent)]"
                  >
                    Browse Complete DSA Sheet
                  </Link>
                  <Link
                    href="/coverage"
                    className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-3 py-1.5 text-xs font-medium hover:border-[var(--accent)]"
                  >
                    View Coverage Report
                  </Link>
                </div>
              </div>
            </div>
          </section>
        ) : (
          <>
            {/* LEVEL 1: QUICK REVISION */}
            <section
              id="quick-revision"
              className="border border-[var(--border-strong)] border-l-4 border-l-[var(--optimal-fg)] bg-[var(--bg-elevated)] p-5 space-y-4 rounded-[2px]"
            >
              <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[var(--border-subtle)] pb-3">
                <div className="flex items-center gap-2">
                  <Flame className="h-4 w-4 text-[var(--optimal-fg)]" />
                  <h2 className="font-mono text-xs font-bold uppercase tracking-[0.1em] text-[var(--optimal-fg)]">
                    Level 1 · Quick Revision Brief (2–5 min)
                  </h2>
                </div>
                <button
                  onClick={() => {
                    setRecallMode((r) => !r);
                    setRevealedRecall(false);
                  }}
                  className="inline-flex items-center gap-1.5 rounded-md border border-[var(--optimal-border)] bg-[var(--bg-primary)] px-2.5 py-1 text-[11px] font-medium text-[var(--text-primary)]"
                >
                  {recallMode ? (
                    <>
                      <Eye className="h-3 w-3" />
                      Recall Mode On
                    </>
                  ) : (
                    <>
                      <EyeOff className="h-3 w-3" />
                      Hide Solution (Recall)
                    </>
                  )}
                </button>
              </div>

              <div className="text-sm text-[var(--text-primary)]">
                <MarkdownText text={problem.quickRevision.oneLineStatement} />
              </div>

              {recallMode && !revealedRecall ? (
                <div className="rounded-lg border border-dashed border-[var(--optimal-border)] bg-[var(--bg-primary)]/70 p-4 text-center space-y-2">
                  <p className="text-xs text-[var(--text-secondary)]">
                    Try recalling the pattern, key observation, C++17 logic, and
                    complexity before revealing.
                  </p>
                  <button
                    onClick={() => setRevealedRecall(true)}
                    className="rounded-lg bg-[var(--optimal-fg)] px-3 py-1.5 text-xs font-semibold text-white"
                  >
                    Reveal Quick Revision
                  </button>
                </div>
              ) : (
                <>
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
                    <div className="rounded-lg bg-[var(--bg-primary)]/80 border border-[var(--border-subtle)] p-3 space-y-1">
                      <div className="font-semibold text-[var(--text-muted)] uppercase text-[10px]">
                        Pattern &amp; Best Approach
                      </div>
                      <div className="font-medium text-[var(--text-primary)]">
                        <MarkdownText text={problem.quickRevision.pattern} />
                      </div>
                      <div className="text-[var(--text-secondary)]">
                        {problem.quickRevision.bestApproach}
                      </div>
                    </div>

                    <div className="rounded-lg bg-[var(--bg-primary)]/80 border border-[var(--border-subtle)] p-3 space-y-1">
                      <div className="font-semibold text-[var(--text-muted)] uppercase text-[10px]">
                        Complexity &amp; Mistake Watch
                      </div>
                      <div className="font-mono text-[var(--text-primary)]">
                        Time: {problem.quickRevision.timeComplexity} · Space:{" "}
                        {problem.quickRevision.spaceComplexity}
                      </div>
                      <div className="text-[var(--brute-fg)]">
                        Avoid:{" "}
                        <MarkdownText
                          text={problem.quickRevision.commonMistake}
                        />
                      </div>
                    </div>
                  </div>

                  <div className="rounded-lg bg-[var(--bg-primary)]/80 border border-[var(--border-subtle)] p-3 text-xs space-y-1.5">
                    <div>
                      <span className="font-semibold">Key Observation: </span>
                      <MarkdownText text={problem.quickRevision.keyObservation} />
                    </div>
                    <div>
                      <span className="font-semibold">Edge Cases: </span>
                      <span className="text-[var(--text-secondary)]">
                        {problem.quickRevision.edgeCases.join(" · ")}
                      </span>
                    </div>
                    <div className="pt-1 border-t border-[var(--border-subtle)] font-medium text-[var(--optimal-fg)]">
                      Takeaway:{" "}
                      <MarkdownText
                        text={problem.quickRevision.oneLineTakeaway}
                      />
                    </div>
                  </div>

                  <CppCodeBlock
                    code={problem.quickRevision.importantCode}
                    title="Core C++17 Snippet"
                    filename={`p${problem.id}_quick.cpp`}
                    compact
                  />
                </>
              )}
            </section>

            {/* LEVEL 2 HEADER */}
            <CircuitDivider />
            <EyebrowRule
              index="L2"
              label="Deep Conceptual Walkthrough"
              rightText={`${problem.approaches.length} APPROACHES`}
            />

            {/* A. PROBLEM UNDERSTANDING */}
            <section
              id="problem-understanding"
              className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-5 space-y-4"
            >
              <h2 className="font-display text-2xl font-bold uppercase tracking-tight">
                A. Problem Understanding
              </h2>
              <p className="text-sm leading-relaxed text-[var(--text-primary)]">
                <MarkdownText text={problem.problemStatement} />
              </p>

              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
                <div className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-3">
                  <div className="font-mono font-semibold text-[var(--text-muted)] uppercase tracking-wider text-[10px] mb-1">
                    Input Format
                  </div>
                  <MarkdownText text={problem.inputFormat} />
                </div>
                <div className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-3">
                  <div className="font-mono font-semibold text-[var(--text-muted)] uppercase tracking-wider text-[10px] mb-1">
                    Expected Output
                  </div>
                  <MarkdownText text={problem.outputFormat} />
                </div>
              </div>

              {problem.constraints.length > 0 && (
                <div className="space-y-1.5">
                  <h3 className="font-mono text-[11px] font-semibold uppercase tracking-wider text-[var(--text-secondary)]">
                    Constraints &amp; Important Observations
                  </h3>
                  <ul className="list-disc pl-5 space-y-1 text-xs text-[var(--text-secondary)]">
                    {problem.constraints.map((c, idx) => (
                      <li key={idx}>
                        <MarkdownText text={c} />
                      </li>
                    ))}
                  </ul>
                </div>
              )}

              {problem.examples.length > 0 && (
                <div className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-3 space-y-1 text-xs">
                  <div className="font-mono text-[11px] uppercase tracking-wider font-semibold text-[var(--text-secondary)]">
                    Worked Example
                  </div>
                  {problem.examples.map((ex, i) => (
                    <div key={i} className="text-[var(--text-primary)]">
                      <MarkdownText text={ex.explanation || ex.output} />
                    </div>
                  ))}
                </div>
              )}
            </section>

            {/* B. CORE INTUITION */}
            <section
              id="core-intuition"
              className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-5 space-y-3"
            >
              <div className="flex items-center gap-2">
                <Lightbulb className="h-4 w-4 text-[var(--better-fg)]" />
                <h2 className="font-display text-2xl font-bold uppercase tracking-tight">
                  B. Core Intuition
                </h2>
              </div>
              <div className="space-y-2.5 text-sm leading-relaxed text-[var(--text-primary)]">
                {problem.intuition.map((para, i) => (
                  <p key={i}>
                    <MarkdownText text={para} />
                  </p>
                ))}
              </div>
            </section>

            {/* SOURCE REVIEW / CORRECTIONS */}
            {problem.corrections.length > 0 && (
              <section className="rounded-[2px] border border-[var(--better-border)] bg-[var(--better-bg)] p-4 space-y-2">
                <div className="flex items-center gap-2 font-mono text-xs font-bold uppercase tracking-wider text-[var(--better-fg)]">
                  <AlertTriangle className="h-4 w-4" />
                  <span>
                    Source Review &amp; Verified Corrections (
                    {problem.corrections.length})
                  </span>
                </div>
                <ul className="list-disc pl-5 space-y-1 text-xs text-[var(--text-primary)]">
                  {problem.corrections.map((c, i) => (
                    <li key={i}>
                      <MarkdownText text={c} />
                    </li>
                  ))}
                </ul>
              </section>
            )}

            {/* C. ALL IMPORTANT APPROACHES */}
            <section id="approaches" className="space-y-4">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <h2 className="font-display text-2xl font-bold uppercase tracking-tight">
                  C. All Important Approaches ({problem.approaches.length})
                </h2>
                {problem.approaches.length > 1 && (
                  <button
                    onClick={() => setSideBySide((s) => !s)}
                    className={`hidden md:inline-flex items-center gap-1.5 rounded-[1px] border px-3 py-1 font-mono text-[11px] uppercase tracking-wider ${
                      sideBySide
                        ? "border-[var(--accent)] bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                        : "border-[var(--border-strong)] bg-[var(--bg-secondary)] text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
                    }`}
                  >
                    <Columns2 className="h-3.5 w-3.5" />
                    <span>
                      {sideBySide ? "Tabbed View" : "Compare Side-by-Side"}
                    </span>
                  </button>
                )}
              </div>

              {/* Approach Tabs */}
              {!sideBySide && (
                <div className="flex flex-wrap gap-2">
                  {problem.approaches.map((ap, idx) => {
                    const style = ROLE_STYLES[ap.classification];
                    const active = idx === activeApproachIdx;
                    return (
                      <button
                        key={ap.id}
                        onClick={() => setActiveApproachIdx(idx)}
                        className={`rounded-[1px] border px-3 py-2 text-left text-xs transition-all ${
                          active
                            ? `${style.badgeClass} ring-1 ring-current font-semibold`
                            : "border-[var(--border-subtle)] bg-[var(--bg-secondary)] text-[var(--text-secondary)] hover:text-[var(--text-primary)] hover:border-[var(--border-strong)]"
                        }`}
                      >
                        <div className="flex items-center gap-1.5">
                          <span className="font-mono uppercase text-[11px]">
                            {idx + 1}. {style.label}
                          </span>
                          <span className="font-mono text-[10px] opacity-80">
                            {ap.timeComplexity}
                          </span>
                        </div>
                        <div className="text-[11px] opacity-90 truncate max-w-[200px]">
                          {ap.name}
                        </div>
                      </button>
                    );
                  })}
                </div>
              )}

              {/* Active Approach Body OR Side-by-Side */}
              {sideBySide ? (
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">
                  {problem.approaches.map((ap, idx) => {
                    const style = ROLE_STYLES[ap.classification];
                    return (
                      <div
                        key={ap.id}
                        className={`rounded-[2px] border border-[var(--border-strong)] border-l-4 ${style.borderClass} bg-[var(--bg-secondary)] p-4 space-y-3`}
                      >
                        <div className="flex items-center justify-between gap-2 flex-wrap">
                          <span
                            className={`rounded-[1px] border px-2 py-0.5 font-mono text-[10px] font-bold uppercase tracking-wider ${style.badgeClass}`}
                          >
                            Approach {idx + 1} · {style.label}
                          </span>
                          <span className="font-mono text-[11px] text-[var(--text-secondary)]">
                            {ap.timeComplexity} / {ap.spaceComplexity}
                          </span>
                        </div>
                        <h3 className="font-display text-lg font-bold uppercase tracking-tight">
                          {ap.name}
                        </h3>
                        <p className="text-xs text-[var(--text-secondary)]">
                          <MarkdownText text={ap.intuition} />
                        </p>
                        <CppCodeBlock
                          code={ap.cppCode}
                          executableCode={ap.executableCppCode}
                          title={`${style.label} · C++17`}
                          filename={`p${problem.id}_${ap.id}.cpp`}
                          compact
                        />
                      </div>
                    );
                  })}
                </div>
              ) : (
                activeApproach &&
                (() => {
                  const style = ROLE_STYLES[activeApproach.classification];
                  return (
                    <div
                      className={`rounded-[2px] border border-[var(--border-strong)] border-l-4 ${style.borderClass} bg-[var(--bg-secondary)] p-5 space-y-5`}
                    >
                      <div className="flex flex-wrap items-center justify-between gap-2">
                        <div className="space-y-1">
                          <div className="flex items-center gap-2 flex-wrap">
                            <span
                              className={`rounded-[1px] border px-2 py-0.5 font-mono text-[10px] font-bold uppercase tracking-wider ${style.badgeClass}`}
                            >
                              {style.label}
                            </span>
                            <span className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-0.5 text-[10px] font-mono uppercase text-[var(--text-secondary)]">
                              {activeApproach.sourceType === "source"
                                ? "From Source"
                                : "Supplementary"}
                            </span>
                            <span className="rounded-[1px] border border-[var(--optimal-border)] bg-[var(--optimal-bg)] px-2 py-0.5 text-[10px] font-mono uppercase text-[var(--optimal-fg)]">
                              {activeApproach.verificationStatus}
                            </span>
                          </div>
                          <h3 className="font-display text-xl font-bold uppercase tracking-tight">
                            Approach {activeApproachIdx + 1}:{" "}
                            {activeApproach.name}
                          </h3>
                        </div>
                        <div className="font-mono text-xs text-[var(--text-secondary)] bg-[var(--bg-primary)] border border-[var(--border-strong)] rounded-[1px] px-3 py-1.5">
                          Time: <strong>{activeApproach.timeComplexity}</strong>{" "}
                          · Space:{" "}
                          <strong>{activeApproach.spaceComplexity}</strong>
                        </div>
                      </div>

                      <div className="space-y-2 text-sm">
                        <p>
                          <strong>Idea: </strong>
                          <MarkdownText text={activeApproach.intuition} />
                        </p>
                        {activeApproach.correctnessExplanation &&
                          activeApproach.correctnessExplanation !==
                            activeApproach.intuition && (
                            <p className="text-xs text-[var(--text-secondary)]">
                              <strong>Why it works: </strong>
                              <MarkdownText
                                text={activeApproach.correctnessExplanation}
                              />
                            </p>
                          )}
                      </div>

                      {activeApproach.algorithmSteps.length > 0 && (
                        <div>
                          <h4 className="font-mono text-[11px] font-semibold uppercase tracking-wider text-[var(--text-secondary)] mb-1.5">
                            Step-by-Step Algorithm
                          </h4>
                          <ol className="list-decimal pl-5 space-y-1 text-xs text-[var(--text-primary)]">
                            {activeApproach.algorithmSteps.map((st, idx) => (
                              <li key={idx}>
                                <MarkdownText text={st} />
                              </li>
                            ))}
                          </ol>
                        </div>
                      )}

                      <div>
                        <h4 className="font-mono text-[11px] font-semibold uppercase tracking-wider text-[var(--text-secondary)] mb-2">
                          C++17 Implementation
                        </h4>
                        <CppCodeBlock
                          code={activeApproach.cppCode}
                          executableCode={activeApproach.executableCppCode}
                          title={`Approach ${activeApproachIdx + 1} (${style.label}) · C++17`}
                          filename={`p${problem.id}_${activeApproach.id}.cpp`}
                          lineNotes={activeApproach.codeExplanation}
                          expectedOutput={activeApproach.expectedOutput}
                        />
                      </div>

                      {/* Mandatory Interactive Dry Run */}
                      <div>
                        <h4 className="font-mono text-[11px] font-semibold uppercase tracking-wider text-[var(--text-secondary)] mb-2">
                          Step-by-Step Dry Run
                        </h4>
                        <DryRunPlayer traces={activeApproach.dryRuns} />
                      </div>

                      {/* Complexity */}
                      <div className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] p-4 space-y-2 text-xs">
                        <h4 className="font-display font-bold uppercase tracking-tight text-base">
                          Complexity Analysis
                        </h4>
                        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                          {activeApproach.complexityCases.map((cc, i) => (
                            <div
                              key={i}
                              className="flex items-center justify-between rounded-[1px] bg-[var(--bg-secondary)] px-3 py-1.5 border border-[var(--border-subtle)]"
                            >
                              <span className="text-[var(--text-secondary)]">
                                {cc.caseLabel}
                              </span>
                              <span className="font-mono font-semibold">
                                {cc.complexity}
                              </span>
                            </div>
                          ))}
                        </div>
                        <p className="text-[var(--text-secondary)] pt-1">
                          <strong>Why: </strong>
                          <MarkdownText
                            text={activeApproach.complexityExplanation}
                          />
                        </p>
                        {activeApproach.limitations.length > 0 && (
                          <p className="text-[var(--text-secondary)]">
                            <strong>Limitation: </strong>
                            <MarkdownText
                              text={activeApproach.limitations.join(" ")}
                            />
                          </p>
                        )}
                      </div>

                      {activeApproach.note && (
                        <div className="rounded-[1px] border border-[var(--accent)]/40 bg-[var(--accent-soft)] p-3 text-xs">
                          <strong>Note: </strong>
                          <MarkdownText text={activeApproach.note} />
                        </div>
                      )}
                    </div>
                  );
                })()
              )}
            </section>

            {/* D. APPROACH COMPARISON */}
            {problem.comparison.length > 0 && (
              <section
                id="approach-comparison"
                className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-5 space-y-3"
              >
                <h2 className="font-display text-2xl font-bold uppercase tracking-tight">
                  D. Approach Comparison
                </h2>
                <div className="overflow-x-auto">
                  <table className="w-full text-left text-xs border-collapse">
                    <thead>
                      <tr className="border-b-2 border-[var(--border-strong)] font-mono text-[10px] uppercase tracking-wider text-[var(--text-muted)]">
                        <th className="py-2 pr-3">Approach</th>
                        <th className="py-2 pr-3">Technique</th>
                        <th className="py-2 pr-3">Time</th>
                        <th className="py-2 pr-3">Space</th>
                        <th className="py-2">Main Limitation</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-[var(--border-subtle)]">
                      {problem.comparison.map((row, idx) => (
                        <tr key={idx}>
                          <td className="py-2.5 pr-3 font-semibold">
                            {row.approach}
                          </td>
                          <td className="py-2.5 pr-3 text-[var(--text-secondary)]">
                            {row.technique}
                          </td>
                          <td className="py-2.5 pr-3 font-mono">{row.time}</td>
                          <td className="py-2.5 pr-3 font-mono">{row.space}</td>
                          <td className="py-2.5 text-[var(--text-secondary)]">
                            <MarkdownText text={row.limitation} />
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </section>
            )}

            {/* E. INTERVIEW & REVISION INSIGHTS */}
            <section
              id="interview-insights"
              className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-5 space-y-4 text-xs"
            >
              <h2 className="font-display text-2xl font-bold uppercase tracking-tight">
                E. Interview &amp; Revision Insights
              </h2>

              <div className="space-y-2">
                <div>
                  <span className="font-semibold text-sm">Key Takeaway: </span>
                  <MarkdownText text={problem.keyTakeaway} />
                </div>
                {problem.patternClues && (
                  <div>
                    <span className="font-semibold">Pattern Clues: </span>
                    <MarkdownText text={problem.patternClues} />
                  </div>
                )}
              </div>

              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {problem.commonMistakes.length > 0 && (
                  <div className="rounded-[1px] border border-[var(--brute-border)] bg-[var(--brute-bg)] p-3 space-y-1.5">
                    <div className="font-mono text-[11px] uppercase tracking-wider font-bold text-[var(--brute-fg)]">
                      Common Mistakes
                    </div>
                    <ul className="list-disc pl-4 space-y-1">
                      {problem.commonMistakes.map((m, i) => (
                        <li key={i}>
                          <MarkdownText text={m} />
                        </li>
                      ))}
                    </ul>
                  </div>
                )}

                {problem.edgeCases.length > 0 && (
                  <div className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-3 space-y-1.5">
                    <div className="font-mono text-[11px] uppercase tracking-wider font-bold">
                      Edge Cases Checklist
                    </div>
                    <ul className="list-disc pl-4 space-y-1 text-[var(--text-secondary)]">
                      {problem.edgeCases.map((e, i) => (
                        <li key={i}>
                          <MarkdownText text={e} />
                        </li>
                      ))}
                    </ul>
                  </div>
                )}
              </div>

              {problem.interviewTips.length > 0 && (
                <div className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-3">
                  <span className="font-bold">Interview Explanation Tip: </span>
                  <MarkdownText text={problem.interviewTips.join(" ")} />
                </div>
              )}

              {relatedEntries.length > 0 && (
                <div className="pt-2 border-t border-[var(--border-subtle)]">
                  <div className="font-mono text-[11px] uppercase tracking-wider font-semibold mb-2">
                    Related Problems
                  </div>
                  <div className="flex flex-wrap gap-2">
                    {relatedEntries.map((r) => (
                      <Link
                        key={r.id}
                        href={`/problems/${r.topicSlug}/${r.slug}`}
                        className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2.5 py-1 hover:border-[var(--accent)]"
                      >
                        <span className="font-mono text-[var(--accent)] mr-1">
                          #{r.id}
                        </span>
                        {r.title}
                      </Link>
                    ))}
                  </div>
                </div>
              )}
            </section>

            <AiDoubtPanel
              problem={problem}
              codeContext={activeApproach?.executableCppCode}
            />
          </>
        )}

        {/* PERSONAL NOTES & CONFIDENCE */}
        <section
          id="personal-notes"
          className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-5 space-y-3"
        >
          <div className="flex flex-wrap items-center justify-between gap-2">
            <button
              onClick={() => setShowNotes((s) => !s)}
              className="flex items-center gap-2 font-display text-lg font-bold uppercase tracking-tight"
            >
              <StickyNote className="h-4 w-4 text-[var(--accent)]" />
              <span>Personal Notes &amp; Confidence Rating</span>
            </button>
            <div className="flex items-center gap-1 text-xs">
              <span className="font-mono text-[11px] uppercase tracking-wider text-[var(--text-muted)] mr-1">
                Confidence:
              </span>
              {([1, 2, 3, 4, 5] as const).map((lvl) => (
                <button
                  key={lvl}
                  onClick={() =>
                    requireAuth(
                      "Sign in with Name, Phone & OTP to save confidence ratings.",
                      () => setConfidence(problem.id, lvl)
                    )
                  }
                  className={`h-6 w-6 rounded-[1px] font-mono text-xs border ${
                    confidence === lvl
                      ? "bg-[var(--accent)] text-white border-[var(--accent)]"
                      : "bg-[var(--bg-primary)] border-[var(--border-subtle)] text-[var(--text-secondary)]"
                  }`}
                >
                  {lvl}
                </button>
              ))}
            </div>
          </div>

          {(showNotes || notes.length > 0) && (
            <div className="space-y-2">
              <textarea
                value={notes}
                onChange={(e) => setProblemNotes(problem.id, e.target.value)}
                placeholder="Write your own intuition notes, pitfalls, or interview reminders here..."
                rows={4}
                className="w-full rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] p-3 text-xs text-[var(--text-primary)] focus:border-[var(--accent)] focus:outline-none"
              />
              {!user && (
                <div className="flex items-center justify-between gap-2 text-[11px] text-[var(--text-muted)]">
                  <span>Notes stay in this browser until you sign in to sync.</span>
                  <button
                    onClick={() =>
                      requireAuth(
                        "Sign in with Name, Phone & OTP to save your personal notes to the server.",
                        () => setProblemNotes(problem.id, notes)
                      )
                    }
                    className="ananta-btn-outline py-1 px-2.5 text-[10px]"
                  >
                    Save to Account
                  </button>
                </div>
              )}
            </div>
          )}
        </section>

        {/* Prev / Next Navigation */}
        <div className="flex items-center justify-between gap-3 pt-3 border-t border-[var(--border-strong)]">
          {prevEntry ? (
            <Link
              href={`/problems/${prevEntry.topicSlug}/${prevEntry.slug}`}
              className="flex items-center gap-2 rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] px-3 py-2 text-xs hover:border-[var(--accent)] max-w-[48%]"
            >
              <ArrowLeft className="h-3.5 w-3.5 shrink-0" />
              <span className="truncate font-mono">
                #{prevEntry.id} {prevEntry.title}
              </span>
            </Link>
          ) : (
            <div />
          )}
          {nextEntry ? (
            <Link
              href={`/problems/${nextEntry.topicSlug}/${nextEntry.slug}`}
              className="flex items-center gap-2 rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] px-3 py-2 text-xs hover:border-[var(--accent)] max-w-[48%]"
            >
              <span className="truncate font-mono">
                #{nextEntry.id} {nextEntry.title}
              </span>
              <ArrowRight className="h-3.5 w-3.5 shrink-0" />
            </Link>
          ) : (
            <div />
          )}
        </div>
      </div>

      {/* Right Sticky TOC (Desktop) */}
      {!distractionFree && (
        <aside className="hidden xl:block w-56 shrink-0">
          <div className="sticky top-20 rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-4 space-y-2.5">
            <div className="font-mono text-[10px] font-bold uppercase tracking-[0.12em] text-[var(--text-muted)] border-b border-[var(--border-subtle)] pb-1.5">
              On This Page
            </div>
            <nav className="space-y-1">
              {tocSections.map((sec) => (
                <a
                  key={sec.id}
                  href={`#${sec.id}`}
                  className="block rounded-[1px] px-2 py-1 text-xs text-[var(--text-secondary)] hover:bg-[var(--bg-tertiary)] hover:text-[var(--text-primary)]"
                >
                  {sec.label}
                </a>
              ))}
            </nav>
            <div className="pt-2.5 border-t border-[var(--border-subtle)] space-y-2">
              <Link
                href={`/playground?problem=${problem.id}`}
                className="ananta-btn w-full justify-center text-[10px] py-1.5"
              >
                Open C++ Playground
              </Link>
              <Link
                href={`/interview?problem=${problem.id}`}
                className="ananta-btn-outline w-full justify-center text-[10px] py-1.5"
              >
                Interview Mode
              </Link>
            </div>
          </div>
        </aside>
      )}
    </div>
  );
}
