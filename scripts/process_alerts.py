from collect import *
import xml.etree.ElementTree as ET
from shapely.geometry import shape,Polygon,mapping
import pandas as pd
aoi=shape(json.loads((R/'processed/cuddalore_district.geojson').read_text())['features'][0]['geometry']);alerts=json.loads((R/'raw/warnings/sachet_all_alerts.json').read_text(encoding='utf-8'));fs=[];records=[]
def one(a):
 id=str(a['identifier']);u='https://sachet.ndma.gov.in/cap_public_website/FetchXMLFile?identifier='+id;p=R/'raw/warnings/cap'/f'{id}.xml';p.parent.mkdir(exist_ok=True)
 try:
  if not p.exists():
   r=requests.get(u,timeout=25);r.raise_for_status();ET.fromstring(r.content);p.write_bytes(r.content)
   (p.with_suffix('.headers.json')).write_text(json.dumps({'etag':r.headers.get('ETag'),'retrieved_at':NOW,'url':u}))
  tree=ET.fromstring(p.read_bytes());polys=tree.findall('.//{*}polygon');hits=[]
  for param in tree.findall('.//{*}parameter'):
   if param.findtext('{*}valueName')=='Polygon URL':
    polygon_url=param.findtext('{*}value');pp=p.with_name(id+'_polygon.xml')
    if not pp.exists():
     rr=requests.get(polygon_url,timeout=25);rr.raise_for_status();ET.fromstring(rr.content);pp.write_bytes(rr.content)
     pp.with_suffix('.headers.json').write_text(json.dumps({'etag':rr.headers.get('ETag'),'retrieved_at':NOW,'url':polygon_url}))
    polys+=ET.fromstring(pp.read_bytes()).findall('.//{*}polygon')
  a=dict(a,cap_severity=tree.findtext('.//{*}severity'),cap_sent=tree.findtext('.//{*}sent'),cap_effective=tree.findtext('.//{*}effective'),cap_expires=tree.findtext('.//{*}expires'))
  for el in polys:
   g=Polygon([(float(z.split(',')[1]),float(z.split(',')[0])) for z in el.text.split()])
   if g.is_valid and aoi.intersects(g):hits.append(dict(type='Feature',geometry=mapping(g),properties=a))
  return dict(identifier=id,polygon_count=len(polys),district_intersections=len(hits),status='parsed'),hits
 except Exception as e:return dict(identifier=id,status='failed',error=str(e)),[]
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
 for rec,hits in ex.map(one,alerts):records.append(rec);fs.extend(hits)
(R/'processed/active_warning_areas.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=fs)))
pd.DataFrame(records).to_csv(R/'logs/cap_validation.csv',index=False)
(R/'metadata/warnings_snapshot.json').write_text(json.dumps(dict(retrieved_at=NOW,national_alerts=len(alerts),parsed=sum(r['status']=='parsed' for r in records),intersecting_polygons=len(fs),note='No matching polygons in this snapshot is not proof of no hazard. CAP without polygon or failed retrieval cannot be spatially excluded. Preserve original severity; no UK mapping.'),indent=2));print('CAP',len(records),'local',len(fs),'failed',sum(r['status']=='failed' for r in records))
