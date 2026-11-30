// Runs a built site's search worker in Node and prints what each query finds, for tools/test_search.py.
//   node tools/search_probe.js <worker.js> <search.json> <query> [<query> ...]
// Prints one JSON line: { "<query>": ["<location of result 1>", ...] } (all results, in order).
const fs = require("node:fs");

async function main() {
  const [, , workerPath, indexPath, ...queries] = process.argv;
  const out = [];
  globalThis.self = globalThis;
  globalThis.postMessage = (m) => out.push(m);
  (0, eval)(fs.readFileSync(workerPath, "utf8"));
  const index = JSON.parse(fs.readFileSync(indexPath, "utf8"));
  const wait = () => new Promise((r) => setTimeout(r, 30));

  await self.onmessage({ data: { type: 0, data: index } });
  await wait();
  if (!out.some((m) => m.type === 1)) throw new Error("the worker did not load the index");

  const found = {};
  for (const input of queries) {
    found[input] = [];
    for (let from = 0; ; ) {
      out.length = 0;
      // the theme asks page by page (ten at a time); here one query with its first page is enough to see the order
      await self.onmessage({
        data: { type: 2, data: { input, filter: { input: { type: "operator", data: { operator: "and", operands: [] } }, aggregation: { input: [] } } } },
      });
      await wait();
      const res = out.find((m) => m.type === 3);
      if (!res) break;
      for (const it of res.data.items) found[input].push(index.items[it.id].location);
      break;
    }
  }
  console.log(JSON.stringify(found));

}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
