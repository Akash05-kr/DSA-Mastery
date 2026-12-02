import { getInventory, getTopics } from "@/lib/content";
import { DsaSheetClient } from "@/components/sheet/DsaSheetClient";

export default function SheetPage() {
  const inventory = getInventory();
  const topics = getTopics();
  return <DsaSheetClient inventory={inventory} topics={topics} />;
}
