# Crete-Away+ Shopify build spec

Theme: Dawn 16.2.0 base plus custom `ca-` sections, snippets and assets. All custom code is prefixed `ca-` so Dawn can be updated without conflicts.
Target market: Australia. Language: Australian English. Currency: AUD, prices shown inc. GST.

---

## 1. What is in this theme

| Area | Files |
|---|---|
| Head (fonts, CSS, JS, schema) | `snippets/ca-head.liquid` rendered before `</head>` in `layout/theme.liquid` (line ~322) |
| Structured data | `snippets/ca-schema.liquid` (Organization, WebSite + SearchAction, BreadcrumbList), FAQPage inside `sections/ca-faq.liquid` |
| Header group | `ca-announcement` + `ca-header` (`sections/header-group.json`) |
| Footer group | `ca-footer` + `ca-mobile-bar` (`sections/footer-group.json`) |
| Homepage sections | hero, logo strip, product grid, problem, introduce, benefits, before/after, how it works, applications, cost ledger, bulk band, provenance, enquiry form, FAQ, final CTA |
| Inner pages | `ca-page-header` (H1 from page title) + reused sections |
| Styles/JS | `assets/crete-away.css` (all scoped under `.ca`), `assets/crete-away.js` |
| Settings | Theme settings > "Crete-Away+ business details" (feeds footer + Organization schema) |

Validation: theme-check passes with no errors on all custom files. Remaining warnings: Google Fonts are loaded from Google (see 9.3) and one stock Dawn line.

### Mobile menu (burger)
- Below 1024px the desktop nav hides and a burger (`<details class="ca-menu">`) appears. It works without JavaScript; JS only closes it on link click or Escape.
- Nav scales gracefully: links go to 14px under 1180px, burger at 1024px, the announcement's trade link hides under 749px, the header CTA hides under 520px, and the sticky mobile bar (Shop Now / Book a Demo) shows under 860px.
- Test on a real phone after the menu is created. If the menu is empty, the `main-menu` link list is missing (see 3).

---

## 2. Store settings (Admin)

1. **Settings > General > Store name:** `Crete-Away+`. Dawn adds the store name to every title unless the title already contains it, so the titles below are written to include it.
2. **Online Store > Preferences:**
   - Homepage title: `Concrete Remover for Trucks & Plant | Crete-Away+ Australia` (59 chars)
   - Homepage meta description: `Crete-Away+ is a premium concrete remover that clings as a foam and removes hardened concrete without hydrochloric acid. Buy 5 L to 1,000 L online.` (147 chars)
   - Social sharing image: `crete-away-concrete-remover-foam-agitator-truck-chute.jpg` (1200x628 crop)
   - Password protection: remove at launch.
3. **Settings > Notifications > Sender email** and **Settings > Store details > Contact email:** this is where enquiry form submissions go. Set it to whoever handles demo and trade leads.
4. **Theme settings > Crete-Away+ business details:** legal entity name defaults to Environmental Control Systems (add Pty Ltd or the exact registered name). Fill in the email and LinkedIn URL. Phone defaults are 0434 364 677 / +61 434 364 677 (James Yerbury); confirm them.
5. **Theme settings > Social media:** add any real profiles. They feed `sameAs` in the Organization schema.
6. **Taxes:** prices include GST. Every order email is a tax invoice, so enter Environmental Control Systems' legal name and ABN in Store details.
7. **Markets:** Australia only, unless NZ supply is confirmed.

---

## 3. Navigation (Online Store > Navigation)

**main-menu** (header):
- Shop -> `/products/crete-away-concrete-remover`
- Why Crete-Away+ -> `/pages/why-crete-away`
- How It Works -> `/pages/how-it-works`
- Applications -> `/pages/applications`
- Trade & Bulk -> `/pages/trade-bulk-supply`
- Contact -> `/pages/contact`

**footer** (footer column "Product"): Why Crete-Away+, How It Works, Applications, FAQ (`/#faq`)

**footer-buy** (footer column "Buy"): Shop Crete-Away+, Foam Sprayers & Accessories (`/collections/foam-sprayers-accessories`), Trade & Bulk Supply, Book a Demo (`/pages/contact`)

