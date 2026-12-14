from pathlib import Path
import requests,json,rasterio
from rasterio.windows import from_bounds
from shapely.geometry import shape
R=Path('dataset');p=R/'raw/population/ind_pop_2025_CN_100m_R2025A_v1.part';u='https://data.worldpop.org/GIS/Population/Global_2015_2030/R2025A/2025/IND/v1/100m/constrained/ind_pop_2025_CN_100m_R2025A_v1.tif'
with requests.get(u,headers={'Range':f'bytes={p.stat().st_size}-'},stream=True,timeout=(15,45)) as r:
 print('response',r.status_code,r.headers.get('Content-Range'),r.headers.get('Content-Length'),flush=True)
 if r.status_code==206 and r.headers.get('Content-Range','').startswith(f'bytes {p.stat().st_size}-'):
  with p.open('ab') as f:
   for chunk in r.iter_content(1024*1024):f.write(chunk)
  p.rename(p.with_suffix('.tif'));print('completed',flush=True)
 else:
  geom=json.loads((R/'processed/cuddalore_district.geojson').read_text())['features'][0]['geometry']
  with rasterio.open(p) as src:
   w=from_bounds(*shape(geom).bounds,src.transform).round_offsets().round_lengths();a=src.read(window=w);pr=src.profile.copy();pr.update(height=a.shape[1],width=a.shape[2],transform=src.window_transform(w),compress='deflate')
   with rasterio.open(R/'raw/population/worldpop_2025_native_window.tif','w',**pr) as out:out.write(a)
   print('district native window recovered',a.shape,flush=True)
