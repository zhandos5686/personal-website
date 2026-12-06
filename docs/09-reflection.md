# Reflection

> DRAFT written with the AI assistant from the project history. Rewrite it in your own words, fix anything that is not true for you, and replace the [TODO] parts before submitting.

When I wrote my first prompt, I expected the assistant to "make a website" in one step. The most useful thing I learned is that the website was the smallest part of the work. Before any code existed, we wrote 12 functional and 9 non-functional requirements, eight user stories with Given/When/Then criteria, a privacy classification of every personal detail, and design decisions with their trade-offs. Because every requirement had an ID, I could later check each claim of "done" against a test instead of trusting the AI's word.

The biggest change from the first prompt to the launch was in what I decided to publish. My unofficial transcript contains my student ID, date of birth and grades. None of them appear on the site. Course names come from the transcript, but the grades were removed. My goal of a GPA above 3.0 became "better results than last year", because a GPA is still a grade. I also chose a name-based subdomain so that my student ID would not become public, and I described the team web project without the names of my teammates.

The second change was technical: JSON translations loaded with `fetch()` were replaced by small JavaScript dictionaries, which also work from disk and do not depend on InfinityFree's anti-bot check.

I verified the site in three ways. First, an automated script (`tests/check.py`) checks 14 rules: every translation key exists, there are no broken links, colour contrast is sufficient, and no private data such as a student ID or GPA is published. Second, I ran browser tests on a 360-pixel phone screen and on desktop, with the keyboard only, and in light and dark themes. These tests found real defects:
- Kazakh text switched to a serif font because Chrome picks a different system font for `lang="kk"`;
- the photo created horizontal scrolling on phones;
- course descriptions were smaller than 16 px;
- the Tab key reached the language buttons before the menu.

Third, an AI agent reviewed the code. I did not accept every suggestion. One proposal was to replace the e-mail link with a PHP form, but PHP mail is disabled on free InfinityFree hosting. Instead I fixed the real problem behind it, the link length, by limiting messages to 1000 characters. I rejected making the language buttons 44 pixels, because the current size already meets WCAG AA and larger buttons break the phone header. I did not manage to run the planned test with another person before the deadline (T-20), and this is the main gap in my testing.

Some limitations remain. Search engines mostly see the English version, because the translations are applied in the browser. The contact form needs the visitor to have an e-mail app. The header and footer are repeated in seven files. The Kazakh translation was drafted with AI help and was not reviewed by a second native speaker, so it may still contain unnatural phrases. During deployment I also learned that InfinityFree sets its own anti-bot cookie, so I had to correct my privacy statement.

The next improvement is separate static pages for each language (`/kk/`, `/ru/`, `/en/`), generated from the same dictionaries. Every language would get its own URL for search engines, and the short flash of English on slow connections would disappear.

Overall, the project showed me that an AI assistant is fast at producing code. The responsibility for what is true, what is private and what really works stayed with me.
