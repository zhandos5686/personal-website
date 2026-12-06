# T1. Requirements Baseline and Agile Plan

> Project: Personal website (TSIS #01, Software Engineering, KBTU)
> Author: Zhandos Makhanbetzhan, SITE, Information Systems, 3rd year (student ID only in the submitted PDF)
> Version: 0.1 (baseline before code generation), 2026-12-04

## 1. Context

### 1.1 Target audience
| ID | Audience | What they want |
|----|----------|----------------|
| A-1 | Course teacher / reviewer | Check that the required content is present, in three languages, and that the site works |
| A-2 | Potential internship employers and recruiters | Learn quickly who the student is, what they study and what they can do |
| A-3 | Fellow students and club members | Find projects, activities and a way to get in touch |
| A-4 | Family and friends (Kazakh/Russian speakers) | Read about the student's studies in their own language |

### 1.2 User goals
- G-1: Understand who the student is within 10 seconds of opening the home page.
- G-2: Read the education path (high school → KBTU, major) and completed subjects.
- G-3: See evidence of skills: projects, achievements, activities.
- G-4: Read everything in Kazakh, Russian or English and switch at any time.
- G-5: Contact the student without the student exposing private data.

### 1.3 Scope
**In scope**
- Static multi-page website: Home, Education, Courses, Activities, Projects, Contact.
- Full content in Kazakh (kk), Russian (ru) and English (en).
- Responsive layout (320 px phones up to 1920 px desktops).
- Client-side contact form that validates input and opens the visitor's e-mail client.
- Deployment on InfinityFree free hosting with a free subdomain over HTTPS.

**Out of scope (exclusions)**
- Login / authentication and any restricted area (see Risk R-4 and design decision D-03).
- Server-side database, CMS or admin panel.
- Blog, comments, analytics or tracking cookies.
- Paid domain, paid hosting, paid AI subscriptions.
- Grades, transcripts, ID numbers, home address, phone number, documents.

### 1.4 Constraints
| ID | Constraint |
|----|------------|
| C-1 | Hosting: InfinityFree free plan (static files + limited PHP, `mail()` is not available, no Node.js runtime). |
| C-2 | Budget: 0 ₸. Only free tiers of tools and AI assistants. |
| C-3 | Deadline: 2026-12-06 23:59:59. |
| C-4 | Individual work; every line must be explainable by the author. |
| C-5 | Truthful content only; nothing private published. |

### 1.5 Risks
| ID | Risk | Likelihood | Impact | Mitigation |
|----|------|-----------|--------|-----------|
| R-1 | Time shortage before the deadline | High | High | Small backlog, MVP first (Iteration 1), polish second |
| R-2 | Poor-quality machine translation into Kazakh | Medium | Medium | Author reviews every string; native speaker checks kk text |
| R-3 | Oversharing personal data | Medium | High | Content classification table in T2; privacy review before deploy |
| R-4 | Insecure "fake" login | Low (excluded) | High | Authentication excluded from scope |
| R-5 | AI generates fabricated claims or unused code | High | Medium | Manual inspection of every generated file; agentic review in T7 |
| R-6 | InfinityFree limits (HTTPS activation delay, file size, ads on error pages) | Medium | Medium | Activate free SSL early; keep assets small; test the live URL |
| R-7 | Similarity with other students' sites | Medium | High | Own design, own text, own photos; no shared templates |

## 2. Functional requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-01 | The site shall have a Home page with a short introduction (name, major, one-sentence summary), a photo or avatar, and links to all other sections. | Must |
| FR-02 | The site shall provide a language selector (KK / RU / EN) visible on every page in the header. | Must |
| FR-03 | Switching the language shall keep the visitor on the same page and remember the choice for later visits. | Must |
| FR-04 | The Education page shall show KBTU, the major/faculty, year of study and the previous high school. | Must |
| FR-05 | The Courses page shall list completed subjects grouped by semester with a short description of what was learned (no grades). | Must |
| FR-06 | The Activities page shall show hobbies, achievements and extracurricular activities. | Must |
| FR-07 | The Projects page shall show projects or skill evidence with links only where safe to publish. | Must |
| FR-08 | The Home page shall show future study and career plans. | Must |
| FR-09 | The Contact page shall show professional links and a short privacy statement. | Must |
| FR-10 | The Contact page shall have a form (name, e-mail, message) that validates input in the current language and, when valid, opens the visitor's e-mail client with a pre-filled message. | Should |
| FR-11 | Every page shall have navigation to every main page, and the current page shall be highlighted. | Must |
| FR-12 | A custom 404 page shall guide the visitor back to Home in the chosen language. | Could |

## 3. Non-functional requirements

| ID | Category | Requirement (measurable) |
|----|----------|--------------------------|
| NFR-01 | Responsiveness | Layout works without horizontal scrolling from 320 px to 1920 px width; navigation collapses into a menu button below 768 px. |
| NFR-02 | Usability | A first-time visitor reaches any section in at most 2 clicks from Home; language switch takes 1 click. |
| NFR-03 | Accessibility | WCAG 2.1 AA basics: text contrast ≥ 4.5:1, all images have `alt`, full keyboard navigation with visible focus, semantic landmarks; Lighthouse Accessibility ≥ 90. |
| NFR-04 | Privacy | No grades, ID numbers, address, phone, documents or third-party photos without consent; no tracking cookies or analytics. |
| NFR-05 | Security | Site served only over HTTPS; no secrets in the repository; form input is validated and never inserted as HTML (`textContent` only). |
| NFR-06 | Performance | Each page loads under 2 s on a 4G connection; total page weight under 1 MB; images compressed (WebP/JPEG ≤ 200 KB each). Lighthouse Performance ≥ 85. |
| NFR-07 | Maintainability | Translations are stored separately from layout (`i18n/kk.js`, `i18n/ru.js`; English is the HTML source text); HTML/CSS/JS pass W3C/linters without errors; README explains how to edit content. |
| NFR-08 | Internationalisation | All pages UTF-8; `<html lang>` matches the active language; Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) render correctly on the live site. |
| NFR-09 | Compatibility | Works in the latest Chrome, Firefox, Edge and Safari (mobile). |