---

## 4. URL map, titles, meta descriptions and H1s

Primary keyword: **concrete remover** (about 390 searches a month in Australia, low difficulty, buying intent). Secondary keywords: concrete remover for trucks, concrete dissolver, hydrochloric acid alternative, agitator truck cleaner, concrete removal foam.

Character counts are checked. Titles are 60 characters or fewer; descriptions are 155 or fewer.

| URL | Template | Title tag | Meta description | H1 |
|---|---|---|---|---|
| `/` | index | Concrete Remover for Trucks & Plant \| Crete-Away+ Australia (59) | Crete-Away+ is a premium concrete remover that clings as a foam and removes hardened concrete without hydrochloric acid. Buy 5 L to 1,000 L online. (147) | Crete-Away+ premium concrete remover |
| `/products/crete-away-concrete-remover` | product.concrete-remover | Crete-Away+ Concrete Remover - 5 L to 1,000 L \| Buy Online (58) | Buy Crete-Away+ concrete remover in 5 L, 20 L, 200 L and 1,000 L sizes. Low-corrosive foam, no hydrochloric acid. Ships Australia-wide. (135) | Crete-Away+ Concrete Remover |
| `/collections/foam-sprayers-accessories` | collection (Dawn) | Foam Sprayers & Accessories \| Crete-Away+ (41) | Foam sprayers and accessories for applying Crete-Away+ concrete remover: hand pump, portable and battery foamers. Ships Australia-wide. (135) | Foam Sprayers & Accessories |
| `/pages/why-crete-away` | page.why-crete-away | Hydrochloric Acid Alternative for Concrete \| Crete-Away+ (56) | Acid cleaners cost more than the price per litre: corrosion, repainting, downtime and injury risk. See how Crete-Away+ compares. (128) | A safer alternative to hydrochloric acid |
| `/pages/how-it-works` | page.how-it-works | How to Remove Hardened Concrete \| Crete-Away+ (45) | Apply the foam, leave it 10-20 minutes, then rinse. How Crete-Away+ concrete remover breaks down hardened concrete on trucks and plant. (135) | How to remove hardened concrete |
| `/pages/applications` | page.applications | Concrete Remover Uses: Trucks, Pumps & Plant \| Crete-Away+ (57) | Use Crete-Away+ on agitator trucks, chutes, concrete pumps, batching plants, formwork and tools. Works on steel, aluminium, rubber and paint. (141) | Where to use Crete-Away+ |
| `/pages/trade-bulk-supply` | page.trade-bulk-supply | Bulk Concrete Remover Supply - Drums & IBCs \| Crete-Away+ (57) | Trade and bulk supply of Crete-Away+ concrete remover: 200 L drums, 1,000 L IBCs and ongoing supply from 5,000 L. Get a delivered quote. (136) | Trade & bulk supply |
| `/pages/contact` | page.contact | Book a Demo or Contact Us \| Crete-Away+ (39) | Book an on-site Crete-Away+ demonstration at your plant or depot, or ask about pricing, freight and bulk supply. We reply within one business day. (146) | Book a demo or get in touch |

Notes:
- Each page's H1 is the page title in Admin (the `ca-page-header` section prints `page.title` as the H1). Set the page titles to the H1 column, and the SEO title separately under "Search engine listing".
- The homepage H1 is the small eyebrow line above the big headline ("Crete-Away+ premium concrete remover"). The big question headline is styled text, not a heading, so the page has exactly one keyword-rich H1. Keep the hero setting "Use the small red line as the page H1" on for the homepage only.
- "We reply within one business day" in the contact description is a promise; delete it if it can't be met.
- Dawn's `meta-tags` snippet outputs og:title, og:description, og:image, og:url, twitter:card and canonical automatically. Nothing extra is needed.

---

## 5. Pages to create (Online Store > Pages)

Create each page, set the title to the H1 above, pick the template, and write the body content (it shows under the H1).

