import '../config/env.js';
import { connectDB } from '../config/db.js';
import { ensureStudyPlan } from './dsPlan.js';
import { resetSyllabusProgress } from './resetSyllabusProgress.js';

async function seed() {
  await connectDB();
  await ensureStudyPlan();
  await resetSyllabusProgress();
  console.log('Study plan ready');
  process.exit(0);
}

seed().catch((err) => {
  console.error('Seed failed:', err);
  process.exit(1);
});
