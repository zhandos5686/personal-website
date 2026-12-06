# T2. Content, Privacy and Ethical Review

## 1. Content inventory

Status: ✅ ready · ✏️ drafting · ⏳ missing. Every text item exists in **kk / ru / en**.

| ID | Page | Item | Source / owner | kk | ru | en |
|----|------|------|----------------|----|----|----|
| C-01 | Home | Name, major, one-line summary | Author | ✏️ | ✏️ | ✅ |
| C-02 | Home | Profile photo (studio portrait, `assets/img/zhandos.jpg`) | Author's own studio portrait, supplied by the author for publication on this site | — | — | — |
| C-03 | Home | Future study and career plans | Author | ✏️ | ✏️ | ✅ |
| C-04 | Education | KBTU, SITE, Information Systems, 3rd year, English-taught | Author | ✏️ | ✏️ | ✅ |
| C-05 | Education | School-Lyceum No. 15 named after Duisenov, Kyzylorda, graduated 2024 | Author (name as given by the author) | ✏️ | ✏️ | ✅ |
| C-06 | Courses | 23 completed subjects (4 semesters) + 6 in progress; names from the official transcript, short descriptions written by the author | Author / KBTU transcript (grades removed) | ✏️ | ✏️ | ✅ |
| C-07 | Activities | Hobbies: football (FC Barcelona, UCL play-offs), Dota 2 (quit) | Author | ✏️ | ✏️ | ✅ |
| C-08 | Activities | Achievements: ENT 2024 maths 50/50 (127 total); daily LeetCode practice (SQL, pandas) | Author; no certificate images | ✏️ | ✏️ | ✅ |
| C-09 | Activities | Self-study: Kaggle, Braincode ML course (Tech Orda), university team project | Author | ✏️ | ✏️ | ✅ |
| C-10 | Projects | Dota Match Analyzer, Batch Prediction Pipeline, English Learning Platform (team), this website | Author's public GitHub repositories; team members not named | ✏️ | ✏️ | ✅ |
| C-11 | Contact | GitHub, LinkedIn, Telegram username, LeetCode profile | Author | ✏️ | ✏️ | ✅ |
| C-12 | Contact | Privacy statement | Author | ✏️ | ✏️ | ✅ |
| C-13 | All | Navigation labels, buttons, form validation messages, page titles, meta descriptions | Author (`i18n/kk.js`, `i18n/ru.js`) | ✏️ | ✏️ | ✅ |
| C-14 | All | Icons, favicon | Own inline SVG | — | — | — |
| C-15 | All | Fonts | System font stack (Segoe UI / Roboto / Noto Sans); nothing downloaded, so no third-party requests | — | — | — |
| C-16 | 404 | Error message | Author | ✏️ | ✏️ | ✅ |

✏️ for kk/ru = machine-assisted draft that the author and a native speaker must review (Task 5).

## 2. Classification of personal details

| Detail | Class | Reason |
|--------|-------|--------|
| Full name | Public | Needed to identify the site owner |
| University, faculty, major, year | Public | Required content |
| Previous high school name and city | Public | Required content; no class/teacher names |
| Completed subject names and descriptions | Public | Required content |
| Grades, GPA, transcript | **Omitted** | Explicitly forbidden by the brief |
| Student ID number | **Omitted** | Private identifier (may appear only in the subdomain if the author chooses; see note) |
| Date of birth, IIN, passport data | **Omitted** | Private identifiers |
| Home address, phone number | **Omitted** | Forbidden by the brief; risk of stalking/spam |
| Personal e-mail | **Private** | Not shown on the page; a separate public e-mail is not set up yet, so the contact form refers visitors to Telegram and LinkedIn |
| Date of birth (on transcript) | **Omitted** | Private identifier |
| GPA goals ("above 3.0") | **Omitted** | GPA is a grade; plans are described without numbers |
| ENT score (maths 50/50, total 127) | Public | School-leaving test result chosen by the author as an achievement; not a university grade |
| Names of team members in the web project | **Omitted** | Third-party data; only "team of 3" is shown |
| Profile photo of the author | Public | Author's own photo, author consents |
| Photos with other people | **Omitted** (or Public only with written consent of every person) | Third-party consent required |
| Certificates / diplomas (images) | **Omitted** | Contain names, numbers, signatures; only the title and year are listed |
| Hobbies, interests | Public | Required content, low risk |
| GitHub / LinkedIn profiles | Public | Professional links; checked that they expose nothing private |
| Exact daily schedule, current location | **Omitted** | Safety risk |

> Note on the subdomain: if the subdomain uses the student ID (e.g. `ID.freedev.app`), the ID becomes public. Decision: the name-based subdomain `zhandos-makhanbetzhan.freepage.cc` is used, so the student ID stays private.

## 3. Privacy and ethical risk assessment

| Risk | Description | Mitigation |
|------|-------------|-----------|
| Oversharing | Personal details can be combined to locate or impersonate the student. | Classification table above; final privacy check before each deployment; no address, phone, ID, schedule. |
| Copyright | Photos, icons, fonts or templates taken from the internet may be protected. | Only own photos; icons and fonts with open licences (listed in `LICENSES.md`); no copied templates. |
| False claims | AI assistants may invent achievements, skills or descriptions ("fabricated claims"). | Every generated sentence is checked against real facts; unverifiable statements are removed. |
| Bias in generated text | Generated text may use stereotypes, exaggerated self-promotion or culturally inappropriate wording, especially in machine-translated Kazakh/Russian. | Neutral, factual tone; translations reviewed by the author and a native speaker. |
| Account security | Hosting, GitHub and e-mail accounts could be compromised and the site defaced. | Unique strong passwords, 2FA on GitHub and e-mail, no credentials in the repository, FTP password never committed. |
| Third-party data | Names/photos of classmates, teachers or family. | Not published without explicit permission. |
| Tracking | Analytics or embedded widgets may collect visitor data. | No analytics, no tracking cookies; only `localStorage` for the language choice (no personal data). |

## 4. Contact method

- A **separate public e-mail** (e.g. `firstname.lastname.dev@gmail.com`) is used instead of the personal one, so spam or exposure does not affect personal accounts.
- Contact form works **client-side only**: it validates input and opens the visitor's own e-mail client (`mailto:`). The site stores and sends nothing, so no visitor data is collected.
- Professional links: GitHub (zhandos5686), LinkedIn, Telegram username @zhankenti (not the phone number), LeetCode profile.

### Privacy statement (draft, EN)
> This website does not use analytics or trackers and does not store any data about visitors. The free hosting (InfinityFree) sets one technical cookie (`__test`) to protect the site from bots; the website itself does not use cookies. The contact form only opens your own e-mail application; nothing is sent to or saved on this server. Your language choice is remembered only in your browser.
