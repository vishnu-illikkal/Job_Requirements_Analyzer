---
name: compare-roles
description: >-
  Use this skill when the user asks to compare two or more job roles
  (e.g., "compare embedded-engineer vs firmware-engineer") to see overlapping
  skills and role-specific differences.
---

# Compare Roles

Compares `analysis/market-overview.md` across two or more role folders under `roles/`.

## Steps

1. **Verify both role analyses exist**:
   - Check `roles/<role-a>/analysis/market-overview.md` and `roles/<role-b>/analysis/market-overview.md`.
   - If either is missing, offer to run `analyze-job-market` for that role first (or run it if raw posts are present).

2. **Compare & synthesize**:
   - **Shared Core Skills**: Skills appearing in Tier 1 or Tier 2 of both roles (great "high-ROI" study targets for students keeping options open).
   - **Unique to `<Role A>`**: Skills strongly emphasized in Role A but rare/absent in Role B.
   - **Unique to `<Role B>`**: Skills strongly emphasized in Role B but rare/absent in Role A.
   - **Decision Guide**: Concise guidance on which role fits which student interest/background.

3. **Output**:
   - Present the comparison clearly in chat (and optionally save to `roles/comparison-<role-a>-vs-<role-b>.md` if the user asks).

