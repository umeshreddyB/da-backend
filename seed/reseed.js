import '../config/env.js';
import { connectDB } from '../config/db.js';
import { buildDsPlanDocument, ensureStudyPlan } from './dsPlan.js';
import { resetSyllabusProgress } from './resetSyllabusProgress.js';

async function reseed() {
  await connectDB();
  await ensureStudyPlan();
  await resetSyllabusProgress();
  const doc = buildDsPlanDocument();
  const dayCount = doc.weeks.reduce((n, week) => n + week.days.length, 0);
  console.log(`Study plan reseeded: ${doc.weeks.length} weeks, ${dayCount} days`);
  process.exit(0);
}

reseed().catch((err) => {
  console.error('Reseed failed:', err);
  process.exit(1);
});
