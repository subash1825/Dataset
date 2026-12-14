import requests,json,pathlib,concurrent.futures
root=pathlib.Path('dataset');
urls={'geoboundaries':'https://www.geoboundaries.org/api/current/gbOpen/IND/ADM2/','worldpop':'https://hub.worldpop.org/rest/data/pop/wpgp?iso3=IND','imd_collections':'https://wis2box.imd.gov.in/oapi/collections?f=json','nwdp_rain':'https://www.nwdp.nwic.gov.in/api/3/action/package_show?id=rainfall-daily-imd','imd_api':'https://api.imd.gov.in/public/api_reference.html'}
def get(k,u):
 try:
  r=requests.get(u,timeout=35);r.raise_for_status();(root/'raw'/f'{k}_discovery.json').write_bytes(r.content); print(k,r.status_code,r.text[:1200],flush=True)
 except Exception as e: print(k,str(e),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:list(ex.map(lambda kv:get(*kv),urls.items()))
