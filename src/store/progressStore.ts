"use client";

import { create } from "zustand";
import { persist } from "zustand/middleware";
import type {
  ActivityEvent,
  FlashcardProgress,
  LearningStatus,
  ProblemProgress,
  RecallRating,
} from "@/types/dsa";

const INTERVAL_LADDER = [1, 3, 7, 14, 30];

export function nextIntervalDays(
  currentDays: number,
  rating: RecallRating
): number {
  const idx = INTERVAL_LADDER.findIndex((d) => d >= currentDays);
  if (rating === "again") return 1;
  if (rating === "hard") return Math.max(1, Math.round((currentDays || 1) * 1.2));
  if (rating === "good") {
    if (idx === -1) return Math.round(currentDays * 1.5);
    return INTERVAL_LADDER[Math.min(idx + 1, INTERVAL_LADDER.length - 1)];
  }
  // easy
  if (idx === -1) return Math.round(currentDays * 2);
  return INTERVAL_LADDER[Math.min(idx + 2, INTERVAL_LADDER.length - 1)];
}

export function addDaysIso(isoDate: string, days: number): string {
  const d = new Date(isoDate);
  d.setUTCDate(d.getUTCDate() + days);
  return d.toISOString();
}

export function todayKey(): string {
  return new Date().toISOString().slice(0, 10);
}

export function computeStreak(activeDates: string[]): number {
  if (!activeDates.length) return 0;
  const set = new Set(activeDates);
  const d = new Date();
  let key = d.toISOString().slice(0, 10);
  if (!set.has(key)) {
    d.setUTCDate(d.getUTCDate() - 1);
    key = d.toISOString().slice(0, 10);
    if (!set.has(key)) return 0;
  }
  let streak = 0;
  while (set.has(key)) {
    streak += 1;
    d.setUTCDate(d.getUTCDate() - 1);
    key = d.toISOString().slice(0, 10);
  }
  return streak;
}

interface ProgressStoreState {
  schemaVersion: number;
  theme: "dark" | "light";
  problems: Record<number, ProblemProgress>;
  flashcards: Record<string, FlashcardProgress>;
  activity: ActivityEvent[];
  activeDates: string[];
  lastStudiedProblemId?: number;
  distractionFree: boolean;

  setTheme: (theme: "dark" | "light") => void;
  toggleTheme: () => void;
  setDistractionFree: (val: boolean) => void;
  getProblemProgress: (id: number) => ProblemProgress;
  setProblemStatus: (id: number, status: LearningStatus) => void;
  toggleBookmark: (id: number) => void;
  toggleRevisionFlag: (id: number) => void;
  setProblemNotes: (id: number, notes: string) => void;
  setConfidence: (id: number, confidence: 1 | 2 | 3 | 4 | 5) => void;
  setPersonalDifficulty: (id: number, diff: "Easy" | "Medium" | "Hard") => void;
  markApproachStudied: (id: number, approachId: string) => void;
  recordStudyVisit: (id: number) => void;
  reviewProblem: (id: number, rating: RecallRating) => void;
  reviewFlashcard: (cardId: string, rating: RecallRating) => void;
  exportJson: () => string;
  importJson: (jsonStr: string) => { ok: boolean; error?: string };
  resetAll: () => void;
}

const DEFAULT_PROBLEM = (id: number): ProblemProgress => ({
  problemId: id,
  status: "not-started",
  bookmarked: false,
  markedForRevision: false,
  notes: "",
  intervalDays: 0,
  attempts: 0,
  confidence: 3,
  approachesStudied: [],
});

function appendActivity(
  list: ActivityEvent[],
  problemId: number,
  action: string
): ActivityEvent[] {
  const evt: ActivityEvent = {
    id: `${Date.now()}-${Math.random().toString(36).slice(2, 7)}`,
    timestamp: new Date().toISOString(),
    problemId,
    action,
  };
  return [evt, ...list].slice(0, 50);
}

function recordActiveDate(dates: string[]): string[] {
  const t = todayKey();
  if (dates.includes(t)) return dates;
  return [...dates, t].slice(-365);
}

