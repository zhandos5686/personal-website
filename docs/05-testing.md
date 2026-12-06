# T6. Testing, Security and Quality

Test environment (local): Windows 11, Chromium-based browser pane of the Claude desktop app, `py -m http.server`, viewports 1000 px (desktop) and 360/375 px (phone), light and dark themes. Date: 2026-12-04.
Deployed-site tests were run after upload to InfinityFree. Tests that were not run before submission are marked ❌ not run.

## 1. Automated checks — `py tests/check.py`

| ID | Check | Result |
|----|-------|--------|
| S-01 | Doctype, UTF-8 and `<html lang>` on every page | ✅ PASS |
| S-02 | Exactly one `<h1>` per page | ✅ PASS |
| S-03 | Unique, non-empty `<title>` | ✅ PASS |
| S-04 | Meta description on every page | ✅ PASS |
| S-05 | Every `<img>` has `alt` | ✅ PASS |
| S-06 | Landmarks + skip link | ✅ PASS |
| S-07 | No inline scripts/styles/handlers, no `innerHTML` (CSP-compatible, XSS-safe) | ✅ PASS |
| S-08 | Every `data-i18n` key exists in `kk.js` and `ru.js` | ✅ PASS |
| S-09 | No empty translations | ✅ PASS |
| S-10 | Kazakh dictionary uses Kazakh-specific letters | ✅ PASS |
| S-11 | All internal links, scripts, styles, images and anchors exist | ✅ PASS |
| S-12 | Each page < 1 MB in total | ✅ PASS (≈ 120 KB) |
| S-13 | Colour tokens contrast ≥ 4.5:1 (light and dark) | ✅ PASS |
| S-14 | No student ID, phone, birth date or GPA in public files | ✅ PASS |

Output of the last run: `14 checks, 14 passed, 0 failed`.

## 2. Functional and non-functional tests

| Test | What was done | Expected | Actual | Result |
|------|---------------|----------|--------|--------|
| T-01 Navigation | Parsed each of 6 pages, fetched every nav link, checked `aria-current` | All links 200, current page marked | All 200; each page marks itself | ✅ |
| T-02 Language switch | On Home clicked RU, then EN | Texts, `<title>`, meta description, `alt`, `<html lang>` change; same page; button `aria-pressed` | All changed; path unchanged; `lang=ru`/`en` | ✅ |
| T-03 Language memory | Chose RU, opened `projects.html` without `?lang`; reopened site after restart | Page opens in RU | Opened in RU (and in KK after restart, the last choice) | ✅ |
| T-04 Browser language | Fresh visit with Russian browser language, empty storage | Site opens in RU | Opened in RU | ✅ |
| T-05 Responsive 360 px | All 7 pages at 360×740, measured `scrollWidth` and font sizes | No horizontal scroll; paragraphs ≥ 16 px | 1st run: Home 378 px wide (photo gradient), course text 14.9 px → **DEF-02, DEF-04**. After fix: 360 px on all pages, paragraphs 16 px, labels ≥ 12 px | ✅ after fix |
| T-06 Mobile menu | 360 px: click menu, press Escape | Opens; Escape closes and returns focus to button | expanded=true/display block → Escape: closed, focus on button | ✅ |
| T-07 Keyboard | Tab from top of Home | Skip link first; visible focus; order = visual order | Skip link + 2.4 px outline OK; **language buttons received focus before the menu although shown after it → DEF-05**. After fix order matches | ✅ after fix |
| T-08 Form: empty | Submit empty form (RU) | 3 errors in Russian, status, focus to first field | "Введите ваше имя." etc., focus on name | ✅ |
| T-09 Form: invalid e-mail | name ok, e-mail `bad@`, message ok (KK) | Only e-mail error | Only e-mail error in Kazakh | ✅ |
| T-10 Form: valid | Valid data | E-mail app opens with subject/body | Shows "e-mail not available yet" because no public address is set; the e-mail app path was not tested | ❌ not run |
| T-11 Errors follow language | Errors shown, switched RU → KK | Errors re-translated | Re-translated | ✅ |
| T-12 404 page | Opened `/404.html?lang=ru` locally | Translated page, link Home | OK locally. Live site 2026-12-04: `/no-such-page` returns status 404 with the custom page | ✅ |
| T-13 Kazakh typography | KK version of Courses at 375 px | Kazakh letters render in the same sans-serif font | 1st run: serif fallback for `lang="kk"` → **DEF-01**; after fix OK | ✅ after fix |
| T-14 Themes | Light and dark system theme | Readable, consistent | OK (screenshots) | ✅ |
| T-15 Without JavaScript | `noscript.css` + English text in HTML | Content in English, navigation visible | Verified by code review and S-08/S-11 | ✅ |
| T-16 Cross-browser | Chrome, Firefox, Edge desktop; Safari/Chrome on phone | Same behaviour | 2026-12-06: Chrome and Edge (Windows) on the live site — same layout, kk/ru/en work (screenshots 1, 7). Firefox is not installed on my computer; real phone browsers were not checked, only an emulated phone size (screenshots 2, 3) | ◐ partial |
| T-17 Lighthouse | Chrome DevTools → Lighthouse (mobile) on the live URL | Accessibility ≥ 90, Performance ≥ 85 | Not run before submission. Page weight is checked by S-12 instead | ❌ not run |
| T-18 HTTPS | Open `http://` address of the live site | 301 to `https://`, valid certificate | 2026-12-04: `http://` redirected to `https://`, certificate valid (InfinityFree system-wide certificate) | ✅ |
| T-19 Live Cyrillic/UTF-8 | Open all 3 languages on the live site | No broken characters | 2026-12-04: Home in kk (`<html lang="kk">`, ә ғ қ ң ө ұ ү і shown in Segoe UI), Courses in ru, Contact in en; no console or CSP errors | ✅ |
| T-20 User test | Another person completes 4 tasks (find KBTU major, switch to Kazakh, open a project on GitHub, find Telegram) on their phone | Done without help | Not done before the deadline | ❌ not run |

