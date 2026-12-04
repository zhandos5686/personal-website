# Instructions for AI coding agents

## Scope
Static personal website: 7 pages, 3 languages (kk, ru, en). No backend, no database, no login, no analytics, no build step.
Requirements and acceptance criteria: `docs/01-requirements.md` (FR-xx, NFR-xx, US-xx, AC-xx). Design decisions: `docs/03-design.md` (D-01 … D-04).

## Conventions
- Every visible string needs `data-i18n="area.key"` (or `data-i18n-attr="attr:key"`) and an entry with the same key in **both** `i18n/kk.js` and `i18n/ru.js`.
- `data-i18n` goes only on elements without child elements (text is replaced with `textContent`).
- Never insert text as HTML (`innerHTML`) and never add inline `<script>` or `style=""`: the CSP in `.htaccess` blocks them.
- Header and footer are repeated in every page. Change them in all 7 files.
- Colours and spacing only through CSS custom properties in `:root`. Both light and dark themes must keep contrast ≥ 4.5:1.
- Plain JavaScript (ES2015+ that runs in current browsers), no dependencies.

## Privacy rules (must never be broken)
No grades/GPA, student ID, date of birth, address, phone number, documents, or names/photos of other people. Do not invent achievements or skills: every fact must come from the owner.

## Checks before finishing
1. `py -m http.server 8000` and open every page in kk, ru and en: no `[i18n] missing` warnings in the console.
2. 360 px width: no horizontal scroll, the menu opens and closes (also with Escape).
3. Contact form: empty submit shows three errors in the current language, an invalid e-mail is rejected.
4. Keyboard only: skip link, visible focus on every link, button and field.
