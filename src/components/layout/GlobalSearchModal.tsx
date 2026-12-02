"use client";

import React, { useEffect, useMemo, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { Search, X, FileCode2, Clock, CheckCircle2 } from "lucide-react";
import type { InventoryEntry } from "@/types/dsa";
import { createInventorySearch } from "@/lib/search";

interface GlobalSearchModalProps {
  open: boolean;
  onClose: () => void;
  inventory: InventoryEntry[];
}

export function GlobalSearchModal({
  open,
  onClose,
  inventory,
}: GlobalSearchModalProps) {
  const router = useRouter();
  const [query, setQuery] = useState("");
  const [activeIdx, setActiveIdx] = useState(0);
  const inputRef = useRef<HTMLInputElement>(null);

  const engine = useMemo(() => createInventorySearch(inventory), [inventory]);

  const hits = useMemo(() => {
    if (!query.trim()) {
      return inventory.slice(0, 8).map((entry) => ({
        entry,
        score: 1,
        matchExcerpt: entry.oneLineTakeaway,
      }));
    }
    return engine.search(query, 18);
  }, [engine, inventory, query]);

  useEffect(() => {
    if (open) {
      setActiveIdx(0);
      setTimeout(() => inputRef.current?.focus(), 20);
    } else {
      setQuery("");
    }
  }, [open]);

  if (!open) return null;

  const navigateTo = (entry: InventoryEntry) => {
    onClose();
    router.push(`/problems/${entry.topicSlug}/${entry.slug}`);
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === "Escape") {
      onClose();
    } else if (e.key === "ArrowDown") {
      e.preventDefault();
      setActiveIdx((prev) => (hits.length ? (prev + 1) % hits.length : 0));
    } else if (e.key === "ArrowUp") {
      e.preventDefault();
      setActiveIdx((prev) =>
        hits.length ? (prev - 1 + hits.length) % hits.length : 0
      );
    } else if (e.key === "Enter" && hits[activeIdx]) {
      e.preventDefault();
      navigateTo(hits[activeIdx].entry);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 flex items-start justify-center bg-black/60 pt-16 px-4 backdrop-blur-xs"
      onClick={onClose}
      role="dialog"
      aria-modal="true"
      aria-label="Global DSA search"
    >
      <div
        className="w-full max-w-2xl overflow-hidden rounded-[2px] border-2 border-[var(--border-strong)] bg-[var(--bg-secondary)] shadow-2xl"
        onClick={(e) => e.stopPropagation()}
        onKeyDown={handleKeyDown}
      >
        <div className="flex items-center gap-3 border-b border-[var(--border-strong)] px-4 py-3 bg-[var(--bg-primary)]">
          <Search className="h-4 w-4 shrink-0 text-[var(--accent)]" />
          <input
            ref={inputRef}
            value={query}
            onChange={(e) => {
              setQuery(e.target.value);
              setActiveIdx(0);
            }}
            placeholder="Search by problem, #ID, topic, pattern, STL, or page (e.g. #87, Kadane, p.265)..."
            className="w-full bg-transparent text-sm text-[var(--text-primary)] placeholder:text-[var(--text-muted)] focus:outline-none"
          />
          <button
            onClick={onClose}
            className="rounded-[1px] p-1 text-[var(--text-secondary)] hover:bg-[var(--bg-tertiary)]"
            aria-label="Close search"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        <div className="max-h-[420px] overflow-y-auto divide-y divide-[var(--border-subtle)]">
          {hits.length === 0 ? (
            <div className="p-8 text-center text-sm text-[var(--text-secondary)]">
              No matching syllabus entries found for &ldquo;{query}&rdquo;.
            </div>
          ) : (
            hits.map((hit, idx) => {
              const e = hit.entry;
              const isSelected = idx === activeIdx;
              return (
                <button
                  key={e.id}
                  onClick={() => navigateTo(e)}
                  onMouseEnter={() => setActiveIdx(idx)}
                  className={`w-full text-left px-4 py-3 transition-colors flex items-start justify-between gap-3 ${
                    isSelected
                      ? "bg-[var(--accent-soft)]"
                      : "hover:bg-[var(--bg-tertiary)]"
                  }`}
                >
                  <div className="min-w-0 flex-1">
                    <div className="flex items-center gap-2 flex-wrap">
                      <span className="font-mono text-xs font-semibold text-[var(--accent)]">
                        #{e.id}
                      </span>
                      <span className="font-medium text-sm text-[var(--text-primary)] truncate">
                        {e.title}
                      </span>
                      {e.contentStatus !== "pending" ? (
                        <span className="inline-flex items-center gap-1 rounded-[1px] bg-[var(--optimal-bg)] border border-[var(--optimal-border)] px-2 py-0.5 font-mono text-[10px] uppercase font-medium text-[var(--optimal-fg)]">
                          <CheckCircle2 className="h-2.5 w-2.5" />
                          Ready
                        </span>
                      ) : (
                        <span className="inline-flex items-center gap-1 rounded-[1px] bg-[var(--bg-tertiary)] px-2 py-0.5 font-mono text-[10px] uppercase font-medium text-[var(--text-secondary)]">
                          <Clock className="h-2.5 w-2.5" />
                          Pending
                        </span>
                      )}
                    </div>
                    <div className="mt-1 flex items-center gap-2 text-xs text-[var(--text-secondary)] flex-wrap">
                      <span>{e.topic}</span>
                      <span>·</span>
                      <span className="truncate max-w-[260px]">
                        {e.patterns[0]}
                      </span>
                      <span>·</span>
                      <span className="font-mono">
                        pp. {e.sourcePageStart}–{e.sourcePageEnd}
                      </span>
                    </div>
                    {hit.matchExcerpt && (
                      <p className="mt-1 text-xs text-[var(--text-muted)] truncate">
                        {hit.matchExcerpt}
                      </p>
                    )}
                  </div>
                  <FileCode2 className="h-4 w-4 shrink-0 text-[var(--text-muted)] mt-1" />
                </button>
              );
            })
          )}
        </div>

        <div className="flex items-center justify-between border-t border-[var(--border-subtle)] bg-[var(--bg-primary)] px-4 py-2 text-[11px] text-[var(--text-muted)]">
          <span>↑↓ Navigate · Enter Open · Esc Close</span>
          <span>{inventory.length} indexed entries</span>
        </div>
      </div>
    </div>
  );
}
