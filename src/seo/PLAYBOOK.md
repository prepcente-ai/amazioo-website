# Amazioo SEO playbook (for the daily scheduled run)

Site: https://amazioo.com (Amazioo Limited, founder Umar Farooq). Static site in this repo, built by `python3 build.py`, auto-deployed to Hostinger on every push to `main`.
Markets: USA, UK, Pakistan. Audience: ecommerce sellers (Amazon, Walmart, Shopify, TikTok Shop) and people who need a US LLC / UK LTD, tax, banking or 3PL.
The owner writes in Roman Urdu; reports to him must be short and in Roman Urdu.

## Rules that never change
- Guides live in `src/guides/<slug>.md` and publish to the blog subdomain: `https://blog.amazioo.com/<slug>.html` (files in `/blog/`, which Hostinger serves as blog.amazioo.com). Old `/guides/...` URLs 301 to the blog. The blog is built by `src/blog_build.py` (home, topic pages under /topics/, posts, its own sitemap.xml and robots.txt). Each post gets a topic from its first service (or an optional `"topic"` key: amazon-account, selling-on-amazon, company-formation, tax, trademark, marketplaces) and an optional `"glyph"` (2-4 letters shown on the cover). Every service page shows up to 6 blog posts and a button to the blog. Owner decision (2026-12-12): the main site header and footer do NOT link to the blog; the blog is a separate site with its own Blog nav item and footer column, and both sites link to each other inside content (service pages to posts, posts to services). Links inside a guide to `services/...`, `contact.html` or `guides/<slug>.html` are rewritten automatically.
- Never touch the header/footer navigation, the design, prices, contact details, or the Google verification file `googlea2139d74bd8ea1f8.html`.
- Never invent facts, statistics, client results, reviews or quotes. No fake testimonials. If unsure about a rule, fee or law, look it up (official sources first: Amazon Seller Central help, IRS, GOV.UK, Companies House, HMRC) or leave it out.
- Never promise outcomes ("guaranteed reinstatement", "rank #1").
- One guide per run at most. Quality over quantity.
- Always run `python3 build.py && python3 seo_check.py` before committing. Do not push if seo_check reports errors.
- Commit messages end with the attribution lines the session asks for.

## Weekly schedule (Asia/Karachi)
- **Monday, Wednesday, Friday: write one guide.**
- **Tuesday, Thursday, Saturday: site health + improvement.**
- **Sunday: weekly research + report.**

## Writing a guide (Mon/Wed/Fri)
1. Open `src/seo/TOPICS.md`, take the first `todo` row.
2. Research with WebSearch: who ranks top 5 for the keyword, what they cover, "People also ask" questions, and the current official rules. Do not copy text; write original content.
3. Create `src/guides/<slug>.md`. First line is a JSON comment:
   `<!--{"title": "...", "description": "...", "date": "YYYY-MM-DD", "keyword": "...", "services": ["id", ...], "faqs": [["Q", "A"], ...]}-->`
   - title 30-65 characters, contains the keyword naturally
   - description 70-160 characters
   - services: 1-3 ids from `src/services.json`
   - faqs: 3-5 real questions people ask, short honest answers
4. Body in Markdown, 900-1600 words, written for a seller who is stressed or confused:
   - short intro that states the problem and promises the answer
   - `##` sections that follow the reader's real steps; tables or checklists where useful
   - practical, specific, honest; plain English; no fluff, no keyword stuffing
   - link to the matching service pages with root-relative links like `[US LLC registration](services/us-llc.html)` and to `contact.html?service=<id>`; optionally link one or two older guides as `guides/<slug>.html`
   - end with a short "When to get help" section that points to Amazioo's service
5. Mark the topic `done YYYY-MM-DD` in TOPICS.md, append a line to `src/seo/LOG.md`, build, check, commit, push.
6. After the push, open https://amazioo.com/guides/<slug>.html (WebFetch) to confirm it is live.

