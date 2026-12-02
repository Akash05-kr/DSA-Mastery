import fs from "node:fs";
import path from "node:path";
import type {
  Flashcard,
  InventoryEntry,
  PatternItem,
  ProblemDocument,
  TopicMeta,
} from "@/types/dsa";

const CONTENT_ROOT = path.join(process.cwd(), "src", "content");

let cachedInventory: InventoryEntry[] | null = null;
let cachedTopics: TopicMeta[] | null = null;

function readJson<T>(relPath: string): T {
  const fullPath = path.join(CONTENT_ROOT, relPath);
  return JSON.parse(fs.readFileSync(fullPath, "utf8")) as T;
}

export function getInventory(): InventoryEntry[] {
  if (!cachedInventory || process.env.NODE_ENV === "development") {
    cachedInventory = readJson<InventoryEntry[]>("inventory.json");
  }
  return cachedInventory;
}

export function getTopics(): TopicMeta[] {
  if (!cachedTopics || process.env.NODE_ENV === "development") {
    cachedTopics = readJson<TopicMeta[]>("topics.json");
  }
  return cachedTopics;
}

export function getTopicBySlug(topicSlug: string): TopicMeta | undefined {
  return getTopics().find((t) => t.slug === topicSlug);
}

export function getProblemsByTopic(topicSlug: string): InventoryEntry[] {
  return getInventory().filter((e) => e.topicSlug === topicSlug);
}

export function getProblemById(id: number): ProblemDocument | null {
  const filename = `p${String(id).padStart(3, "0")}.json`;
  const fullPath = path.join(CONTENT_ROOT, "problems", filename);
  if (!fs.existsSync(fullPath)) return null;
  return JSON.parse(fs.readFileSync(fullPath, "utf8")) as ProblemDocument;
}

export function getProblemBySlug(
  topicSlug: string,
  slug: string
): ProblemDocument | null {
  const entry = getInventory().find(
    (e) => e.topicSlug === topicSlug && e.slug === slug
  );
  if (!entry) return null;
  return getProblemById(entry.id);
}

export function getPatterns(): PatternItem[] {
  const fullPath = path.join(CONTENT_ROOT, "patterns.json");
  if (!fs.existsSync(fullPath)) return [];
  return JSON.parse(fs.readFileSync(fullPath, "utf8")) as PatternItem[];
}

export interface StlEntry {
  id: string;
  name: string;
  category: "container" | "algorithm";
  header: string;
  syntax: string;
  timeComplexity: string;
  whenToUse: string;
  example: string;
  commonMistakes: string[];
}

export interface CodeTemplate {
  id: string;
  title: string;
  category: string;
  description: string;
  timeComplexity: string;
  spaceComplexity: string;
  code: string;
}

export interface CheatSheetData {
  complexities: {
    notation: string;
    name: string;
    n10: string;
    n1000: string;
    n1e5: string;
    typicalUse: string;
  }[];
  edgeCases: { category: string; items: string[] }[];
  mathFormulas: { title: string; formula: string; note: string }[];
  interviewObservations: { clue: string; deduction: string }[];
}

export function getStlReference(): StlEntry[] {
  const fullPath = path.join(CONTENT_ROOT, "stl-reference.json");
  if (!fs.existsSync(fullPath)) return [];
  return JSON.parse(fs.readFileSync(fullPath, "utf8")) as StlEntry[];
}

export function getCodeTemplates(): CodeTemplate[] {
  const fullPath = path.join(CONTENT_ROOT, "templates.json");
  if (!fs.existsSync(fullPath)) return [];
  return JSON.parse(fs.readFileSync(fullPath, "utf8")) as CodeTemplate[];
}

export function getCheatSheets(): CheatSheetData {
  const fullPath = path.join(CONTENT_ROOT, "cheatsheets.json");
  if (!fs.existsSync(fullPath)) {
    return {
      complexities: [],
      edgeCases: [],
      mathFormulas: [],
      interviewObservations: [],
    };
  }
  return JSON.parse(fs.readFileSync(fullPath, "utf8")) as CheatSheetData;
}

export function getFlashcards(): Flashcard[] {
  const fullPath = path.join(CONTENT_ROOT, "flashcards.json");
  if (!fs.existsSync(fullPath)) return [];
  return JSON.parse(fs.readFileSync(fullPath, "utf8")) as Flashcard[];
}

export function computeCoverageStats() {
  const inv = getInventory();
  const topics = getTopics();

  let totalApproaches = 0;
  let totalCpp = 0;
  let totalTestedCpp = 0;
  let totalDryRuns = 0;
  let totalCorrections = 0;
  const specializedVisSet = new Set<string>();

  for (const entry of inv) {
    if (entry.contentStatus !== "pending") {
      const doc = getProblemById(entry.id);
      if (doc) {
        totalCorrections += doc.corrections?.length ?? 0;
        for (const ap of doc.approaches) {
          totalApproaches += 1;
          if (ap.executableCppCode?.trim()) totalCpp += 1;
          if (ap.verificationStatus === "tested") totalTestedCpp += 1;
          totalDryRuns += ap.dryRuns?.length ?? 0;
          if (ap.visualizationType && ap.visualizationType !== "table") {
            specializedVisSet.add(`${doc.id}:${ap.visualizationType}`);
          }
        }
      }
    }
  }

  return {
    totalSourceEntries: inv.length,
    totalMigrated: inv.filter((e) => e.contentStatus === "migrated").length,
    totalNewlyCreated: inv.filter((e) =>
      ["created", "reviewed", "verified"].includes(e.contentStatus)
    ).length,
    totalReviewed: inv.filter((e) =>
      ["reviewed", "verified"].includes(e.contentStatus)
    ).length,
    totalVerified: inv.filter((e) => e.verificationStatus === "tested").length,
    totalPending: inv.filter((e) => e.contentStatus === "pending").length,
    totalApproaches,
    totalCpp,
    totalTestedCpp,
    totalDryRuns,
    totalSpecializedVisualizations: specializedVisSet.size,
    totalCorrections,
    flaggedAnomalies: inv.filter((e) => Boolean(e.flag)).length,
    byTopic: topics.map((t) => {
      const items = inv.filter((e) => e.topicSlug === t.slug);
      return {
        slug: t.slug,
        name: t.name,
        total: items.length,
        migrated: items.filter((e) => e.contentStatus === "migrated").length,
        newlyCreated: items.filter((e) =>
          ["created", "reviewed", "verified"].includes(e.contentStatus)
        ).length,
        verified: items.filter((e) => e.verificationStatus === "tested").length,
        pending: items.filter((e) => e.contentStatus === "pending").length,
      };
    }),
  };
}
