"use client";

import React, { useEffect, useState } from "react";
import {
  ChevronLeft,
  ChevronRight,
  Pause,
  Play,
  RotateCcw,
  Table2,
  Layers,
} from "lucide-react";
import type { DryRunTrace } from "@/types/dsa";
import { MarkdownText } from "@/components/ui/MarkdownText";

interface DryRunPlayerProps {
  traces: DryRunTrace[];
}

export function DryRunPlayer({ traces }: DryRunPlayerProps) {
  const [traceIdx, setTraceIdx] = useState(0);
  const [stepIdx, setStepIdx] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [speedMs, setSpeedMs] = useState(1100);
  const [viewMode, setViewMode] = useState<"interactive" | "table">("interactive");

  const activeTrace = traces[traceIdx];
  const steps = activeTrace?.steps || [];
  const currentStep = steps[stepIdx];

  useEffect(() => {
    setStepIdx(0);
    setPlaying(false);
  }, [traceIdx]);

  useEffect(() => {
    if (!playing || steps.length <= 1) return;
    const timer = setInterval(() => {
      setStepIdx((prev) => {
        if (prev + 1 >= steps.length) {
          setPlaying(false);
          return prev;
        }
        return prev + 1;
      });
    }, speedMs);
    return () => clearInterval(timer);
  }, [playing, speedMs, steps.length]);

  if (!traces.length || !activeTrace) {
    return (
      <div className="rounded-xl border border-[var(--border-subtle)] bg-[var(--bg-secondary)] p-4 text-xs text-[var(--text-secondary)]">
        No dry-run trace recorded for this approach yet.
      </div>
    );
  }

  const varEntries = currentStep ? Object.entries(currentStep.variables) : [];

  return (
    <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] overflow-hidden">
      {/* Header & Trace switcher */}
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[var(--border-strong)] px-4 py-2.5 bg-[var(--bg-tertiary)]">
        <div className="min-w-0">
          <div className="font-mono text-[11px] uppercase tracking-wider font-bold text-[var(--text-primary)]">
            Interactive Dry Run — <MarkdownText text={activeTrace.title} />
          </div>
          {traces.length > 1 && (
            <div className="mt-1.5 flex flex-wrap gap-1.5">
              {traces.map((t, idx) => (
                <button
                  key={t.id}
                  onClick={() => setTraceIdx(idx)}
                  className={`rounded-[1px] px-2 py-0.5 font-mono text-[10px] uppercase tracking-wider transition-colors ${
                    idx === traceIdx
                      ? "bg-[var(--accent)] text-white font-semibold"
                      : "bg-[var(--bg-primary)] border border-[var(--border-subtle)] text-[var(--text-secondary)]"
                  }`}
                >
                  Trace {idx + 1}: {t.title.slice(0, 32)}
                </button>
              ))}
            </div>
          )}
        </div>

        <div className="inline-flex rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] p-0.5 text-xs">
          <button
            onClick={() => setViewMode("interactive")}
            className={`inline-flex items-center gap-1 rounded-[1px] px-2.5 py-1 font-mono text-[10px] uppercase tracking-wider font-medium ${
              viewMode === "interactive"
                ? "bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                : "text-[var(--text-secondary)]"
            }`}
          >
            <Layers className="h-3 w-3" />
            Step Player
          </button>
          <button
            onClick={() => setViewMode("table")}
            className={`inline-flex items-center gap-1 rounded-[1px] px-2.5 py-1 font-mono text-[10px] uppercase tracking-wider font-medium ${
              viewMode === "table"
                ? "bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                : "text-[var(--text-secondary)]"
            }`}
          >
            <Table2 className="h-3 w-3" />
            Full Table ({steps.length})
          </button>
        </div>
      </div>

      {viewMode === "interactive" && currentStep ? (
        <div className="p-4 space-y-4">
          {/* Controls bar */}
          <div className="flex flex-wrap items-center justify-between gap-3">
            <div className="flex items-center gap-1.5">
              <button
                onClick={() => {
                  setPlaying(false);
                  setStepIdx(0);
                }}
                className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] p-1.5 text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
                title="Restart"
                aria-label="Restart dry run"
              >
                <RotateCcw className="h-3.5 w-3.5" />
              </button>
              <button
                onClick={() => {
                  setPlaying(false);
                  setStepIdx((s) => Math.max(0, s - 1));
                }}
                disabled={stepIdx === 0}
                className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1.5 font-mono text-[11px] uppercase tracking-wider font-medium text-[var(--text-primary)] disabled:opacity-40 inline-flex items-center gap-1"
              >
                <ChevronLeft className="h-3.5 w-3.5" />
                Prev
              </button>
              <button
                onClick={() => {
                  if (stepIdx + 1 >= steps.length) setStepIdx(0);
                  setPlaying((p) => !p);
                }}
                className="ananta-btn py-1.5 px-3 text-[11px]"
              >
                {playing ? (
                  <>
                    <Pause className="h-3.5 w-3.5" />
                    Pause
                  </>
                ) : (
                  <>
                    <Play className="h-3.5 w-3.5" />
                    Play
                  </>
                )}
              </button>
              <button
                onClick={() => {
                  setPlaying(false);
                  setStepIdx((s) => Math.min(steps.length - 1, s + 1));
                }}
                disabled={stepIdx >= steps.length - 1}
                className="rounded-[1px] border border-[var(--border-strong)] bg-[var(--bg-primary)] px-2.5 py-1.5 font-mono text-[11px] uppercase tracking-wider font-medium text-[var(--text-primary)] disabled:opacity-40 inline-flex items-center gap-1"
              >
                Next
                <ChevronRight className="h-3.5 w-3.5" />
              </button>
            </div>

            <div className="flex items-center gap-3 text-xs">
              <div className="flex items-center gap-1.5">
                <span className="font-mono text-[11px] text-[var(--text-muted)]">
                  Speed:
                </span>
                {[
                  { label: "0.5x", ms: 1800 },
                  { label: "1x", ms: 1100 },
                  { label: "2x", ms: 550 },
                ].map((sp) => (
                  <button
                    key={sp.label}
                    onClick={() => setSpeedMs(sp.ms)}
                    className={`rounded-[1px] px-1.5 py-0.5 font-mono text-[11px] border ${
                      speedMs === sp.ms
                        ? "border-[var(--accent)] bg-[var(--accent-soft)] text-[var(--accent)] font-semibold"
                        : "border-transparent text-[var(--text-secondary)] hover:bg-[var(--bg-tertiary)]"
                    }`}
                  >
                    {sp.label}
                  </button>
                ))}
              </div>
              <span className="font-mono text-[var(--text-secondary)]">
                Step {stepIdx + 1} / {steps.length}
              </span>
            </div>
          </div>

          {/* Step jump scrubber */}
          <div className="flex items-center gap-1.5 overflow-x-auto pb-1">
            {steps.map((st, idx) => (
              <button
                key={st.stepNumber}
                onClick={() => {
                  setPlaying(false);
                  setStepIdx(idx);
                }}
                className={`h-6 min-w-6 px-1.5 rounded-[1px] text-[11px] font-mono transition-colors ${
                  idx === stepIdx
                    ? "bg-[var(--accent)] text-white font-semibold"
                    : idx < stepIdx
                      ? "bg-[var(--optimal-bg)] text-[var(--optimal-fg)] border border-[var(--optimal-border)]"
                      : "bg-[var(--bg-primary)] border border-[var(--border-subtle)] text-[var(--text-muted)]"
                }`}
                title={`Jump to step ${idx + 1}`}
              >
                {idx + 1}
              </button>
            ))}
          </div>

          {/* State Cards */}
          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-2.5">
            {varEntries.map(([k, v]) => (
              <div
                key={k}
                className="rounded-[1px] border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-2.5"
              >
                <div className="font-mono text-[10px] font-medium uppercase tracking-wider text-[var(--text-muted)]">
                  {k}
                </div>
                <div className="mt-1 font-mono text-xs font-semibold text-[var(--text-primary)] break-words">
                  <MarkdownText text={v || "—"} />
                </div>
              </div>
            ))}
          </div>

          {/* Action & Reason */}
          <div className="rounded-[1px] border border-[var(--accent)]/40 bg-[var(--accent-soft)] p-3 text-xs space-y-1">
            <div className="font-mono text-[11px] uppercase tracking-wider font-semibold text-[var(--accent)]">
              Iteration {currentStep.iteration} · Current State &amp; Explanation
            </div>
            <div className="text-[var(--text-primary)]">
              <MarkdownText text={currentStep.explanation} />
            </div>
          </div>
        </div>
      ) : (
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs border-collapse">
            <thead>
              <tr className="border-b border-[var(--border-subtle)] bg-[var(--bg-tertiary)]/50">
                <th className="px-3 py-2 font-mono text-[11px] text-[var(--text-muted)]">
                  #
                </th>
                {activeTrace.headers.map((h, i) => (
                  <th
                    key={i}
                    className="px-3 py-2 font-semibold text-[var(--text-secondary)] whitespace-nowrap"
                  >
                    <MarkdownText text={h} />
                  </th>
                ))}
              </tr>
            </thead>
            <tbody className="divide-y divide-[var(--border-subtle)]">
              {activeTrace.rows.map((row, rIdx) => (
                <tr
                  key={rIdx}
                  onClick={() => {
                    setStepIdx(rIdx);
                    setViewMode("interactive");
                  }}
                  className={`cursor-pointer transition-colors ${
                    rIdx === stepIdx
                      ? "bg-[var(--accent-soft)]"
                      : "hover:bg-[var(--bg-tertiary)]/40"
                  }`}
                >
                  <td className="px-3 py-2 font-mono text-[11px] text-[var(--text-muted)]">
                    {rIdx + 1}
                  </td>
                  {row.map((cell, cIdx) => (
                    <td
                      key={cIdx}
                      className="px-3 py-2 font-mono text-[11px] text-[var(--text-primary)]"
                    >
                      <MarkdownText text={cell} />
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
