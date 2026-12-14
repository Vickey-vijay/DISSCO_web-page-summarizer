// Summarizes the evaluation sample with the midsem (cloud) build: its own pipeline and Gemini engine,
// unchanged, with the shipped default settings. Needs the key in the Windows variable Gemini_API (never printed).
//
//   node evaluation/run_cloud.mjs            run (or resume) the whole sample
//   node evaluation/run_cloud.mjs 5          only the first 5 rows (a trial)
//
// Output: evaluation/outputs/cloud.jsonl, one line per article (summary, parts, seconds, or the error).
import { appendFileSync, existsSync, mkdirSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const src = path.resolve(here, '..', 'midsem', 'project', 'src');
const { runPipeline } = await import(pathToFileURL(path.join(src, 'core', 'pipeline.js')));
const { DEFAULTS } = await import(pathToFileURL(path.join(src, 'core', 'config.js')));
const { createGeminiEngine } = await import(pathToFileURL(path.join(src, 'engines', 'gemini.js')));

const key = process.env.Gemini_API;
if (!key) throw new Error('The Gemini_API variable is not set.');
const settings = { ...DEFAULTS, apiKey: key };
const engine = createGeminiEngine(settings);

// the dataset articles, then the web pages (make_web_samples.mjs); finished ones are skipped
const rows = ['samples.jsonl', 'web_pages.jsonl'].map((f) => path.join(here, 'data', f)).filter(existsSync)
  .flatMap((f) => readFileSync(f, 'utf8').trim().split('\n').map((l) => JSON.parse(l)));
const limit = Number(process.argv[2]) || rows.length;
mkdirSync(path.join(here, 'outputs'), { recursive: true });
const out = path.join(here, 'outputs', 'cloud.jsonl');
const done = new Set(existsSync(out) ? readFileSync(out, 'utf8').trim().split('\n').filter(Boolean).map((l) => { const r = JSON.parse(l); return r.error ? '' : `${r.set}/${r.id}`; }) : []);

console.log(`model ${settings.model}, part size ${settings.chunkChars}, ${rows.length} rows, ${done.size} already done`);
let n = 0;
for (const row of rows.slice(0, limit)) {
  const tag = `${row.set}/${row.id}`;
  if (done.has(tag)) continue;
  const t0 = Date.now();
  let rec;
  try {
    const r = await runPipeline({
      extract: async () => ({ title: row.title ?? '', url: '', text: row.article, method: 'dataset' }),
      engine,
      settings,
    });
    rec = { set: row.set, id: row.id, summary: r.summary, parts: r.stats.chunks, calls: r.stats.apiCalls, seconds: (Date.now() - t0) / 1000 };
  } catch (err) {
    rec = { set: row.set, id: row.id, error: String(err.code ?? err.message ?? err).slice(0, 200), seconds: (Date.now() - t0) / 1000 };
  }
  appendFileSync(out, JSON.stringify(rec) + '\n');
  n += 1;
  if (n % 10 === 0 || rec.error) console.log(`${n} done, last ${tag} ${rec.error ? 'ERROR ' + rec.error : rec.seconds.toFixed(1) + ' s'}`);
  await new Promise((res) => setTimeout(res, 4500)); // stay under the free limit of 15 requests a minute
}
console.log('finished');
