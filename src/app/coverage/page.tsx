import Link from "next/link";
import { CheckCircle2, AlertTriangle, Code2, Layers, ShieldCheck } from "lucide-react";
import { computeCoverageStats } from "@/lib/content";
import { EyebrowRule } from "@/components/ui/EditorialMarks";

export default function CoveragePage() {
  const stats = computeCoverageStats();

  const pctReady = stats.totalSourceEntries
    ? Math.round(
        ((stats.totalMigrated + stats.totalNewlyCreated) /
          stats.totalSourceEntries) *
          1000
      ) / 10
    : 0;

  return (
    <div className="mx-auto max-w-6xl px-4 sm:px-6 py-8 space-y-6">
      <EyebrowRule
        index="10"
        label="Audit & Integrity Report"
        rightText={`${pctReady}% READY`}
      />
      <div className="border-b-2 border-[var(--border-strong)] pb-4 space-y-1">
        <div className="flex items-center gap-2 text-xs font-mono text-[var(--accent)]">
          <ShieldCheck className="h-4 w-4" />
          <span>DATA-DRIVEN CONTENT VERIFICATION REPORT</span>
        </div>
        <h1 className="font-display text-4xl font-extrabold uppercase tracking-tight">
          Syllabus Coverage &amp; Verification Status
        </h1>
        <p className="text-xs text-[var(--text-secondary)]">
          Calculated dynamically from{" "}
          <code>src/content/inventory.json</code> and all{" "}
          <code>src/content/problems/p*.json</code> files.
        </p>
      </div>

      {/* Top Metrics */}
      <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-0 border border-[var(--border-strong)] bg-[var(--bg-secondary)] divide-x divide-y sm:divide-y-0 divide-[var(--border-subtle)]">
        <div className="p-4">
          <div className="font-mono text-[10px] uppercase tracking-wider text-[var(--text-secondary)]">
            Total Source Entries
          </div>
          <div className="mt-1.5 font-display text-3xl font-extrabold">
            {stats.totalSourceEntries}
          </div>
          <div className="font-mono text-[11px] text-[var(--text-muted)]">
            {pctReady}% content ready
          </div>
        </div>

        <div className="p-4">
          <div className="font-mono text-[10px] uppercase tracking-wider text-[var(--text-secondary)]">
            Migrated
          </div>
          <div className="mt-1.5 font-display text-3xl font-extrabold text-[var(--optimal-fg)]">
            {stats.totalMigrated}
          </div>
          <div className="font-mono text-[11px] text-[var(--text-muted)]">
            Handbook Vols 1–7
          </div>
        </div>

        <div className="p-4">
          <div className="font-mono text-[10px] uppercase tracking-wider text-[var(--text-secondary)]">
            Newly Created
          </div>
          <div className="mt-1.5 font-display text-3xl font-extrabold text-[var(--accent)]">
            {stats.totalNewlyCreated}
          </div>
          <div className="font-mono text-[11px] text-[var(--text-muted)]">
            Phase 5 entries
          </div>
        </div>

        <div className="p-4">
          <div className="font-mono text-[10px] uppercase tracking-wider text-[var(--text-secondary)]">
            Pending
          </div>
          <div className="mt-1.5 font-display text-3xl font-extrabold text-[var(--better-fg)]">
            {stats.totalPending}
          </div>
          <div className="font-mono text-[11px] text-[var(--text-muted)]">
            Honest pending state
          </div>
        </div>

        <div className="p-4">
          <div className="font-mono text-[10px] uppercase tracking-wider text-[var(--text-secondary)]">
            C++17 Approaches
          </div>
          <div className="mt-1.5 font-display text-3xl font-extrabold">
            {stats.totalTestedCpp}/{stats.totalApproaches}
          </div>
          <div className="font-mono text-[11px] text-[var(--text-muted)]">
            Tested / Total
          </div>
        </div>

        <div className="p-4">
          <div className="font-mono text-[10px] uppercase tracking-wider text-[var(--text-secondary)]">
            Dry Runs &amp; Fixes
          </div>
          <div className="mt-1.5 font-display text-3xl font-extrabold">
            {stats.totalDryRuns}
          </div>
          <div className="font-mono text-[11px] text-[var(--text-muted)]">
            {stats.totalCorrections} source fixes
          </div>
        </div>
      </div>

      {/* Detailed Metrics Summary */}
      <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs">
        <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-4 flex items-center gap-3">
          <CheckCircle2 className="h-5 w-5 text-[var(--optimal-fg)] shrink-0" />
          <div>
            <div className="font-semibold">
              Verified Entries: {stats.totalVerified}
            </div>
            <div className="text-[var(--text-secondary)]">
              Compiled with g++ -std=c++17 and matched expected outputs
            </div>
          </div>
        </div>
        <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-4 flex items-center gap-3">
          <Code2 className="h-5 w-5 text-[var(--accent)] shrink-0" />
          <div>
            <div className="font-semibold">
              Available C++ Files: {stats.totalCpp}
            </div>
            <div className="text-[var(--text-secondary)]">
              Specialized visualizations: {stats.totalSpecializedVisualizations}
            </div>
          </div>
        </div>
        <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] p-4 flex items-center gap-3">
          <AlertTriangle className="h-5 w-5 text-[var(--better-fg)] shrink-0" />
          <div>
            <div className="font-semibold">
              Source Anomalies Flagged: {stats.flaggedAnomalies}
            </div>
            <div className="text-[var(--text-secondary)]">
              Documented corrections: {stats.totalCorrections}
            </div>
          </div>
        </div>
      </div>

      {/* Topic-wise Breakdown Table */}
      <div className="rounded-[2px] border border-[var(--border-strong)] bg-[var(--bg-secondary)] overflow-hidden">
        <div className="px-4 py-3 border-b-2 border-[var(--border-strong)] bg-[var(--bg-tertiary)] flex items-center gap-2 font-mono text-xs font-bold uppercase tracking-wider text-[var(--text-secondary)]">
          <Layers className="h-4 w-4" />
          <span>Topic-Wise Content Breakdown</span>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs border-collapse">
            <thead>
              <tr className="border-b-2 border-[var(--border-strong)] font-mono text-[10px] uppercase tracking-wider text-[var(--text-muted)]">
                <th className="py-2.5 px-4">Topic</th>
                <th className="py-2.5 px-3 text-right">Total</th>
                <th className="py-2.5 px-3 text-right">Migrated</th>
                <th className="py-2.5 px-3 text-right">Newly Created</th>
                <th className="py-2.5 px-3 text-right">Verified</th>
                <th className="py-2.5 px-3 text-right">Pending</th>
                <th className="py-2.5 px-4">Status</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-[var(--border-subtle)]">
              {stats.byTopic.map((row) => {
                const status =
                  row.pending === 0
                    ? "Complete"
                    : row.migrated + row.newlyCreated > 0
                      ? "In Progress"
                      : "Pending";
                return (
                  <tr key={row.slug} className="hover:bg-[var(--bg-primary)]/60">
                    <td className="py-2.5 px-4 font-semibold">
                      <Link
                        href={`/topics/${row.slug}`}
                        className="hover:text-[var(--accent)]"
                      >
                        {row.name}
                      </Link>
                    </td>
                    <td className="py-2.5 px-3 text-right font-mono">
                      {row.total}
                    </td>
                    <td className="py-2.5 px-3 text-right font-mono text-[var(--optimal-fg)]">
                      {row.migrated}
                    </td>
                    <td className="py-2.5 px-3 text-right font-mono text-[var(--accent)]">
                      {row.newlyCreated}
                    </td>
                    <td className="py-2.5 px-3 text-right font-mono">
                      {row.verified}
                    </td>
                    <td className="py-2.5 px-3 text-right font-mono text-[var(--better-fg)]">
                      {row.pending}
                    </td>
                    <td className="py-2.5 px-4">
                      <span
                        className={`rounded-[1px] px-2 py-0.5 font-mono text-[10px] uppercase font-semibold ${
                          status === "Complete"
                            ? "bg-[var(--optimal-bg)] text-[var(--optimal-fg)] border border-[var(--optimal-border)]"
                            : status === "In Progress"
                              ? "bg-[var(--accent-soft)] text-[var(--accent)]"
                              : "bg-[var(--bg-tertiary)] text-[var(--text-muted)]"
                        }`}
                      >
                        {status}
                      </span>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
