"use client";

import React from "react";

interface MarkdownTextProps {
  text: string;
  className?: string;
}

export function MarkdownText({ text, className = "" }: MarkdownTextProps) {
  if (!text) return null;

  // Tokenize inline `code`, **bold**, and *italic*
  const parts = text.split(/(`[^`]+`|\*\*[^*]+\*\*|\*[^*\s][^*]*?\*)/g);

  return (
    <span className={className}>
      {parts.map((part, idx) => {
        if (part.startsWith("`") && part.endsWith("`") && part.length >= 2) {
          return (
            <code
              key={idx}
              className="rounded bg-[var(--bg-tertiary)] px-1.5 py-0.5 font-mono text-[0.88em] text-[var(--accent)]"
            >
              {part.slice(1, -1)}
            </code>
          );
        }
        if (part.startsWith("**") && part.endsWith("**") && part.length >= 4) {
          return (
            <strong key={idx} className="font-semibold text-[var(--text-primary)]">
              {part.slice(2, -2)}
            </strong>
          );
        }
        if (part.startsWith("*") && part.endsWith("*") && part.length >= 2) {
          return (
            <em key={idx} className="italic">
              {part.slice(1, -1)}
            </em>
          );
        }
        return <React.Fragment key={idx}>{part}</React.Fragment>;
      })}
    </span>
  );
}
