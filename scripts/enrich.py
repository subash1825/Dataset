from pathlib import Path
import json,pandas as pd,numpy as np,rasterio
from rasterio.mask import mask
from shapely.geometry import shape,Point
R=Path(__file__).resolve().parents[1];out=R/'processed';geom=json.loads((out/'cuddalore_district.geojson').read_text())['features'][0]['geometry'];aoi=shape(geom)
for p in (R/'raw/population').glob('ind_pop*.tif'):
 if '_100m_' not in p.name and '_1km_' not in p.name:continue
 label='100m' if '_100m_' in p.name else '1km'
 with rasterio.open(p) as s:
  arr,tr=mask(s,[geom],crop=True);pr=s.profile.copy();pr.update(height=arr.shape[1],width=arr.shape[2],transform=tr,compress='deflate');valid=arr!=s.nodata
  with rasterio.open(out/f'worldpop_2025_{label}_district.tif','w',**pr) as dst:dst.write(arr)
  (R/'metadata'/f'population_{label}.json').write_text(json.dumps(dict(source=p.name,year=2025,native_resolution_degrees=s.res,crs=str(s.crs),units='people per cell',method='WorldPop R2025A constrained population; 1km UA is UN adjusted when present',population_cell_center_sum=float(arr[valid].sum(dtype=np.float64)),valid_cells=int(valid.sum()),processing='Native raster mask by district polygon; no interpolation or resampling; boundary cells included by center, so edge approximation remains; no claim of 10m resolution.'),indent=2))
if (out/'osm_buildings.geojson').exists():
 j=json.loads((out/'osm_buildings.geojson').read_text());features=j['features']
 with rasterio.open(R/'raw/existing_project/reference/N11E079_FABDEM_V1-2.tif') as s:
  for f in features:
   pt=shape(f['geometry']).representative_point();pr=f['properties'];pr['property_id']=None;pr['ground_elevation_method']='FABDEM v1.2 representative-point raster sample; modelled terrain'
   if s.bounds.left<=pt.x<s.bounds.right and s.bounds.bottom<=pt.y<s.bounds.top:
    z=float(next(s.sample([(pt.x,pt.y)]))[0]);pr['ground_elevation_m']=z if z!=s.nodata else None
   else:pr['ground_elevation_m']=None
   for col in ['height','building:levels','addr:housenumber','addr:street','addr:postcode','building:use','rooms','floor_area','energy_rating']:pr.setdefault(col,None)
 (out/'buildings_enriched.geojson').write_text(json.dumps(j))
 pd.DataFrame([f['properties'] for f in features]).to_csv(out/'building_attributes.csv',index=False)
 print('enriched buildings',len(features))
pd.DataFrame([dict(geography='Chennai',period='2025-Q4',measure='HPI assessment price annual change',value=8.2,units='percent YoY',index_base=None,source='NHB RESIDEX December 2025 release',locality_status='outside-area proxy only; not Cuddalore price index'),dict(geography='50 city composite India',period='2025-Q4',measure='HPI assessment price annual change',value=5.0,units='percent YoY',index_base=None,source='NHB RESIDEX December 2025 release',locality_status='national urban proxy only')]).to_csv(out/'housing_index_proxy_changes.csv',index=False)
print('enrichment finished')
