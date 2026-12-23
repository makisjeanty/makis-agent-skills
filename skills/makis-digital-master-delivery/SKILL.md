---
name: makis-digital-master-delivery
description: Master end-to-end delivery skill for PHP systems (PHP 8.x modular src/, Laravel app/, and legacy htdocs/). Coordinates requirements-to-release execution with small reversible slices, contract preservation, verification loops, release/rollback readiness, and structured handoff with empirical evidence.
license: MIT
metadata:
  maintainer: JEANMAKISJEANTY
  version: "1.0.0"
  scope: project-and-global
  environment: Designed for Codex and Agent Skills-compatible coding agents delivering features, refactors, integrations, and safe production releases in PHP.
---

# Makis Digital Master Delivery

Use this master skill to **execute and ship PHP software predictably** — turning an approved goal or spec into clean, tested, reversible production changes without regressions or broken contracts.

## Knowledge loading

- Read `references/knowledge/architecture-current.md` before choosing target directories and module boundaries.
- Read `references/knowledge/crud-projects-pattern.md` when delivering or refactoring CRUD/API modules.
- Read `references/knowledge/decisions.md` and `references/knowledge/security-baseline.md` before writing production code.

## Coordinated specialized skills

- `$makis-digital-agent-central` — multi-skill decomposition and orchestration.
- `$makis-digital-dev-rules` — core PHP engineering standards and delivery rules.
- `$makis-digital-specs` — concrete acceptance criteria and scope boundaries before coding.
- `$makis-digital-crud-refactor`, `$makis-digital-api-patterns`, `$makis-digital-frontend-patterns`, `$makis-digital-database-patterns`, `$makis-digital-ai-integration` — domain implementation patterns.
- `$makis-digital-deployment` — build, release checklist, health checks, environment config, and rollback plan.
- `$makis-digital-master-testing`, `$makis-digital-master-security`, `$makis-digital-verification-loop` — mandatory pre-close verification gates.

## Workflow

1. **Lock Scope & Acceptance Criteria** — confirm what is **in scope**, what is **out of scope**, existing contracts to preserve (routes, API payloads, DB columns), and the definition of done.
2. **Slice into Safe Incremental Steps** — break the work into small, independently verifiable slices (schema/migration -> service/repository -> controller/view -> tests -> release check). Never combine an unrelated cleanup with a risky production fix.
3. **Implement Cleanly for the Active PHP Layout** — keep controllers thin, business rules in Services/Actions, persistence in Repositories/Models, and views escaped. Prefer `declare(strict_types=1);` in new PHP 8.x files.
4. **Harden & Test Every Slice** — run targeted unit/integration tests, negative security checks, and static checks (`php -l`, PHPStan if present) before moving to the next slice.
5. **Verify Release Readiness** — confirm reversible migrations, `.env.example` updated (never `.env` committed), `composer dump-autoload --optimize`, OPcache/cache refresh plan, health check endpoint, and concrete rollback steps.
6. **Run Final Verification Loop** — inspect `git status` and `git diff`, confirm zero temporary/backup files (`.bak`, `.tmp`), zero debug dumps, and all relevant tests green.
7. **Deliver Clear Handoff & Capture Decisions** — summarize what changed, exact commands/outputs/exit codes, residual risks/limitations, and record lasting architectural decisions in `$makis-digital-memory`.

## Rules

- Never remove or break existing routes, endpoints, payloads, or user flows without explicit approval.
- Never bundle unrequested refactors into a targeted bugfix or release commit.
- Never declare a deliverable "done" or "ready for production" without running real verification commands and presenting exact output + exit code.
- Always maintain a documented rollback path before deploying schema, config, or payment/auth changes.
- Keep Git history clean with atomic semantic commits (`feat:`, `fix:`, `refactor:`, `test:`, `docs:`, `chore:`).

## Gotchas

- **Irreversible migrations in production:** dropping or renaming columns in the same deploy as code changes breaks zero-downtime rollbacks; use expand-and-contract migrations.
- **OPcache & Laravel config/route cache drift:** deploying new PHP code without resetting OPcache or refreshing caches (`config:cache`, `route:cache`) serves stale behavior.
- **Missing `.env` keys in staging/prod:** adding a new env variable in code without documenting it in `.env.example` and validating startup defaults causes runtime 500s after deploy.
- **Skipping smoke checks after deploy:** unit tests passing locally do not prove web server rewrite rules, PHP extensions, file permissions, or live HTTPS webhooks work.

## References

- Read [references/master-delivery.md](references/master-delivery.md) for the PHP slice-planning guide, production release & rollback checklist, and delivery handoff template.
