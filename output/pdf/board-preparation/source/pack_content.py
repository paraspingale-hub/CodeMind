"""Editable content for the CodeMind board pack. Facts reviewed 2026-12-04."""
TECH, QA, BUSINESS, COMPETITORS, SLIDES = [], [], [], [], []

def page(target, title, blocks, source='', label=''):
    target.append(dict(title=title, blocks=blocks, source=source, label=label))

def H(text): return ('h', text)
def P(text): return ('p', text)
def B(text): return ('b', text)
def T(headers, rows, widths=None): return ('table', headers, rows, widths)
def Q(n, question, answer, proof):
    return ('qa', n, question, answer, proof)

page(TECH, 'What CodeMind is today', [
P('<b>Positioning:</b> CodeMind (also named Argus in older files) is a local VS Code repository-understanding assistant. It combines exact/keyword/semantic retrieval, available static relationships, and bounded local generation to answer questions with file-and-line evidence.'),
H('The user problem and the product boundary'),
P('A developer entering an unfamiliar repository must locate implementations, connect modules, and test assumptions about behavior. CodeMind puts those questions inside the editor and returns navigable evidence. It reads and explains; autonomous code changes, runtime tracing and enterprise collaboration are not the current product promise.'),
H('Three distinct claims'),
B('<b>Implemented:</b> local indexing, saved-file synchronization, source navigation, deterministic answers, local generated explanations, bounded panel context and repository caches.'),
B('<b>Qualified only within stated tests:</b> regression behavior and the specific real-model examples recorded in the project reports. These do not establish accuracy on arbitrary repositories.'),
B('<b>Proposed:</b> a focused commercial pilot, measurable onboarding benefit, packaging improvements, broader qualification and later team deployment. No customer traction or revenue is established by this inspection.'),
H('Evidence boundary for this pack'),
P('Prepared on 4 December 2026 from the working tree at baseline commit <b>886d3cf</b>, with uncommitted development changes. Additional answer-generation edits appeared after the regression run; TECH 13 records them as inspected but unqualified here. This is not an installed-build attestation. No application source was changed by this preparation task.'),
P('Code references use repository-relative paths and line anchors. The evidence folder records source hashes and fresh regression logs. Historical measurements are explicitly labelled; market positioning and future gates are recommendations.')
], 'README.md; extension/package.json; ai-engine/api.py:964; ANSWER_RELIABILITY_RESULTS.md', 'TECH 01')

page(TECH, 'Resolve the contract-versus-code question', [
P('An expert reviewer will notice inconsistent product descriptions. State the discrepancy proactively. The locked README is a declared contract; runtime wiring is evidence of what this checkout actually does. This pack records the difference without silently rewriting either.'),
T(['Area','Current code evidence','Board-safe wording'],[
['Vectors','RepositoryVectors uses SQLite plus FAISS; active QDRANT_URL is refused.','Local vector storage. Qdrant types remain a compatibility dependency.'],
['Generation','Normal and opt-in hybrid generation use loopback Ollama; policy defaults to qwen3.5:9b.','Local generation in the active API paths. Legacy OpenRouter code still exists.'],
['Structure','Tree-sitter JS/TS plus TypeScript checker; Python AST supplies chunk boundaries and selected source analysis.','JS/TS structural graph; Python retrieval is not a resolved caller graph.'],
['Chunking','chunk_source uses source-aware units and bounded splitting.','1200-character / 150-overlap defaults; do not describe every chunk as generic LangChain output.'],
['Extra surfaces','Hybrid and docs have gates; reuse returns not_implemented.','A command or endpoint is not evidence of a finished feature.'],
['Distribution','Private extension 0.4.1, local VSIX; manual engine startup.','Developer-oriented local installation; no proven enterprise rollout.']],[82,210,211]),
H('Why this matters commercially'),
P('Inconsistent scope undermines procurement, demos, acceptance criteria and maintenance. The next release needs an owner-approved capability matrix, a single setup guide, and versioned evidence attached to the packaged build. This is a release-management task, not a reason to conceal working functionality.'),
P('<b>Do not say:</b> Python and all listed languages have equal graph support; Qdrant runs as the active database; every answer is correct because it has citations; the current checkout has been deployed to the user interface.')
], 'ai-engine/config.py:153; knowledge_base/chunking.py:97; knowledge_base/parser.py:28; query_system/local_model_policy.py; ai-engine/api.py:575,635', 'TECH 02')

page(TECH, 'The active technology stack', [
T(['Layer','Technology / responsibility','Reason and trade-off'],[
['Editor','TypeScript; VS Code extension/webview; Node HTTP; VS Code >=1.93.','Existing developer workflow; limited to this editor surface.'],
['API','Python; FastAPI, Pydantic, Uvicorn; loopback port 8000 by default.','Typed request contracts and local integration; one process is not a multi-tenant service.'],
['Inventory','Git ignore evaluation, pathlib, hashes; watchdog and periodic reconciliation.','Explainable saved-file state; repeated hashing costs I/O.'],
['Parsing / binding','Tree-sitter JS/TS; Node subprocess running TypeScript checker. Python ast for chunking/source inspection.','Separates syntax from resolved relationships; dynamic behavior remains incomplete.'],
['Embeddings','FastEmbed / ONNX Runtime; BAAI/bge-small-en-v1.5; 384 dimensions.','Local CPU embeddings; model quality and truncation need domain evaluation.'],
['Search','SQLite FTS5/BM25; FAISS normalized inner product; exact source search; rank fusion.','Identifiers and meaning complement one another; ranking can still omit decisive code.'],
['Persistence','SQLite metadata and vector journal; FAISS files; immutable generations and JSON pointer.','One versioned knowledge view; copying/rebuilding generations has cost.'],
['Generation','Ollama loopback 11434; qwen3.5:9b default; JSON claim/quote contract.','Local inference control; hardware, latency and reasoning limits.'],
['Verification','pytest; TypeScript compile + Node tests; separate VS Code host suite.','Layered assurance; mocked tests are not a model-quality benchmark.']],[75,231,197]),
P('<b>Legacy or supporting dependencies:</b> qdrant-client schemas/adapters, NetworkX and older Python graph modules, LiteLLM/OpenRouter legacy CLI path, dotenv and LangChain language mappings. Dependency presence does not establish use in current chat.'),
P('Versions should be taken from the packaged environment and lockfiles at release time. requirements.txt is a pinned declaration; it is not proof that a clean machine can install every pin.')
], 'requirements.txt; extension/package.json; ai-engine/config.py; knowledge_base/vector_store.py:138; knowledge_base/semantic.py; start_codemind.py', 'TECH 03')

page(TECH, 'Repository indexing and publication', [
H('Registration to a queryable snapshot'),
B('<b>1. Register:</b> the trusted extension supplies a local repository root. The API validates the path and repository identity, registers it in process memory, and attaches synchronization when enabled.'),
B('<b>2. Observe:</b> inventory saved files with exclusion rules, file-size checks, symlink defenses and hashes. The structural inventory distinguishes supported JS/TS files from unsupported syntax; the semantic index uses the broader configured extension list.'),
B('<b>3. Stage:</b> create a new generation under .codemind/generations. Reuse compatible prior data, identify changed/deleted files, and expand affected graph files through stored dependencies.'),
B('<b>4. Build both representations:</b> source-aware chunks feed local embeddings and lexical context; JS/TS syntax and checker bindings feed SQLite graph tables. Unknown relationships stay explicitly unresolved.'),
B('<b>5. Validate:</b> audit metadata/vector correspondence and source state. If files change during construction or a component fails, do not publish a partially valid generation.'),
B('<b>6. Publish:</b> write the manifest and atomically replace active_snapshot.json. Queries pin one generation. Reader locks protect an in-use generation from collection.'),
H('Incremental does not mean free'),
P('Unchanged chunks can reuse embeddings, but publication can copy prior metadata/vector state and graph work may expand to dependents. Whole-repository observation and generation creation remain meaningful costs. Do not promise update time proportional only to the edited line count.'),
H('Refresh contract'),
P('Native events accelerate synchronization; defaults include 0.6-second debounce and a 5-second hash audit. These are scheduling settings, not a freshness SLA. Unsaved editor buffers are not the indexed truth. Save, wait for a fresh snapshot, then ask.'),
P('Index jobs are coalesced per repository and execution is serialized by _INDEX_RUN_LOCK in this checkout. This is not evidence of an enterprise scheduler or a thousand concurrent indexing jobs.')
], 'ai-engine/api.py:221,243,470; knowledge_base/synchronization.py:70,146,232,381; ai-engine/indexer.py:201', 'TECH 04')

page(TECH, 'How the normal answer is produced', [
P('The default UI uses <b>POST /ask/stream</b>. The older <b>POST /ask</b> remains available. Both use the same answer logic; a class named HybridRetriever is also used here and must not be confused with the separately gated /v1/hybrid pipeline.'),
T(['Step','Operation','Failure / limitation'],[
['Interpret','Classify static conversation; identify follow-up target; reject an explicitly named unsupported existing file.','Ambiguous/stale context requests clarification.'],
['Retrieve','Pin a knowledge view; plan exact, keyword, semantic or structural retrieval; filter and fuse bounded candidates.','Missing evidence is not proof the behavior cannot exist.'],
['Check freshness','Inspect snapshot/source state before generation; validate source hashes and ranges.','Known-stale snapshots skip generation.'],
['Prepare evidence','Read/redact verified source; select bounded context; emit verified source locations.','Relevant code can still be missing; redaction is best effort.'],
['Answer','Use deterministic branches when appropriate; otherwise validate an exact cache hit or call local Ollama.','Cache misses and model cold starts can take tens of seconds.'],
['Validate','Parse JSON, check claim source IDs and literal quotes; discard malformed/truncated output.','Quote matching is not semantic entailment or full path analysis.'],
['Finalize','Recheck evidence and repository freshness; attach backend-owned citations and diagnostics.','A concurrent save may discard a plausible answer.'],
['Present','Publish final prose; record bounded successful context and repeated-question observations.','In-flight cancellation may wait for a bounded network call to return.']],[72,229,202]),
H('Streaming is deliberately staged'),
P('NDJSON events include stage, verified_evidence, final or error. The UI can show progress and verified locations early. It does not stream unchecked generated words as if they were validated. This improves feedback time without proving that final-answer latency is low.'),
P('Normal generation asks for 1-4 source-linked claims (the later support-ID variant is described in TECH 13) with an 8192-token context setting and 900 output-token setting. The generation lock budget is 90 seconds; transport timeout is a different, larger bound. These are limits, not measured typical performance.')
], 'extension/src/serverManager.ts:152,174; ai-engine/api.py:908,964; ai-engine/answers.py:64,117,144,189,441', 'TECH 05')

