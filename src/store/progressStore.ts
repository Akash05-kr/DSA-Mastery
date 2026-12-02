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
import type { SubmissionRecord, UserProfileRecord } from "@/lib/userStore";

const INTERVAL_LADDER = [1, 3, 7, 14, 30];

export interface AuthUserSummary {
  userId: string;
  name: string;
  maskedPhone: string;
  targetTrack: string;
  dailyGoal: number;
  createdAt?: string;
}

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

function mergeProblems(
  local: Record<number, ProblemProgress>,
  remote: Record<number, ProblemProgress>
): Record<number, ProblemProgress> {
  const merged: Record<number, ProblemProgress> = { ...remote };
  for (const [idStr, loc] of Object.entries(local)) {
    const id = Number(idStr);
    const rem = merged[id];
    if (!rem) {
      merged[id] = loc;
      continue;
    }
    const locTime = loc.lastAttemptedAt ? Date.parse(loc.lastAttemptedAt) : 0;
    const remTime = rem.lastAttemptedAt ? Date.parse(rem.lastAttemptedAt) : 0;
    const newer = locTime >= remTime ? loc : rem;
    merged[id] = {
      ...newer,
      bookmarked: loc.bookmarked || rem.bookmarked,
      markedForRevision: newer.markedForRevision,
      notes: loc.notes.trim().length >= rem.notes.trim().length ? loc.notes : rem.notes,
      approachesStudied: Array.from(
        new Set([...(rem.approachesStudied || []), ...(loc.approachesStudied || [])])
      ),
      attempts: Math.max(loc.attempts || 0, rem.attempts || 0),
    };
  }
  return merged;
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
  targetTrack: string;
  dailyGoal: number;

  // Auth & cloud sync
  user: AuthUserSummary | null;
  submissions: SubmissionRecord[];
  authLoading: boolean;
  syncStatus: "idle" | "syncing" | "synced" | "error";
  storageBackend: string;
  otpMode: string;
  authModalOpen: boolean;
  authPromptReason: string | null;
  pendingAuthAction: (() => void) | null;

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

  openAuthModal: (reason?: string, onAuthenticated?: () => void) => void;
  closeAuthModal: () => void;
  requireAuth: (reason: string, action: () => void) => void;
  fetchSession: () => Promise<void>;
  completeAuth: (payload: {
    user: AuthUserSummary;
    profile: UserProfileRecord | null;
  }) => Promise<void>;
  syncToServer: (submission?: {
    problemId: number;
    mode: "playground" | "interview" | "codeblock";
    passed: boolean;
    runtimeMs?: number | null;
  }) => Promise<void>;
  updatePreferences: (prefs: {
    name?: string;
    targetTrack?: string;
    dailyGoal?: number;
  }) => Promise<void>;
  signOut: () => Promise<void>;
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

let syncTimer: ReturnType<typeof setTimeout> | null = null;

function scheduleSync(fn: () => Promise<void>) {
  if (typeof window === "undefined") return;
  if (syncTimer) clearTimeout(syncTimer);
  syncTimer = setTimeout(() => {
    fn().catch(() => {});
  }, 400);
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
      targetTrack: "Product / MAANG Prep",
      dailyGoal: 3,

      user: null,
      submissions: [],
      authLoading: true,
      syncStatus: "idle",
      storageBackend: "local-fs",
      otpMode: "demo",
      authModalOpen: false,
      authPromptReason: null,
      pendingAuthAction: null,

      setTheme: (theme) => set({ theme }),
      toggleTheme: () =>
        set((s) => ({ theme: s.theme === "dark" ? "light" : "dark" })),
      setDistractionFree: (distractionFree) => set({ distractionFree }),

      getProblemProgress: (id) => get().problems[id] ?? DEFAULT_PROBLEM(id),

      setProblemStatus: (id, status) => {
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
        });
        if (get().user) scheduleSync(() => get().syncToServer());
      },

      toggleBookmark: (id) => {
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
        });
        if (get().user) scheduleSync(() => get().syncToServer());
      },

      toggleRevisionFlag: (id) => {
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
        });
        if (get().user) scheduleSync(() => get().syncToServer());
      },

      setProblemNotes: (id, notes) => {
        set((s) => {
          const prev = s.problems[id] ?? DEFAULT_PROBLEM(id);
          return {
            problems: { ...s.problems, [id]: { ...prev, notes } },
          };
        });
        if (get().user) scheduleSync(() => get().syncToServer());
      },

      setConfidence: (id, confidence) => {
        set((s) => {
          const prev = s.problems[id] ?? DEFAULT_PROBLEM(id);
          return {
            problems: { ...s.problems, [id]: { ...prev, confidence } },
          };
        });
        if (get().user) scheduleSync(() => get().syncToServer());
      },

      setPersonalDifficulty: (id, personalDifficulty) => {
        set((s) => {
          const prev = s.problems[id] ?? DEFAULT_PROBLEM(id);
          return {
            problems: { ...s.problems, [id]: { ...prev, personalDifficulty } },
          };
        });
        if (get().user) scheduleSync(() => get().syncToServer());
      },

      markApproachStudied: (id, approachId) => {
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
        });
        if (get().user) scheduleSync(() => get().syncToServer());
      },

      recordStudyVisit: (id) => {
        set((s) => ({
          lastStudiedProblemId: id,
          activeDates: recordActiveDate(s.activeDates),
        }));
        if (get().user) scheduleSync(() => get().syncToServer());
      },

      reviewProblem: (id, rating) => {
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
        });
        if (get().user) scheduleSync(() => get().syncToServer());
      },

      reviewFlashcard: (cardId, rating) => {
        set((s) => {
          const prev = s.flashcards[cardId];
          const now = new Date().toISOString();
          const days = nextIntervalDays(prev?.intervalDays || 1, rating);
          const ease = Math.max(
            1.3,
            (prev?.easeFactor ?? 2.5) +
              (rating === "easy"
                ? 0.15
                : rating === "hard"
                  ? -0.15
                  : rating === "again"
                    ? -0.3
                    : 0)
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
        });
        if (get().user) scheduleSync(() => get().syncToServer());
      },

      exportJson: () => {
        const s = get();
        return JSON.stringify(
          {
            schemaVersion: s.schemaVersion,
            exportedAt: new Date().toISOString(),
            user: s.user,
            problems: s.problems,
            flashcards: s.flashcards,
            activity: s.activity,
            activeDates: s.activeDates,
            lastStudiedProblemId: s.lastStudiedProblemId,
            submissions: s.submissions,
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
            activeDates: Array.isArray(parsed.activeDates)
              ? parsed.activeDates
              : [],
            lastStudiedProblemId: parsed.lastStudiedProblemId,
          });
          if (get().user) scheduleSync(() => get().syncToServer());
          return { ok: true };
        } catch (err) {
          return {
            ok: false,
            error: err instanceof Error ? err.message : "Failed to parse JSON.",
          };
        }
      },

      resetAll: () => {
        set({
          problems: {},
          flashcards: {},
          activity: [],
          activeDates: [],
          lastStudiedProblemId: undefined,
          submissions: [],
        });
        if (get().user) scheduleSync(() => get().syncToServer());
      },

      openAuthModal: (reason, onAuthenticated) =>
        set({
          authModalOpen: true,
          authPromptReason:
            reason ||
            "Verify your Name & Phone via OTP to save your progress and personalize your workspace.",
          pendingAuthAction: onAuthenticated || null,
        }),

      closeAuthModal: () =>
        set({
          authModalOpen: false,
          authPromptReason: null,
          pendingAuthAction: null,
        }),

      requireAuth: (reason, action) => {
        if (get().user) {
          action();
          return;
        }
        get().openAuthModal(reason, action);
      },

      fetchSession: async () => {
        try {
          const res = await fetch("/api/auth/session", { cache: "no-store" });
          const data = await res.json();
          if (data.authenticated && data.user) {
            const profile = data.profile as UserProfileRecord | null;
            const localState = get();
            const mergedProblems = profile
              ? mergeProblems(localState.problems, profile.progress.problems || {})
              : localState.problems;
            const mergedFlashcards = profile
              ? { ...(profile.progress.flashcards || {}), ...localState.flashcards }
              : localState.flashcards;
            const mergedDates = profile
              ? Array.from(
                  new Set([
                    ...(profile.progress.activeDates || []),
                    ...localState.activeDates,
                  ])
                ).slice(-365)
              : localState.activeDates;
            const mergedActivity = profile
              ? [...localState.activity, ...(profile.progress.activity || [])]
                  .filter(
                    (item, idx, arr) =>
                      arr.findIndex((x) => x.id === item.id) === idx
                  )
                  .slice(0, 50)
              : localState.activity;

            set({
              user: data.user,
              targetTrack: data.user.targetTrack || localState.targetTrack,
              dailyGoal: data.user.dailyGoal || localState.dailyGoal,
              problems: mergedProblems,
              flashcards: mergedFlashcards,
              activeDates: mergedDates,
              activity: mergedActivity,
              submissions: profile?.submissions || [],
              lastStudiedProblemId:
                localState.lastStudiedProblemId ??
                profile?.progress.lastStudiedProblemId,
              storageBackend: data.storageBackend || "local-fs",
              otpMode: data.otpMode || "demo",
              authLoading: false,
              syncStatus: "synced",
            });
          } else {
            set({
              user: null,
              storageBackend: data.storageBackend || "local-fs",
              otpMode: data.otpMode || "demo",
              authLoading: false,
            });
          }
        } catch {
          set({ authLoading: false });
        }
      },

      completeAuth: async ({ user, profile }) => {
        const localState = get();
        const pending = localState.pendingAuthAction;

        if (profile) {
          const mergedProblems = mergeProblems(
            localState.problems,
            profile.progress.problems || {}
          );
          const mergedFlashcards = {
            ...(profile.progress.flashcards || {}),
            ...localState.flashcards,
          };
          const mergedDates = Array.from(
            new Set([
              ...(profile.progress.activeDates || []),
              ...localState.activeDates,
            ])
          ).slice(-365);
          const mergedActivity = [
            ...localState.activity,
            ...(profile.progress.activity || []),
          ]
            .filter(
              (item, idx, arr) =>
                arr.findIndex((x) => x.id === item.id) === idx
            )
            .slice(0, 50);

          set({
            user,
            targetTrack: user.targetTrack || localState.targetTrack,
            dailyGoal: user.dailyGoal || localState.dailyGoal,
            problems: mergedProblems,
            flashcards: mergedFlashcards,
            activeDates: mergedDates,
            activity: mergedActivity,
            submissions: profile.submissions || [],
            lastStudiedProblemId:
              localState.lastStudiedProblemId ??
              profile.progress.lastStudiedProblemId,
            authModalOpen: false,
            authPromptReason: null,
            pendingAuthAction: null,
            syncStatus: "syncing",
          });
        } else {
          set({
            user,
            authModalOpen: false,
            authPromptReason: null,
            pendingAuthAction: null,
          });
        }

        if (pending) {
          pending();
        }
        await get().syncToServer();
      },

      syncToServer: async (submission) => {
        const s = get();
        if (!s.user) return;
        set({ syncStatus: "syncing" });
        try {
          const res = await fetch("/api/user/progress", {
            method: "PUT",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              name: s.user.name,
              targetTrack: s.targetTrack,
              dailyGoal: s.dailyGoal,
              progress: {
                schemaVersion: s.schemaVersion,
                problems: s.problems,
                flashcards: s.flashcards,
                activity: s.activity,
                activeDates: s.activeDates,
                lastStudiedProblemId: s.lastStudiedProblemId,
              },
              ...(submission ? { submission } : {}),
            }),
          });
          if (!res.ok) {
            set({ syncStatus: "error" });
            return;
          }
          const data = await res.json();
          set({
            syncStatus: "synced",
            submissions: data.profile?.submissions || s.submissions,
          });
        } catch {
          set({ syncStatus: "error" });
        }
      },

      updatePreferences: async (prefs) => {
        set((s) => ({
          targetTrack: prefs.targetTrack ?? s.targetTrack,
          dailyGoal: prefs.dailyGoal ?? s.dailyGoal,
          user: s.user
            ? {
                ...s.user,
                name: prefs.name?.trim() || s.user.name,
                targetTrack: prefs.targetTrack ?? s.user.targetTrack,
                dailyGoal: prefs.dailyGoal ?? s.user.dailyGoal,
              }
            : null,
        }));
        if (get().user) {
          await get().syncToServer();
        }
      },

      signOut: async () => {
        try {
          await fetch("/api/auth/session", { method: "DELETE" });
        } catch {
          // ignore
        }
        set({
          user: null,
          submissions: [],
          syncStatus: "idle",
        });
      },
    }),
    {
      name: "dsa-mastery-progress-v1",
      version: 2,
      partialize: (state) => ({
        schemaVersion: state.schemaVersion,
        theme: state.theme,
        problems: state.problems,
        flashcards: state.flashcards,
        activity: state.activity,
        activeDates: state.activeDates,
        lastStudiedProblemId: state.lastStudiedProblemId,
        distractionFree: state.distractionFree,
        targetTrack: state.targetTrack,
        dailyGoal: state.dailyGoal,
        user: state.user,
        submissions: state.submissions,
      }),
    }
  )
);
