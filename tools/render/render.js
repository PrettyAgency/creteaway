// Local preview harness: renders the Shopify theme's custom sections with mock store data.
const { Liquid, Tag } = require('liquidjs');
const fs = require('fs'), path = require('path');
const T = '/home/claude/repo/crete-away-website/theme/';
const STATIC = process.env.CA_STATIC === '1';
const OUT = STATIC ? '/home/claude/repo/crete-away-website/site/' : '/home/claude/site/render/out/';
fs.mkdirSync(OUT, { recursive: true });

const engine = new Liquid({ root: [T + 'snippets', T + 'sections'], extname: '.liquid', strictFilters: false, strictVariables: false, jsTruthy: false });
const asset = (n) => (STATIC ? '../theme/assets/' : 'file://' + T + 'assets/') + n;
engine.registerFilter('asset_url', (n) => asset(n));
engine.registerFilter('money_without_trailing_zeros', (c) => '$' + (Number(c) / 100).toLocaleString('en-AU', { maximumFractionDigits: 2 }));
engine.registerFilter('image_url', (img) => (typeof img === 'string' ? img : (img && img.src) || ''));
engine.registerFilter('json', (v) => JSON.stringify(v === undefined ? null : v));
engine.registerFilter('default_errors', () => '');
engine.registerFilter('structured_data', () => '{}');
engine.registerFilter('stylesheet_tag', (u) => `<link rel="stylesheet" href="${u}">`);

class SchemaTag extends Tag {
  constructor(t, r, l) { super(t, r, l); this.tpl = []; const s = l.parser.parseStream(r); s.on('tag:endschema', () => s.stop()).on('template', () => {}).on('end', () => { throw new Error('no endschema'); }); s.start(); }
  * render() { return ''; }
}
engine.registerTag('schema', SchemaTag);
class DocTag extends Tag {
  constructor(t, r, l) { super(t, r, l); const s = l.parser.parseStream(r); s.on('tag:enddoc', () => s.stop()).on('template', () => {}).on('end', () => { throw new Error('no enddoc'); }); s.start(); }
  * render() { return ''; }
}
engine.registerTag('doc', DocTag);
class FormTag extends Tag {
  constructor(t, r, l) {
    super(t, r, l); this.args = t.args; this.tpl = [];
    const s = l.parser.parseStream(r);
    s.on('tag:endform', () => s.stop()).on('template', (x) => this.tpl.push(x)).on('end', () => { throw new Error('no endform'); });
    s.start();
  }
  * render(ctx, emitter) {
    const cls = (this.args.match(/class: '([^']*)'/) || [])[1] || '';
    const atc = /data-ca-atc/.test(this.args) ? ' data-ca-atc' : '';
    const contact = /data-ca-contact/.test(this.args) ? ' data-ca-contact' : '';
    const style = (this.args.match(/style: '([^']*)'/) || [])[1] || '';
    emitter.write(`<form method="post" class="${cls}"${atc}${contact} style="${style}">`);
    ctx.push({ form: { errors: false, 'posted_successfully?': false } });
    yield this.liquid.renderer.renderTemplates(this.tpl, ctx, emitter);
    ctx.pop();
    emitter.write('</form>');
  }
}
engine.registerTag('form', FormTag);

const sizes = [[1000, '5 L', 'Single', 8500], [1001, '20 L', 'Single', 27900], [1004, '20 L', 'Pallet of 16', 360000], [1005, '20 L', 'Pallet of 32', 624000], [1002, '200 L', 'Single', 165800], [1003, '1,000 L', 'Single', 845000]];
const product = {
  title: 'Crete-Away+ Concrete Remover', url: '/products/crete-away-concrete-remover', description: '', has_only_default_variant: false,
  options: ['Size', 'Pack'], media: [], featured_image: null,
  variants: sizes.map(([id, s, pk, p]) => ({ id, title: s + ' / ' + pk, option1: s, option2: pk, price: p, available: true, url: '/products/crete-away-concrete-remover?variant=' + id, featured_image: null })),
};
product.selected_or_first_available_variant = product.variants[1];
const pump = null;

const ctxBase = { routes: { root_url: '/', cart_url: '/cart' }, cart: { item_count: 0 }, settings: { ca_sds_url: '' }, product };

async function renderSection(type, settings, raw) {
  const src = fs.readFileSync(T + 'sections/' + type + '.liquid', 'utf8');
  const sectionSettings = Object.assign({}, settings);
  if (sectionSettings.product) sectionSettings.product = product;
  if ('pump' in sectionSettings || /section\.settings\.pump/.test(src)) sectionSettings.pump = pump;
  const blocks = raw && raw.block_order ? raw.block_order.map((id) => Object.assign({ id, shopify_attributes: '' }, raw.blocks[id])) : [];
  return engine.parseAndRender(src, Object.assign({}, ctxBase, { section: { settings: sectionSettings, id: type, blocks } }));
}

async function page(tpl) {
  const css = await engine.parseAndRender(fs.readFileSync(T + 'assets/ca-pages.css.liquid', 'utf8'), ctxBase);
  fs.writeFileSync(OUT + 'ca-pages.css', css);
  const groups = ['header-group', '__TPL__', 'footer-group'];
  let html = '';
  for (const g of groups) {
    const data = JSON.parse(fs.readFileSync(g === '__TPL__' ? T + 'templates/' + tpl + '.json' : T + 'sections/' + g + '.json', 'utf8'));
    for (const key of data.order) {
      const s = data.sections[key];
      const cls = s.type === 'ca-header' ? ' ca-header-section' : '';
      html += `<div class="shopify-section${cls}">` + (await renderSection(s.type, s.settings || {}, s)) + '</div>\n';
    }
  }
  const doc = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="file://${OUT}ca-pages.css"><style>@font-face{font-family:'Barlow Condensed';font-weight:500;src:url(file:///home/claude/site/render/node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-500-normal.woff2)}@font-face{font-family:'Barlow Condensed';font-weight:600;src:url(file:///home/claude/site/render/node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-600-normal.woff2)}@font-face{font-family:'Barlow Condensed';font-weight:700;src:url(file:///home/claude/site/render/node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-700-normal.woff2)}@font-face{font-family:Inter;font-weight:400;src:url(file:///home/claude/site/render/node_modules/@fontsource/inter/files/inter-latin-400-normal.woff2)}@font-face{font-family:Inter;font-weight:500;src:url(file:///home/claude/site/render/node_modules/@fontsource/inter/files/inter-latin-500-normal.woff2)}@font-face{font-family:Inter;font-weight:600;src:url(file:///home/claude/site/render/node_modules/@fontsource/inter/files/inter-latin-600-normal.woff2)}body{margin:0;background:#fff}</style></head><body>${html}
<script src="file://${T}assets/crete-away.js"></script></body></html>`;
  if (STATIC) {
    const sdoc = `<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="ca-pages.css"><link rel="stylesheet" href="preview.css"></head><body>
<div class="ca-preview-bar">Website preview. The cart, checkout and forms go live on the Shopify store.</div>
${html}
<script src="preview.js"></script><script src="../theme/assets/crete-away.js"></script></body></html>`;
    fs.writeFileSync(OUT + tpl + '.html', sdoc);
    return OUT + tpl + '.html';
  }
  fs.writeFileSync(OUT + tpl + '.html', doc);
  return OUT + tpl + '.html';
}

(async () => {
  for (const t of process.argv.slice(2)) console.log(await page(t));
})().catch((e) => { console.error(e); process.exit(1); });
