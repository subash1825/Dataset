import requests
from bs4 import BeautifulSoup
for u in ['https://data.worldpop.org/GIS/Population/Global_2015_2030/R2025A/2025/IND/v1/','https://data.worldpop.org/repo/prj/Global_2015_2030/R2025A/2025/IND/v1/']:
 try:
  r=requests.get(u,timeout=20); print(u,r.status_code,[(a.get('href')) for a in BeautifulSoup(r.text,'html.parser').find_all('a')])
 except Exception as e:print(e)
