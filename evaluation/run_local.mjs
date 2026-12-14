// Summarizes the evaluation sample with the final-sem (in-browser) build: its own pipeline and prompts,
// unchanged, with the real model running on the graphics card in a hidden Chromium.
//
//   node evaluation/run_local.mjs [limit] [modelId] [tag]
//     defaults: all rows, Llama-3.2-1B-Instruct-q4f16_1-MLC, tag "local-llama"
//
// Settings are the shipped defaults, with the answers kept short ("brief" mode, which is what the client's
// built-in graphics get) and the whole article read (no shortening), so the long articles go through the
// split-and-merge path. Output: evaluation/outputs/<tag>.jsonl. Resumes where it stopped.
import { appendFileSync, existsSync, mkdirSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { launchExtension } from '../finalsem/project/tests/helpers/extension.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const projectRoot = path.resolve(here, '..', 'finalsem', 'project');
const limit = Number(process.argv[2]) || Infinity;
const modelId = process.argv[3] || 'Llama-3.2-1B-Instruct-q4f16_1-MLC';
const tag = process.argv[4] || 'local-llama';

// the dataset articles, then the web pages (make_web_samples.mjs); finished ones are skipped
const rows = ['samples.jsonl', 'web_pages.jsonl'].map((f) => path.join(here, 'data', f)).filter(existsSync)
  .flatMap((f) => readFileSync(f, 'utf8').trim().split('\n').map((l) => JSON.parse(l)));
mkdirSync(path.join(here, 'outputs'), { recursive: true });
const out = path.join(here, 'outputs', `${tag}.jsonl`);
const done = new Set(existsSync(out) ? readFileSync(out, 'utf8').trim().split('\n').filter(Boolean).map((l) => { const r = JSON.parse(l); return r.error ? '' : `${r.set}/${r.id}`; }) : []);

let ext;
async function boot() {
  ext = await launchExtension({
    extraHostPermissions: ['https://*/*'],
    userDataDir: path.join(projectRoot, '.model-profile'),
    extensionDir: path.join(projectRoot, '.model-profile-ext'),
    extraArgs: ['--force_high_performance_gpu'],
  });
  const init = await ext.run(async ({ base, modelId }) => {
    const adapter = await navigator.gpu.requestAdapter();
    const info = { vendor: adapter.info.vendor, architecture: adapter.info.architecture };
    const { CreateWebWorkerMLCEngine, prebuiltAppConfig } = await import(`${base}/src/lib/web-llm.js`);
    const worker = new Worker(`${base}/src/offscreen/engine-worker.js`, { type: 'module' });
    const t = performance.now();
    window.__E = await CreateWebWorkerMLCEngine(worker, modelId, { appConfig: { ...prebuiltAppConfig, cacheBackend: 'indexeddb' }, initProgressCallback: () => {} });
    const [pipeline, prompts, config] = await Promise.all([
      import(`${base}/src/core/pipeline.js`),
      import(`${base}/src/core/prompts.js`),
      import(`${base}/src/core/config.js`),
    ]);
    window.__M = { runPipeline: pipeline.runPipeline, ...prompts, DEFAULTS: config.DEFAULTS };
    return { info, loadS: (performance.now() - t) / 1000, promptVersion: prompts.PROMPT_VERSION };
  }, { base: ext.base, modelId });
  console.log('adapter', JSON.stringify(init.info), `model load ${init.loadS.toFixed(1)} s, prompt ${init.promptVersion}, ${done.size} already done`);
}
async function restart() {
  try { await ext.close(); } catch { /* the browser may already be gone */ }
  await boot();
}
await boot();

let n = 0;
for (const row of rows) {
  if (n >= limit) break;
  const tagRow = `${row.set}/${row.id}`;
  if (done.has(tagRow)) continue;
  const t0 = Date.now();
  let rec;
  const attempt = async () => {
    const r = await ext.run(async ({ text, title }) => {
      const E = window.__E;
      const M = window.__M;
      const S = { ...M.DEFAULTS, readBudgetIntegrated: 0, readBudgetOther: 0 };
      const brief = true;
      const generate = async (prompt, maxTokens) => {
        const reply = await E.chat.completions.create({ messages: [{ role: 'user', content: prompt }], max_tokens: maxTokens, temperature: S.temperature, stream: false });
        let out = M.stripPageMarkers(reply.choices?.[0]?.message?.content ?? '');
        if (reply.choices?.[0]?.finish_reason === 'length') out = M.endAtSentence(out);
        if (!out) throw new Error('EMPTY_ANSWER');
        return out;
      };
      const engine = {
        async readBudgetChars() { return 0; },
        async summarizeChunk(t, { title = '', index = 1, total = 1 } = {}) {
          const prompt = total === 1 ? M.buildSinglePrompt({ title, text: t, brief }) : M.buildChunkPrompt({ title, text: t, index, total, brief });
          const tokens = total === 1 ? S.briefTokensSingle : S.briefTokensPart;
          return generate(prompt, tokens);
        },
        async mergeSummaries(parts, { title = '' } = {}) {
          return generate(M.buildMergePrompt({ title, parts, brief }), S.briefTokensMerge);
        },
      };
      const res = await M.runPipeline({ extract: async () => ({ title, url: '', text, method: 'dataset' }), engine, settings: S });
      return { summary: res.summary, parts: res.stats.chunks, calls: res.stats.apiCalls };
    }, { text: row.article, title: row.title ?? '' });
    return { set: row.set, id: row.id, summary: r.summary, parts: r.parts, calls: r.calls, seconds: (Date.now() - t0) / 1000 };
  };
  try {
    rec = await attempt();
  } catch (err) {
    // The browser page can be lost (graphics device reset). Start a fresh browser, load the model again, try once more.
    try {
      await restart();
      rec = await attempt();
    } catch (err2) {
      rec = { set: row.set, id: row.id, error: String(err2.message ?? err2).split('\n')[0].slice(0, 200), seconds: (Date.now() - t0) / 1000 };
    }
  }
  appendFileSync(out, JSON.stringify(rec) + '\n');
  n += 1;
  if (n % 5 === 0 || rec.error) console.log(`${n} done, last ${tagRow} ${rec.error ? 'ERROR ' + rec.error : rec.seconds.toFixed(1) + ' s'}`);
}
await ext.run(async () => window.__E.unload());
await ext.close();
console.log('finished');
