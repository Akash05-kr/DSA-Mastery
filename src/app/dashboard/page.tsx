import {
  computeCoverageStats,
  getInventory,
  getTopics,
} from "@/lib/content";
import { DashboardClient } from "@/components/dashboard/DashboardClient";

export default function DashboardPage() {
  const inventory = getInventory();
  const topics = getTopics();
  const coverage = computeCoverageStats();

  return (
    <DashboardClient
      inventory={inventory}
      topics={topics}
      coverageSummary={{
        totalSourceEntries: coverage.totalSourceEntries,
        totalMigrated: coverage.totalMigrated,
        totalNewlyCreated: coverage.totalNewlyCreated,
        totalVerified: coverage.totalVerified,
        totalPending: coverage.totalPending,
        totalApproaches: coverage.totalApproaches,
        totalDryRuns: coverage.totalDryRuns,
      }}
    />
  );
}
