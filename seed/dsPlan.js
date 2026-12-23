import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import StudyPlan from '../models/StudyPlan.js';

const daysPath = path.resolve(
  path.dirname(fileURLToPath(import.meta.url)),
  'dsDays.json',
);

export const PLAN_VERSION = 3;
export const PLAN_START_DATE = '2027-01-04';

export const DS_PHASES = [
  { id: 1, label: 'Mathematical foundations', sub: 'Mathematics and first ML model', skillPhaseId: 0 },
  { id: 2, label: 'Statistics and supervised ML', sub: 'Statistics, tests, and classifiers', skillPhaseId: 1 },
  { id: 3, label: 'Advanced ML and evaluation', sub: 'Ensembles, features, and project completion', skillPhaseId: 2 },
  { id: 4, label: 'Deep learning and Generative AI', sub: 'Neural networks, LLMs, and RAG', skillPhaseId: 3 },
  { id: 5, label: 'Azure and MLOps', sub: 'Cloud, training, deployment, and monitoring', skillPhaseId: 4 },
  { id: 6, label: 'Databricks, portfolio and placements', sub: 'Spark, MLflow, projects, and interviews', skillPhaseId: 5 },
];

export function buildDsPlanDocument() {
  const days = JSON.parse(fs.readFileSync(daysPath, 'utf8'));
  const weeks = [];
  let bucket = [];

  function pushWeek() {
    if (!bucket.length) return;
    const phaseId = bucket[0].phase;
    const weekTitle = bucket[0].weekTitle || bucket[0].phaseName || 'Data Science';
    weeks.push({
      w: weeks.length + 1,
      phase: phaseId,
      title: weekTitle,
      days: bucket.map((day) => ({
        topic: day.topic,
        tasks: day.tasks,
        minutes: day.minutes,
        practice: !!day.practice,
        phaseName: day.phaseName,
      })),
    });
    bucket = [];
  }

  days.forEach((day) => {
    if (bucket.length === 6) pushWeek();
    bucket.push(day);
  });
  pushWeek();

  return { version: 1, phases: DS_PHASES, weeks };
}

export async function ensureStudyPlan() {
  const doc = buildDsPlanDocument();
  const existing = await StudyPlan.findOne({ version: 1 });
  if (!existing) {
    await StudyPlan.create(doc);
    console.log(`Seeded 24-week study plan (${doc.weeks.length} weeks)`);
    return doc;
  }

  existing.phases = doc.phases;
  existing.weeks = doc.weeks;
  existing.markModified('phases');
  existing.markModified('weeks');
  await existing.save();
  console.log(`Updated study plan to the 24-week curriculum (${doc.weeks.length} weeks)`);
  return doc;
}
