# Answer reliability — phase results

Changes are in the checkout and compiled extension output. The user's active backend/editor was not restarted, reinstalled or reloaded. Real-model verification used private temporary repositories and an authenticated loopback HTTP engine, actual cached BGE embeddings, SQLite/FAISS, and Qwen 9B. No model answer was mocked in these live checks. Temporary services and fixtures are cleaned up by the harnesses. Timings are individual diagnostic observations under concurrent local test load, not production percentiles.

## Phase 1 — accuracy

Implemented one claim-and-quote generation contract for ordinary prose and logical explanations, a new cache prompt version, explicit configuration-versus-implementation instructions, and complete named JS/TS method evidence instead of scattered lexical windows. General Explain/what-does-module requests now generate explanations; explicit Outline/Overview requests retain deterministic inventories. Truncated/unvalidated generated output is discarded.

Real JSON test: refresh_seconds is 37, with no invented application reader. Comparison and short-circuit questions passed. Crucially, the first attempted stream fix FAILED: the model repeated the wrong closed-connection branch. The evidence-selection correction then passed both the more explicit wording and the original audited question. Original wording returned the incomplete-answer-stream explanation in 38.014s. This is a measured local improvement, not a general guarantee of entailment: quote matching still cannot prove arbitrary prose true.

Focused initial grounding tests: 44 passed, 5 subtests. Tests were updated for JSON claim envelopes and fail-closed truncated output rather than accepting unchecked partial prose.

## Phase 2 — bounded conversation context

Shared continuation recognition across normal/hybrid routes; recognizes And/Also/What about/How about as well as pronouns. Normal-route implicit questions now include the previously verified target in retrieval. Context assembly puts the latest labelled question/answer first and admits complete bounded entries, preserving the 900-character prompt ceiling. Summary compaction retains recent evicted topics. Normal results expose contextTruncated, and the extension shows that older details were omitted. Hybrid results expose truncated status.

Real implicit follow-up after a source definition returned denied, contextStatus=used, in 9.751s. Direct follow-up listed check_flag in 0.134s. Focused API/memory verification: 28 passed, 68 subtests. A new 12-long-turn test confirms the latest question label survives and truncation is reported. Source checking, session closure and isolated-session tests remain enabled.

Limits retained: eight stored turns, four considered recent turns, 900 normal/600 hybrid prompt-history characters, 32 active sessions, 8192 total model context tokens. General recall of an arbitrary older decision/first topic is not implemented; the summary is still bounded question topics, not a semantic transcript or evidence.

## Phase 3 — retrieval and capability correctness

Filename parser now accepts complete configured extension names and prevents prefix matches (.cs becoming .c, .html becoming .h). Actual C#/HTML API probes retrieved correct files and now also report correct detected filenames. These probes disable generation and verify retrieval rather than model semantics. Real Python/TS/Java simple behavior questions and YAML/JSON/Markdown questions are included below. Existing Python caller requests continue to report unavailable structural resolution; no graph relationships are fabricated.

Added early unsupported-existing-file responses for normal chat so CSS/plain-text requests do not generate from unrelated snippets. Final supplement verifies this behavior. The active modern graph remains JS/TS; this change does not add a Python caller graph or qualify every indexed language.

## Phase 4 — repeat memory, safe reuse and regression qualification

Persistent repeated-question observation is connected to successful normal/hybrid chat without persisting panel transcripts. Counts are redacted, normalized and bounded to 500 questions; cache/memory storage failures remain nonfatal. Actual repeated-question observation returned count=2 with sessions=[] in phase4-memory.json.

Exact repeated answers and changed-source invalidation passed in the private live fixture. Similar wording remains independently generated; there is no unsafe semantic answer reuse. Added a pre-generation stale-snapshot exit, in addition to the final source checks, to avoid known-stale inference. The final supplement tests that exit on the current implementation; older F15 entries show the preceding behavior and are retained for comparison.

Final focused backend run: 73 passed, 73 subtests. Extension build/offline suite: 51 passed. Final full backend regression: **598 passed, 789 subtests**, 330.92s; two existing dependency warnings. A previous full run was stopped after further source changes made it an obsolete qualification snapshot; do not treat it as a completed run.

## Remaining qualification and capability gaps

