"""Port the approved Claude Design artboards into Shopify sections, templates, CSS and assets."""
import re, os, json, shutil, html as H
from html.parser import HTMLParser

DESIGN = '/home/claude/site/project/'
THEME = '/home/claude/repo/crete-away-website/theme/'
MEDIA = '/home/claude/shopify/media/'
SA = '/home/claude/site/assets/'

# ------------------------------------------------------------------ images
BLOB = {
    '9404c084f6a7cd571c8336c64583b3b0': ('crete-away-concrete-remover-foam-agitator-truck-chute.jpg', MEDIA),
    '1d3b2d3aa79464b0d8b68b36279f5da1': ('corroded-concrete-agitator-truck-acid-damage.jpg', MEDIA),
    '6cefdc85fc5526adb41811b43911ab3f': ('concrete-remover-foam-applied-to-hardened-concrete.jpg', MEDIA),
    '2f7531465d7d5cc486e0e8dc7dc82fd9': ('rinsing-clean-agitator-truck-chute.jpg', MEDIA),
    '513bbaa322b8e015b710131bbb4f71ad': ('crete-away-on-site-demonstration.jpg', MEDIA),
    'b43a30a2b17a688780ee83493403191e': ('crete-away-concrete-remover-20-litre.png', MEDIA),
    'bf357fa9f425ed5d705a4905d54ea67d': ('crete-away-concrete-remover-1000-litre-ibc.jpg', MEDIA),
    '682cb18ad39ca309f0b0d76d560e6b63': ('concrete-mixer-drum-before-crete-away.jpg', MEDIA),
    '8c7d235d4600b2c43ac647ac0ae3329a': ('concrete-mixer-drum-after-crete-away.jpg', MEDIA),
    '27c2f62783443850f199acf20897a372': ('crete-away-foam-on-concrete-build-up.jpg', MEDIA),
    '89b2ae6e15b3792530955247f2e369bf': ('concrete-removal-before-after-steel-panel.jpg', MEDIA),
    '7a88b602bee3623be15a8df5b6499146': ('crete-away-logo-light.png', MEDIA),
    '2b8b2c8aea9f07bc1f20c6d1b99119e1': ('crete-away-logo-dark.png', MEDIA),
    'b5704c761ce40bc5a72cffe6aa389d8c': ('customer-logo-aggregate-industries-white.png', SA + 'logo-aggregate-w.png'),
    '91a6655511130bc6cd30b6db79e368e1': ('customer-logo-hanson-white.png', SA + 'logo-hanson-w.png'),
    '7c6caeeaa208001f1aa409fabc2d133c': ('customer-logo-tarmac-white.png', MEDIA),
    '6c8641749202779618a8cbe92d8283cb': ('customer-logo-breedon-white.png', MEDIA),
    'aca889fd702fa6fe4c188ff63222a5ea': ('customer-logo-anglo-american-white.png', MEDIA),
    'bdc0ada235d01d7357ec9bc51744404e': ('customer-logo-tata-steel-white.png', MEDIA),
}
for bid, (name, src) in BLOB.items():
    path = src if src.endswith('.png') and '/assets/' in src else src + name
    shutil.copy(path, THEME + 'assets/' + name)

# ------------------------------------------------------------------ routes
ROUTE = {
    'Main.dc.html': '{{ routes.root_url }}',
    'Shop.dc.html': '/pages/shop',
    'Product.dc.html': '/products/crete-away-concrete-remover',
    'Demo.dc.html': '/pages/book-onsite-demo',
    'Why.dc.html': '/pages/why-crete-away',
    'HowItWorks.dc.html': '/pages/how-it-works',
    'Applications.dc.html': '/pages/applications',
    'TradeBulk.dc.html': '/pages/trade-bulk-supply',
    'Enquire.dc.html': '/pages/contact',
}


def asset(name):
    return "{{ '%s' | asset_url }}" % name


from PIL import Image as _I
DIMS = {}
for _bid, (_n, _s) in BLOB.items():
    DIMS[_bid] = _I.open(THEME + 'assets/' + _n).size


