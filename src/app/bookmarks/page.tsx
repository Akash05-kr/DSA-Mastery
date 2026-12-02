import { getInventory } from "@/lib/content";
import { BookmarksClient } from "@/components/revision/BookmarksClient";

export default function BookmarksPage() {
  const inventory = getInventory();
  return <BookmarksClient inventory={inventory} />;
}
