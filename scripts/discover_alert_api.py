from collect import *
from bs4 import BeautifulSoup
import re
h=BeautifulSoup((R/'raw/warnings/sachet_feed_page.html').read_text(encoding='utf-8'),'html.parser')
links=[s['src'] for s in h.find_all('script',src=True)]
def scan(link):
 try:
  t=requests.get('https://sachet.ndma.gov.in'+link,timeout=20).text
  matches=re.findall(r'.{0,90}(?:Fetch[A-Za-z]+|[Rr][Ss][Ss]|cap_public_website).{0,150}',t)
  if matches:
   name=link.rsplit('/',1)[-1];(R/'logs'/name).write_text(t,encoding='utf-8');return name,matches[:25]
 except:return None
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 for x in ex.map(scan,links):
  if x:print(x,flush=True)