def add_dims(s):
    def f(m):
        tag = m.group(0)
        if 'width=' in tag and 'height=' in tag: return tag
        b = re.search(r'/_blob/([0-9a-f]{32})', tag)
        if not b: return tag
        w, h = DIMS[b.group(1)]
        tag = tag.replace('<img ', '<img width="%d" height="%d" ' % (w, h), 1)
        sm = re.search(r'style="([^"]*)"', tag)
        if sm and 'height:' in sm.group(1) and not re.search(r'(^|[ ;])width:', sm.group(1)):
            tag = tag.replace(sm.group(0), 'style="%s; width: auto"' % sm.group(1).rstrip('; '))
        return tag
    return re.sub(r'<img [^>]*>', f, s)


def fix_common(s):
    s = add_dims(s)
    s = re.sub(r'/_blob/([0-9a-f]{32})', lambda m: asset(BLOB[m.group(1)][0]), s)
    s = re.sub(r'href="([A-Za-z]+\.dc\.html)"', lambda m: 'href="%s"' % ROUTE[m.group(1)], s)
    s = re.sub(r'<img (?![^>]*loading=)', '<img loading="lazy" ', s)
    return s


# ------------------------------------------------------------------ CSS
def scope_css(css):
    out = []
    i = 0
    n = len(css)

    def scope_sel(sel):
        parts = []
        for p in sel.split(','):
            p = p.strip()
            if not p:
                continue
            if p in ('body', 'html'):
                parts.append('.cap')
            else:
                parts.append('.cap ' + p)
        return ','.join(parts)

    while i < n:
        if css[i].isspace():
            i += 1; continue
        if css.startswith('@keyframes', i):
            depth = 0; j = css.index('{', i)
            k = j
            while True:
                if css[k] == '{': depth += 1
                elif css[k] == '}':
                    depth -= 1
                    if depth == 0: break
                k += 1
            out.append(css[i:k + 1]); i = k + 1; continue
        if css[i] == '@':
            j = css.index('{', i)
            head = css[i:j]
            depth = 0; k = j
            while True:
                if css[k] == '{': depth += 1
                elif css[k] == '}':
                    depth -= 1
                    if depth == 0: break
                k += 1
            out.append(head + '{' + scope_css(css[j + 1:k]) + '}')
            i = k + 1; continue
        j = css.index('{', i)
        k = css.index('}', j)
        sel = css[i:j]
        out.append(scope_sel(sel) + css[j:k + 1])
        i = k + 1
    return ''.join(out)


styles, seen = [], set()
for f in ['Main', 'Shop', 'Demo', 'Why', 'HowItWorks', 'Applications', 'TradeBulk', 'Enquire', 'Product']:
    t = open(DESIGN + f + '.dc.html').read()
    for block in re.findall(r'<style>(.*?)</style>', t, re.S):
        for line in block.split('\n'):
            line = line.strip()
            if line and line not in seen:
                seen.add(line); styles.append(line)
