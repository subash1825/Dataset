from pathlib import Path
import json,pandas as pd,numpy as np
from shapely.geometry import shape
R=Path(__file__).resolve().parents[1];report={}
for p in (R/'processed').glob('*.geojson'):
 fs=json.loads(p.read_text())['features'];bad=0
 for f in fs:
  b=shape(f['geometry']).bounds
  bad+=bool(b and (b[0]<-180 or b[2]>180 or b[1]<-90 or b[3]>90))
 report[p.name]={'features':len(fs),'out_of_world_coordinate_bounds':bad}
d=pd.read_csv(R/'processed/noaa_weather_observations_2025.csv');report['NOAA']={'rows':len(d),'station_time_report_duplicates':int(d.duplicated(['STATION','time_utc','REPORT_TYPE']).sum()),'temperature_outside_minus60_60':int(((d.temperature_c<-60)|(d.temperature_c>60)).sum()),'negative_wind':int((d.wind_speed_ms<0).sum()),'time_parse_failures':int(pd.to_datetime(d.time_utc,utc=True,errors='coerce').isna().sum())}
d=pd.read_csv(R/'processed/noaa_rainfall_observations_2025.csv');report['NOAA_rain']={'records':len(d),'non_null_depth':int(d.rainfall_mm.notna().sum()),'negative_depth':int((d.rainfall_mm<0).sum()),'overlapping_accumulations':'preserved; not summed or interpolated'}
d=pd.read_csv(R/'processed/air_quality_model_hourly.csv');report['CAMS']={'time_rows':len(d),'non_null_PM25':int(d.pm2_5.notna().sum()),'all_pollutant_null_rows':int(d[['pm10','pm2_5','carbon_monoxide','nitrogen_dioxide','sulphur_dioxide','ozone']].isna().all(axis=1).sum())}
d=pd.read_csv(R/'processed/building_attributes.csv');report['building_fields']={'rows':len(d),'ground_elevation_present':int(d.ground_elevation_m.notna().sum()),'tagged_height_present':int(d.height.notna().sum()),'pin_present':int(d['addr:postcode'].notna().sum()),'property_ids_present':int(d.property_id.notna().sum())}
d=pd.read_csv(R/'processed/tnpcb_cuddalore_aqi_2025.csv');report['TNPCB']={'rows':len(d),'source_date_outside_2025_report':int(d.quality_flag.eq('source_date_outside_2025_report').sum())}
(R/'logs/semantic_validation.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items() if not k.endswith('.geojson')},indent=2))
# Add exact units returned by model providers to the field dictionary.
d=pd.read_csv(R/'metadata/data_dictionary.csv')
for stem in ['weather_model_hourly','air_quality_model_hourly']:
 j=json.loads((R/'metadata'/(stem+'.json')).read_text())
 for field,unit in j['hourly_units'].items():d.loc[d.file.eq('processed/'+stem+'.csv') & d.field.eq(field),'units']=unit
p=R/'metadata/source_manifest.csv';m=pd.read_csv(p)
for token,kind in [('glofas','unavailable: response has all-null discharge'),('national_alert_polygons','CAP warning geometry; national context outside district')]:m.loc[m.file.str.contains(token),'data_kind']=kind
m.loc[m.file.str.contains('glofas'),'source_url']='https://flood-api.open-meteo.com/v1/flood?latitude=11.748&longitude=79.771&daily=river_discharge&past_days=31&forecast_days=7'
m.loc[m.file.str.contains('national_alert_polygons'),'source_url']='https://sachet.ndma.gov.in/cap_public_website/FetchAllAlertDetails'
for i,row in m[m.file.str.contains('/cap/')].iterrows():
 path=R/row.file
 if path.suffix=='.xml':
  h=path.with_suffix('.headers.json')
  if h.exists():m.loc[i,'source_url']=json.loads(h.read_text())['url']
m.to_csv(p,index=False);d.to_csv(R/'metadata/data_dictionary.csv',index=False)
