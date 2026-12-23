---
name: makis-digital-master-analysis
description: Master technical analysis and diagnostic skill for PHP systems (PHP 8.x, Laravel, and legacy codebases). Conducts safe read-only codebase investigations, maps critical business flows, diagnoses architecture/SQL/N+1/integration risks with file:line evidence, prioritizes fixes by impact vs. effort, and turns findings into actionable specs.
license: MIT
metadata:
  maintainer: JEANMAKISJEANTY
  version: "1.0.0"
  scope: project-and-global
  environment: Designed for Codex and Agent Skills-compatible coding agents performing technical diagnostics, architecture reviews, and pre-implementation research on PHP projects.
---

# Makis Digital Master Analysis

Use this master skill **before making risky changes** or whenever you need a rigorous, evidence-backed diagnosis of a PHP codebase, critical business flow (checkout, billing, auth, reports), bottleneck, or architecture decision.

## Knowledge loading

- Read `references/knowledge/architecture-current.md` to identify the active PHP layout (`src/`, Laravel `app/`, or legacy `htdocs/`).
- Read `references/knowledge/decisions.md` to respect existing architectural constraints before recommending changes.
- Read `references/knowledge/security-baseline.md` when analyzing flows involving money, auth, or user data.

## Coordinated specialized skills

- `$makis-digital-expert-researcher` — evidence-backed codebase and library investigation.
- `$makis-digital-specs` — converting diagnostic conclusions into concrete technical specifications.
- `$makis-digital-performance-optimization` — profiling slow queries, N+1 loops, missing indexes, and caching bottlenecks.
- `$makis-digital-database-patterns` — schema, indexing, transaction, and migration analysis.
- `$makis-digital-memory` — capturing lasting architectural findings and decisions.

## Workflow

1. **Frame the Question & Guardrails** — define the exact flow, symptom, or decision under investigation. Default to **read-only mode** (no production writes, no external provider calls, no destructive mutations).
2. **Inventory the Stack & Topology** — inspect `composer.json`, PHP version, framework, entry points, database engine, queues/cron, external integrations, and existing test coverage.
3. **Trace the Critical Flow End-to-End** — follow Entry Point -> Validation/Auth -> Business Logic -> Database Queries/Transactions -> External APIs/Webhooks -> Output/Response, recording exact `file:line` references.
4. **Gather Empirical Evidence** — run read-only checks (static grep, schema inspection, `EXPLAIN`, syntax checks, isolated test runs) and separate **verified facts** from **unverified hypotheses**.
5. **Classify & Prioritize Risks** — build an **Impact × Effort** matrix covering correctness, data integrity, security, performance, testability, and operational risk.
6. **Produce Decision-Ready Output** — deliver an executive summary, verified evidence table, prioritized risk register, concrete next step (spec or smallest safe regression test), and explicit unknowns/gaps.

## Rules

- Never guess architecture, database schema, or runtime behavior without reading the actual files.
- Clearly label every claim as **verified** (with command/file:line) vs. **hypothesis / unverified** (with what is needed to confirm).
- Never mutate production databases, call live payment/email APIs, or apply patches during a diagnostic pass unless explicitly approved.
- Prefer one clear recommended path with explicit trade-offs over vague option lists.
- Keep diagnostics reproducible: every command and path cited must allow another engineer to verify the finding independently.

## Gotchas

- **Multiple copies / stale builds:** verify which directory, branch, or compiled build (`dist/`, cache, OPcache) is actually running before diagnosing.
- **Hidden coupling in legacy PHP:** global variables, `require_once` order, database triggers, and cron jobs often execute logic invisible from the main controller.
- **Confusing HTTP 404/403 with business state:** an external API error may indicate credential/environment mismatch rather than cancellation or missing data.
- **Optimizing without baseline numbers:** always capture current query count, latency, or error rate before recommending performance refactors.

## References

- Read [references/master-analysis.md](references/master-analysis.md) for the reproducible PHP diagnostic report template, critical-flow mapping guide, and Impact × Effort rubric.
