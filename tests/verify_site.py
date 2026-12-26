import json, pathlib, re
PUB = pathlib.Path(__file__).resolve().parent.parent / 'public'
htmls = sorted(PUB.rglob('*.html'))
assert len(htmls) == 83, f'Expected 83 HTML pages, found {len(htmls)}'
for f in htmls:
    t = f.read_text(encoding='utf-8')
    assert not re.search(r'<script[^>]+src=["\']https?://', t, re.I)
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
    assert m
    json.loads(m.group(1))
    tm = re.search(r'<title>(.*?)</title>', t)
    assert tm and len(tm.group(1)) <= 70
assert (PUB / 'sitemap.xml').exists() and (PUB / 'robots.txt').exists()
print(f'MCPINDEX SITE VERIFIED: {len(htmls)} pages PASS')
