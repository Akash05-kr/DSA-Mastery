import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(__dirname, "..");
const contentDir = path.join(root, "src", "content");
const problemsDir = path.join(contentDir, "problems");

const invPath = path.join(contentDir, "inventory.json");
const topicsPath = path.join(contentDir, "topics.json");

const inv = JSON.parse(fs.readFileSync(invPath, "utf8"));
const topics = JSON.parse(fs.readFileSync(topicsPath, "utf8"));

const ids = new Set();
const slugKeys = new Set();
const errors = [];

if (inv.length !== 432) {
  errors.push(`Expected 432 inventory entries, found ${inv.length}`);
}

for (const entry of inv) {
  if (ids.has(entry.id)) errors.push(`Duplicate inventory id: ${entry.id}`);
  ids.add(entry.id);

  const sk = `${entry.topicSlug}/${entry.slug}`;
  if (slugKeys.has(sk)) errors.push(`Duplicate slug key: ${sk}`);
  slugKeys.add(sk);

  const pFile = path.join(problemsDir, `p${String(entry.id).padStart(3, "0")}.json`);
  if (!fs.existsSync(pFile)) {
    errors.push(`Missing problem file: ${pFile}`);
    continue;
  }

  const doc = JSON.parse(fs.readFileSync(pFile, "utf8"));
  if (doc.id !== entry.id) errors.push(`ID mismatch in ${pFile}`);
  if (doc.slug !== entry.slug) errors.push(`Slug mismatch in ${pFile}`);
  if (doc.sourcePageStart > doc.sourcePageEnd) {
    errors.push(`Invalid page range in #${doc.id}: ${doc.sourcePageStart}-${doc.sourcePageEnd}`);
  }

  if (doc.contentStatus !== "pending") {
    if (!doc.problemStatement) errors.push(`#${doc.id}: missing problemStatement`);
    if (!doc.quickRevision?.importantCode) errors.push(`#${doc.id}: missing quickRevision.importantCode`);
    if (doc.kind === "problem" && (!doc.approaches || doc.approaches.length === 0)) {
      errors.push(`#${doc.id}: problem has no approaches`);
    }
    for (const ap of doc.approaches || []) {
      if (!ap.cppCode || !ap.executableCppCode) errors.push(`#${doc.id} ${ap.id}: missing C++ code`);
      if (!ap.timeComplexity || !ap.spaceComplexity) errors.push(`#${doc.id} ${ap.id}: missing complexity`);
      if (!ap.dryRuns || ap.dryRuns.length === 0) errors.push(`#${doc.id} ${ap.id}: missing dryRuns`);
    }
  }
}

const topicTotal = topics.reduce((acc, t) => acc + t.totalEntries, 0);
if (topicTotal !== inv.length) {
  errors.push(`Topic entry sum ${topicTotal} != inventory length ${inv.length}`);
}

if (errors.length > 0) {
  console.error("Validation FAILED:");
  for (const e of errors.slice(0, 30)) console.error(" -", e);
  process.exit(1);
}

const migrated = inv.filter((e) => e.contentStatus === "migrated").length;
const created = inv.filter((e) => ["created", "reviewed", "verified"].includes(e.contentStatus)).length;
const pending = inv.filter((e) => e.contentStatus === "pending").length;
console.log(`Validation PASSED: ${inv.length} inventory entries, ${topics.length} topics, ${migrated} migrated, ${created} newly created, ${pending} pending.`);