export const useProgressStore = create<ProgressStoreState>()(
  persist(
    (set, get) => ({
      schemaVersion: 1,
      theme: "light",
      problems: {},
      flashcards: {},
      activity: [],
      activeDates: [],
      lastStudiedProblemId: undefined,
      distractionFree: false,

      setTheme: (theme) => set({ theme }),
      toggleTheme: () =>
        set((s) => ({ theme: s.theme === "dark" ? "light" : "dark" })),
      setDistractionFree: (distractionFree) => set({ distractionFree }),

      getProblemProgress: (id) => get().problems[id] ?? DEFAULT_PROBLEM(id),

      setProblemStatus: (id, status) =>
        set((s) => {
          const prev = s.problems[id] ?? DEFAULT_PROBLEM(id);
          const now = new Date().toISOString();
          const nextRev =
            status === "solved" || status === "needs-revision"
              ? addDaysIso(now, prev.intervalDays || 1)
              : prev.nextRevisionAt;
          return {
            problems: {
              ...s.problems,
              [id]: {
                ...prev,
                status,
                markedForRevision:
                  status === "needs-revision" ? true : prev.markedForRevision,
                lastAttemptedAt: now,
                attempts: prev.attempts + 1,
                nextRevisionAt: nextRev,
                intervalDays: prev.intervalDays || 1,
              },
            },
            lastStudiedProblemId: id,
            activeDates: recordActiveDate(s.activeDates),
            activity: appendActivity(s.activity, id, `Marked as ${status}`),
          };
        }),

      toggleBookmark: (id) =>
        set((s) => {
          const prev = s.problems[id] ?? DEFAULT_PROBLEM(id);
          const next = !prev.bookmarked;
          return {
            problems: {
              ...s.problems,
              [id]: { ...prev, bookmarked: next },
            },
            activity: appendActivity(
              s.activity,
              id,
              next ? "Bookmarked problem" : "Removed bookmark"
            ),
          };
        }),

      toggleRevisionFlag: (id) =>
        set((s) => {
          const prev = s.problems[id] ?? DEFAULT_PROBLEM(id);
          const next = !prev.markedForRevision;
          const now = new Date().toISOString();
          return {
            problems: {
              ...s.problems,
              [id]: {
                ...prev,
                markedForRevision: next,
                nextRevisionAt: next ? now : prev.nextRevisionAt,
              },
            },
            activity: appendActivity(
              s.activity,
              id,
              next ? "Added to revision queue" : "Cleared revision flag"
            ),
          };
        }),

      setProblemNotes: (id, notes) =>
        set((s) => {
          const prev = s.problems[id] ?? DEFAULT_PROBLEM(id);
          return {
            problems: { ...s.problems, [id]: { ...prev, notes } },
          };
        }),

      setConfidence: (id, confidence) =>
        set((s) => {
          const prev = s.problems[id] ?? DEFAULT_PROBLEM(id);
          return {
            problems: { ...s.problems, [id]: { ...prev, confidence } },
          };
        }),

      setPersonalDifficulty: (id, personalDifficulty) =>
        set((s) => {
          const prev = s.problems[id] ?? DEFAULT_PROBLEM(id);
          return {
            problems: { ...s.problems, [id]: { ...prev, personalDifficulty } },
          };
        }),

      markApproachStudied: (id, approachId) =>
        set((s) => {
          const prev = s.problems[id] ?? DEFAULT_PROBLEM(id);
          if (prev.approachesStudied.includes(approachId)) return s;
          return {
            problems: {
              ...s.problems,
              [id]: {
                ...prev,
                approachesStudied: [...prev.approachesStudied, approachId],
              },
            },
          };
        }),

      recordStudyVisit: (id) =>
        set((s) => ({
          lastStudiedProblemId: id,
          activeDates: recordActiveDate(s.activeDates),
        })),

      reviewProblem: (id, rating) =>
        set((s) => {
          const prev = s.problems[id] ?? DEFAULT_PROBLEM(id);
          const now = new Date().toISOString();
          const days = nextIntervalDays(prev.intervalDays || 1, rating);
          const nextStatus: LearningStatus =
            rating === "again"
              ? "needs-revision"
              : rating === "easy" && (prev.intervalDays || 0) >= 14
                ? "mastered"
                : prev.status === "not-started"
                  ? "learning"
                  : prev.status;
          return {
            problems: {
              ...s.problems,
              [id]: {
                ...prev,
                status: nextStatus,
                markedForRevision: rating === "again",
                intervalDays: days,
                lastRevisedAt: now,
                nextRevisionAt: addDaysIso(now, days),
              },
            },
            activeDates: recordActiveDate(s.activeDates),
            activity: appendActivity(
              s.activity,
              id,
              `Revised (${rating}, next in ${days}d)`
            ),
          };
        }),

      reviewFlashcard: (cardId, rating) =>
        set((s) => {
          const prev = s.flashcards[cardId];
          const now = new Date().toISOString();
          const days = nextIntervalDays(prev?.intervalDays || 1, rating);
          const ease = Math.max(
            1.3,
            (prev?.easeFactor ?? 2.5) +
              (rating === "easy" ? 0.15 : rating === "hard" ? -0.15 : rating === "again" ? -0.3 : 0)
          );
          return {
            flashcards: {
              ...s.flashcards,
              [cardId]: {
                cardId,
                intervalDays: days,
                easeFactor: ease,
                repetitions: rating === "again" ? 0 : (prev?.repetitions ?? 0) + 1,
                nextReviewAt: addDaysIso(now, days),
                lastRatedAt: now,
                lastRating: rating,
              },
            },
            activeDates: recordActiveDate(s.activeDates),
          };
        }),

      exportJson: () => {
        const s = get();
        return JSON.stringify(
          {
            schemaVersion: s.schemaVersion,
            exportedAt: new Date().toISOString(),
            problems: s.problems,
            flashcards: s.flashcards,
            activity: s.activity,
            activeDates: s.activeDates,
            lastStudiedProblemId: s.lastStudiedProblemId,
          },
          null,
          2
        );
      },

      importJson: (jsonStr) => {
        try {
          const parsed = JSON.parse(jsonStr);
          if (!parsed || typeof parsed !== "object" || !parsed.problems) {
            return { ok: false, error: "Invalid progress backup JSON." };
          }
          set({
            problems: parsed.problems || {},
            flashcards: parsed.flashcards || {},
            activity: Array.isArray(parsed.activity) ? parsed.activity : [],
            activeDates: Array.isArray(parsed.activeDates) ? parsed.activeDates : [],
            lastStudiedProblemId: parsed.lastStudiedProblemId,
          });
          return { ok: true };
        } catch (err) {
          return {
            ok: false,
            error: err instanceof Error ? err.message : "Failed to parse JSON.",
          };
        }
      },

      resetAll: () =>
        set({
          problems: {},
          flashcards: {},
          activity: [],
          activeDates: [],
          lastStudiedProblemId: undefined,
        }),
    }),
    {
      name: "dsa-mastery-progress-v1",
      version: 1,
    }
  )
);
