"""Builds index.html and docs/index.html (the website) and proposal/show-owner.html (the pitch).
Run from the repo root: python3 build.py (needs internet, for the fonts)."""
import re,json,base64,urllib.request as u,urllib.parse as p
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
get=lambda x:u.urlopen(u.Request(x,headers=UA)).read()
A=''.join(map(chr,range(32,127)))
def css(q,keep=None):
    c=get('https://fonts.googleapis.com/css2?'+q).decode()
    bl=re.findall(r'(?:/\* ([\w-]+) \*/\s*)?(@font-face \{.*?\})',c,re.S)
    return ''.join(re.sub(r'url\((https[^)]+)\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(get(m[1])).decode()+')',b) for n,b in bl if not keep or n in keep)
d=css('family=Dela+Gothic+One&text='+p.quote(A+'香港'))
s=css('family=Mukta:wght@400;600;700',['latin','latin-ext'])
h=css('family=Mukta:wght@400;600;700;800',['latin','latin-ext','devanagari'])
site=open('src/site.src.html').read().replace('/*FONTS*/',d+s).replace('/*QR*/',open('src/qrcode.js').read())
# While the site is a preview, keep it out of Google.
if re.search(r'preview:\s*true',site): site=site.replace('<title>','<meta name="robots" content="noindex">\n<title>',1)
# Same page in both places, so GitHub Pages works from / (root) or /docs.
for f in ('index.html','docs/index.html'): open(f,'w').write(site)
js=json.dumps(site).replace('</','<\\/').replace('<!--','<\\!--')
open('proposal/show-owner.html','w').write(open('src/pitch.src.html').read().replace('/*FONTS*/',d+h).replace('/*SITE*/null',js))