raw = '\n'.join(styles)
# split mega-lines into rules for dedupe safety, then scope
scoped = scope_css(raw).replace('}', '}\n')
scoped = re.sub(r'url\(/_blob/([0-9a-f]{32})\)', lambda m: "url(%s)" % asset(BLOB[m.group(1)][0]), scoped)
BASE = '''/* Crete-Away+ page styles, ported from the approved Claude Design artboards.
   Every rule is scoped to .cap so Dawn's base styles do not leak in or out. */
.cap{container-type:inline-size;font-family:Inter,system-ui,sans-serif;color:#15171A;font-size:17px;line-height:1.6;letter-spacing:normal;-webkit-font-smoothing:antialiased}
.cap,.cap *,.cap *::before,.cap *::after{box-sizing:content-box}
.cap button,.cap select,.cap meter,.cap progress{box-sizing:border-box}
.cap h1,.cap h2,.cap h3,.cap h4,.cap p,.cap ul,.cap ol,.cap figure{margin:0}
.cap h1,.cap h2,.cap h3,.cap h4{font-family:inherit;letter-spacing:inherit;color:inherit;font-weight:inherit;line-height:inherit;word-break:normal}
.cap img{max-width:100%;height:auto}
.cap button{font:inherit;color:inherit;line-height:normal}
.cap .btn{cursor:pointer}
.cap :focus-visible{outline:2px solid #B3202C;outline-offset:2px}
.ca-header-section{position:sticky;top:0;z-index:40}
.ca-cform{display:contents}
.cap .ca-form-ok{background:#E8F3EA;border:1px solid #9CC7A4;color:#1E5A2B;padding:14px 16px;font-size:15px}
.cap .ca-form-err{background:#FBEAEA;border:1px solid #E3A4A9;color:#8E1721;padding:14px 16px;font-size:15px}
.cap .ca-form-err ul{margin:6px 0 0 18px;padding:0}
.cap .ca-cart-msg{font-size:14px;color:#3A4048;min-height:0}
.cap .ca-cart-msg:empty{display:none}
.cap .ca-qty input{width:28px;min-height:0;height:50px;padding:0;border:0;background:transparent;text-align:center;font-weight:600;-moz-appearance:textfield}
.cap .ca-qty input::-webkit-outer-spin-button,.cap .ca-qty input::-webkit-inner-spin-button{-webkit-appearance:none;margin:0}
.cap .btn[disabled]{opacity:.55;cursor:not-allowed;transform:none}
.cap .visually-hidden{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.cap .ca-ba{position:relative}
.cap .ca-ba__after{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--pos,50%)) 0 0)}
.cap .ca-ba__line{position:absolute;top:0;bottom:0;left:var(--pos,50%)}
.ca-mbar-wrap{position:fixed;left:0;right:0;bottom:0;z-index:30;display:none}
@media (max-width:860px){.ca-mbar-wrap{display:block}.ca-mbar-wrap .mbar{display:flex!important}body.ca-has-mbar{padding-bottom:72px}}
'''
THEME_ONLY_CSS = '.cap [hidden]{display:none!important}@media (max-width:430px){.cap .herobtns{flex-wrap:wrap!important}.cap .herobtns .btn{flex:1 1 auto}}\n'
open(THEME + 'assets/ca-pages.css.liquid', 'w').write(BASE + scoped + '\n' + THEME_ONLY_CSS)


# ------------------------------------------------------------------ helpers
class Bal(HTMLParser):
    V = {'meta', 'img', 'input', 'br', 'link', 'path', 'rect', 'source', 'hr', 'circle', 'line', 'polyline'}

    def __init__(s):
        super().__init__(); s.st = []; s.bad = 0

    def handle_starttag(s, t, a):
        if t not in s.V: s.st.append(t)

    def handle_endtag(s, t):
        if t in s.V: return
        if s.st and s.st[-1] == t: s.st.pop()
        else: s.bad += 1


def balanced(s):
    p = Bal(); p.feed(re.sub(r'\{%.*?%\}|\{\{.*?\}\}', '', s, flags=re.S)); return not p.st and not p.bad


def body_of(f):
    t = open(DESIGN + f).read()
    b = t[t.find('</helmet>') + 9:t.find('</x-dc>')]
    b = b[b.find('>', b.find('<div style="container-type')) + 1:]  # drop root open tag
    b = b[:b.rfind('</div>')]  # drop root close
    return b


def chunks(body):
    parts = re.split(r'\n?<!-- ([^>]+?) -->\n?', '\n' + body)
    lead = parts[0]
    res = []
    if lead.strip(): res.append(['lead', lead])
    for i in range(1, len(parts), 2):
        res.append([parts[i].strip(), parts[i + 1]])
    # merge until balanced
    out = []
    for name, html_ in res:
        if out and not balanced(out[-1][1]):
            out[-1][1] += '\n' + html_
        else:
            out.append([name, html_])
    for name, h in out:
        assert balanced(h), (name, h[:200])
    return [(n, h.strip()) for n, h in out if h.strip()]


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def section(name, title, inner, extra='', klass=None, enabled=None):
    schema = {'name': title[:25], 'settings': []}
    if klass: schema['class'] = klass
    if enabled: schema['enabled_on'] = enabled
    if extra: schema['settings'] = extra
    return f'<div class="cap">\n{inner}\n</div>\n\n{{% schema %}}\n{json.dumps(schema, indent=2)}\n{{% endschema %}}\n'


