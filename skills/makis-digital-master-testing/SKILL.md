---
name: makis-digital-master-testing
description: Master testing and quality engineering skill for PHP ecosystems (PHP 8.x, Laravel, and legacy codebases). Orchestrates characterization tests for legacy code, test-first bugfixing, PHPUnit/Pest unit and integration suites, static analysis (PHPStan/Psalm), isolated database testing, and strict empirical verification evidence.
license: MIT
metadata:
  maintainer: JEANMAKISJEANTY
  version: "1.0.0"
  scope: project-and-global
  environment: Designed for Codex and Agent Skills-compatible coding agents planning, writing, and executing automated PHP test suites and quality gates.
---

# Makis Digital Master Testing

Use this master skill to build **real engineering confidence in PHP codebases** — from untested legacy `htdocs/` scripts to modern Laravel/PHP 8.x services. Never declare code working based on reading alone.

## Knowledge loading

- Read `references/knowledge/architecture-current.md` to detect the active PHP test runner (`phpunit`, `pest`, `artisan test`, custom scripts) and project layout.
- Read `references/knowledge/crud-projects-pattern.md` when testing controllers, services, repositories, or forms.
- Read `references/knowledge/security-baseline.md` to include security failure paths in every test plan.

## Coordinated specialized skills

- `$makis-digital-testing-strategy` — deciding unit vs. integration vs. end-to-end scope.
- `$makis-digital-test-first-bugfix` — red-green-refactor workflow for bugs and regressions.
- `$makis-digital-verification-loop` — final build, lint, static analysis, test, and diff gate.
- `$makis-digital-master-security` — negative-path security assertions (auth, CSRF, IDOR, validation).

## Workflow

1. **Inventory Current Quality Gates** — inspect `composer.json` scripts, `phpunit.xml`, `phpstan.neon`, `tests/`, and database test configuration before writing tests.
2. **Choose the Right Test Mode:**
   - **Legacy code without tests:** write **characterization tests** first to lock current observable behavior before refactoring.
   - **Bugfix / regression:** write the narrowest **failing test** reproducing the exact defect first (confirm red), then patch (confirm green).
   - **New feature / refactor:** cover pure domain rules with fast unit tests and request/persistence boundaries with isolated integration/feature tests.
3. **Isolate Side Effects** — use a disposable test database (SQLite/isolated MySQL schema + transactions), fake/mock external HTTP/payment providers, and never write to production databases or trigger live charges/emails.
4. **Cover All Mandatory Paths** — happy path, boundary values, invalid input, unauthorized/forbidden access, external failure/timeout, and idempotency/duplicate events.
5. **Run Static & Dynamic Gates** — execute PHP syntax lint (`php -l`), static analysis (`phpstan`/`psalm` if configured), code style check (`pint`/`php-cs-fixer` if configured), and the test suite (`phpunit`/`pest`).
6. **Report Empirical Evidence** — capture exact command executed, raw stdout/stderr summary, exit code, verified artifacts, and explicit limitations/untested surfaces.

## Rules

- Exit code `0` alone is insufficient: confirm non-zero tests actually ran and passed (never accept `0 tests, 0 assertions`).
- Never silently skip or weaken an assertion to make a suite green.
- Never mask mocked/simulated providers as live external homologation — state explicitly what was mocked vs. tested against real services.
- Re-run the full relevant suite after every change following a failure.
- Prefer fast, deterministic tests (no dependence on wall-clock time, random order, or live external networks).

## Gotchas

- **Running tests against the real database:** verify `DB_CONNECTION` / `DB_DATABASE` in `phpunit.xml` or `.env.testing` before executing migrations or seeders.
- **Over-mocking repositories:** mocking everything hides broken SQL, missing columns, and Eloquent relation bugs; test persistence against an isolated real DB where practical.
- **Global state leakage in legacy PHP:** `$_POST`, `$_SESSION`, static caches, and `header()` calls bleed across tests unless isolated or run in separate processes.
- **False confidence from HTTP 200:** assert database state, payload schema, and side effects — not only status code.

## References

- Read [references/master-testing.md](references/master-testing.md) for the PHP test pyramid, characterization testing playbook, static analysis gate, and evidence checklist.
