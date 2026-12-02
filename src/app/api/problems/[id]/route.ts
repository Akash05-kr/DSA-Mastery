import { NextResponse } from "next/server";
import { getProblemById } from "@/lib/content";

export async function GET(
  _req: Request,
  context: { params: Promise<{ id: string }> }
) {
  const { id } = await context.params;
  const numId = Number(id);
  if (!Number.isInteger(numId) || numId < 1) {
    return NextResponse.json({ error: "Invalid problem ID" }, { status: 400 });
  }
  const doc = getProblemById(numId);
  if (!doc) {
    return NextResponse.json({ error: "Problem not found" }, { status: 404 });
  }
  return NextResponse.json(doc);
}