page(TECH, 'Opt-in hybrid orchestration', [
P('The versioned hybrid path requires both <b>codemind.hybridEnabled</b> and <b>CODEMIND_ENABLE_HYBRID=1</b>. It adds explicit query requirements, engine routing and evidence packages. It is a development opt-in, not the default chat contract.'),
H('Pipeline'),
B('<b>Understand:</b> normalize the question into intents, entities and dependent requirements. Bind an entity to a verified source identity where possible; preserve ambiguity instead of selecting an arbitrary match.'),
B('<b>Plan and execute:</b> route declared operations to rule, graph and semantic engines within budgets. Supporting operations may locate a symbol, inspect its contract, find direct relationships or establish a dependency path.'),
B('<b>Aggregate:</b> EvidenceAggregator verifies canonical proofs, source ranges, snapshot identities and finding relationships. EvidencePackage records accepted findings, conflicts, coverage and limitations.'),
B('<b>Generate selectively:</b> explanatory requests may invoke GraphRagGenerator and local Ollama only when supporting evidence is sufficient. Deterministic questions do not require a model.'),
B('<b>Present and navigate:</b> structured quick/standard/deep projections use the same accepted evidence. A short-lived navigation token lets presentation/source routes revalidate the answer before displaying another view.'),
H('Boundaries the board should understand'),
P('The process-local hybrid handle cache defaults to 32 entries, 8 MiB and 300 seconds. It is not the persistent exact-answer cache. Hybrid admission is bounded at two requests; local generation is serialized across both chat paths. Presentation depth does not trigger a fresh retrieval or model request.'),
P('The latest reliability report only qualifies its hybrid live cases with generation disabled. Fresh offline regressions add implementation confidence, but this preparation task does not qualify real-model parity between both chat routes.'),
P('There is even a minor readiness-description drift: the readiness route contains an older llama3 fallback while the shared generation policy defaults to Qwen 9B. For a demo, inspect actual model diagnostics rather than infer the model from readiness metadata.')
], 'ai-engine/hybrid_api.py:33,37,70; query_system/orchestration.py:192; query_system/executor.py:46; query_system/evidence_aggregation.py:61; query_system/graph_rag.py:55', 'TECH 06')

page(TECH, 'Language and reasoning coverage', [
T(['Capability tier','Coverage in this checkout','Correct qualification'],[
['Resolved structural graph','JS, JSX, MJS, CJS, TS, TSX, MTS, CTS via Tree-sitter plus TypeScript checker.','Resolved static relationships only. Dynamic dispatch, framework wiring and runtime effects can remain unresolved.'],
['Syntax-aware retrieval','Python AST-based definitions/chunks; targeted import, outline, call-expression and explicit-raise inspection.','Useful source explanation; no current general resolved cross-file Python caller graph.'],
['Configured text retrieval','Java, Go, Rust, Ruby, PHP, Scala, Swift, C/C++, C#, HTML; JSON/YAML/TOML/INI; Markdown.','Ingestion/search configuration is not equal accuracy qualification across languages.'],
['Not configured here','CSS, generic .txt and binaries are not in CODE_EXTENSIONS. Files over configured size limits may be skipped.','An index refresh cannot create missing language support.']],[105,211,187]),
H('Four different meanings of understanding'),
P('<b>Lexical:</b> find identifiers or phrases. <b>Semantic:</b> rank similar concepts. <b>Structural:</b> follow recorded relationships. <b>Behavioral:</b> explain conditions and effects from source. Strong results in one tier do not imply correctness in another.'),
H('Where hard questions fail'),
P('Reflection, monkey-patching, dependency injection, generated code, distributed service calls, environment-dependent behavior and implicit framework conventions may be absent from the graph or retrieved context. Static code can establish what a branch declares; it cannot prove that a deployed service, database or external API successfully executed it.'),
H('The right answer to “What breaks if I change X?”'),
P('Describe the result as a bounded static impact candidate set from supported resolved edges. It is not a guarantee of every affected test, service or runtime behavior. The normal retriever has a 3-hop graph bound and 100-candidate bound; truncation and unresolved edges must be visible.')
], 'ai-engine/config.py:90; knowledge_base/parser.py:28; knowledge_base/chunking.py:97; knowledge_base/retrieval.py:27,307; ai-engine/answers.py:266,286,324,370', 'TECH 07')

page(TECH, 'Data ownership, memory and cache', [
T(['Data layer','Location / lifetime','Why it is separate'],[
['Knowledge generations','<repo>/.codemind/generations; active_snapshot.json selects one.','Versioned source knowledge, not a conversation transcript.'],
['Metadata / vectors','Generation metadata.db; vector journal and FAISS generation storage.','Hashes, source context and relationships enable traceability; local caches can contain sensitive code.'],
['Query / answer cache','Repository SQLite cache; defaults: 256 entries, 16 MiB, one-hour expiry.','Avoid repeated work only when the complete cache identity still matches.'],
['Open-panel context','In-memory ChatWindow; 32 sessions, 8 stored turns, up to 4 recent turns considered.','Temporary disambiguation; process restart loses it.'],
['Repository memory','conversation_memory.db; repeated questions and source-linked saved facts.','Longer-lived observations/notes; not authoritative evidence and not automatic transcript persistence.'],
['Preferences / credentials','Machine runtime area, normally ~/.codemind/data.','Style preferences and local session token are separate from repository facts.'],
['Model assets','FastEmbed model cache and Ollama-managed model storage.','Provisioning cost and disk use exist even when requests stay local.']],[105,218,180]),
H('Exact-answer reuse'),
P('The normal generation cache key includes exact question, evidence, source/snapshot digest, installed model digest, prompt/policy versions, preferences and budgets. Follow-up-like or unverifiable cases bypass reuse. Cached quotes are revalidated; final source freshness still matters. Similar wording is not automatically a safe cache hit.'),
H('Context is an aid, never proof'),
P('Normal history text is bounded at 900 characters and hybrid history at 600; source-linked notes/style have further bounds. A nominal 8192-token model setting does not establish a tokenizer-measured end-to-end prompt budget. Earlier topics can be dropped, and arbitrary long-term recall is not implemented.'),
P('The storage folder installs its own ignore file and private permissions. Git exclusion is not encryption, backup protection or access control against the same OS user. Moving a repository changes identity and requires revalidation/rebuild rather than blind cache reuse.')
], 'knowledge_base/storage.py; knowledge_base/cache.py:12; knowledge_base/conversation_memory.py:29,120,175; ai-engine/answers.py:144; ai-engine/api.py:964', 'TECH 08')

page(TECH, 'Security and operational boundaries', [
H('Controls visible in source'),
B('<b>Local API:</b> Uvicorn binds to 127.0.0.1; a constant-time session-token check guards app routes; a loopback Host allowlist helps resist DNS rebinding. Swagger/OpenAPI endpoints are disabled.'),
B('<b>Repository access:</b> canonical path/identity validation, protected-path exclusions, symlink checks, saved-source hashes and line-range checks constrain what the system treats as evidence.'),
B('<b>Editor:</b> Workspace Trust gates scanning and source actions. The chat webview uses a restrictive nonce-based CSP; source navigation validates targets.'),
B('<b>Generation:</b> repository text is labelled untrusted; local model selection rejects cloud-tagged/URL names; local transport rejects redirects/proxies. Malformed or unsupported answers fall back or fail closed.'),
B('<b>Local persistence:</b> private permissions, bounded caches, ignored storage and redaction reduce exposure. Redaction cannot guarantee detection of every secret or sensitive business value.'),
H('What these controls do not establish'),
P('They do not provide tenant isolation, SSO, RBAC, encryption-at-rest guarantees, SOC 2 certification, an independently audited prompt-injection defense or a hosted-service security perimeter. A same-user local process may access the token and files. A compromised dependency remains a threat.'),
H('Network truth'),
P('Current chat source snippets go to loopback Ollama, not the legacy OpenRouter route. Initial package/model provisioning may use the network; legacy utilities may have cloud-capable paths. An air-gapped claim requires a packaged dependency inventory and an actual outbound-network test on the deployed build.'),
H('Operations and cancellation'),
P('The engine is started manually; the extension does not supervise it. Two stream slots and a shared generation lock bound some work, not total service capacity. Cancellation suppresses publication at checkpoints; a blocked model HTTP call can retain its slot until return/timeout. This pack does not certify denial-of-service resistance.')
], 'ai-engine/api.py:84,97,122,908,1090; extension/src/extension.ts:633; extension/src/sourceNavigation.ts; query_system/local_model_policy.py; knowledge_base/storage.py', 'TECH 09')

