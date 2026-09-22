// Read-only checks of the five owned chapter sources; this does not build or render the site.
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
const root = process.cwd();
const files = [
  'knowledge/design/index.qmd',
  'knowledge/design/learning-science.qmd',
  'knowledge/design/game-mechanisms.qmd',
  'knowledge/design/evaluation.qmd',
  'knowledge/human-factors/onboarding-and-accessibility.qmd',
];
const report = { date: new Date().toISOString(), scope: 'Source structure only; no rendering or browser testing', chapters: [], issues: [] };
const verified = JSON.parse(fs.readFileSync('docs/reviews/2026-09-22_learning-design-revision/local-link-verification.json', 'utf8')).results;
const seen = new Set(verified.map(row => row.requested_url));
for (const file of files) {
  const text = fs.readFileSync(file, 'utf8');
  const previous = execFileSync('git', ['show', 'HEAD:' + file], { encoding: 'utf8' });
  const links = [...text.matchAll(/\]\(([^\s]+)\)/g)].map(match => match[1].replace(/\)+$/, ''));
  const external = [...new Set(links.filter(link => /^https?:/.test(link)))];
  for (const link of external) if (!seen.has(link)) report.issues.push(file + ': URL not locally attempted: ' + link);
  for (const link of links.filter(link => !/^(https?:|#)/.test(link))) {
    const target = path.resolve(path.dirname(file), link.split('#')[0]);
    if (!fs.existsSync(target)) report.issues.push(file + ': missing local link ' + link);
  }
  const lines = text.split(/\r?\n/);
  let width = null;
  for (const line of lines) {
    if (line.startsWith('|')) {
      const columns = line.split('|').length;
      if (width !== null && width !== columns) report.issues.push(file + ': inconsistent table width');
      width = columns;
    } else width = null;
  }
  if (!/^---\r?\n[\s\S]+?\r?\n---/.test(text)) report.issues.push(file + ': front matter');
  if (text.includes('\uFFFD')) report.issues.push(file + ': replacement character');
  report.chapters.push({
    file,
    wordsBefore: previous.split(/\s+/).length,
    wordsAfter: text.split(/\s+/).length,
    headings: [...text.matchAll(/^## (.+)$/gm)].map(match => match[1]),
    externalUrls: external.length,
    allExternalUrlsLocallyAttempted: external.every(url => seen.has(url)),
  });
}
console.log(JSON.stringify(report, null, 2));
if (report.issues.length) process.exitCode = 1;
