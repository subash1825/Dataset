from collect import *
import pandas as pd
jobs=[('population/district_demography.html','https://cuddalore.nic.in/demography/','census','Cuddalore district administration','Government website terms'),('population/worldpop_2025_listing.html','https://data.worldpop.org/GIS/Population/Global_2015_2030/R2025A/2025/IND/v1/100m/','catalog','WorldPop','CC BY 4.0'),('warnings/sachet_rss.xml','https://sachet.ndma.gov.in/cap_public_website/FetchAllAlertRSS','warnings','NDMA','Unverified'),('air_quality/cpcb_portal.html','https://airquality.cpcb.gov.in/ccr/','portal only','CPCB','Unverified'),('valuation/tnreginet.html','https://tnreginet.gov.in/portal/','portal only','Tamil Nadu registration','Unverified')]
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:list(ex.map(lambda a:fetch(*a),jobs))
d=pd.read_csv(R/'raw/weather/isd_station_history.csv',dtype={'USAF':str,'WBAN':str});local=d[d['STATION NAME'].str.contains('CUDDALORE|PONDICHERRY|PUDUCHERRY',case=False,na=False)];local.to_csv(R/'processed/weather_stations.csv',index=False);print(local.to_string(index=False))
for _,s in local.iterrows():
 fetch('weather/noaa_'+s.USAF+s.WBAN+'_2025.csv','https://www.ncei.noaa.gov/data/global-hourly/access/2025/'+s.USAF+s.WBAN+'.csv','observed','NOAA ISD','US government public data')
