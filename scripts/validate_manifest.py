from pathlib import Path
import json,csv,hashlib,datetime
import pandas as pd,numpy as np,rasterio
from shapely.geometry import shape
R=Path(__file__).resolve().parents[1];aoi=shape(json.loads((R/'processed/cuddalore_district.geojson').read_text())['features'][0]['geometry']);now=datetime.datetime.now(datetime.timezone.utc).isoformat()
logs=[]
for p in (R/'logs').glob('*.json'):
 try:
  x=json.loads(p.read_text(encoding='utf-8'))
  if isinstance(x,dict) and x.get('file'):logs.append(x)
 except:pass
sources={str(Path(x['file'])).replace('\\','/'):x for x in logs}
refs=json.loads((R/'metadata/reference_sources.json').read_text())['sources']
for x in refs:sources['raw/existing_project/reference/'+Path(x['file']).name]=dict(url=x['url'],provider='See original source',license=x['license'],kind=x['purpose'],retrieved_at='2026-09-15 (original collection)',status='reused verified source')
legacy={
'copernicus_dsm_n11_e079.tif':('https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N11_00_E079_00_DEM/Copernicus_DSM_COG_10_N11_00_E079_00_DEM.tif','Copernicus','Copernicus DEM licence','modelled DSM'),
'southern-zone-260913.osm.pbf':('https://download.geofabrik.de/asia/india/southern-zone-260913.osm.pbf','OSM/Geofabrik','ODbL 1.0','mapped'),
'cuddalore_osm_overpass.json':('https://overpass.kumi.systems/api/interpreter','OSM','ODbL 1.0','mapped'),
'ibtracs.NI.list.v04r01.csv':('https://www.ncei.noaa.gov/data/international-best-track-archive-for-climate-stewardship-ibtracs/v04r01/access/csv/ibtracs.NI.list.v04r01.csv','NOAA NCEI','US government public data','best-track synthesis'),
'cwc_east_flowing_rivers_2026_2030.csv':('https://nwdp.nwic.gov.in/dataset/68600163-c5a0-4327-aa1a-fa7157b86cce/resource/dc45c606-eaed-4e9e-a4f0-84152ff13e10/download/rwl_tel_hr_cwc_27_2026_2030.csv','CWC/NWIC','Unspecified','observed; suspect encoding'),
'cuddalore_era5_hourly_2010_2025.csv':('https://archive-api.open-meteo.com/v1/archive?latitude=11.748&longitude=79.771&start_date=2010-01-01&end_date=2025-12-31&hourly=precipitation,rain,wind_speed_10m,wind_direction_10m&models=era5&timezone=Asia%2FKolkata&format=csv','Open-Meteo/ERA5','CC BY 4.0','reanalysis'),
'cuddalore_weather_forecast_2026-09-14.csv':('https://api.open-meteo.com/v1/forecast?latitude=11.748&longitude=79.771&hourly=precipitation,rain,wind_speed_10m,wind_direction_10m&timezone=Asia%2FKolkata&format=csv','Open-Meteo','CC BY 4.0','modelled forecast')}
for name,(u,provider,lic,kind) in legacy.items():sources['raw/existing_project/'+name]=dict(url=u,provider=provider,license=lic,kind=kind,retrieved_at='2026-09-14 (project source notes)')
manifest=[];validation=[];dictionary=[]
for p in sorted(R.rglob('*')):
 if not p.is_file() or p.suffix=='.part' or not p.relative_to(R).parts[0] in ['raw','processed']:continue
 rel=p.relative_to(R).as_posix();src=sources.get(rel,{})
 if '/cap/' in rel and p.suffix=='.xml':src=dict(url='https://sachet.ndma.gov.in/cap_public_website/FetchXMLFile?identifier='+p.stem,provider='NDMA SACHET',kind='warning',license='Unverified',retrieved_at=now)
 if rel.startswith('processed/'):
  if p.name.startswith(('osm_','building')):src=dict(url=legacy['southern-zone-260913.osm.pbf'][0],provider='OSM/Geofabrik; FABDEM if enriched',license='ODbL; FABDEM CC BY-NC-SA 4.0 when enriched',kind='mapped/derived')
  elif 'worldpop' in p.name:src=dict(url='https://data.worldpop.org/GIS/Population/Global_2015_2030/R2025A/2025/IND/v1/',provider='WorldPop',license='CC BY 4.0',kind='modelled population count')
  elif 'worldcover' in p.name:src=dict(url='https://esa-worldcover.org/en/data-access',provider='ESA WorldCover',license='CC BY 4.0',kind='classified satellite landcover')
  elif 'noaa' in p.name:src=dict(url='https://www.ncei.noaa.gov/data/global-hourly/access/2025/',provider='NOAA',license='US government public data',kind='observed')
  elif 'weather_model' in p.name:src=sources.get('raw/weather/openmeteo_forecast.json',{})
  elif 'air_quality_model' in p.name:src=sources.get('raw/air_quality/cams_forecast.json',{})
  elif 'tnpcb' in p.name:src=sources.get('raw/air_quality/tnpcb_cuddalore_2025.pdf',{})
  elif 'imd_' in p.name:src=sources.get('raw/rainfall/imd_district_daily.csv',{})
  elif 'cyclone' in p.name:src=sources.get('raw/cyclone/ibtracs_NI_v04r01.csv',{})
  elif 'cwc_' in p.name:src=sources.get('raw/existing_project/cwc_east_flowing_rivers_2026_2030.csv',{})
  elif 'housing' in p.name:src=sources.get('raw/valuation/nhb_dec2025.pdf',{})
  elif 'census' in p.name:src=sources.get('raw/population/district_demography.html',{})
  elif 'cuddalore_district' in p.name:src=sources.get('raw/boundary/india_adm2.geojson',{})
  elif 'active_warning' in p.name:src=sources.get('raw/warnings/sachet_all_alerts.json',{})
  elif 'copernicus' in p.name:src=sources.get('raw/existing_project/copernicus_dsm_n11_e079.tif',{})
  elif 'fabdem' in p.name:src=sources.get('raw/existing_project/reference/N11E079_FABDEM_V1-2.tif',{})
  elif 'existing_project' in rel:src=sources.get('raw/existing_project/'+p.name,dict(url='See metadata/reference_sources.json and original project cleaning scripts',provider='existing project',kind='derived legacy; refer to data_quality.json',license='See parent sources'))
 rec=dict(file=rel,bytes=p.stat().st_size,source_url=src.get('url','Discovery/supporting file; see scripts and source metadata'),provider=src.get('provider','Recorded in source file'),licence=src.get('license','Not verified'),retrieval_time=src.get('retrieved_at',now),source_version='See filename/source sidecar',geographic_coverage='Source extent; processed district or explicitly identified nearby stations',temporal_coverage='',native_resolution=src.get('resolution',''),units='Source columns / data dictionary',crs='',row_feature_count='',sha256='',transformations=src.get('transformations','Original file' if rel.startswith('raw/') else 'See scripts; source flags preserved'),data_kind=src.get('kind','metadata/reference'),validation='not applicable')
 with p.open('rb') as f:rec['sha256']=hashlib.file_digest(f,'sha256').hexdigest()
 v=dict(file=rel,readable=True)
 try:
  if p.suffix=='.geojson':
   j=json.loads(p.read_text());fs=j['features'];gs=[shape(f['geometry']) for f in fs];v.update(feature_count=len(fs),invalid_geometries=sum(not g.is_valid for g in gs),empty_geometries=sum(g.is_empty for g in gs),district_intersections=sum(g.intersects(aoi) for g in gs));rec.update(crs='EPSG:4326',row_feature_count=len(fs));
  elif p.suffix=='.tif':
   with rasterio.open(p) as s:
    a=s.read(1,masked=True,out_shape=(min(s.height,512),min(s.width,512)));v.update(shape=list(a.shape),sample_valid_cells=int(a.count()),minimum=float(a.min()),maximum=float(a.max()));rec.update(crs=str(s.crs),native_resolution=str(s.res),row_feature_count=s.height*s.width,geographic_coverage=str(tuple(s.bounds)))
  elif p.suffix=='.csv':
   try:d=pd.read_csv(p,low_memory=False,skiprows=[1] if 'ibtracs' in p.name.lower() else None)
   except pd.errors.ParserError:
    lines=p.read_text().splitlines();skip=next(i for i,x in enumerate(lines) if x.startswith('time,'));d=pd.read_csv(p,skiprows=skip)
   v.update(rows=len(d),duplicate_rows=int(d.duplicated().sum()),missing_cells=int(d.isna().sum().sum()));rec['row_feature_count']=len(d)
   for timecol in ['valid_time_utc','time_utc','time','DATE','Date','ISO_TIME','date']:
    if timecol in d:
     t=pd.to_datetime(d[timecol],errors='coerce',utc=True);rec['temporal_coverage']=str(t.min())+' to '+str(t.max());v['unparseable_timestamps']=int(t.isna().sum());break
   if rel.startswith('processed/'):
    for c in d.columns:dictionary.append(dict(file=rel,field=c,dtype=str(d[c].dtype),non_null=int(d[c].notna().sum()),missing=int(d[c].isna().sum()),units=('mm' if c.endswith('_mm') else 'm' if c.endswith('_m') else 'degrees' if c.lower() in ['latitude','longitude','lat','lon'] or c.endswith('_deg') else 'Celsius' if c.endswith('_c') else 'hPa' if c.endswith('_hpa') else 'm/s' if c.endswith('_ms') else 'source-defined; see raw/header/metadata'),description='Original source field or explicit derived field; QC codes retain original meanings'))
  elif p.suffix=='.json':json.loads(p.read_text(encoding='utf-8'))
  elif p.suffix=='.pdf':
   import pymupdf
   with pymupdf.open(p) as pdf:v['pages']=len(pdf)
  elif p.suffix=='.xml':
   import xml.etree.ElementTree as ET
   ET.parse(p)
  rec['validation']='readable; see logs/validation.json'
 except Exception as e:v.update(readable=False,error=str(e));rec['validation']='failed: '+str(e)
 manifest.append(rec);validation.append(v)
pd.DataFrame(manifest).to_csv(R/'metadata/source_manifest.csv',index=False);pd.DataFrame(dictionary).to_csv(R/'metadata/data_dictionary.csv',index=False);(R/'logs/validation.json').write_text(json.dumps(dict(checked_at=now,files=validation),indent=2));print('files',len(manifest),'bytes',sum(x['bytes'] for x in manifest),'read failures',[(x['file'],x.get('error')) for x in validation if not x['readable']])
