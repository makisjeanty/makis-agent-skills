# CRUD Refactor & Module Pattern (PHP)

- Target flow for every PHP CRUD feature: **Route** (`routes/` or `config/routes.php`) → **Thin Controller** (input parsing/validation + response) → **Service / Action** (business rules and transactions) → **Repository / Model** (isolated persistence).
- In modular `src/` projects (e.g., `AdminController`, `PageController`, `ProjectController`, `ApiController`), extract Service and Repository classes incrementally without breaking existing routes or contracts.
- In Laravel `app/` projects, combine `FormRequest` (validation), `Policy` (authorization), `Action`/`Service` (domain logic), and Eloquent/Repository (persistence with eager loading to prevent N+1).
- In legacy `htdocs/` scripts, wrap existing behavior with focused regression tests first, then extract pure validation/persistence helpers step by step.
- Always cover happy path, invalid input, unauthorized access, and CSRF/auth failures before closing a CRUD change.
