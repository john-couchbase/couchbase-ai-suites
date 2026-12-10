# Try your own data, in your own copy

Start with the free interactive **Simulated** mode on the public demo. It does not import your data or call models. When you want real answers from your files, use your own copy and your own Couchbase account. **Do not upload private files to the public demo.**

This first BYOD version is a local command-line workflow. It connects JSON/CSV data to real native Couchbase Search and Model Service. It does not add an upload form to the public website, and it does not claim the existing sample-data web UI automatically becomes your private application. The reusable adapter is in `lib/byod/runtime.js`; a private application can call it server-side after its own authentication, budget and tenant controls are verified.

## 1. Make your own copy

Unzip the shared Couchbase suite, open `skills/couchbase-bring-your-data/tools/own-data`, and install **Node 24**. In that copy run `npm ci`. The only package needed is the existing Couchbase SDK. No Memory, MCP, Tracer, Workflow or S3 service is required for this documents-only path.

Keep data, credentials, previews and results outside the repository:

```sh
mkdir -p "$HOME/Quickstart-Private"
chmod 700 "$HOME/Quickstart-Private"
cp examples/byod/config.example.json "$HOME/Quickstart-Private/config.json"
cp examples/byod/questions.example.json "$HOME/Quickstart-Private/questions.json"
```

The example model rates are historical examples, not a current account quote. Check your region's available models and your rates. Set `models.pricingConfirmed` to `true` only after updating/confirming all three positive prices. Unknown prices stop live work.

## 2. Map fields and preview for free

Edit your private config. For CSV columns `article_number,heading,body_text,url`, the example mapping already works. For JSON use an array of objects; change the mapping to your actual field names. Only selected fields enter the preview. `text` accepts multiple text fields. IDs must be unique; missing text, repeated IDs and malformed rows fail instead of silently disappearing.

```sh
node scripts/byod.mjs preview \
  --config "$HOME/Quickstart-Private/config.json" \
  --input "$HOME/Quickstart-Private/my-data.csv" \
  --out "$HOME/Quickstart-Private/preview.json"
```

Open the preview locally and check titles, sources, text and chunk boundaries. It shows the destination collection and contains a hash binding the documents, mapping, target and embedding model. Changing any of those requires a new preview. This step makes **no network calls**. Preview/report files are written with owner-only permissions and cannot be written inside the bundled tool folder. The CLI does not enforce exclusion from every enclosing repository: choose an output directory outside your entire checkout. Existing outputs are not overwritten.

## 3. Connect your own Couchbase and import

Create a dedicated collection in your own project, for example `knowledge.documents.chunks`, and a scoped database credential that can read and insert there. Search must be available on the cluster. Configure the exact hostname/IP access your own runtime needs; do not open a public IP range. The public Quickstart cluster is explicitly rejected by this importer.

Supply these variables through your local secret manager or a private environment file **outside the repository**. Do not paste credentials into chat, the config JSON, frontend code or Git:

- `BYOD_COUCHBASE_CONNECTION_STRING` — your `couchbases://` hostname.
- `BYOD_COUCHBASE_USERNAME`, `BYOD_COUCHBASE_PASSWORD`.
- `BYOD_MODEL_SERVICE_URL` — your verified AIDP Model Service HTTPS origin.
- `BYOD_MODEL_SERVICE_API_KEY` — scoped to your required regional models/network.

Node 24 can load your owner-only private environment file with `node --env-file="$HOME/Quickstart-Private/byod.env" ...`. The CLI never reads the public demo's secret files or `.env` implicitly.

Generate an index definition without connecting:

```sh
node scripts/byod.mjs index --config "$HOME/Quickstart-Private/config.json" \
  --out "$HOME/Quickstart-Private/index.console.json"
```

In **your** Capella cluster, open Search and import that definition for the named scope/collection. It uses 512-dimensional cosine vectors and a dataset keyword filter. Wait until the index is ready. The CLI does not create or change infrastructure for you.

