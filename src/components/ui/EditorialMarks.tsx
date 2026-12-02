import React from "react";

export function EyebrowRule({
  index,
  label,
  rightText,
  className = "",
}: {
  index?: string;
  label: string;
  rightText?: string;
  className?: string;
}) {
  return (
    <div
      className={`flex items-center gap-3 font-mono text-[11px] font-medium uppercase tracking-[0.1em] text-[var(--text-secondary)] ${className}`}
    >
      {index && (
        <span className="text-[var(--saffron-text)] font-semibold">
          {index}
        </span>
      )}
      <span className="shrink-0">{label}</span>
      <span className="h-px flex-1 bg-[var(--border-subtle)]" aria-hidden="true" />
      {rightText && (
        <span className="shrink-0 text-[10px] text-[var(--text-muted)]">
          {rightText}
        </span>
      )}
    </div>
  );
}

export function CircuitDivider({ className = "" }: { className?: string }) {
  return (
    <div
      className={`my-2 flex items-center gap-2 text-[var(--border-strong)] ${className}`}
      aria-hidden="true"
    >
      <svg
        viewBox="0 0 600 24"
        fill="none"
        className="h-5 w-full max-w-2xl"
        preserveAspectRatio="none"
      >
        <path
          d="M0 12 H180 L196 4 H340 L356 20 H480 L492 12 H600"
          stroke="currentColor"
          strokeWidth="1.25"
        />
        <circle
          cx="196"
          cy="4"
          r="3"
          fill="var(--bg-primary)"
          stroke="var(--accent)"
          strokeWidth="1.5"
        />
        <circle
          cx="356"
          cy="20"
          r="3"
          fill="var(--bg-primary)"
          stroke="var(--optimal-fg)"
          strokeWidth="1.5"
        />
      </svg>
    </div>
  );
}

export function TiltedStrip({
  children,
  tone = "saffron",
  className = "",
}: {
  children: React.ReactNode;
  tone?: "saffron" | "ink" | "navy" | "green";
  className?: string;
}) {
  const palette: Record<typeof tone, string> = {
    saffron: "bg-[var(--accent)] text-[#16181d]",
    ink: "bg-[var(--text-primary)] text-[var(--bg-primary)]",
    navy: "bg-[#13204a] text-[#f7f0e3]",
    green: "bg-[var(--optimal-fg)] text-white",
  };

  return (
    <span
      className={`inline-block -rotate-1 px-2 py-0.5 font-mono text-[10px] font-medium uppercase tracking-[0.08em] ${palette[tone]} ${className}`}
    >
      {children}
    </span>
  );
}
