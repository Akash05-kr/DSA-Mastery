"use client";

import React, { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { ArrowRight, ArrowUpRight, ShieldCheck } from "lucide-react";
import {
  Bar,
  BarChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import type { InventoryEntry, TopicMeta } from "@/types/dsa";
import { computeStreak, useProgressStore } from "@/store/progressStore";
import {
  CircuitDivider,
  EyebrowRule,
  TiltedStrip,
} from "@/components/ui/EditorialMarks";

interface DashboardClientProps {
  inventory: InventoryEntry[];
  topics: TopicMeta[];
  coverageSummary: {
    totalSourceEntries: number;
    totalMigrated: number;
    totalNewlyCreated: number;
    totalVerified: number;
    totalPending: number;
    totalApproaches: number;
    totalDryRuns: number;
  };
}

export function DashboardClient({
  inventory,
  topics,
  coverageSummary,
}: DashboardClientProps) {
  const [mounted, setMounted] = useState(false);

  const problems = useProgressStore((s) => s.problems);
  const activity = useProgressStore((s) => s.activity);
  const activeDates = useProgressStore((s) => s.activeDates);
  const lastStudiedId = useProgressStore((s) => s.lastStudiedProblemId);
  const user = useProgressStore((s) => s.user);
  const targetTrack = useProgressStore((s) => s.targetTrack);
  const dailyGoal = useProgressStore((s) => s.dailyGoal);
  const submissions = useProgressStore((s) => s.submissions);
  const openAuthModal = useProgressStore((s) => s.openAuthModal);

  const timeGreeting = useMemo(() => {
    const h = new Date().getHours();
    if (h < 12) return "morning";
    if (h < 17) return "afternoon";
    return "evening";
  }, []);

  const firstName = mounted && user ? user.name.split(/\s+/)[0] : null;

  useEffect(() => {
    setMounted(true);
  }, []);

  const stats = useMemo(() => {
    if (!mounted) {
      return {
        solved: 0,
        learning: 0,
        needsRevision: 0,
        mastered: 0,
        unattempted: inventory.length,
        bookmarkedCount: 0,
        completionPct: 0,
        streak: 0,
      };
    }

    let solved = 0;
    let learning = 0;
    let needsRevision = 0;
    let mastered = 0;
    let bookmarkedCount = 0;

    for (const entry of inventory) {
      const p = problems[entry.id];
      if (!p) continue;
      if (p.bookmarked) bookmarkedCount++;
      if (p.status === "solved") solved++;
      else if (p.status === "mastered") mastered++;
      else if (p.status === "learning") learning++;
      else if (p.status === "needs-revision") needsRevision++;
    }

    const done = solved + mastered;
    const attempted = done + learning + needsRevision;
    return {
      solved: done,
      learning,
      needsRevision,
      mastered,
      unattempted: inventory.length - attempted,
      bookmarkedCount,
      completionPct: inventory.length
        ? Math.round((done / inventory.length) * 1000) / 10
        : 0,
      streak: computeStreak(activeDates),
    };
  }, [mounted, inventory, problems, activeDates]);

  const invById = useMemo(() => {
    const m = new Map<number, InventoryEntry>();
    for (const e of inventory) m.set(e.id, e);
    return m;
  }, [inventory]);

  const lastStudied = useMemo(() => {
    if (!mounted || !lastStudiedId) return inventory[0];
    return invById.get(lastStudiedId) || inventory[0];
  }, [mounted, lastStudiedId, invById, inventory]);

  const revisionQueue = useMemo(() => {
    if (!mounted) return [];
    const now = Date.now();
    return inventory
      .filter((e) => {
        const p = problems[e.id];
        if (!p) return false;
        if (p.markedForRevision || p.status === "needs-revision") return true;
        if (p.nextRevisionAt && new Date(p.nextRevisionAt).getTime() <= now) {
          return true;
        }
        return false;
      })
      .slice(0, 8);
  }, [mounted, inventory, problems]);

  const bookmarkedList = useMemo(() => {
    if (!mounted) return [];
    return inventory.filter((e) => problems[e.id]?.bookmarked).slice(0, 8);
  }, [mounted, inventory, problems]);

  const topicBreakdown = useMemo(() => {
    return topics.map((t, idx) => {
      const items = inventory.filter((e) => e.topicSlug === t.slug);
      const ready = items.filter((e) => e.contentStatus !== "pending").length;
      const solved = mounted
        ? items.filter((e) => {
            const st = problems[e.id]?.status;
            return st === "solved" || st === "mastered";
          }).length
        : 0;
      const weakSignals = mounted
        ? items.filter((e) => {
            const p = problems[e.id];
            return p && (p.confidence <= 2 || p.status === "needs-revision");
          }).length
        : 0;
      const shortNames: Record<string, string> = {
        "basics-mathematics-hashing": "Basics",
        sorting: "Sorting",
        arrays: "Arrays",
        "binary-search": "Bin Search",
        strings: "Strings",
        "linked-lists": "LinkedList",
        "recursion-backtracking": "Recursion",
        "bit-manipulation": "Bit Manip",
        "stacks-and-queues": "Stack/Q",
        "sliding-window-two-pointers": "Sliding Win",
        "heaps-priority-queues": "Heaps",
        greedy: "Greedy",
        "binary-trees": "Bin Trees",
        "binary-search-trees": "BST",
        graphs: "Graphs",
        "dynamic-programming": "DP",
        tries: "Tries",
      };
      return {
        indexLabel: String(idx + 1).padStart(2, "0"),
        slug: t.slug,
        name: t.name,
        shortName: shortNames[t.slug] || t.name.split(",")[0].slice(0, 10),
        total: items.length,
        ready,
        solved,
        weakSignals,
        pct: items.length ? Math.round((solved / items.length) * 100) : 0,
      };
    });
  }, [topics, inventory, mounted, problems]);

  const weakTopics = useMemo(
    () =>
      topicBreakdown
        .filter((t) => t.weakSignals > 0)
        .sort((a, b) => b.weakSignals - a.weakSignals)
        .slice(0, 4),
    [topicBreakdown]
  );

  const kpis = [
    {
      label: "Problems Solved",
      value: `${stats.solved}`,
      note: `${stats.completionPct}% of ${inventory.length}`,
      accent: "text-[var(--optimal-fg)]",
    },
    {
      label: "In Progress",
      value: `${stats.learning}`,
      note: "Active learning",
      accent: "text-[var(--saffron-text)]",
    },
    {
      label: "Remaining",
      value: `${stats.unattempted}`,
      note: "Unattempted",
      accent: "text-[var(--text-primary)]",
    },
    {
      label: "Revision Due",
      value: `${revisionQueue.length}`,
      note: "Spaced queue",
      accent: "text-[var(--better-fg)]",
    },
    {
      label: "Bookmarked",
      value: `${stats.bookmarkedCount}`,
      note: "Saved items",
      accent: "text-[var(--neutral-fg)]",
    },
    {
      label: "Study Streak",
      value: `${stats.streak}d`,
      note: `${mounted ? activeDates.length : 0} active days`,
      accent: "text-[var(--brute-fg)]",
    },
  ];

  return (
    <div className="mx-auto max-w-7xl px-4 sm:px-8 py-8 space-y-8">
      {/* Editorial Hero Header */}
      <section className="space-y-5 border-b border-[var(--border-strong)] pb-7">
        <EyebrowRule
          index="A2Z"
          label={
            firstName
              ? `${user!.name}'s Personal Prep Workspace`
              : "C++17 Interview Preparation Broadsheet"
          }
          rightText={
            firstName
              ? `${targetTrack.toUpperCase()} · GOAL ${dailyGoal}/DAY`
              : `${coverageSummary.totalSourceEntries} ENTRIES · 17 CHAPTERS`
          }
        />

        <div className="flex flex-col lg:flex-row lg:items-end justify-between gap-6">
          <div className="space-y-2 max-w-3xl">
            <div className="flex flex-wrap items-center gap-2">
              <TiltedStrip tone="saffron">432 / 432 Verified</TiltedStrip>
              <TiltedStrip tone="navy">
                {firstName
                  ? `${submissions.length} Saved Runs`
                  : "Public · Save via OTP"}
              </TiltedStrip>
            </div>
            <h1 className="font-display text-4xl sm:text-5xl lg:text-[56px] font-extrabold uppercase tracking-[-0.03em] leading-[0.9] text-[var(--text-primary)]">
              {firstName ? (
                <>
                  WELCOME BACK,{" "}
                  <em className="font-serif italic font-normal normal-case tracking-normal text-[var(--saffron-text)]">
                    {firstName}.
                  </em>
                </>
              ) : (
                <>
                  LEARNING{" "}
                  <em className="font-serif italic font-normal normal-case tracking-normal text-[var(--saffron-text)]">
                    and mastery log.
                  </em>
                </>
              )}
            </h1>
            <p className="text-base text-[var(--text-secondary)] max-w-2xl leading-relaxed">
              {firstName
                ? `Good ${timeGreeting}, ${firstName} — you have ${stats.solved} solved entries on a ${stats.streak}d streak toward your ${dailyGoal}/day target. All progress & C++ submissions are synced.`
                : "Open for everyone to read and learn — 432 Striver A2Z problems backed by verified C++17 code, interactive dry runs, and an AI Socratic coach. Verify once with Name + Phone OTP before submitting to save your progress."}
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3 shrink-0">
            {lastStudied && (
              <Link
                href={`/problems/${lastStudied.topicSlug}/${lastStudied.slug}`}
                className="ananta-btn px-5 py-3"
              >
                <span>
                  {mounted && lastStudiedId
                    ? `Continue #${lastStudied.id}`
                    : `Start #1 · ${lastStudied.title}`}
                </span>
                <ArrowRight className="h-3.5 w-3.5" />
              </Link>
            )}
            {!firstName && mounted && (
              <button
                onClick={() =>
                  openAuthModal(
                    "Personalize your DSA Mastery dashboard and save your progress with Name, Phone & OTP."
                  )
                }
                className="ananta-btn-outline px-4 py-3"
              >
                <span>Personalize / Sign In</span>
                <ArrowUpRight className="h-3.5 w-3.5" />
              </button>
            )}
            <Link href="/sheet" className="ananta-btn-outline px-4 py-3">
              <span>Complete DSA Sheet</span>
              <ArrowUpRight className="h-3.5 w-3.5" />
            </Link>
          </div>
        </div>
      </section>

      {/* Rule-Separated Ananta KPI Strip */}
      <section className="space-y-3">
        <EyebrowRule index="01" label="Personal Progress Telemetry" />
        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 border border-[var(--border-strong)] bg-[var(--bg-elevated)] divide-y sm:divide-y-0 sm:divide-x divide-[var(--border-subtle)]">
          {kpis.map((kpi) => (
            <div key={kpi.label} className="p-4 space-y-1">
              <div className="font-mono text-[10px] uppercase tracking-[0.08em] text-[var(--text-muted)]">
                {kpi.label}
              </div>
              <div
                className={`font-display text-3xl sm:text-4xl font-extrabold tracking-tight leading-none ${kpi.accent}`}
              >
                {kpi.value}
              </div>
              <div className="font-mono text-[10px] text-[var(--text-secondary)] pt-0.5">
                {kpi.note}
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Signature Ananta Midnight Navy Verification Band */}
      <section className="bg-[#13204a] text-[#f7f0e3] border border-[#13204a] p-5 sm:p-6 flex flex-wrap items-center justify-between gap-4">
        <div className="flex items-start gap-3 max-w-3xl">
          <ShieldCheck className="h-5 w-5 text-[#f07800] shrink-0 mt-0.5" />
          <div className="space-y-1">
            <div className="font-mono text-[11px] uppercase tracking-[0.1em] text-[#f07800]">
              Content Readiness Ledger
            </div>
            <p className="text-sm text-[#f7f0e3]/90 leading-relaxed">
              <strong className="font-mono">
                {coverageSummary.totalMigrated + coverageSummary.totalNewlyCreated}
              </strong>{" "}
              of{" "}
              <strong className="font-mono">
                {coverageSummary.totalSourceEntries}
              </strong>{" "}
              entries published ({coverageSummary.totalMigrated} migrated,{" "}
              {coverageSummary.totalNewlyCreated} newly authored,{" "}
              {coverageSummary.totalApproaches} C++17 approaches,{" "}
              {coverageSummary.totalDryRuns} interactive dry-run traces). Pending:{" "}
              <strong className="font-mono text-[#34d375]">
                {coverageSummary.totalPending}
              </strong>
              .
            </p>
          </div>
        </div>
        <Link
          href="/coverage"
          className="inline-flex items-center gap-1.5 border border-[#f7f0e3]/50 px-4 py-2 font-mono text-[11px] uppercase tracking-[0.08em] text-[#f7f0e3] hover:bg-[#f07800] hover:border-[#f07800] hover:text-[#16181d] transition-colors"
        >
          Coverage &amp; Corrections
          <ArrowUpRight className="h-3.5 w-3.5" />
        </Link>
      </section>

      <CircuitDivider />

      {/* Analytics + Action Queues */}
      <section className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 border border-[var(--border-strong)] bg-[var(--bg-elevated)] p-5 space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[var(--border-subtle)] pb-3">
            <div>
              <div className="font-mono text-[10px] uppercase tracking-[0.1em] text-[var(--saffron-text)]">
                02 / Topic Telemetry
              </div>
              <h2 className="font-display text-2xl font-extrabold uppercase tracking-tight">
                COVERAGE <em className="font-serif italic font-normal normal-case">and solved breakdown</em>
              </h2>
            </div>
            <div className="flex flex-wrap items-center gap-3 font-mono text-[10px] uppercase tracking-wider text-[var(--text-secondary)]">
              <span className="inline-flex items-center gap-1.5">
                <span className="h-2.5 w-2.5 bg-[var(--border-strong)]" />
                Syllabus
              </span>
              <span className="inline-flex items-center gap-1.5">
                <span className="h-2.5 w-2.5 bg-[var(--accent)]" />
                Ready
              </span>
              <span className="inline-flex items-center gap-1.5">
                <span className="h-2.5 w-2.5 bg-[var(--optimal-fg)]" />
                Solved
              </span>
            </div>
          </div>

          <div className="h-72 w-full">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart
                data={topicBreakdown}
                margin={{ top: 8, right: 8, left: -16, bottom: 26 }}
              >
                <CartesianGrid
                  strokeDasharray="3 3"
                  stroke="var(--border-subtle)"
                  vertical={false}
                />
                <XAxis
                  dataKey="shortName"
                  tick={{ fill: "var(--text-secondary)", fontSize: 10 }}
                  angle={-30}
                  textAnchor="end"
                  interval={0}
                />
                <YAxis tick={{ fill: "var(--text-secondary)", fontSize: 11 }} />
                <Tooltip
                  contentStyle={{
                    backgroundColor: "var(--bg-elevated)",
                    borderColor: "var(--border-strong)",
                    borderRadius: "1px",
                    fontSize: "12px",
                  }}
                />
                <Bar dataKey="total" name="Total Syllabus" fill="var(--border-strong)" />
                <Bar dataKey="ready" name="Content Ready" fill="var(--accent)" />
                <Bar dataKey="solved" name="Personally Solved" fill="var(--optimal-fg)" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Queues */}
        <div className="space-y-5">
          <div className="border border-[var(--border-strong)] bg-[var(--bg-elevated)] p-4 space-y-3">
            <div className="flex items-center justify-between border-b border-[var(--border-subtle)] pb-2">
              <span className="font-mono text-[11px] font-medium uppercase tracking-[0.08em]">
                Revision Queue
              </span>
              <Link href="/bookmarks?tab=revision" className="ananta-link text-[10px]">
                View All ↗
              </Link>
            </div>
            {revisionQueue.length === 0 ? (
              <p className="text-xs text-[var(--text-muted)] leading-relaxed">
                Queue clear. Mark any entry &ldquo;Needs Revision&rdquo; or rate cards in Revision Mode to schedule reviews.
              </p>
            ) : (
              <div className="divide-y divide-[var(--border-subtle)]">
                {revisionQueue.map((item) => (
                  <Link
                    key={item.id}
                    href={`/problems/${item.topicSlug}/${item.slug}`}
                    className="flex items-center justify-between py-2 text-xs hover:text-[var(--saffron-text)] transition-colors"
                  >
                    <span className="truncate">
                      <span className="font-mono text-[var(--saffron-text)] mr-2">
                        #{item.id}
                      </span>
                      {item.title}
                    </span>
                    <ArrowRight className="h-3 w-3 shrink-0" />
                  </Link>
                ))}
              </div>
            )}
          </div>

          <div className="border border-[var(--border-strong)] bg-[var(--bg-elevated)] p-4 space-y-3">
            <div className="flex items-center justify-between border-b border-[var(--border-subtle)] pb-2">
              <span className="font-mono text-[11px] font-medium uppercase tracking-[0.08em]">
                Bookmarks
              </span>
              <Link href="/bookmarks" className="ananta-link text-[10px]">
                Manage ↗
              </Link>
            </div>
            {bookmarkedList.length === 0 ? (
              <p className="text-xs text-[var(--text-muted)]">
                No bookmarks yet. Save high-signal problems as you study.
              </p>
            ) : (
              <div className="divide-y divide-[var(--border-subtle)]">
                {bookmarkedList.map((item) => (
                  <Link
                    key={item.id}
                    href={`/problems/${item.topicSlug}/${item.slug}`}
                    className="flex items-center justify-between py-2 text-xs hover:text-[var(--saffron-text)] transition-colors"
                  >
                    <span className="truncate">
                      #{item.id} {item.title}
                    </span>
                    <span className="font-mono text-[10px] text-[var(--text-muted)]">
                      {item.topic.split(",")[0]}
                    </span>
                  </Link>
                ))}
              </div>
            )}
          </div>

          {weakTopics.length > 0 && (
            <div className="border border-[var(--brute-border)] bg-[var(--brute-bg)] p-4 space-y-2">
              <div className="font-mono text-[11px] font-semibold uppercase tracking-[0.08em] text-[var(--brute-fg)]">
                Weak Areas Flagged
              </div>
              <div className="divide-y divide-[var(--brute-border)] text-xs">
                {weakTopics.map((wt) => (
                  <Link
                    key={wt.slug}
                    href={`/topics/${wt.slug}`}
                    className="flex items-center justify-between py-1.5 text-[var(--brute-fg)] hover:underline"
                  >
                    <span>{wt.name}</span>
                    <span className="font-mono">{wt.weakSignals}</span>
                  </Link>
                ))}
              </div>
            </div>
          )}
        </div>
      </section>

      {/* Editorial 17-Chapter Index */}
      <section className="space-y-4">
        <EyebrowRule
          index="03"
          label="All 17 Syllabus Chapters"
          rightText="CLICK ANY CHAPTER TO EXPLORE"
        />

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <div className="lg:col-span-2 grid grid-cols-1 sm:grid-cols-2 border-t border-l border-[var(--border-strong)] bg-[var(--bg-elevated)]">
            {topicBreakdown.map((t) => (
              <Link
                key={t.slug}
                href={`/topics/${t.slug}`}
                className="border-r border-b border-[var(--border-subtle)] p-4 hover:bg-[var(--bg-secondary)] transition-colors space-y-2.5 group"
              >
                <div className="flex items-center justify-between gap-2">
                  <span className="font-mono text-[11px] font-semibold text-[var(--saffron-text)]">
                    CH {t.indexLabel}
                  </span>
                  <span className="font-mono text-[11px] text-[var(--text-muted)]">
                    {t.solved}/{t.total} SOLVED
                  </span>
                </div>
                <div className="font-display text-lg font-bold uppercase tracking-tight group-hover:text-[var(--saffron-text)] transition-colors truncate">
                  {t.name}
                </div>
                <div className="h-1 w-full bg-[var(--bg-tertiary)] overflow-hidden">
                  <div
                    className="h-full bg-[var(--optimal-fg)] transition-all"
                    style={{ width: `${t.pct}%` }}
                  />
                </div>
                <div className="flex items-center justify-between font-mono text-[10px] uppercase tracking-wider text-[var(--text-muted)]">
                  <span>Ready: {t.ready}/{t.total}</span>
                  <span className="text-[var(--optimal-fg)]">{t.pct}%</span>
                </div>
              </Link>
            ))}
          </div>

          <div className="border border-[var(--border-strong)] bg-[var(--bg-elevated)] p-4 space-y-3 h-fit">
            <div className="font-mono text-[11px] font-medium uppercase tracking-[0.08em] border-b border-[var(--border-subtle)] pb-2">
              Recent Study Log
            </div>
            {!mounted || activity.length === 0 ? (
              <p className="text-xs text-[var(--text-muted)] leading-relaxed">
                No recent study events recorded yet. Open any problem and update your status or notes to populate this git-style activity feed.
              </p>
            ) : (
              <div className="space-y-3 max-h-[540px] overflow-y-auto pl-3 border-l border-[var(--border-strong)]">
                {activity.slice(0, 12).map((evt) => {
                  const entry = invById.get(evt.problemId);
                  return (
                    <div key={evt.id} className="relative text-xs">
                      <span
                        className="absolute -left-[17px] top-1.5 h-2 w-2 border border-[var(--accent)] bg-[var(--bg-primary)] rounded-full"
                        aria-hidden="true"
                      />
                      <div className="font-medium truncate">
                        {entry ? (
                          <Link
                            href={`/problems/${entry.topicSlug}/${entry.slug}`}
                            className="hover:text-[var(--saffron-text)]"
                          >
                            #{entry.id} {entry.title}
                          </Link>
                        ) : (
                          `Problem #${evt.problemId}`
                        )}
                      </div>
                      <div className="flex items-center justify-between font-mono text-[10px] text-[var(--text-muted)] mt-0.5">
                        <span>{evt.action}</span>
                        <span>{new Date(evt.timestamp).toLocaleDateString()}</span>
                      </div>
                    </div>
                  );
                })}
              </div>
            )}
          </div>
        </div>
      </section>
    </div>
  );
}
