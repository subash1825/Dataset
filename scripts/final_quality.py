from pathlib import Path
import json,pandas as pd,numpy as np,xml.etree.ElementTree as ET,hashlib,datetime
from shapely.geometry import shape,Point,Polygon,mapping
from shapely.ops import transform
from pyproj import Transformer
R=Path(__file__).resolve().parents[1];aoi=shape(json.loads((R/'processed/cuddalore_district.geojson').read_text())['features'][0]['geometry']);project=Transformer.from_crs(4326,32644,always_xy=True).transform;paoi=transform(project,aoi)
d=pd.read_csv(R/'processed/weather_stations.csv');d['inside_district']=[aoi.covers(Point(x,y)) for x,y in zip(d.LON,d.LAT)];d['distance_to_district_km']=[transform(project,Point(x,y)).distance(paoi)/1000 for x,y in zip(d.LON,d.LAT)];d.to_csv(R/'processed/weather_stations.csv',index=False)
features=[];issues=[]
for p in (R/'raw/warnings/cap').glob('*_polygon.xml'):
 id=p.stem.replace('_polygon','');t=ET.parse(p.with_name(id+'.xml')).getroot();seen=set()
 for i,el in enumerate(ET.parse(p).getroot().findall('.//{*}polygon')):
  g=Polygon([(float(x.split(',')[1]),float(x.split(',')[0])) for x in el.text.split()])
  if not g.is_valid:issues.append(dict(identifier=id,issue='invalid polygon'));continue
  if g.wkb in seen:continue
  seen.add(g.wkb);props=dict(identifier=t.findtext('.//{*}identifier'),severity=t.findtext('.//{*}severity'),event=t.findtext('.//{*}event'),sent=t.findtext('.//{*}sent'),effective=t.findtext('.//{*}effective'),expires=t.findtext('.//{*}expires'),area_description=t.findtext('.//{*}areaDesc'),headline=t.findtext('.//{*}headline'),geographic_role='national context; outside district' if not g.intersects(aoi) else 'intersects district')
  features.append(dict(type='Feature',geometry=mapping(g),properties=props))
(R/'processed/national_alert_polygons_context.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=features)))
(R/'logs/alert_geometry_quality.json').write_text(json.dumps(dict(unique_polygons=len(features),invalid_polygons=issues,local_intersections=sum(shape(f['geometry']).intersects(aoi) for f in features)),indent=2))
# Quarantine incomplete download evidence; never count partial TIFF bytes as population data.
p=R/'raw/population/ind_pop_2025_CN_100m_R2025A_v1.part'
if p.exists():
 with p.open('rb') as f:checksum=hashlib.file_digest(f,'sha256').hexdigest()
 (R/'logs/population_100m_incomplete.json').write_text(json.dumps(dict(bytes_received=p.stat().st_size,expected_bytes=778106191,sha256_of_incomplete_file=checksum,status='download timed out; three range-resume attempts returned 200 full file instead of 206; incomplete TIFF not readable',substitution='WorldPop R2025A native 1km UN-adjusted 2025 raster successfully downloaded',partial_file='removed after recording evidence'),indent=2))
 p.unlink()
print('National unique polygons',len(features),'invalid',len(issues))
