"use client";

import React, { useMemo, useState } from "react";
import { BookOpen, Search } from "lucide-react";
import type { CheatSheetData, CodeTemplate, StlEntry } from "@/lib/content";
import { CppCodeBlock } from "@/components/code-editor/CppCodeBlock";
import { EyebrowRule } from "@/components/ui/EditorialMarks";

interface CheatsheetsClientProps {
  stl: StlEntry[];
  templates: CodeTemplate[];
  cheatsheets: CheatSheetData;
}

export function CheatsheetsClient({
  stl,
  templates,
  cheatsheets,
}: CheatsheetsClientProps) {
  const [tab, setTab] = useState<"stl" | "templates" | "cheats">("stl");
  const [query, setQuery] = useState("");
  const [stlKind, setStlKind] = useState<"all" | "container" | "algorithm">(
    "all"
  );

  const filteredStl = useMemo(() => {
    const q = query.trim().toLowerCase();
    return stl.filter((s) => {
      if (stlKind !== "all" && s.category !== stlKind) return false;
      if (!q) return true;
      return `${s.name} ${s.header} ${s.whenToUse} ${s.syntax}`
        .toLowerCase()
        .includes(q);
    });
  }, [stl, stlKind, query]);

  const filteredTemplates = useMemo(() => {
    const q = query.trim().toLowerCase();
    if (!q) return templates;
    return templates.filter((t) =>
      `${t.title} ${t.category} ${t.description}`.toLowerCase().includes(q)
    );
  }, [templates, query]);

  return (
    <div className="mx-auto max-w-6xl px-4 sm:px-6 py-8 space-y-6">
      <EyebrowRule
        index="07"
        label="STL & Complexity Desk"
        rightText="C++17 MANUAL"
      />
      <div className="border-b-2 border-[var(--border-strong)] pb-4 flex flex-wrap items-end justify-between gap-3">
        <div>
          <h1 className="font-display text-4xl font-extrabold uppercase tracking-tight flex items-center gap-2">
            <BookOpen className="h-6 w-6 text-[var(--accent)]" />
            STL Reference, Templates &amp; Cheat Sheets
          </h1>
          <p className="text-xs text-[var(--text-secondary)] mt-1">
            Searchable containers, algorithms, reusable templates, complexity
            tables, and edge-case checklists.
          </p>
        </div>

        <div className="inline-flex rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-1 text-xs">
          {[
            { id: "stl", label: `STL (${stl.length})` },
            { id: "templates", label: `Templates (${templates.length})` },
            { id: "cheats", label: "Cheat Sheets" },
          ].map((t) => (
            <button
              key={t.id}
              onClick={() => setTab(t.id as typeof tab)}
              className={`rounded-[1px] px-3 py-1.5 font-mono text-[11px] uppercase tracking-wider font-medium ${
                tab === t.id
                  ? "bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                  : "text-[var(--text-secondary)]"
              }`}
            >
              {t.label}
            </button>
          ))}
        </div>
      </div>

      {tab !== "cheats" && (
        <div className="flex flex-wrap items-center gap-3">
          <div className="relative flex-1 min-w-[220px]">
            <Search className="h-3.5 w-3.5 absolute left-3 top-2.5 text-[var(--text-muted)]" />
            <input
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder={
                tab === "stl"
                  ? "Search STL containers, algorithms, syntax..."
                  : "Search algorithm templates..."
              }
              className="w-full rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] pl-8 pr-3 py-1.5 font-mono text-xs focus:border-[var(--accent)] focus:outline-none"
            />
          </div>
          {tab === "stl" && (
            <select
              value={stlKind}
              onChange={(e) => setStlKind(e.target.value as typeof stlKind)}
              className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] px-3 py-1.5 font-mono text-xs"
            >
              <option value="all">All STL</option>
              <option value="container">Containers</option>
              <option value="algorithm">Algorithms</option>
            </select>
          )}
        </div>
      )}

      {tab === "stl" && (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {filteredStl.map((item) => (
            <div
              key={item.id}
              className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-4 space-y-2.5 text-xs"
            >
              <div className="flex items-center justify-between gap-2">
                <span className="font-mono text-sm font-bold text-[var(--accent)]">
                  {item.name}
                </span>
                <span className="rounded-[1px] bg-[var(--bg-primary)] border border-[var(--border-subtle)] px-2 py-0.5 font-mono text-[10px] uppercase">
                  {item.header} · {item.category}
                </span>
              </div>
              <div className="font-mono text-[11px] rounded-[1px] bg-[var(--code-bg)] text-[var(--code-fg)] p-2 border border-[var(--border-subtle)] overflow-x-auto">
                {item.syntax}
              </div>
              <div>
                <strong>Cost: </strong>
                <span className="text-[var(--text-secondary)]">
                  {item.timeComplexity}
                </span>
              </div>
              <div>
                <strong>When to use: </strong>
                <span className="text-[var(--text-secondary)]">
                  {item.whenToUse}
                </span>
              </div>
              <div className="font-mono text-[11px] text-[var(--optimal-fg)] bg-[var(--bg-primary)] rounded-[1px] p-2 border border-[var(--border-subtle)] overflow-x-auto">
                {item.example}
              </div>
              <div className="text-[var(--brute-fg)]">
                <strong>Avoid: </strong>
                {item.commonMistakes.join(" · ")}
              </div>
            </div>
          ))}
        </div>
      )}

      {tab === "templates" && (
        <div className="space-y-4">
          {filteredTemplates.map((tpl) => (
            <div
              key={tpl.id}
              className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-5 space-y-3"
            >
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div>
                  <span className="text-[11px] font-mono uppercase tracking-wider text-[var(--accent)]">
                    {tpl.category}
                  </span>
                  <h2 className="font-display text-2xl font-bold uppercase tracking-tight">
                    {tpl.title}
                  </h2>
                  <p className="text-xs text-[var(--text-secondary)]">
                    {tpl.description}
                  </p>
                </div>
                <span className="font-mono text-xs text-[var(--text-secondary)]">
                  Time: {tpl.timeComplexity} · Space: {tpl.spaceComplexity}
                </span>
              </div>
              <CppCodeBlock
                code={tpl.code}
                title={tpl.title}
                filename={`${tpl.id}.cpp`}
                compact
              />
            </div>
          ))}
        </div>
      )}

      {tab === "cheats" && (
        <div className="space-y-6">
          <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-5 space-y-3">
            <h2 className="text-base font-bold">Time Complexity Cheat Sheet</h2>
            <div className="overflow-x-auto">
              <table className="w-full text-left text-xs border-collapse">
                <thead>
                  <tr className="border-b border-[var(--border-subtle)] text-[var(--text-secondary)]">
                    <th className="py-2 pr-3">Big-O</th>
                    <th className="py-2 pr-3">Name</th>
                    <th className="py-2 pr-3">N=10</th>
                    <th className="py-2 pr-3">N=1000</th>
                    <th className="py-2 pr-3">N=10^5</th>
                    <th className="py-2">Typical Algorithms</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-[var(--border-subtle)]">
                  {cheatsheets.complexities.map((c) => (
                    <tr key={c.notation}>
                      <td className="py-2 pr-3 font-mono font-bold text-[var(--accent)]">
                        {c.notation}
                      </td>
                      <td className="py-2 pr-3">{c.name}</td>
                      <td className="py-2 pr-3 font-mono">{c.n10}</td>
                      <td className="py-2 pr-3 font-mono">{c.n1000}</td>
                      <td className="py-2 pr-3 font-mono">{c.n1e5}</td>
                      <td className="py-2 text-[var(--text-secondary)]">
                        {c.typicalUse}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-5 space-y-3 text-xs">
              <h2 className="text-base font-bold">Constraints → Expected Complexity</h2>
              <div className="space-y-2">
                {cheatsheets.interviewObservations.map((o, i) => (
                  <div
                    key={i}
                    className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-2.5"
                  >
                    <span className="font-mono font-bold text-[var(--accent)]">
                      {o.clue}:{" "}
                    </span>
                    <span className="text-[var(--text-secondary)]">
                      {o.deduction}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-5 space-y-3 text-xs">
              <h2 className="text-base font-bold">Important Math Formulas</h2>
              <div className="space-y-2">
                {cheatsheets.mathFormulas.map((m, i) => (
                  <div
                    key={i}
                    className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-2.5"
                  >
                    <div className="font-semibold">{m.title}</div>
                    <div className="font-mono text-[var(--optimal-fg)] my-0.5">
                      {m.formula}
                    </div>
                    <div className="text-[var(--text-muted)]">{m.note}</div>
                  </div>
                ))}
              </div>
            </div>
          </div>

          <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-5 space-y-3 text-xs">
            <h2 className="text-base font-bold">Common Edge Cases Checklist</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {cheatsheets.edgeCases.map((grp) => (
                <div
                  key={grp.category}
                  className="rounded-lg border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-3 space-y-1.5"
                >
                  <div className="font-bold text-[var(--better-fg)]">
                    {grp.category}
                  </div>
                  <ul className="list-disc pl-4 space-y-1 text-[var(--text-secondary)]">
                    {grp.items.map((it, idx) => (
                      <li key={idx}>{it}</li>
                    ))}
                  </ul>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
