# December 2026 — Make it resumable, then make it useful

Research window: November 1–30, reviewed December 3. Core budget: **5 hours**. No new subscriptions or infrastructure migration.

## Continuity
Main now contains August–November, so no stacked PR is needed. All four monthly notes still leave exercise execution unconfirmed; root progress independently credits existing GX10 serving and portable home-server agent configuration. Carry forward only November's document intake, in a smaller, executable form. Defer the other unconfirmed exercises rather than assigning them again. Do not rebuild the inference gateway or install another coding harness.

## Four ideas worth learning
1. **Durable state is not a chat transcript.** Google's November 5 Agent Substrate 1.0 announcement separates session state from compute, with isolated workers and identity-aware gateways. The reported sub-500ms restore is a vendor result at fleet scale, not a home-lab target. Copy the separation of state and execution with a tiny SQLite job ledger, not Kubernetes.
2. **Test a workflow, not a leaderboard.** The public c0ze agent evaluation ran 34 model/harness entries on 13 tasks through November 19 with blind grading. It is a practitioner experiment, not a controlled universal ranking. Copy fixed inputs and a fixed rubric; compare manual, local and hosted routes on your own task.
3. **Bound the repair loop.** A November 18 practitioner digest of Claude Code verification describes diff-triggered checks, property/differential tests and a three-attempt escalation rule. November 24 Claude Ship coverage shows PR repair becoming a product feature, but Team/Enterprise access is not needed to reproduce the principle. Use one coding agent to add an idempotency test, with a human-owned oracle and at most three attempts. Do not enable auto-approval.
4. **Use search before generation.** Bonfire Systems' November 4 practitioner write-up proposes comparing bounded document reads with retrieval on grounding, latency and cost. Treat this as a method, not a proven universal speedup. For a small personal library, exact source excerpts and explicit abstention beat an elaborate RAG deployment until measured otherwise.

Sources and reading goals: [resources](resources.md).

## Real leverage
Use a weekly reading inbox of your own notes or permitted excerpts. A deterministic process identifies duplicates, a local model proposes a topic and next action, and you review a short queue instead of rereading everything. Measure human minutes and corrections on the same five inputs manually and with AI. If no gain, keep the deterministic index and drop the model. For coding, apply the same fixed-oracle discipline to a real small bug. For home-lab, restore the ledger from backup before considering scheduled deployment.

## Practice
- [1. Resumable reading inbox](exercises/01-inbox.md) — 120 min. Carry-forward of document intake; starter is executable without a model.
- [2. Coding-agent failure and repair loop](exercises/02-repair.md) — 75 min. One bounded change, not a new orchestration platform.
- [3. Backup and restore](exercises/03-restore.md) — 45 min. Restore the same workflow on another host or temporary directory.

Focused coding skill: preserve an independent acceptance oracle while an agent repairs an implementation. General agent pattern: ingest → deduplicate → propose → validate → checkpoint → human review. DevOps improvement: versioned input contract, transactional state, repeatable restore. Home-lab target: a local reading inbox, not a full media stack.

## Schedule
Friday: 60 min reading + 120 min exercise 1. Saturday: 75 min exercise 2 + 45 min exercise 3. Total 300 min. Optional 30 min: compare GX10 and 3090 endpoints using the same model revision if available.

## Done when
- [ ] Five permitted/synthetic inputs processed; repeat run creates no duplicate rows.
- [ ] Interrupted run resumes; invalid or missing model evidence leaves a pending item.
- [ ] Manual vs assisted human minutes and corrections recorded; no savings assumed.
- [ ] Agent change passes prewritten tests within three attempts or is escalated.
- [ ] Restored database produces identical reviewed results.
- [ ] [Progress](notes/progress.md) links to actual evidence; no private documents committed.

## Skip
New model downloads just for rankings, multi-agent swarms, Kubernetes agent fleets, paid PR automation, vector databases for five documents, and autonomous archive/delete actions. Use existing GX10 gateway, Claude Pro/Codex/Copilot for coding, and RTX 3090 only if already serving a model. Consumer chat subscriptions do not imply API credits.
