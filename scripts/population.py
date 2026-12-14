from collect import *
u='https://data.worldpop.org/GIS/Population/Global_2015_2030/R2025A/2025/IND/v1/100m/constrained/ind_pop_2025_CN_100m_R2025A_v1.tif'
p=R/'raw/population/ind_pop_2025_CN_100m_R2025A_v1.tif';rec=dict(file=str(p.relative_to(R)),url=u,provider='WorldPop',license='CC BY 4.0',kind='modelled population count',retrieved_at=NOW)
try:
 if not p.exists():
  with requests.get(u,stream=True,timeout=(20,55)) as r:
   r.raise_for_status()
   with p.with_suffix('.part').open('wb') as f:
    for chunk in r.iter_content(1024*1024):f.write(chunk)
  p.with_suffix('.part').replace(p)
 rec.update(status='collected',bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest());print(rec,flush=True)
except Exception as e:rec.update(status='access-blocked',error=str(e));print(rec,flush=True)
(R/'logs/population_full.json').write_text(json.dumps(rec,indent=2))
