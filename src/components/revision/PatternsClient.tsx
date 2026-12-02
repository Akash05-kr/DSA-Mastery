"use client";

import React, { useMemo, useState } from "react";
import Link from "next/link";
import { Layers, Search, AlertTriangle, CheckCircle2 } from "lucide-react";
import type { InventoryEntry, PatternItem } from "@/types/dsa";
import { CppCodeBlock } from "@/components/code-editor/CppCodeBlock";
import { EyebrowRule } from "@/components/ui/EditorialMarks";

export function PatternsClient({
  patterns,
  inventory,
}: {
  patterns: PatternItem[];
  inventory: InventoryEntry[];
}) {
  const [search, setSearch] = useState("");
  const [selectedSlug, setSelectedSlug] = useState(patterns[0]?.slug || "");

  const invMap = useMemo(
    () => new Map(inventory.map((e) => [e.id, e])),
    [inventory]
  );

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    if (!q) return patterns;
    return patterns.filter(
      (p) =>
        p.name.toLowerCase().includes(q) ||
        p.category.toLowerCase().includes(q) ||
        p.keywords.some((k) => k.toLowerCase().includes(q))
    );
  }, [patterns, search]);

  const active =
    patterns.find((p) => p.slug === selectedSlug) || filtered[0] || patterns[0];

  return (
    <div className="mx-auto max-w-7xl px-4 sm:px-6 py-8 space-y-6">
      <EyebrowRule
        index="05"
        label="Pattern Recognition Matrix"
        rightText={`${patterns.length} ARCHETYPES`}
      />
      <div className="border-b-2 border-[var(--border-strong)] pb-4 flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="font-display text-4xl font-extrabold uppercase tracking-tight flex items-center gap-2">
            <Layers className="h-6 w-6 text-[var(--accent)]" />
            Pattern Recognition Library ({patterns.length})
          </h1>
          <p className="text-xs text-[var(--text-secondary)] mt-1">
            Learn how to spot the underlying DSA pattern from problem keywords,
            constraints, and C++17 templates.
          </p>
        </div>

        <div className="relative w-full sm:w-72">
          <Search className="h-3.5 w-3.5 absolute left-3 top-2.5 text-[var(--text-muted)]" />
          <input
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Filter patterns or keywords..."
            className="w-full rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] pl-8 pr-3 py-1.5 font-mono text-xs focus:border-[var(--accent)] focus:outline-none"
          />
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left Pattern List */}
        <div className="lg:col-span-4 space-y-1.5 max-h-[70vh] overflow-y-auto pr-1">
          {filtered.map((p) => (
            <button
              key={p.id}
              onClick={() => setSelectedSlug(p.slug)}
              className={`w-full text-left rounded-[2px] border p-3 transition-colors ${
                active?.slug === p.slug
                  ? "border-[var(--accent)] bg-[var(--accent-soft)]"
                  : "border-[var(--border-subtle)] bg-[var(--bg-secondary)] hover:border-[var(--border-strong)]"
              }`}
            >
              <div className="font-display text-base uppercase font-bold tracking-tight text-[var(--text-primary)]">
                {p.name}
              </div>
              <div className="font-mono text-[11px] text-[var(--text-secondary)] mt-0.5">
                {p.category} · {p.relatedProblemIds.length} syllabus problems
              </div>
            </button>
          ))}
        </div>

        {/* Right Detail Panel */}
        {active && (
          <div className="lg:col-span-8 rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-6 space-y-5">
            <div>
              <div className="text-xs font-mono uppercase tracking-wider text-[var(--accent)]">
                {active.category}
              </div>
              <h2 className="font-display text-3xl font-extrabold uppercase tracking-tight mt-1">
                {active.name}
              </h2>
              <p className="text-sm text-[var(--text-primary)] mt-2 leading-relaxed">
                {active.explanation}
              </p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
              <div className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] p-4 space-y-1.5">
                <div className="font-mono text-[11px] uppercase tracking-wider font-bold text-[var(--optimal-fg)] flex items-center gap-1.5">
                  <CheckCircle2 className="h-3.5 w-3.5" />
                  When to Use
                </div>
                <ul className="list-disc pl-4 space-y-1 text-[var(--text-secondary)]">
                  {active.whenToUse.map((u, i) => (
                    <li key={i}>{u}</li>
                  ))}
                </ul>
              </div>

              <div className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] p-4 space-y-1.5">
                <div className="font-mono text-[11px] uppercase tracking-wider font-bold text-[var(--accent)]">
                  How to Recognize It
                </div>
                <ul className="list-disc pl-4 space-y-1 text-[var(--text-secondary)]">
                  {active.howToRecognize.map((u, i) => (
                    <li key={i}>{u}</li>
                  ))}
                </ul>
                <div className="pt-1 text-[11px] font-mono text-[var(--text-muted)]">
                  Constraints: {active.commonConstraints}
                </div>
              </div>
            </div>

            <div>
              <div className="font-mono text-[11px] uppercase tracking-wider font-bold mb-2">
                Generic C++17 Template
              </div>
              <CppCodeBlock
                code={active.cppTemplate}
                title={`${active.name} Template`}
                filename={`${active.slug}.cpp`}
                compact
              />
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs">
              <div className="rounded-[1px] border border-[var(--brute-border)] bg-[var(--brute-bg)] p-3 space-y-1">
                <div className="font-mono text-[11px] uppercase tracking-wider font-bold text-[var(--brute-fg)] flex items-center gap-1.5">
                  <AlertTriangle className="h-3.5 w-3.5" />
                  Common Mistakes
                </div>
                <ul className="list-disc pl-4 space-y-1">
                  {active.commonMistakes.map((m, i) => (
                    <li key={i}>{m}</li>
                  ))}
                </ul>
              </div>

              <div className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-3 space-y-1">
                <div className="font-mono text-[11px] uppercase tracking-wider font-bold">
                  When NOT to Use
                </div>
                <ul className="list-disc pl-4 space-y-1 text-[var(--text-secondary)]">
                  {active.whenNotToUse.map((w, i) => (
                    <li key={i}>{w}</li>
                  ))}
                </ul>
              </div>
            </div>

            <div className="space-y-2">
              <div className="font-mono text-[11px] uppercase tracking-wider font-bold">
                Related Syllabus Problems
              </div>
              <div className="flex flex-wrap gap-2">
                {active.relatedProblemIds.map((id) => {
                  const e = invMap.get(id);
                  if (!e) return null;
                  return (
                    <Link
                      key={id}
                      href={`/problems/${e.topicSlug}/${e.slug}`}
                      className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] px-2.5 py-1 text-xs hover:border-[var(--accent)]"
                    >
                      <span className="font-mono text-[var(--accent)] mr-1">
                        #{e.id}
                      </span>
                      {e.title}
                    </Link>
                  );
                })}
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
