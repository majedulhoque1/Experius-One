# Insights plan: 12 question-led articles (2 a month, Dec 2026 – May 2027)

Each article answers one question a real buyer types into Google or asks ChatGPT. The order puts closest-to-buying first, alternating audiences. Stages: **P** = has the problem, **C** = comparing options, **R** = ready to choose.

| # | Month | Audience | Stage | Question (= working title) | Links to |
|---|---|---|---|---|---|
| 1 | Dec | Special education | R | What should a therapy centre's website do for parents? | special-education, websites, angel-foundation |
| 2 | Dec | Clinics | P | Why do clinics lose patient inquiries, and how do you stop it? | clinics-wellness, demo-clinic-inquiry |
| 3 | Jan | Expertise brands | C | Do coaches and consultants need a CRM, or is a spreadsheet enough? | expertise-personal-brands, business-operating-systems |
| 4 | Jan | Solar installers | P | Why solar leads go quiet after the quote, and what to send them | solar-battery-installers, demo-solar-pipeline |
| 5 | Feb | Clinics | C | Online booking for a clinic in Bangladesh: what it takes and what it costs to run | clinics-wellness, business-operating-systems |
| 6 | Feb | Special education | P | How to answer a worried parent's first message (with templates) | special-education, content-creation-management |
| 7 | Mar | All | C | Website, CRM or automation: which to fix first in a service business? | solutions, fix-the-flow-worksheet |
| 8 | Mar | Expertise brands | P | How experts can post consistently without being on camera | content-creation-management, expertise-personal-brands |
| 9 | Apr | Solar installers | C | What a solar company's website needs to turn visitors into site surveys | solar-battery-installers, websites |
| 10 | Apr | Clinics | R | What to ask before hiring someone to build your clinic's booking system | clinics-wellness, business-review |
| 11 | May | All | R | What happens in a Business Review (and what you should bring) | business-review, our-approach |
| 12 | May | All | P | Original research: how fast do Dhaka service businesses reply to an inquiry? *(only with real mystery-shop data we collect ourselves)* | insights, fix-the-flow-worksheet |

## The shape of every article
1. **H1 = the question**, in the words a buyer would use.
2. **Answer first:** a 40–60 word paragraph that answers the question on its own, straight under the H1. AI Overviews, ChatGPT and featured snippets quote this paragraph.
3. Then: why it happens → what to do → a real example (ours, with permission, or clearly labelled as a demonstration).
4. **FAQ block** of 3–5 follow-up questions, using the same `<details><summary>…<div class="faq__answer">` markup as the service pages. `build.py` turns these into FAQPage structured data automatically.
5. **Byline:** a named team member where possible (`author: zerin` / `majedul` / `samir` in front matter; the visible byline in the page should say the same).
6. Links to at least two pages from the "Links to" column, and the `{{cta:…}}` banner at the end.
7. 800–1,400 words. Plain EXPERIUS voice. No invented numbers, clients or quotes.

## Publishing checklist
- New file `src/pages/insight-<slug>.html`. Front matter: `title`, `description` (≤160 characters, contains the question), `path: /insights/<slug>`, `crumbs: Insights=insights.html | <short title>`, `schema: Article`, `author`, `published`, `updated`.
- Add a card for it on `src/pages/insights.html`, and a link to it from the most relevant who-we-help or solution page.
- `python build.py` regenerates the sitemap, `llms.txt` and the `vercel.json` routes. Check it at 1440 and 390 widths.
- After the deploy: request indexing in Search Console, and run `python scripts/indexnow.py --send /insights/<slug>`.
- When you change an article meaningfully later, update its `updated:` date. Don't touch the date for a typo fix.
