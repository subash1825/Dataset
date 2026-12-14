from collect import *
fetch('hydrology/glofas_discharge_model.json','https://flood-api.open-meteo.com/v1/flood?latitude=11.748&longitude=79.771&daily=river_discharge&past_days=31&forecast_days=7','modelled river discharge; not gauge observations or official warning','GloFAS/Open-Meteo','CC BY 4.0; Copernicus attribution')
import pandas as pd
p=R/'raw/hydrology/glofas_discharge_model.json'
if p.exists():
 j=json.loads(p.read_text());d=pd.DataFrame(j['daily']);d['grid_latitude']=j['latitude'];d['grid_longitude']=j['longitude'];d['river_name']=None;d['issue_time']=None;d.to_csv(R/'processed/glofas_discharge_model.csv',index=False);(R/'metadata/glofas.json').write_text(json.dumps({k:v for k,v in j.items() if k!='daily'},indent=2));print(len(d))