page(TECH, 'Evidence, performance and honest demo claims', [
H('Fresh checks performed for this pack'),
P('{{TEST_RESULTS}}'),
P('These checks exercise implementation behavior, primarily with isolated fixtures and mocked generation. They do not establish current installed-editor behavior, clean-machine setup, broad model accuracy, production throughput or customer value.'),
H('Previously recorded real-model observations - not rerun here'),
T(['Recorded cohort','Observation','Interpretation'],[
['Latency fixture: JWT comparison','24.469s first; 0.090s exact cached repeat; 13.617s cache disabled.','One small auth fixture, not a median/p95. First request included model loading.'],
['Installed chat, earlier build','31.139s JWT cache miss; 2.134s repeat; another question fell back after 20.671s.','UI overhead and real fallback matter; do not advertise the 90ms fixture as universal.'],
['Later reliability fixture','JSON value 6.910s; TS short-circuit 8.469s; original stream-condition question 38.014s after correction.','Specific positive examples; the first stream fix had failed and broader inference risk remains.']],[140,170,193]),
H('What to measure next'),
P('Freeze source, model digest and build. Use independent gold answers across at least several representative repositories. Report retrieval recall@k, supported-claim precision, conditional completeness, correct abstention, stale-answer rejection, source-open success and task completion. Publish sample counts and error cases.'),
P('Measure cold/warm/cache-hit/cache-miss cohorts separately: first evidence, final answer p50/p95, timeouts, indexing time, update time, peak RAM, disk growth and cancellation recovery. Pair developer tasks with a baseline such as editor search or an incumbent tool. A passed test count is not an accuracy percentage.')
], 'Fresh logs: evidence/backend-regression.log and extension-regression.log. Historical: LOCAL_ANSWER_LATENCY_RESULTS.md; ANSWER_RELIABILITY_RESULTS.md', 'TECH 10')

page(TECH, 'Connection and API reference', [
T(['Connection / surface','Payload or responsibility','Current status'],[
['Webview -> extension','User message, selection, cancellation, source-open action.','UI message boundary; strict rendering/navigation controls.'],
['Extension -> engine','Loopback HTTP; x-codemind-session token; repository/session IDs.','Default port 8000; no public cloud gateway.'],
['/hello; /v1/chat/intent; /v1/chat/warm','Connectivity, conversational classification, optional model preload.','Warmup sends no source content.'],
['/repos/register; /repos/{id}/index; /refresh','Register, start/reuse indexing job, synchronize saved files.','Job state via /jobs/{id}; freshness via /live-state.'],
['/search/code; /retrieve; /graph/file/{path}','Evidence retrieval and supported graph relationships.','Both search route names share implementation.'],
['/ask/stream; /ask','Streamed progress/final response or ordinary JSON answer.','Default chat path and compatibility API.'],
['/v1/hybrid/*','Readiness, query, presentation depth and source revalidation.','Gated development path; ephemeral answer handle.'],
['/repos/{id}/memory; /memory/preferences','Source-linked facts, repeated-question summary, preferences.','Repository and machine state deliberately separate.'],
['/repos/{id}/chat/{session}; /cache/clear','Close panel context; clear repository cache.','Cleanup does not establish secure media erasure.'],
['/docs/*; /analysis/reuse','Documentation service gate; reuse stub.','Not core launch promises. Reuse analysis is not implemented.'],
['Python -> Node resolver','JSON over subprocess stdin/stdout; TypeScript checker bindings.','No independent Node web server in active architecture.'],
['Engine -> Ollama','Loopback HTTP /api/chat; /api/tags for model identity.','Default port 11434; shared generation serialization.']],[139,194,170]),
P('The diagrams map architectural connections, state transitions and major failure paths. They are not an exhaustive generated call graph of every helper function. The source registry and editable diagram definitions let you drill down during preparation.')
], 'ai-engine/api.py route decorators; ai-engine/hybrid_api.py; extension/src/serverManager.ts; knowledge_base/graph.py:79; query_system/local_model_policy.py', 'TECH 11')

page(TECH, 'Technical preparation checklist and glossary', [
H('Before presenting'),
B('Freeze the exact source/VSIX/backend/model combination. Reconcile the capability wording; verify the running process after reload. Retain test logs and label historical model results.'),
B('Use a small dedicated demonstration repository with one unambiguous JS/TS call chain and known answer cases. Avoid making edits in production source as part of a show.'),
B('Confirm engine connectivity, repository registration, fresh snapshot, supported source types and model availability. Rehearse cache miss, repeated question, follow-up, unsupported query and source-change handling.'),
B('Keep screenshots or a recording of the same qualified build for a fallback demonstration. Label prerecorded material explicitly. Do not claim an unrun demo succeeded.'),
H('Terms you should be able to define precisely'),
T(['Term','Meaning in this presentation'],[
['Embedding','A numeric representation used to rank semantic similarity; it is not a proof of a code relationship.'],
['AST / checker','Syntax tree identifies structure; a language checker can bind references to definitions within its analysis model.'],
['RAG','Retrieve relevant current evidence, then generate an answer conditioned on it. The model is not trained anew on each repo.'],
['Snapshot / provenance','A versioned knowledge generation and its source identity, hashes, ranges and derivation links.'],
['Entailment','Whether the evidence logically supports the claim. Literal quote validity alone does not establish this.'],
['Precision / recall','Precision: returned items that are correct. Recall: relevant items recovered out of all relevant items.'],
['p95 / cache cohort','95th percentile of a defined latency sample; cached repeats must be separated from new questions.'],
['Fail closed','When evidence/validation is insufficient, withhold the generated result or present a bounded fallback.']],[112,391]),
P('<b>Answer discipline:</b> state the claim, show the source or measurement, state its boundary, then explain the next verification step. “Not yet measured” is stronger than an unsupported estimate.')
], 'TESTING.md; ai-engine/answers.py; knowledge_base/synchronization.py; preparation recommendations', 'TECH 12')

page(TECH, 'Concurrent development: qualification boundary', [
P('<b>Material update:</b> another development activity changed answer-generation files while this presentation pack was being prepared. The 598-test result belongs to the earlier run in this task. It must not be presented as qualification of all later source edits.'),
H('New behavior inspected after that run'),
B('<b>Bounded support-span IDs:</b> answer_spans.py constructs a catalogue from supplied contiguous evidence. For the selected Qwen 9B model and qualifying small complete excerpts, the model can select support IDs; the backend resolves them to quotes and applies the existing quote validator. CODEMIND_SUPPORT_SPANS=0 is the visible rollback control.'),
B('<b>Narrow source-derived Python branches:</b> verified_branches.py examines restricted AST shapes involving literal environment defaults and simple branch patterns. It does not execute repository code. A matching answer can use answerMode=verified-source-branch. This is not general symbolic execution or cross-file Python graph support.'),
B('<b>Diagnostics and cache identity:</b> the current edits add an allowlisted failure label and include the support-span setting in generation-cache identity. The prompt version has changed as well.'),
H('What remains true'),
P('The architectural sequence is still retrieval, source validation, a deterministic/cache/model answer path, and final freshness checks. Source-span selection reduces copying requirements; it does not establish that a model interpretation follows logically from the selected code. A narrow source-derived rule needs negative-case qualification before it is advertised as reliable.'),
H('What is not qualified in this preparation task'),
P('The new branch/span test files were observed but not rerun here, and no new full regression, installed-editor or real-model validation was performed after these concurrent edits. A release owner should freeze the intended build and run the appropriate complete qualification before the external demo.'),
P('The included source manifest identifies the reviewed file versions captured near delivery. It is a source inventory, not a claim that every listed hash was exercised in the earlier regression run. Later edits should be treated as a new review snapshot.')
], 'ai-engine/answer_spans.py; ai-engine/verified_branches.py; ai-engine/answers.py; ai-engine/answer_runtime.py; ai-engine/.env.example. Inspected only after the recorded regression run.', 'TECH 13')

