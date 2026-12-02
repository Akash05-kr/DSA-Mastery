"use client";

import React, { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import {
  ChevronLeft,
  ChevronRight,
  Eye,
  EyeOff,
  Flame,
  Layers,
  Maximize2,
  Minimize2,
  Shuffle,
} from "lucide-react";
import type {
  Flashcard,
  InventoryEntry,
  ProblemDocument,
  RecallRating,
  TopicMeta,
} from "@/types/dsa";
import { useProgressStore } from "@/store/progressStore";
import { CppCodeBlock } from "@/components/code-editor/CppCodeBlock";
import { MarkdownText } from "@/components/ui/MarkdownText";
import { EyebrowRule } from "@/components/ui/EditorialMarks";

interface RevisionClientProps {
  inventory: InventoryEntry[];
  topics: TopicMeta[];
  flashcards: Flashcard[];
}

export function RevisionClient({
  inventory,
  topics,
  flashcards,
}: RevisionClientProps) {
  const [mounted, setMounted] = useState(false);
  const [modeTab, setModeTab] = useState<"problems" | "flashcards">("problems");
  const [filterMode, setFilterMode] = useState<
    | "all-ready"
    | "topic"
    | "bookmarked"
    | "unsolved"
    | "weak"
    | "due"
    | "random"
  >("all-ready");
  const [topicFilter, setTopicFilter] = useState(topics[0]?.slug || "");
  const [idx, setIdx] = useState(0);
  const [hideSolution, setHideSolution] = useState(true);
  const [revealed, setRevealed] = useState(false);
  const [doc, setDoc] = useState<ProblemDocument | null>(null);
  const [cardIdx, setCardIdx] = useState(0);
  const [cardFlipped, setCardFlipped] = useState(false);
  const [cardCategory, setCardCategory] = useState("all");

  const problemsProgress = useProgressStore((s) => s.problems);
  const flashcardsProgress = useProgressStore((s) => s.flashcards);
  const reviewProblem = useProgressStore((s) => s.reviewProblem);
  const reviewFlashcard = useProgressStore((s) => s.reviewFlashcard);
  const distractionFree = useProgressStore((s) => s.distractionFree);
  const setDistractionFree = useProgressStore((s) => s.setDistractionFree);

  useEffect(() => {
    setMounted(true);
  }, []);

  const readyItems = useMemo(
    () => inventory.filter((e) => e.contentStatus !== "pending"),
    [inventory]
  );

  const deck = useMemo(() => {
    let list = readyItems;
    if (filterMode === "topic") {
      list = readyItems.filter((e) => e.topicSlug === topicFilter);
    } else if (mounted && filterMode === "bookmarked") {
      list = readyItems.filter((e) => problemsProgress[e.id]?.bookmarked);
    } else if (mounted && filterMode === "unsolved") {
      list = readyItems.filter((e) => {
        const st = problemsProgress[e.id]?.status;
        return st !== "solved" && st !== "mastered";
      });
    } else if (mounted && filterMode === "weak") {
      list = readyItems.filter((e) => {
        const p = problemsProgress[e.id];
        return p && (p.confidence <= 2 || p.status === "needs-revision");
      });
    } else if (mounted && filterMode === "due") {
      const now = Date.now();
      list = readyItems.filter((e) => {
        const p = problemsProgress[e.id];
        if (!p) return false;
        if (p.markedForRevision) return true;
        return p.nextRevisionAt
          ? new Date(p.nextRevisionAt).getTime() <= now
          : false;
      });
    }
    return list;
  }, [readyItems, filterMode, topicFilter, mounted, problemsProgress]);

  const currentEntry = deck[idx];

  useEffect(() => {
    setIdx(0);
    setRevealed(false);
  }, [filterMode, topicFilter]);

  useEffect(() => {
    if (!currentEntry) {
      setDoc(null);
      return;
    }
    setRevealed(false);
    fetch(`/api/problems/${currentEntry.id}`)
      .then((r) => (r.ok ? r.json() : null))
      .then(setDoc)
      .catch(() => {});
  }, [currentEntry]);

  const filteredCards = useMemo(() => {
    if (cardCategory === "all") return flashcards;
    return flashcards.filter((c) => c.category === cardCategory);
  }, [flashcards, cardCategory]);

  const activeCard = filteredCards[cardIdx];

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (
        e.target instanceof HTMLInputElement ||
        e.target instanceof HTMLSelectElement ||
        e.target instanceof HTMLTextAreaElement
      ) {
        return;
      }
      if (modeTab === "problems") {
        if (e.key === "ArrowRight") {
          setIdx((i) => (deck.length ? (i + 1) % deck.length : 0));
        } else if (e.key === "ArrowLeft") {
          setIdx((i) =>
            deck.length ? (i - 1 + deck.length) % deck.length : 0
          );
        } else if (e.key === " ") {
          e.preventDefault();
          setRevealed((r) => !r);
        }
      } else {
        if (e.key === "ArrowRight") {
          setCardFlipped(false);
          setCardIdx((i) =>
            filteredCards.length ? (i + 1) % filteredCards.length : 0
          );
        } else if (e.key === "ArrowLeft") {
          setCardFlipped(false);
          setCardIdx((i) =>
            filteredCards.length
              ? (i - 1 + filteredCards.length) % filteredCards.length
              : 0
          );
        } else if (e.key === " ") {
          e.preventDefault();
          setCardFlipped((f) => !f);
        }
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [modeTab, deck.length, filteredCards.length]);

  const handleRateProblem = (rating: RecallRating) => {
    if (!currentEntry) return;
    reviewProblem(currentEntry.id, rating);
    if (deck.length > 1) {
      setIdx((i) => (i + 1) % deck.length);
    }
  };

  const handleRateCard = (rating: RecallRating) => {
    if (!activeCard) return;
    reviewFlashcard(activeCard.id, rating);
    setCardFlipped(false);
    if (filteredCards.length > 1) {
      setCardIdx((i) => (i + 1) % filteredCards.length);
    }
  };

  return (
    <div className="mx-auto max-w-5xl px-4 sm:px-6 py-8 space-y-6">
      <EyebrowRule
        index="04"
        label="Spaced Repetition Deck"
        rightText="SM-2 RECALL ENGINE"
      />
      <div className="flex flex-wrap items-end justify-between gap-3 border-b-2 border-[var(--border-strong)] pb-4">
        <div>
          <h1 className="font-display text-4xl font-extrabold uppercase tracking-tight">
            Quick Revision &amp; Flashcards
          </h1>
          <p className="text-xs text-[var(--text-secondary)] mt-1">
            Keyboard shortcuts: <code>←</code> / <code>→</code> next/prev ·{" "}
            <code>Space</code> reveal answer.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <div className="inline-flex rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-1 text-xs">
            <button
              onClick={() => setModeTab("problems")}
              className={`inline-flex items-center gap-1.5 rounded-[1px] px-3 py-1.5 font-mono text-[11px] uppercase tracking-wider font-medium ${
                modeTab === "problems"
                  ? "bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                  : "text-[var(--text-secondary)]"
              }`}
            >
              <Flame className="h-3.5 w-3.5" />
              Problems ({readyItems.length})
            </button>
            <button
              onClick={() => setModeTab("flashcards")}
              className={`inline-flex items-center gap-1.5 rounded-[1px] px-3 py-1.5 font-mono text-[11px] uppercase tracking-wider font-medium ${
                modeTab === "flashcards"
                  ? "bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                  : "text-[var(--text-secondary)]"
              }`}
            >
              <Layers className="h-3.5 w-3.5" />
              Flashcards ({flashcards.length})
            </button>
          </div>
          <button
            onClick={() => setDistractionFree(!distractionFree)}
            className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-2 text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
            title="Distraction-free reading mode"
          >
            {distractionFree ? (
              <Minimize2 className="h-4 w-4" />
            ) : (
              <Maximize2 className="h-4 w-4" />
            )}
          </button>
        </div>
      </div>

      {modeTab === "problems" ? (
        <div className="space-y-4">
          {/* Deck Filter Bar */}
          <div className="flex flex-wrap items-center justify-between gap-2 rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-3 text-xs">
            <div className="flex flex-wrap items-center gap-2">
              <select
                value={filterMode}
                onChange={(e) =>
                  setFilterMode(e.target.value as typeof filterMode)
                }
                aria-label="Revision deck filter"
                className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1.5 font-mono text-xs"
              >
                <option value="all-ready">All Ready Problems</option>
                <option value="topic">By Topic</option>
                <option value="bookmarked">Bookmarked</option>
                <option value="unsolved">Unsolved</option>
                <option value="weak">Weak Topics</option>
                <option value="due">Due for Revision</option>
              </select>

              {filterMode === "topic" && (
                <select
                  value={topicFilter}
                  onChange={(e) => setTopicFilter(e.target.value)}
                  aria-label="Topic filter"
                  className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2.5 py-1.5"
                >
                  {topics.map((t) => (
                    <option key={t.slug} value={t.slug}>
                      {t.name}
                    </option>
                  ))}
                </select>
              )}

              <button
                onClick={() => {
                  if (deck.length > 1) {
                    setIdx(Math.floor(Math.random() * deck.length));
                  }
                }}
                className="inline-flex items-center gap-1 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2.5 py-1.5 hover:border-[var(--accent)]"
              >
                <Shuffle className="h-3.5 w-3.5" />
                Random
              </button>

              <button
                onClick={() => setHideSolution((h) => !h)}
                className="inline-flex items-center gap-1 rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2.5 py-1.5 hover:border-[var(--accent)]"
              >
                {hideSolution ? (
                  <>
                    <EyeOff className="h-3.5 w-3.5" />
                    Recall Mode On
                  </>
                ) : (
                  <>
                    <Eye className="h-3.5 w-3.5" />
                    Always Show
                  </>
                )}
              </button>
            </div>

            <div className="flex items-center gap-2 font-mono">
              <button
                onClick={() =>
                  setIdx((i) =>
                    deck.length ? (i - 1 + deck.length) % deck.length : 0
                  )
                }
                disabled={deck.length === 0}
                className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-1.5 disabled:opacity-40"
                aria-label="Previous problem"
              >
                <ChevronLeft className="h-3.5 w-3.5" />
              </button>
              <span>
                {deck.length ? idx + 1 : 0} / {deck.length}
              </span>
              <button
                onClick={() =>
                  setIdx((i) => (deck.length ? (i + 1) % deck.length : 0))
                }
                disabled={deck.length === 0}
                className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-1.5 disabled:opacity-40"
                aria-label="Next problem"
              >
                <ChevronRight className="h-3.5 w-3.5" />
              </button>
            </div>
          </div>

          {/* Active Card */}
          {!currentEntry ? (
            <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-8 text-center text-sm text-[var(--text-secondary)]">
              No problems match this revision filter yet.
            </div>
          ) : !doc ? (
            <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-8 text-center text-xs text-[var(--text-muted)]">
              Loading revision card...
            </div>
          ) : (
            <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-6 space-y-5">
              <div className="flex flex-wrap items-start justify-between gap-2">
                <div>
                  <div className="text-xs font-mono text-[var(--text-muted)]">
                    #{doc.id} · {doc.topic} · pp. {doc.sourcePageStart}–
                    {doc.sourcePageEnd}
                  </div>
                  <h2 className="text-xl font-bold mt-1">{doc.title}</h2>
                </div>
                <Link
                  href={`/problems/${doc.topicSlug}/${doc.slug}`}
                  className="text-xs text-[var(--accent)] hover:underline"
                >
                  Open Full Lesson →
                </Link>
              </div>

              <div className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-4 text-sm">
                <MarkdownText text={doc.quickRevision.oneLineStatement} />
              </div>

              {hideSolution && !revealed ? (
                <div className="rounded-xl border border-dashed border-[var(--accent)]/40 bg-[var(--accent-soft)] p-6 text-center space-y-3">
                  <p className="text-xs text-[var(--text-secondary)]">
                    Recall the pattern, optimal intuition, C++17 code, edge
                    cases, and complexity before revealing.
                  </p>
                  <button
                    onClick={() => setRevealed(true)}
                    className="rounded-lg bg-[var(--accent)] px-4 py-2 text-xs font-semibold text-white"
                  >
                    Reveal Solution (Space)
                  </button>
                </div>
              ) : (
                <div className="space-y-4">
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
                    <div className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-3 space-y-1">
                      <div className="font-semibold text-[var(--text-muted)] uppercase text-[10px]">
                        Pattern
                      </div>
                      <MarkdownText text={doc.quickRevision.pattern} />
                    </div>
                    <div className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-3 space-y-1">
                      <div className="font-semibold text-[var(--text-muted)] uppercase text-[10px]">
                        Complexity
                      </div>
                      <div className="font-mono">
                        Time: {doc.quickRevision.timeComplexity} · Space:{" "}
                        {doc.quickRevision.spaceComplexity}
                      </div>
                    </div>
                  </div>

                  <div className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-3 text-xs space-y-1.5">
                    <div>
                      <strong>Key Observation: </strong>
                      <MarkdownText text={doc.quickRevision.keyObservation} />
                    </div>
                    <div>
                      <strong>Edge Cases: </strong>
                      {doc.quickRevision.edgeCases.join(" · ")}
                    </div>
                    <div className="text-[var(--optimal-fg)] font-medium">
                      One-Line Takeaway:{" "}
                      <MarkdownText text={doc.quickRevision.oneLineTakeaway} />
                    </div>
                  </div>

                  <CppCodeBlock
                    code={doc.quickRevision.importantCode}
                    title="Optimal C++17 Code"
                    filename={`p${doc.id}_rev.cpp`}
                    compact
                  />

                  <div className="pt-2 border-t border-[var(--border-subtle)] flex flex-wrap items-center justify-between gap-2 text-xs">
                    <span className="text-[var(--text-secondary)]">
                      Rate your recall to schedule next revision:
                    </span>
                    <div className="flex gap-2">
                      {(
                        [
                          { r: "again", label: "Again (1d)", cls: "text-[var(--brute-fg)] border-[var(--brute-border)] bg-[var(--brute-bg)]" },
                          { r: "hard", label: "Hard", cls: "text-[var(--better-fg)] border-[var(--better-border)] bg-[var(--better-bg)]" },
                          { r: "good", label: "Good", cls: "text-[var(--accent)] border-[var(--accent)]/40 bg-[var(--accent-soft)]" },
                          { r: "easy", label: "Easy", cls: "text-[var(--optimal-fg)] border-[var(--optimal-border)] bg-[var(--optimal-bg)]" },
                        ] as const
                      ).map((b) => (
                        <button
                          key={b.r}
                          onClick={() => handleRateProblem(b.r)}
                          className={`rounded-lg border px-3 py-1.5 font-medium ${b.cls}`}
                        >
                          {b.label}
                        </button>
                      ))}
                    </div>
                  </div>
                </div>
              )}
            </div>
          )}
        </div>
      ) : (
        /* FLASHCARDS MODE */
        <div className="space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-3 text-xs">
            <select
              value={cardCategory}
              onChange={(e) => {
                setCardCategory(e.target.value);
                setCardIdx(0);
                setCardFlipped(false);
              }}
              aria-label="Flashcard category"
              className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2.5 py-1.5"
            >
              <option value="all">All Categories ({flashcards.length})</option>
              <option value="pattern">Pattern Recognition</option>
              <option value="intuition">Algorithm Intuition</option>
              <option value="complexity">Complexity</option>
              <option value="observation">Key Observations</option>
              <option value="stl">STL Functions</option>
              <option value="mistake">Common Mistakes</option>
              <option value="edge-case">Edge Cases</option>
              <option value="template">Code Templates</option>
            </select>

            <div className="flex items-center gap-2 font-mono">
              <button
                onClick={() => {
                  setCardFlipped(false);
                  setCardIdx((i) =>
                    filteredCards.length
                      ? (i - 1 + filteredCards.length) % filteredCards.length
                      : 0
                  );
                }}
                className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-1.5"
              >
                <ChevronLeft className="h-3.5 w-3.5" />
              </button>
              <span>
                {filteredCards.length ? cardIdx + 1 : 0} / {filteredCards.length}
              </span>
              <button
                onClick={() => {
                  setCardFlipped(false);
                  setCardIdx((i) =>
                    filteredCards.length ? (i + 1) % filteredCards.length : 0
                  );
                }}
                className="rounded border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-1.5"
              >
                <ChevronRight className="h-3.5 w-3.5" />
              </button>
            </div>
          </div>

          {activeCard && (
            <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-6 space-y-5">
              <div className="flex items-center justify-between text-xs">
                <span className="rounded-full bg-[var(--accent-soft)] px-2.5 py-0.5 font-mono uppercase text-[var(--accent)]">
                  {activeCard.category}
                </span>
                {mounted && flashcardsProgress[activeCard.id] && (
                  <span className="text-[var(--text-muted)]">
                    Last: {flashcardsProgress[activeCard.id].lastRating} · Next:{" "}
                    {new Date(
                      flashcardsProgress[activeCard.id].nextReviewAt
                    ).toLocaleDateString()}
                  </span>
                )}
              </div>

              <div className="text-lg font-semibold leading-snug">
                <MarkdownText text={activeCard.front} />
              </div>

              {!cardFlipped ? (
                <button
                  onClick={() => setCardFlipped(true)}
                  className="rounded-lg bg-[var(--accent)] px-4 py-2 text-xs font-semibold text-white"
                >
                  Reveal Answer (Space)
                </button>
              ) : (
                <div className="space-y-4 border-t border-[var(--border-subtle)] pt-4">
                  <div className="text-sm leading-relaxed text-[var(--text-primary)]">
                    <MarkdownText text={activeCard.back} />
                  </div>
                  {activeCard.codeSnippet && (
                    <pre className="rounded-lg border border-[var(--border-subtle)] bg-[var(--code-bg)] p-3 font-mono text-xs overflow-x-auto">
                      {activeCard.codeSnippet}
                    </pre>
                  )}
                  <div className="flex flex-wrap gap-2 text-xs">
                    {(["again", "hard", "good", "easy"] as RecallRating[]).map(
                      (r) => (
                        <button
                          key={r}
                          onClick={() => handleRateCard(r)}
                          className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-3 py-1.5 capitalize hover:border-[var(--accent)]"
                        >
                          {r}
                        </button>
                      )
                    )}
                  </div>
                </div>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
