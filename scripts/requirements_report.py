from pathlib import Path
import pandas as pd,json
R=Path(__file__).resolve().parents[1]
status={
'A1':('partially collected','OSM building polygons and IDs; sampled FABDEM ground elevation; tagged height only','Complete building inventory and surveyed elevations/heights unavailable'),
'A2':('partially collected','OSM source tags preserved; buildings kept distinct from properties','No complete property register, habitable rooms, total floor area, energy certificates or property-address crosswalk'),
'A3':('unavailable','TNREGINET portal examined; no bulk observed transaction download obtained','Actual sale price/date/transaction ID and property linkage absent; asking or guideline values not substituted'),
'A4':('proxy-only','NHB December 2025 Chennai and 50-city annual index changes','No Cuddalore index, complete base-valued index series, or defensible local sale price per square metre'),
'B1':('partially collected','NOAA Cuddalore and Puducherry observations 2025; fields and QC decoded','No preceding-24-hour local observation feed: IMD API 401; NOAA 2026 404. Gust, UV and precipitation probability absent'),
'B2':('partially collected','Open-Meteo hourly forecast snapshot; all requested weather variables','Source issue/model initialization time unavailable. Retrieval time not mislabelled as issue time; past model values not observations'),
'C':('partially collected','TNPCB station AQI report extracted; CAMS six-pollutant model snapshot separate','No hourly measured concentrations for seven pollutants; NO missing in CAMS; TNPCB report has no station coordinates'),
'D1':('partially collected','CWC local hourly water levels preserved with existing suspect-jump flags','Datum, discharge, source QC and verified encoding unavailable; no 15-minute interpolation'),
'D2':('partially collected','IMD observed daily district aggregate plus NOAA station precipitation accumulations','No 15-minute rain gauges; district average is not a station. NOAA accumulation periods vary; do not sum overlapping periods'),
'E':('partially collected','54 national CAP XML alerts fetched and parsed; district polygon intersection subset empty at retrieval','No historical local warning archive collected. Empty current snapshot cannot establish no flood risk or observed inundation'),
'F1':('collected','WorldPop 2025 native population raster clipped to district','Modelled population; native resolution recorded; raster edge-cell inclusion approximates polygon allocation'),
'F2':('collected','District government Census 2011 population totals','Different year and possible administrative boundary differences prevent direct accuracy comparison with 2025 grid'),
'G1':('partially collected','OSM power/water/telecom and critical facilities plus district plans','Completeness and live operating states unknown'),
'G2':('unavailable','Mapped power lines kept as mapped geometries','No verified physical endpoint topology, operational state or functional dependency table; proximity is not connectivity'),
'G3':('partially collected','JRC Asia depth-damage reference and district disaster/stormwater reports','No calibrated asset failure thresholds or georeferenced local depth/return-period/climate scenario raster obtained; damage curves are not failure models'),
'H1':('partially collected','CWC local historical telemetry snapshot','Optional in paper; suspect quality; verified long historical discharge series absent'),
'H2':('access-blocked','IMD API requires authorization; CWC warnings available through CAP','No verified local five-day flood-risk forecast dataset obtained; weather forecast not substituted'),
'S1':('partially collected','Copernicus DSM and FABDEM terrain','DSM includes buildings/vegetation; FABDEM partial western district coverage; surveyed drain/channel/bathymetry absent'),
'S2':('collected','Existing ERA5 hourly 2010-2025 preserved with source URL and cleaning evidence','Point reanalysis is not measured district rainfall or flood labels'),
'S3':('collected','NOAA IBTrACS NI v04r01 fresh download; full tracks for storms within 500km','Mixed agency conventions retained; USA wind is 1-minute sustained; historical storm center data not local site wind'),
'S4':('partially collected','OSM roads waterways landuse/coast and ESA WorldCover 2021 10m','OSM incomplete; relations excluded; mapped waterway not surveyed drainage capacity; land cover not calibrated runoff parameter'),
'S5':('unavailable','NRSC Bhuvan portal investigated; official disaster reports preserved','No verified local georeferenced observed inundation/depth labels, tides or surge series obtained; cannot validate flood depths')}
d=pd.read_csv(R/'metadata/requirements.csv');g=[]
for i,row in d.iterrows():
 s,e,gap=status[row.id];d.loc[i,'collection_status']=s;d.loc[i,'collected_evidence']=e;d.loc[i,'remaining_gap']=gap;g.append(dict(requirement_id=row.id,category=row.requirement,status=s,evidence=e,gap=gap))
d.to_csv(R/'metadata/requirements.csv',index=False);pd.DataFrame(g).to_csv(R/'metadata/dataset_gaps.csv',index=False)
