import { getFlashcards, getInventory, getTopics } from "@/lib/content";
import { RevisionClient } from "@/components/revision/RevisionClient";

export default function RevisionPage() {
  const inventory = getInventory();
  const topics = getTopics();
  const flashcards = getFlashcards();
  return (
    <RevisionClient
      inventory={inventory}
      topics={topics}
      flashcards={flashcards}
    />
  );
}
