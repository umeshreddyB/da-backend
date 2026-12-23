import UserProgress from '../models/UserProgress.js';
import { PLAN_START_DATE, PLAN_VERSION } from './dsPlan.js';

const EMPTY_PROGRESS = {
  checked: {},
  dayDone: {},
  dayActivity: {},
  dayNotes: {},
  knowledgeNotes: {},
  bookmarks: [],
  achievements: [],
  revisionState: {},
  skillMap: { topics: {}, phases: {}, gates: {}, activity: [] },
};

export async function resetSyllabusProgress() {
  const users = await UserProgress.find({
    $or: [
      { 'settings.planVersion': { $exists: false } },
      { 'settings.planVersion': { $lt: PLAN_VERSION } },
    ],
  });

  for (const progress of users) {
    progress.checked = EMPTY_PROGRESS.checked;
    progress.dayDone = EMPTY_PROGRESS.dayDone;
    progress.dayActivity = EMPTY_PROGRESS.dayActivity;
    progress.dayNotes = EMPTY_PROGRESS.dayNotes;
    progress.knowledgeNotes = EMPTY_PROGRESS.knowledgeNotes;
    progress.bookmarks = EMPTY_PROGRESS.bookmarks;
    progress.achievements = EMPTY_PROGRESS.achievements;
    progress.revisionState = EMPTY_PROGRESS.revisionState;
    progress.skillMap = EMPTY_PROGRESS.skillMap;
    progress.settings = {
      ...(progress.settings?.toObject?.() || progress.settings || {}),
      planStartDate: PLAN_START_DATE,
      planVersion: PLAN_VERSION,
    };
    progress.markModified('checked');
    progress.markModified('dayDone');
    progress.markModified('dayActivity');
    progress.markModified('dayNotes');
    progress.markModified('knowledgeNotes');
    progress.markModified('revisionState');
    progress.markModified('skillMap');
    progress.markModified('settings');
    await progress.save();
  }

  if (users.length) {
    console.log(`Reset study progress for ${users.length} user(s) to syllabus version ${PLAN_VERSION}`);
  }
}
