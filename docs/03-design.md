# T3. Software Design and UML

## 1. Sitemap

```
/ (index.html) ─ Home: introduction, photo, short "about", future plans
├── education.html ─ KBTU (faculty, major, year) · previous high school
├── courses.html ─ completed subjects grouped by semester
├── activities.html ─ hobbies · achievements · extracurricular
├── projects.html ─ project cards with safe links
├── contact.html ─ professional links · contact form · privacy statement
└── 404.html ─ "page not found" + link to Home
```
Every page has the same header (logo/name, navigation, KK | RU | EN) and footer (© year, links, "last updated").
The language is not part of the URL path. It comes from `?lang=kk|ru|en`, then the saved choice, then the browser language, then English (see D-01).

## 2. Low-fidelity wireframes

### Desktop (≥ 1024 px)
```
┌──────────────────────────────────────────────────────────────┐
│ [Name]   Home Education Courses Activities Projects Contact  │
│                                              [KK][RU][EN]    │
├──────────────────────────────────────────────────────────────┤
│  ┌────────┐   H1: Hi, I'm [Name]                             │
│  │ photo  │   [Major] student at KBTU, Almaty                │
│  │        │   One-sentence summary                           │
│  └────────┘   [ See projects ]  [ Contact me ]               │
├──────────────────────────────────────────────────────────────┤
│  About me (2–3 short paragraphs)                             │
├──────────────────────────────────────────────────────────────┤
│  Future plans:  ▸ short-term   ▸ mid-term   ▸ long-term      │
├──────────────────────────────────────────────────────────────┤
│  Quick links: [Education] [Courses] [Activities] [Projects]  │
├──────────────────────────────────────────────────────────────┤
│ © 2026 [Name] · GitHub · LinkedIn · Privacy                  │
└──────────────────────────────────────────────────────────────┘
```

Courses page (desktop): a timeline with one column per semester
```
│  H1: Completed courses                                       │
│  ── Semester 1 ──────────────  ── Semester 2 ─────────────   │
│  ┌ Course card ─────────┐      ┌ Course card ─────────┐      │
│  │ Title                │      │ Title                │      │
│  │ What I learned (1–2) │      │ What I learned (1–2) │      │
│  └──────────────────────┘      └──────────────────────┘      │
```

### Mobile (< 768 px)
```
┌────────────────────────┐
│ [Name]   [KK|RU|EN] [≡]│   ≡ opens full-width menu
├────────────────────────┤
│      ┌──────┐          │
│      │photo │          │
│      └──────┘          │
│ H1: Hi, I'm [Name]     │
│ [Major] at KBTU        │
│ [ See projects ]       │
│ [ Contact me ]         │
├────────────────────────┤
│ About me               │
├────────────────────────┤
│ Future plans (stacked) │
├────────────────────────┤
│ Footer links           │
└────────────────────────┘
```

Contact page (mobile)
```
│ H1: Contact            │
│ GitHub · LinkedIn      │
│ Name   [__________]    │
│ E-mail [__________]    │
│  ⚠ error text here     │
│ Message[__________]    │
│ [ Send via e-mail ]    │
│ Privacy statement      │
```

## 3. Architecture

**Style:** static multi-page website with a client-side internationalisation module. No build step, no backend, no database. It is deployed by uploading files to InfinityFree.

```
personal-website/
├── index.html, education.html, courses.html, activities.html,
│   projects.html, contact.html, 404.html
├── css/styles.css          # design tokens (colours, spacing), layout, components
├── js/i18n.js              # language detection, dictionary loading, text replacement
├── js/nav.js               # mobile menu toggle, active-link highlight
├── js/contact-form.js      # validation + mailto builder
├── i18n/kk.js, i18n/ru.js  # Kazakh and Russian dictionaries (English = text in the HTML)
├── assets/img/             # compressed WebP/JPEG images
├── .htaccess               # force HTTPS, custom 404, security headers
├── docs/                   # report sources, diagrams
├── README.md, AGENTS.md, LICENSES.md
```

### Page/component structure
Each HTML page = `header` (brand, `nav`, language switcher) + `main` (page sections) + `footer`.
Reusable CSS components: `.card`, `.timeline`, `.tag`, `.btn`, `.section`.
The header and footer markup is repeated in every page. This is a deliberate choice without a build step, see D-02.

### Navigation
- A horizontal menu on desktop. On screens under 768 px it becomes a hamburger button (`aria-expanded`, `aria-controls`).
- The current page link gets `aria-current="page"` and is highlighted.
- Internal links keep the active language because `i18n.js` adds `?lang=xx` to them.

