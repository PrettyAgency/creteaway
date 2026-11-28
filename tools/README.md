# Build tools

- `port/port.py` - turns the Claude Design artboards (`design/*.dc.html`) into the Shopify theme in `theme/`. Theme-only parts that are not in the design live beside it: `ca-main-product.liquid` (product page), `ca-policy.liquid` and `templates/` (Terms, Shipping, Warranty, Returns), plus the footer bottom row inside `port.py`.
- `render/render.js` - renders theme templates with mock store data (Node, `npm install` first).
- `build_static.py` - builds the browsable preview in `site/` for GitHub Pages.

The scripts were written for the build workspace and use absolute paths at the top of each file. Update those paths before running them elsewhere.
