# Search accounts: one-time setup

Experius has none of these yet (2026-11-26). Sign in with the EXPERIUS Google/Microsoft account, not a personal one, so the company keeps access. Allow about 30 minutes, plus a few days for Google Business Profile verification.

## 1. Google Search Console (do first)
1. Go to https://search.google.com/search-console and click **Add property**.
2. Choose **Domain** and enter `experius.xyz`.
3. Google shows a TXT record. Add it at the domain registrar's DNS settings (Type TXT, Host `@`, Value the code shown), then click **Verify**. DNS can take up to an hour.
   - If DNS is awkward, choose **URL prefix** `https://experius.xyz/` → **HTML tag** instead. Copy only the `content="..."` value into `GOOGLE_SITE_VERIFICATION` in `build.py`, push, wait for the deploy, then click **Verify**.
4. Go to **Sitemaps**, enter `sitemap.xml` and click **Submit**.
5. Go to **URL inspection**, paste `https://experius.xyz/work/angel-foundation` and click **Request indexing**. Do the same for any new article.

What to read monthly: **Performance**. Look at the queries we appear for, clicks, and the pages with many impressions but few clicks. Those pages need a better title or description.

## 2. Bing Webmaster Tools (5 minutes, after Search Console)
Bing's index feeds ChatGPT search and Microsoft Copilot.
1. Go to https://www.bing.com/webmasters and sign in.
2. Choose **Import from Google Search Console**. This verifies the site and copies the sitemap.
3. IndexNow is already set up on the site. After a deploy that adds or changes a page, run:
   `python scripts/indexnow.py --send /path-of-the-page` (run it without `--send` first to see what would go).

## 3. Google Business Profile (biggest local win)
1. Go to https://business.google.com and click **Add business**.
2. Name: `Experius`. Category: **Marketing agency**. Add **Software company** and **Website designer** as extra categories.
3. Customer locations: choose **I deliver goods and services to my customers**, and **hide the street address** unless clients visit an office. Service areas: Dhaka, Bangladesh. You can add more later.
4. Phone `+880 1895 626386`, website `https://experius.xyz/business-review`.
5. Description: paste the short description from `docs/brand-facts.md`.
6. Verify. Google usually asks for a short video of the workplace and something that proves the business, such as a trade licence or branded material.
7. Once it is live: add team photos and work screenshots (never client customers' faces), and add the profile URL to `SAME_AS` in `build.py` and to `docs/brand-facts.md`.

## 4. Reviews (after GBP is live)
Ask the clients we have really delivered for, one by one, with a direct review link (GBP → **Ask for reviews**). Start with Angel Foundation, SmileOn and Xen. Never offer anything in exchange, never write reviews for them, and never ask friends to pose as clients.

## 5. Directories (one evening)
Clutch, GoodFirms and the BASIS member directory, if we are members. Use the exact wording from `docs/brand-facts.md`.
