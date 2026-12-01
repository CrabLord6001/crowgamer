/**
 * Reads the Crusader Trail tracker's Trail tab at build time: one row per
 * mission, with a Done checkbox and an optional date and note.
 *
 * Rows are matched by mission number, not by position, so sorting or inserting
 * rows in the sheet changes nothing here. Returns null if the sheet can't be
 * read; the page then shows the trail with nothing marked done.
 */
import { fetchSheetRows, clean } from './csv';

export interface TrailMark {
  done: boolean;
  date?: string;
  note?: string;
}

export async function fetchTrailMarks(
  spreadsheetId: string,
  tab = 'Trail'
): Promise<Map<number, TrailMark> | null> {
  const rows = await fetchSheetRows(spreadsheetId, tab, 'trail');
  if (!rows || rows.length < 2) return null;

  const head = rows[0].map((h) => clean(h).toLowerCase());
  const col = (name: string) => head.indexOf(name);
  const [iN, iDone, iDate, iNote] = [col('mission'), col('done'), col('date'), col('notes')];
  if (iN === -1 || iDone === -1) {
    console.warn('[trail] no Mission/Done header; showing nothing as done');
    return null;
  }

  const marks = new Map<number, TrailMark>();
  for (const r of rows.slice(1)) {
    const n = parseInt(clean(r[iN]), 10);
    if (!Number.isFinite(n)) continue;
    marks.set(n, {
      done: clean(r[iDone]).toUpperCase() === 'TRUE',
      date: iDate === -1 ? undefined : clean(r[iDate]) || undefined,
      note: iNote === -1 ? undefined : clean(r[iNote]) || undefined,
    });
  }
  return marks;
}