written = {}


def write_section(fname, content):
    # Grid minimums wider than a small phone's content area (320px) shrink to fit instead of overflowing.
    content = re.sub(r'minmax\((\d+)px,', lambda m: 'minmax(min(%spx,100%%),' % m.group(1) if int(m.group(1)) > 300 else m.group(0), content)
    open(THEME + 'sections/' + fname + '.liquid', 'w').write(content)
    written[fname] = True


# ------------------------------------------------------------------ forms
def strip_tags(s):
    return re.sub(r'\s+', ' ', H.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def name_for(label_text, tag, attrs):
    lt = label_text.replace('*', '').replace('(optional)', '').strip().rstrip('?').strip()
    typ = (re.search(r'type="([^"]+)"', attrs) or [None, ''])[1]
    low = lt.lower()
    if typ == 'email': return 'contact[email]'
    if typ == 'tel' or low.startswith('mobile') or low.startswith('phone'): return 'contact[phone]'
    if low in ('name', 'full name'): return 'contact[name]'
    if tag == 'textarea': return 'contact[body]'
    return 'contact[%s]' % lt.replace('"', '')


def convert_form(chunk, title):
    m = re.search(r'<form style="([^"]*)">(.*?)</form>', chunk, re.S)
    if not m: return chunk
    style, inner = m.group(1), m.group(2)

    def fix_label(lm):
        whole = lm.group(0)
        cm = re.search(r'<(input|select|textarea)\b([^>]*)>', whole)
        if not cm: return whole
        tag, attrs = cm.group(1), cm.group(2)
        if 'type="checkbox"' in attrs:  # chip
            text = strip_tags(whole)
            new_attrs = re.sub(r'\sname="[^"]*"', '', attrs) + ' name="contact[Demonstrate on: %s]" value="Yes" data-ca-chip' % text
            return whole.replace(cm.group(0), '<%s%s>' % (tag, new_attrs))
        before = whole[:cm.start()]
        text = strip_tags(before)
        nm = name_for(text, tag, attrs)
        new_attrs = re.sub(r'\sname="[^"]*"', '', attrs)
        new_attrs = ' name="%s"' % nm + new_attrs
        if nm == 'contact[email]' and 'required' not in new_attrs: new_attrs += ' required'
        return whole.replace(cm.group(0), '<%s%s>' % (tag, new_attrs))

    inner = re.sub(r'<label\b[^>]*>.*?</label>', fix_label, inner, flags=re.S)
    inner = re.sub(r'<a class="btn" href="[^"]*"([^>]*)>([^<]*)</a>', r'<button type="submit" class="btn"\1>\2</button>', inner)
    if 'data-ca-chip' in inner:
        inner = inner.replace('</fieldset>', '<p class="ca-form-err" data-ca-chip-msg hidden>Choose at least one thing to demonstrate on.</p>\n</fieldset>', 1)
    head = ('{%% form \'contact\', class: \'ca-cform\', data-ca-contact: \'\' %%}\n'
            '{%% if form.posted_successfully? %%}<p class="ca-form-ok" role="status">Thanks - we have your enquiry and will be in touch shortly.</p>{%% endif %%}\n'
            '{%% if form.errors %%}<div class="ca-form-err" role="alert">{{ form.errors | default_errors }}</div>{%% endif %%}\n'
            '<input type="hidden" name="contact[Form]" value="%s">\n') % title
    new = '<div style="%s">\n%s%s\n{%% endform %%}\n</div>' % (style, head, inner)
    return chunk[:m.start()] + new + chunk[m.end():]


SDS_HREF = "{% if settings.ca_sds_url != blank %}{{ settings.ca_sds_url }}{% else %}/pages/contact{% endif %}"


def fix_sds(s):
    return re.sub(r'<a class="btn gho" href="[^"]*"([^>]*)>Download SDS</a>',
                  r'<a class="btn gho" href="%s"\1>Download SDS</a>' % SDS_HREF, s)


def faq_schema(chunk):
    qs = re.findall(r'<summary>(.*?)</summary><p[^>]*>(.*?)</p>', chunk, re.S)
    data = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in qs
        if '[' not in a]}
    return chunk + '\n<script type="application/ld+json">' + json.dumps(data) + '</script>'


