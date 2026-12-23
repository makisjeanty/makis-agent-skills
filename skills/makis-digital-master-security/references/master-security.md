# Master Security Playbook (PHP 8.x, Laravel & Legacy)

## 1. PHP Attack Surface Checklist

Inspect these files first (read-only) before proposing changes:
- `composer.json` / `composer.lock` — PHP version, framework, auth/HTTP/crypto packages.
- Entry points — `public/index.php`, `routes/web.php`, `routes/api.php`, `config/routes.php`, or direct `.php` scripts in `htdocs/`.
- Auth & session bootstrap — middleware, `Auth`, `Policies`, `Gates`, `session_start()` options, JWT verification.
- Persistence — `DB::raw`, `whereRaw`, `PDO::query`, `mysqli_query`, string interpolation in SQL.
- External boundaries — file uploads (`$_FILES`, `$request->file()`), webhooks, outbound HTTP (`curl`, Guzzle, `Http::`).
- Config & exposure — `.env`, `.gitignore`, `.htaccess` / Nginx rules, error display (`display_errors`, `APP_DEBUG`).

## 2. OWASP Top 10 Audit Matrix for PHP

| Risk | What to inspect in PHP / Laravel / Legacy | Required defensive control |
|---|---|---|
| **Broken Access Control (IDOR / BOLA)** | Queries by `$_GET['id']` or route model binding without ownership/role check | Enforce `Policy`/`Gate` or `WHERE id = ? AND user_id = ?` close to action |
| **SQL Injection** | String concat/interpolation in `SELECT`/`ORDER BY`/raw queries | PDO prepared statements (`?` / named params), allow-list for dynamic columns/sort |
| **XSS** | `echo $var`, `{!! $var !!}`, JSON embedded in `<script>`, unquoted attributes | Context escaping: `htmlspecialchars(..., ENT_QUOTES \| ENT_SUBSTITUTE, 'UTF-8')` or Blade `{{ }}`; safe URL scheme allow-list (`http`, `https`) |
| **CSRF** | `POST`/`PUT`/`PATCH`/`DELETE` routes without token check; state mutations over `GET` | Laravel CSRF middleware or `hash_equals` per-session token; never mutate on `GET` |
| **Auth & Session Flaws** | Weak hashing (`md5`/`sha1`), missing rate limit, no session regeneration, loose cookies | `password_hash(..., PASSWORD_ARGON2ID / PASSWORD_DEFAULT)`, `password_verify`, rate limiting, `session_regenerate_id(true)`, `HttpOnly; Secure; SameSite=Lax/Strict` |
| **Mass Assignment** | `$model->fill($request->all())`, dynamic `$_POST` column binding | `FormRequest::validated()` allow-list or explicit field extraction |
| **Insecure Uploads** | Trusting `$_FILES['type']` or extension; storing inside executable webroot | Validate `finfo_file` real MIME, allow-list extension, cap size, random filename, store outside public webroot |
| **Webhook & Payment Tampering** | Updating order/subscription status without verifying signature or re-querying provider | Verify HMAC with `hash_equals`, validate timestamp/replay window, enforce unique event idempotency key, verify amount/currency |
| **Command / Deserialization / SSRF** | `exec()`, `unserialize($userInput)`, fetching arbitrary user URLs | Avoid shell calls (use `escapeshellarg` if unavoidable), use JSON instead of `unserialize`, allow-list outbound hosts/IPs (block loopback & metadata IPs) |
| **Secret & Debug Exposure** | Hardcoded keys, `.env` committed, `APP_DEBUG=true`, `.bak`/`.sql` in webroot | `.env` in `.gitignore`, rotate leaked keys immediately, disable `display_errors` in production |

## 3. Severity & Report Format

Always report findings in priority order (`CRITICAL` -> `HIGH` -> `MEDIUM` -> `LOW`):

```markdown
### [CRITICAL] Missing object-level authorization on invoice download
- **Location:** `app/Http/Controllers/InvoiceController.php:48`
- **Risk:** Any authenticated user can download another tenant's invoice by incrementing `invoice_id`.
- **Evidence:** Route `GET /invoices/{id}` fetches `Invoice::findOrFail($id)` without a `Policy` or `tenant_id` filter.
- **Fix:** Authorize via `$this->authorize('view', $invoice)` and scope query to `$request->user()->tenant_id`.
- **Verification test:** Authenticated request from Tenant B to Tenant A's invoice must return HTTP `403` (or `404`).
```

## 4. Verification Gate Before Closing

1. Run negative-path tests for every patched finding (forged CSRF, wrong user/role, invalid input, invalid signature).
2. Run `composer audit` (report exact output or declare if Composer/network was unavailable).
3. Inspect `git diff` to confirm no secrets, debug dumps (`dd`, `var_dump`), or unintended scope changes remain.
