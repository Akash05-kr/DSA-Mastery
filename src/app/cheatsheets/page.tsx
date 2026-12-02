import {
  getCheatSheets,
  getCodeTemplates,
  getStlReference,
} from "@/lib/content";
import { CheatsheetsClient } from "@/components/revision/CheatsheetsClient";

export default function CheatsheetsPage() {
  const stl = getStlReference();
  const templates = getCodeTemplates();
  const cheatsheets = getCheatSheets();
  return (
    <CheatsheetsClient
      stl={stl}
      templates={templates}
      cheatsheets={cheatsheets}
    />
  );
}
