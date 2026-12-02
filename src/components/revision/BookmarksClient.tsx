"use client";

import React, { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { ArrowRight, Bookmark, Check, RotateCcw } from "lucide-react";
import type { InventoryEntry, RecallRating } from "@/types/dsa";
import { useProgressStore } from "@/store/progressStore";
import { EyebrowRule } from "@/components/ui/EditorialMarks";

export function BookmarksClient({ inventory }: { inventory: InventoryEntry[] }) {
  const [mounted, setMounted] = useState(false);
  const [tab, setTab] = useState<"bookmarks" | "revision">("bookmarks");

  const problems = useProgressStore((s) => s.problems);
  const toggleBookmark = useProgressStore((s) => s.toggleBookmark);
  const reviewProblem = useProgressStore((s) => s.reviewProblem);

  useEffect(() => {
    setMounted(true);
    if (
      typeof window !== "undefined" &&
      new URLSearchParams(window.location.search).get("tab") === "revision"
    ) {
      setTab("revision");
    }
  }, []);

  const bookmarked = useMemo(() => {
    if (!mounted) return [];
    return inventory.filter((e) => problems[e.id]?.bookmarked);
  }, [mounted, inventory, problems]);

  const revisionQueue = useMemo(() => {
    if (!mounted) return [];
    const now = Date.now();
    return inventory.filter((e) => {
      const p = problems[e.id];
      if (!p) return false;
      if (p.markedForRevision || p.status === "needs-revision") return true;
      if (p.nextRevisionAt && new Date(p.nextRevisionAt).getTime() <= now) {
        return true;
      }
      return false;
    });
  }, [mounted, inventory, problems]);

  const activeList = tab === "bookmarks" ? bookmarked : revisionQueue;

  return (
    <div className="mx-auto max-w-5xl px-4 sm:px-6 py-8 space-y-6">
      <EyebrowRule
        index="08"
        label="Queue & Ledger"
        rightText="SPACED REPETITION"
      />
      <div className="border-b-2 border-[var(--border-strong)] pb-4 flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="font-display text-4xl font-extrabold uppercase tracking-tight">
            Bookmarks &amp; Revision Queue
          </h1>
          <p className="text-xs text-[var(--text-secondary)] mt-1">
            Intervals follow the 1 → 3 → 7 → 14 → 30 day ladder adjusted by your
            recall rating.
          </p>
        </div>

        <div className="inline-flex rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-1 text-xs">
          <button
            onClick={() => setTab("bookmarks")}
            className={`inline-flex items-center gap-1.5 rounded-[1px] px-3 py-1.5 font-mono text-[11px] uppercase tracking-wider font-medium ${
              tab === "bookmarks"
                ? "bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                : "text-[var(--text-secondary)]"
            }`}
          >
            <Bookmark className="h-3.5 w-3.5" />
            Bookmarks ({bookmarked.length})
          </button>
          <button
            onClick={() => setTab("revision")}
            className={`inline-flex items-center gap-1.5 rounded-[1px] px-3 py-1.5 font-mono text-[11px] uppercase tracking-wider font-medium ${
              tab === "revision"
                ? "bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                : "text-[var(--text-secondary)]"
            }`}
          >
            <RotateCcw className="h-3.5 w-3.5" />
            Revision Queue ({revisionQueue.length})
          </button>
        </div>
      </div>

      {activeList.length === 0 ? (
        <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-8 text-center space-y-3">
          <p className="text-sm text-[var(--text-secondary)]">
            {tab === "bookmarks"
              ? "No bookmarked problems yet."
              : "No problems due for revision right now."}
          </p>
          <Link
            href="/sheet"
            className="ananta-btn-outline inline-flex items-center gap-1.5 text-[11px]"
          >
            Browse Complete DSA Sheet <ArrowRight className="h-3.5 w-3.5" />
          </Link>
        </div>
      ) : (
        <div className="space-y-2.5">
          {activeList.map((e) => {
            const p = problems[e.id];
            return (
              <div
                key={e.id}
                className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-4 flex flex-wrap items-center justify-between gap-3"
              >
                <div className="min-w-0 space-y-1">
                  <Link
                    href={`/problems/${e.topicSlug}/${e.slug}`}
                    className="font-semibold text-sm hover:text-[var(--accent)]"
                  >
                    <span className="font-mono text-[var(--accent)] mr-2">
                      #{e.id}
                    </span>
                    {e.title}
                  </Link>
                  <div className="font-mono text-xs text-[var(--text-secondary)]">
                    {e.topic} · Interval: {p?.intervalDays || 1}d ·{" "}
                    {p?.nextRevisionAt
                      ? `Next: ${new Date(p.nextRevisionAt).toLocaleDateString()}`
                      : "Due now"}
                  </div>
                </div>

                <div className="flex items-center gap-1.5 text-xs">
                  {tab === "revision" ? (
                    (["again", "hard", "good", "easy"] as RecallRating[]).map(
                      (r) => (
                        <button
                          key={r}
                          onClick={() => reviewProblem(e.id, r)}
                          className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono text-[11px] uppercase hover:border-[var(--accent)]"
                        >
                          {r}
                        </button>
                      )
                    )
                  ) : (
                    <button
                      onClick={() => toggleBookmark(e.id)}
                      className="inline-flex items-center gap-1 rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1 font-mono text-[11px] uppercase text-[var(--text-secondary)] hover:text-[var(--brute-fg)]"
                    >
                      <Check className="h-3 w-3" />
                      Remove
                    </button>
                  )}
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
