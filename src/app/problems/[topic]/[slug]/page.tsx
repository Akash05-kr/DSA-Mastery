import { notFound } from "next/navigation";
import { getInventory, getProblemBySlug } from "@/lib/content";
import { ProblemView } from "@/components/problem/ProblemView";

export async function generateStaticParams() {
  return getInventory().map((e) => ({
    topic: e.topicSlug,
    slug: e.slug,
  }));
}

export default async function ProblemDetailPage({
  params,
}: {
  params: Promise<{ topic: string; slug: string }>;
}) {
  const { topic, slug } = await params;
  const problem = getProblemBySlug(topic, slug);
  if (!problem) {
    notFound();
  }

  const inv = getInventory();
  const idx = inv.findIndex((e) => e.id === problem.id);
  const prevEntry = idx > 0 ? inv[idx - 1] : undefined;
  const nextEntry = idx >= 0 && idx + 1 < inv.length ? inv[idx + 1] : undefined;
  const relatedEntries = (problem.relatedProblems || [])
    .map((id) => inv.find((e) => e.id === id))
    .filter((x): x is NonNullable<typeof x> => Boolean(x));

  return (
    <ProblemView
      problem={problem}
      prevEntry={prevEntry}
      nextEntry={nextEntry}
      relatedEntries={relatedEntries}
    />
  );
}
