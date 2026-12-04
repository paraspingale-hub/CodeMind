# Answer reliability implementation plan

Priority: source-grounded accuracy, then useful conversation context, then honest file coverage and safe reuse. Preserve source validation, local operation and open-panel-only context. Do not treat a quoted source as proof of arbitrary prose. Do not invent graph edges or reuse merely similar answers.

## Phase 1 — consistent answer grounding
Dependencies: existing snapshot/evidence checks.
Tasks: route generated explanations through the same claim/quote contract regardless of wording; prevent configuration-only evidence from implying implementation; strengthen branch-specific instructions; invalidate prior cached drafts via prompt version.
Acceptance: real JSON-value, comparison and TypeScript failure-path questions give supported answers or explicit insufficient evidence; focused regression passes. Quote matching remains a limited check, not a proof of entailment.

## Phase 2 — coherent bounded context
Dependencies: phase 1.
Tasks: share follow-up recognition between normal/hybrid chat; recognize natural continuations; keep latest complete question/answer labels within one budget; retain recent summary topics rather than a saturated prefix; expose truncation; preserve source freshness and session isolation.
Acceptance: real direct and implicit follow-ups stay on the correct target; long-turn buffer preserves latest topic; closed/stale sessions cannot reuse old evidence. Keep 8192 model context and eight-turn storage limits.

## Phase 3 — retrieval and capability correctness
Dependencies: phases 1–2.
Tasks: align filename parsing with indexed extensions without prefix matches; explain graph coverage honestly; preserve refusal for unsupported structure; verify Python/TS/Java/config cases. Do not add an unqualified cross-language graph implementation.
Acceptance: filename planner preserves .cs/.html/.cpp; real language questions distinguish text reasoning from structural coverage; no fabricated relationships.

## Phase 4 — safe caching and final qualification
Dependencies: phases 1–3.
Tasks: verify exact repeats and changed-source invalidation; keep similar-query reuse conservative; run backend and extension checks; retain real questions, full responses, timings, model/cache diagnostics and phase reports locally.
Acceptance: exact hit skips inference; paraphrases remain independently grounded; changes invalidate old answers; focused/full regressions and live checks are reported separately. Persistent repeated-question history and Python graph expansion require separate implementation qualification and must not be claimed complete.

## Execution status
All four bounded implementation phases completed and verified. Final backend regression: 598 passed, 789 subtests. Extension compilation and offline suite: 51 passed. Per-phase outcomes and remaining capability/qualification gates are recorded in ANSWER_RELIABILITY_RESULTS.md. No deployment/restart of the user's active editor/backend is implied by isolated validation.