| Page handle | Template | Body content needed |
|---|---|---|
| `why-crete-away` | page.why-crete-away | 2-3 paragraphs, unique copy (not the homepage text) on the true cost of acid cleaners |
| `how-it-works` | page.how-it-works | Short intro on what the product does to cement paste; dilution guidance once the TDS is confirmed |
| `applications` | page.applications | Intro plus a short paragraph per equipment type (trucks, pumps, batching plants, formwork, tools) |
| `trade-bulk-supply` | page.trade-bulk-supply | Who supplies (Environmental Control Systems), delivery areas, lead times, account terms |
| `contact` | page.contact | Phone, email, hours, and service area for demos |
| `shipping-policy`, `refund-policy`, `privacy-policy`, `terms-of-service` | Settings > Policies | Required. Include dangerous goods and freight terms for 200 L / 1,000 L |

**Duplicate content warning:** the inner pages reuse homepage sections (cost list, comparison, steps). That is fine for layout, but each page needs its own intro and body copy so Google sees it as a distinct page. Without it, these pages can be treated as thin or near-duplicates of the homepage.

---

## 6. Product setup

**One product with size variants**, not four separate products. Four near-identical products would split rankings and reviews across thin pages.

- Title: `Crete-Away+ Concrete Remover`
- Handle: `crete-away-concrete-remover` (the header CTA, mobile bar and product grid all point here)
- Vendor: `Crete-Away+`. Product type: `Concrete Remover`
- Theme template: `product.concrete-remover`
- Option name: `Size`. Values exactly: `5 L`, `20 L`, `200 L`, `1,000 L` (the homepage grid matches cards to variants by these names)
- Per variant: price inc. GST, SKU, weight (needed for freight rates), barcode/GTIN if one exists
- Description: 150-300 words of unique copy (what it is, surfaces, how to use, pack sizes, safety). This shows in the product's description block and in Google Shopping.
- Images: alt text on every image, for example "Crete-Away+ concrete remover 20 litre container". Add a photo of each pack size; the 5 L and 200 L photos are still missing.
- SEO title and meta description: see the table in 4.
- Google & YouTube channel / Merchant Center: map to "Hardware > Hardware Accessories" or similar, and add `identifier_exists: no` if there is no GTIN.
- **Product schema** comes from Dawn's `main-product` (`{{ product | structured_data }}`): name, image, description, SKU, offers with price, currency and availability. It is not duplicated in the custom code.

**Foam sprayers:** create each sprayer as its own product in the collection `foam-sprayers-accessories`. The homepage accessories strip links to that collection.

---

## 7. Shipping and freight

- 5 L and 20 L: standard parcel rates, Australia-wide.
- 200 L and 1,000 L: these can be added to the cart, so they need a **separate shipping profile** with freight rates (by zone or weight, or a carrier-calculated rate). Without one, checkout either fails or charges parcel rates.
- Check the SDS for dangerous goods class. If the product is classed as DG, the carrier and profile must allow it.
- Alternative: if freight can't be priced at checkout, set the 200 L and 1,000 L variants to "Continue selling when out of stock = off" with zero inventory, and change those cards' buttons to "Get a Quote" in the theme editor. The product-grid blocks have a note link field for this.

---

## 8. Images (folder `media/`)

Upload in Content > Files, then pick them in the theme editor. Filenames are already SEO-friendly; enter alt text in the section settings (each image setting has an alt field, prefilled in the templates).

| File | Used in |
|---|---|
| crete-away-concrete-remover-foam-agitator-truck-chute.jpg | Hero (eager-loaded, high fetch priority), social share image |
| corroded-concrete-agitator-truck-acid-damage.jpg | Problem section |
| crete-away-concrete-remover-20-litre.png | Introduce section, 20 L product card, product media |
| crete-away-concrete-remover-1000-litre-ibc.jpg | 1,000 L card |
| concrete-remover-foam-applied-to-hardened-concrete.jpg | How it works step 1 |
| crete-away-foam-on-concrete-build-up.jpg | How it works step 2 |
| rinsing-clean-agitator-truck-chute.jpg | How it works step 3 |
| concrete-mixer-drum-before-crete-away.jpg / -after-crete-away.jpg | Before/after slider |
| concrete-removal-before-after-steel-panel.jpg | Applications or product media |
| crete-away-on-site-demonstration.jpg | Enquiry form section |
| crete-away-logo-dark.png / -light.png | Header (dark on light) / footer (light on dark) |
| customer-logo-*-dark.png | Logo strip (cream background). White versions are included too |