Check configuration, then actual read-only database/Search connectivity:

```sh
node scripts/byod.mjs doctor --config "$HOME/Quickstart-Private/config.json"
node --env-file="$HOME/Quickstart-Private/byod.env" scripts/byod.mjs doctor \
  --config "$HOME/Quickstart-Private/config.json" --connect
```

The first command is offline. The second reads a nonexistent probe key and sends a fixed-vector Search query; it does **not** call a model. It does not prove semantic answer quality or model readiness.

Import only after reviewing your private preview and choosing a model budget:

```sh
node --env-file="$HOME/Quickstart-Private/byod.env" scripts/byod.mjs import \
  --config "$HOME/Quickstart-Private/config.json" \
  --preview "$HOME/Quickstart-Private/preview.json" --apply \
  --confirm-target knowledge.documents.chunks --max-usd 0.10 \
  --receipt "$HOME/Quickstart-Private/import-001.json"
```

This sends mapped text to your configured AIDP embedding model, inserts records and verifies their readback. It never upserts or deletes. Identical existing chunks are skipped; conflicting existing records stop the run before new model calls. Use a new receipt filename for a resumed import. Budget applies **per invocation**; previous receipts remain part of your total costs. A cap can stop a partial import; its receipt lists what succeeded.

## 4. Ask and test your own questions

```sh
node --env-file="$HOME/Quickstart-Private/byod.env" scripts/byod.mjs ask \
  --config "$HOME/Quickstart-Private/config.json" \
  --question "What is our return window?" \
  --confirm-target knowledge.documents.chunks --max-usd 0.05 \
  --report "$HOME/Quickstart-Private/answer-001.json"

node --env-file="$HOME/Quickstart-Private/byod.env" scripts/byod.mjs test \
  --config "$HOME/Quickstart-Private/config.json" \
  --questions "$HOME/Quickstart-Private/questions.json" \
  --confirm-target knowledge.documents.chunks --max-usd 0.10 \
  --report "$HOME/Quickstart-Private/report-001.md"
```

The report includes the actual answer, fetched sources, embedding/retrieval/reader timing, reported tokens and usage-priced model cost. An adjacent JSON file preserves full receipts. Questions can include an `expectedAnswer` reference for **your review**; the tool does not run a paid grader or declare semantic accuracy from a keyword match.

Every application model call goes to your AIDP endpoint. Search is scoped to your collection and dataset; source records are fetched back and checked. Documents are passed as untrusted data, and made-up citation IDs fail. This does not prove immunity to prompt injection. No answer is generated when no source clears the current cosine threshold; the report records abstention. Threshold 0.5 and top 4 are starter settings, not a universally tuned retrieval recipe.

## Cost and readiness honesty

Before each model request, the CLI reserves a conservative input/output cost. Known returned usage settles that reservation; unknown usage stays reserved. Errors do not trigger retries. Prices and estimates are not invoices, and database/service infrastructure is separate. The local budget is not a multi-user public-server budget; do not expose this CLI as a public API without implementing authentication, durable shared limits and tenant isolation.

The BYOD code has offline parser, budget, insert-only and native-contract tests. **No private dataset was uploaded and no new live model/cluster run was performed for this feature.** Existing public demo evidence proves those specific synthetic demo paths, not a fresh BYOD deployment.

If you deploy your own private application, keep keys server-side, restrict ingress, verify the actual hosted egress path and native SDK packaging, then run your own questions. Start with this documents-only adapter; add Memory, tools or tracing only for a real need and verify each independently. Do not run `scripts/seed.js` or operator-specific hosted-probe helpers against your own data.

Questions may include `expectedSourceIds`, using parent IDs from your mapped ID column (for example, `P-1`). The report lists matched and missing parent IDs separately from answer quality. This is retrieval coverage, not an automatic correctness grade.
