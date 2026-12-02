import { NextResponse } from "next/server";
import { execFile } from "node:child_process";
import { promisify } from "node:util";
import { detectStorageBackend } from "@/lib/userStore";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const execFileAsync = promisify(execFile);

export async function GET() {
  let compilerReady = false;
  if (process.env.CPP_EXECUTION_ENABLED !== "false") {
    try {
      await execFileAsync(process.env.CPP_COMPILER_PATH || "g++", ["--version"], {
        timeout: 1500,
      });
      compilerReady = true;
    } catch {
      compilerReady = false;
    }
  }

  return NextResponse.json({
    ok: true,
    service: "dsa-mastery",
    compilerReady,
    storageBackend: detectStorageBackend(),
    aiConfigured: Boolean(
      process.env.LLM_API_KEY?.trim() || process.env.OPENAI_API_KEY?.trim()
    ),
    timestamp: new Date().toISOString(),
  });
}
