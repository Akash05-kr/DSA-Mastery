"use client";

import React, { useEffect, useState } from "react";
import {
  Download,
  Moon,
  RotateCcw,
  Sun,
  Terminal,
  Upload,
  FileText,
} from "lucide-react";
import type { InventoryEntry } from "@/types/dsa";
import { useProgressStore } from "@/store/progressStore";
import { EyebrowRule } from "@/components/ui/EditorialMarks";

export function SettingsClient({ inventory }: { inventory: InventoryEntry[] }) {
  const [mounted, setMounted] = useState(false);
  const [confirmReset, setConfirmReset] = useState(false);
  const [statusMsg, setStatusMsg] = useState<string | null>(null);
  const [execInfo, setExecInfo] = useState<{
    available: boolean;
    mode: string;
    message: string;
  } | null>(null);

  const theme = useProgressStore((s) => s.theme);
  const setTheme = useProgressStore((s) => s.setTheme);
  const problems = useProgressStore((s) => s.problems);
  const exportJson = useProgressStore((s) => s.exportJson);
  const importJson = useProgressStore((s) => s.importJson);
  const resetAll = useProgressStore((s) => s.resetAll);

  useEffect(() => {
    setMounted(true);
    fetch("/api/execute")
      .then((r) => r.json())
      .then(setExecInfo)
      .catch(() => {});
  }, []);

  const handleDownloadJson = () => {
    const blob = new Blob([exportJson()], { type: "application/json" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `dsa-mastery-backup-${new Date().toISOString().slice(0, 10)}.json`;
    a.click();
    URL.revokeObjectURL(url);
    setStatusMsg("Exported progress backup JSON.");
  };

  const handleExportNotes = () => {
    const invMap = new Map(inventory.map((e) => [e.id, e]));
    const lines = ["# DSA Mastery – Personal Notes", ""];
    for (const [idStr, p] of Object.entries(problems)) {
      if (!p.notes?.trim()) continue;
      const e = invMap.get(Number(idStr));
      lines.push(`## #${idStr} ${e ? e.title : ""}`);
      lines.push(`Status: ${p.status} · Confidence: ${p.confidence}/5`);
      lines.push("");
      lines.push(p.notes.trim());
      lines.push("");
    }
    const blob = new Blob([lines.join("\n")], { type: "text/markdown" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `dsa-mastery-notes-${new Date().toISOString().slice(0, 10)}.md`;
    a.click();
    URL.revokeObjectURL(url);
    setStatusMsg("Exported personal notes as Markdown.");
  };

  const handleImport = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    const text = await file.text();
    const res = importJson(text);
    setStatusMsg(
      res.ok ? "Progress imported successfully." : `Import failed: ${res.error}`
    );
  };

  return (
    <div className="mx-auto max-w-3xl px-4 sm:px-6 py-8 space-y-6">
      <EyebrowRule
        index="09"
        label="Workspace Preferences"
        rightText="LOCAL-FIRST STORAGE"
      />
      <div className="border-b-2 border-[var(--border-strong)] pb-4">
        <h1 className="font-display text-4xl font-extrabold uppercase tracking-tight">
          Settings &amp; Data Backup
        </h1>
        <p className="text-xs text-[var(--text-secondary)] mt-1">
          Local-first learning progress stored in your browser with JSON
          export/import.
        </p>
      </div>

      {statusMsg && (
        <div className="rounded-[1px] border border-[var(--optimal-border)] bg-[var(--optimal-bg)] px-4 py-2.5 text-xs text-[var(--optimal-fg)]">
          {statusMsg}
        </div>
      )}

      {/* Theme */}
      <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-5 space-y-3">
        <h2 className="font-display text-lg uppercase font-bold tracking-tight">
          Appearance Edition
        </h2>
        <div className="flex flex-wrap gap-2 text-xs">
          <button
            onClick={() => setTheme("light")}
            className={`inline-flex items-center gap-2 rounded-[1px] border px-4 py-2 font-mono text-[11px] uppercase tracking-wider font-medium ${
              mounted && theme === "light"
                ? "border-[var(--accent)] bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                : "border-[var(--border-subtle)] bg-[var(--bg-primary)]"
            }`}
          >
            <Sun className="h-4 w-4" />
            Ananta Paper (Default)
          </button>
          <button
            onClick={() => setTheme("dark")}
            className={`inline-flex items-center gap-2 rounded-[1px] border px-4 py-2 font-mono text-[11px] uppercase tracking-wider font-medium ${
              mounted && theme === "dark"
                ? "border-[var(--accent)] bg-[var(--accent-soft)] text-[var(--accent)] font-bold"
                : "border-[var(--border-subtle)] bg-[var(--bg-primary)]"
            }`}
          >
            <Moon className="h-4 w-4" />
            Midnight Navy (Dark)
          </button>
        </div>
      </div>

      {/* Compiler Service Status */}
      <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-5 space-y-2">
        <div className="flex items-center gap-2 font-display text-lg uppercase font-bold tracking-tight">
          <Terminal className="h-4 w-4 text-[var(--accent)]" />
          <span>C++17 Execution Engine Status</span>
        </div>
        {execInfo ? (
          <div className="text-xs space-y-1">
            <div>
              Mode: <code className="font-mono">{execInfo.mode}</code> ·{" "}
              <span
                className={
                  execInfo.available
                    ? "text-[var(--optimal-fg)] font-semibold"
                    : "text-[var(--better-fg)] font-semibold"
                }
              >
                {execInfo.available ? "Active" : "Disabled"}
              </span>
            </div>
            <p className="text-[var(--text-secondary)]">{execInfo.message}</p>
          </div>
        ) : (
          <p className="text-xs text-[var(--text-muted)]">Checking...</p>
        )}
      </div>

      {/* Backup & Restore */}
      <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-5 space-y-4">
        <h2 className="font-display text-lg uppercase font-bold tracking-tight">
          Backup, Notes Export &amp; Reset
        </h2>
        <div className="flex flex-wrap gap-2.5 text-xs">
          <button
            onClick={handleDownloadJson}
            className="ananta-btn text-[11px]"
          >
            <Download className="h-3.5 w-3.5" />
            Export Progress JSON
          </button>
          <button
            onClick={handleExportNotes}
            className="ananta-btn-outline text-[11px]"
          >
            <FileText className="h-3.5 w-3.5" />
            Export Personal Notes (.md)
          </button>
          <label className="ananta-btn-outline cursor-pointer text-[11px]">
            <Upload className="h-3.5 w-3.5" />
            Import Progress JSON
            <input
              type="file"
              accept="application/json"
              onChange={handleImport}
              className="hidden"
            />
          </label>
        </div>

        <div className="pt-3 border-t border-[var(--border-subtle)]">
          {!confirmReset ? (
            <button
              onClick={() => setConfirmReset(true)}
              className="inline-flex items-center gap-1.5 rounded-[1px] border border-[var(--brute-border)] bg-[var(--brute-bg)] px-3.5 py-2 font-mono text-[11px] uppercase tracking-wider font-medium text-[var(--brute-fg)]"
            >
              <RotateCcw className="h-3.5 w-3.5" />
              Reset All Personal Progress
            </button>
          ) : (
            <div className="flex items-center gap-2 text-xs">
              <span className="text-[var(--brute-fg)] font-semibold">
                Are you sure? This clears all solved statuses, notes, and
                flashcard schedules.
              </span>
              <button
                onClick={() => {
                  resetAll();
                  setConfirmReset(false);
                  setStatusMsg("All personal progress has been reset.");
                }}
                className="rounded-[1px] bg-[var(--brute-fg)] px-3 py-1 font-mono text-[11px] uppercase font-semibold text-white"
              >
                Confirm Reset
              </button>
              <button
                onClick={() => setConfirmReset(false)}
                className="rounded-[1px] border border-[var(--border-strong)] px-3 py-1 font-mono text-[11px] uppercase"
              >
                Cancel
              </button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
