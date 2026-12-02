import { getInventory, getTopics } from "@/lib/content";
import { InterviewClient } from "@/components/revision/InterviewClient";

export default function InterviewPage() {
  const inventory = getInventory();
  const topics = getTopics();
  return <InterviewClient inventory={inventory} topics={topics} />;
}
