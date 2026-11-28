"""Build the browsable GitHub Pages copy of the theme into repo/site/."""
import os, re, subprocess
SITE = '/home/claude/repo/crete-away-website/site/'
PAGES = {
    'index': ('index', 'Concrete Remover for Trucks & Plant | Crete-Away+ Australia'),
    'page.shop': ('shop', 'Shop | Crete-Away+'),
    'product': ('product', 'Crete-Away+ Concrete Remover - 5 L to 1,000 L | Buy Online'),
    'page.book-onsite-demo': ('book-onsite-demo', 'Book an Onsite Demo | Crete-Away+'),
    'page.why-crete-away': ('why-crete-away', 'Hydrochloric Acid Alternative for Concrete | Crete-Away+'),
    'page.how-it-works': ('how-it-works', 'How to Remove Hardened Concrete | Crete-Away+'),
    'page.applications': ('applications', 'Concrete Remover Uses: Trucks, Pumps & Plant | Crete-Away+'),
    'page.trade-bulk-supply': ('trade-bulk-supply', 'Bulk Concrete Remover Supply - Drums & IBCs | Crete-Away+'),
    'page.contact': ('contact', 'Enquire | Crete-Away+'),
    'page.terms': ('terms', 'Terms of Sale | Crete-Away+'),
    'page.shipping': ('shipping', 'Shipping & Delivery | Crete-Away+'),
    'page.warranty': ('warranty', 'Product Warranty | Crete-Away+'),
    'page.returns': ('returns', 'Returns & Refunds | Crete-Away+'),
}
env = dict(os.environ, CA_STATIC='1')
subprocess.run(['node', '/home/claude/site/render/render.js', *PAGES], check=True, env=env, cwd='/home/claude/site/render', stdout=subprocess.DEVNULL)
for tpl, (name, title) in PAGES.items():
    src = SITE + tpl + '.html'
    s = open(src).read().replace('__TITLE__', title.replace('&', '&amp;'))
    s = re.sub(r'"url": "/products/[a-z0-9-]+\?variant=', '"url": "product.html?variant=', s)
    s = re.sub(r'href="/products/[a-z0-9-]+\?variant=', 'href="product.html?variant=', s)
    s = re.sub(r'href="/products/[a-z0-9-]+"', 'href="product.html"', s)
    s = re.sub(r'href="/pages/([a-z0-9-]+)"', r'href="\1.html"', s)
    s = s.replace('href="/cart"', 'href="shop.html"').replace('href="/"', 'href="index.html"')
    left = re.findall(r'(?:href|action)="/[^"]*"', s)
    assert not left, (name, left)
    os.remove(src)
    open(SITE + name + '.html', 'w').write(s)
print('built', len(PAGES), 'pages')
