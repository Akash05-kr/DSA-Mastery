"use client";

import React, { useEffect, useState } from "react";
import {
  Bot,
  Code2,
  Compass,
  HelpCircle,
  Lightbulb,
  Loader2,
  Send,
  ShieldAlert,
  Sparkles,
  Trash2,
} from "lucide-react";
import type { ProblemDocument } from "@/types/dsa";
import { MarkdownText } from "@/components/ui/MarkdownText";
import { EyebrowRule } from "@/components/ui/EditorialMarks";

type CoachMode = "hint" | "doubt" | "complexity" | "review";

interface ChatMessage {
  id: string;
  role: "user" | "assistant";
  content: string;
  sourceTag?: string;
}

interface AiDoubtPanelProps {
  problem: ProblemDocument;
  codeContext?: string;
  compact?: boolean;
}

export function AiDoubtPanel({
  problem,
  codeContext,
  compact = false,
}: AiDoubtPanelProps) {
  const [status, setStatus] = useState<{
    checked: boolean;
    configured: boolean;
    model: string;
    providerHost?: string;
  }>({ checked: false, configured: false, model: "deepseek-v4.1-flash" });

  const [mode, setMode] = useState<CoachMode>("hint");
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [loading, setLoading] = useState(false);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [localNudgeIdx, setLocalNudgeIdx] = useState(0);
  const [includeCode, setIncludeCode] = useState(Boolean(codeContext?.trim()));

  useEffect(() => {
    setMessages([]);
    setErrorMsg(null);
    setLocalNudgeIdx(0);
    setIncludeCode(Boolean(codeContext?.trim()));
  }, [problem.id, codeContext]);

  useEffect(() => {
    fetch("/api/ai-hint")
      .then((r) => (r.ok ? r.json() : null))
      .then((d) => {
        if (d) {
          setStatus({
            checked: true,
            configured: Boolean(d.configured),
            model: d.model || "deepseek-v4.1-flash",
            providerHost: d.providerHost,
          });
        } else {
          setStatus((prev) => ({ ...prev, checked: true }));
        }
      })
      .catch(() => setStatus((prev) => ({ ...prev, checked: true })));
  }, []);

  const revealLocalNudge = () => {
    const optimal = problem.approaches[problem.approaches.length - 1];
    const bank = [
      {
        label: "Local Nudge 1 · Pattern Clue",
        text: `**Pattern:** ${problem.quickRevision.pattern}. ${problem.patternClues || ""}`,
      },
      {
        label: "Local Nudge 2 · Core Observation",
        text: `**Key Observation:** ${problem.quickRevision.keyObservation}`,
      },
      {
        label: "Local Nudge 3 · Edge Cases & Pitfalls",
        text: `**Watch out for:** ${problem.edgeCases.slice(0, 3).join("; ")}.\n\n**Common Mistake:** ${problem.quickRevision.commonMistake}`,
      },
      {
        label: "Local Nudge 4 · Target Optimal Skeleton",
        text: optimal
          ? `**Optimal Approach:** ${optimal.name} (${optimal.timeComplexity} time, ${optimal.spaceComplexity} space).\n\nSteps: ${optimal.algorithmSteps.join(" -> ")}`
          : problem.quickRevision.shortAlgorithm,
      },
    ];
    const item = bank[localNudgeIdx % bank.length];
    setLocalNudgeIdx((i) => i + 1);
    setMessages((prev) => [
      ...prev,
      {
        id: `local-${Date.now()}-${Math.random()}`,
        role: "assistant",
        content: item.text,
        sourceTag: item.label,
      },
    ]);
  };

  const sendPrompt = async (customText?: string, overrideMode?: CoachMode) => {
    const promptText = (customText ?? input).trim();
    if (!promptText || loading) return;

    const activeMode = overrideMode ?? mode;
    if (overrideMode) setMode(overrideMode);
    if (!customText) setInput("");
    setErrorMsg(null);

    const userMsg: ChatMessage = {
      id: `u-${Date.now()}`,
      role: "user",
      content: promptText,
    };
    const nextHistory = [...messages, userMsg];
    setMessages(nextHistory);
    setLoading(true);

    try {
      const res = await fetch("/api/ai-hint", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          problemId: problem.id,
          mode: activeMode,
          message: promptText,
          code: includeCode && codeContext ? codeContext : undefined,
          history: messages.slice(-6).map((m) => ({
            role: m.role,
            content: m.content,
          })),
        }),
      });
      const data = await res.json();
      if (!res.ok) {
        setErrorMsg(
          data?.error || `Request failed with HTTP ${res.status}`
        );
        return;
      }
      setMessages((prev) => [
        ...prev,
        {
          id: `a-${Date.now()}`,
          role: "assistant",
          content: data.reply,
          sourceTag: `AI · ${data.model || status.model}`,
        },
      ]);
    } catch (err) {
      setErrorMsg(
        err instanceof Error ? err.message : "Failed to reach /api/ai-hint"
      );
    } finally {
      setLoading(false);
    }
  };

  const quickActions: {
    label: string;
    mode: CoachMode;
    prompt: string;
    icon: React.ComponentType<{ className?: string }>;
  }[] = [
    {
      label: "Nudge (No Spoilers)",
      mode: "hint",
      prompt: `Give me a progressive hint for #${problem.id} ${problem.title} without giving away the full C++ code.`,
      icon: Lightbulb,
    },
    {
      label: "Explain Complexity",
      mode: "complexity",
      prompt: `Break down why the optimal approach achieves its time and auxiliary space complexity for #${problem.id} ${problem.title}.`,
      icon: Compass,
    },
    {
      label: "Edge Cases & Traps",
      mode: "doubt",
      prompt: `What edge cases, overflow risks, or off-by-one traps frequently break C++ solutions on #${problem.id} ${problem.title}?`,
      icon: ShieldAlert,
    },
  ];

  if (codeContext?.trim()) {
    quickActions.push({
      label: "Review My C++",
      mode: "review",
      prompt: `Please review my current C++ code for #${problem.id} ${problem.title} for bugs, complexity, and edge cases.`,
      icon: Code2,
    });
  }

  return (
    <section
      id="ai-coach"
      className="border border-[var(--border-strong)] bg-[var(--bg-elevated)] p-4 sm:p-5 space-y-4 rounded-[2px]"
    >
      <EyebrowRule
        index="AI"
        label="Doubt-Solver & Hint Coach"
        rightText={
          status.checked
            ? status.configured
              ? `Connected · ${status.model}`
              : "Offline Local Nudges Ready"
            : "Checking..."
        }
      />

      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2 text-xs text-[var(--text-secondary)]">
          <Bot className="h-4 w-4 text-[var(--accent-ink)] shrink-0" />
          <span>
            Grounded on <strong>#{problem.id} {problem.title}</strong> ({problem.topic})
          </span>
        </div>

        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={revealLocalNudge}
            className="ananta-btn-outline px-2.5 py-1 text-[11px]"
            title="Reveal sequential hint directly from verified syllabus notes (works offline)"
          >
            <Sparkles className="h-3 w-3 text-[var(--accent-ink)]" />
            Built-in Nudge ({(localNudgeIdx % 4) + 1}/4)
          </button>

          {messages.length > 0 && (
            <button
              type="button"
              onClick={() => {
                setMessages([]);
                setErrorMsg(null);
              }}
              className="ananta-btn-outline px-2 py-1 text-[11px] text-[var(--text-muted)]"
              title="Clear chat"
            >
              <Trash2 className="h-3 w-3" />
            </button>
          )}
        </div>
      </div>

      {/* Mode & Quick Prompts */}
      <div className="flex flex-wrap items-center gap-1.5">
        {quickActions.map((qa) => {
          const Icon = qa.icon;
          return (
            <button
              key={qa.label}
              type="button"
              disabled={loading}
              onClick={() => {
                if (qa.mode === "review") setIncludeCode(true);
                sendPrompt(qa.prompt, qa.mode);
              }}
              className={`inline-flex items-center gap-1.5 border px-2.5 py-1 font-mono text-[11px] uppercase tracking-wide transition-colors rounded-[1px] ${
                mode === qa.mode
                  ? "border-[var(--accent)] bg-[var(--accent-soft)] text-[var(--saffron-text)] font-medium"
                  : "border-[var(--border-subtle)] bg-[var(--bg-primary)] text-[var(--text-secondary)] hover:border-[var(--border-strong)] hover:text-[var(--text-primary)]"
              }`}
            >
              <Icon className="h-3 w-3" />
              {qa.label}
            </button>
          );
        })}

        {codeContext?.trim() && (
          <label className="ml-auto inline-flex items-center gap-1.5 font-mono text-[11px] text-[var(--text-secondary)] cursor-pointer select-none">
            <input
              type="checkbox"
              checked={includeCode}
              onChange={(e) => setIncludeCode(e.target.checked)}
              className="accent-[var(--accent)]"
            />
            Attach Editor C++
          </label>
        )}
      </div>

      {status.checked && !status.configured && (
        <div className="border-l-2 border-[var(--accent)] bg-[var(--bg-secondary)] px-3 py-2 text-xs text-[var(--text-secondary)] flex items-start gap-2">
          <HelpCircle className="h-4 w-4 text-[var(--saffron-text)] shrink-0 mt-0.5" />
          <div>
            <strong>Optional Live AI Endpoint:</strong> Add{" "}
            <code className="font-mono text-[var(--text-primary)]">LLM_API_KEY</code> (plus{" "}
            <code className="font-mono text-[var(--text-primary)]">LLM_BASE_URL</code> /{" "}
            <code className="font-mono text-[var(--text-primary)]">LLM_MODEL</code>) to{" "}
            <code className="font-mono">.env.local</code> for live AI Q&amp;A.{" "}
            <strong>Built-in Nudge</strong> above always works offline using verified notes.
          </div>
        </div>
      )}

      {/* Message Stream */}
      {messages.length > 0 && (
        <div
          className={`space-y-3 overflow-y-auto border-y border-[var(--border-subtle)] py-3 ${
            compact ? "max-h-60" : "max-h-96"
          }`}
        >
          {messages.map((m) => (
            <div
              key={m.id}
              className={`border p-3 text-xs space-y-1 rounded-[1px] ${
                m.role === "user"
                  ? "ml-6 border-[var(--border-strong)] bg-[var(--bg-secondary)]"
                  : "mr-4 border-[var(--border-subtle)] bg-[var(--bg-primary)] border-l-2 border-l-[var(--optimal-fg)]"
              }`}
            >
              <div className="flex items-center justify-between font-mono text-[10px] uppercase tracking-wider text-[var(--text-muted)]">
                <span>{m.role === "user" ? "You" : m.sourceTag || "Coach"}</span>
              </div>
              <div className="text-[var(--text-primary)] leading-relaxed">
                <MarkdownText text={m.content} />
              </div>
            </div>
          ))}
          {loading && (
            <div className="flex items-center gap-2 font-mono text-xs text-[var(--text-muted)] px-1">
              <Loader2 className="h-3.5 w-3.5 animate-spin text-[var(--accent)]" />
              Thinking through #{problem.id}...
            </div>
          )}
        </div>
      )}

      {errorMsg && (
        <div className="border border-[var(--brute-border)] bg-[var(--brute-bg)] px-3 py-2 text-xs text-[var(--brute-fg)]">
          {errorMsg}
        </div>
      )}

      {/* Input Composer */}
      <div className="flex gap-2">
        <textarea
          rows={compact ? 2 : 2}
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              sendPrompt();
            }
          }}
          placeholder={`Ask any doubt about #${problem.id} (e.g. "Why can't we sort first?" or "Why use long long here?")...`}
          className="flex-1 resize-none border border-[var(--border-strong)] bg-[var(--bg-primary)] px-3 py-2 text-xs text-[var(--text-primary)] placeholder:text-[var(--text-muted)] focus:border-[var(--accent)] focus:outline-none rounded-[1px]"
        />
        <button
          type="button"
          disabled={loading || !input.trim()}
          onClick={() => sendPrompt()}
          className="ananta-btn px-4 py-2 self-stretch disabled:opacity-40"
        >
          {loading ? (
            <Loader2 className="h-3.5 w-3.5 animate-spin" />
          ) : (
            <Send className="h-3.5 w-3.5" />
          )}
          <span className="hidden sm:inline">Ask</span>
        </button>
      </div>
    </section>
  );
}
