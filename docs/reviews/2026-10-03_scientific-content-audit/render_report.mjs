/** Lokal læseudgave af auditrapporter; bygger eller publicerer ikke hjemmesiden. */
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {marked} from 'marked';

const here = path.dirname(fileURLToPath(import.meta.url));
const files = [path.resolve(here,'../2026-10-03_scientific-content-audit.md'),
  ...['games','learning','synthesis','root-findings'].map(name=>path.join(here,name+'.md')),
  ...process.argv.slice(2).map(file=>path.resolve(file))];
const outputs = new Set(files.map(file=>file.replace(/\.md$/,'.html')));
const escape = text => text.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
for (const file of files) {
  const source = fs.readFileSync(file,'utf8');
  const title = source.match(/^# (.+)$/m)?.[1] || 'Scientific audit';
  const body = marked.parse(source).replace(/href="([^"#]+)\.md(#[^"]*)?"/g,(whole,target,anchor='')=>
    outputs.has(path.resolve(path.dirname(file),target+'.html')) ? `href="${target}.html${anchor}"` : whole);
  const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>${escape(title)}</title><style>
  :root{font-family:Georgia,'Times New Roman',serif;color:#172c38;background:#ecf0ed;font-size:18px;line-height:1.65}
  body{max-width:1060px;margin:2rem auto;padding:2.4rem 3rem;background:#fffef9;border-top:7px solid #26746d;box-shadow:0 8px 32px #1232}
  h1,h2,h3{font-family:system-ui,sans-serif;line-height:1.2;color:#14354b}h1{font-size:2.15rem}h2{font-size:1.4rem;margin-top:2.4rem}h3{font-size:1.12rem;margin-top:1.7rem}
  a{color:#12615a;text-underline-offset:3px}code{font-size:.78em;overflow-wrap:anywhere;background:#edf2ee;padding:.1em .2em}
  table{border-collapse:collapse;width:100%;font-size:.88rem;line-height:1.5}th,td{border:1px solid #becdc8;padding:.6rem;vertical-align:top}th{background:#e5efea;text-align:left}
  li{margin:.7rem 0}p{margin:.9rem 0}strong{font-weight:700}header{font-family:system-ui,sans-serif;font-size:.8rem;color:#596d73}
  @media(max-width:750px){body{margin:0;padding:1.25rem;font-size:1rem}h1{font-size:1.65rem}table{display:block;overflow-x:auto}}
  @media print{body{box-shadow:none;margin:0;padding:0;max-width:none;background:white}h1,h2,h3{break-after:avoid}tr{break-inside:avoid}a{color:inherit}header{display:none}}
  </style></head><body><header>Scientific content audit · 3 October 2026 · Local audit and correction status; not published</header><main>${body}</main></body></html>`;
  const output=file.replace(/\.md$/,'.html');
  fs.writeFileSync(output,html,'utf8');
  console.log(path.basename(output));
}
