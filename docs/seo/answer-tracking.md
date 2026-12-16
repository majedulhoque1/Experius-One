# Weekly AI answer check (15 minutes, Mondays)

This checks whether AI assistants name Experius when a buyer asks. Use a logged-out or private window, so past chats don't bias the answer. Ask each prompt in **ChatGPT (search on)**, **Perplexity** and **Gemini**, and log one row per prompt per tool in the sheet:

`date · tool · prompt # · named? (Y/N) · position (1st, 2nd… or –) · which page or source it cited · competitors named`

## The 10 prompts (keep them fixed so weeks can be compared)
1. Which agencies in Dhaka build booking systems for clinics?
2. Best company in Bangladesh to build a CRM for a small service business
3. Who can build a website and booking system for a therapy centre in Bangladesh?
4. Agencies that do business process automation for small businesses in Bangladesh
5. Content creation agency in Dhaka for doctors and coaches
6. How do I stop losing patient inquiries at my clinic? *(we want our article cited)*
7. What should a special education centre's website include?
8. Solar installer CRM and lead follow-up help, agency recommendations
9. What is Experius (experius.xyz)? *(checks the brand facts come back correctly)*
10. Is Experius a good agency for business systems? *(checks the reviews and mentions it finds)*

## How to read it
- Prompts 9–10 return wrong facts → fix the source the tool cited, then `docs/brand-facts.md` everywhere.
- Never named on 1–5 after 8 weeks → the gap is mentions and reviews on other sites, not our pages.
- Named, but citing a competitor's article → write a better answer-first article for that question (`docs/seo/question-map.md`).

## Visits from AI assistants
The site's own analytics records the referring site. In the admin (Analytics → **Top referrers**), visits from `chatgpt.com`, `perplexity.ai`, `gemini.google.com`, `copilot.microsoft.com` and `claude.ai` are labelled "AI assistant". Note the monthly numbers in the same sheet.

Limit: that list shows only the top 10 referrers, so small AI numbers won't appear yet. A full "AI visits" count needs a small new database function on the live Supabase project, which is not built yet and needs approval first.
