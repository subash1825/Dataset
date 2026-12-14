from pathlib import Path
import requests
p=Path('dataset/raw/population/ind_pop_2025_CN_100m_R2025A_v1.part');base='https://data.worldpop.org/GIS/Population/Global_2015_2030/R2025A/2025/IND/v1/100m/constrained/ind_pop_2025_CN_100m_R2025A_v1.tif'
for suffix in ['?download=1','?resiliotwin=20260920']:
 with requests.get(base+suffix,headers={'Range':f'bytes={p.stat().st_size}-','Accept-Encoding':'identity'},stream=True,timeout=(10,40)) as r:
  print(r.status_code,r.headers.get('Content-Range'),r.headers.get('Content-Length'),flush=True)
  if r.status_code==206 and r.headers.get('Content-Range','').startswith(f'bytes {p.stat().st_size}-'):
   with p.open('ab') as f:
    for c in r.iter_content(1024*1024):f.write(c)
   p.rename(p.with_suffix('.tif'));print('RESUMED COMPLETE',flush=True);break
