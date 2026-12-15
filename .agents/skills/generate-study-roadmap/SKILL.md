---
name: generate-study-roadmap
description: >-
  Use this skill when the user asks what a student should study, wants a
  self-study plan, project ideas, or interview prep roadmap for a role under
  roles/<role>/.
---

# Generate Study Roadmap

Translates `roles/<role>/analysis/market-overview.md` into a practical, phased self-study curriculum and portfolio plan in `roles/<role>/study-roadmap.md`.

## Steps

1. **Ensure market analysis exists**:
   - Check `roles/<role>/analysis/market-overview.md`.
   - If it is missing or if `raw-posts/` has newer unparsed postings, run `analyze-job-market` first so the roadmap reflects all current data.

2. **Check for personalization (`student-profile.md`)**:
   - Read `student-profile.md` at the workspace root.
   - If `student-profile.md` is blank/template-only (only HTML comments), **ask the user a few quick questions first** (current level, languages known, hardware/tools/frameworks, projects built, target timeline & role level), write their answers into `student-profile.md`, and then continue.
   - Tailor the roadmap to skip or fast-track what they already know and highlight their specific **Skill Gaps** and **What to Improve**.

3. **Design `roles/<role>/study-roadmap.md`**:
   Include these sections:
   - **Target Role & Market Snapshot**: Brief summary based on `N` analyzed companies (link to `./analysis/market-overview.md`).
   - **Personalized Gap Analysis** *(only if `student-profile.md` is filled out)*.
   - **Phase 1: Core Foundations (Must-Have Tier 1)** — Fundamentals and primary language/concepts, with concrete study topics and "Done when you can..." milestones.
   - **Phase 2: Practical Stack & Tooling (Tier 1 + Tier 2)** — Frameworks, OS/platforms, protocols, debugging tools, and workflows.
   - **Phase 3: Portfolio Projects (Prove It)** — 2–3 specific, resume-worthy hands-on projects designed specifically to cover the highest-frequency skills from `market-overview.md`. Include what each project demonstrates to interviewers.
   - **Phase 4: Differentiators & Interview Prep (Tier 3 + Fundamentals)** — Bonus skills to stand out + common technical interview themes implied by the job posts.
   - **Self-Assessment Checklist** — Actionable `[ ]` checklist before applying.

4. **Ground every recommendation**:
   - Explicitly connect each study module and project back to the company frequencies in `market-overview.md` (e.g., *"Requested by 8/10 companies"*).
   - Do not recommend random trendy topics that do not appear in the analyzed postings unless clearly labeled as general CS/engineering hygiene.

