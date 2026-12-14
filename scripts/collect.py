from pathlib import Path
import requests,json,hashlib,shutil,concurrent.futures,datetime
R=Path(__file__).resolve().parents[1]; P=R.parent
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
def fetch(name,url,kind='observed',provider='',license='Not verified'):
 p=R/'raw'/name;p.parent.mkdir(parents=True,exist_ok=True)
 rec=dict(file=str(p.relative_to(R)),url=url,kind=kind,provider=provider,license=license,retrieved_at=NOW)
 try:
  previous=R/'logs'/(name.replace('/','_')+'.json')
  if p.exists() and previous.exists():
   rec.update(json.loads(previous.read_text()))
  if not p.exists():
   r=requests.get(url,timeout=(15,55));r.raise_for_status()
   if name.endswith('.json'): r.json()
   if name.endswith('.csv') and b'<html' in r.content[:500].lower():raise ValueError('HTML instead of CSV')
   if name.endswith('.pdf') and not r.content.startswith(b'%PDF'):raise ValueError('Not PDF')
   p.write_bytes(r.content)
  rec.update(status='collected',bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
 except Exception as e:rec.update(status='access-blocked',error=str(e))
 (R/'logs'/(name.replace('/','_')+'.json')).write_text(json.dumps(rec,indent=2));print(name,rec['status'],rec.get('bytes',rec.get('error')),flush=True)
 return rec
if __name__=='__main__':
 jobs=[]
 gb=json.loads((R/'raw/geoboundaries_discovery.json').read_text());jobs.append(('boundary/india_adm2.geojson',gb['gjDownloadURL'],'mapped','geoBoundaries','ODbL 1.0'))
 rain=json.loads((R/'raw/nwdp_rain_discovery.json').read_text())['result']['resources'][0];jobs.append(('rainfall/imd_district_daily.csv',rain['url'],'observed district aggregate','IMD/NWIC','Unspecified by portal'))
 for endpoint in ['current_wx?id=43329','cityforecast?id=43329','districtwarning','districtrainfall']:
  jobs.append(('imd/'+endpoint.split('?')[0]+'.json','https://api.imd.gov.in/api/v1/'+endpoint,'observed or forecast as source','IMD','Unverified'))
 hourly='temperature_2m,relative_humidity_2m,dew_point_2m,pressure_msl,surface_pressure,visibility,wind_speed_10m,wind_gusts_10m,wind_direction_10m,precipitation_probability,uv_index,precipitation,rain'
 jobs.append(('weather/openmeteo_forecast.json','https://api.open-meteo.com/v1/forecast?latitude=11.748&longitude=79.771&hourly='+hourly+'&past_days=1&forecast_days=6&timezone=UTC','modelled forecast including past model output','Open-Meteo','CC BY 4.0'))
 jobs.append(('air_quality/cams_forecast.json','https://air-quality-api.open-meteo.com/v1/air-quality?latitude=11.748&longitude=79.771&hourly=pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,sulphur_dioxide,ozone&past_days=1&forecast_days=5&timezone=UTC','modelled CAMS; not station measurements','CAMS/Open-Meteo','CC BY 4.0; CAMS attribution'))
 jobs.append(('weather/isd_station_history.csv','https://www.ncei.noaa.gov/pub/data/noaa/isd-history.csv','station metadata','NOAA NCEI','US government public data'))
 jobs.append(('cyclone/ibtracs_NI_v04r01.csv','https://www.ncei.noaa.gov/data/international-best-track-archive-for-climate-stewardship-ibtracs/v04r01/access/csv/ibtracs.NI.list.v04r01.csv','best-track synthesis','NOAA NCEI','US government public data'))
 jobs.append(('rainfall/imd_ne_monsoon_2024.pdf','https://mausam.imd.gov.in/chennai/mcdata/ne_monsoon_2024.pdf','official seasonal report','IMD','Reuse terms unverified'))
 jobs.append(('population/census_2011_handbook.pdf','https://censusindia.gov.in/nada/index.php/catalog/43763/download/47469/DH_33_2011_CUDDALORE_PART_B_DCHB.pdf','census','Census India','Government publication; terms unverified'))
 with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:list(ex.map(lambda a:fetch(*a),jobs))
 # Preserve existing source downloads and processed evidence without changing the originals.
 for src in (P/'data/raw').rglob('*'):
  if not src.is_file() or src.suffix in ['.bin','.txt']:continue
  dst=R/'raw/existing_project'/src.relative_to(P/'data/raw');dst.parent.mkdir(parents=True,exist_ok=True)
  if not dst.exists():shutil.copy2(src,dst)
 for src in (P/'data/processed').glob('*'):
  if src.is_file() and src.suffix in ['.csv','.geojson','.json']:
   dst=R/'processed/existing_project'/src.name;dst.parent.mkdir(parents=True,exist_ok=True)
   if not dst.exists():shutil.copy2(src,dst)
 for name in ['weather_download_sources.txt','reference_sources.json']:
  shutil.copy2(P/'data'/name,R/'metadata'/name)
