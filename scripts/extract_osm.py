from pathlib import Path
import json,osmium
from shapely.geometry import shape,Polygon,LineString,Point,mapping,box
from shapely.ops import transform
from pyproj import Transformer
R=Path(__file__).resolve().parents[1]
aoi=shape(json.loads((R/'processed/cuddalore_district.geojson').read_text())['features'][0]['geometry']); bounds=aoi.bounds; buf=box(bounds[0]-.03,bounds[1]-.03,bounds[2]+.03,bounds[3]+.03); cached_bounds=buf.bounds
project=Transformer.from_crs(4326,32644,always_xy=True).transform
out={k:[] for k in ['buildings','roads','waterways','power','water_assets','telecom','critical_facilities','landuse_coast']}
def categories(t):
 return [k for k,ok in {'buildings':t.get('building') not in (None,'no'),'roads':bool(t.get('highway')),'waterways':bool(t.get('waterway')) or t.get('natural')=='water','power':bool(t.get('power')),'water_assets':t.get('man_made') in ['water_works','wastewater_plant','water_tower','reservoir_covered','pumping_station'] or t.get('utility')=='water','telecom':bool(t.get('telecom')) or t.get('communication:mobile_phone')=='yes' or t.get('tower:type')=='communication','critical_facilities':t.get('amenity') in ['hospital','clinic','school','college','fire_station','police','shelter'] or bool(t.get('emergency')),'landuse_coast':bool(t.get('landuse')) or t.get('natural') in ['coastline','wetland','wood','scrub','beach']}.items() if ok]
class Extract(osmium.SimpleHandler):
 def __init__(self):super().__init__();self.nodes={};self.excluded=0
 def add(self,id,t,g,ks):
  if not g.is_valid or g.is_empty or not aoi.intersects(g):return
  pr=dict(t,source_id=id,project_id='RT-OSM-'+id.replace('/','-'),source='OSM 2026-09-13',operational_state=None)
  if 'buildings' in ks:
   if g.geom_type!='Polygon':ks.remove('buildings')
   else:pr['footprint_area_m2']=round(transform(project,g).area,2)
  for k in ks:out[k].append(dict(type='Feature',geometry=mapping(g),properties=pr))
 def node(self,n):
  if not n.location.valid():return
  x,y=n.location.lon,n.location.lat
  if cached_bounds[0]<=x<=cached_bounds[2] and cached_bounds[1]<=y<=cached_bounds[3]:
   self.nodes[n.id]=(x,y);t=dict(n.tags);ks=categories(t)
   if ks:self.add('node/'+str(n.id),t,Point(x,y),ks)
 def way(self,w):
  t=dict(w.tags);ks=categories(t)
  if not ks:return
  ids=[x.ref for x in w.nodes]
  if not any(i in self.nodes for i in ids):return
  if not all(i in self.nodes for i in ids):self.excluded+=1;return
  c=[self.nodes[i] for i in ids]
  if len(c)<2:return
  polygon=ids[0]==ids[-1] and len(c)>=4 and ('buildings' in ks or t.get('area')=='yes' or t.get('landuse') or t.get('natural') in ['water','wetland','wood','scrub','beach'])
  self.add('way/'+str(w.id),t,Polygon(c) if polygon else LineString(c),ks)
h=Extract();h.apply_file(str(R/'raw/existing_project/southern-zone-260913.osm.pbf'))
for k,fs in out.items():(R/'processed'/('osm_'+k+'.geojson')).write_text(json.dumps(dict(type='FeatureCollection',features=fs)))
meta=dict(bounds=bounds,area_km2=transform(project,aoi).area/1e6,counts={k:len(v) for k,v in out.items()},excluded_incomplete_ways=h.excluded,limitations='OSM incomplete volunteered mapping. Relations not assembled. Ways requiring nodes beyond district bbox plus .03 degrees excluded. Full intersecting geometries retained, not clipped. No operating states or service dependencies inferred.')
(R/'logs/osm_extraction.json').write_text(json.dumps(meta,indent=2));print(json.dumps(meta,indent=2))

