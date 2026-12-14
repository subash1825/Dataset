from pathlib import Path
import json,rasterio,numpy as np,pandas as pd
from rasterio.mask import mask
from shapely.geometry import shape,Point
R=Path(__file__).resolve().parents[1];geom=json.loads((R/'processed/cuddalore_district.geojson').read_text())['features'][0]['geometry'];aoi=shape(geom)
for name,source in [('fabdem_30m','reference/N11E079_FABDEM_V1-2.tif'),('copernicus_dsm_30m','copernicus_dsm_n11_e079.tif')]:
 with rasterio.open(R/'raw/existing_project'/source) as s:
  a,tr=mask(s,[geom],crop=True);pr=s.profile.copy();pr.update(height=a.shape[1],width=a.shape[2],transform=tr,compress='deflate')
  with rasterio.open(R/'processed'/(name+'_district_partial.tif'),'w',**pr) as d:d.write(a)
# CWC: preserve data-quality flags and identify all nearby gauges spatially.
p=R/'processed/existing_project/cuddalore_river_levels.csv';d=pd.read_csv(p);d['inside_district']=[aoi.covers(Point(x,y)) for x,y in zip(d.Longitude,d.Latitude)];d['water_level_datum']='unknown';d['timestamp_timezone']='assumed IST; source has no timezone';d.to_csv(R/'processed/cwc_cuddalore_river_levels_flagged.csv',index=False)
(R/'metadata/study_area.json').write_text(json.dumps(dict(collection_area='Cuddalore district',administrative_level='ADM2 district',boundary_source='geoBoundaries gbOpen IND ADM2; Pathways/lgdirectory',boundary_year=2021,boundary_version='IND-ADM2-76128533',crs='EPSG:4326',projected_crs='EPSG:32644',bbox=list(aoi.bounds),existing_simulation_bbox=[79.6,11.6,79.9,11.9],decision='Project specifies a coastal bounding box, no administrative city/district polygon. District used as collection envelope; existing simulation box retained separately.',terrain_limit='Existing N11E079 terrain tile does not cover western district below longitude 79; partial coverage explicitly named.'),indent=2))
print('terrain processed')
