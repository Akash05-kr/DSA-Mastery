import { NextRequest, NextResponse } from "next/server";
import { z } from "zod";
import { getProblemById } from "@/lib/content";

export const runtime = "nodejs";

const RequestSchema = z.object({
  problemId: z.number().int().min(1).max(1000),
  mode: z.enum(["hint", "doubt", "complexity", "review"]).default("doubt"),
  message: z.string().trim().min(1).max(2500),
  code: z.string().max(20000).optional(),
  history: z
    .array(
      z.object({
        role: z.enum(["user", "assistant"]),
        content: z.string().max(4000),
      })
    )
    .max(10)
    .optional(),
});

function getLlmConfig() {
  const apiKey =
    process.env.LLM_API_KEY?.trim() ||
    process.env.OPENAI_API_KEY?.trim() ||
    "";
  const baseUrl = (
    process.env.LLM_BASE_URL?.trim() ||
    process.env.OPENAI_BASE_URL?.trim() ||
    "https://freemodel.in/v1"
  ).replace(/\/+$/, "");
  const model = process.env.LLM_MODEL?.trim() || "deepseek-v4.1-flash";
  return { apiKey, baseUrl, model };
}

export async function GET() {
  const { apiKey, baseUrl, model } = getLlmConfig();
  return NextResponse.json({
    configured: Boolean(apiKey),
    model,
    providerHost: (() => {
      try {
        return new URL(baseUrl).host;
      } catch {
        return "custom";
      }
    })(),
  });
}

export async function POST(req: NextRequest) {
  const { apiKey, baseUrl, model } = getLlmConfig();
  if (!apiKey) {
    return NextResponse.json(
      {
        configured: false,
        error:
          "AI assistant is optional and not configured yet. Add LLM_API_KEY (and optional LLM_BASE_URL / LLM_MODEL) in .env.local to enable live responses.",
      },
      { status: 503 }
    );
  }

  let parsedBody: z.infer<typeof RequestSchema>;
  try {
    const raw = await req.json();
    const res = RequestSchema.safeParse(raw);
    if (!res.success) {
      return NextResponse.json(
        { error: "Invalid request payload", details: res.error.flatten() },
        { status: 400 }
      );
    }
    parsedBody = res.data;
  } catch {
    return NextResponse.json({ error: "Invalid JSON body" }, { status: 400 });
  }

  const problem = getProblemById(parsedBody.problemId);
  if (!problem) {
    return NextResponse.json({ error: "Problem not found" }, { status: 404 });
  }

  const optimal = problem.approaches[problem.approaches.length - 1];
  const modeInstruction: Record<z.infer<typeof RequestSchema>["mode"], string> = {
    hint: "Give a progressive, Socratic nudge WITHOUT spoiling full C++ solution code unless the learner explicitly asks for code. Focus on the key observation and invariant.",
    doubt: "Answer the learner's conceptual doubt clearly and concisely using C++17 terminology, relating directly to this problem's constraints and edge cases.",
    complexity: "Explain exact time complexity, auxiliary space complexity, bottlenecks, and trade-offs across brute -> optimal approaches.",
    review: "Review the learner's submitted C++17 snippet for correctness bugs, signed overflow, bounds issues, time/space complexity, and clean fixes.",
  };

  const contextLines = [
    `Problem #${problem.id}: ${problem.title} (${problem.topic} / ${problem.subtopic})`,
    `Patterns: ${problem.patterns.join(", ")}`,
    `Statement: ${problem.problemStatement}`,
    `Input/Output: ${problem.inputFormat} -> ${problem.outputFormat}`,
    `Constraints: ${problem.constraints.join("; ")}`,
    `Key Observation: ${problem.quickRevision.keyObservation}`,
    `Common Mistakes: ${problem.commonMistakes.join("; ")}`,
    optimal
      ? `Target Optimal Approach: ${optimal.name} (${optimal.timeComplexity} time, ${optimal.spaceComplexity} space)`
      : "",
    parsedBody.code?.trim()
      ? `\nLearner's current C++ code:\n\`\`\`cpp\n${parsedBody.code.slice(0, 6000)}\n\`\`\``
      : "",
  ]
    .filter(Boolean)
    .join("\n");

  const systemPrompt = [
    "You are an expert C++17 DSA Coach inside the DSA Mastery A2Z Interview Preparation platform.",
    modeInstruction[parsedBody.mode],
    "Keep responses crisp, well-structured with markdown bullets/code spans, and strictly grounded in C++17.",
    "\n--- CURRENT PROBLEM CONTEXT ---\n" + contextLines,
  ].join("\n\n");

  const messages = [
    { role: "system", content: systemPrompt },
    ...(parsedBody.history || []).slice(-6),
    { role: "user", content: parsedBody.message },
  ];

  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 30000);

  try {
    const upstream = await fetch(`${baseUrl}/chat/completions`, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${apiKey}`,
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        model,
        messages,
        temperature: 0.3,
        max_tokens: 900,
      }),
      signal: controller.signal,
    });

    const data = await upstream.json().catch(() => null);
    if (!upstream.ok) {
      const msg =
        data?.error?.message ||
        data?.message ||
        `Upstream provider returned HTTP ${upstream.status}`;
      return NextResponse.json({ error: msg }, { status: 502 });
    }

    const reply: string =
      data?.choices?.[0]?.message?.content?.trim() ||
      "No response returned by the model.";

    return NextResponse.json({ reply, model: data?.model || model });
  } catch (err) {
    const msg =
      err instanceof Error && err.name === "AbortError"
        ? "AI request timed out after 30s."
        : err instanceof Error
          ? err.message
          : "Failed to reach AI provider";
    return NextResponse.json({ error: msg }, { status: 502 });
  } finally {
    clearTimeout(timeout);
  }
}
