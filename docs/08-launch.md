# T8. Deployment and Launch

## 1. Deployment steps

1. Created a free InfinityFree account and the free subdomain **zhandos-makhanbetzhan.freepage.cc**. No domain or hosting was bought.
2. HTTPS: InfinityFree no longer issues separate certificates for free subdomains; they are covered automatically by the host's system-wide certificate. HTTPS worked on 2026-12-04 without extra steps.
3. Uploaded the release to `htdocs/` with the InfinityFree **File Manager** ("Upload & Extract" of one ZIP, so the folder structure was kept), then deleted the host's placeholder `index2.html`. Uploaded:
   - all `*.html` pages;
   - the `css/`, `js/`, `i18n/` and `assets/` folders;
   - `.htaccess`.

   Not uploaded: `docs/`, `tests/`, `.git/`, `README.md`, `AGENTS.md`.
4. Opened the public HTTPS address and repeated the deployed-site tests (T-12, T-16…T-19 in `05-testing.md`).

## 2. Launch record

| Item | Value |
|------|-------|
| Public URL | https://zhandos-makhanbetzhan.freepage.cc |
| Final commit (deployed site files) | `5c77e76` (redeployed 2026-12-06 after review round 2; first launch: `b2d1f72`) |
| Release tags | `v1.0` (first launch, 2026-12-04), `v1.1` (review round 2 fixes, 2026-12-06) |
| Launch date | 2026-12-04; update 2026-12-06 |
| Repository | https://github.com/zhandos5686/personal-website |

## 3. Launch evidence (screenshots)

| # | Screenshot | File |
|---|------------|------|
| 1 | Home page, desktop, address bar shows `https://` | [TODO] |
| 2 | Same page in Kazakh on a phone | [TODO] |
| 3 | Courses page in Russian on a phone | [TODO] |
| 4 | Contact form showing validation errors | [TODO] |
| 5 | Lighthouse report (mobile) | [TODO] |
| 6 | Custom 404 page on the live site | [TODO] |

## 4. Hosting limitations

- **Anti-bot check.** The free plan shows a short JavaScript check on the first visit. Automated tools without JavaScript (some link checkers, `curl`) see the check page, not the site.
- **No PHP `mail()`.** The contact form therefore opens the visitor's e-mail app (D-03).
- **Daily hit limits and ads.** The free plan has limits on daily hits and processes. Ads may appear on the host's own error pages, but not on my pages.
- **Response headers.** `mod_headers` may be disabled. The security headers in `.htaccess` would then be ignored. Checked on 2026-12-04: all five headers (CSP, X-Content-Type-Options, Referrer-Policy, X-Frame-Options, Permissions-Policy) are sent by the live site.
- **SSL.** Custom certificates are not available for free subdomains; the host's shared certificate is used.
- **Host cookie.** InfinityFree's anti-bot check sets a `__test` cookie for every visitor. It is disclosed in the privacy text (review R2-2).

## 5. Update 2026-12-06

After review round 2 (`06-agentic-review.md`) the 11 changed files (7 pages, `.htaccess`, `css/styles.css`, `i18n/kk.js`, `i18n/ru.js`) were uploaded again through the File Manager ("Upload & Extract", existing files overwritten). Checked on the live site: `Strict-Transport-Security` header sent, new privacy text in kk/ru/en, full language names on the switcher buttons, custom 404 still works.
