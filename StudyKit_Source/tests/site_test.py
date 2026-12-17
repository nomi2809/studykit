from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET
import re
root=Path(__file__).resolve().parents[1]/'dist'
class Parser(HTMLParser):
    def __init__(self):super().__init__();self.links=[];self.ids=set();self.labels=[];self.forms=0;self.h1=0;self.title=0;self.canonical=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids,f'duplicate id {a["id"]}'
            self.ids.add(a['id'])
        if tag=='h1':self.h1+=1
        if tag=='title':self.title+=1
        if tag=='label' and 'for' in a:self.labels.append(a['for'])
        if tag=='link' and a.get('rel')=='canonical':self.canonical.append(a['href'])
        if tag in ('a','link','script','img'):
            href=a.get('href') or a.get('src')
            if href and href.startswith('/'):self.links.append(href)
sitemap=ET.parse(root/'sitemap.xml').getroot()
urls=[i.text for i in sitemap.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
assert len(urls)==12
titles=set()
for file in root.rglob('*.html'):
    html=file.read_text()
    p=Parser();p.feed(html)
    assert p.h1==1 and p.title==1,file
    for label in p.labels:assert label in p.ids,(file,label)
    for href in p.links:
        target=root/urlsplit(href).path.lstrip('/')
        assert (target/'index.html').is_file() if target.is_dir() else target.is_file(), (file,href)
    for canonical in p.canonical:assert canonical in urls
    title=re.search(r'<title>(.*?)</title>',html).group(1)
    assert title not in titles; titles.add(title)
for url in urls:
    path=root/urlsplit(url).path.lstrip('/')/'index.html'
    assert path.is_file(),url
    assert f'href="{url}"' in path.read_text(),url
print(f'{len(titles)} pages passed title, internal-link, canonical and label checks.')
