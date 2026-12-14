from collect import *
import re
s=(R/'logs/16pc7ezf5ex84.js').read_text();urls=re.findall(r'https[^" ]*FetchAll[^" ]*',s);print(urls)
for u in urls:
 rec=dict(url=u,retrieved_at=NOW,provider='NDMA SACHET')
 try:
  r=requests.post(u,headers={'Content-Type':'application/json'},timeout=45);r.raise_for_status();j=r.json();p=R/'raw/warnings/sachet_all_alerts.json';p.write_bytes(r.content);rec.update(file=str(p.relative_to(R)),status='collected',bytes=len(r.content));print(str(j)[:1300])
 except Exception as e:rec.update(status='access-blocked',error=str(e));print(e)
 (R/'logs/sachet_all_alerts.json').write_text(json.dumps(rec,indent=2))
fetch('weather/noaa_43329099999_2026.csv','https://www.ncei.noaa.gov/data/global-hourly/access/2026/43329099999.csv','observed','NOAA','US government public data')
import pymupdf,pandas as pd
rows=[]
for i,p in enumerate(pymupdf.open(R/'raw/air_quality/tnpcb_cuddalore_2025.pdf')):
 for table in p.find_tables().tables:
  for row in table.extract():
   for offset,station,name in [(0,'759','Eachankadu Village'),(4,'760','Project Office SIPCOT'),(8,'761','Imperial Road')]:
    if len(row)>offset+3 and re.fullmatch(r'\d{2}\.\d{2}\.\d{4}',str(row[offset+1]).strip()):
     rows.append(dict(station_id=station,station_name=name,date=pd.to_datetime(row[offset+1],format='%d.%m.%Y').date(),aqi=row[offset+2],category=row[offset+3],source_page=i+1,latitude=None,longitude=None,kind='observed AQI aggregate; not pollutant concentration'))
aq=pd.DataFrame(rows)
aq['quality_flag']=aq['date'].map(lambda x:'source_date_outside_2025_report' if x.year!=2025 else 'source_report_no_qc_flag')
aq.to_csv(R/'processed/tnpcb_cuddalore_aqi_2025.csv',index=False);print('AQI rows',len(rows))
