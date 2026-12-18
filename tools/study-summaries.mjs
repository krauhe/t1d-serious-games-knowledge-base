/**
 * Compatibility summaries are derived from the outcome-level study register.
 * They are not a second extraction or a new appraisal of the source articles.
 */
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

export function summariseStudyOutcomes(study) {
  if (!study.outcomes.length) return 'No outcomes extracted; see study record ' + study.id + '.';
  return study.outcomes.map(outcome =>
    outcome.construct + ': ' + outcome.reported_result +
    ' [Instrument: ' + (outcome.instrument || 'not extracted') +
    '; assessment time: ' + (outcome.follow_up || 'not extracted') +
    '; analysed denominator: ' + (outcome.denominator ?? 'not extracted') + ']'
  ).join(' | ');
}

export function syncStudySummaries(catalogue, studies) {
  const byId = new Map(studies.map(study => [study.id, study]));
  let count = 0;
  for (const game of catalogue.games) {
    if (game.evidence.studies.length !== game.evidence.study_ids.length) throw new Error('Mismatched report slots: ' + game.id);
    for (const [index, id] of game.evidence.study_ids.entries()) {
      const study = byId.get(id);
      if (!study || study.game_id !== game.id) throw new Error('Invalid report relationship: ' + id);
      game.evidence.studies[index].source_study_id = id;
      game.evidence.studies[index].citation = study.report_citation;
      game.evidence.studies[index].design = study.design;
      game.evidence.studies[index].sample_size = Object.entries(study.sample)
        .filter(([key,value]) => ['reported','randomised','analysed'].includes(key) && value !== null)
        .map(([key,value]) => key + ': ' + value).join('; ') || null;
      game.evidence.studies[index].limitations = study.appraisal.limitations;
      game.evidence.studies[index].outcomes = summariseStudyOutcomes(study);
      count++;
    }
  }
  return count;
}

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const file = path.join(root, 'data/games.json');
  const catalogue = JSON.parse(fs.readFileSync(file, 'utf8'));
  const studies = JSON.parse(fs.readFileSync(path.join(root, 'data/studies.json'), 'utf8')).studies;
  const before = JSON.stringify(catalogue);
  const count = syncStudySummaries(catalogue, studies);
  if (process.argv.includes('--write')) fs.writeFileSync(file, JSON.stringify(catalogue, null, 2) + '\n', 'utf8');
  else if (before !== JSON.stringify(catalogue)) throw new Error('Catalogue outcome summaries are stale. Run npm run sync:study-summaries.');
  console.log('Construct-labelled outcome summaries: ' + count + ' report records checked.');
}
