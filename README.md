# Job Requirements Analyzer (Antigravity Workspace)

An **Antigravity-native** system to collect real job postings from LinkedIn or company career pages, analyze what companies *actually* expect for any role, and generate a practical self-study roadmap for students.

No web app, server, or database required — everything runs directly inside **Google Antigravity** using workspace folders, rules, skills, and workflows.

## Folder Structure

```text
Job_Requirements_Analyzer/
├── GEMINI.md                    # Workspace instructions for Antigravity
├── student-profile.md           # (Optional) Your current skills for personalized gap analysis
├── roles/
│   ├── _template/               # Template for new job roles
│   └── embedded-engineer/       # Starter role folder
│       ├── raw-posts/           # Paste raw job descriptions here (.md or .txt)
│       ├── parsed/              # AI-extracted structured requirements per company
│       ├── analysis/            # Cross-company market overview & skill frequencies
│       └── study-roadmap.md     # Actionable self-study & project roadmap
├── .agents/skills/              # Antigravity skills (auto-discovered)
└── workflows/                   # Parallel batch analysis script for 10+ postings
```

## Quick Start

0. **Just start a chat**:
   - Open this folder in **Google Antigravity** and simply say **"Hi"** (or *"I'm a student, help me get started"*). Antigravity will ask a few quick questions, fill in your `student-profile.md`, and guide you from there.
1. **Create a role folder** (or use `roles/embedded-engineer/`):
   - Ask Antigravity: *"Create a job role folder for firmware-engineer"*
2. **Add job postings**:
   - Copy-paste job descriptions from LinkedIn/careers sites into `roles/<role>/raw-posts/<company>.md` (e.g., `bosch.md`, `qualcomm.md`).
   - Or paste a job description directly into Antigravity chat and say: *"Save and ingest this for embedded-engineer"*.
3. **Analyze & generate study roadmap**:
   - Ask Antigravity: *"Analyze embedded-engineer and update the study roadmap"*
4. **(Optional) Personalize for a student**:
   - Fill in `student-profile.md` with what you already know, then ask: *"Update the embedded-engineer study roadmap based on my student-profile.md"*.
5. **Compare roles**:
   - Ask Antigravity: *"Compare embedded-engineer vs firmware-engineer"*.

