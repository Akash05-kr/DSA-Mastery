import { describe, expect, it, vi } from "vitest";
import fs from "node:fs";
import path from "node:path";
import { NextRequest } from "next/server";
import { ProblemDocumentSchema, InventoryEntrySchema } from "@/lib/schema";
import { createInventorySearch } from "@/lib/search";
import { nextIntervalDays } from "@/store/progressStore";
import { GET as getAiHintStatus, POST as postAiHint } from "@/app/api/ai-hint/route";
import type { Flashcard, InventoryEntry, TopicMeta } from "@/types/dsa";

const contentDir = path.join(process.cwd(), "src", "content");

describe("DSA Mastery Core Integrity", () => {
  const inventory = JSON.parse(
    fs.readFileSync(path.join(contentDir, "inventory.json"), "utf8")
  ) as InventoryEntry[];

  const topics = JSON.parse(
    fs.readFileSync(path.join(contentDir, "topics.json"), "utf8")
  ) as TopicMeta[];

  const flashcards = JSON.parse(
    fs.readFileSync(path.join(contentDir, "flashcards.json"), "utf8")
  ) as Flashcard[];

  it("contains all 432 verified syllabus entries with unique IDs and slugs", () => {
    expect(inventory).toHaveLength(432);
    const ids = new Set<number>();
    const slugs = new Set<string>();
    for (const entry of inventory) {
      expect(InventoryEntrySchema.safeParse(entry).success).toBe(true);
      expect(entry.contentStatus).not.toBe("pending");
      expect(ids.has(entry.id)).toBe(false);
      ids.add(entry.id);
      const key = `${entry.topicSlug}/${entry.slug}`;
      expect(slugs.has(key)).toBe(false);
      slugs.add(key);
    }
  });

  it("validates all 432 problems #1-#432 against ProblemDocumentSchema with verified approaches and dry runs", () => {
    for (let id = 1; id <= 432; id++) {
      const pPath = path.join(
        contentDir,
        "problems",
        `p${String(id).padStart(3, "0")}.json`
      );
      const raw = JSON.parse(fs.readFileSync(pPath, "utf8"));
      const parsed = ProblemDocumentSchema.safeParse(raw);
      if (!parsed.success) {
        throw new Error(`Schema error in p${id}: ${parsed.error.message}`);
      }
      expect(["migrated", "created", "reviewed", "verified"]).toContain(
        raw.contentStatus
      );
      if (id <= 86) {
        expect(raw.contentStatus).toBe("migrated");
      }
      expect(raw.approaches.length).toBeGreaterThan(0);
      for (const ap of raw.approaches) {
        expect(ap.dryRuns.length).toBeGreaterThan(0);
        expect(ap.executableCppCode.length).toBeGreaterThan(20);
      }
    }
  });

  it("covers all 17 topics with structured pattern guides and multi-topic flashcards", () => {
    expect(topics).toHaveLength(17);
    const totalFromTopics = topics.reduce((sum, t) => sum + t.totalEntries, 0);
    expect(totalFromTopics).toBe(432);
    for (const topic of topics) {
      expect(Array.isArray(topic.patternGuide)).toBe(true);
      expect(topic.patternGuide.length).toBeGreaterThan(0);
      for (const row of topic.patternGuide) {
        expect(row.clue.length).toBeGreaterThan(0);
        expect(row.technique.length).toBeGreaterThan(0);
        expect(row.seenIn.length).toBeGreaterThan(0);
      }
    }

    const coveredTopics = new Set(flashcards.map((f) => f.topicSlug));
    expect(flashcards.length).toBeGreaterThanOrEqual(30);
    expect(coveredTopics.size).toBe(17);
  });

  it("supports global fuzzy and ID search via MiniSearch", () => {
    const engine = createInventorySearch(inventory);
    const hits = engine.search("Aggressive Cows");
    expect(hits.length).toBeGreaterThan(0);
    expect(hits[0].entry.id).toBe(87);

    const kadaneHits = engine.search("Kadane");
    expect(kadaneHits.some((h) => h.entry.id === 45)).toBe(true);

    const trieHits = engine.search("Maximum Xor Queries");
    expect(trieHits.some((h) => h.entry.id === 432)).toBe(true);
  });

  it("computes spaced repetition intervals cleanly", () => {
    expect(nextIntervalDays(1, "again")).toBe(1);
    expect(nextIntervalDays(1, "good")).toBe(3);
    expect(nextIntervalDays(3, "good")).toBe(7);
    expect(nextIntervalDays(7, "easy")).toBe(30);
  });
});

