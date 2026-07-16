---
name: global-awards-advisor
description: "Global corporate awards intelligence and application advisor. Use when a user wants to plan, select, track, or apply for global/international corporate awards (brand, design, technology, business excellence, ESG, manufacturing, architecture, digital, startup, or industry-specific). Covers building and querying an awards intelligence database, scoring and shortlisting awards against a company profile, generating application materials (case narratives, boilerplates, asset kits), and running an annual application cadence. Triggers: selecting which international awards to enter, awards database setup, drafting award case statements, annual awards planning, or when the user names awards like Cannes Lions, Red Dot, iF, Stevie, Effie, Webby, R&D 100."
agent_created: true
---

# Global Awards Advisor (全球企业奖项申请顾问)

## Overview

A reusable advisor for global corporate awards strategy and execution. It pairs a structured
**awards intelligence database** (168 vetted awards across 10 strategic categories, extensible
to 3000) with a **100-point scoring model**, **material-writing frameworks**, and an **annual
application cadence** — turning "which awards should we enter" and "how do we apply" into a
repeatable, data-driven workflow.

Use it to: shortlist awards by company profile, build/maintain the awards database, draft
application cases, and operate a year-round application program.

## When To Use

- Selecting which global/international awards to enter for a brand, product, technology, ESG,
  manufacturing, architecture, digital, startup, or industry-specific goal.
- Building, extending, or querying an "awards intelligence database" (Airtable / Notion /
  CSV / PostgreSQL).
- Scoring and prioritizing award candidates against strategic fit, authority, win probability,
  and communication value.
- Drafting award application materials: case narratives, company/product boilerplates, asset kits.
- Planning an annual awards calendar or tracking submission status (To Research → Winner).
- The user names or references specific awards (Cannes Lions, Red Dot, iF, IDEA, Effie, Stevie,
  Webby, UX Design Awards, R&D 100, CES Innovation, SABRE, ESG/sustainability awards, etc.).

## Core Workflows

### Workflow A — Shortlist awards for a company profile
1. Clarify the profile: strategic category (1–3 of the 10), industry vertical, target region,
   and the target submission month. If unknown, ask or default to a broad scan.
2. Run the scorer against `references/database.csv`:
   ```bash
   python scripts/score_awards.py --category "Technology & R&D" --industry AI --month 8 --min-score 60
   ```
   Use `--region`, `--status`, `--top`, or `--profile myprofile.json` as needed.
   See `references/scoring.md` for the full model, weights, and tier thresholds.
3. Verify the Top candidates' `Source URL` for current deadlines/fees/categories — all dates
   must be re-checked against the official site before committing.
4. Present a ranked shortlist with recommendation tier (Must-Apply / Watch / Selective / Backlog)
   and the timing flag (window / near / TBD).

### Workflow B — Build or extend the awards database
- The database lives at `references/database.csv` (168 awards; header = 23 fields).
- To regenerate or extend: edit the data lists in `scripts/build_database.py`
  (`SEED` / `S5` / `SECTION6`) and re-run:
  ```bash
  python scripts/build_database.py
  ```
- New award records must follow the field template in `references/taxonomy.md` §5 and the
  category/vertical/region vocabularies in `references/taxonomy.md` §1–§4.
- For quick appends, edit `references/database.csv` directly while preserving column order.

### Workflow C — Draft application materials
1. Read `references/materials.md`:
   - Case narrative five-part structure (Background → Challenge → Solution → Results → Impact).
   - Multi-version boilerplates (company/product: 50/100/300/800 or 100/300/1000 words).
   - Universal material checklist and the 8-part internal asset kit for reuse across 10–20 awards.
2. Align the narrative to the target award's `Judging Criteria` (from the DB row).
3. Run the pre-submission self-check (`references/materials.md` §5) before delivery.

### Workflow D — Run the annual program
- Follow the 12-month cadence in `references/calendar.md` §1.
- Move each award through the status machine (`references/taxonomy.md` §6) and the 8-step
  end-to-end workflow (`references/calendar.md` §2).
- Use the four-stage buildup plan (seed 300 → 1000 → 3000) in `references/calendar.md` §3 to
  grow the intelligence database over time.

## Reference Files (load as needed)

- `references/taxonomy.md` — 10 strategic categories, A–E award tiers, industry verticals,
  regions, single-award record template, status machine.
- `references/scoring.md` — 100-point scoring model, weights, sub-score mapping, decision flow,
  `score_awards.py` usage.
- `references/materials.md` — case narrative framework, boilerplate versions, material checklist,
  internal asset kit, pre-submission self-check.
- `references/calendar.md` — 12-month cadence, end-to-end workflow, 4-stage DB buildup, monthly ops.
- `references/database.csv` — the awards intelligence database (168 awards × 23 fields).

## Scripts

- `scripts/score_awards.py` — scores and ranks `database.csv` against a profile
  (CLI flags or JSON). Deterministic; safe to run without loading into context.
- `scripts/build_database.py` — regenerates `database.csv` from structured seed data.

## Key Rules

- **All award deadlines, fees, and categories must be re-verified on the official website
  before any submission.** The database is intelligence, not a substitute for the source of truth.
- Keep `Strategic Category` / `Industry Vertical` / `Region` values consistent with
  `references/taxonomy.md` so the scorer's filters match exactly.
- Maximize material reuse: prefer high `Sales Enablement Value` + `Brand Value` awards so one
  case serves 10–20 submissions.
- Write in imperative/neutral tone for any generated documentation; keep user-facing copy concise.
