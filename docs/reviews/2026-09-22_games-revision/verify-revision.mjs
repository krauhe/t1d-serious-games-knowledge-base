/**
 * Bounded data/coverage regressions for the games revision.
 * These assertions check recorded distinctions, not scientific validity.
 * This script reads source files only; it does not regenerate the site.
 */
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';

const read = file => JSON.parse(fs.readFileSync(file, 'utf8'));
const games = read('data/games.json').games;
const studies = read('data/studies.json').studies;
const coverage = read('docs/reviews/2026-09-22_games-revision/coverage.json');
const baseline = JSON.parse(execFileSync('git', ['show', '261bdf5:data/games.json'], { encoding: 'utf8' })).games;
const game = id => games.find(entry => entry.id === id);
const study = id => studies.find(entry => entry.game_id === id);

assert.equal(games.length, 46);
assert.equal(studies.length, 23);
assert.deepEqual(coverage.games.map(entry => entry.id), games.map(entry => entry.id));
assert.deepEqual(coverage.studies.map(entry => entry.id), studies.map(entry => entry.id));
for (const entry of games) {
  assert.deepEqual(entry.availability, baseline.find(old => old.id === entry.id).availability,
    `${entry.id}: product availability must not be silently refreshed`);
  assert.equal(entry.playtest_status, 'not_playtested');
  for (const studyId of entry.evidence.study_ids) {
    assert.equal(studies.find(report => report.id === studyId)?.game_id, entry.id);
  }
}
assert.match(study('koodak-e-tavana').outcomes[0].reported_result, /\.033/);
assert.match(study('koodak-e-tavana').outcomes[0].reported_result, /\.87, \.17, \.19 and \.18/);
assert.match(game('koodak-e-tavana').evidence.studies[0].outcomes, /\.87, \.17, \.19 and \.18/);
assert.equal(study('koodak-e-tavana').report_urls.length, 1);
assert.equal(study('mydiabetic').outcomes[0].denominator, 6);
assert.match(study('mydiabetic').population, /at least one year/);
assert.deepEqual(game('diaped').languages, ['Tunisian Arabic']);
assert.equal(study('ar-food-game').sample.reported, 70);
assert.match(study('ar-food-game').design, /not access to the game/);
assert.match(study('emoticare').outcomes[1].reported_result, /T2–T3 P=1\.00/);
assert.match(study('tako-dojo').design, /post-session/i);
assert.match(study('turkish-game-video-rct').outcomes[1].reported_result, /does not report a between-group/);
assert.match(study('eddii').outcomes[0].follow_up, /continued assigned app use, not withdrawal/);
assert.match(study('tangbao-superman').outcomes[0].reported_result, /1\.03–1\.27/);
assert.match(game('norlev-smartphone-prototype').description, /PowerPoint/);
console.log('Games revision regressions: OK (46 game IDs, 23 study IDs, unchanged availability, corrected outcome/design boundaries).');
