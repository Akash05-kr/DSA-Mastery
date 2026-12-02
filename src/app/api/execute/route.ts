import { NextRequest, NextResponse } from "next/server";
import { execFile, spawn } from "node:child_process";
import fs from "node:fs/promises";
import os from "node:os";
import path from "node:path";
import { promisify } from "node:util";

const execFileAsync = promisify(execFile);

const TIMEOUT_MS = Math.min(
  Number(process.env.CPP_TIMEOUT_MS || 3000),
  5000
);
const MAX_OUTPUT_BYTES = Math.min(
  Number(process.env.CPP_MAX_OUTPUT_BYTES || 65536),
  131072
);
const MAX_CODE_BYTES = 64 * 1024;
const RATE_WINDOW_MS = 60_000;
const RATE_LIMIT = 20;

const rateMap = new Map<string, number[]>();

function checkRateLimit(ip: string): boolean {
  const now = Date.now();
  const prev = (rateMap.get(ip) || []).filter((t) => now - t < RATE_WINDOW_MS);
  if (prev.length >= RATE_LIMIT) {
    rateMap.set(ip, prev);
    return false;
  }
  prev.push(now);
  rateMap.set(ip, prev);
  return true;
}

async function resolveCompiler(): Promise<string | null> {
  if (process.env.CPP_EXECUTION_ENABLED === "false") return null;
  const candidate = process.env.CPP_COMPILER_PATH || "g++";
  try {
    await execFileAsync(candidate, ["--version"], { timeout: 2000 });
    return candidate;
  } catch {
    return null;
  }
}

export async function GET() {
  const localCompiler = await resolveCompiler();
  const judge0Url = process.env.JUDGE0_API_URL || null;
  return NextResponse.json({
    available: Boolean(localCompiler || judge0Url),
    mode: localCompiler ? "local-g++" : judge0Url ? "judge0" : "disabled",
    standard: "C++17",
    timeoutMs: TIMEOUT_MS,
    maxOutputBytes: MAX_OUTPUT_BYTES,
    message: localCompiler
      ? "Local sandboxed g++ C++17 runner is active."
      : judge0Url
        ? "Judge0 remote execution is configured."
        : "No C++ compiler is configured in this environment. Set CPP_COMPILER_PATH or JUDGE0_API_URL to enable live execution.",
  });
}

function runBinaryIsolated(
  exePath: string,
  stdin: string,
  cwd: string
): Promise<{
  stdout: string;
  stderr: string;
  exitCode: number | null;
  timedOut: boolean;
  elapsedMs: number;
}> {
  return new Promise((resolve) => {
    const start = performance.now();
    const child = spawn(exePath, [], {
      cwd,
      env: {
        PATH: process.env.PATH || "",
        NODE_ENV: process.env.NODE_ENV || "production",
      } as NodeJS.ProcessEnv,
      stdio: ["pipe", "pipe", "pipe"],
      windowsHide: true,
    });

    let stdout = "";
    let stderr = "";
    let totalBytes = 0;
    let timedOut = false;
    let truncated = false;

    const timer = setTimeout(() => {
      timedOut = true;
      child.kill("SIGKILL");
    }, TIMEOUT_MS);

    child.stdout.on("data", (chunk: Buffer) => {
      if (totalBytes < MAX_OUTPUT_BYTES) {
        const slice = chunk.subarray(0, MAX_OUTPUT_BYTES - totalBytes);
        stdout += slice.toString("utf8");
        totalBytes += slice.length;
      } else {
        truncated = true;
      }
    });

    child.stderr.on("data", (chunk: Buffer) => {
      if (totalBytes < MAX_OUTPUT_BYTES) {
        const slice = chunk.subarray(0, MAX_OUTPUT_BYTES - totalBytes);
        stderr += slice.toString("utf8");
        totalBytes += slice.length;
      } else {
        truncated = true;
      }
    });

    child.on("close", (code) => {
      clearTimeout(timer);
      const elapsedMs = Math.round(performance.now() - start);
      if (truncated) {
        stderr += `\n[Output truncated at ${MAX_OUTPUT_BYTES} bytes]`;
      }
      resolve({
        stdout,
        stderr,
        exitCode: code,
        timedOut,
        elapsedMs,
      });
    });

    child.on("error", (err) => {
      clearTimeout(timer);
      resolve({
        stdout,
        stderr: err.message,
        exitCode: -1,
        timedOut: false,
        elapsedMs: Math.round(performance.now() - start),
      });
    });

    if (stdin) {
      child.stdin.write(stdin);
    }
    child.stdin.end();
  });
}