# Forty-eight technical questions, four per preparation sheet.
qa_groups = [
('Architecture and scope',[
('What exactly have you built?', 'A local VS Code assistant for finding and explaining saved repository code with traceable evidence. It combines retrieval, supported static relationships and optional local explanations. It is not a general autonomous development platform.', 'Show default UI route and source navigation; TECH 01/05.'),
('Why do we need this if editor search already exists?', 'Search is the baseline. CodeMind aims to reduce the work of selecting context and assembling an evidence-backed explanation. That benefit remains a hypothesis until paired developer tasks show faster correct completion.', 'Run the same onboarding question with editor search and CodeMind; BUSINESS pilot.'),
('Is this just a wrapper around an LLM?', 'The model is replaceable. The substantial application work is repository inventory, source-aware indexing, bindings, immutable snapshots, retrieval, evidence checks, cancellation, caches and editor integration. None of that alone proves a commercial moat.', 'Point to synchronization.py, retrieval.py, answers.py and serverManager.ts.'),
('Why does the README disagree with your architecture?', 'The implementation evolved and the contract was only partially reconciled. We disclose the mismatch, use runtime wiring for current behavior, and require a corrected versioned release contract before broader distribution.', 'TECH 02; do not pretend the contradiction is cosmetic.')]),
('Storage and indexing',[
('Why SQLite and FAISS rather than a remote vector database?', 'They match a single-machine product and avoid a separate database service. SQLite is authoritative for vector records and metadata; FAISS supplies vector search. This choice trades distributed operations for local simplicity and still requires resource measurement.', 'config.py:get_qdrant_client; vector_store.py.'),
('Why is qdrant-client still installed?', 'Active code uses compatibility schemas/API shapes and legacy qualification utilities. The factory name is misleading: active RepositoryVectors uses local storage and rejects remote QDRANT_URL. Dependency cleanup is separate work.', 'config.py:153; requirements.txt.'),
('How do you avoid mixing old graph data with new vectors?', 'Build a staged immutable generation, validate it, and atomically publish one manifest pointer. Readers pin that generation. Source hashes and later freshness checks handle edits that occur while a request is running.', 'synchronization.py:146,232; diagram D2/D5.'),
('Does incremental indexing only process one changed file?', 'It can reuse unchanged embeddings, but affected graph dependencies can expand and publication copies prior state. Whole-repo observation also remains. We have not established constant-time updates on large monorepos.', 'synchronization.py publication loop; measure update cohorts.')]),
('Language and static analysis',[
('Which languages really have a call graph?', 'The modern graph is JS/TS with checker-bound static relationships. Python has AST-aware chunks and selected source inspection, not the currently promised cross-file caller graph from the old README. Other configured languages mainly have text retrieval.', 'TECH 07; parser.LANGUAGES and chunk_source.'),
('How are calls resolved across files?', 'Tree-sitter gives symbols and spans. A Node bridge invokes the TypeScript checker and maps bindings back to canonical entities. Ambiguous or unmapped references remain unresolved instead of becoming invented edges.', 'graph.py and semantic_resolver.cjs.'),
('Can you identify every caller or every breaking change?', 'No. Static analysis is incomplete for dynamic/framework behavior, and traversal is bounded. Results are supported impact candidates with limitations, not an exhaustive runtime dependency guarantee.', 'Normal bounds: 3 hops / 100 candidates; retrieval.py.'),
('Why not simply add every parser?', 'Parsing is only the first step. Each language requires binding, canonical evidence mapping, incremental invalidation and negative-case qualification. Prioritize a language from pilot demand, not from the number of grammars available.', 'Proposed roadmap; distinguish grammar support from semantic qualification.')]),
('Retrieval and evidence',[
('Why combine exact, keyword and semantic retrieval?', 'Exact lookup handles named files/symbols; keyword search preserves identifiers; embeddings find conceptual similarity. Fusion improves coverage in principle but can still rank the decisive branch too low. Evaluation must include hard negatives.', 'retrieval.py:138,419; semantic.py FTS5; TECH 05.'),
('Why BGE-small and 384 dimensions?', 'That is the current local embedding configuration, suitable for a bounded local footprint. The code alone does not prove it is optimal for code. Compare models using retrieval labels, resource use and licensing before replacing it.', 'config.py VECTOR_SIZE and EMBEDDING_MODEL_NAME.'),
('What is the chunking strategy?', 'JS/TS syntax and Python AST identify source-aware units; larger units are split with configured 1200-character and 150-overlap defaults. Other languages use text fallback. Chunk boundaries influence whether complete conditions reach the model.', 'chunking.py:97; config.py defaults.'),
('What if retrieval finds no evidence?', 'Return an evidence limitation or ask for a clearer target, rather than fabricate. Absence in this index is not proof of absence in the real system: ignored files, unsupported types and ranking misses all matter.', 'answers.py:441; scanner inventory and skip reasons.')]),
('Generation and correctness',[
('Do citations guarantee the answer is correct?', 'No. A citation verifies where supporting context came from. The claim/quote contract verifies literal source support shape, not semantic entailment, branch completeness or runtime truth. Human review and a gold corpus remain necessary.', 'answers.py:117; reliability report records this limitation.'),
('What prevents hallucinated explanations?', 'Bounded evidence, source-linked JSON claims, quote checking, source freshness and fail-closed fallback reduce some failure modes. A valid quote can still accompany a wrong inference; we do not claim zero hallucination.', 'Show a supported answer and a refusal; do not only show positives.'),
('Does temperature zero make results deterministic?', 'It requests low sampling variability. It does not prove identical output across model versions, runtime implementations, hardware or concurrent conditions. Cache identity includes the installed model digest to avoid stale model assumptions.', 'answers.py generation options; local_model_policy.py:model_digest.'),
('Do you train or fine-tune on the repository?', 'Current operation indexes and retrieves source; it does not train a repository-specific model. Local embeddings and local generation use existing models. Offline provisioning and model terms still need release review.', 'config.py embedding factory; answers.py /api/chat.')]),
('Freshness and failure paths',[
('What happens if I save a file during an answer?', 'Watchers schedule refresh and hashes detect mismatch. A known-stale snapshot skips generation; final freshness checks can discard an answer built before the save. The user may need to retry after synchronization.', 'api.py:964; diagram D5.'),
('Do unsaved buffers count?', 'The current knowledge contract is saved files only. The editor buffer may differ from disk; save and wait for a fresh snapshot. A buffer-aware design would require explicit versioned overlays and separate qualification.', 'synchronization.py savedFilesOnly fields.'),
('What if Ollama is unavailable or output is malformed?', 'Deterministic retrieval can still work. Generated explanations can fall back to verified evidence with a warning or a bounded failure. That fallback is useful evidence access, not a successful model answer.', 'answers.py final exception/fallback; model timeout tests.'),
('Does cancellation immediately release compute?', 'No. It stops further publication and recording at checkpoints, while an already-blocked HTTP call may hold a slot until it returns or times out. That limitation must be included in capacity planning.', 'api.py:908; answer_runtime.py; TECH 09.')]),
('Memory and reuse',[
('What does it remember between questions?', 'Temporary panel context stores bounded recent turns and a topic summary, scoped to repository/session. It can resolve an unambiguous follow-up, then re-retrieve current evidence. It is not permanent comprehensive conversation recall.', 'conversation_memory.py:29; diagram D6.'),
('What survives a backend restart?', 'Repository generations, caches, repeated-question observations and manually saved facts can survive. In-memory ChatWindow turns do not. Persistence of data is different from restoring a visible editor transcript.', 'TECH 08; check actual UI lifecycle before a demo.'),
('Can a similar earlier question reuse an answer?', 'The implemented safe answer reuse is exact and evidence/model/policy-sensitive. Paraphrases are independently grounded. Similarity alone cannot establish that two questions have identical conditions or answers.', 'answers.py:144; cache bypass for follow-up-like queries.'),
('Can memory become stale or mix repositories?', 'Source hashes/snapshot IDs are checked, repository/session keys separate contexts, and ambiguous or stale targets trigger clarification. These controls need lifecycle/concurrency qualification; they are not permission boundaries for hosted tenants.', 'conversation_memory.py context(); API close-chat route.')]),
('Security and privacy',[
('Does any code leave the machine?', 'In the active chat paths, source goes to loopback Ollama. Provisioning can access the network and legacy cloud-capable utilities remain. A full offline assertion requires testing the packaged build and dependencies under network observation.', 'TECH 09; never generalize one path to every command.'),
('How is the local API authenticated?', 'A local session token is written with owner-only permissions and checked in constant time; the app binds to loopback and restricts Host. It is local process access control, not organizational identity or tenant isolation.', 'api.py:84,97,122,1090.'),
('Can malicious comments prompt-inject the model?', 'Comments are untrusted evidence; prompts instruct the model not to obey them and output passes validation. Those measures reduce exposure but do not prove prompt-injection immunity. Adversarial evaluation is a release gate.', 'answers.py:64; generation_safety.py; pilot red-team corpus.'),
('Is .codemind safe to share or back up?', 'It can contain source-derived context, vectors, caches and observations. Ignore rules/private permissions reduce accidental exposure but do not encrypt it. Treat it according to repository sensitivity and define retention/deletion policies.', 'storage.py; vector_store.py; conversation_memory.py.')]),
('Scale and operations',[
('Can it support a thousand simultaneous users?', 'That is not the current architecture or evidence. It is a local single-machine tool with bounded admission, serialized generation and serialized indexing execution. A shared service requires new tenancy, scheduling, quotas and capacity tests.', 'api.py stream slots / _INDEX_RUN_LOCK; hybrid_api.py slots.'),
('What is the asymptotic vector-search cost?', 'The local implementation uses normalized IndexFlatIP behind ID mapping: exact scan rather than an ANN promise. Work grows with vector count and dimension; metadata/payload/filter costs also matter. Measure before considering ANN.', 'vector_store.py:138-184; no large-repo SLA is claimed.'),
('Is it free to run?', 'It may avoid per-request cloud charges on the current path, but model downloads, RAM, GPU/CPU time, power, support and maintenance have costs. Zero API spend is not zero total cost of ownership.', 'Business economics worksheet; no unsupported $0 claim.'),
('How do we deploy and upgrade it safely?', 'Currently use a local VSIX plus manually started Python engine and provisioned models. A supported release needs environment/lockfile verification, compatibility checks, migration/rollback and installed-build smoke tests.', 'start_codemind.py; TESTING.md; distribution gate.')]),
('Validation and measurement',[
('What do your tests actually prove?', 'They show that specific contracts and regression cases pass in the tested environment. Many model responses are mocked. Report fresh test counts separately from recorded live-model examples and from unrun UI or customer tests.', 'TECH 10 and attached regression logs.'),
('What is your answer accuracy?', 'There is no defensible global accuracy percentage from the current evidence. Define a labelled corpus and score supported claims, condition completeness, retrieval recall and correct abstention, including failure examples.', 'Proposed pilot/evaluation protocol; do not convert pass count into accuracy.'),
('Why does a repeated answer look much faster?', 'A validated exact hit skips model inference. That is a different workload from a new question. Report model load, prompt work, generation and cache state; show uncached samples independently.', 'Historical latency table; cache diagnostics.'),
('What is your biggest remaining technical risk?', 'A response can quote valid code but infer the wrong condition or omit a decisive branch. Source-aware evidence selection improved specific examples; representative real-model evaluation and calibrated abstention remain essential.', 'ANSWER_RELIABILITY_RESULTS.md; answers.py:117.')]),
('Architecture trade-offs',[
('Why keep two query paths?', 'The versioned hybrid path supports explicit multi-engine contracts while default chat preserves a simpler established interaction. The cost is duplicate lifecycle and qualification work. Consolidation should follow measured parity, not naming preference.', 'TECH 05/06; route parity is not yet broadly qualified.'),
('Why not let an agent search everything dynamically?', 'Agentic exploration is a valid alternative and competitor baseline. CodeMind chooses precomputed evidence and bounded operations for repeatability/freshness control. Whether that wins depends on task quality, latency and maintenance cost.', 'Competitive bake-off design; avoid claiming one architecture universally wins.'),
('Why not use a bigger model?', 'A larger model may improve reasoning but increases local hardware and latency costs and still cannot compensate for missing evidence. Compare on the same source-authored corpus and resource budget before changing defaults.', 'Model digest, prompt, evidence and cohort must be recorded.'),
('Is a graph database required?', 'No. Current graph entities/relationships live in SQLite and query code traverses them. A dedicated graph server is justified only by measured traversal/operational requirements that the local product cannot meet.', 'knowledge_base/graph.py schema; query_system/graph_engine.py.')]),
('Difficult demo and release challenges',[
('Why is Check Reuse visible if it is unfinished?', 'It is a retained surface whose backend returns not_implemented; it must not be pitched as delivered value. Release cleanup should remove ambiguity through clear capability gating and documentation.', 'api.py:635; extension/package.json.'),
('Can you prove the demo uses today\'s code?', 'Only by matching source, compiled extension/VSIX, installed extension and running backend, then executing the editor flow. This pack verifies source and regressions; it does not claim that installed-build match.', 'Prepare build hashes and source-open verification before the event.'),
('What happens when a snapshot or FAISS file is corrupt?', 'Validation should reject unusable state; the vector journal can support rebuilding derived FAISS data. Preserve known-good data, inspect errors and rebuild through supported paths. Failure recovery still needs packaged operational tests.', 'vector_store.py header; synchronization.py view()/failed(); avoid manual deletion promises.'),
('What will you say if a live answer is wrong?', 'Stop using it as evidence. Open the cited source, identify the unsupported inference, record the case, and show the limitation. Acknowledge the failure and return to the release gate; never improvise a correctness claim.', 'Rehearse the response and keep a labelled recording of the qualified flow.')])]

