---
name: add-job-role
description: >-
  Use this skill when the user wants to create a new job title folder
  (e.g., "create a role folder for firmware engineer", "add a new job role
  for backend developer") under roles/.
---

# Add Job Role

Scaffolds a new role directory under `roles/<role-slug>/` from `roles/_template/`.

## Steps

1. **Normalize the role name**:
   - Convert the requested job title to lowercase kebab-case (e.g., `"Firmware Engineer"` -> `firmware-engineer`, `"AI / ML Engineer"` -> `ai-ml-engineer`).
   - Verify `roles/<role-slug>/` does not already exist. If it does, inform the user and do not overwrite existing files.

2. **Copy `roles/_template/`**:
   - Copy `roles/_template/` to `roles/<role-slug>/` (including `raw-posts/`, `parsed/`, `analysis/`, `README.md`, and `study-roadmap.md`).

3. **Personalize placeholders**:
   - In `roles/<role-slug>/README.md` and `roles/<role-slug>/study-roadmap.md`, replace `<Role Title>` with the human-readable title (e.g., `Firmware Engineer`) and `<role-slug>` with the folder slug.

4. **Confirm**:
   - Tell the user the folder is ready and remind them to paste job postings into `roles/<role-slug>/raw-posts/`.

