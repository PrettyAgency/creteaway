# Crete-Away+ website

Shopify website for Crete-Away+, a premium concrete remover for the Australian concrete industry.

- **Seller of record:** Environmental Control Systems
- **Demos and sales contact:** James Yerbury, Delmix Engineering
- **Built by:** PRETTY Advertising Agency

## What's in this repo

| Folder | Contents |
|---|---|
| `design/` | **Source of truth for layout and copy.** The approved Claude Design artboards: homepage (desktop and mobile), Shop, Product page, Book Onsite Demo, Why Crete-Away+, How It Works, Applications, Trade & Bulk Supply, Enquire. Each `.dc.html` file is one page; `canvas.json` is the board index. |
| `theme/` | Shopify theme: Dawn 16.2 plus custom `ca-` sections, snippets, CSS, JS and templates. It passes theme-check with no errors. |
| `docs/` | Build spec (`CRETE-AWAY-BUILD-SPEC.md`), business reference, content, SEO metadata and schema plan, and the list of open items. |
| `brand-assets/` | Logos, product packaging, photography, customer logos, icons and the brand guide. |

## Status: the theme is behind the design

`theme/` was built from the homepage design as it stood on 26 Nov 2026. The design has moved on since then. To bring the theme in line:

1. **Add the new pages to the theme.** Build page templates and sections for these designs:
   - `design/Shop.dc.html`
   - `design/Product.dc.html` (one product with a Size option of 5 L, 20 L, 200 L and 1,000 L; Dawn's variant picker swaps the image, price and URL)
   - `design/Demo.dc.html` (11-field demo booking form)
   - `design/Why.dc.html` (includes the acid-cost calculator)
   - `design/HowItWorks.dc.html`
   - `design/Applications.dc.html`
   - `design/TradeBulk.dc.html` (quote form)
   - `design/Enquire.dc.html` (6-field enquiry form)
2. **Update the homepage sections and global elements** to match `design/Main.dc.html`:
   - **Prices:** $89, $325, $1,500 and $3,900, all inc. GST; the 200 L and 1,000 L add freight.
   - **Announcement bar:** cycles one message at a time.
   - **Hero headline:** delayed word-by-word reveal.
   - **Button labels:** "Shop" and "Book Onsite Demo".
   - **Benefit headings:** "Protecting...".
   - **Shop section:** the SDS download panel replaces the old trust line; the Foam Applicator Pump panel replaces "Foam sprayers & accessories".
   - **Demo form:** layout tidied.
   - **Footer Buy column:** updated labels.
   - **Footer Contact column:** new Enquire link.
3. **Shopify setup:**
   - Point the main menu and footer menus at the new pages.
   - Add the applicator pump as its own product.

The content docs in `docs/02-website-content/` describe the homepage as it was on 27 Nov 2026. Where they differ from `design/`, `design/` wins.

## Open items (client to confirm)

- **Australian SDS PDF:** every "Download SDS" link waits on this.
- **Applicator pump:** price, specs and photo.
- **Missing photos:** 5 L and 200 L packs. The 200 L uses the IBC image as a stand-in.
- **Product data:** dilution ratios and dispatch times.
- **Trade accounts:** terms and minimum order.
- **Paperwork and permissions:** Environmental Control Systems' registered name and ABN, and written permission to display the customer logos.

Full list: `docs/06-gaps-and-open-items.md`.

## Installing the theme

Zip the contents of `theme/` and upload the zip under Online Store > Themes > Add theme, or use the Shopify CLI:

```
cd theme
shopify theme push --unpublished
```

Store setup steps (menus, product variants, freight profile, SEO titles) are in `docs/CRETE-AWAY-BUILD-SPEC.md`.