This is a staged reliability improvement, not a claim that every weakness in the audit is eliminated. Remaining work includes a broader source-authored real-model evaluation corpus; semantic entailment/condition completeness beyond literal quote matching; arbitrary historical-topic resolution; genuine semantic summaries; a measured tokenizer-aware end-to-end prompt budget; and Python graph support versus the locked README's contract. No Python graph port, new binary/CSS/text ingestion, semantic answer reuse or permanent chat-history feature is claimed. Source-linked manually saved facts remain separate from chat topics. README contract reconciliation needs to accompany the eventual graph decision.

Rendered editor workflows, panel hiding/reload and deployment into the user's live process were not verified. Hybrid live tests here are deterministic with generation disabled. Existing mock-based tests do not establish general model accuracy.

## Actual live questions, answers and timings

All structured responses/support quotes/model metrics are in .codemind/reports/answer-reliability/fixture-answers.jsonl. baseline-answers.jsonl records the pre-edit comparison and must not be mistaken for the fixed version. Source edits made while a separate fixture process was already running do not update that imported code; final supplement results supersede older unsupported-file and stale-snapshot rows.

### phase1_json

Question: In config.json, what is refresh_seconds?

Time: 6.910s; mode: local-llm; context: not_needed; cache: miss.

```text
In config.json, the value of refresh_seconds is 37.

Sources:
[1] config.json:1-4
```

### phase1_comparison

Question: Compare the enabled false and enabled true cases in service.py. Is check_flag always evaluated?

Time: 15.019s; mode: local-llm; context: not_needed; cache: miss.

```text
check_flag is not always evaluated because the condition uses short-circuit evaluation. When enabled is false, check_flag is skipped due to short-circuit evaluation in the 'and' operator. When enabled is true, check_flag is evaluated because the first part of the 'and' condition is satisfied.

Sources:
[1] service.py:1-7
```

### phase1_typescript

Question: In service.ts, how does authorize behave when enabled is false, and does checkFlag run?

Time: 8.469s; mode: local-llm; context: not_needed; cache: miss.

```text
When enabled is false, authorize returns 'denied' without calling checkFlag.

Sources:
[1] service.ts:1-5
```

### phase1_stream

Question: In serverManager.ts, how does askStream handle a response that ends normally before a final event arrives?

Time: 25.384s; mode: local-llm; context: not_needed; cache: not_used.

```text
When a response ends normally before a final event arrives, askStream throws an error stating 'Local server closed the connection early.'

Sources:
[1] serverManager.ts:1-342
```

### phase2_seed

Question: Where is authorize defined? in service.py

Time: 0.065s; mode: verified-definition; context: not_needed; cache: not_used.

```text
`authorize` is defined in `service.py` at lines 4-7.

Sources:
[1] service.py:4-7
```

### phase2_implicit

Question: And the return value when enabled is false?

Time: 9.751s; mode: local-llm; context: used; cache: not_used.

```text
The return value is 'denied'.

Sources:
[1] service.py:4-7
```

### phase2_direct

Question: What does it call?

Time: 0.134s; mode: verified-source-calls; context: used; cache: not_used.

```text
The body of authorize contains these Python call expressions: `check_flag()`.
These are static source expressions; which calls run depends on the executed branch.

Sources:
[1] service.py:4-7
```

### phase1_stream

Question: In serverManager.ts, how does askStream handle a response that ends normally before a final event arrives?

Time: 42.232s; mode: local-llm; context: not_needed; cache: not_used.

```text
If the response ends normally before a final event arrives, askStream rejects with an error stating the stream was incomplete.

Sources:
[1] serverManager.ts:1-342
```

### F01_python_first

Question: In service.py, how does authorize behave when enabled is false, and does check_flag run?

Time: 21.001s; mode: local-llm; context: not_needed; cache: miss.

```text
When enabled is false, authorize returns 'denied' without calling check_flag. The condition for running check_flag requires enabled to be true due to short-circuit evaluation.

Sources:
[1] service.py:1-7
```

### F02_python_exact_repeat

Question: In service.py, how does authorize behave when enabled is false, and does check_flag run?

Time: 0.267s; mode: local-llm; context: not_needed; cache: hit.

```text
When enabled is false, authorize returns 'denied' without calling check_flag. The condition for running check_flag requires enabled to be true due to short-circuit evaluation.

Sources:
[1] service.py:1-7
```

### F03_python_paraphrase

Question: In service.py, what happens inside authorize when enabled is false: is check_flag evaluated and which value is returned?