## Health + improvement days (Tue/Thu/Sat)
1. `python3 build.py && python3 seo_check.py` and fix every error and as many warnings as possible.
2. Pick ONE service page that has no entry in `src/details_extra.py` yet (rotate through `src/services.json`, note which in LOG.md) and improve it: add an entry in `src/details_extra.py` with `need`, `more` and extra `faqs` (same style as the existing entries), and sharpen its intro in `src/details.py`: clearer intro with the main keyword, better FAQs based on real questions found by WebSearch, no invented facts.
3. Check the live site responds (WebFetch https://amazioo.com/ and /sitemap.xml).
4. Commit, push, log.

## Sunday: research + report
1. For 3-4 core keywords (rotate: amazon account reinstatement, us llc for non residents, uk vat registration amazon, amazon ungating service, amazon prep center uk, amazon account management services), search Google and record which domains rank top 5 and what topics they cover that we don't.
2. Read 1-2 competitor sitemaps (WebFetch https://competitor/sitemap.xml) to find guide topics; add the best new ideas as `todo` rows in TOPICS.md (with keyword and services).
3. Update src/seo/COMPETITORS.md (who ranks, what changed, new gaps) and src/seo/BACKLINKS.md (mark anything that went live; check with WebSearch/WebFetch that listed links exist).
4. Write the weekly summary into LOG.md, including which BACKLINKS.md items still need the owner.

## Report (every run)
Finish with a SendUserMessage / final message in Roman Urdu, 3-6 lines: what was done today, the live link if a guide was published, any problem found, and what is next. If something needs the owner (login, decision), say it clearly in one line.

## What the scheduled run cannot do (needs the owner's laptop/browser)
Google Search Console data, Bing Webmaster, Google Business Profile, directory profiles. List these as "laptop par karne wale kaam" in the Sunday report when relevant.

## Deploy check
After pushing, fetch a changed file from https://amazioo.com with a cache-busting query. If the change is not live after ~3 minutes, Hostinger missed the push: push an empty commit ("Trigger deploy") and check again.

## Picking topics from real demand (every guide day + Sunday)
Before writing, spend 2-3 searches on demand, then pick the topic:
1. **Services first (owner, 2026-12-12):** every guide must lead to one of our services (reinstatement, brand approval, Section 3, US LLC, UK LTD, wholesale, private label, PPC, Walmart, tax). Prep/3PL topics and general Amazon news are `later` until the owner says otherwise.
2. **Timely, only if it ties to a service:** WebSearch "Amazon seller news <this month> <year>" and "Amazon policy change <next month>". If a rule or fee change takes effect in the next 3 weeks and is not covered, write that guide first (verify on Amazon's own pages, give dates exactly).
3. **Search Console demand:** if GSC data is available (MCP key file, or a GSC export the owner shares in src/seo/gsc-queries.csv), take queries with impressions but no matching guide and add/raise them in TOPICS.md. Note in LOG.md which query led to the topic.
4. **Google suggestions / People also ask:** for the chosen keyword, WebSearch the keyword plus "how", "what", "vs", "2026" and use the recurring questions as H2s and FAQs.
5. **Seasonality:** Q4 (Oct-Jan) favour returns, peak fees, storage fees, inventory; Jan-Feb favour tax (Form 5472, sales tax, VAT returns); before Prime Day favour PPC and listings.
Rows marked TIMELY in TOPICS.md go before all other todo rows; if a TIMELY date has passed, rewrite the row as an evergreen topic or drop it.

## Site purpose (owner, 2026-12-12): get hired
The site exists to get clients for our services (US LLC, UK LTD, trademark, Brand Registry, reinstatement, Section 3, brand approval, wholesale, private label, PPC, Walmart, tax). On health days, after the checks, improve one money service page for buyers: buyer-intent title/description in src/service_seo.py (no prices or guarantees), a clear "what you get / what we need / timeline" section, FAQs buyers ask, and links from related guides to that page. Priority order: us-llc, uk-ltd, trademark-registration, account-reinstatement, brand-approval, section-3, brand-registration, amazon-wholesale, then the rest.
Lead tracking events in GA4 (only for visitors who Accept cookies): generate_lead (quote form), whatsapp_click, email_click, phone_click, quote_button_click. In the Sunday report, mention any lead counts the owner shares.

## Images (2026-12-12)
- Share images (Open Graph 1200x630) are made automatically by `src/og.py` for the home, about, services and contact pages, every service page (`assets/og/`) and every blog post, topic page and the blog home (`blog/og/`). Nothing to do by hand.
- Step diagrams: if a guide's H2 headings are numbered steps ("1. ..." or "Step 1: ..."), and there are 3 or more, the build draws a "steps at a glance" diagram (`blog/img/<slug>-steps.svg`) and puts it before the first H2. Use numbered step headings for how-to guides so they get a diagram.
- Never use stock photos of people, fake screenshots or images of other companies. Real team or office photos only come from the owner.
- Every service page has a visual (`assets/svc/<id>.webp`, made from its "included" list) under the overview. The main money services also have a "process at a glance" diagram from `src/service_process.py`; keep those steps short and factual.
- Team: `src/team.json` drives the team section on the About page. Add only real people the owner names, with a real photo in `assets/team/`. Never invent team members.
- The home page "Behind the scenes" gallery still uses stock photos; replace them with the owner's real photos when he sends them.

## Investment topics (owner idea, 2026-12-12)
People who want to invest in an Amazon business are our best clients, so topics 38-44 in TOPICS.md target them. Mix them into the todo order (one every week or two). Strict rules, because the US FTC has repeatedly sued Amazon "automation" and done-for-you companies over earnings claims:
- Never promise income, profit, ROI, "passive income", "get rich" or "guaranteed" anything. No example earnings unless they come from a real, documented Amazioo case the owner approved.
- Every investment post must explain the risks plainly (stock that does not sell, account health, IP complaints, fees, ads) and say that results vary and many sellers lose money.
- Use real costs only with a source (Amazon fee pages, official sites). Give ranges, not promises.
- End with the honest-consultation box: "Tell us your budget and we'll tell you honestly what is realistic."
- Link the home page profit calculator (https://amazioo.com/#calculator) where it fits.

## Success stories (real only)
The owner will send real client stories. Publish them only when he provides: what the client needed, what we did, the result, rough timeline, and the client's permission (name or anonymous, e.g. "a wholesale seller from Lahore"). Hide account IDs, order numbers and personal details. Add a line: "Every account is different; this is one client's result, not a promise." Use `"topic": "selling-on-amazon"` (or the matching topic) and `"glyph": "WIN"` in the guide meta. Never invent a story, client, quote or number.

## Ahrefs Site Audit emails (added 2026-12-18)
Ahrefs (free account, project "Amazioo") crawls amazioo.com about once a week and emails the results ("Ahrefs Site Audit").
On health-check days (Tue/Thu/Sat) and on Sunday research, search Gmail with the connector for `from:ahrefs newer_than:8d`. If a Site Audit email is there, read it and fix every Error and every Warning that our build controls (meta description length, links to redirects, slow pages, missing from sitemap, broken links, missing alt text). Note in LOG.md which Ahrefs issues were fixed and which are not ours to fix. Ignore Ahrefs marketing emails.
Known and accepted: contact.html?service=... pages are noindex (canonical to contact.html); "changed pages", "title/meta changed" notices are just our own improvements.
Lessons from Ahrefs so far: link to final URLs (never to index.html or old /guides/ paths); keep meta descriptions 120-158 characters on every page, including blog topic pages.
