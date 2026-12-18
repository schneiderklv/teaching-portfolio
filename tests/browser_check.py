from playwright.sync_api import sync_playwright
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import functools,threading
from urllib.parse import urlparse
R=Path(__file__).resolve().parents[1]
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(R.parent)))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/{R.name}/'
pages=sorted(R.rglob('index.html'))
with sync_playwright() as p:
 b=p.chromium.launch(args=['--no-sandbox'])
 for width,height in [(1440,960),(390,844)]:
  page=b.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
  errors=[]
  page.on('pageerror',lambda error:errors.append(str(error)))
  for f in pages:
   target=url+f.relative_to(R).as_posix()
   assert page.goto(target).status==200,target
   page.wait_for_load_state('networkidle')
   assert page.locator('h1').count()==1, target
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),('overflow',target,width)
   for link in page.locator('a[href]').evaluate_all("(els)=>els.map(e=>e.href)"):
    if url in link:
     path=urlparse(link).path.removeprefix(f'/{R.name}/')
     assert (R/path).is_file(),(target,link)
   for src in page.locator('img[src]').evaluate_all('(els)=>els.map(e=>e.src)'):
    if url in src: assert (R/urlparse(src).path.removeprefix(f'/{R.name}/')).is_file(),src
   if f==R/'index.html':
    page.screenshot(path=f'site-home-{width}.png',full_page=True)
    if width==390:
     page.get_by_role('button',name='Menu').click();assert page.get_by_role('navigation').is_visible();page.keyboard.press('Escape');assert not page.get_by_role('navigation').is_visible()
   if 'profile' in str(f):
    page.goto(target+'#de')
    assert page.locator('#de').get_attribute('open') is not None
    page.locator('#de summary').click()
    assert page.locator('#de').get_attribute('open') is None
   if 'expertise' in str(f):
    page.get_by_role('button',name='Design Objectives & curriculum').click();assert page.locator('#panel-design').is_visible();assert not page.locator('#panel-diagnose').is_visible()
   if 'aviation-english' in str(f):
    page.locator('summary').first.click();assert page.locator('details.module').first.get_attribute('open') is not None
    page.get_by_role('radio',name='A passenger feels unwell and needs assistance.').check();page.get_by_role('button',name='Check answer').click();assert 'Correct.' in page.locator('.result').inner_text()
   if 'personalised-learning' in str(f):
    page.locator('[data-enlarge]').first.click();assert page.locator('dialog').is_visible();page.keyboard.press('Escape');assert not page.locator('dialog').is_visible()
    page.get_by_role('radio',name='have no choice in the matter').check();page.get_by_role('button',name='Check answer').click();assert 'Correct.' in page.locator('.result').inner_text()
   if 'professional-english' in str(f):
    page.get_by_role('radio',name='I’ll check the timetable').check()
    page.get_by_role('button',name='Check answer').click()
    assert 'Not quite.' in page.locator('.result').inner_text()
    page.get_by_role('button',name='Reset').click()
    assert page.locator('.result').inner_text() == '' 
    page.get_by_role('radio',name='I’ll ask AI to draft the email.').check();page.get_by_role('button',name='Check answer').click();assert 'Correct.' in page.locator('.result').inner_text()
   if 'academic-writing-lab' in str(f):
    for i in range(4):page.locator('textarea').nth(i).fill('Example text '+str(i+1))
    page.get_by_role('button',name='Review structure').click();assert 'Your argument:' in page.locator('.result').inner_text()
    if width==1440:page.screenshot(path='site-case-1440.png',full_page=True)
  assert not errors,errors
  page.close()
 print('PASS: 9 pages × desktop/mobile; internal links, static assets, browser errors, responsive overflow, navigation, diagram, modules, lightbox, quizzes and writing exercise.')
 b.close()
server.shutdown()
