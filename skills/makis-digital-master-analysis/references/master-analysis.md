# Master Analysis & Diagnostic Playbook (PHP)

## 1. Read-Only Reconnaissance Checklist

Collect these facts before forming any diagnosis:
1. **Runtime & Dependencies:** `composer.json`, `composer.lock`, PHP version target, framework (`laravel/framework`, Slim, Symfony, or plain PHP).
2. **Entry Points & Routing:** `public/index.php`, `routes/`, `config/routes.php`, or direct scripts in `htdocs/`.
3. **Persistence Layer:** migrations, schema SQL, PDO/Eloquent models, transaction boundaries, indexes.
4. **External Integrations:** payment gateways, webhooks, email/WhatsApp, AI SDKs, cron jobs.
5. **Safety Net:** existing tests (`tests/`), static analysis (`phpstan.neon`), CI workflows, backup/rollback setup.

## 2. End-to-End Critical Flow Map

Document any business-critical flow (checkout, signup, billing, report export, admin action) using this chain:

```text
[Trigger / HTTP Route]
   -> [Auth / CSRF / Input Validation]
   -> [Controller / Script]
   -> [Service / Domain Rules]
   -> [DB Reads / Writes / Transactions]
   -> [External API / Webhook / Queue]
   -> [Response / Side Effects / Logs]
```

At every hop, note:
- Exact `file:line`
- What can fail (invalid input, partial write, duplicate request, timeout)
- Whether automated test coverage exists today

## 3. Prioritization Matrix (Impact × Effort)

| Priority | Impact | Effort | Action |
|---|---|---|---|
| **P0 — Immediate** | Data loss, broken revenue, critical security flaw | Low–Medium | Block release; lock with regression test and patch first |
| **P1 — Next Sprint** | High operational risk, severe N+1 bottleneck, missing idempotency | Medium | Write spec + isolated test plan, deliver incrementally |
| **P2 — Planned** | Structural debt, tight coupling, missing typing/PHPStan | Medium–High | Strangler Fig / incremental refactor alongside feature work |
| **P3 — Backlog** | Cosmetic cleanup, minor refactor | Low–Medium | Touch only opportunistically when editing nearby code |

## 4. Reproducible Diagnostic Report Template

```markdown
# Technical Diagnostic — <System / Flow>

## 1. Executive Decision / Summary
- Current state in 2–3 sentences.
- Recommended decision (proceed, hold, isolate, refactor) and why.

## 2. Verified Evidence
| Check / File | Observed Fact | Exit Code / Ref |
|---|---|---|
| `composer.json` | PHP ^8.2, laravel/framework ^11 | `composer.json:12` |
| ... | ... | ... |

## 3. Flow Map & Root Causes
- Entry point -> logic -> persistence -> external boundary with `file:line`.

## 4. Prioritized Risks
1. **[P0]** ...
2. **[P1]** ...

## 5. Proposed Next Step (Smallest Safe Action)
- First regression/characterization test to write.
- Scope boundaries (what is in vs. out of scope).

## 6. Explicit Unknowns / Not Verified
- List everything not tested (live webhooks, production DB volume, external credentials).
```
