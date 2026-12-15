"""Parallel batch job-post analyzer for Antigravity `run_workflow`.

Usage (via Antigravity `run_workflow` tool):
    run_workflow(
        ScriptPath="workflows/batch_analyze.py",
        Args={"role": "embedded-engineer"},
        Description="Batch parse and analyze job postings for embedded-engineer",
    )
"""

from pathlib import Path

role = args.get("role")
if not role:
    raise ValueError("Args must include 'role', e.g. {'role': 'embedded-engineer'}")

root = Path(WORKSPACES[0]) if WORKSPACES else Path(".")
role_dir = root / "roles" / role
raw_dir = role_dir / "raw-posts"
parsed_dir = role_dir / "parsed"

if not raw_dir.is_dir():
    raise FileNotFoundError(f"Raw posts directory not found: {raw_dir}")

parsed_dir.mkdir(parents=True, exist_ok=True)

valid_exts = {".md", ".txt"}
raw_files = sorted(
    p for p in raw_dir.rglob("*")
    if p.is_file() and p.suffix.lower() in valid_exts
)
existing_parsed = {p.stem for p in parsed_dir.glob("*.md")}
unparsed = [p for p in raw_files if p.stem not in existing_parsed]

log(f"Role '{role}': {len(raw_files)} raw posts, {len(unparsed)} unparsed.")

if unparsed:
    phase(f"Ingesting {len(unparsed)} unparsed job posts")

    def make_ingest_agent(raw_path: Path):
        rel_from_raw = raw_path.relative_to(raw_dir).as_posix()
        rel_raw = f"roles/{role}/raw-posts/{rel_from_raw}"
        rel_out = f"roles/{role}/parsed/{raw_path.stem}.md"
        prompt = (
            f"Ingest {rel_raw}\n"
            f"Read .agents/skills/ingest-job-post/references/extraction-schema.md "
            f"and {rel_raw}.\n"
            f"Extract the normalized job requirements (stripping HR boilerplate) "
            f"and write the result to {rel_out}.\n"
            f"Call finish with the output file path when done."
        )
        return agent(
            prompt=prompt,
            schema={"type": "string"},
            role=f"Ingest {raw_path.stem}",
            type_name="self",
            workspace="inherit",
            model="flash",
        )

    ingested = await parallel(unparsed, make_ingest_agent)
    log(f"Ingested {len(ingested)} postings.")
else:
    log("All raw posts are already parsed; skipping ingestion.")

phase("Synthesizing market overview and study roadmap")
synth_prompt = (
    f"Synthesize job market and study roadmap for '{role}'\n"
    f"1. Follow .agents/skills/analyze-job-market/SKILL.md and "
    f".agents/skills/analyze-job-market/references/analysis-framework.md to "
    f"aggregate all files in roles/{role}/parsed/ into "
    f"roles/{role}/analysis/market-overview.md.\n"
    f"2. Follow .agents/skills/generate-study-roadmap/SKILL.md (checking "
    f"student-profile.md if filled in) to update roles/{role}/study-roadmap.md.\n"
    f"Call finish with a brief summary of findings and updated files."
)
summary = await agent(
    prompt=synth_prompt,
    schema={"type": "string"},
    role=f"Analyze {role}",
    type_name="self",
    workspace="inherit",
)
print(summary)

