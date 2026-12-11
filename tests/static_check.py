from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import subprocess
R=Path(__file__).resolve().parents[1]
class Check(HTMLParser):
 def __init__(self): super().__init__(); self.links=[]; self.ids=set(); self.h1=0; self.title=0; self.ctrl=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='h1':self.h1+=1
  if tag=='title':self.title+=1
  if 'id' in a:
   assert a['id'] not in self.ids, a['id'];self.ids.add(a['id'])
  if 'aria-controls' in a:self.ctrl.append(a['aria-controls'])
  for key in ['href','src']:
   if key in a:self.links.append(a[key])
  if tag=='img':assert 'alt' in a
pages=sorted(R.rglob('index.html'));assert len(pages)==9
for f in pages:
 c=Check();c.feed(f.read_text());assert c.h1==1 and c.title==1,f
 assert all(i in c.ids for i in c.ctrl),f
 for link in c.links:
  u=urlsplit(link)
  if u.scheme or not u.path:continue
  p=(f.parent/unquote(u.path)).resolve()
  assert p.is_file(),(f,link)
 assert 'residence permit' not in f.read_text().lower()
print('PASS: nine pages, page headings, IDs, controls, all local resources, image alt attributes, no residence permit.')
try:subprocess.run(['node','--check',str(R/'assets/app.js')],check=True);print('PASS: JavaScript syntax')
except FileNotFoundError: print('Node unavailable; JS syntax check skipped.')
