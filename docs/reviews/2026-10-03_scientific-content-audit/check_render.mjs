/**
 * Auditens læsekontrol: sammenligner kilde-rendering med eksisterende HTML.
 * Bygger ikke hjemmesiden og kalder ikke synkroniseringshooket. Kun rapporten
 * skrives; de to rene renderfunktioner indlæses fra den eksisterende builder.
 */
import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import {fileURLToPath} from 'node:url';
import {marked} from 'marked';

const directory = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(directory, '../../..');
const builder = fs.readFileSync(path.join(root, 'tools/build-site.mjs'), 'utf8');
const start = builder.indexOf('function parseDocument(');
const end = builder.indexOf('function renderPage(', start);
if (start < 0 || end < 0) throw new Error('Renderer function boundaries not found');
marked.setOptions({gfm:true, breaks:false});
const escapeHtml = text => String(text).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;').replaceAll("'",'&#39;');
const context = vm.createContext({marked, escapeHtml});
vm.runInContext(builder.slice(start, end), context);
const items = JSON.parse(fs.readFileSync(path.join(root,'data/navigation.json'),'utf8'))
  .flatMap(group => group.items).filter(item => item.source);
const rows = items.map(item => {
  const source = fs.readFileSync(path.join(root,item.source),'utf8');
  const parsed = context.parseDocument(source,item.title);
  let expected = context.renderMarkdown(parsed.body);
  if (!/<h1(?:\s|>)/i.test(expected)) expected = `<h1>${escapeHtml(parsed.title)}</h1>\n${expected}`;
  const output = '_site/' + item.source.replace(/\.(qmd|md)$/i,'.html');
  const html = fs.readFileSync(path.join(root,output),'utf8');
  const actual = html.match(/<main class="article" id="main-content">\s*([\s\S]*?)\s*<footer class="article-footer">/)?.[1];
  const normalise = text => text?.replace(/\r\n/g,'\n').trim();
  return {source:item.source,output,body_matches:normalise(expected) === normalise(actual),scope:'HTML body string, not browser layout or scientific validity'};
});
// Et særskilt output bevarer auditens oprindelige kontrol før rettelserne.
const report = process.argv[2] || 'render-consistency.json';
fs.writeFileSync(path.join(directory,report),JSON.stringify(rows,null,2)+'\n');
console.log(JSON.stringify({checked:rows.length,matches:rows.filter(row=>row.body_matches).length,mismatches:rows.filter(row=>!row.body_matches).map(row=>row.source)},null,2));