export async function POST(req: NextRequest) {
  const ip =
    req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() || "local";
  if (!checkRateLimit(ip)) {
    return NextResponse.json(
      { error: "Rate limit exceeded. Please wait a minute before running again." },
      { status: 429 }
    );
  }

  let body: { code?: string; stdin?: string };
  try {
    body = (await req.json()) as { code?: string; stdin?: string };
  } catch {
    return NextResponse.json({ error: "Invalid JSON payload." }, { status: 400 });
  }

  const code = body.code || "";
  const stdin = body.stdin || "";

  if (!code.trim()) {
    return NextResponse.json(
      { error: "Source code cannot be empty." },
      { status: 400 }
    );
  }
  if (Buffer.byteLength(code, "utf8") > MAX_CODE_BYTES) {
    return NextResponse.json(
      { error: "Source code exceeds 64 KB limit." },
      { status: 400 }
    );
  }

  const compiler = await resolveCompiler();
  if (!compiler) {
    const judge0Url = process.env.JUDGE0_API_URL;
    if (judge0Url) {
      try {
        const headers: Record<string, string> = {
          "Content-Type": "application/json",
        };
        if (process.env.JUDGE0_API_KEY) {
          headers["X-RapidAPI-Key"] = process.env.JUDGE0_API_KEY;
        }
        if (process.env.JUDGE0_API_HOST) {
          headers["X-RapidAPI-Host"] = process.env.JUDGE0_API_HOST;
        }
        const res = await fetch(
          `${judge0Url.replace(/\/$/, "")}/submissions?base64_encoded=false&wait=true`,
          {
            method: "POST",
            headers,
            body: JSON.stringify({
              language_id: 54, // C++ (GCC 9.2.0)
              source_code: code,
              stdin,
              cpu_time_limit: TIMEOUT_MS / 1000,
            }),
          }
        );
        const data = await res.json();
        return NextResponse.json({
          mode: "judge0",
          compileError: data.compile_output || null,
          stdout: data.stdout || "",
          stderr: data.stderr || "",
          exitCode: data.status?.id === 3 ? 0 : 1,
          timedOut: data.status?.id === 5,
          elapsedMs: data.time ? Math.round(Number(data.time) * 1000) : null,
        });
      } catch (err) {
        return NextResponse.json(
          {
            error: `Judge0 request failed: ${err instanceof Error ? err.message : "Unknown error"}`,
          },
          { status: 502 }
        );
      }
    }

    return NextResponse.json(
      {
        error:
          "C++ execution is not available in this deployment (no local g++ and no JUDGE0_API_URL configured).",
      },
      { status: 503 }
    );
  }

  const tmpDir = await fs.mkdtemp(path.join(os.tmpdir(), "dsa-mastery-"));
  const srcFile = path.join(tmpDir, "main.cpp");
  const exeName = process.platform === "win32" ? "main.exe" : "main.out";
  const exeFile = path.join(tmpDir, exeName);

  try {
    await fs.writeFile(srcFile, code, "utf8");

    try {
      await execFileAsync(
        compiler,
        ["-std=c++17", "-O1", "-Wall", "-Wextra", srcFile, "-o", exeFile],
        { cwd: tmpDir, timeout: 10_000, maxBuffer: MAX_OUTPUT_BYTES }
      );
    } catch (err: unknown) {
      const e = err as { stderr?: string; message?: string };
      return NextResponse.json({
        mode: "local-g++",
        compileError: e.stderr || e.message || "Compilation failed.",
        stdout: "",
        stderr: "",
        exitCode: 1,
        timedOut: false,
        elapsedMs: null,
      });
    }

    const result = await runBinaryIsolated(exeFile, stdin, tmpDir);
    return NextResponse.json({
      mode: "local-g++",
      compileError: null,
      ...result,
    });
  } finally {
    await fs.rm(tmpDir, { recursive: true, force: true }).catch(() => {});
  }
}
