# Decisions

- Detect the target PHP project layout (`src/`, Laravel `app/`, or legacy `htdocs/`) from `composer.json` and the filesystem before making structural changes.
- Respect existing autoload namespaces and runtime entry points; prefer incremental refactors over big-bang rewrites.
- Use `declare(strict_types=1);` and explicit parameter/return types in new PHP 8.x code while preserving backward compatibility in legacy modules.
- Use `makis-digital-agent-central` for multi-concern orchestration, `makis-digital-dev-rules` as the engineering umbrella, and narrow specialized skills when scope is clear.
- Keep `skills/` as the single source of truth for skills and distribute updates to agents via `scripts/sync-to-codex.ps1` and `scripts/sync-to-claude.sh`.
- Keep skill frontmatter and catalog registrations compliant with `scripts/validate-skills.py` so CI prevents drift.