# ------------------------------------------------------------------ pages
PRODUCT_SETTING = [{"type": "product", "id": "product", "label": "Crete-Away+ product (Size variants)"}]


def special(page, name, chunk):
    extra = []
    if name in ('shop', 'concrete remover'):
        g0 = chunk.find('<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr))')
        g1 = chunk.find('<div style="display: grid', g0 + 10)
        # end of the 4-card grid is the start of the next grid / heading block
        nxt = chunk.rfind('<div', 0, chunk.find('Application equipment')) if page == 'Shop' else chunk.rfind('<div style="display: grid', 0, chunk.find('Foam Applicator Pump'))
        assert nxt > g0, (page, name, nxt)
        chunk = chunk[:g0] + "{% render 'ca-size-cards', product: section.settings.product %}\n" + chunk[nxt:]
        extra = list(PRODUCT_SETTING)
        if page == 'Shop':
            p0 = chunk.find('<div class="card"')
            # pump card is the first remaining card
            depth, k = 0, p0
            while True:
                o = chunk.find('<div', k); c = chunk.find('</div>', k)
                if o != -1 and o < c: depth += 1; k = o + 4
                else:
                    depth -= 1; k = c + 6
                    if depth == 0: break
            chunk = chunk[:p0] + "{% render 'ca-pump-card', product: section.settings.pump %}" + chunk[k:]
            extra.append({"type": "product", "id": "pump", "label": "Foam Applicator Pump product"})
        else:
            chunk = chunk.replace('[PRICE]</p>', '{% if section.settings.pump != blank %}{{ section.settings.pump.price | money_without_trailing_zeros }} inc. GST{% else %}[PRICE]{% endif %}</p>')
            chunk = chunk.replace('<a class="btn ink" href="/pages/shop">View Applicator</a>', '<a class="btn ink" href="{% if section.settings.pump != blank %}{{ section.settings.pump.url }}{% else %}/pages/shop{% endif %}">View Applicator</a>')
            extra.append({"type": "product", "id": "pump", "label": "Foam Applicator Pump product"})
    if '{{clip}}' in chunk:
        chunk = chunk.replace('<div style="position: relative; aspect-ratio: 400 / 420; background: #15171A; overflow: hidden">',
                              '<div class="ca-ba" data-ca-ba style="position: relative; aspect-ratio: 400 / 420; background: #15171A; overflow: hidden; --pos: 50%">')
        chunk = chunk.replace('clip-path: {{clip}}', 'clip-path: inset(0 calc(100% - var(--pos)) 0 0)')
        chunk = chunk.replace('left: {{left}}', 'left: var(--pos)')
        chunk = chunk.replace('value="{{pos}}" onChange="{{onSlide}}"', 'value="50" data-ca-ba-range')
    if page == 'Why' and name == 'calculator':
        defaults = dict(trucks=20, repaint=15000, years=5, repairs=2000, days=3, daily=1500)
        for k, v in defaults.items():
            chunk = re.sub(r'value="\{\{%s\}\}" onInput="\{\{set\w+\}\}"' % k, 'value="%d" data-ca-calc="%s"' % (v, k), chunk)
        chunk = chunk.replace('{{total}}', '$190,000').replace('<span class="dsp" style="font-size: clamp(40px,4.4cqi,60px); color: #fff">', '<span class="dsp" data-ca-calc-total aria-live="polite" style="font-size: clamp(40px,4.4cqi,60px); color: #fff">', 1)
    if 'hhead' in chunk:
        chunk = chunk.replace('<img loading="lazy" ', '<img fetchpriority="high" ', 1)
    if '<details' in chunk and 'Straight answers' in chunk:
        chunk = faq_schema(chunk)
    chunk = re.sub(r'\s+on(Click|Input|Change)="\{\{[^}]*\}\}"', '', chunk)
    chunk = convert_form(chunk, {'Main': 'Homepage demo booking', 'Demo': 'Onsite demo booking', 'TradeBulk': 'Trade and bulk quote', 'Enquire': 'General enquiry'}.get(page, page))
    chunk = fix_sds(chunk)
    return chunk, extra


