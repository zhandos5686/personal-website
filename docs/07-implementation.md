# T4–T5. Vibe-Coded Implementation and Three-Language Experience

## 1. AI-assisted workflow

| Step | What I gave the assistant | What it produced | What I checked or changed |
|------|---------------------------|------------------|----------------------------|
| Brief | The assignment slides | Summary of the 8 tasks and submission rules | Compared with slides 17–53 |
| Requirements & design | "Let's start" + the summary | T1–T3 drafts with FR/NFR/US/AC IDs, sitemap, wireframes, UML | Answered the content questions (education, interests, projects, links) |
| **Initial implementation prompt** | My personal details, the unofficial transcript (PDF) and my photo | **First usable version:** 7 pages, `kk.js`/`ru.js`, CSS, JS, `.htaccess` | Grades, GPA, birth date, student ID and team members' names were left out on purpose. I check every fact and the Kazakh text |
| Testing & review | "Continue" | `tests/check.py`, browser tests, review findings | Each finding reproduced before fixing (see 05, 06) |

The exact initial prompt and the first usable output are saved in `03_AI_Evidence.pdf` (exchange 3).

Context engineering: the assistant always worked with the requirement IDs, the design decisions, `AGENTS.md` (conventions and privacy rules) and the real project files. Vague prompts like "make me a website" were not used.

## 2. Repository

- Repository: https://github.com/zhandos5686/personal-website
- Commit history follows the tasks:

| Commit | Content |
|--------|---------|
| `b4dc050` | Requirements, privacy review and design docs (T1–T3) |
| `68ec22b` | First vibe-coded version of the three-language site (T4, T5) |
| `596d829` | Agentic review fixes and tests (T6, T7) |
| `1f4e0ce`, `78d920a` | Deployment rules: exclude `tests/` and `docs/` |

- `README.md` explains the structure, how to run, edit content and deploy. `AGENTS.md` lists the scope, conventions, privacy rules and checks for AI agents.
- Inspection of generated code:
  - **Removed:** the unused Google Fonts plan (a privacy risk) and the planned `en.json` (English is now taken from the HTML).
  - **Checked against facts:** project descriptions were taken from the READMEs of my repositories (for example ROC AUC 0.75 and about 97,000 matches). Items the assistant could not verify were marked for me to confirm: the official school name, the course descriptions and my role in the team project. No factual corrections were recorded after this check.
  - **Not included:** secrets, external packages, trackers.

## 3. Code structure

- **Semantic HTML:** `header`/`nav`/`main`/`footer`, one `h1` per page, lists for cards, `dl` for education facts, `figure` for the photo, labelled form fields.
- **Maintainable CSS:** design tokens in `:root`, a dark theme through `prefers-color-scheme`, components (`.card`, `.timeline`, `.course`, `.project`), mobile-first media queries. No framework (D-04).
- **JavaScript, three small modules:**
  - `i18n.js`: language switching;
  - `nav.js`: mobile menu, footer year, reveal animation;
  - `contact-form.js`: validation and `mailto:`.

  No dependencies and no `innerHTML`.
- **Content separate from presentation:** all Kazakh and Russian text is in `i18n/*.js`. English is the HTML text itself.

## 4. Three-language experience (T5)

- **Complete coverage:** 188 keys, including navigation, buttons, page titles, meta descriptions, the photo `alt`, ARIA labels, validation and status messages. Test S-08 fails if any key is missing in `kk` or `ru`.
- **Switching from every page:** the KK/RU/EN switcher sits in the header of every page. The visitor stays on the same page. The choice is saved, and internal links carry `?lang=`.
- **Correct page language:** `<html lang>` changes to `kk`, `ru` or `en`. All files are UTF-8 (`<meta charset>` and `AddDefaultCharset` in `.htaccess`).
- **Kazakh letters:** ә ғ қ ң ө ұ ү і are checked by S-10. A font defect for `lang="kk"` was found and fixed (DEF-01).
- **Consistent terms in all three languages:** KBTU / ҚБТУ / КБТУ; SITE; Information Systems / Ақпараттық жүйелер / Информационные системы; ENT / ҰБТ / ЕНТ. Course names follow the official transcript.
- **Translation review:**
  - Russian: reviewed by me.
  - Kazakh: drafted with AI help; no separate review by another native speaker was done before submission.
  - Machine-assisted drafts were edited where they sounded unnatural.
