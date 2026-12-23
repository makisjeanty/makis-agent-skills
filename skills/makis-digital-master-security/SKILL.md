---
name: makis-digital-master-security
description: Master defensive security skill for PHP ecosystems (PHP 8.x modular src/, Laravel app/, and legacy htdocs/). Orchestrates threat modeling, OWASP Top 10 auditing, authentication/authorization hardening, CSRF/XSS/SQLi/IDOR/webhook HMAC controls, dependency auditing, and negative-path security proof before closing changes.
license: MIT
metadata:
  maintainer: JEANMAKISJEANTY
  version: "1.0.0"
  scope: project-and-global
  environment: Designed for Codex and Agent Skills-compatible coding agents auditing and hardening PHP web apps, APIs, and legacy codebases.
---

# Makis Digital Master Security

Use this master skill as the authoritative entry point for **defensive security engineering in PHP** — whether auditing a legacy `htdocs/` app, hardening a Laravel `app/` backend, or reviewing a modular `src/` codebase before release.

## Knowledge loading

- Read `references/knowledge/architecture-current.md` to detect the active PHP layout (`src/`, `app/`, `htdocs/`) before inspecting entry points.
- Read `references/knowledge/security-baseline.md` for mandatory PHP security invariants.
- Read `references/knowledge/decisions.md` before changing auth, session, or middleware boundaries.

## Coordinated specialized skills

- `$makis-digital-security-review` — focused control checklists (CSRF, auth, validation, output escaping, uploads).
- `$makis-digital-error-handling` — safe failure modes without leaking stack traces, SQL, or secrets.
- `$makis-digital-dependency-management` — `composer audit` and vulnerable package remediation.
- `$makis-digital-logging-observability` — security audit trails without logging PII, tokens, or passwords.
- `$makis-digital-master-testing` — negative-path regression tests proving each fix holds.

## Workflow

1. **Detect & Map Attack Surface** — inspect `composer.json`, routes (`routes/`, `config/routes.php`, or `.php` scripts), auth guards, file uploads, webhooks, and outbound HTTP calls.
2. **Threat Model by Flow** — for each critical flow (login, checkout, admin CRUD, webhook, upload, API), identify trust boundaries, caller identity, privilege level, and mutable state.
3. **Audit Controls Systematically** — verify input validation, SQL parameterization, authN/authZ (including IDOR/BOLA), CSRF, output escaping by context, session/cookie flags, upload safety, HMAC webhook verification, and secret hygiene.
4. **Prioritize by Exploitability & Impact** — classify every finding as `CRITICAL`, `HIGH`, `MEDIUM`, or `LOW` with exact `file:line`, realistic attack path, and minimal safe fix.
5. **Patch Safely** — fix highest-risk exposures first without breaking legitimate behavior; enforce secure defaults.
6. **Prove with Negative Tests** — add failing-path tests (unauthenticated, wrong role/tenant, forged CSRF, invalid HMAC, malformed input) and confirm they pass after the fix.
7. **Audit Dependencies & Secrets** — run `composer audit`, verify `.env` is ignored and no credentials or `.bak` files are exposed in webroot or Git.

## Rules

- Never trust client-supplied IDs, prices, roles, status flags, MIME types, or webhook payloads without server-side verification.
- Never interpolate user input into SQL, shell commands (`exec`/`shell_exec`), `unserialize()`, or dynamic `include`/`require`.
- Always check **object-level authorization** (ownership / tenant scope), not just "is logged in".
- Keep error responses generic externally and structured internally; never expose `APP_DEBUG=true`, `phpinfo()`, stack traces, or tokens.
- Never claim a vulnerability is fixed without running the negative-path test or exact verification command and reporting raw output + exit code.

## Gotchas

- **Laravel mass assignment & raw queries:** `$request->all()` with `$guarded = []` or `DB::raw()` / `whereRaw()` bypasses framework protections.
- **Legacy `htdocs/` backups and direct script access:** `.env`, `.sql`, `.bak`, or helper `.php` files inside webroot can be downloaded or executed directly.
- **Webhook spoofing & replay:** accepting payment or CRM webhooks without HMAC signature validation (`hash_equals`) and idempotency tracking allows forged state transitions.
- **Context-blind escaping:** `htmlspecialchars()` does not make untrusted input safe inside inline JavaScript, unquoted HTML attributes, or `javascript:` URLs.
- **Session fixation:** forgetting `session_regenerate_id(true)` (or `$request->session()->regenerate()`) after login or privilege escalation.

## References

- Read [references/master-security.md](references/master-security.md) for the complete PHP/Laravel OWASP audit matrix, severity rubric, and remediation templates.
