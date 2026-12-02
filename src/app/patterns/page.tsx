import { getInventory, getPatterns } from "@/lib/content";
import { PatternsClient } from "@/components/revision/PatternsClient";

export default function PatternsPage() {
  const patterns = getPatterns();
  const inventory = getInventory();
  return <PatternsClient patterns={patterns} inventory={inventory} />;
}
