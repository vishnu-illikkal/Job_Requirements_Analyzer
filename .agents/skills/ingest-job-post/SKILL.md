---
name: ingest-job-post
description: >-
  Use this skill when the user pastes a job description in chat, adds new
  raw job post files to roles/<role>/raw-posts/, or asks to parse/extract/ingest
  company job postings into structured requirements.
---

# Ingest Job Post

Converts raw job descriptions (from LinkedIn, Indeed, Glassdoor, or company career pages) into clean, standardized markdown files in `roles/<role>/parsed/`.

## Steps

1. **Determine the target role and source**:
   - Identify `<role-slug>` under `roles/` (e.g., `embedded-engineer`). If the role folder does not exist yet, ask whether to create it using the `add-job-role` skill first.
   - **If the user pasted job text directly in chat**:
     - Save the raw text untouched into `roles/<role-slug>/raw-posts/<company-slug>.md` (append a date or role suffix like `-2026` or `-senior` if `<company-slug>.md` already exists).
   - **If parsing existing files in `roles/<role-slug>/raw-posts/`**:
     - List files in `raw-posts/` (ignore `.gitkeep`) and `parsed/`.
     - Process only unparsed files (or specific files the user named). Never modify or delete files in `raw-posts/`.

2. **Read the extraction schema**:
   - Read [extraction-schema.md](./references/extraction-schema.md) to ensure consistent fields and formatting.

3. **Extract & normalize**:
   - Strip HR boilerplate (EEO/diversity statements, generic company marketing, benefits lists, application instructions).
   - Extract only factual requirements present in the posting. Do not invent or assume requirements that are not stated.
   - Distinguish clearly between **Must-Have / Required** vs **Nice-to-Have / Preferred** skills.
   - Note any **Hidden Expectations / Signals** (e.g., "fast-paced startup" + "own from schematic to production" implies wearing multiple hats).

4. **Write the parsed file**:
   - Save to `roles/<role-slug>/parsed/<same-base-name>.md`.
   - Include a relative link back to `../raw-posts/<source-file>`.

5. **Verify**:
   - Confirm every parsed file is non-empty, follows the schema, and accurately reflects the source text.

