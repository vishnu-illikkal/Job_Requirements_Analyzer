# Market Analysis Framework

Use this structure for `roles/<role-slug>/analysis/market-overview.md`. Every count and claim must be directly traceable to files in `../parsed/`.

```markdown
# Market Overview: <Role Title>

- **Sample Size**: <N> job postings analyzed
- **Last Updated**: <YYYY-MM-DD>
- **Companies Analyzed**: <comma-separated list with links to ../parsed/<file>.md>

## Executive Summary: What Companies Actually Expect
<!-- 3-5 concise bullets summarizing the real consensus across companies -->

## Skill Frequency & Priority Tiers

### Tier 1 — Core / Non-Negotiable (≥ 70% of postings)
| Skill / Topic | Frequency | Must-Have vs Preferred | Companies Citing |
| :--- | :--- | :--- | :--- |
| ... | `X/N` (`XX%`) | Must-Have: X, Preferred: Y | [company1](../parsed/company1.md), ... |

### Tier 2 — Commonly Expected (40% – 69% of postings)
| Skill / Topic | Frequency | Must-Have vs Preferred | Companies Citing |
| :--- | :--- | :--- | :--- |

### Tier 3 — Differentiators / Bonus (< 40% of postings)
| Skill / Topic | Frequency | Must-Have vs Preferred | Companies Citing |
| :--- | :--- | :--- | :--- |

## Tooling, Languages & Domain Breakdown
- **Top Languages**: ...
- **Top Platforms / OS / Frameworks**: ...
- **Top Protocols / Standards**: ...
- **Core CS / Engineering Fundamentals**: ...

## Reality Check: Real Expectations vs. Wishlist Fluff
- **What actually gets you hired**: <!-- Patterns seen across responsibilities and must-haves -->
- **Common HR inflation / wishlist noise**: <!-- Rare or contradictory requirements to deprioritize early on -->

## Company-by-Company Snapshot
| Company | Level | Experience | Top 3 Must-Haves | Link |
| :--- | :--- | :--- | :--- | :--- |
```

