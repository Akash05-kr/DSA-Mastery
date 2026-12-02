"use client";

import React, { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import {
  Bookmark,
  CheckCircle2,
  ChevronDown,
  ChevronRight,
  Clock,
  RotateCcw,
  Search,
} from "lucide-react";
import type {
  InventoryEntry,
  LearningStatus,
  TopicMeta,
} from "@/types/dsa";
import { useProgressStore } from "@/store/progressStore";
import { EyebrowRule } from "@/components/ui/EditorialMarks";

interface DsaSheetClientProps {
  inventory: InventoryEntry[];
  topics: TopicMeta[];
}

export function DsaSheetClient({ inventory, topics }: DsaSheetClientProps) {
  const [mounted, setMounted] = useState(false);
  const [search, setSearch] = useState("");
  const [topicFilter, setTopicFilter] = useState("all");
  const [diffFilter, setDiffFilter] = useState("all");
  const [statusFilter, setStatusFilter] = useState("all");
  const [contentFilter, setContentFilter] = useState("all");
  const [patternFilter, setPatternFilter] = useState("all");
  const [sortBy, setSortBy] = useState<"id" | "title" | "pages" | "approaches">(
    "id"
  );
  const [collapsedTopics, setCollapsedTopics] = useState<
    Record<string, boolean>
  >({});

  const problems = useProgressStore((s) => s.problems);
  const setProblemStatus = useProgressStore((s) => s.setProblemStatus);
  const toggleBookmark = useProgressStore((s) => s.toggleBookmark);
  const toggleRevisionFlag = useProgressStore((s) => s.toggleRevisionFlag);

  useEffect(() => {
    setMounted(true);
  }, []);

  const patternsList = useMemo(() => {
    const s = new Set<string>();
    for (const e of inventory) {
      for (const p of e.patterns) s.add(p);
    }
    return Array.from(s).sort();
  }, [inventory]);

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    const list = inventory.filter((e) => {
      if (topicFilter !== "all" && e.topicSlug !== topicFilter) return false;
      if (diffFilter !== "all" && e.difficulty !== diffFilter) return false;
      if (contentFilter === "ready" && e.contentStatus === "pending")
        return false;
      if (contentFilter === "pending" && e.contentStatus !== "pending")
        return false;
      if (patternFilter !== "all" && !e.patterns.includes(patternFilter))
        return false;

      if (mounted && statusFilter !== "all") {
        const p = problems[e.id];
        const st = p?.status ?? "not-started";
        if (statusFilter === "solved" && st !== "solved" && st !== "mastered")
          return false;
        if (statusFilter === "unsolved" && (st === "solved" || st === "mastered"))
          return false;
        if (statusFilter === "learning" && st !== "learning") return false;
        if (
          statusFilter === "revision" &&
          !p?.markedForRevision &&
          st !== "needs-revision"
        )
          return false;
        if (statusFilter === "bookmarked" && !p?.bookmarked) return false;
      }

      if (q) {
        const hay = `${e.id} ${e.title} ${e.originalTitle} ${e.topic} ${e.subtopic} ${e.patterns.join(" ")} p.${e.sourcePageStart}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    return [...list].sort((a, b) => {
      if (sortBy === "title") return a.title.localeCompare(b.title);
      if (sortBy === "pages") return a.sourcePageStart - b.sourcePageStart;
      if (sortBy === "approaches") return b.approachesCount - a.approachesCount;
      return a.id - b.id;
    });
  }, [
    inventory,
    search,
    topicFilter,
    diffFilter,
    statusFilter,
    contentFilter,
    patternFilter,
    sortBy,
    mounted,
    problems,
  ]);

  const groupedByTopic = useMemo(() => {
    return topics
      .map((t) => ({
        topic: t,
        items: filtered.filter((e) => e.topicSlug === t.slug),
      }))
      .filter((g) => g.items.length > 0);
  }, [topics, filtered]);

  return (
    <div className="mx-auto max-w-7xl px-4 sm:px-6 py-8 space-y-6">
      <EyebrowRule
        index="02"
        label="Complete Curriculum Index"
        rightText={`${filtered.length} / ${inventory.length} SHOWN`}
      />
      <div className="flex flex-wrap items-end justify-between gap-3 border-b-2 border-[var(--border-strong)] pb-4">
        <div>
          <h1 className="font-display text-4xl font-extrabold uppercase tracking-tight">
            Striver A2Z DSA Sheet
          </h1>
          <p className="text-xs text-[var(--text-secondary)] mt-1">
            All {inventory.length} verified entries from the 1,951-page source
            PDF · Showing{" "}
            <span className="font-mono font-bold text-[var(--text-primary)]">
              {filtered.length}
            </span>{" "}
            matching entries.
          </p>
        </div>
        <div className="flex items-center gap-2 text-xs">
          <button
            onClick={() => setCollapsedTopics({})}
            className="ananta-btn-outline py-1.5 px-3 text-[11px]"
          >
            Expand All
          </button>
          <button
            onClick={() => {
              const next: Record<string, boolean> = {};
              for (const t of topics) next[t.slug] = true;
              setCollapsedTopics(next);
            }}
            className="ananta-btn-outline py-1.5 px-3 text-[11px]"
          >
            Collapse All
          </button>
        </div>
      </div>

      {/* Filters bar */}
      <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-4 grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-6 gap-2.5 text-xs">
        <div className="lg:col-span-2 relative">
          <Search className="h-3.5 w-3.5 absolute left-3 top-2.5 text-[var(--text-muted)]" />
          <input
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Filter by name, #ID, pattern, page..."
            className="w-full rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] pl-8 pr-3 py-1.5 font-mono text-xs focus:border-[var(--accent)] focus:outline-none"
          />
        </div>

        <select
          value={topicFilter}
          onChange={(e) => setTopicFilter(e.target.value)}
          aria-label="Filter by topic"
          className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1.5 font-mono text-xs"
        >
          <option value="all">All Topics ({topics.length})</option>
          {topics.map((t) => (
            <option key={t.slug} value={t.slug}>
              {t.name} ({t.totalEntries})
            </option>
          ))}
        </select>

        <select
          value={statusFilter}
          onChange={(e) => setStatusFilter(e.target.value)}
          aria-label="Filter by learning status"
          className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1.5 font-mono text-xs"
        >
          <option value="all">All Learning Status</option>
          <option value="solved">Solved / Mastered</option>
          <option value="unsolved">Unsolved</option>
          <option value="learning">Learning</option>
          <option value="revision">Revision Required</option>
          <option value="bookmarked">Bookmarked</option>
        </select>

        <select
          value={contentFilter}
          onChange={(e) => setContentFilter(e.target.value)}
          aria-label="Filter by content availability"
          className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1.5 font-mono text-xs"
        >
          <option value="all">All Content States</option>
          <option value="ready">Available Content</option>
          <option value="pending">Pending Content</option>
        </select>

        <div className="flex gap-2">
          <select
            value={diffFilter}
            onChange={(e) => setDiffFilter(e.target.value)}
            aria-label="Filter by difficulty"
            className="flex-1 rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2 py-1.5 font-mono text-xs"
          >
            <option value="all">All Diff</option>
            <option value="Easy">Easy</option>
            <option value="Medium">Medium</option>
            <option value="Hard">Hard</option>
            <option value="Theory">Theory</option>
            <option value="Unverified">Unverified</option>
          </select>
          <select
            value={sortBy}
            onChange={(e) =>
              setSortBy(
                e.target.value as "id" | "title" | "pages" | "approaches"
              )
            }
            aria-label="Sort by"
            className="flex-1 rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2 py-1.5 font-mono text-xs"
          >
            <option value="id">Sort: ID</option>
            <option value="title">Sort: Title</option>
            <option value="pages">Sort: Page</option>
            <option value="approaches">Sort: Approaches</option>
          </select>
        </div>

        <select
          value={patternFilter}
          onChange={(e) => setPatternFilter(e.target.value)}
          aria-label="Filter by DSA pattern"
          className="sm:col-span-2 lg:col-span-6 rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1.5 font-mono text-xs"
        >
          <option value="all">All DSA Patterns ({patternsList.length})</option>
          {patternsList.map((pat) => (
            <option key={pat} value={pat}>
              {pat}
            </option>
          ))}
        </select>
      </div>

      {/* Topic Accordion Tables */}
      <div className="space-y-4">
        {groupedByTopic.map(({ topic, items }) => {
          const isCollapsed = Boolean(collapsedTopics[topic.slug]);
          const solvedInGroup = mounted
            ? items.filter((e) => {
                const st = problems[e.id]?.status;
                return st === "solved" || st === "mastered";
              }).length
            : 0;

          return (
            <div
              key={topic.slug}
              className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] overflow-hidden"
            >
              <button
                onClick={() =>
                  setCollapsedTopics((prev) => ({
                    ...prev,
                    [topic.slug]: !prev[topic.slug],
                  }))
                }
                className="w-full flex items-center justify-between gap-3 px-4 py-3 bg-[var(--bg-tertiary)] hover:bg-[var(--bg-primary)] transition-colors text-left border-b border-[var(--border-subtle)]"
              >
                <div className="flex items-center gap-2.5 min-w-0">
                  {isCollapsed ? (
                    <ChevronRight className="h-4 w-4 shrink-0" />
                  ) : (
                    <ChevronDown className="h-4 w-4 shrink-0" />
                  )}
                  <span className="font-mono text-xs text-[var(--accent)] font-bold">
                    {String(topic.order).padStart(2, "0")}
                  </span>
                  <span className="font-display text-lg uppercase font-bold tracking-tight truncate">
                    {topic.name}
                  </span>
                  <span className="text-[11px] font-mono text-[var(--text-muted)]">
                    pp. {topic.sourcePages}
                  </span>
                </div>
                <div className="flex items-center gap-3 text-xs font-mono shrink-0">
                  <span className="text-[var(--optimal-fg)] font-semibold">
                    {solvedInGroup}/{items.length} solved
                  </span>
                  <Link
                    href={`/topics/${topic.slug}`}
                    onClick={(e) => e.stopPropagation()}
                    className="ananta-link text-[11px] uppercase tracking-wider"
                  >
                    Guide ↗
                  </Link>
                </div>
              </button>

              {!isCollapsed && (
                <div className="overflow-x-auto">
                  <table className="w-full text-left text-xs border-collapse">
                    <thead>
                      <tr className="border-b-2 border-[var(--border-strong)] font-mono text-[10px] uppercase tracking-wider text-[var(--text-muted)] bg-[var(--bg-primary)]">
                        <th className="py-2 px-3">ID</th>
                        <th className="py-2 px-3">Problem</th>
                        <th className="py-2 px-3 hidden md:table-cell">
                          Pattern / Subtopic
                        </th>
                        <th className="py-2 px-3">Approaches</th>
                        <th className="py-2 px-3">Content</th>
                        <th className="py-2 px-3">Pages</th>
                        <th className="py-2 px-3">Learning Status</th>
                        <th className="py-2 px-3 text-right">Actions</th>
                      </tr>
                    </thead>
                    <tbody className="divide-y divide-[var(--border-subtle)]">
                      {items.map((e) => {
                        const pState = mounted ? problems[e.id] : undefined;
                        const st: LearningStatus =
                          pState?.status ?? "not-started";
                        return (
                          <tr
                            key={e.id}
                            className="hover:bg-[var(--bg-primary)]/60"
                          >
                            <td className="py-2.5 px-3 font-mono text-[var(--text-muted)]">
                              #{e.id}
                            </td>
                            <td className="py-2.5 px-3">
                              <Link
                                href={`/problems/${e.topicSlug}/${e.slug}`}
                                className="font-semibold text-[var(--text-primary)] hover:text-[var(--accent)]"
                              >
                                {e.title}
                              </Link>
                              {e.kind === "theory" && (
                                <span className="ml-1.5 rounded-[1px] bg-[var(--neutral-bg)] px-1.5 py-0.5 font-mono text-[10px] uppercase text-[var(--neutral-fg)]">
                                  Theory
                                </span>
                              )}
                            </td>
                            <td className="py-2.5 px-3 hidden md:table-cell text-[var(--text-secondary)] max-w-[240px] truncate">
                              {e.patterns[0]}
                            </td>
                            <td className="py-2.5 px-3 font-mono text-center">
                              {e.approachesCount}
                            </td>
                            <td className="py-2.5 px-3">
                              {e.contentStatus !== "pending" ? (
                                <span className="inline-flex items-center gap-1 rounded-[1px] bg-[var(--optimal-bg)] border border-[var(--optimal-border)] px-2 py-0.5 font-mono text-[10px] uppercase font-medium text-[var(--optimal-fg)]">
                                  <CheckCircle2 className="h-2.5 w-2.5" />
                                  Ready
                                </span>
                              ) : (
                                <span className="inline-flex items-center gap-1 rounded-[1px] bg-[var(--bg-tertiary)] px-2 py-0.5 font-mono text-[10px] uppercase text-[var(--text-muted)]">
                                  <Clock className="h-2.5 w-2.5" />
                                  Pending
                                </span>
                              )}
                            </td>
                            <td className="py-2.5 px-3 font-mono text-[11px] text-[var(--text-muted)] whitespace-nowrap">
                              {e.sourcePageStart}–{e.sourcePageEnd}
                            </td>
                            <td className="py-2.5 px-3">
                              <select
                                value={st}
                                onChange={(ev) =>
                                  setProblemStatus(
                                    e.id,
                                    ev.target.value as LearningStatus
                                  )
                                }
                                aria-label={`Status for ${e.title}`}
                                className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2 py-1 font-mono text-[11px]"
                              >
                                <option value="not-started">Not Started</option>
                                <option value="learning">Learning</option>
                                <option value="solved">Solved</option>
                                <option value="needs-revision">
                                  Needs Revision
                                </option>
                                <option value="mastered">Mastered</option>
                              </select>
                            </td>
                            <td className="py-2.5 px-3 text-right whitespace-nowrap space-x-1">
                              <button
                                onClick={() => toggleBookmark(e.id)}
                                className={`rounded-[1px] p-1 border ${
                                  pState?.bookmarked
                                    ? "border-[var(--better-border)] bg-[var(--better-bg)] text-[var(--better-fg)]"
                                    : "border-[var(--border-subtle)] text-[var(--text-muted)] hover:text-[var(--text-primary)]"
                                }`}
                                title="Bookmark"
                              >
                                <Bookmark className="h-3.5 w-3.5" />
                              </button>
                              <button
                                onClick={() => toggleRevisionFlag(e.id)}
                                className={`rounded-[1px] p-1 border ${
                                  pState?.markedForRevision
                                    ? "border-[var(--brute-border)] bg-[var(--brute-bg)] text-[var(--brute-fg)]"
                                    : "border-[var(--border-subtle)] text-[var(--text-muted)] hover:text-[var(--text-primary)]"
                                }`}
                                title="Mark for revision"
                              >
                                <RotateCcw className="h-3.5 w-3.5" />
                              </button>
                            </td>
                          </tr>
                        );
                      })}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}
