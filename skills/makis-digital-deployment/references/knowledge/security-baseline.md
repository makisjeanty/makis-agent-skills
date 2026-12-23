# Security Baseline (PHP)

- Validate every external input with explicit allow-lists, types, and length limits (`FormRequest` in Laravel, dedicated validators under `src/Security` or request DTOs in custom/legacy PHP).
- Use prepared statements (PDO parameter binding or parameterized Eloquent/Query Builder) for every database query — never interpolate user input into SQL.
- Escape every dynamic output according to context: HTML (`htmlspecialchars(..., ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')` or Blade `{{ }}`), HTML attributes, URLs, and JSON.
- Enforce CSRF protection on all state-changing browser/session requests (Laravel CSRF middleware or dedicated token guard such as `src/Security/CsrfToken.php`).
- Enforce authentication and authorization close to the protected action (Laravel Policies/Gates, dedicated `Auth` guards, or signed JWT/token verification for stateless APIs).
- Harden sessions (`HttpOnly`, `Secure`, `SameSite`, session ID regeneration on login) and validate file uploads by real MIME type, allow-listed extension, size limit, and non-executable storage.
- Fail safely: return controlled messages to users, log structured details internally, and never expose stack traces, credentials, or `.env` secrets.
