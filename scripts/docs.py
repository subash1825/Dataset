from collect import *
from bs4 import BeautifulSoup
h=BeautifulSoup((R/'raw/warnings/sachet_feed_page.html').read_text(encoding='utf-8'),'html.parser')
print([(a.get_text(' ',strip=True),a.get('href')) for a in h.find_all('a') if any(x in (str(a.get('href'))+a.get_text()).lower() for x in ['rss','xml','feed'])])
fetch('weather/isd_format.pdf','https://www.ncei.noaa.gov/data/global-hourly/doc/isd-format-document.pdf','documentation','NOAA','US government public data')
fetch('population/worldpop_release.pdf','https://data.worldpop.org/repo/prj/Global_2015_2030/R2025A/doc/Global2_Release_Statement_R2025A_v1.pdf','documentation','WorldPop','CC BY 4.0')