## 4. User stories and acceptance criteria

**US-01. Quick introduction**
As a recruiter, I want to see who the student is on the first screen, so that I can decide quickly whether to read more.
- AC-01: Given I open the Home page on a desktop or phone, When the page loads, Then I see the name, major, university and a one-sentence summary without scrolling.
- AC-02: Given I am on the Home page, When I look at the navigation, Then links to Education, Courses, Activities, Projects and Contact are visible (or in the menu on mobile).

**US-02. Read in my language**
As a Kazakh- or Russian-speaking visitor, I want to switch the language, so that I can read the site comfortably.
- AC-03: Given I am on any page, When I click "KK", "RU" or "EN", Then all texts, menu labels, buttons and the page title change to that language and I stay on the same page.
- AC-04: Given I chose a language earlier, When I open the site again or go to another page, Then the site opens in that language.
- AC-05: Given the language is changed, When I inspect the page, Then `<html lang>` equals `kk`, `ru` or `en`.

**US-03. Education path**
As a teacher, I want to see the student's education, so that I can verify the required content.
- AC-06: Given I open Education, When the page loads, Then I see KBTU, the major/faculty, the year of study and the previous high school.
- AC-07: Given I open Courses, When the page loads, Then I see completed subjects grouped by semester, each with a short description and no grades.

**US-04. Evidence of skills**
As an employer, I want to see projects and achievements, so that I can judge the student's skills.
- AC-08: Given I open Projects, When the page loads, Then each project shows a title, short description, technologies and a link if one is public.
- AC-09: Given I open Activities, When the page loads, Then I see hobbies, achievements and extracurricular activities in separate groups.

**US-05. Contact safely**
As a visitor, I want to contact the student, so that I can propose cooperation.
- AC-10: Given I am on Contact, When I submit the form with an empty field or an invalid e-mail, Then an error message in the current language appears next to the field and nothing is sent.
- AC-11: Given all fields are valid, When I press "Send", Then my e-mail client opens with the recipient, subject and message pre-filled.
- AC-12: Given I am on Contact, When I read the page, Then I see a privacy statement explaining what data is (not) collected.

