# Crete-Away+ website

Shopify website for Crete-Away+, a premium concrete remover for the Australian concrete industry.

- **Seller of record:** Environmental Control Systems
- **Demos and sales contact:** James Yerbury, Delmix Engineering
- **Built by:** PRETTY Advertising Agency

## Browse the site

Live preview: **https://prettyagency.github.io/creteaway/site/**

This is a static copy of the Shopify theme, rendered page by page so you can click through the full site in a browser. The cart and forms show a preview note here; they work on the live store.

## What's in this repo

| Folder | Contents |
|---|---|
| `design/` | **Source of truth for layout and copy.** The approved Claude Design artboards: homepage (desktop and mobile), Shop, Product page, Book Onsite Demo, Why Crete-Away+, How It Works, Applications, Trade & Bulk Supply, Enquire. Each `.dc.html` file is one page; `canvas.json` is the board index. |
| `theme/` | Shopify theme: Dawn 16.2 plus the custom `ca-` sections, snippets, CSS, JS and templates that make up every page in `design/`. |
| `docs/` | Build spec (`CRETE-AWAY-BUILD-SPEC.md`), business reference, content, SEO metadata and schema plan, and the list of open items. |
| `brand-assets/` | Logos, product packaging, photography, customer logos, icons and the brand guide. |

## Status

`theme/` matches `design/` (28 Nov 2026). Every page in the canvas has been ported to Shopify sections and checked against the design side by side at desktop and phone widths. Shopify theme-check passes with no errors.

| Page | URL | Template |
|---|---|---|
| Home | `/` | `index.json` |
| Shop | `/pages/shop` | `page.shop` |
| Product | `/products/crete-away-concrete-remover` | `product.json` |
| Book Onsite Demo | `/pages/book-onsite-demo` | `page.book-onsite-demo` |
| Why Crete-Away+ | `/pages/why-crete-away` | `page.why-crete-away` |
| How It Works | `/pages/how-it-works` | `page.how-it-works` |
| Applications | `/pages/applications` | `page.applications` |
| Trade & Bulk Supply | `/pages/trade-bulk-supply` | `page.trade-bulk-supply` |
| Enquire | `/pages/contact` | `page.contact` |

### How the theme is built

- **Base:** Dawn 16.2, so the cart, checkout, search, 404 and customer account pages work out of the box with the Crete-Away+ header and footer.
- **Custom sections:** every custom page is made of `ca-` sections in `sections/`, one per block of the design, so they can be reordered or removed in the theme editor. Copy lives in the section files.
- **Styles:** `assets/ca-pages.css.liquid` holds all styles, scoped under `.cap` so Dawn's styles don't clash.
- **Behaviour:** `assets/crete-away.js` runs the add-to-cart, quantity steppers, before/after slider, mobile menu, product size switcher, cost calculator and form checks.
- **Images:** bundled in `assets/` with descriptive file names, so every page shows the right photos the moment the theme is installed.
- **Size cards and product page:** these read live prices and variants from Shopify.

### Shopify setup needed

1. **Product:** create one product, handle `crete-away-concrete-remover`, with option **Size** and values `5 L`, `20 L`, `200 L`, `1,000 L` at $89, $325, $1,500 and $3,900. Add a variant image to each size if you have pack photos; otherwise the bundled stand-ins are used.
2. **Applicator pump:** create it as its own product. Then pick it in the theme editor under Home > Shop section and Shop page > Concrete remover section ("Foam Applicator Pump product"). Until then its card shows a disabled button.
3. **Pages:** create seven pages with these handles and templates: `shop`, `book-onsite-demo`, `why-crete-away`, `how-it-works`, `applications`, `trade-bulk-supply`, `contact`. The page body can stay empty, because the content comes from the template.
4. **Forms:** the demo, quote and enquiry forms use Shopify's contact form. Submissions go to the store's contact email (Settings > Store details), so the address never appears on the site.
5. **SDS:** upload the PDF in Content > Files, then paste its link into Theme settings > Crete-Away+ business details > "Safety Data Sheet (SDS) PDF link". Every "Download SDS" button uses it; until then they go to the Enquire page.
6. **Navigation:** the header, burger menu and footer links are set in `sections/ca-header.liquid` and `sections/ca-footer.liquid`, matching the design. Shopify menus are not used.
7. **Shipping:** set up freight rates for the 200 L and 1,000 L, as covered in `docs/CRETE-AWAY-BUILD-SPEC.md`.

The content docs in `docs/02-website-content/` describe the homepage as it was on 27 Nov 2026. Where they differ from `design/`, `design/` wins.

## Open items (client to confirm)

- **Australian SDS PDF:** every "Download SDS" link waits on this.
- **Applicator pump:** price, specs and photo.
- **Missing photos:** 5 L and 200 L packs. The 200 L uses the IBC image as a stand-in.
- **Product data:** dilution ratios and dispatch times.
- **Trade accounts:** minimum order (account terms confirmed as 30 days).
- **Paperwork and permissions:** Environmental Control Systems' registered name and ABN, and written permission to display the customer logos.

Full list: `docs/06-gaps-and-open-items.md`.

## Installing the theme

Zip the contents of `theme/` (not the folder itself) and upload it under Online Store > Themes > Add theme > Upload zip, or use the Shopify CLI:

```
cd theme
shopify theme push --unpublished
```

SEO titles, meta descriptions, schema and the launch checklist are in `docs/CRETE-AWAY-BUILD-SPEC.md`. Its notes on menus and the old homepage sections are out of date; this README's setup steps replace them.