PAGES = {
    'Main': ('index', None),
    'Shop': ('page.shop', 'Shop'),
    'Demo': ('page.book-onsite-demo', 'Book Onsite Demo'),
    'Why': ('page.why-crete-away', 'Why Crete-Away+'),
    'HowItWorks': ('page.how-it-works', 'How It Works'),
    'Applications': ('page.applications', 'Applications'),
    'TradeBulk': ('page.trade-bulk-supply', 'Trade & Bulk'),
    'Enquire': ('page.contact', 'Enquire'),
    'Product': ('product', 'Product'),
}
GLOBAL = {'announcement', 'nav', 'footer', 'mobile sticky bar'}
templates = {}
for page, (tpl, label) in PAGES.items():
    body = fix_common(body_of(page + '.dc.html'))
    order, secs = [], {}
    for name, chunk in chunks(body):
        if name in GLOBAL or name == 'lead': continue
        if page == 'Product' and name in ('breadcrumb', 'product'): continue
        if page == 'Why' and 'Run your own numbers' in chunk: name = 'calculator'
        if page == 'Main':
            hm = re.search(r'<h2[^>]*>(.*?)</h2>', chunk, re.S) or re.search(r'<p class="eye"[^>]*>(.*?)</p>', chunk, re.S)
            name = ' '.join(strip_tags(hm.group(1)).split()[:3]) if hm else name
            if 'hhead' in chunk: name = 'hero'
            if 'ca-size-cards' in chunk or 'class="card"' in chunk and 'Add to Cart' in chunk: name = 'shop'
        chunk, extra = special(page, name, chunk)
        left = re.findall(r'\{\{[A-Za-z0-9_.$]+\}\}|<sc-|onClick=|\.dc\.html|/_blob/', chunk)
        assert not left, (page, name, left)
        base = slug(name); key0 = base; n = 2
        while key0 in secs: key0 = '%s-%d' % (base, n); n += 1
        name = key0
        fname = 'ca-%s-%s' % (slug(page if page != 'Main' else 'home'), slug(name))
        title = '%s: %s' % ('Home' if page == 'Main' else label, name.title())
        enabled = {"templates": [tpl.split('.')[0]]}
        write_section(fname, section(fname, title, chunk, extra, enabled=enabled))
        key = slug(name)
        secs[key] = {"type": fname, "settings": {}}
        if extra:
            for e in extra:
                if e['id'] == 'product': secs[key]['settings']['product'] = 'crete-away-concrete-remover'
        order.append(key)
    if page == 'Product':
        secs = {'main': {"type": "ca-main-product", "settings": {}}, **secs}
        order = ['main'] + order
    templates[tpl] = {"sections": secs, "order": order}

# ------------------------------------------------------------------ global sections
main_body = fix_common(body_of('Main.dc.html'))
gl = dict((n, c) for n, c in chunks(main_body) if n in GLOBAL)
nav = gl['nav']
nav = nav.replace('href="/pages/shop" aria-label="Cart, 0 items"', 'href="{{ routes.cart_url }}" data-ca-cart-link aria-label="Cart, {{ cart.item_count }} items"')
nav = nav.replace('<circle cx="17" cy="19" r="1.4"></circle></svg></a>',
                  '<circle cx="17" cy="19" r="1.4"></circle></svg><span data-ca-cart-count aria-hidden="true" style="position: absolute; top: 4px; right: 2px; min-width: 18px; height: 18px; padding: 0 5px; border-radius: 9px; background: #B3202C; color: #fff; font-size: 11px; font-weight: 600; line-height: 18px; text-align: center"{% if cart.item_count == 0 %} hidden{% endif %}>{{ cart.item_count }}</span></a>')
