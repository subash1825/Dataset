from pathlib import Path
import pandas as pd
R=Path(__file__).resolve().parents[1]
p=R/'raw/existing_project/cuddalore_era5_hourly_2010_2025.csv'
lines=p.read_text().splitlines();skip=next(i for i,x in enumerate(lines) if x.startswith('time,'))
d=pd.read_csv(p,skiprows=skip)
d['time_utc']=pd.to_datetime(d.iloc[:,0]).dt.tz_localize('Asia/Kolkata').dt.tz_convert('UTC')
d['latitude']=11.748;d['longitude']=79.771;d['source_kind']='ERA5 reanalysis'
d.drop_duplicates().to_csv(R/'processed/era5_hourly_2010_2025.csv',index=False)
p=R/'metadata/requirements.csv';d=pd.read_csv(p);m=d.id.eq('H2')
d.loc[m,'collection_status']='unavailable'
d.loc[m,'collected_evidence']='GloFAS response preserved but all 38 discharge values are null; not collected discharge data'
d.loc[m,'remaining_gap']='No official local five-day flood-risk severity product, issue time or verified river-grid association'
d.to_csv(p,index=False)
p=R/'metadata/dataset_gaps.csv';d=pd.read_csv(p);m=d.requirement_id.eq('H2')
d.loc[m,'status']='unavailable';d.loc[m,'evidence']='GloFAS response has no non-null discharge measurements or predictions'
d.loc[m,'gap']='No official flood-risk forecast; river association and model issue time unknown'
d.to_csv(p,index=False)
