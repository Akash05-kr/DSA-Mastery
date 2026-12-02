import MiniSearch from "minisearch";
import type { InventoryEntry } from "@/types/dsa";

export interface SearchHit {
  entry: InventoryEntry;
  score: number;
  matchExcerpt: string;
}

export function createInventorySearch(entries: InventoryEntry[]) {
  const map = new Map<number, InventoryEntry>();
  for (const e of entries) map.set(e.id, e);

  const mini = new MiniSearch({
    fields: [
      "title",
      "originalTitle",
      "topic",
      "subtopic",
      "patternsText",
      "keywordsText",
      "oneLineTakeaway",
      "idStr",
      "pageStr",
    ],
    storeFields: ["id"],
    searchOptions: {
      boost: { title: 4, idStr: 5, patternsText: 2.5, topic: 2 },
      fuzzy: 0.2,
      prefix: true,
    },
  });

  mini.addAll(
    entries.map((e) => ({
      id: e.id,
      idStr: `${e.id} #${e.id}`,
      title: e.title,
      originalTitle: e.originalTitle,
      topic: e.topic,
      subtopic: e.subtopic,
      patternsText: e.patterns.join(" "),
      keywordsText: e.keywords.join(" "),
      oneLineTakeaway: e.oneLineTakeaway,
      pageStr: `p.${e.sourcePageStart} ${e.sourcePageStart}-${e.sourcePageEnd}`,
    }))
  );

  return {
    search(query: string, limit = 20): SearchHit[] {
      const q = query.trim();
      if (!q) return [];

      // Exact numeric ID or page match boost
      const numMatch = q.replace(/^#/, "");
      const results = mini.search(numMatch).slice(0, limit);

      return results
        .map((r) => {
          const entry = map.get(r.id as number);
          if (!entry) return null;
          return {
            entry,
            score: r.score,
            matchExcerpt: entry.oneLineTakeaway,
          };
        })
        .filter((x): x is SearchHit => x !== null);
    },
  };
}
