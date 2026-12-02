import { getInventory } from "@/lib/content";
import { PlaygroundClient } from "@/components/code-editor/PlaygroundClient";

export default function PlaygroundPage() {
  const inventory = getInventory();
  return <PlaygroundClient inventory={inventory} />;
}
