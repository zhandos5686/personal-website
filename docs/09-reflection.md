# Reflection

> Note: written with the AI assistant at my request, from my own decisions and messages in this project (exact exchange in `03_AI_Evidence.pdf`).

My first real prompt was simple. I sent my name, my school, the list of subjects I closed, my hobbies, my GitHub projects, my career plan, my links and a photo, and I said "let's do it with my name". I thought the AI would just make a website. It did make one quickly, but most of the work was around the website: requirements, privacy, tests, review and deployment.

The biggest change from the first prompt to the launch was what I decided to publish. My transcript has my student ID, date of birth and grades, and none of it is on the site. I wanted a GPA above 3, but GPA is a grade, so the site only says that I want better results. The subdomain uses my name, not my ID. The team web project is described without my teammates' names. I also asked that the AI does not appear as a contributor in my GitHub repository, so all commits are mine. Technically, the translations changed from JSON files to small JavaScript dictionaries, so they work without a server request.

I did not want to trust "it works" from the AI, so everything was checked. A script with 14 checks looks for missing translations, broken links, low contrast and private data like my ID. Browser tests on desktop and on a phone-size screen found real bugs: Kazakh text was shown in a serif font, the photo made the page scroll sideways, the course text was smaller than 16 px, and the Tab key went to the language buttons before the menu. After the upload I checked the live site: HTTP goes to HTTPS, the security headers are sent, the 404 page works, and Kazakh letters like ә, ғ, қ, ң, ө, ұ, ү and і are shown correctly.

The agentic review was useful, but I did not accept everything. The agent wanted a PHP form, but PHP mail does not work on free InfinityFree hosting, so we only made the message shorter. It wanted 44 px language buttons, but 40×32 px already meets WCAG AA and bigger buttons break the phone header. Later I asked myself: "check the site code for security and accessibility". This found five more problems. On a small phone the logo link had no name for screen readers, the privacy text said "no cookies" while the hosting sets an anti-bot cookie, the HSTS header was missing, the language buttons were read as letters, and the selected language was not visible in high-contrast mode. All five were fixed and uploaded again.

Some things are still not done, and I want to be honest about them. I did not run a test with another person, I did not run Lighthouse, and nobody else checked the Kazakh text. I also did not have checkpoint meetings with the teacher. The contact form has no public e-mail yet, so it sends people to Telegram and LinkedIn. Search engines mostly see the English version, and the header is repeated in seven files.

The next improvement is to make separate pages for each language (/kk/, /ru/, /en/) from the same dictionaries, so every language has its own address. But first I would do the user test and Lighthouse, because those are the gaps in my testing.

The main thing I learned is that the AI is very fast at writing code and even at deploying, but it cannot decide for me what is true and what is private. I had to log in to the hosting myself, choose what to publish, and check every result.