Missing: Holcim and Heidelberg Materials logos (they are in the design canvas; download them from there or from each company's media page) and 5 L / 200 L pack photos.

Optimise the 20 L PNG (about 1 MB) to WebP or a smaller PNG before upload. Shopify serves resized versions, but the original size still affects the editor.

---

## 9. Structured data (schema)

| Schema | Where | Source |
|---|---|---|
| Organization | every page | `ca-schema.liquid`: name, legalName, url, logo, description, telephone, email, contactPoint (sales, AU, English), areaServed AU, sameAs (social + LinkedIn) |
| WebSite + SearchAction | homepage | `ca-schema.liquid`, points to `/search?q=` |
| BreadcrumbList | product, collection, page | `ca-schema.liquid` |
| Product + Offer | product page | Dawn `main-product` |
| FAQPage | homepage FAQ | `ca-faq.liquid`, toggle "Output FAQ schema". It is turned off on the product and how-it-works FAQs so the same questions aren't marked up on several URLs |

Notes:
- Google now shows FAQ rich results only for a small set of authoritative sites, so don't expect FAQ snippets. The markup is still valid and helps AI search tools read the answers. HowTo rich results are retired, so the steps are not marked up as HowTo.
- Do not add review or aggregateRating schema until there are genuine reviews from a review app.
- After launch, test the homepage and product URLs in Google's Rich Results Test and the Schema Markup Validator.

### 9.3 Fonts
Barlow Condensed and Inter load from Google Fonts (theme-check flags this as a remote asset). For best speed, self-host the woff2 files in `assets/` and swap the `<link>` in `ca-head.liquid` for `@font-face` rules. Optional, not a blocker.

---

## 10. Launch checklist

- [ ] Store name, homepage title and description, social image set (2)
- [ ] Sender/contact email goes to the lead recipient; send a test form (2)
- [ ] Menus created with the exact handles (3)
- [ ] Every page created with its template, H1, SEO title, meta description and unique body copy (4, 5)
- [ ] Product created with Size variants, template assigned, prices and weights set (6)
- [ ] Freight profile for 200 L / 1,000 L (7)
- [ ] Images uploaded and picked; alt text checked (8)
- [ ] Policies published
- [ ] Domain connected and set as primary; www/non-www redirect checked
- [ ] Google Search Console: verify the domain, submit `/sitemap.xml`
- [ ] GA4 + Google & YouTube channel connected; Meta pixel if running ads
- [ ] Rich Results Test on home and product (9)
- [ ] Mobile check: burger menu opens and closes, sticky bar shows, add to cart works, form submits
- [ ] PageSpeed Insights on mobile: hero image is the LCP, so make sure it is the uploaded JPG, not a huge PNG

---

## 11. Open items to confirm with the client

1. **Seller of record: Environmental Control Systems (confirmed).** Confirm the exact registered name (for example "... Pty Ltd") and ABN for Store details, tax invoices and the legal name in Organization schema. Delmix Engineering is no longer referenced anywhere on the site.
2. **Prices** for each size, inc. GST.
3. **SDS and TDS:** the FAQ says "available on request". Once there's a PDF, upload it and link it in the product grid's SDS field. Check the dilution and dwell time claims against it.
4. **Sprayer range:** which models, prices and photos.
5. **Customer logos:** written permission to show Holcim, Heidelberg Materials, Tarmac, Breedon, Anglo American and Tata Steel. Several are UK companies, so confirm they are genuine users in the context shown, or label the strip "Used by producers in the UK and Australia".
6. **Claims:** "biodegradable", "low fume" and "non-flammable" need backing from the SDS or test reports (Australian Consumer Law).
7. **Pack photos** for 5 L and 200 L.
8. **Freight:** dangerous goods status and carrier for drums and IBCs.