### Language-switching mechanism
1. In HTML every translatable element has a key and its English text, e.g. `<h1 data-i18n="home.hello">Hi, I'm Zhandos</h1>`. Attributes use `data-i18n-attr="alt:home.photoAlt"`. On start-up `i18n.js` reads these English texts into the `en` dictionary, so English is written only once.
2. `i18n.js` chooses the language in this order: URL `?lang` → `localStorage.lang` → `navigator.language` → `en`.
3. `i18n/kk.js` and `i18n/ru.js` are already loaded with the page (`<script defer>`). Texts are replaced with **`textContent`**, never as HTML, which prevents XSS. A missing translation falls back to English and is reported in the console.
4. It sets `<html lang>`, `document.title` and `<meta name="description">`, then marks the active button.
5. Internal links get `?lang=xx`, so a copied link opens in the same language. If JavaScript is off, the page shows English instead of blank keys.

### Storage approach
| Data | Where | Why |
|------|-------|-----|
| Page structure | HTML files | Simple and readable without JavaScript |
| English texts | HTML files | Works without JavaScript; one source of truth for English |
| Kazakh and Russian texts | `i18n/kk.js`, `i18n/ru.js` | One file per language; translators edit only these files |
| Language preference | `localStorage` key `lang` | Not personal data; no cookie banner needed |
| Images | `assets/img` | Static, compressed |
| Visitor messages | Not stored | Form opens the visitor's e-mail client |

See diagrams: [`diagrams/use-case.puml`](diagrams/use-case.puml), [`diagrams/sequence-language-switch.mmd`](diagrams/sequence-language-switch.mmd), [`diagrams/components.mmd`](diagrams/components.mmd).

```mermaid
flowchart LR
    Pages[HTML pages] --> I18N[i18n.js] -- reads --> DICT[(i18n/kk.js · ru.js)]
    I18N <--> LS[(localStorage)]
    Contact[contact.html] --> FORM[contact-form.js] -- mailto --> MAIL[[E-mail client]]
```

## 4. Design decisions and trade-offs

### D-01. Client-side i18n with JS dictionaries (instead of three copies of every page)
- **Option A:** separate folders `/kk/`, `/ru/`, `/en/` with full copies of each page.
- **Option B (chosen):** one set of pages. English is in the HTML; Kazakh and Russian are in `kk.js` / `ru.js`, and JavaScript swaps the texts.
- **Why `.js` and not `.json`:** dictionaries loaded with `<script>` need no `fetch()`. They work when the page is opened from disk (`file://`) and are not affected by InfinityFree's anti-bot check on AJAX requests. Switching is instant because there is no network request.
- **Why B:** each layout change is made once instead of three times. All texts for one language sit in one file, so the translations are easier to review and keep consistent (Task 5). Switching keeps the visitor on the same page.
- **Trade-off:** search engines see mainly the English text. On a slow connection English may flash for a moment before Kazakh or Russian is applied. Both dictionaries are downloaded on every page (about 30 KB, cached by the browser). Mitigation: the dictionaries are small, and English is a complete fallback.

### D-02. Plain HTML/CSS/JS without a framework or build step
- **Alternatives:** React/Vite, or a static site generator such as Eleventy.
- **Why plain:** InfinityFree serves static files only (no Node.js). I must be able to explain every line. There are no dependencies to audit and the pages load very fast.
- **Trade-off:** header and footer markup is repeated in 7 files. A change there must be made in every file. This is acceptable for 7 pages and is checked with a test (navigation consistency).

### D-03. No authentication; contact via `mailto:` instead of a server form
- **Why:** the brief gives no credit for cosmetic logins. Real authentication on free hosting would need a database, password hashing and session handling, which brings a large attack surface for no required feature. PHP `mail()` is disabled on InfinityFree free hosting.
- **Trade-off:** messages cannot be sent from the page itself. The visitor needs an e-mail client. The e-mail address is visible to bots. Mitigation: Telegram and LinkedIn are offered first, and the e-mail address is assembled by JavaScript and is not written in the HTML.

### D-04 (optional). CSS framework
- No CSS framework. Custom CSS with custom properties (design tokens) keeps the page small and the design original. This lowers the risk of looking like other students' Bootstrap sites (R-7).
- If a framework is added later (e.g. Tailwind via CDN), it must be listed in `LICENSES.md`.

## 5. Reuse and licensing

| Reused item | Licence | Where |
|-------------|---------|-------|
| System font stack (Segoe UI, Roboto, Noto Sans, Arial) | Fonts of the visitor's OS; nothing bundled | `css/styles.css` |
| Favicon and decorative shapes | Own SVG/CSS | `assets/favicon.svg` |
| Normalisation snippet (`box-sizing`, `img {max-width:100%}`) | own / public-domain idiom | `css/styles.css` |
| Own code | MIT (chosen for the repository) | `LICENSE` |
