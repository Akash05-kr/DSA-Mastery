import Link from "next/link";
import { notFound } from "next/navigation";
import { ArrowRight } from "lucide-react";
import { getProblemsByTopic, getTopicBySlug, getTopics } from "@/lib/content";
import { MarkdownText } from "@/components/ui/MarkdownText";
import {
  CircuitDivider,
  EyebrowRule,
  TiltedStrip,
} from "@/components/ui/EditorialMarks";

export async function generateStaticParams() {
  return getTopics().map((t) => ({ topic: t.slug }));
}

export default async function TopicPage({
  params,
}: {
  params: Promise<{ topic: string }>;
}) {
  const { topic: topicSlug } = await params;
  const topic = getTopicBySlug(topicSlug);
  if (!topic) notFound();

  const items = getProblemsByTopic(topicSlug);
  const readyCount = items.filter((i) => i.contentStatus !== "pending").length;

  return (
    <div className="mx-auto max-w-6xl px-4 sm:px-8 py-8 space-y-8">
      {/* Ananta Broadsheet Chapter Header */}
      <div className="border-b border-[var(--border-strong)] pb-6 space-y-3">
        <EyebrowRule
          index={`CH ${String(topic.order).padStart(2, "0")}`}
          label={`Source pp. ${topic.sourcePages}`}
          rightText={`${readyCount}/${topic.totalEntries} READY`}
        />
        <div className="flex flex-wrap items-center gap-2 pt-1">
          <TiltedStrip tone="saffron">{topic.totalEntries} Entries</TiltedStrip>
          <TiltedStrip tone="green">C++17 Verified</TiltedStrip>
        </div>
        <h1 className="font-display text-4xl sm:text-5xl font-extrabold uppercase tracking-[-0.03em] leading-[0.92]">
          {topic.name}
        </h1>
        <p className="text-base text-[var(--text-secondary)] max-w-3xl">
          {topic.description}
        </p>
      </div>

      {/* Problem Index Rows */}
      <div className="border border-[var(--border-strong)] bg-[var(--bg-elevated)]">
        <div className="px-4 py-3 border-b border-[var(--border-strong)] bg-[var(--bg-secondary)] flex items-center justify-between font-mono text-[11px] font-medium uppercase tracking-[0.08em] text-[var(--text-secondary)]">
          <span>Syllabus Entries ({items.length})</span>
          <span className="hidden sm:inline">Pages &amp; Patterns</span>
        </div>
        <div className="divide-y divide-[var(--border-subtle)]">
          {items.map((item) => (
            <Link
              key={item.id}
              href={`/problems/${item.topicSlug}/${item.slug}`}
              className="flex items-center justify-between gap-4 px-4 py-3 hover:bg-[var(--bg-secondary)] transition-colors group"
            >
              <div className="min-w-0 space-y-1">
                <div className="flex items-center gap-2.5 flex-wrap">
                  <span className="font-mono text-xs font-semibold text-[var(--saffron-text)]">
                    PS-{String(item.id).padStart(3, "0")}
                  </span>
                  <span className="font-semibold text-base text-[var(--text-primary)] group-hover:text-[var(--optimal-fg)] transition-colors">
                    {item.title}
                  </span>
                  <span className="border border-[var(--optimal-border)] bg-[var(--optimal-bg)] px-1.5 py-0.5 font-mono text-[10px] uppercase tracking-wider text-[var(--optimal-fg)]">
                    {item.approachesCount} approaches
                  </span>
                </div>
                <div className="font-mono text-[11px] text-[var(--text-muted)] truncate">
                  {item.patterns.join(" · ")} — pp. {item.sourcePageStart}–
                  {item.sourcePageEnd}
                </div>
              </div>
              <ArrowRight className="h-4 w-4 shrink-0 text-[var(--text-muted)] group-hover:text-[var(--text-primary)] transition-colors" />
            </Link>
          ))}
        </div>
      </div>

      <CircuitDivider />

      {/* Topic Pattern Recognition Guide */}
      {topic.patternGuide.length > 0 && (
        <div className="border border-[var(--border-strong)] bg-[var(--bg-elevated)] p-5 sm:p-6 space-y-4">
          <EyebrowRule index="GUIDE" label="Pattern Recognition Matrix" />
          <h2 className="font-display text-2xl sm:text-3xl font-extrabold uppercase tracking-tight">
            {topic.name}{" "}
            <em className="font-serif italic font-normal normal-case text-[var(--saffron-text)]">
              cheatsheet.
            </em>
          </h2>
          <div className="overflow-x-auto">
            <table className="w-full text-left text-xs border-collapse">
              <thead>
                <tr className="border-b border-[var(--border-strong)] font-mono text-[10px] uppercase tracking-[0.08em] text-[var(--text-secondary)]">
                  <th className="py-2.5 pr-4">Clue in Question</th>
                  <th className="py-2.5 pr-4">Technique / Pattern</th>
                  <th className="py-2.5">Seen In</th>
                </tr>
              </thead>
              <tbody className="divide-y divide-[var(--border-subtle)] text-sm">
                {topic.patternGuide.map((row, idx) => (
                  <tr key={idx}>
                    <td className="py-3 pr-4 font-medium">
                      <MarkdownText text={row.clue} />
                    </td>
                    <td className="py-3 pr-4 text-[var(--text-secondary)]">
                      <MarkdownText text={row.technique} />
                    </td>
                    <td className="py-3 font-mono text-xs text-[var(--saffron-text)] whitespace-nowrap">
                      {row.seenIn}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      )}
    </div>
  );
}