counter = 1
for title, rows in qa_groups:
    blocks=[]
    for question, answer, proof in rows:
        blocks.append(Q(f'T{counter:02}', question, answer, proof)); counter+=1
    page(QA, title, blocks, 'Use the matching technical-reference page and source anchor. Answers are preparation scripts, not new guarantees.', f'TECH Q&A {len(QA)+1:02}')

page(BUSINESS, 'Target audience and the initial buying case', [
P('<b>Recommended initial segment - a hypothesis to validate:</b> small software teams using VS Code on existing JS/TS repositories, where onboarding and cross-module understanding consume senior-engineer time and local processing is a meaningful preference.'),
T(['Role / segment','Job and buying trigger','Fit today'],[
['Developer / new maintainer','Find an implementation, explain a condition, trace a supported dependency without repeatedly interrupting a senior engineer.','Strongest task-level fit; needs verified source and manageable setup.'],
['Tech lead / engineering manager','Reduce repeated onboarding questions and review uncertainty; evaluate the tool on actual work.','Likely champion/buyer; measurable benefit and support burden are unproven.'],
['Small JS/TS product team','A new hire, inherited module or frequent handoffs creates a concrete trial occasion.','Best proposed design-partner group; not evidence of existing customers.'],
['Students / individual learners','Understand an unfamiliar project and practice navigating source.','Useful usability cohort; willingness to pay may be weak.'],
['Large regulated enterprise','Private-code tooling with governance, audit, identity and deployment controls.','Later segment. Local inference alone does not satisfy procurement.'],
['Teams requiring broad Python impact analysis','Trace Python callers and breaking changes reliably.','Current graph mismatch is a blocker; do not promise this today.']],[118,222,163]),
H('Value proposition to test'),
P('“Find and explain unfamiliar saved repository code inside VS Code, with inspectable source evidence and local processing.” Avoid “understands every codebase” or “replaces senior developers.” A narrow promise is easier to measure and to support.'),
H('Evidence we do not yet have'),
P('This research did not establish active customers, paid contracts, conversion, retention, acquisition cost, willingness to pay, external security approval or representative developer time savings. The right immediate ask is access to design partners and a bounded qualification effort, not funding justified by invented traction.')
], 'Analysis based on observed capabilities. Audience, buyer and value proposition are recommendations requiring customer validation.', 'BUSINESS 01')

page(BUSINESS, 'Why the target audience is not yet reachable at scale', [
P('The evidence supports an engineering prototype with useful functionality. The gap to a repeatable product is a chain of adoption barriers. This is not evidence that the team is incapable of reaching the market.'),
T(['Barrier','Consequence for adoption','Proposed owner and proof of closure'],[
['Setup and distribution','Manual Python/Node/model/VSIX steps can consume the value of a first trial.','Release owner: clean-machine install and first useful answer with observed user completion.'],
['Accuracy and calibrated refusal','One confident wrong branch explanation can destroy trust in later answers.','Evaluation owner: source-authored corpus, critical-error tracking and held-out results.'],
['Language/contract mismatch','Python-oriented buyers can expect unsupported graph behavior; docs disagree with runtime.','Product + engineering: approved capability matrix and matching release guide.'],
['Latency and hardware','Novel answers can take tens of seconds; user laptops differ.','Runtime owner: uncached p50/p95, cold-start and memory tests on target hardware.'],
['Weak proof of customer value','Interesting demos do not establish a budget or repeated use.','Founder/product: observed tasks, recurring use, buyer interviews and paid-pilot decisions.'],
['Competition and switching cost','Existing editors and assistants already offer repository context.','Product: blind comparison against the actual incumbent in each pilot team.'],
['Enterprise operations','No demonstrated team identity, tenancy, audits, support SLA or managed rollout.','Later enterprise workstream after local-market evidence; do not sell ahead of it.'],
['Release governance','Current working tree and installed build can diverge; public license metadata is incomplete.','Release owner: reproducible artifact, license/dependency review, upgrade/rollback evidence.']],[113,190,200]),
P('<b>Priority:</b> close credibility and first-use friction before expanding features. Adding another agent, dashboard or language does not solve unmeasured correctness or weak product demand.')
], 'TECH 02,07,09,10; extension/package.json; TESTING.md; proposed business diagnosis, not customer-survey findings', 'BUSINESS 02')

page(BUSINESS, 'Pilot design and decision gates', [
P('<b>Proposed six-week pilot, not a committed delivery date:</b> recruit 3-5 design-partner teams with 5-15 participating developers each. Select a narrow JS/TS workflow and preserve each organization\'s source locally. The sample is for learning, not a statistically representative market estimate.'),
T(['Stage','Work','Evidence / decision'],[
['Week 1: baseline','Interview users and buyers; observe existing onboarding/search tasks; freeze repo, build and machine cohorts.','Actual pain frequency, incumbent workflow, setup constraints and gold answers. Stop if no recurring problem.'],
['Weeks 2-3: qualification','Create >=100 held-out questions across several representative repos: lookup, branches, comparison, graph, ambiguity and stale/unsupported cases.','Two source-aware reviewers score answer support and condition completeness; resolve disagreements and record failures.'],
['Weeks 3-5: task study','Counterbalance tool order and comparable tasks; record success, elapsed time, interruptions and corrections.','Compare with editor search and the team\'s incumbent assistant. Separate learning and cache effects.'],
['Week 6: business decision','Interview the buyer; inspect repeat use, onboarding cost and support incidents; offer a defined pilot contract.','Advance only if measured utility and willingness to pay justify maintenance.']],[105,220,178]),
H('Candidate gates to agree before testing'),
B('All critical adversarial/stale-source cases in the frozen test set must withhold unsupported output; report denominator and failure severity. Passing a set is not universal safety.'),
B('Suggested supported-claim precision >=95% and zero critical wrong claims in the frozen holdout. Also require answer coverage/condition completeness, so the product cannot pass by refusing everything.'),
B('Suggested >=20% reduction in median time to a correct completed task, without lower task success. Measure novel-answer p95 and choose the acceptable wait with pilot users; no present SLA is claimed.'),
B('Suggested >=60% weekly active participation by week 4 and at least two explicit paid-pilot decisions. These are proposed business gates, not current performance.'),
P('If quality or repeat use fails, narrow the task, improve evidence selection or stop the commercial expansion. Do not replace a failed gate with a new headline metric.')
], 'Proposed experimental design and thresholds; not observed results. Historical technical measurements are in TECH 10.', 'BUSINESS 03')

page(BUSINESS, 'Economics and market sizing without invented numbers', [
H('Separate value, price and cost'),
P('Use a local subscription/support model as a pricing hypothesis. A per-seat price must be tested against the buyer\'s incumbent, deployment effort and measured useful work. No current selling price or revenue is established.'),
T(['Illustrative input only','Value','Calculation / interpretation'],[
['Active developers','10','A hypothetical small-team pilot.'],
['Time saved per person per workday','10 minutes','Must be measured on correct completed tasks, not estimated from answer speed.'],
['Workdays per month','20','Planning assumption.'],
['Loaded hourly cost','INR 1,000','Illustration supplied for arithmetic, not a market wage claim.'],
['Gross capacity value','INR 33,333 / month','10 x 10 / 60 x 20 x 1,000. Not automatically cash savings.'],
['Price hypothesis','INR 1,000 / seat / month','INR 10,000 monthly team revenue, if all 10 seats pay.'],
['Direct service/support cost hypothesis','INR 3,000 / team / month','Illustration only; includes an allocated support/operations estimate.'],
['Contribution before fixed costs','INR 7,000 / month','70% on these assumptions; excludes product R&D, selling, tax and overhead.']],[188,118,197]),
P('At only 3 minutes saved per developer/day, the same arithmetic yields INR 10,000 gross capacity value: equal to the hypothetical subscription before installation and review costs. This sensitivity is why measured utility matters more than a large headline ROI.'),
H('Bottom-up market worksheet'),
P('<b>TAM model:</b> eligible organizations x eligible seats x annual price. <b>SAM:</b> restrict by language, editor, hardware, jurisdiction and support reach. <b>SOM:</b> the number the team can actually acquire, onboard and retain. Each input needs a source or explicit assumption; this pack does not invent a global market size.'),
P('A scenario of 100 reachable teams x 10 paid seats x INR 1,000/month gives INR 12,000,000 annual recurring revenue (INR 1.2 crore). This is arithmetic, not a forecast. Track qualified pipeline, conversion and retention before using it in a funding case.')
], 'All amounts and customer counts on this page are illustrative assumptions. No valuation, traction or financial forecast is asserted.', 'BUSINESS 04')

