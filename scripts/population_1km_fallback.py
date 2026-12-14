from collect import *
from bs4 import BeautifulSoup
u='https://data.worldpop.org/GIS/Population/Global_2015_2030/R2025A/2025/IND/v1/1km_ua/'
for i in range(3):
 r=requests.get(u,timeout=30);r.raise_for_status();h=BeautifulSoup(r.text,'html.parser');links=[a['href'] for a in h.find_all('a',href=True) if not a['href'].startswith(('/','?'))];print(u,links,flush=True)
 if any(s.endswith('.tif') for s in links):
  n=next(s for s in links if s.endswith('.tif'));fetch('population/'+n,u+n,'modelled population count','WorldPop','CC BY 4.0');break
 if links:u+=links[0]

