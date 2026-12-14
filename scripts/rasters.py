from collect import *
import rasterio,numpy as np
from rasterio.windows import from_bounds
from rasterio.mask import mask
from shapely.geometry import shape
geom=json.loads((R/'processed/cuddalore_district.geojson').read_text())['features'][0]['geometry'];bounds=shape(geom).bounds
jobs=[('population/worldpop_2025','https://data.worldpop.org/GIS/Population/Global_2015_2030/R2025A/2025/IND/v1/100m/constrained/ind_pop_2025_CN_100m_R2025A_v1.tif','WorldPop','CC BY 4.0'),('landcover/worldcover_2021','https://esa-worldcover.s3.eu-central-1.amazonaws.com/v200/2021/map/ESA_WorldCover_10m_2021_v200_N09E078_Map.tif','ESA WorldCover','CC BY 4.0')]
def clip(job):
 name,url,provider,license=job;out=R/'raw'/f'{name}_native_window.tif';out.parent.mkdir(parents=True,exist_ok=True)
 rec=dict(file=str(out.relative_to(R)),url=url,provider=provider,license=license,kind='modelled',retrieved_at=NOW,transformations='HTTP range read native pixel-aligned bounding window; no resampling; not full source raster')
 try:
  if not out.exists():
   with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',GDAL_HTTP_TIMEOUT='45',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif'):
    with rasterio.open(url) as s:
     w=from_bounds(*bounds,s.transform).round_offsets().round_lengths();a=s.read(window=w);pr=s.profile.copy();pr.update(width=a.shape[2],height=a.shape[1],transform=s.window_transform(w),compress='deflate')
     with rasterio.open(out,'w',**pr) as dst:dst.write(a)
  with rasterio.open(out) as s:
   a,tr=mask(s,[geom],crop=True);pr=s.profile.copy();pr.update(height=a.shape[1],width=a.shape[2],transform=tr)
   dstpath=R/'processed'/(name.split('/')[-1]+'_district.tif')
   with rasterio.open(dstpath,'w',**pr) as dst:dst.write(a)
   rec.update(status='collected',crs=str(s.crs),resolution=s.res,shape=a.shape,bytes=out.stat().st_size,sha256=hashlib.sha256(out.read_bytes()).hexdigest(),nodata=s.nodata)
 except Exception as e:rec.update(status='access-blocked',error=str(e))
 (R/'logs'/(name.replace('/','_')+'.json')).write_text(json.dumps(rec,indent=2));print(rec,flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:list(ex.map(clip,jobs))