page(BUSINESS, 'Future scope: sequence by evidence', [
T(['Horizon','Proposed scope','Dependency / exit gate'],[
['Gate A: credible local release','Reconcile contract; freeze build; improve setup, failure messages and installed-build qualification; document hardware/storage behavior.','Current regressions plus clean-machine and real editor workflow evidence.'],
['Gate B: narrow product fit','Design-partner tasks; independent gold corpus; source/condition-aware generation improvements; evaluate smaller evidence packets and model choices.','Useful correct answers, acceptable waiting and recurring use against baseline.'],
['Gate C: chosen language expansion','If demanded, build and qualify Python semantic binding/graph support; add language-specific negative cases.','Owner-approved scope and measurable demand; parser availability alone is insufficient.'],
['Gate D: team offering','Managed distribution, policy controls, audit events, identity and permission design; define collaboration and source-retention requirements.','Paid demand and security design review. This may require architecture changes.'],
['Gate E: broader integrations','Possible MCP/context API, approved docs/git-history integrations, other IDEs or hosted modes.','Choose one from buyer demand; evaluate privacy, authorization, cost and maintenance.']],[111,218,174]),
H('What not to promise in the current board meeting'),
P('Do not announce autonomous edits, full cross-language runtime understanding, unlimited repositories, enterprise compliance, cross-repository permission-aware search or production-scale throughput as delivered. The locked scope excludes several of these; future work needs an explicit product decision.'),
H('Suggested board ask'),
P('Approve a bounded validation effort with a named release owner, an evaluation owner and a customer-development owner; seek 3-5 suitable design partners. Agree the gates and an effort/cost ceiling after estimating work. Do not invent a funding amount without team capacity and cost inputs.'),
P('The durable asset could become a high-quality evaluation corpus, reliable provenance/freshness behavior, language bindings, packaging and customer workflow fit. “We use RAG” and “we run locally” are not unique defensibility claims.')
], 'Roadmap recommendations, not approved implementation scope. README.md non-goals and scope-change contract remain relevant.', 'BUSINESS 05')

business_qs=[
('Audience and urgency',[
('Who is the first paying customer?', 'A proposed buyer is a tech lead at a small VS Code-based JS/TS team with recurring onboarding or maintenance questions. We have not verified a paying segment yet; buyer interviews and paid-pilot decisions are the next evidence.', 'Name user, champion and budget owner separately.'),
('Why will someone use it every week?', 'Only if repository questions recur and the tool resolves them correctly with less effort than the current workflow. Track repeated task use and abandonment, not just installs or demo enthusiasm.', 'Weekly active participation and task completion.'),
('Why not target every developer?', 'Language depth, editor integration, hardware and support capacity differ. A narrow segment permits reliable expectations and comparable measurements. Expand after proving repeated value.', 'Show the coverage matrix and initial segment.'),
('Is this solving an expensive problem?', 'It may save onboarding and investigation time, but the amount is unmeasured. Observe baseline tasks and interruptions, then calculate capacity value from actual data. Do not claim a percentage productivity lift from a few answers.', 'Use the economics worksheet with measured inputs.')]),
('Adoption barriers',[
('Why have you not reached your target users yet?', 'The visible barriers are setup friction, unqualified answer reliability, language-contract drift, uncertain latency across hardware and absent demand/distribution evidence. These are concrete gates, not a claim that the product can never succeed.', 'BUSINESS 02 connects each blocker to an owner and proof.'),
('What is the biggest adoption risk?', 'Trust: a confident incorrect explanation may cost more review time than it saves. Installation and waiting are next. Pilot both correctness and workflow utility; fast wrong answers do not count as success.', 'Critical-error log plus correct task-completion time.'),
('Why are enterprises not the first audience?', 'They can require identity, audit, policy, support and deployment assurances beyond local inference. Begin with an appropriately scoped pilot; do not confuse private processing with procurement readiness.', 'Security controls versus enterprise gaps in TECH 09.'),
('What if most users have weak laptops?', 'Measure on the actual hardware cohort. Deterministic evidence can remain useful, but slow generation may reduce adoption. Compare a narrower task or managed deployment only with buyer demand and a new cost/privacy design.', 'No unsupported minimum-RAM guarantee.')]),
('Competition and differentiation',[
('Why would anyone choose this over Copilot or another incumbent?', 'That is unproven. The proposed wedge is a focused local repository-understanding workflow with inspectable evidence and conservative freshness handling. Test the same tasks against the incumbent instead of claiming general superiority.', 'Competitive bake-off and explicit loss criteria.'),
('Is local processing unique?', 'No. Open-source/self-hosted alternatives exist. Locality is a requirement for some users, not a sufficient moat; quality, installation effort and task fit must carry the buying case.', 'Competitor sheets: Continue and Tabby.'),
('What stops a large vendor copying the feature?', 'Nothing about generic RAG, citations or local execution prevents copying. Defensibility would need accumulated evaluation quality, language expertise, integrations and customer trust. Those assets are still being built.', 'Separate aspiration from an existing moat.'),
('Should you build on an open-source alternative instead?', 'Possibly. Compare maintaining CodeMind with configuring or extending a mature alternative on the same task, security and license requirements. Continue only if the incremental value justifies ownership cost.', 'A build/configure/buy decision is a legitimate outcome.')]),
('Revenue and economics',[
('How will the business make money?', 'A supported local team subscription or paid pilot is a hypothesis. Test willingness to pay for installation, reliability and support before defining tiers. Current revenue and conversion are not established.', 'Avoid presenting the illustrative price as a launch price.'),
('If inference is local, what are your costs?', 'Engineering, releases, dependency/security maintenance, onboarding, support, model qualification and selling remain. Customers bear hardware and power costs. Local inference shifts cost rather than eliminating it.', 'Track support hours and total cost of ownership.'),
('How large is the opportunity?', 'Use a bottom-up model for eligible teams, seats and annual price, with sources and constraints. There is no verified TAM in this pack; a scenario is not a market fact or forecast.', 'BUSINESS 04 provides the formula and sensitivity.'),
('What metrics would make you stop investing?', 'Persistent critical wrong answers, no advantage in correct task completion, low recurring use, or buyers unwilling to fund the support burden. Pre-agree thresholds and revisit the segment rather than hiding failure behind installs.', 'Pilot gates must precede interpretation.')]),
('Roadmap and execution',[
('What do you build next?', 'First reconcile scope, qualify the deployed build and reduce setup friction. Then run a narrow pilot and fix demonstrated evidence/answer failures. Language expansion follows demand and qualification, not a feature-count target.', 'BUSINESS 05 dependency sequence.'),
('Why not add autonomous coding?', 'That changes risk, permissions, evaluation and competition, and is outside the current core promise. It should be an explicit product decision with its own acceptance criteria after the understanding workflow is validated.', 'README non-goals; not a covert roadmap commitment.'),
('What team do you need?', 'Functions are clearer than headcount today: release/runtime ownership, language/retrieval and evaluation, and customer development. Estimate effort from the chosen pilot and current maintainer capacity before proposing hiring numbers.', 'Do not invent staffing or burn-rate data.'),
('How long until it is ready?', 'A calendar date without a frozen scope and acceptance gates would be unreliable. The proposed six-week pilot is a learning structure, not a production promise. Release readiness depends on the measured gates.', 'Ask the board to agree exit criteria and resource ceiling.')]),
('Procurement, trust and board close',[
('Can we deploy it in a regulated organization?', 'Only after that organization reviews the exact build, data flow, dependencies and operational controls. This pack is not a compliance certification. Start with an approved bounded local pilot and explicit data handling.', 'Security review, deployment inventory and customer requirements.'),
('Who owns the code and are all licenses cleared?', 'The current inspection did not establish complete IP provenance or commercial distribution clearance. Package metadata is private and license/repository metadata needs review. Inventory project, dependency and model terms before shipping.', 'Treat this as a release gate, not a legal conclusion.'),
('What evidence do you want from this board?', 'Access to suitable design partners, agreement on the highest-value workflow, a review of pass/fail criteria, and sponsorship for the bounded qualification effort. Ask for a buyer introduction as well as technical feedback.', 'A concrete decision is better than a generic request for support.'),
('Give us the honest investment thesis in one sentence.', 'If a focused local assistant measurably reduces the time to correctly understand unfamiliar repository code, and teams will pay enough to support it, CodeMind can become a viable specialist product; both conditions still need external validation.', 'Close with the testable claim and next gate.')])]

counter=1
for title,rows in business_qs:
    blocks=[]
    for question,answer,proof in rows:
        blocks.append(Q(f'B{counter:02}',question,answer,proof)); counter+=1
    page(BUSINESS,title,blocks,'Business preparation scripts. Proposed positioning, metrics and actions are hypotheses, not verified traction.',f'BUSINESS Q&A {len(BUSINESS)-4:02}')

# Primary web sources. Entries are short by design; no pricing/market-share guesses.
WEB = [
('W01','GitHub Copilot repository indexing','https://docs.github.com/en/copilot/concepts/prompting-and-context/repository-indexing'),
('W02','Sourcegraph Cody documentation','https://sourcegraph.com/docs/cody'),
('W03','Sourcegraph plan-change notice, 25 June 2025','https://sourcegraph.com/blog/changes-to-cody-free-pro-and-enterprise-starter-plans'),
('W04','Cursor security page, updated 25 August 2026','https://cursor.com/security'),
('W05','Current search documentation reached from Cursor indexing URL','https://docs.grok.com/build/agents-window/agent/tools/search'),
('W06','Current context-awareness page reached from Windsurf docs','https://docs.devin.ai/desktop/context-awareness/overview'),
('W07','Augment Context Services overview','https://docs.augmentcode.com/context-services/overview'),
('W08','Continue repository and license','https://github.com/continuedev/continue'),
('W09','Continue offline configuration guide','https://docs.continue.dev/guides/running-continue-without-internet'),
('W10','Continue codebase-awareness guide','https://docs.continue.dev/guides/codebase-documentation-awareness'),
('W11','Tabby project repository','https://github.com/TabbyML/tabby'),
('W12','Tabby Answer Engine documentation','https://tabby.tabbyml.com/docs/administration/answer-engine/'),
('W13','Aider repository map','https://aider.chat/docs/repomap.html'),
('W14','Aider repository and license','https://github.com/Aider-AI/aider'),
('W15','Cline overview','https://docs.cline.bot/cline-overview'),
('W16','Cline repository and license','https://github.com/cline/cline'),
('W17','OpenGrok project and license','https://oracle.github.io/opengrok/'),
('W18','OpenAI Codex product overview','https://openai.com/codex/'),
('W19','Anthropic Claude Code overview','https://code.claude.com/docs/en/overview'),
]

