---
name: makis-digital-master-communication-sales
description: Master technical communication and ethical consultative sales skill. Translates real software engineering diagnostics, risks, and deliverables into clear executive language, scoped commercial proposals, WhatsApp/email/meeting messages, honest pricing framing, and objection handling without hype or unverified claims.
license: MIT
metadata:
  maintainer: JEANMAKISJEANTY
  version: "1.0.0"
  scope: project-and-global
  environment: Designed for Codex and Agent Skills-compatible coding agents supporting technical founders, consultants, and agencies communicating with clients and structuring commercial offers.
---

# Makis Digital Master Communication & Sales

Use this master skill whenever you need to **turn real engineering work into clear client communication, scoped proposals, or ethical consultative sales** — in Portuguese (PT-BR) or English — grounded strictly in verified technical facts, never hype.

## Knowledge loading

- Read `references/knowledge/decisions.md` and `references/knowledge/architecture-current.md` when technical context must be accurately reflected in client deliverables.
- Pair with `$makis-digital-master-analysis` whenever a proposal or executive update is based on a codebase diagnostic.

## Coordinated specialized skills

- `$makis-digital-master-analysis` — generates the verified technical evidence and prioritized risks that back the commercial narrative.
- `$makis-digital-specs` — turns an accepted proposal into unambiguous technical scope and acceptance criteria.
- `$makis-digital-idea-prompt-generator` — explores digital product angles, service offers, and positioning before structuring copy.

## Workflow

1. **Identify Audience, Goal & Channel** — clarify who is reading (founder, non-technical business owner, CTO, engineering team), what decision is needed (approve diagnosis, sign proposal, align scope, accept delivery), and the channel (WhatsApp, email, PDF/Markdown proposal, 30-min call).
2. **Ground Every Claim in Verified Facts** — extract only proven evidence (risks found, bottlenecks measured, real deliverables, real constraints). Never invent metrics, guaranteed ROI percentages, or unverified test results.
3. **Translate Technical Risk into Business Impact** — convert jargon (e.g., "N+1 query", "missing CSRF", "unverified webhook") into plain business consequences (lost orders, double billing, downtime, manual rework, compliance exposure).
4. **Structure with Radical Clarity** — follow the sequence: **Situation -> Evidence -> Business Risk/Opportunity -> Recommended Scope (In vs. Out) -> Deliverables & Timeline -> Investment & Next Step**.
5. **Define Boundaries & De-Risk the Decision** — state explicitly what is **included**, what is **excluded**, what depends on client access/approvals, and offer a low-friction entry point (e.g., fixed-scope diagnostic before a large rewrite).
6. **Prepare Honest Objection Responses** — anticipate real objections (price, timing, "it already works today", fear of breaking production) with calm, evidence-backed answers — zero artificial urgency or manipulation.
7. **Review Tone & Accuracy** — cut fluff, buzzwords, and passive hedging; verify every number, date, deadline, and deliverable matches reality.

## Rules

- **Zero hype, zero fabricated claims:** never promise "100% bug-free", invented conversion uplifts, or capabilities that were not verified.
- **Explicit scope walls:** every commercial proposal must list **Included**, **Excluded**, and **Prerequisites / Client Dependencies** so scope creep is prevented before kickoff.
- **Clarity beats cleverness:** write short paragraphs and concrete bullet points that a busy decision-maker can read in 90 seconds.
- **Separate diagnosis from execution:** never bundle an open-ended refactor into a fixed-price diagnostic; sell the diagnostic to earn trust and price execution accurately.
- **Respect the client's autonomy:** end every message with one clear, low-pressure next step (confirm scope, pick a time, approve phase 1).

## Gotchas

- **Overloading non-technical clients with stack jargon:** keep `file:line` and stack traces in a technical appendix; lead the main message with impact, decision, and next step.
- **Vague deliverables ("improve system"):** replace with concrete artifacts (e.g., "reproducible diagnostic report with prioritized risks, regression test proposal, and 30-minute walkthrough").
- **Hidden assumptions in pricing:** always specify whether hosting, third-party API fees, live production deploy, or ongoing support are outside the quoted scope.
- **Confusing internal hypotheses with market proof:** mark unvalidated price hypotheses or revenue projections explicitly as internal assumptions, never as guaranteed outcomes.

## References

- Read [references/master-communication-sales.md](references/master-communication-sales.md) for ready-to-use templates (proposal, executive status update, WhatsApp/email outreach, 30-min call agenda, and objection-handling playbook).
