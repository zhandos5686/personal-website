# T7. AI workflow log (working notes)

Tool: Claude Code (desktop app), model Claude Opus 5.5. Copy the **exact prompts and complete responses** from the chat into `03_AI_Evidence.pdf`; this file is only an index.

| # | Date | Phase | Prompt (summary) | Output used | Problems found / my changes | Verified by |
|---|------|-------|------------------|-------------|-----------------------------|-------------|
| 1 | 2026-12-04 | Planning | "ознакомься" + assignment slides (pptx) | Summary of the 8 tasks and the submission package | — | Compared with slides 17–53 |
| 2 | 2026-12-04 | Requirements & design | "Да, начнём" | Drafts of T1 (FR/NFR/US/AC, backlog), T2 (privacy), T3 (sitemap, wireframes, UML, decisions) | [TODO: what you changed] | [TODO] |
| 3 | 2026-12-04 | Implementation (initial prompt for T4) | Personal details + transcript PDF + photo | First usable version: 7 pages, kk/ru dictionaries, CSS, JS, .htaccess | AI removed grades/GPA/birth date and team members' names; kk text needs native review | Local preview: desktop, 375 px, light/dark; form validation |
| 4 | | Testing | | | | |
| 5 | | Debugging / refactoring | | | | |
| 6 | | Agentic code review | | | | |

Defects found by the AI during its own check (exchange 3):
- With `lang="kk"`, Chromium on Windows mapped `system-ui` to a serif font → named fonts moved before `system-ui`.
- The gradient behind the photo caused 3 px of horizontal scroll at 375 px → photo width reduced on small screens.