**US-06. Mobile use**
As a student browsing on a phone, I want the site to be easy to use on a small screen, so that I do not need to zoom.
- AC-13: Given a 360 px wide screen, When I open any page, Then there is no horizontal scroll, paragraph text is at least 16 px and small labels (tags, course codes, footer note) are at least 12 px. *(Refined in iteration 2 after test T-05: the original "all text ≥ 16 px" also covered labels.)*
- AC-14: Given a screen under 768 px, When I tap the menu button, Then the navigation opens and every link is reachable.

**US-07. Accessible navigation**
As a keyboard or screen-reader user, I want proper structure, so that I can use the site without a mouse.
- AC-15: Given I use only the Tab key, When I move through a page, Then every link, button and form field gets a visible focus outline in a logical order.
- AC-16: Given a screen reader, When it reads a page, Then each page has a unique meaningful `<title>`, one `<h1>`, landmarks (`header`, `nav`, `main`, `footer`) and `alt` text for every informative image.

**US-08. Lost visitor**
As a visitor who opened a wrong link, I want a helpful error page, so that I can get back.
- AC-17: Given I open a non-existent URL, When the server responds, Then a 404 page in my language offers a link to Home.

## 5. Prioritised backlog

| # | Item | Covers | Priority | Estimate | Iteration |
|---|------|--------|----------|----------|-----------|
| B-01 | Requirements, content inventory, privacy review | T1, T2 | Must | 2 h | 1 |
| B-02 | Sitemap, wireframes, UML, architecture | T3 | Must | 2 h | 1 |
| B-03 | Page skeleton: header, nav, footer, layout, CSS tokens | FR-11, NFR-01 | Must | 1.5 h | 1 |
| B-04 | i18n engine: dictionaries (`i18n/*.js`), switcher, `lang`, memory | FR-02, FR-03, NFR-08 | Must | 1.5 h | 1 |
| B-05 | Content pages (Home, Education, Courses, Activities, Projects) in EN | FR-01, FR-04–FR-08 | Must | 2 h | 1 |
| B-06 | Deploy MVP to InfinityFree, enable HTTPS | C-1, NFR-05 | Must | 1 h | 1 |
| B-07 | KK and RU translations, review by native speaker | US-02, R-2 | Must | 2 h | 2 |
| B-08 | Contact page, form with validation, privacy statement | FR-09, FR-10 | Must | 1.5 h | 2 |
| B-09 | Accessibility & performance pass (Lighthouse, contrast, alt, images) | NFR-03, NFR-06 | Must | 1 h | 2 |
| B-10 | Testing (≥12 tests), traceability table, user test | T6 | Must | 2 h | 2 |
| B-11 | Agentic code review and fixes | T7 | Must | 1 h | 2 |
| B-12 | 404 page, subtle animations | FR-12 | Could | 0.5 h | 2 |
| B-13 | Final deploy, release tag, reflection | T8 | Must | 1 h | 2 |

### Iterations
- **Iteration 1 (MVP, 2026-12-04):** B-01 … B-06. Goal: a deployed English skeleton with working language switch.
- **Iteration 2 (Complete & verified, 2026-12-05 – 2026-12-06):** B-07 … B-13. Goal: complete three-language content, tests, review, final launch.

## 6. Supervision checkpoint log

| Checkpoint | Date | Feedback received | What changed |
|------------|------|-------------------|--------------|
| #01 Requirements approval | Not held | — | — |
| #02 Design approval | Not held | — | — |
| #03 Prototype review | Not held | — | — |
| #04 Quality review | Not held | — | — |
| #05 Launch review | Not held | — | — |

No separate checkpoint meetings with the teacher took place: the project was built in one short period (2026-12-04 – 2026-12-06), and the work is presented to the teacher at submission. Instead, each stage ended with a self-check: requirements and privacy review (T1–T2), rendered UML diagrams (T3), local browser tests of the first version (T4–T5), automated checks, browser tests and two agentic reviews (T6–T7), and tests on the live site (T8).
