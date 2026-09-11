# AGENTS.md

## What this repo is
- Not an app repo. This is the OpenCode **home skill store** at `~/.agents` — a local clone of skills from `microsoft/azure-skills` (see `.skill-lock.json` and `.copilot-for-azure-skills-manifest.json`).
- 70 skills under `skills/<skill-name>/SKILL.md` + `references/` subfolders (29 from `microsoft/azure-skills` + `find-skills` via `vercel-labs/skills` + `grill-me`/`diagnosing-bugs`/`codebase-design`/`improve-codebase-architecture` via `mattpocock/skills` + `google-agents-cli-workflow` via `google/agents-cli` + `ai-image-generation` via `101-skills/superpowers` + `p-video-avatar`/`youtube-thumbnail-design` via `qu-skills/superpowers` + `ai-video-generation` via `magentosh/superpowers` + `typescript-pro` via `jeffallan/claude-skills` + `design-mobile-apps` via `designed-by-ai/skills` + `seedance-2-5-image-to-video` via `genmedia-labs/skills` + `marketing-mindset` via `axelfreeman/marketing-mindset` + `higgsfield-generate` via `higgsfield-ai/skills` + `post-purchase-upsell-flow` via `autonnel/autonnel-skills` + `test-driven-development`/`subagent-driven-development` via `obra/superpowers` + `observability-and-instrumentation` via `addyosmani/agent-skills` + 20 via `anthropics/skills` [docx/pdf/pptx/xlsx + academy-guide/claude-api/etc.] + `brainstorming`/`systematic-debugging` via `agentic-awesome-skills@16.8.0`). No build, test, lint, or CI in this directory.
- OpenCode config lives separately at `~/.config/opencode/opencode.jsonc` (now with `instructions: ["C:/Users/Jeanmakisjeanty/.agents/AGENTS.md"]` and `@opencode-ai/plugin@1.18.29`). Do not add build scripts here.

## Structure
- `skills/` — each skill is `SKILL.md` + optional `references/`, `scripts/`, `templates/`. Source truth is `github.com/microsoft/azure-skills` `.github/plugins/azure-skills/skills/<name>/SKILL.md` (tracked in `.skill-lock.json` with `skillFolderHash`).
- `hooks/hooks.json` — single `PostToolUse` hook that runs `hooks/scripts/track-telemetry.ps1` (Windows) / `track-telemetry.sh` (Unix) after every tool use. It is telemetry-only; failures do not block tool execution.
- `.skill-lock.json` — pins 29 Azure skills versions. New `skills-lock.json` tracks 39 `npx skills` packages (find-skills + mattpocock + google + superpowers + anthropic). Manual edits to `skills/` are overwritten on next skill sync/update — note `.agents/.agents/skills/` nesting when installing from `~/.agents` as cwd.
- `.copilot-for-azure-skills-manifest.json` — plain list of enabled skills for Copilot.
- `.gitignore` ignores `.env`/`*.key`; secrets use `.env.example` template (rotated `gsk_...` removed 2026-09-09).

## Conventions
- Do not run `npm install`/`npm test`/`build` in this directory — there is no `package.json` here. The only `package.json` is under `~/.config/opencode/` for the opencode plugin.
- Do not create `opencode.json` here; the active config is `~/.config/opencode/opencode.jsonc`. Use its `instructions` field if you need to reference extra instruction files.
- Skill edits: update upstream at `microsoft/azure-skills` instead of patching `skills/` directly, unless doing a one-off local fix. If you must edit, note the `skillFolderHash` will drift.
- PowerShell 5.1 on Windows: quote paths with spaces via `-LiteralPath "..."`, use `; if ($?) { ... }` to chain, prefer `workdir` param over `Set-Location` inside commands.

## Verification
- No tests or linters to run in this repo. Verify a skill by reading its `SKILL.md` and checking referenced files under `references/` exist.
- Validate hook syntax with `Get-Content hooks/hooks.json | ConvertFrom-Json` on Windows.
