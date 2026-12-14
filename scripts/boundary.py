import json,pathlib,requests
p=pathlib.Path('dataset'); f=p/'raw/boundary/india_adm2.geojson'
if f.exists():
 d=json.loads(f.read_text()); fs=[x for x in d['features'] if 'cuddalore' in str(x['properties']).lower()]; print([(x['properties']) for x in fs]);(p/'processed/cuddalore_district.geojson').write_text(json.dumps({'type':'FeatureCollection','features':fs}))
