import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { parseISO, format } from 'date-fns';
import {
  PLAN_START_DATE,
  planDayForDate,
  calendarDateForPlanDay,
  dateToDayNum,
  dayNumToDate,
  buildRollingScheduleMap,
} from './schedule.js';

const PLAN_START = PLAN_START_DATE;
const TOTAL = 144;

function dayDone(...nums) {
  return Object.fromEntries(nums.map((n) => [`d${n}`, true]));
}

function d(iso) {
  return parseISO(iso);
}

function dateKey(date) {
  return format(date, 'yyyy-MM-dd');
}

describe('planDayForDate', () => {
  it('matches fixed mapping when all prior days are marked complete', () => {
    const done = dayDone(1, 2, 3);
    const jan7 = d('2027-01-07');
    const ref = d('2027-01-07');
    assert.equal(planDayForDate(jan7, PLAN_START, done, TOTAL, ref), 4);
    assert.equal(planDayForDate(jan7, PLAN_START, done, TOTAL, ref), dateToDayNum(jan7, PLAN_START, TOTAL));
  });

  it('repeats incomplete plan day on the next study slot (same day or past)', () => {
    const done = dayDone(1, 2, 3);
    const jan7 = d('2027-01-07');
    const jan8 = d('2027-01-08');
    const ref = d('2027-01-08');
    assert.equal(planDayForDate(jan7, PLAN_START, done, TOTAL, ref), 4);
    assert.equal(planDayForDate(jan8, PLAN_START, done, TOTAL, ref), 4);
    assert.notEqual(planDayForDate(jan8, PLAN_START, done, TOTAL, ref), dateToDayNum(jan8, PLAN_START, TOTAL));
  });

  it('projects the next plan day for future calendar dates', () => {
    const done = dayDone(1, 2, 3);
    const jan12 = d('2027-01-12');
    const jan13 = d('2027-01-13');
    assert.equal(planDayForDate(jan12, PLAN_START, done, TOTAL, jan12), 4);
    assert.equal(planDayForDate(jan13, PLAN_START, done, TOTAL, jan12), 5);
  });

  it('advances on the next study slot after marking the day complete', () => {
    const done = dayDone(1, 2, 3, 4);
    const jan8 = d('2027-01-08');
    assert.equal(planDayForDate(jan8, PLAN_START, done, TOTAL, jan8), 5);
  });

  it('returns null on Sundays and before plan start', () => {
    const ref = d('2027-01-12');
    assert.equal(planDayForDate(d('2027-01-10'), PLAN_START, {}, TOTAL, ref), null);
    assert.equal(planDayForDate(d('2027-01-03'), PLAN_START, {}, TOTAL, ref), null);
  });
});

describe('calendarDateForPlanDay', () => {
  it('returns the last assigned calendar date for a plan day when days rolled forward', () => {
    const done = dayDone(1, 2, 3);
    const ref = d('2027-01-08');
    const cal = calendarDateForPlanDay(4, PLAN_START, done, TOTAL, ref);
    assert.equal(dateKey(cal), '2027-01-08');
  });

  it('returns fixed date when plan is on schedule', () => {
    const done = dayDone(1, 2, 3);
    const ref = d('2027-01-07');
    const cal = calendarDateForPlanDay(4, PLAN_START, done, TOTAL, ref);
    assert.equal(dateKey(cal), '2027-01-07');
    assert.equal(dateKey(cal), dateKey(dayNumToDate(4, PLAN_START)));
  });
});

describe('buildRollingScheduleMap', () => {
  it('assigns the same plan day across consecutive past/today slots when incomplete', () => {
    const allDays = Array.from({ length: 10 }, (_, i) => ({
      _n: i + 1,
      topic: `Topic ${i + 1}`,
      tasks: ['a'],
    }));
    const done = dayDone(1, 2, 3);
    const map = buildRollingScheduleMap(PLAN_START, allDays, {}, done, d('2027-01-08'));
    assert.equal(map['2027-01-07'].dayNum, 4);
    assert.equal(map['2027-01-08'].dayNum, 4);
    assert.equal(map['2027-01-09'].dayNum, 5);
  });
});
