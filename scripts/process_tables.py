from pathlib import Path
import json,re,datetime
import numpy as np,pandas as pd
from shapely.geometry import shape,Point
R=Path(__file__).resolve().parents[1];out=R/'processed';aoi=shape(json.loads((out/'cuddalore_district.geojson').read_text())['features'][0]['geometry'])
# Keep every model timestamp, exact units and grid position; issue time is not supplied.
for source,target in [('weather/openmeteo_forecast','weather_model_hourly'),('air_quality/cams_forecast','air_quality_model_hourly')]:
 j=json.loads((R/'raw'/(source+'.json')).read_text());d=pd.DataFrame(j['hourly']);d['valid_time_utc']=pd.to_datetime(d.pop('time'),utc=True);d['latitude']=j['latitude'];d['longitude']=j['longitude'];d['forecast_issue_time_utc']=None;d['source_kind']='modelled';d.to_csv(out/(target+'.csv'),index=False)
 (R/'metadata'/(target+'.json')).write_text(json.dumps({k:v for k,v in j.items() if k!='hourly'},indent=2))
# Measured district rainfall, preserving all original category and accumulation fields.
d=pd.read_csv(R/'raw/rainfall/imd_district_daily.csv');d=d[d.District.str.strip().str.casefold().eq('cuddalore')].copy();d=d.drop_duplicates().sort_values('Date');d['source_kind']='observed district aggregate';d['daily_rainfall_mm']=pd.to_numeric(d['Daily Actual'],errors='coerce');d['accumulation_hours']=24;d['accumulation_end_clock']='not specified in downloaded table';d.to_csv(out/'imd_cuddalore_daily_rainfall.csv',index=False)
# NOAA mandatory fields: sentinel missing values become null; individual quality flags preserved.
allrows=[];rain=[]
def number(s,scale=1):
 try:return float(s)/scale if str(s).lstrip('+-').strip('9') else None
 except:return None
for p in (R/'raw/weather').glob('noaa_*_2025.csv'):
 df=pd.read_csv(p,dtype=str)
 for _,r in df.iterrows():
  row={k:r.get(k) for k in ['STATION','DATE','LATITUDE','LONGITUDE','ELEVATION','NAME','REPORT_TYPE','QUALITY_CONTROL']};row['inside_district']=aoi.covers(Point(float(r.LONGITUDE),float(r.LATITUDE)));row['time_utc']=r.DATE+'Z'
  for code,col,scale in [('TMP','temperature_c',10),('DEW','dew_point_c',10),('SLP','pressure_msl_hpa',10),('VIS','visibility_m',1)]:
   parts=str(r.get(code,'')).split(',');row[col]=number(parts[0],scale);row[col+'_quality']=parts[1] if len(parts)>1 else None
  w=str(r.WND).split(',');row.update(wind_direction_deg=number(w[0]),wind_direction_quality=w[1],wind_speed_ms=number(w[3],10),wind_speed_quality=w[4]);allrows.append(row)
  for code in ['AA1','AA2','AA3','AA4']:
   if code not in df.columns or pd.isna(r[code]):continue
   v=r[code].split(',')
   if len(v)==4:rain.append(dict(station_id=r.STATION,time_utc=r.DATE+'Z',latitude=r.LATITUDE,longitude=r.LONGITUDE,period_hours=number(v[0]),rainfall_mm=number(v[1],10),condition_code=v[2],quality_code=v[3],source_field=code,inside_district=row['inside_district']))
pd.DataFrame(allrows).drop_duplicates().to_csv(out/'noaa_weather_observations_2025.csv',index=False);pd.DataFrame(rain).drop_duplicates().to_csv(out/'noaa_rainfall_observations_2025.csv',index=False)
# Preserve agency wind conventions independently, do not substitute wind columns.
s=R/'raw/cyclone/ibtracs_NI_v04r01.csv';d=pd.read_csv(s,skiprows=[1],low_memory=False);d.columns=d.columns.str.strip()
for c in ['LAT','LON','USA_WIND','WMO_WIND','WMO_PRES','USA_PRES']:d[c]=pd.to_numeric(d[c],errors='coerce').replace(-999,np.nan)
lat=np.radians(d.LAT);lon=np.radians(d.LON);lat0=np.radians(11.748);lon0=np.radians(79.771);d['distance_to_cuddalore_km']=6371*2*np.arcsin(np.sqrt(np.sin((lat-lat0)/2)**2+np.cos(lat)*np.cos(lat0)*np.sin((lon-lon0)/2)**2));sids=d.loc[d.distance_to_cuddalore_km<=500,'SID'].unique();d=d[d.SID.isin(sids)];d.to_csv(out/'cyclones_tracks_within_500km.csv',index=False)
pd.DataFrame([dict(area='Cuddalore district',year=2011,population=2605914,male=1311697,female=1294217,urban=885189,rural=1720725,source='https://cuddalore.nic.in/demography/')]).to_csv(out/'census_population_2011.csv',index=False)
print('weather',len(allrows),'rain',len(rain),'cyclone fixes',len(d),'storms',len(sids))
