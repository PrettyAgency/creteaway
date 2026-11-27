# Functionality

## Ecommerce (Shopify)
- One product with a Size option (5 L, 20 L, 200 L, 1,000 L). The homepage cards match their variant by size name.
- Each card has a quantity stepper (− / +) and an **Add to Cart** that adds by AJAX (`/cart/add.js`), updates the header cart count and shows a confirmation message without leaving the page.
- Cart page and native Shopify checkout. Prices inc. GST; every order email serves as a tax invoice.
- 200 L and 1,000 L need a freight shipping profile, or should switch to quote-only (client to choose).
- Accessories: a separate "Foam sprayers & accessories" collection.

## Forms
All forms are Shopify contact forms and email the store's contact address. The recipient must be set to the lead owner (Delmix / James Yerbury, or ECS).
- **Demonstration / enquiry form fields:** name (required), business name, phone, email (required), site or delivery postcode, trucks or equipment units (1-5 / 6-20 / 21-50 / 50+), enquiry type (on-site demonstration / 200 L / 1,000 L delivery quote / trade & bulk supply 5,000 L+ / something else), quantity or volume required, free-text message.
- The **Enquire About Trade & Bulk Supply** buttons pre-select the matching enquiry type.
- Success: "Thanks - we've got your enquiry and will be in touch shortly." Errors are shown inline.
- The client specifically asked for the free-text message field.

## Interactive elements
- **Before/after slider:** drag (or keyboard) to reveal before and after images of the same mixer.
- **FAQ accordion:** native `<details>`, the first item open.
- **Burger menu** below 1024 px; **sticky mobile bar** below 860 px; **sticky header**.
- Smooth anchor scrolling to the homepage sections.

## Lead and conversion paths (from the brief)
1. Buy 5 L / 20 L online → product card or product page → cart → checkout
2. 200 L / 1,000 L → add to cart with freight, or "Or get a delivered quote" → quote form
3. Trade & bulk (5,000 L+) → bulk band / announcement link → trade form
4. On-site demonstration → "Book a Demo" (header, hero, mobile bar) → demo form, or phone James Yerbury

## Not built / needs an app or configuration
- Reviews (none yet; no review schema until real reviews exist)
- SDS download (PDF not supplied)
- Freight rates for drums and IBCs
- Analytics (GA4, Meta pixel) - add at launch