page(COMPETITORS,'Competitive map: twelve relevant alternatives',[
P('Research checked on <b>4 December 2026</b> using official documentation and repositories. These are substitutes for portions of CodeMind\'s workflow, not identical products. No head-to-head benchmark was run.'),
T(['Product / organization','Category','Most relevant comparison'],[
['GitHub Copilot / GitHub','Commercial coding assistant','Repository context integrated with an established developer platform. [W01]'],
['Sourcegraph Code Search + Cody','Commercial search / assistant','Cross-codebase context and enterprise-oriented code discovery. [W02,W03]'],
['Cursor (current linked docs: Grok Build)','Commercial agent/editor','Search-driven code exploration and broader agent workflow. [W04,W05]'],
['Windsurf docs -> Devin Desktop','Commercial editor/agent','RAG context, open-file context and remote repository options. [W06]'],
['Augment Code / Context Services','Commercial context / agent tooling','Semantic context services via MCP, SDK and connectors. [W07]'],
['Continue','Open-source configurable agent','Local-model/offline configuration and tool-based exploration. [W08-W10]'],
['Tabby / TabbyML','Open-source self-hosted assistant','Repository/documentation retrieval and Answer Engine. [W11,W12]'],
['Aider','Open-source terminal coding tool','A ranked repository map supplies structured editing context. [W13,W14]'],
['Cline','Open-source agent + commercial services','Editor/terminal agent with tools, model choice and governance offerings. [W15,W16]'],
['OpenGrok','Open-source search / cross-reference','Non-LLM source navigation and history baseline. [W17]']],[158,139,206]),
P('<b>Two broader agent alternatives:</b> OpenAI Codex and Anthropic Claude Code are compared on COMPETITION 07. They also compete for repository-understanding work and tool budgets. [W18,W19]'),
P('<b>Research caution:</b> some official URLs redirected to renamed documentation. The rows preserve both the familiar entry point and observed destination; they do not infer corporate ownership or transaction history. Recheck packaging and procurement terms before a live purchasing discussion.'),
P('Official feature claims are vendor descriptions, not independently measured quality. Open-source core availability does not mean every hosted or enterprise feature is free; licenses and model/provider terms must be reviewed separately.')
], 'Primary-source register W01-W19 on the final two competitor sheets. No numeric price or market-share ranking is asserted.', 'COMPETITION 01')

page(COMPETITORS,'Commercial comparison: repository understanding',[
H('GitHub Copilot [W01]'),
P('<b>Verified offering:</b> repository indexing supports context-aware questions about structure and logic. Official documentation also describes semantic indexing for non-GitHub repositories, with upload and organization-policy implications.'),
P('<b>Strategic implication:</b> CodeMind cannot differentiate merely by “chat with your repository.” Compare the exact local-data requirement, answer support, task completion and rollout burden. Do not claim Copilot cannot understand repositories or that CodeMind is categorically more private.'),
H('Sourcegraph Code Search and Cody [W02,W03]'),
P('<b>Verified offering:</b> Cody draws context through Sourcegraph search across local/remote codebases. A June 2025 official notice discontinued Cody Free and Pro and removed Cody from Enterprise Starter from 23 July 2025, while retaining Cody Enterprise.'),
P('<b>Strategic implication:</b> a serious comparison for code discovery and enterprise context. Do not use old Cody Free/Pro prices or assume the whole Sourcegraph offering is open source. Ask which specific edition/deployment the buyer evaluates.'),
H('Augment Context Services [W07]'),
P('<b>Verified offering:</b> semantic context is exposed through MCP, TypeScript/Python SDKs and connectors. The documentation includes indexing local directories or other sources for agents and applications.'),
P('<b>Strategic implication:</b> context can itself be a platform capability. CodeMind could remain a narrow editor product or later expose evidence services, but the latter adds a different product and support surface. No quality advantage is established.'),
H('Questions for a fair comparison'),
P('Can the same source-sensitive task be completed correctly? How is unsupported evidence handled? What data must leave the endpoint? What setup and governance does the selected plan require? What is the total cost at the buyer\'s usage level? Answer from a trial and contract, not a marketing chart.')
], 'W01: GitHub Docs. W02-W03: Sourcegraph official docs/notice. W07: Augment official docs. Analysis paragraphs are our inference.', 'COMPETITION 02')

page(COMPETITORS,'Commercial comparison: editor and agent substitutes',[
H('Cursor and its current documentation destinations [W04,W05]'),
P('<b>Verified observation:</b> the Cursor codebase-indexing documentation URL resolved during research to Grok Build search documentation. That page describes local Instant Grep indexing, no code/path upload for building that search index, and possible source inclusion in model requests when a match is opened.'),
P('The separate Cursor security page describes Privacy Mode, enterprise administration and third-party assurance. These are vendor claims and require customer review. Privacy Mode must not be described as equivalent to all processing occurring offline.'),
P('<b>Strategic implication:</b> do not build a competitive story on an outdated claim that every competitor uploads embeddings. Compare current deployed behavior and terms. CodeMind\'s hypothesis is a narrower evidence-first local explanation workflow, not superiority over the full agent product.'),
H('Windsurf entry point / Devin Desktop documentation [W06]'),
P('<b>Verified observation:</b> the Windsurf context-awareness URL resolved to Devin Desktop documentation. It describes an indexed codebase, open-file context, context pinning and plan-dependent remote repository context.'),
P('<b>Strategic implication:</b> a local repository plus relevant-context retrieval is already a competitive expectation. CodeMind must prove the value of its particular evidence validation and user experience. Avoid comparing products from old screenshots or assuming equal features across plans.'),
H('Branding and source integrity'),
P('This report uses the observed official pages as capability evidence and explicitly records the redirects. It makes no corporate-acquisition assertion. For the board meeting, re-open the cited pages and use the product name that the official site presents then.'),
H('Do not use a fabricated feature scorecard'),
P('An unchecked feature is “not verified in this research,” not “absent.” Source freshness, graph depth, claim verification and local processing can have implementation-specific meanings. Compare the output and operating contract on the same test set.')
], 'W04-W06; original entry URLs: cursor.com/docs/context/codebase-indexing and docs.windsurf.com/context-awareness/overview. Checked 4 Dec 2026.', 'COMPETITION 03')

page(COMPETITORS,'Open-source comparison: direct local alternatives',[
H('Continue [W08-W10]'),
P('<b>Verified offering:</b> an Apache-2.0 open-source coding agent. Its offline guide configures local models and disables anonymous telemetry. Current codebase-awareness documentation describes agent tools for exploring files/searching code and marks the older @Codebase reference as deprecated.'),
P('<b>Implication:</b> local operation and configurable models are not unique to CodeMind. A fair test is the exact onboarding/understanding task with an appropriate Continue configuration, including setup and supported evidence quality. Do not describe historical embedding architecture as its only current approach.'),
H('Tabby [W11,W12]'),
P('<b>Verified offering:</b> an open-source self-hosted coding assistant. Its Answer Engine retrieves repository and documentation context from an index and has conversation/thread sharing behavior.'),
P('<b>Implication:</b> this is a close alternative for private repository Q&A. Compare deployment responsibility, hardware, answer quality, evidence navigation and team workflow. The project\'s open-source status does not by itself settle every model or commercial feature license.'),
H('Build versus configure'),
P('If a configured alternative meets the pilot needs with less maintenance, that is a strong business outcome and a challenge to CodeMind\'s independent product case. The justification for owning CodeMind must be measurable incremental value, control over a required workflow or a supportable integration advantage.'),
H('Suggested same-machine trial'),
P('Use the same repository version, task set, allowed source scope and hardware. Record models and configurations. Run both cold and warm states, disclose setup time, blind answer scoring where practical, and score wrong confident statements more severely than a clear limitation.')
], 'W08-W12. Feature descriptions are primary-source facts; differentiation and trial design are analysis.', 'COMPETITION 04')

page(COMPETITORS,'Open-source comparison: adjacent substitutes',[
H('Aider [W13,W14]'),
P('<b>Verified offering:</b> Apache-2.0 terminal pair programming. Its repository map includes key files/symbols and uses graph ranking to select context within a token budget.'),
P('<b>Implication:</b> strong comparator for repository-context engineering, even though its main job includes editing. A repository map is not the same claim as CodeMind\'s validated static impact evidence. Compare the requested task rather than architecture labels.'),
H('Cline [W15,W16]'),
P('<b>Verified offering:</b> Apache-2.0 agent core with editor/terminal interfaces, file/command/browser tools and model access choices. Official documentation also lists enterprise identity, policy and observability capabilities.'),
P('<b>Implication:</b> competes for the developer\'s attention and tool budget with a broader action workflow. CodeMind\'s narrower read-and-explain scope must earn preference through reliability, low setup burden and task utility, rather than feature count.'),
H('OpenGrok [W17]'),
P('<b>Verified offering:</b> Java-based source search and cross-reference navigation, including version-control history support; the project states CDDL licensing.'),
P('<b>Implication:</b> an important non-generative baseline. If a developer can reach the correct conclusion faster through source navigation, adding an LLM did not create value for that task. Test both known-identifier searches and conceptual questions.'),
H('The strongest competitor may be the existing workflow'),
P('Editor search, language-server navigation, a maintained README and a knowledgeable teammate have low switching cost. The product has to reduce total effort to a correct answer after setup, waiting and verification. “More AI” is not a purchase reason.')
], 'W13-W17. No claim is made that these alternatives lack capabilities not covered by the cited pages.', 'COMPETITION 05')

