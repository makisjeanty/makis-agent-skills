# Current Architecture (PHP Multi-Layout Baseline)

Always inspect `composer.json` and the target repository root before assuming directory structure, framework, or persistence engine.

## Supported PHP project layouts

- **Modular PHP (`src/`):** entry point in `public/index.php`, routes in `config/routes.php`, modules under `src/Controllers`, `src/Services`, `src/Repositories`, `src/Security`, views in `views/`, tests in `tests/`. Persistence may be PDO/MySQL or a custom adapter under `src/Database`.
- **Laravel (`app/`):** detected via `laravel/framework` in `composer.json`; routes in `routes/`, controllers in `app/Http/Controllers`, validation in `app/Http/Requests`, business logic in `app/Actions` or `app/Services`, models in `app/Models`, authorization in `app/Policies`, migrations in `database/migrations`, views in `resources/views`, tests in `tests/`.
- **Legacy / procedural PHP (`htdocs/` or webroot scripts):** direct `.php` entry points with PDO/mysqli or include chains. Trace the live execution path and lock current behavior with characterization tests before extracting services or repositories.

## Invariants

- Keep controllers/entry scripts thin, business rules in services/actions, and persistence in repositories/models.
- Respect the active PSR-4 autoload map in `composer.json` — never move files between `src/`, `app/`, and `htdocs/` without an explicit request.
