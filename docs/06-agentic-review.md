# T7. Agentic Code Review

**Agent:** Claude Code (desktop app), model Claude Opus 5.5. **Date:** 2026-12-04. **Commit reviewed:** `68ec22b`.

**Context given to the agent** (context engineering): `docs/01-requirements.md` (FR/NFR/AC), `docs/03-design.md` (D-01…D-04), `AGENTS.md` (conventions and privacy rules), the repository map from `README.md`, and all files in `js/`, `css/`, `*.html`, `.htaccess`.

**Prompt (summary; the exact text goes to `03_AI_Evidence.pdf`):** Review the code against the requirements, security, accessibility and maintainability. For each finding give the file, the problem, the requirement it affects and a proposed fix. I verify every finding myself before applying it.

## Findings and decisions

| ID | Finding (agent) | Affects | Decision | My verification / reason |
|----|-----------------|---------|----------|--------------------------|
| R-1 | In the desktop header, `.lang-switch { order: 3 }` places the language buttons after the menu visually, but they come before it in the DOM, so the Tab order differs from what is seen. | NFR-03, AC-15 (WCAG 2.4.3) | ✅ **Accepted** | Reproduced in T-07: after the brand link, Tab went to KK/RU/EN before "Home". Removed the `order` rule. Rerun: the order matches the visual layout. |
| R-2 | The mobile menu is collapsed only when `nav.js` has added the `.js` class. Because scripts are deferred, the full menu flashes open on phones before collapsing. | NFR-01, NFR-02 | ✅ **Accepted** | Collapsed by default in CSS. For visitors without JavaScript, `css/noscript.css` is loaded via `<noscript>` and shows the menu. An inline `<style>` would break the CSP, so a separate file is used. Verified in T-06 and T-15. |
| R-3 | `prefers-reduced-motion` disables only the scroll-reveal animation. Hover transforms and transitions on buttons and cards still move. | NFR-03 | ✅ **Accepted** | Added a reduced-motion block that removes transitions and hover transforms. Checked in CSS; the reveal animation was already skipped in `nav.js`. |
| R-4 | `color-mix()` and `backdrop-filter` in the sticky header are not supported by older browsers. Proposed fix: remove both and use a solid background. | NFR-09 | ✏️ **Corrected** | The problem is real: without `color-mix()` the background is invalid and the sticky header becomes transparent over the text. Removing the effect is not necessary. I kept it and added `background: var(--bg)` before it as a fallback. Browsers that do not understand `color-mix()` use the solid colour. |
| R-5 | The message limit of 2000 characters can produce `mailto:` links longer than some e-mail clients accept. Cyrillic grows about 6× when URL-encoded. Proposed fix: replace `mailto:` with a PHP form that sends mail. | FR-10, AC-11 | ✏️ **Corrected** | The length problem is real: 2000 Cyrillic characters ≈ 12 000 URL characters. A PHP form is not possible: `mail()` is disabled on InfinityFree free hosting, and D-03 excludes a backend. I lowered the limit to 1000 characters in the JS, the `maxlength` and the error message in all 3 languages. |
| R-6 | Language buttons are 40×32 px. Proposed fix: make them at least 44×44 px, as recommended for touch targets. | NFR-03 | ❌ **Rejected** | WCAG 2.2 AA (2.5.8) requires at least 24×24 px, which 40×32 px already meets. 44 px is AAA. At 360 px the header already holds the logo, the switcher and the menu button. Bigger buttons push the switcher onto a second row (tested at 360 px). The buttons also have 3 px padding inside a pill, so the clickable area is separated. |
| R-7 | `i18n.js` writes absolute URLs (with host) into internal links. | Maintainability | ❌ Not changed (informational) | This only happens in the browser at runtime, and the HTML files keep relative links. Works on `file://`, localhost and the live domain (checked T-01, T-03). |

**Summary:** 3 accepted, 2 corrected, 2 rejected/not changed. All changes are in the commit "Apply agentic review fixes and add tests".
