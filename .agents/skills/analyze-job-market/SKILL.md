---
name: analyze-job-market
description: >-
  Use this skill when the user asks to analyze job requirements, find out what
  companies expect for a role, summarize job postings, or update the market
  overview for a role under roles/<role>/.
---

# Analyze Job Market

Aggregates all parsed company job postings for a given role into an objective, evidence-backed market overview (`roles/<role>/analysis/market-overview.md`).

## Steps

1. **Check for unparsed posts**:
   - Compare `roles/<role>/raw-posts/` and `roles/<role>/parsed/` (ignoring `.gitkeep`).
   - If there are unparsed files:
     - If fewer than 10 unparsed files: run the `ingest-job-post` skill on them first.
     - If 10 or more unparsed files: use `run_workflow` with `workflows/batch_analyze.py` (passing `{"role": "<role>"}`) to parse them in parallel.
   - If `parsed/` is still empty, stop and tell the user to add job postings to `roles/<role>/raw-posts/`.

2. **Read the analysis framework**:
   - Read [analysis-framework.md](./references/analysis-framework.md) for the exact tier thresholds, table structure, and synthesis rules.

3. **Synthesize across all parsed files**:
   - Read every `.md` file in `roles/<role>/parsed/`.
   - Count exact frequencies (e.g., `7/10` companies) across Must-Have and Nice-to-Have sections.
   - Categorize skills into:
     - **Tier 1 — Core / Non-Negotiable** (≥70% of postings)
     - **Tier 2 — Commonly Expected** (40–69% of postings)
     - **Tier 3 — Differentiators / Bonus** (<40% of postings)
   - Separate **real day-to-day engineering expectations** from **inflated HR wishlist items** (e.g., entry-level posting asking for 5+ years + 15 tools).
   - Cite specific company files (e.g., `[bosch.md](../parsed/bosch.md)`) for every claim.

4. **Write `roles/<role>/analysis/market-overview.md`**:
   - Overwrite `roles/<role>/analysis/market-overview.md` with the updated synthesis, including sample size (`N` companies) and last-updated date.

5. **Next step prompt**:
   - Offer to generate or update `roles/<role>/study-roadmap.md` using the `generate-study-roadmap` skill (or run it automatically if the user asked for both).

