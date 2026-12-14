// Reads the web pages listed in webpages/pages.csv with the extension's own page reader and saves the text
// to data/web_pages.jsonl, together with the reference summary from the same file. Pages change over time,
// so the character counts in pages.csv show what was read on the day the references were written.
//
//   node evaluation/make_web_samples.mjs
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { launchExtension } from '../finalsem/project/tests/helpers/extension.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));

// minimal CSV reader: quoted fields, doubled quotes
function parseCsv(text) {
  const rows = [[]];
  for (const m of text.trim().matchAll(/("(?:[^"]|"")*"|[^,\n]*)(,|\n|$)/g)) {
    rows.at(-1).push(m[1].startsWith('"') ? m[1].slice(1, -1).replaceAll('""', '"') : m[1]);
    if (m[2] === '\n') rows.push([]);
    if (m[2] === '') break;
  }
  const [head, ...body] = rows;
  return body.map((r) => Object.fromEntries(head.map((h, i) => [h, r[i]])));
}

const pages = parseCsv(readFileSync(path.join(here, 'webpages', 'pages.csv'), 'utf8').replaceAll('\r', ''));
const ext = await launchExtension({ extraHostPermissions: ['https://*/*'] });
const out = [];
try {
  for (const p of pages) {
    const page = await ext.context.newPage();
    await page.goto(p.url, { waitUntil: 'domcontentloaded', timeout: 60000 });
    await page.waitForTimeout(2000);
    const tabId = await ext.tabIdOf(page);
    const r = await ext.run(async ({ tabId }) => (await chrome.scripting.executeScript({ target: { tabId }, files: ['src/lib/readability.js', 'src/content/extract.js'] }))[0].result, { tabId });
    out.push({ set: 'web', id: p.page_no, article: r.text, reference: p.reference_summary, title: r.title });
    console.log(p.page_no, r.text.length, 'characters, saved earlier:', p.characters);
    await page.close();
  }
} finally {
  await ext.close();
}
mkdirSync(path.join(here, 'data'), { recursive: true });
writeFileSync(path.join(here, 'data', 'web_pages.jsonl'), out.map((r) => JSON.stringify(r)).join('\n') + '\n', 'utf8');
