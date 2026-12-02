import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import type {
  ActivityEvent,
  FlashcardProgress,
  ProblemProgress,
} from "@/types/dsa";

export interface SubmissionRecord {
  id: string;
  problemId: number;
  mode: "playground" | "interview" | "codeblock";
  passed: boolean;
  runtimeMs?: number | null;
  timestamp: string;
}

export interface UserProgressSnapshot {
  schemaVersion: number;
  problems: Record<number, ProblemProgress>;
  flashcards: Record<string, FlashcardProgress>;
  activity: ActivityEvent[];
  activeDates: string[];
  lastStudiedProblemId?: number;
}

export interface UserProfileRecord {
  userId: string;
  name: string;
  phone: string;
  maskedPhone: string;
  targetTrack: string;
  dailyGoal: number;
  createdAt: string;
  updatedAt: string;
  progress: UserProgressSnapshot;
  submissions: SubmissionRecord[];
}

export type StorageBackendKind = "upstash-redis" | "supabase" | "local-fs";

export function detectStorageBackend(): StorageBackendKind {
  if (
    process.env.UPSTASH_REDIS_REST_URL?.trim() &&
    process.env.UPSTASH_REDIS_REST_TOKEN?.trim()
  ) {
    return "upstash-redis";
  }
  if (
    process.env.SUPABASE_URL?.trim() &&
    process.env.SUPABASE_SERVICE_ROLE_KEY?.trim()
  ) {
    return "supabase";
  }
  return "local-fs";
}

function emptyProgress(): UserProgressSnapshot {
  return {
    schemaVersion: 1,
    problems: {},
    flashcards: {},
    activity: [],
    activeDates: [],
  };
}

export function createDefaultProfile(params: {
  userId: string;
  name: string;
  phone: string;
  maskedPhone: string;
}): UserProfileRecord {
  const now = new Date().toISOString();
  return {
    userId: params.userId,
    name: params.name,
    phone: params.phone,
    maskedPhone: params.maskedPhone,
    targetTrack: "Product / MAANG Prep",
    dailyGoal: 3,
    createdAt: now,
    updatedAt: now,
    progress: emptyProgress(),
    submissions: [],
  };
}

async function getLocalDataDir(): Promise<string> {
  const custom = process.env.USER_DATA_DIR?.trim();
  const candidates = custom
    ? [custom]
    : [
        path.join(process.cwd(), ".data", "users"),
        path.join(os.tmpdir(), "dsa-mastery-users"),
      ];

  for (const dir of candidates) {
    try {
      await fs.mkdir(dir, { recursive: true });
      return dir;
    } catch {
      // Read-only filesystem fallback (e.g., serverless without external DB)
    }
  }
  return path.join(os.tmpdir(), "dsa-mastery-users");
}

async function readUpstash(userId: string): Promise<UserProfileRecord | null> {
  const url = process.env.UPSTASH_REDIS_REST_URL!.trim().replace(/\/+$/, "");
  const token = process.env.UPSTASH_REDIS_REST_TOKEN!.trim();
  const res = await fetch(`${url}/get/${encodeURIComponent(`dsa:user:${userId}`)}`, {
    headers: { Authorization: `Bearer ${token}` },
    cache: "no-store",
  });
  if (!res.ok) return null;
  const json = (await res.json()) as { result?: string | null };
  if (!json.result) return null;
  return JSON.parse(json.result) as UserProfileRecord;
}

async function writeUpstash(profile: UserProfileRecord): Promise<void> {
  const url = process.env.UPSTASH_REDIS_REST_URL!.trim().replace(/\/+$/, "");
  const token = process.env.UPSTASH_REDIS_REST_TOKEN!.trim();
  const res = await fetch(`${url}/set/${encodeURIComponent(`dsa:user:${profile.userId}`)}`, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${token}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(profile),
  });
  if (!res.ok) {
    throw new Error(`Upstash write failed with status ${res.status}`);
  }
}

async function readSupabase(userId: string): Promise<UserProfileRecord | null> {
  const url = process.env.SUPABASE_URL!.trim().replace(/\/+$/, "");
  const key = process.env.SUPABASE_SERVICE_ROLE_KEY!.trim();
  const table = process.env.SUPABASE_USER_TABLE?.trim() || "dsa_users";
  const res = await fetch(
    `${url}/rest/v1/${table}?user_id=eq.${encodeURIComponent(userId)}&select=data&limit=1`,
    {
      headers: {
        apikey: key,
        Authorization: `Bearer ${key}`,
      },
      cache: "no-store",
    }
  );
  if (!res.ok) return null;
  const rows = (await res.json()) as Array<{ data?: UserProfileRecord }>;
  return rows[0]?.data || null;
}

async function writeSupabase(profile: UserProfileRecord): Promise<void> {
  const url = process.env.SUPABASE_URL!.trim().replace(/\/+$/, "");
  const key = process.env.SUPABASE_SERVICE_ROLE_KEY!.trim();
  const table = process.env.SUPABASE_USER_TABLE?.trim() || "dsa_users";
  const res = await fetch(`${url}/rest/v1/${table}`, {
    method: "POST",
    headers: {
      apikey: key,
      Authorization: `Bearer ${key}`,
      "Content-Type": "application/json",
      Prefer: "resolution=merge-duplicates",
    },
    body: JSON.stringify({
      user_id: profile.userId,
      data: profile,
      updated_at: profile.updatedAt,
    }),
  });
  if (!res.ok) {
    throw new Error(`Supabase write failed with status ${res.status}`);
  }
}

export async function getUserProfile(
  userId: string
): Promise<UserProfileRecord | null> {
  const backend = detectStorageBackend();
  if (backend === "upstash-redis") return readUpstash(userId);
  if (backend === "supabase") return readSupabase(userId);

  const dir = await getLocalDataDir();
  const filePath = path.join(dir, `${userId}.json`);
  try {
    const raw = await fs.readFile(filePath, "utf8");
    return JSON.parse(raw) as UserProfileRecord;
  } catch {
    return null;
  }
}

export async function saveUserProfile(
  profile: UserProfileRecord
): Promise<UserProfileRecord> {
  const updated: UserProfileRecord = {
    ...profile,
    updatedAt: new Date().toISOString(),
  };

  const backend = detectStorageBackend();
  if (backend === "upstash-redis") {
    await writeUpstash(updated);
    return updated;
  }
  if (backend === "supabase") {
    await writeSupabase(updated);
    return updated;
  }

  const dir = await getLocalDataDir();
  const filePath = path.join(dir, `${updated.userId}.json`);
  await fs.writeFile(filePath, JSON.stringify(updated, null, 2), "utf8");
  return updated;
}

export async function upsertUserOnLogin(params: {
  userId: string;
  name: string;
  phone: string;
  maskedPhone: string;
}): Promise<UserProfileRecord> {
  const existing = await getUserProfile(params.userId);
  if (existing) {
    const next: UserProfileRecord = {
      ...existing,
      name: params.name.trim() || existing.name,
      maskedPhone: params.maskedPhone,
    };
    return saveUserProfile(next);
  }
  return saveUserProfile(createDefaultProfile(params));
}
