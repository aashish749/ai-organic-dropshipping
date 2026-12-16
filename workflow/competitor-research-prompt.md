# Competitor research prompt (organic only, give this to Claude for any product)

Layout to copy: workflow/competitor-research-template.html. Render to PDF with headless Chrome --print-to-pdf.

```
Organic competitor research for: [PRODUCT]  (open the Hub product's Details photos first so you know the exact product)

NEVER use the Facebook/Meta Ad Library. Organic only (Instagram reels; Facebook reels if needed).
Output: one short PDF, same layout as products/crystal-ball-photo/crystal-ball-competitor-research-2026-12-04.pdf
(template: workflow/competitor-research-template.html). Data only, every claim has a number.

1. FIND REELS (Apify apify~instagram-hashtag-scraper, resultsType "reels", 50 per tag; check credit first)
   25-30 hashtags about THIS product in EN, DE, FR, ES, IT, NL, PT (how sellers tag it: #photocrystalball,
   #esferapersonalizada, #ultrasoundgift...). Sort by views.
2. FIND SELLERS: accounts whose reels show the product. Then scrape each seller's last ~24 reels
   (apify~instagram-reel-scraper) + profile (apify~instagram-profile-scraper: followers, bio, store link).
3. VERIFY VISUALLY: make a thumbnail sheet of every seller's top reels + frame grids of the biggest ones.
   Keep only sellers selling THIS product; similar-but-different items go to "Similar products".
   Drop sellers that only sell unrelated things. India/Russia OK only if the product matches exactly.
4. TOP 10 SELLERS by total views on their product reels: Instagram @handle + link (most important),
   followers, country, total views, best reel link + views, main angle, price (open the store; Shopify:
   /products.json in the Playwright browser), store link.
5. COUNTRIES: sellers + views per country/language. Say clearly where NO seller was found.
6. ANGLES: tag every product reel (caption + what the video shows): sellers, reels, total views,
   reels over 1M, verdict (winner / works / weak / fails). Name the winning format and captions.
7. ALIEXPRESS (Playwright browser): search the product, use the Choice filter
   (&selectedSwitches=filterCode%3Achoice_atm). Is the EXACT product sold by a Choice seller? Yes/no.
   Best 2 suppliers: link, price, sold, rating + review count, dispatch time. Also: which similar
   products ARE Choice. Don't read reviews.
8. PRICING + OUR MOVES: max 5 bullets (price, angle #1, angle #2, countries, upsell), each with a number.
9. SIMILAR PRODUCTS: other products with the same reveal or buyer: @handle, views, what to copy.

Save the PDF + raw reel data in products/[product]/ and send the operator the PDF.
```