describe("Optional AI Hint & Doubt-Solver API", () => {
  it("reports configured=false and returns HTTP 503 when LLM_API_KEY is unset", async () => {
    const prevLlm = process.env.LLM_API_KEY;
    const prevOpenAi = process.env.OPENAI_API_KEY;
    delete process.env.LLM_API_KEY;
    delete process.env.OPENAI_API_KEY;

    try {
      const statusRes = await getAiHintStatus();
      const statusJson = await statusRes.json();
      expect(statusRes.status).toBe(200);
      expect(statusJson.configured).toBe(false);
      expect(typeof statusJson.model).toBe("string");

      const req = new NextRequest("http://localhost:3000/api/ai-hint", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          problemId: 45,
          mode: "hint",
          message: "Give me a hint",
        }),
      });
      const postRes = await postAiHint(req);
      const postJson = await postRes.json();
      expect(postRes.status).toBe(503);
      expect(postJson.configured).toBe(false);
      expect(typeof postJson.error).toBe("string");
    } finally {
      if (prevLlm !== undefined) process.env.LLM_API_KEY = prevLlm;
      if (prevOpenAi !== undefined) process.env.OPENAI_API_KEY = prevOpenAi;
    }
  });

  it("validates payloads and proxies OpenAI-compatible chat completions when configured", async () => {
    const prevKey = process.env.LLM_API_KEY;
    const prevBase = process.env.LLM_BASE_URL;
    const prevModel = process.env.LLM_MODEL;
    const prevFetch = globalThis.fetch;

    process.env.LLM_API_KEY = "test-key-never-committed";
    process.env.LLM_BASE_URL = "https://example.invalid/v1";
    process.env.LLM_MODEL = "deepseek-v4.1-flash";

    const mockFetch = vi.fn().mockResolvedValue({
      ok: true,
      json: async () => ({
        model: "deepseek-v4.1-flash",
        choices: [
          {
            message: {
              content: "Track the running sum and reset whenever it drops below 0.",
            },
          },
        ],
      }),
    });
    globalThis.fetch = mockFetch as unknown as typeof fetch;

    try {
      const statusRes = await getAiHintStatus();
      const statusJson = await statusRes.json();
      expect(statusJson.configured).toBe(true);
      expect(statusJson.providerHost).toBe("example.invalid");

      const badReq = new NextRequest("http://localhost:3000/api/ai-hint", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ problemId: 9999, mode: "hint", message: "Hi" }),
      });
      const badRes = await postAiHint(badReq);
      expect(badRes.status).toBe(400);

      const missingReq = new NextRequest("http://localhost:3000/api/ai-hint", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ problemId: 999, mode: "doubt", message: "Hi" }),
      });
      const missingRes = await postAiHint(missingReq);
      expect(missingRes.status).toBe(404);

      const goodReq = new NextRequest("http://localhost:3000/api/ai-hint", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          problemId: 45,
          mode: "hint",
          message: "Why reset curSum?",
          history: [{ role: "user", content: "I tried brute force" }],
        }),
      });
      const goodRes = await postAiHint(goodReq);
      const goodJson = await goodRes.json();
      expect(goodRes.status).toBe(200);
      expect(goodJson.reply).toContain("running sum");
      expect(goodJson.model).toBe("deepseek-v4.1-flash");

      expect(mockFetch).toHaveBeenCalledTimes(1);
      const [calledUrl, calledInit] = mockFetch.mock.calls[0];
      expect(calledUrl).toBe("https://example.invalid/v1/chat/completions");
      expect(calledInit.headers.Authorization).toBe("Bearer test-key-never-committed");
      const sentBody = JSON.parse(calledInit.body);
      expect(sentBody.messages[0].role).toBe("system");
      expect(sentBody.messages[0].content).toContain("Problem #45");
      expect(sentBody.messages[1]).toEqual({
        role: "user",
        content: "I tried brute force",
      });
    } finally {
      globalThis.fetch = prevFetch;
      if (prevKey === undefined) delete process.env.LLM_API_KEY;
      else process.env.LLM_API_KEY = prevKey;
      if (prevBase === undefined) delete process.env.LLM_BASE_URL;
      else process.env.LLM_BASE_URL = prevBase;
      if (prevModel === undefined) delete process.env.LLM_MODEL;
      else process.env.LLM_MODEL = prevModel;
    }
  });
});