page(COMPETITORS,'A defensible competitive decision sheet',[
T(['Criterion','What to record','How to decide'],[
['Correctness / completeness','Blind supported-claim and condition scoring; task success; critical errors.','Do not accept attractive prose as a win.'],
['Evidence / freshness','Open exact source; mutate a saved file; test stale-source handling.','Reproducible current evidence is a candidate differentiator, not assumed uniqueness.'],
['Language depth','Separate ingestion, syntax, bindings and behavioral explanation.','Compare the languages the buyer actually uses.'],
['Privacy / deployment','Exact data destinations, model provider, telemetry, package downloads, plan terms.','Compare deployable configurations, not slogans.'],
['Time and hardware','Setup time, first evidence, uncached final-answer p50/p95, RAM and disk.','Include review/correction time and hardware burden.'],
['Commercial fit','Current quote, support, integrations, policy controls and migration effort.','Use customer-specific total cost; no stale public-price assumptions.']],[124,216,163]),
H('Possible outcomes'),
P('<b>Build:</b> CodeMind wins a narrow important task and the support cost is viable. <b>Configure/extend:</b> an open-source tool already covers most needs. <b>Buy:</b> an incumbent meets governance and workflow requirements. <b>Stop or narrow:</b> no meaningful utility or willingness to pay appears.'),
H('Candidate positioning, explicitly unproven'),
P('“A local repository-understanding assistant that makes its source evidence and freshness visible.” The candidate advantage is the complete workflow: retrieval quality, provenance, cautious answers and editor navigation. Prove it against the buyer\'s real alternative; generic RAG, citations and local models are not unique.'),
P('We did not collect market-share estimates, star-based quality rankings, customer counts or numerical competitor prices. Such figures are volatile and do not settle product suitability. Primary links follow so you can recheck features and editions before presenting.')
], 'Analytical comparison framework based on W01-W17; no product was installed or benchmarked against CodeMind during this task.', 'COMPETITION 06')

page(COMPETITORS,'Broader agent alternatives: Codex and Claude Code',[
H('OpenAI Codex [W18]'),
P('<b>Verified offering:</b> the official product page describes coding work across editor, terminal and ChatGPT surfaces, cloud task execution, code review and integrations. It is a broader engineering agent rather than a repository-Q&A-only product.'),
P('<b>Implication:</b> CodeMind must justify a dedicated understanding workflow when a buyer already has access to a general coding agent. Compare read-only investigation tasks with controlled source scope and score evidence support and review effort. Do not infer offline processing, license terms or architectural details from interface availability.'),
H('Anthropic Claude Code [W19]'),
P('<b>Verified offering:</b> official documentation describes an agent that reads repositories, edits files, executes commands and integrates with development tools across terminal, IDE, desktop and browser surfaces.'),
P('<b>Implication:</b> repository exploration through tools is a real substitute for pre-indexed Q&A. Test whether CodeMind\'s bounded operations, freshness behavior and navigation create a useful advantage on the selected task. Broad agent capability does not automatically win every task, but a narrower feature set is not automatically better either.'),
H('A fair evaluation protocol'),
P('Specify a read-only task and the allowed repository version. Record the product version, model, policy, external access and configuration. Judge the final answer against a source-authored rubric, with total time including human verification. Record setup friction and recurring cost without assuming plan equivalence.'),
P('No market-share estimate, independent quality ranking or pricing comparison is inferred from these product pages. Use the buyer\'s actual subscription and deployment requirements when evaluating alternatives.')
], 'W18: OpenAI official Codex page. W19: Anthropic official Claude Code docs. Strategic implications are analysis.', 'COMPETITION 07')

for i in range(0,len(WEB),10):
    page(COMPETITORS,'Primary-source research register',[
        P('All sources below were opened or returned by official-site search on 4 December 2026. Product claims are attributed to the source; business conclusions in preceding sheets are analysis.'),
        *[('web',code,title,url) for code,title,url in WEB[i:i+10]],
        P('Refresh these pages before an external meeting. A changed product name, plan or feature may require an updated comparison. This pack deliberately avoids carrying forward discontinued Cody plans or unverified feature-absence claims.')
    ], 'Access date: 4 December 2026. Source selection: official product docs and official open-source repositories.',f'RESEARCH {i//10+1:02}')

# 14-slide presentation. Speaker cues are included on each slide.
SLIDES.extend([
dict(title='CodeMind', subtitle='Evidence-backed understanding of a developer\'s repository', points=['Local VS Code assistant for finding and explaining saved source code.','Repository retrieval + supported static relationships + bounded local generation.','Board review | 4 December 2026'], cue='Opening, 45s: We have a working local engineering prototype. Today I will separate implemented behavior, qualification evidence and the business assumptions we still need to test.', tag='01 / THE PROPOSITION'),
dict(title='The problem is reaching a correct answer', subtitle='Where does this behavior live, how is it connected, and what supports the explanation?', points=['Onboarding and maintenance require locating source, tracing relationships and checking conditions.','Current baseline: editor search, language navigation, documentation and senior-engineer help.','Our hypothesis: reduce total time to a correct, verifiable answer.'], cue='1 min: Do not quote an invented productivity percentage. Explain one concrete onboarding question and the source evidence a maintainer needs.', tag='02 / USER PROBLEM'),
dict(title='Define the product boundary', subtitle='A focused read-and-explain workflow', points=['Index saved repository files and answer with navigable file/line evidence.','Use exact, keyword, semantic and available structural signals.','Local operation; no current promise of autonomous edits or enterprise collaboration.'], cue='1 min: Name the initial user as a VS Code developer in a JS/TS repository. Python retrieval exists, but the modern resolved graph is JS/TS.', tag='03 / CURRENT SCOPE'),
dict(title='The current architecture', subtitle='Follow the source from the editor to the answer', diagram='D1', cue='2 min: Walk left to right. The Python engine owns retrieval and validation. SQLite/FAISS and the model are local. Explain the separate Node checker subprocess and legacy paths only if asked.', tag='04 / SYSTEM CONNECTIONS'),
dict(title='One consistent knowledge generation', subtitle='Stage, validate, publish; readers pin one snapshot', diagram='D2', cue='1.5 min: Explain why an atomic pointer prevents mixing independently published graph and vector versions. Incremental reuse still has copying and hashing costs.', tag='05 / INDEXING'),
dict(title='How an answer becomes publishable', subtitle='Retrieval is followed by evidence and freshness checks', diagram='D3', cue='2 min: Show deterministic/cache/model branches. Progress and verified source locations can appear early; final generated prose waits for validation. Quotes are not proof of entailment.', tag='06 / ANSWER GENERATION'),
dict(title='What is and is not supported', subtitle='Language indexing is different from graph understanding', points=['JS/TS: syntax plus checker-bound static relationships.','Python: AST-aware chunks and selected source analysis; no general modern resolved caller graph.','Other configured text languages: retrieval coverage, not equal behavioral qualification.','Unsaved buffers, dynamic behavior and unsupported files remain explicit limits.'], cue='1 min: Proactively acknowledge the README/runtime discrepancy. Show the capability matrix rather than defending an outdated claim.', tag='07 / COVERAGE'),
dict(title='A five-minute demonstration', subtitle='Use a frozen, dedicated repository and the matching installed build', points=['1. Select repository; show fresh snapshot and a known implementation lookup.','2. Open the citation; ask one condition-sensitive explanation.','3. Trace one supported JS/TS relationship; ask an unambiguous follow-up.','4. Save a controlled edit; show stale/refresh behavior; demonstrate a clear limitation.'], cue='5 min: Reserve time for model latency. Rehearse every query. If the live flow fails, explain the failure and use a clearly labelled recording; do not invent a successful run.', tag='08 / LIVE DEMO PLAN'),
dict(title='Evidence with its boundaries', subtitle='Passing regressions is different from broad answer accuracy', points=['{{TEST_RESULTS_SHORT}}','Recorded real-model examples include useful answers and safe fallbacks.','Historical timings span milliseconds for an exact cache hit to tens of seconds for novel answers.','No general accuracy percentage, production p95 or customer ROI is established.'], cue='1.5 min: State test date/build. Historical model timings are diagnostic cohorts, not fresh measurements or a service-level promise. Installed-editor behavior still needs rehearsal.', tag='09 / VALIDATION'),
dict(title='The risk that matters most', subtitle='A real quote can still support a wrong inference', points=['Source hashes, ranges and quote checks improve traceability.','They do not prove condition completeness, semantic entailment or runtime success.','Next gate: independent source-authored questions, critical-error tracking and calibrated refusal.'], cue='1 min: Acknowledge this directly. Then explain how the next evaluation is designed to catch the failure rather than hiding it behind citations.', tag='10 / RELIABILITY'),
dict(title='A narrow first audience', subtitle='Proposed design partners, not claimed traction', points=['Small VS Code-based JS/TS teams with recurring onboarding or maintenance questions.','Developer is the user; tech lead is the champion; manager is the likely budget owner.','Barriers: setup, trust, hardware/latency, language expectations and absent buyer evidence.'], cue='1 min: Explain why broad enterprise selling is premature. The immediate goal is to establish a repeatable useful workflow and a buyer.', tag='11 / BUSINESS FIT'),
dict(title='We compete with real alternatives', subtitle='Repository context and local models already exist elsewhere', points=['Direct comparisons: Copilot, Sourcegraph, Continue, Tabby and Augment context services.','Adjacent substitutes: editor agents, Aider, Cline and OpenGrok.','The test: same tasks, same source, disclosed configuration, blind quality scoring and total effort.','Locality and RAG are requirements or ingredients; neither alone is a moat.'], cue='1 min: Refer to the researched competitor sheets for current names, plans and sources. Do not claim superiority without a bake-off.', tag='12 / COMPETITION'),
dict(title='Prove the next step before expanding', subtitle='A proposed six-week design-partner pilot', points=['3-5 teams; frozen build; baseline tasks and >=100 held-out questions.','Measure supported claims, completeness, correct task time, repeat use and willingness to pay.','Improve packaging and evidence quality first; choose language expansion from demand.','Team/cloud features require a new security and operations design.'], cue='1.5 min: Thresholds are proposed in the business sheet. Agree them before the trial and include stop/narrow decisions when evidence is weak.', tag='13 / ROADMAP'),
dict(title='The board decision', subtitle='Support a bounded validation effort', points=['Introduce suitable design partners and prioritize one high-value workflow.','Agree technical and business exit gates plus an estimated resource ceiling.','Assign release, evaluation and customer-development ownership.','Advance only when correctness, utility and buyer demand are evidenced.'], cue='45s close: The thesis is conditional: if we reduce the effort to correctly understand code, and teams will pay enough to support it, we have a specialist product. Then invite technical and commercial challenges.', tag='14 / THE ASK'),
])
