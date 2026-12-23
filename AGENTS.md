# AGENTS.md

## What this repo is
- This is a reusable skills repository for Codex and other Agent Skills-compatible coding agents. It contains 90 top-level skills under `skills/` (20 Makis Digital + 70 Azure/third-party skills). `skills/` is the single source of truth; root `README.md`, `CATALOG.md`, and `WORKFLOWS.md` describe the repository and its skills.

## Structure
- `skills/` — each top-level skill has a `SKILL.md` and may include `references/`, `scripts/`, `templates/`, or other supporting files.
- `hooks/hooks.json` — tool-use hook configuration; scripts are in `hooks/scripts/`.
- `scripts/` — skill scaffolding, validation, synchronization, and knowledge-management utilities.
- `tests/` — Python unit tests and BATS shell tests for repository scripts.
- `.skill-lock.json` and `.copilot-for-azure-skills-manifest.json` — Azure skill inventory and Copilot manifest.
- `skills-lock.json` — inventory and hashes for skills maintained through the skills package workflow.
- `.github/workflows/` — CI workflows for tests and skill/document validation.

## Conventions
- Follow `CONTRIBUTING.md` when adding or changing skills.
- Keep the skill catalog and related references in sync when introducing a Makis Digital skill.
- Use the existing Makefile targets and scripts rather than adding unrelated build tooling.
- PowerShell 5.1 on Windows: quote paths with spaces via `-LiteralPath "..."`, use `; if ($?) { ... }` to chain, prefer `workdir` param over `Set-Location` inside commands.

## Verification
- Run `make validate-all` to check Makis Digital skill structure/frontmatter and links in maintained docs.
- Run `make test` for Python and BATS tests; Python coverage is configured to require 100%.
- GitHub Actions also runs the tests and validation workflows.
