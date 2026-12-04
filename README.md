# Zhandos Makhanbetzhan — personal website

Personal website for TSIS #01 (Software Engineering, KBTU): three languages (Kazakh, Russian, English), responsive, plain HTML/CSS/JS, hosted on InfinityFree.

## Structure
| Path | What it is |
|------|-----------|
| `index.html`, `education.html`, `courses.html`, `activities.html`, `projects.html`, `contact.html`, `404.html` | Pages. English text is written in the HTML. |
| `i18n/kk.js`, `i18n/ru.js` | Kazakh and Russian dictionaries (`key → text`). |
| `js/i18n.js` | Language detection and switching (`data-i18n`, `data-i18n-attr`). |
| `js/nav.js` | Mobile menu, footer year, reveal animations. |
| `js/contact-form.js` | Form validation and `mailto:` link. |
| `css/styles.css` | Design tokens, layout, components, dark mode. |
| `.htaccess` | HTTPS redirect, custom 404, security headers. |
| `docs/` | Report sources: requirements, privacy review, design, UML (Mermaid/PlantUML). |

## Run locally
```
py -m http.server 8000
```
Open http://localhost:8000. Opening `index.html` directly from disk also works.

## Edit content
1. Change the English text in the HTML element that has `data-i18n="some.key"`.
2. Change the same key in `i18n/kk.js` and `i18n/ru.js`.
3. Open the page in each language. A missing translation is shown in English and reported in the browser console as `[i18n] missing …`.

## Deploy (InfinityFree)
1. Create a free account and a free subdomain (this site: `zhandos-makhanbetzhan.freepage.cc`).
2. Upload everything **except** `docs/`, `tests/`, `tools/`, `.git/`, `README.md`, `AGENTS.md` into `htdocs/` with the File Manager or FTP.
3. Enable the free SSL certificate and open the `https://` address.
4. Check every page in all three languages, on desktop and on a phone.

## Tests and report
```
py tests/check.py
py tools/build_report.py <student-id> ../submission
```
The first command runs 14 static checks. The second builds `01_Report.pdf` from `docs/` (needs Google Chrome). The student ID is passed only on the command line and is never stored in the repository.

## Licence
Code: MIT (see `LICENSE`). Texts and photo: © Zhandos Makhanbetzhan, all rights reserved.