nav = nav.replace('aria-label="Cart, {{ cart.item_count }} items" style="display: flex;', 'aria-label="Cart, {{ cart.item_count }} items" style="position: relative; display: flex;')
nav = nav.replace('<details class="mnav">', '<details class="mnav" data-ca-menu>')
nav = nav.replace('<img loading="lazy" src=', '<img src=')
assert '{{ routes.cart_url }}' in nav and 'data-ca-cart-count' in nav
write_section('ca-header', section('ca-header', 'Header', nav, klass='ca-header-section', enabled={"groups": ["header"]}))
write_section('ca-announcement', section('ca-announcement', 'Announcement bar', gl['announcement'], enabled={"groups": ["header"]}))
foot = gl['footer'].replace('&copy;', '&copy;')
foot = re.sub(r'©\s*\d{4}', '© {{ "now" | date: "%Y" }}', foot)
# Bottom row: policy links and agency credit (theme-only, not in the design artboards)
FOOT_BOTTOM = """<div class="wrap" style="margin-top: 44px; padding-top: 22px; border-top: 1px solid #2A2E33; display: flex; flex-wrap: wrap; gap: 14px 28px; align-items: center; justify-content: space-between; font-size: 14px">
<nav aria-label="Policies" style="display: flex; flex-wrap: wrap; gap: 10px 22px"><a href="/pages/terms" style="color: #C9CFD6">Terms of Sale</a><a href="/pages/shipping" style="color: #C9CFD6">Shipping</a><a href="/pages/warranty" style="color: #C9CFD6">Warranty</a><a href="/pages/returns" style="color: #C9CFD6">Returns</a></nav>
<p style="margin: 0; color: #8A939C; display: flex; flex-wrap: wrap; gap: 6px 24px"><span>&copy; {{ "now" | date: "%Y" }} Environmental Control Systems</span><span>Site by <span class="ca-heart" role="img" aria-label="love">&#10084;&#65039;</span> <a href="https://pretty.com.au" target="_blank" rel="noopener" style="color: #F3F1EC">Pretty</a></span></p>
</div>
<style>.cap .ca-heart{display:inline-block;color:#B3202C;animation:ca-beat 1.4s ease-in-out infinite;transform-origin:center}@keyframes ca-beat{0%,40%,100%{transform:scale(1)}15%{transform:scale(1.25)}25%{transform:scale(.95)}}@media (prefers-reduced-motion:reduce){.cap .ca-heart{animation:none}}</style>
"""
assert foot.count('</footer>') == 1
foot = foot.replace('</footer>', FOOT_BOTTOM + '</footer>')
write_section('ca-footer', section('ca-footer', 'Footer', foot, enabled={"groups": ["footer"]}))
mbar = gl['mobile sticky bar'].replace('position: sticky; bottom: 0; z-index: 30; ', '')
write_section('ca-mobile-bar', '<div class="cap ca-mbar-wrap">\n' + mbar + '\n</div>\n\n{% schema %}\n' + json.dumps({"name": "Mobile buy bar", "enabled_on": {"groups": ["footer"]}, "settings": []}, indent=2) + '\n{% endschema %}\n')

# ------------------------------------------------------------------ templates
for tpl, data in templates.items():
    open(THEME + 'templates/%s.json' % tpl, 'w').write(json.dumps(data, indent=2) + '\n')
open(THEME + 'sections/header-group.json', 'w').write(json.dumps({"type": "header", "name": "Header group", "sections": {"announcement": {"type": "ca-announcement", "settings": {}}, "header": {"type": "ca-header", "settings": {}}}, "order": ["announcement", "header"]}, indent=2) + '\n')
open(THEME + 'sections/footer-group.json', 'w').write(json.dumps({"type": "footer", "name": "Footer group", "sections": {"footer": {"type": "ca-footer", "settings": {}}, "mobile-bar": {"type": "ca-mobile-bar", "settings": {}}}, "order": ["footer", "mobile-bar"]}, indent=2) + '\n')
shutil.copy('/home/claude/site/port/ca-main-product.liquid', THEME + 'sections/ca-main-product.liquid')
print('sections:', len(written)); print('templates:', list(templates))
shutil.copy('/home/claude/site/port/ca-policy.liquid', THEME + 'sections/ca-policy.liquid')
for f in os.listdir('/home/claude/site/port/templates'):
    shutil.copy('/home/claude/site/port/templates/' + f, THEME + 'templates/' + f)
