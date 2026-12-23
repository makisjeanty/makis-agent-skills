# Master Testing Playbook (PHP 8.x, Laravel & Legacy)

## 1. Practical PHP Test Pyramid

| Layer | Target | Speed | Tools | What it proves |
|---|---|---|---|---|
| **Static & Syntax Gate** | Types, dead code, null safety, syntax | Seconds | `php -l`, PHPStan / Psalm, Pint | Catches type mismatches and broken signatures before runtime |
| **Unit Tests** | Pure services, calculators, validators, DTOs, policies | Milliseconds | PHPUnit / Pest | Business invariants and edge cases with zero I/O |
| **Integration / Feature Tests** | HTTP routes, controllers, FormRequests, repositories, SQL/Eloquent, webhook handlers | Seconds | PHPUnit / Pest + isolated SQLite/MySQL | Real routing, middleware, serialization, SQL queries, transactions |
| **Characterization Tests (Legacy)** | Existing `htdocs/` or tightly coupled modules | Seconds | PHP CLI / HTTP local test server + temp DB | Locks observable behavior before refactoring |
| **Contract / Smoke Tests** | Critical end-to-end flows (checkout, login, exports) | Seconds | Browser/CLI smoke against staging or isolated copy | Confirms rendered DOM, assets, and critical paths |

## 2. Legacy PHP Characterization Workflow

When touching untested legacy PHP code:
1. Run `php -l` on touched files to confirm baseline syntax health.
2. Identify the exact inputs (`$_GET`, `$_POST`, headers, DB rows) and outputs (HTTP status, JSON/HTML, DB mutations).
3. Create an isolated copy of the schema/database (never production).
4. Write 2–5 characterization tests capturing current behavior (happy path + key failure case).
5. Run them and verify they pass on untouched code.
6. Only then extract services/repositories incrementally, re-running tests after each small step.

## 3. Standard PHP Quality Gate Commands

Run only what the target project supports (check `composer.json` first):

```bash
# 1. Syntax check on changed PHP files
php -l path/to/File.php

# 2. Static analysis (if installed)
vendor/bin/phpstan analyse

# 3. Unit / Feature suite (PHPUnit, Pest, or Laravel Artisan)
vendor/bin/phpunit
# or
vendor/bin/pest
# or
php artisan test

# 4. Dependency security audit
composer audit
```

## 4. Mandatory Test Case Matrix for Any Feature or Bugfix

- [ ] **Happy path:** valid input produces expected response AND persisted state.
- [ ] **Validation errors:** missing required fields, wrong types, boundary lengths -> HTTP `422`/`400`, zero unwanted DB writes.
- [ ] **Auth & authorization:** unauthenticated -> `401`/redirect; wrong user or role -> `403`.
- [ ] **State protection:** missing/invalid CSRF token or invalid webhook HMAC -> rejected without state mutation.
- [ ] **Idempotency / replay:** repeating the same webhook or submission does not duplicate orders, charges, or records.
- [ ] **External dependency failure:** timeout, HTTP 500, or malformed JSON from third-party API fails gracefully with safe error message and log context.

## 5. Evidence Reporting Standard

Every completion claim must include:
- Exact command(s) executed
- Key stdout/stderr output (including test & assertion counts)
- Exit code
- Artifacts / DB state / files verified
- Explicit limitations (what was mocked, what still requires staging/sandbox homologation)