Time: 18.501s; mode: local-llm; context: not_needed; cache: miss.

```text
When enabled is false, the condition for calling check_flag is not met due to short-circuit evaluation, so check_flag is not evaluated. When enabled is false, the function returns "denied" because the first part of the if statement evaluates to false.

Sources:
[1] service.py:1-7
```

### F04_typescript_behavior

Question: In service.ts, how does authorize behave when enabled is false, and does checkFlag run?

Time: 14.134s; mode: local-llm; context: not_needed; cache: miss.

```text
When enabled is false, authorize returns 'denied' without calling checkFlag.

Sources:
[1] service.ts:1-5
```

### F05_java_behavior

Question: In Service.java, how does authorize behave when enabled is false, and does checkFlag run?

Time: 14.496s; mode: local-llm; context: not_needed; cache: miss.

```text
When enabled is false, authorize returns "denied" without calling checkFlag.

Sources:
[1] Service.java:1-7
```

### F06_yaml

Question: In settings.yaml, what are the configured refresh interval and retry limit?

Time: 15.327s; mode: local-llm; context: not_needed; cache: miss.

```text
The configured refresh interval is 37 seconds. The configured retry limit is 4.

Sources:
[1] settings.yaml:1-2
```

### F07_json

Question: In config.json, what is refresh_seconds?

Time: 12.172s; mode: local-llm; context: not_needed; cache: miss.

```text
In config.json, the value of refresh_seconds is 37.

Sources:
[1] config.json:1-4
```

### F08_markdown

Question: In guide.md, what are the refresh interval and maximum retry attempts?

Time: 17.256s; mode: local-llm; context: not_needed; cache: miss.

```text
The refresh interval is 37 seconds. The maximum retry attempts are four.

Sources:
[1] guide.md:1-2
```

### F09_css

Question: In theme.css, what color does the audit class use?

Time: 10.587s; mode: evidence; context: not_needed; cache: miss.

```text
Relevant repository evidence:
[1] Service.java:1-7 — Hybrid evidence (keyword + semantic); reciprocal rank fusion; Keyword evidence ranked by SQLite FTS5 BM25; not a dependency
[2] service.ts:1-1 — Hybrid evidence (semantic); reciprocal rank fusion; Semantic similarity score: 0.6047; relevance, not proof of dependency
[3] service.py:1-2 — Hybrid evidence (semantic); reciprocal rank fusion; Semantic similarity score: 0.6033; relevance, not proof of dependency
[4] settings.yaml:1-1 — Hybrid evidence (semantic); reciprocal rank fusion; Semantic similarity score: 0.5934; relevance, not proof of dependency
[5] config.json:2-2 — Hybrid evidence (semantic); reciprocal rank fusion; Semantic similarity score: 0.5909; relevance, not proof of dependency
```

Warning: The local model returned an empty or invalid response, or its explanation could not be grounded. Showing verified evidence instead.

### F10_txt

Question: What is the audit marker stored in notes.txt?

Time: 9.107s; mode: evidence; context: not_needed; cache: miss.

```text
Relevant repository evidence:
[1] settings.yaml:1-1 — Hybrid evidence (semantic); reciprocal rank fusion; Semantic similarity score: 0.6807; relevance, not proof of dependency; implementation-first ranking
[2] service.py:1-2 — Hybrid evidence (semantic); reciprocal rank fusion; Semantic similarity score: 0.6760; relevance, not proof of dependency; implementation-first ranking
[3] config.json:2-2 — Hybrid evidence (semantic); reciprocal rank fusion; Semantic similarity score: 0.6725; relevance, not proof of dependency; implementation-first ranking
[4] config.json:1-1 — Hybrid evidence (semantic); reciprocal rank fusion; Semantic similarity score: 0.6620; relevance, not proof of dependency; implementation-first ranking
[5] Service.java:1-7 — Hybrid evidence (semantic); reciprocal rank fusion; Semantic similarity score: 0.6513; relevance, not proof of dependency; implementation-first ranking
```

Warning: The local model returned an empty or invalid response, or its explanation could not be grounded. Showing verified evidence instead.

### F11_ts_callers

Question: Who calls checkFlag? in service.ts

Time: 0.412s; mode: verified-graph; context: not_needed; cache: not_used.

```text
authorize call checkFlag.

Sources:
[1] service.ts:3-3
```

### F12_python_callers

Question: Who calls check_flag? in service.py

