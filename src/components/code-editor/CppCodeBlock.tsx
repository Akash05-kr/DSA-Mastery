"use client";

import React, { useMemo, useState } from "react";
import {
  Check,
  Copy,
  Download,
  Edit3,
  Maximize2,
  Minimize2,
  Play,
  RotateCcw,
  ChevronDown,
  ChevronUp,
  Loader2,
} from "lucide-react";

interface CppCodeBlockProps {
  code: string;
  executableCode?: string;
  title?: string;
  filename?: string;
  highlightLines?: number[];
  lineNotes?: string[];
  expectedOutput?: string;
  compact?: boolean;
}

function highlightCppLine(line: string): React.ReactNode {
  // Lightweight deterministic C++17 token highlighter (safe, zero dangerouslySetInnerHTML)
  const tokenRegex =
    /(\/\/.*$|#include\s*<[^>]+>|#include\s*"[^"]+"|"[^"\\]*(?:\\.[^"\\]*)*"|'[^'\\]*(?:\\.[^'\\]*)*'|\b(?:int|long|void|bool|char|double|float|string|auto|const|constexpr|static|struct|class|public|private|using|namespace|std|return|if|else|for|while|do|break|continue|switch|case|default|true|false|nullptr|size_t|vector|map|unordered_map|set|unordered_set|multiset|pair|tuple|stack|queue|deque|priority_queue|list|array|max|min|swap|sort|reverse|lower_bound|upper_bound|binary_search|accumulate|min_element|max_element|next_permutation|cout|cin|endl|LLONG_MIN|LLONG_MAX|INT_MIN|INT_MAX)\b|\b\d+(?:LL|ULL)?\b)/g;

  const nodes: React.ReactNode[] = [];
  let lastIndex = 0;
  let match: RegExpExecArray | null;
  let key = 0;

  while ((match = tokenRegex.exec(line)) !== null) {
    if (match.index > lastIndex) {
      nodes.push(line.slice(lastIndex, match.index));
    }
    const tok = match[0];
    let cls = "text-[var(--code-fg)]";
    if (tok.startsWith("//")) {
      cls = "text-[var(--code-comment)] italic";
    } else if (tok.startsWith("#include")) {
      cls = "text-[var(--code-keyword)]";
    } else if (tok.startsWith('"') || tok.startsWith("'")) {
      cls = "text-[var(--code-string)]";
    } else if (/^\d/.test(tok)) {
      cls = "text-[var(--code-number)]";
    } else if (
      /^(vector|map|unordered_map|set|unordered_set|multiset|pair|tuple|stack|queue|deque|priority_queue|list|array|string|size_t)$/.test(
        tok
      )
    ) {
      cls = "text-[var(--code-type)]";
    } else {
      cls = "text-[var(--code-keyword)]";
    }
    nodes.push(
      <span key={key++} className={cls}>
        {tok}
      </span>
    );
    lastIndex = match.index + tok.length;
  }
  if (lastIndex < line.length) {
    nodes.push(line.slice(lastIndex));
  }
  return nodes.length ? nodes : " ";
}

export function CppCodeBlock({
  code,
  executableCode,
  title = "C++17",
  filename = "solution.cpp",
  highlightLines = [],
  lineNotes = [],
  expectedOutput,
  compact = false,
}: CppCodeBlockProps) {
  const [showFullProgram, setShowFullProgram] = useState(Boolean(executableCode && !compact));
  const initialSource = showFullProgram && executableCode ? executableCode : code;
  const [editable, setEditable] = useState(false);
  const [draftCode, setDraftCode] = useState(initialSource);
  const [copied, setCopied] = useState(false);
  const [expanded, setExpanded] = useState(!compact);
  const [fullscreen, setFullscreen] = useState(false);
  const [running, setRunning] = useState(false);
  const [runResult, setRunResult] = useState<{
    stdout?: string;
    stderr?: string;
    compileError?: string | null;
    elapsedMs?: number | null;
    error?: string;
  } | null>(null);

  const activeSource = editable
    ? draftCode
    : showFullProgram && executableCode
      ? executableCode
      : code;

  const lines = useMemo(() => activeSource.split("\n"), [activeSource]);
  const hlSet = useMemo(() => new Set(highlightLines), [highlightLines]);

  const handleCopy = async () => {
    await navigator.clipboard.writeText(activeSource);
    setCopied(true);
    setTimeout(() => setCopied(false), 1600);
  };

  const handleDownload = () => {
    const blob = new Blob([activeSource + "\n"], { type: "text/plain;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = filename;
    a.click();
    URL.revokeObjectURL(url);
  };

  const handleToggleEdit = () => {
    if (!editable) {
      setDraftCode(activeSource);
    }
    setEditable((e) => !e);
  };

  const handleReset = () => {
    const base = showFullProgram && executableCode ? executableCode : code;
    setDraftCode(base);
    setRunResult(null);
  };

  const handleRun = async () => {
    const toRun = editable ? draftCode : executableCode || code;
    setRunning(true);
    setRunResult(null);
    try {
      const res = await fetch("/api/execute", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ code: toRun, stdin: "" }),
      });
      const data = await res.json();
      setRunResult(data);
    } catch (err) {
      setRunResult({
        error: err instanceof Error ? err.message : "Failed to run code",
      });
    } finally {
      setRunning(false);
    }
  };

  const blockContent = (
    <div
      className={`rounded-[2px] border border-[var(--border-strong)] bg-[var(--code-bg)] text-[var(--code-fg)] overflow-hidden ${
        fullscreen ? "fixed inset-4 z-50 flex flex-col shadow-2xl" : ""
      }`}
    >
      {/* Toolbar */}
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-[var(--border-subtle)] bg-[var(--bg-secondary)] px-3 py-2 text-xs">
        <div className="flex items-center gap-2">
          <span className="font-mono font-semibold text-[var(--accent)]">
            {title}
          </span>
          {executableCode && (
            <div className="inline-flex rounded-md border border-[var(--border-subtle)] bg-[var(--bg-primary)] p-0.5 text-[11px]">
              <button
                onClick={() => {
                  setShowFullProgram(false);
                  if (editable) setDraftCode(code);
                }}
                className={`rounded px-2 py-0.5 transition-colors ${
                  !showFullProgram
                    ? "bg-[var(--accent-soft)] text-[var(--accent)] font-medium"
                    : "text-[var(--text-secondary)]"
                }`}
              >
                Function
              </button>
              <button
                onClick={() => {
                  setShowFullProgram(true);
                  if (editable) setDraftCode(executableCode);
                }}
                className={`rounded px-2 py-0.5 transition-colors ${
                  showFullProgram
                    ? "bg-[var(--accent-soft)] text-[var(--accent)] font-medium"
                    : "text-[var(--text-secondary)]"
                }`}
              >
                Full Program
              </button>
            </div>
          )}
        </div>

        <div className="flex items-center gap-1 flex-wrap">
          {(executableCode || editable) && (
            <button
              onClick={handleRun}
              disabled={running}
              className="inline-flex items-center gap-1 rounded-md bg-[var(--optimal-bg)] border border-[var(--optimal-border)] px-2 py-1 text-[11px] font-medium text-[var(--optimal-fg)] hover:opacity-90 disabled:opacity-50"
              title="Compile & run with C++17"
            >
              {running ? (
                <Loader2 className="h-3 w-3 animate-spin" />
              ) : (
                <Play className="h-3 w-3" />
              )}
              <span>Run</span>
            </button>
          )}
          <button
            onClick={handleToggleEdit}
            className={`inline-flex items-center gap-1 rounded-md border px-2 py-1 text-[11px] transition-colors ${
              editable
                ? "border-[var(--accent)] bg-[var(--accent-soft)] text-[var(--accent)]"
                : "border-[var(--border-subtle)] text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
            }`}
            title="Edit code"
          >
            <Edit3 className="h-3 w-3" />
            <span>{editable ? "Editing" : "Edit"}</span>
          </button>
          {editable && (
            <button
              onClick={handleReset}
              className="inline-flex items-center gap-1 rounded-md border border-[var(--border-subtle)] px-2 py-1 text-[11px] text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
              title="Reset to original verified code"
            >
              <RotateCcw className="h-3 w-3" />
              <span>Reset</span>
            </button>
          )}
          <button
            onClick={handleCopy}
            className="inline-flex items-center gap-1 rounded-md border border-[var(--border-subtle)] px-2 py-1 text-[11px] text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
            title="Copy code"
          >
            {copied ? (
              <Check className="h-3 w-3 text-[var(--optimal-fg)]" />
            ) : (
              <Copy className="h-3 w-3" />
            )}
            <span>{copied ? "Copied" : "Copy"}</span>
          </button>
          <button
            onClick={handleDownload}
            className="inline-flex items-center gap-1 rounded-md border border-[var(--border-subtle)] px-2 py-1 text-[11px] text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
            title="Download .cpp"
          >
            <Download className="h-3 w-3" />
            <span className="hidden sm:inline">.cpp</span>
          </button>
          <button
            onClick={() => setExpanded((e) => !e)}
            className="inline-flex items-center gap-1 rounded-md border border-[var(--border-subtle)] px-1.5 py-1 text-[11px] text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
            title={expanded ? "Collapse" : "Expand"}
          >
            {expanded ? (
              <ChevronUp className="h-3.5 w-3.5" />
            ) : (
              <ChevronDown className="h-3.5 w-3.5" />
            )}
          </button>
          <button
            onClick={() => setFullscreen((f) => !f)}
            className="inline-flex items-center gap-1 rounded-md border border-[var(--border-subtle)] px-1.5 py-1 text-[11px] text-[var(--text-secondary)] hover:text-[var(--text-primary)]"
            title={fullscreen ? "Exit fullscreen" : "Fullscreen"}
          >
            {fullscreen ? (
              <Minimize2 className="h-3.5 w-3.5" />
            ) : (
              <Maximize2 className="h-3.5 w-3.5" />
            )}
          </button>
        </div>
      </div>

      {/* Code view or Editor */}
      {expanded && (
        <div
          className={
            fullscreen
              ? "flex-1 overflow-auto"
              : "max-h-[760px] overflow-auto"
          }
        >
          {editable ? (
            <textarea
              value={draftCode}
              onChange={(e) => setDraftCode(e.target.value)}
              spellCheck={false}
              className="w-full min-h-[260px] h-full bg-transparent p-3 font-mono text-xs leading-5 text-[var(--code-fg)] focus:outline-none resize-y"
              rows={Math.min(Math.max(lines.length + 1, 10), 28)}
            />
          ) : (
            <pre className="p-3.5 text-xs leading-5 font-mono text-[var(--code-fg)] w-max min-w-full">
              <code>
                {lines.map((line, i) => {
                  const lineNum = i + 1;
                  const isHl = hlSet.has(lineNum);
                  return (
                    <div
                      key={lineNum}
                      className={`flex px-2 rounded-[1px] ${
                        isHl ? "bg-[#f07800]/20" : "hover:bg-white/5"
                      }`}
                    >
                      <span className="select-none w-9 shrink-0 pr-3 text-right text-[#8a94ad]">
                        {lineNum}
                      </span>
                      <span className="whitespace-pre pr-3">
                        {highlightCppLine(line)}
                      </span>
                    </div>
                  );
                })}
              </code>
            </pre>
          )}
        </div>
      )}

      {/* Tricky lines explanation */}
      {expanded && lineNotes.length > 0 && (
        <div className="border-t border-[var(--border-strong)] bg-[var(--bg-secondary)] px-3.5 py-2.5 text-xs space-y-1 text-[var(--text-primary)]">
          <div className="font-mono text-[11px] uppercase tracking-wider font-semibold text-[var(--text-secondary)]">
            Key Lines Explained
          </div>
          <ul className="list-disc pl-4 space-y-0.5 text-[var(--text-secondary)]">
            {lineNotes.map((n, i) => (
              <li key={i}>{n}</li>
            ))}
          </ul>
        </div>
      )}

      {/* Real compilation/execution result or verified output */}
      {runResult && (
        <div className="border-t border-[var(--border-strong)] bg-[var(--bg-primary)] px-3.5 py-2.5 text-xs font-mono space-y-1 text-[var(--text-primary)]">
          <div className="flex items-center justify-between text-[11px] text-[var(--text-secondary)]">
            <span>
              {runResult.error || runResult.compileError
                ? "Execution Error"
                : "Live Execution Output"}
            </span>
            {runResult.elapsedMs != null && (
              <span>{runResult.elapsedMs} ms</span>
            )}
          </div>
          {runResult.error && (
            <pre className="text-[var(--brute-fg)] whitespace-pre-wrap">
              {runResult.error}
            </pre>
          )}
          {runResult.compileError && (
            <pre className="text-[var(--brute-fg)] whitespace-pre-wrap">
              {runResult.compileError}
            </pre>
          )}
          {runResult.stdout && (
            <pre className="text-[var(--optimal-fg)] whitespace-pre-wrap">
              {runResult.stdout}
            </pre>
          )}
          {runResult.stderr && (
            <pre className="text-[var(--better-fg)] whitespace-pre-wrap">
              {runResult.stderr}
            </pre>
          )}
        </div>
      )}

      {!runResult && expectedOutput && expanded && (
        <div className="border-t border-[var(--border-strong)] bg-[var(--bg-secondary)] px-3.5 py-2.5 text-xs">
          <div className="font-mono text-[10px] uppercase tracking-wider font-semibold text-[var(--text-muted)] mb-1">
            Verified Program Output
          </div>
          <pre className="font-mono text-[11px] text-[var(--text-primary)] whitespace-pre-wrap max-h-36 overflow-auto">
            {expectedOutput}
          </pre>
        </div>
      )}
    </div>
  );

  return (
    <>
      {fullscreen && (
        <div
          className="fixed inset-0 z-40 bg-black/70 backdrop-blur-xs"
          onClick={() => setFullscreen(false)}
        />
      )}
      {blockContent}
    </>
  );
}