## 3. Requirements traceability

| AC | Requirement | Tests | Status |
|----|-------------|-------|--------|
| AC-01 | FR-01 | T-14, T-05 (screenshots of first screen) | ✅ |
| AC-02 | FR-11 | T-01 | ✅ |
| AC-03 | FR-02, FR-03 | T-02 | ✅ |
| AC-04 | FR-03 | T-03, T-04 | ✅ |
| AC-05 | NFR-08 | T-02, S-01 | ✅ |
| AC-06 | FR-04 | T-01, S-08 (content present in 3 languages) | ✅ |
| AC-07 | FR-05, NFR-04 | S-14, visual check of Courses | ✅ |
| AC-08 | FR-07 | S-11, visual check of Projects | ✅ |
| AC-09 | FR-06 | visual check of Activities | ✅ |
| AC-10 | FR-10 | T-08, T-09, T-11 | ✅ |
| AC-11 | FR-10 | T-10 | ❌ not run (no public e-mail) |
| AC-12 | FR-09, NFR-04 | S-11 (`contact.html#privacy`) | ✅ |
| AC-13 | NFR-01 | T-05 | ✅ |
| AC-14 | NFR-01 | T-06 | ✅ |
| AC-15 | NFR-03 | T-07 | ✅ |
| AC-16 | NFR-03 | S-02, S-03, S-05, S-06 | ✅ |
| AC-17 | FR-12 | T-12 | ✅ |
| — | NFR-05 Security | S-07, T-18, review R-4/R-5 | ✅ |
| — | NFR-06 Performance | S-12, T-17 | ◐ S-12 ✅, Lighthouse not run |
| — | NFR-09 Compatibility | T-16 | ◐ Chrome, Edge ✅; Firefox and real phones not tested |

## 4. Defects found and fixed

| ID | Found by | Defect | Fix | Verified |
|----|----------|--------|-----|----------|
| DEF-01 | T-13 | With `lang="kk"` Chromium on Windows mapped `system-ui` to a serif font | Named fonts ("Segoe UI", Roboto, Noto Sans) placed before `system-ui` | T-13 rerun |
| DEF-02 | T-05 | Gradient behind the photo made Home 378 px wide on a 375 px phone | Photo width `min(340px, 100% - 24px)` | T-05 rerun: 360/360 |
| DEF-03 | Review R-2 | Mobile menu briefly expanded until JS loaded; without JS the menu logic depended on a `.js` class | Menu collapsed by default on phones; `css/noscript.css` shows it when JS is off | T-06, T-15 |
| DEF-04 | T-05 | Course descriptions 14.9 px, below AC-13 | Set to 16 px; AC-13 refined for small labels (≥ 12 px) | T-05 rerun |
| DEF-05 | T-07 / Review R-1 | Keyboard focus order differed from visual order in the header | Removed CSS `order` on the language switcher on desktop | T-07 rerun |

## 5. Security and dependability review

| Area | Status |
|------|--------|
| HTTPS | `.htaccess` forces HTTPS (also behind InfinityFree proxy via `X-Forwarded-Proto`); free subdomains use InfinityFree's automatic system-wide certificate → T-18 ✅. Live check 2026-12-04: CSP, X-Content-Type-Options, Referrer-Policy, X-Frame-Options and Permissions-Policy headers are sent; `/docs/` returns 404 |
| Input validation | Client-side validation of length and e-mail format; line breaks removed from the name before it goes into the subject; values only URL-encoded into `mailto:`; nothing reaches the server |
| XSS | Translations and messages inserted only with `textContent`/`setAttribute` (S-07); CSP `script-src 'self'; style-src 'self'` in `.htaccess` |
| Secrets | No API keys, passwords or FTP credentials in the repository; `.gitignore` excludes `.env` and `ftp-credentials*` |
| Authentication | Not implemented on purpose (D-03): no private area, so nothing to protect |
| Graceful failure | No JS → full English site (T-15); missing translation → English + console warning; storage blocked → language still works for the session; custom 404 |
| Clickjacking / sniffing | `X-Frame-Options: DENY`, `frame-ancestors 'none'`, `X-Content-Type-Options: nosniff` (if the host enables `mod_headers`) |
| Backup | Source in Git (local + GitHub remote) and a release archive (T8) |
| Privacy | S-14; no analytics; the site sets no cookies (the host's `__test` anti-bot cookie is disclosed in the privacy text, R2-2); documents and student ID never uploaded (`docs/` is not deployed) |
