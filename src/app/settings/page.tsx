import { getInventory } from "@/lib/content";
import { SettingsClient } from "@/components/layout/SettingsClient";

export default function SettingsPage() {
  const inventory = getInventory();
  return <SettingsClient inventory={inventory} />;
}
