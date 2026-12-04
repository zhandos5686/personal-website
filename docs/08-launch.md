# T8. Deployment and Launch

## 1. Deployment steps

1. Created a free InfinityFree account and the free subdomain **[TODO: e.g. zhandos-makhanbetzhan.freedev.app]**. No domain or hosting was bought.
2. Activated the free SSL certificate in the control panel. **[TODO: date when the certificate became active]**
3. Uploaded the release to `htdocs/` with **[TODO: File Manager / FileZilla FTP]**. Uploaded:
   - all `*.html` pages;
   - the `css/`, `js/`, `i18n/` and `assets/` folders;
   - `.htaccess`.

   Not uploaded: `docs/`, `tests/`, `.git/`, `README.md`, `AGENTS.md`.
4. Opened the public HTTPS address and repeated the deployed-site tests (T-12, T-16…T-19 in `05-testing.md`).

## 2. Launch record

| Item | Value |
|------|-------|
| Public URL | [TODO: https://….freedev.app] |
| Final commit | [TODO: `git rev-parse --short HEAD`] |
| Release tag | `v1.0` [TODO: `git tag -a v1.0 -m "TSIS 1 submission"`] |
| Launch date | [TODO: 2026-12-0X] |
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
- **Response headers.** `mod_headers` may be disabled. The security headers in `.htaccess` are then ignored. **[TODO: check with browser DevTools → Network → Response Headers]**
- **SSL timing.** The free SSL certificate can take some time to issue after the domain is added.