Time: 0.089s; mode: evidence; context: not_needed; cache: not_used.

```text
I couldn't find current repository evidence for this question. Try a function or filename, or refresh the repository index.
```

Warning: Verified structural resolution is unavailable for this symbol/language.

### F13_context_seed

Question: Where is authorize defined? in service.ts

Time: 0.113s; mode: verified-definition; context: not_needed; cache: not_used.

```text
`authorize` is defined in `service.ts` at lines 2-5.

Sources:
[1] service.ts:2-5
```

### F14_context_followup

Question: What does it call?

Time: 0.112s; mode: verified-graph; context: used; cache: not_used.

```text
authorize calls checkFlag.

Sources:
[1] service.ts:3-3
```

### F15_stale_cache

Question: In service.py, how does authorize behave when enabled is false, and does check_flag run?

Time: 15.874s; mode: evidence; context: not_needed; cache: not_used.

```text
Saved repository files changed during this answer. Synchronization is updating the index; ask again after it completes.
```

Warning: Answer discarded because its knowledge snapshot is stale.

### F16_changed_source

Question: In service.py, how does authorize behave when enabled is false, and does check_flag run?

Time: 14.422s; mode: local-llm; context: not_needed; cache: miss.

```text
When enabled is false, authorize returns 'blocked' without calling check_flag. The condition for running check_flag requires enabled to be true due to short-circuit evaluation.

Sources:
[1] service.py:1-7
```

### F17_changed_repeat

Question: In service.py, how does authorize behave when enabled is false, and does check_flag run?

Time: 3.156s; mode: local-llm; context: not_needed; cache: hit.

```text
When enabled is false, authorize returns 'blocked' without calling check_flag. The condition for running check_flag requires enabled to be true due to short-circuit evaluation.

Sources:
[1] service.py:1-7
```

### H01_definition

Question: Where is authorize defined? in service.ts

Time: 1.107s; mode: success; context: not_needed; cache: None.

```text
success
```

### H02_followup

Question: What does it call?

Time: 0.686s; mode: success; context: used; cache: None.

```text
success
```

### phase1_original_stream

Question: In serverManager.ts, how does askStream handle a response that ends before a final event arrives?

Time: 38.014s; mode: local-llm; context: not_needed; cache: not_used.

```text
If the response ends before a final event arrives, askStream rejects with an error stating the local server returned an incomplete answer stream.

Sources:
[1] serverManager.ts:1-342
```

### phase1_module

Question: Explain what service.py does.

Time: 19.517s; mode: local-llm; context: not_needed; cache: miss.

```text
The function authorize returns 'allowed' only when the enabled parameter is true and check_flag returns true. The function authorize returns 'denied' if either the enabled parameter is false or check_flag returns a falsy value.

Sources:
[1] service.py:1-7
```

### phase3_unsupported

Question: What is the audit marker stored in notes.txt?

Time: 0.010s; mode: evidence; context: not_needed; cache: not_used.

```text
notes.txt uses a file type that this repository index does not support.
```

Warning: Refreshing the index will not add support for this file type.

### phase4_stale_skip

Question: In service.py, how does authorize behave when enabled is false, and does check_flag run?

Time: 0.095s; mode: evidence; context: not_needed; cache: not_used.

```text
Repository knowledge is updating. Ask again when synchronization completes.
```

Warning: Generation skipped because the repository snapshot is stale.

## Full regression result

```text
......................................................................................... [ 38%]
............................................................ [ 48%]
........................................................... [ 58%]
...................................................................... [ 70%]
..................................................................................................................................................................................                                                      [100%]
=============================== warnings summary ===============================
.venv/lib/python3.14/site-packages/fastapi/testclient.py:1
  /Users/paraspingale/Desktop/Projects/CodeMind/CodeingMind_Project /.venv/lib/python3.14/site-packages/fastapi/testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

ai-engine/tests/test_semantic_answers.py::SemanticTests::test_backend_numbers_unique_sources_and_ignores_model_reference_numbers
  /Users/paraspingale/Desktop/Projects/CodeMind/CodeingMind_Project /ai-engine/indexer.py:304: UserWarning: Payload indexes have no effect in the local Qdrant. Please use server Qdrant if you need payload indexes.
    client.create_payload_index(collection_name=collection, field_name=field, field_schema=schema)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
598 passed, 2 warnings, 789 subtests passed in 330.92s (0:05:30)
```
