import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { getSessionFromRequest } from "@/lib/auth";
import {
  createDefaultProfile,
  getUserProfile,
  saveUserProfile,
  type SubmissionRecord,
  type UserProfileRecord,
  type UserProgressSnapshot,
} from "@/lib/userStore";

export const runtime = "nodejs";

const SyncProgressSchema = z.object({
  name: z.string().trim().min(2).max(60).optional(),
  targetTrack: z.string().trim().min(2).max(60).optional(),
  dailyGoal: z.number().int().min(1).max(20).optional(),
  progress: z
    .object({
      schemaVersion: z.number().optional(),
      problems: z.record(z.string(), z.unknown()).optional(),
      flashcards: z.record(z.string(), z.unknown()).optional(),
      activity: z.array(z.unknown()).optional(),
      activeDates: z.array(z.string()).optional(),
      lastStudiedProblemId: z.number().optional(),
    })
    .optional(),
  submission: z
    .object({
      problemId: z.number().int().min(1).max(1000),
      mode: z.enum(["playground", "interview", "codeblock"]),
      passed: z.boolean(),
      runtimeMs: z.number().nullable().optional(),
    })
    .optional(),
});

export async function GET(req: NextRequest) {
  const session = getSessionFromRequest(req);
  if (!session) {
    return NextResponse.json(
      { error: "Authentication required" },
      { status: 401 }
    );
  }

  const existing =
    (await getUserProfile(session.userId)) ||
    createDefaultProfile({
      userId: session.userId,
      name: session.name,
      phone: session.phone,
      maskedPhone: session.maskedPhone,
    });

  return NextResponse.json({ profile: existing });
}

export async function PUT(req: NextRequest) {
  const session = getSessionFromRequest(req);
  if (!session) {
    return NextResponse.json(
      { error: "Please sign in with Name, Phone & OTP to save your data." },
      { status: 401 }
    );
  }

  let parsed: z.infer<typeof SyncProgressSchema>;
  try {
    const raw = await req.json();
    const res = SyncProgressSchema.safeParse(raw);
    if (!res.success) {
      return NextResponse.json(
        { error: "Invalid progress payload." },
        { status: 400 }
      );
    }
    parsed = res.data;
  } catch {
    return NextResponse.json({ error: "Invalid JSON body." }, { status: 400 });
  }

  const existing: UserProfileRecord =
    (await getUserProfile(session.userId)) ||
    createDefaultProfile({
      userId: session.userId,
      name: session.name,
      phone: session.phone,
      maskedPhone: session.maskedPhone,
    });

  const nextSubmissions: SubmissionRecord[] = [...existing.submissions];
  if (parsed.submission) {
    nextSubmissions.unshift({
      id: `${Date.now()}-${Math.random().toString(36).slice(2, 7)}`,
      problemId: parsed.submission.problemId,
      mode: parsed.submission.mode,
      passed: parsed.submission.passed,
      runtimeMs: parsed.submission.runtimeMs ?? null,
      timestamp: new Date().toISOString(),
    });
  }

  const nextProfile: UserProfileRecord = {
    ...existing,
    name: parsed.name || existing.name,
    targetTrack: parsed.targetTrack || existing.targetTrack,
    dailyGoal: parsed.dailyGoal ?? existing.dailyGoal,
    progress: parsed.progress
      ? {
          schemaVersion: parsed.progress.schemaVersion ?? existing.progress.schemaVersion,
          problems:
            (parsed.progress.problems as UserProgressSnapshot["problems"]) ??
            existing.progress.problems,
          flashcards:
            (parsed.progress.flashcards as UserProgressSnapshot["flashcards"]) ??
            existing.progress.flashcards,
          activity: (
            (parsed.progress.activity as UserProgressSnapshot["activity"]) ??
            existing.progress.activity
          ).slice(0, 60),
          activeDates: (parsed.progress.activeDates ?? existing.progress.activeDates).slice(-365),
          lastStudiedProblemId:
            parsed.progress.lastStudiedProblemId ?? existing.progress.lastStudiedProblemId,
        }
      : existing.progress,
    submissions: nextSubmissions.slice(0, 100),
  };

  const saved = await saveUserProfile(nextProfile);
  return NextResponse.json({ ok: true, profile: saved });
}
