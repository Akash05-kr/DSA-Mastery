export type ProblemKind = "problem" | "theory";

export type DifficultyLevel = "Easy" | "Medium" | "Hard" | "Theory" | "Unverified";

export type ContentStatus =
  | "migrated"
  | "created"
  | "reviewed"
  | "verified"
  | "pending";

export type VerificationStatus =
  | "pending"
  | "compiled"
  | "tested"
  | "unverified";

export type ApproachClassification = "brute" | "better" | "optimal" | "neutral";

export type ApproachSourceType = "source" | "supplementary";

export type VisualizationType =
  | "array"
  | "sorting"
  | "binary-search"
  | "linked-list"
  | "recursion"
  | "stack-queue"
  | "tree"
  | "graph"
  | "dp"
  | "heap"
  | "trie"
  | "bit"
  | "table";

export interface DryRunStep {
  stepNumber: number;
  iteration: string;
  currentLine?: number;
  variables: Record<string, string>;
  dataStructureState?: string;
  highlightedElements?: (string | number)[];
  action: string;
  explanation: string;
  currentResult: string;
}

export interface DryRunTrace {
  id: string;
  title: string;
  headers: string[];
  rows: string[][];
  steps: DryRunStep[];
}

export interface ComplexityCase {
  caseLabel: string;
  complexity: string;
}

export interface TestCase {
  id: string;
  name: string;
  input: string;
  expectedOutput: string;
  category?: "normal" | "edge" | "stress" | "random";
}

export interface Approach {
  id: string;
  name: string;
  classification: ApproachClassification;
  sourceType: ApproachSourceType;
  intuition: string;
  correctnessExplanation?: string;
  algorithmSteps: string[];
  pseudocode?: string;
  cppCode: string;
  executableCppCode: string;
  expectedOutput: string;
  codeExplanation: string[];
  stlUsed: string[];
  timeComplexity: string;
  spaceComplexity: string;
  complexityCases: ComplexityCase[];
  complexityExplanation: string;
  advantages: string[];
  limitations: string[];
  note?: string;
  dryRuns: DryRunTrace[];
  visualizationType: VisualizationType;
  testCases: TestCase[];
  verificationStatus: VerificationStatus;
}

export interface ProblemExample {
  input: string;
  output: string;
  explanation?: string;
}

export interface ComparisonRow {
  approach: string;
  technique: string;
  time: string;
  space: string;
  advantage: string;
  limitation: string;
}

export interface QuickRevisionData {
  pattern: string;
  oneLineStatement: string;
  keyObservation: string;
  bestApproach: string;
  shortAlgorithm: string;
  importantCode: string;
  timeComplexity: string;
  spaceComplexity: string;
  edgeCases: string[];
  commonMistake: string;
  oneLineTakeaway: string;
}

export interface ProblemDocument {
  id: number;
  sourceNo: string;
  slug: string;
  title: string;
  originalTitle: string;
  topic: string;
  topicSlug: string;
  subtopic: string;
  kind: ProblemKind;
  difficulty: DifficultyLevel;
  patterns: string[];
  sourcePageStart: number;
  sourcePageEnd: number;
  sourceAttribution: string;
  contentStatus: ContentStatus;
  verificationStatus: VerificationStatus;
  problemStatement: string;
  whatToCalculate: string;
  inputFormat: string;
  outputFormat: string;
  constraints: string[];
  observations: string[];
  examples: ProblemExample[];
  intuition: string[];
  approaches: Approach[];
  comparison: ComparisonRow[];
  keyTakeaway: string;
  patternClues: string;
  edgeCases: string[];
  commonMistakes: string[];
  interviewTips: string[];
  interviewFollowUps: string[];
  stlFunctions: string[];
  quickRevision: QuickRevisionData;
  relatedProblems: number[];
  externalLinks: { label: string; url: string }[];
  corrections: string[];
  notes?: string;
  flag?: string;
}

export interface InventoryEntry {
  id: number;
  slug: string;
  title: string;
  originalTitle: string;
  topic: string;
  topicSlug: string;
  subtopic: string;
  kind: ProblemKind;
  difficulty: DifficultyLevel;
  patterns: string[];
  sourcePageStart: number;
  sourcePageEnd: number;
  sourceNo: string;
  approachesCount: number;
  hasSourceCode: boolean;
  hasSourceDryRun: boolean;
  contentStatus: ContentStatus;
  verificationStatus: VerificationStatus;
  visualizationType: VisualizationType;
  oneLineTakeaway: string;
  keywords: string[];
  flag?: string;
}

export interface TopicPatternGuideRow {
  clue: string;
  technique: string;
  seenIn: string;
}

export interface TopicMeta {
  id: string;
  slug: string;
  name: string;
  order: number;
  sourcePages: string;
  description: string;
  totalEntries: number;
  problemCount: number;
  theoryCount: number;
  subtopics: string[];
  patternGuide: TopicPatternGuideRow[];
  templates: { title: string; code: string }[];
  edgeCaseChecklist: string[];
}

export interface PatternItem {
  id: string;
  slug: string;
  name: string;
  category: string;
  explanation: string;
  whenToUse: string[];
  howToRecognize: string[];
  keywords: string[];
  commonConstraints: string;
  cppTemplate: string;
  workedExample: {
    title: string;
    problemId?: number;
    walkthrough: string;
  };
  visualizationType: VisualizationType;
  relatedProblemIds: number[];
  commonMistakes: string[];
  whenNotToUse: string[];
}

export interface Flashcard {
  id: string;
  topicSlug: string;
  problemId?: number;
  category:
    | "intuition"
    | "complexity"
    | "observation"
    | "stl"
    | "mistake"
    | "edge-case"
    | "pattern"
    | "template";
  front: string;
  back: string;
  codeSnippet?: string;
}

export type LearningStatus =
  | "not-started"
  | "learning"
  | "solved"
  | "needs-revision"
  | "mastered";

export type RecallRating = "again" | "hard" | "good" | "easy";

export interface ProblemProgress {
  problemId: number;
  status: LearningStatus;
  bookmarked: boolean;
  markedForRevision: boolean;
  notes: string;
  lastAttemptedAt?: string;
  lastRevisedAt?: string;
  nextRevisionAt?: string;
  intervalDays: number;
  attempts: number;
  confidence: 1 | 2 | 3 | 4 | 5;
  approachesStudied: string[];
  personalDifficulty?: "Easy" | "Medium" | "Hard";
}

export interface FlashcardProgress {
  cardId: string;
  intervalDays: number;
  easeFactor: number;
  repetitions: number;
  nextReviewAt: string;
  lastRatedAt: string;
  lastRating: RecallRating;
}

export interface ActivityEvent {
  id: string;
  timestamp: string;
  problemId: number;
  action: string;
}
