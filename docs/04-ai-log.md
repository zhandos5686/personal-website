# T7. AI workflow log (working notes)

Tool: Claude Code (desktop app), model Claude Opus 5.5. The **exact prompts and complete responses** are in `03_AI_Evidence.pdf` (all exchanges, taken from the session log). This file is only an index; the numbers in the first column are the exchange numbers in that PDF.

| # | Date | Phase | Prompt (summary) | Output used | Problems found / my changes | Verified by |
|---|------|-------|------------------|-------------|-----------------------------|-------------|
| 1 | 2026-12-04 | Planning | "ознакомься" + assignment slides (pptx) | Summary of the 8 tasks and the submission package | — | Compared with slides 17–53 |
| 2 | 2026-12-04 | Requirements & design | "Да, начнём" | Drafts of T1 (FR/NFR/US/AC, backlog), T2 (privacy), T3 (sitemap, wireframes, UML, decisions) | I answered the 9 content questions with my real data and chose the name-based subdomain instead of the student ID (exchange 3) | Read the drafts; the facts were checked against my transcript and GitHub |
| 3 | 2026-12-04 | Implementation (initial prompt for T4) | Personal details + transcript PDF + photo | First usable version: 7 pages, kk/ru dictionaries, CSS, JS, .htaccess | AI removed grades/GPA/birth date and team members' names; kk text needs native review | Local preview: desktop, 375 px, light/dark; form validation |
| 6 | 2026-12-04 | Testing | "Да, продолжай" (continue with T6 and T7) | `tests/check.py` (14 automated checks), 15 browser tests, traceability table (`docs/05-testing.md`) | Found DEF-04 (14.9 px text) and DEF-05 (focus order); AC-13 refined | Reruns after fixes |
| 6 | 2026-12-04 | Debugging / refactoring | Same exchange: fix defects found by tests | CSS/JS fixes, `noscript.css`, form limit 1000 | | `py tests/check.py` 14/14, browser reruns |
| 6 | 2026-12-04 | Agentic code review | Review against requirements, security, accessibility, maintainability | `docs/06-agentic-review.md`: 3 accepted, 2 corrected, 2 rejected | I continued with the agent's decisions without changes (exchange 6). In round 2 I approved all five fixes (exchange 16) | Each finding reproduced before fixing |
| 7 | 2026-12-04 | Documentation | "Да, начинай" | `07-implementation.md`, `08-launch.md`, reflection draft, `tools/build_report.py` | Mermaid syntax error found and fixed; reflection shortened to the word limit | Diagrams checked as rendered SVG in the PDF |
| 8 | 2026-12-04 | Version control | Push to GitHub without AI as contributor | 7 commits pushed, author only the student | — | GitHub API: one contributor |
| 13 | 2026-12-04 | Deployment & live testing | "сам сделай" (upload the site) | Upload through File Manager, live tests T-12/T-18/T-19, tag `v1.0` | Sign-in done by the student, not the AI | HTTPS redirect, headers, 404, three languages on the live site |
| 15 | 2026-12-04 | Agentic code review (round 2, my own prompt) | "Проверь код сайта на безопасность и доступность" | 5 findings, checked on the live site | 4 accepted, 1 corrected (R2-2: host cookie cannot be removed, so the privacy text was corrected) | Live site rechecked after redeploy (exchange 17) |

Defects found by the AI during its own check (exchange 3):
- With `lang="kk"`, Chromium on Windows mapped `system-ui` to a serif font → named fonts moved before `system-ui`.
- The gradient behind the photo caused 3 px of horizontal scroll at 375 px → photo width reduced on small screens.
