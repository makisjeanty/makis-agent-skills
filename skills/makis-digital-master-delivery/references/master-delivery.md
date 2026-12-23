# Master Delivery Playbook (PHP End-to-End Execution)

## 1. Scope & Contract Lock (Before Writing Code)

Answer these five questions before editing the first file:
1. **Goal:** What observable user or system behavior changes?
2. **In scope / Out of scope:** What explicitly stays untouched?
3. **Contracts to preserve:** Which URLs, HTTP status codes, JSON envelopes, DB columns, or CLI commands must remain backward compatible?
4. **Verification proof:** Which exact command(s) and assertions will prove success?
5. **Rollback path:** If production misbehaves 5 minutes after deploy, how do we revert cleanly?

## 2. Incremental Slice Strategy (PHP Layouts)

| Layout | Safe slice sequence |
|---|---|
| **Laravel (`app/`)** | Migration (additive) -> Model/Policy/FormRequest -> Action/Service + unit tests -> Controller/Route + feature tests -> Release checklist |
| **Modular PHP (`src/`)** | Characterization/baseline test -> Repository/Service extraction -> Controller wiring + security checks -> Full suite + diff review |
| **Legacy PHP (`htdocs/`)** | Snapshot/characterization test on isolated copy -> Strangler wrapper or extracted helper -> Route/script switch -> Regression + rollback check |

## 3. PHP Production Release & Rollback Checklist

### Pre-deploy
- [ ] All targeted unit, integration, and security negative-path tests pass (non-zero tests executed).
- [ ] `php -l` clean on all modified PHP files; static analysis (`phpstan`) clean if configured.
- [ ] `composer audit` checked; `composer.lock` in sync.
- [ ] New environment variables documented as empty placeholders in `.env.example`; zero secrets in `git diff`.
- [ ] Database migrations are backward compatible (expand-and-contract for column drops/renames).
- [ ] No `.bak`, `.old`, `.tmp`, `dd()`, `var_dump()`, or debug flags left in code.

### Deploy & Post-deploy
- [ ] Optimize autoloader (`composer dump-autoload --optimize --no-dev` in production build).
- [ ] Clear/rebuild framework caches (Laravel: `config:cache`, `route:cache`, `view:cache`) and reset OPcache / reload PHP-FPM.
- [ ] Run post-deploy smoke checks (health endpoint, login/read flow, error log tail).
- [ ] Verify rollback artifact (previous release tag/commit + DB backup before migration).

## 4. Delivery Handoff Template

```markdown
## Delivery Summary — <Feature / Fix>

### What Changed
- Concise list of modified/created files and behavioral impact.

### Contracts Preserved
- Confirmed unchanged routes, payloads, and DB compatibility.

### Verification Evidence
- Command(s) executed:
- Key output (counts/assertions):
- Exit code:
- Limitations / not verified:

### Release & Rollback Notes
- Required env vars / migrations / cache resets.
- Exact rollback procedure.
```
