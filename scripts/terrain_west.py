from collect import *
u='https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N11_00_E078_00_DEM/Copernicus_DSM_COG_10_N11_00_E078_00_DEM.tif'
fetch('terrain/copernicus_n11_e078.tif',u,'modelled DSM','Copernicus DEM','Copernicus DEM free licence; retain attribution')
import rasterio
from rasterio.merge import merge
from rasterio.mask import mask
from rasterio.io import MemoryFile
p=R/'raw/terrain/copernicus_n11_e078.tif'
if p.exists():
 geom=json.loads((R/'processed/cuddalore_district.geojson').read_text())['features'][0]['geometry']
 with rasterio.open(p) as a,rasterio.open(R/'raw/existing_project/copernicus_dsm_n11_e079.tif') as b:
  data,tr=merge([a,b]);pr=a.profile.copy();pr.update(width=data.shape[2],height=data.shape[1],transform=tr,compress='deflate')
  with MemoryFile() as mem:
   with mem.open(**pr) as d:d.write(data)
   with mem.open() as d:clipped,tr2=mask(d,[geom],crop=True)
  pr.update(height=clipped.shape[1],width=clipped.shape[2],transform=tr2)
  with rasterio.open(R/'processed/copernicus_dsm_30m_district.tif','w',**pr) as d:d.write(clipped)
 print('District DSM complete')
