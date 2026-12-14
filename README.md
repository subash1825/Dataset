# ResilioTwin dataset collection

Collection date: 2026-09-20T12:02:33.375754+00:00.

This folder contains actual downloaded data, preserved existing project sources, cleaned tables, district vector layers, raster subsets and collection evidence. It is a research dataset bundle, not an operational warning system. The application files and original data/ folder were preserved.

## Study area and paper interpretation

Cuddalore district (geoBoundaries ADM2, represented year 2021) is the collection envelope. The existing application uses the coastal box 79.6–79.9 E, 11.6–11.9 N; that box is not an administrative city boundary. EPSG:4326 is used for vector exchange, and EPSG:32644 for area and distance calculations. Boundary and source metadata are in metadata/study_area.json. Nearby monitoring stations retain their actual locations.

The base paper is Hofmeister et al., Sustainable Cities and Society 101 (2024), 105113. Tables 1–2, Sections 3.1–3.2, Section 4.3 and page 14 limitations were read. Its three main outputs are people at risk, buildings at risk, and exposed building-stock value within a warning polygon. It does not predict damage or floods. The Hydrology and Flood Forecast APIs were discussed but not instantiated (page 8). The infrastructure extension is separately identified. Every requirement is mapped in metadata/requirements.csv.

## Main usable files

| File | Records / dimensions | Bytes | Coverage |
|---|---:|---:|---|
| [active_warning_areas.geojson](processed/active_warning_areas.geojson) | 0 | 45 | Cuddalore district unless noted |
| [air_quality_model_hourly.csv](processed/air_quality_model_hourly.csv) | 144 | 12,380 | 2026-09-19 00:00:00+00:00 to 2026-09-24 23:00:00+00:00 |
| [building_attributes.csv](processed/building_attributes.csv) | 7194 | 1,683,856 | Cuddalore district unless noted |
| [buildings_enriched.geojson](processed/buildings_enriched.geojson) | 7194 | 5,494,573 | Cuddalore district unless noted |
| [census_population_2011.csv](processed/census_population_2011.csv) | 1 | 154 | Cuddalore district unless noted |
| [copernicus_dsm_30m_district.tif](processed/copernicus_dsm_30m_district.tif) | 3375 x 2715 | 13,656,219 | Cuddalore district unless noted |
| [copernicus_dsm_30m_district_partial.tif](processed/copernicus_dsm_30m_district_partial.tif) | 2930 x 2715 | 13,031,895 | Cuddalore district unless noted |
| [cuddalore_district.geojson](processed/cuddalore_district.geojson) | 1 | 52,566 | Cuddalore district unless noted |
| [cwc_cuddalore_river_levels_flagged.csv](processed/cwc_cuddalore_river_levels_flagged.csv) | 1682 | 222,824 | 2026-01-01 01:00:00 to 2026-09-02 05:00:00 |
| [cyclones_tracks_within_500km.csv](processed/cyclones_tracks_within_500km.csv) | 12561 | 5,823,425 | 1842-10-25 03:00:00 to 2025-12-02 18:00:00 |
| [era5_hourly_2010_2025.csv](processed/era5_hourly_2010_2025.csv) | 140256 | 12,684,666 | 2009-12-31 18:30:00+00:00 to 2025-12-31 17:30:00+00:00 |
| [fabdem_30m_district_partial.tif](processed/fabdem_30m_district_partial.tif) | 2930 x 2715 | 6,399,696 | Cuddalore district unless noted |
| [housing_index_proxy_changes.csv](processed/housing_index_proxy_changes.csv) | 2 | 371 | Cuddalore district unless noted |
| [imd_cuddalore_daily_rainfall.csv](processed/imd_cuddalore_daily_rainfall.csv) | 32 | 8,016 | 2026-08-19 to 2026-09-19 |
| [national_alert_polygons_context.geojson](processed/national_alert_polygons_context.geojson) | 166 | 5,314,703 | Cuddalore district unless noted |
| [noaa_rainfall_observations_2025.csv](processed/noaa_rainfall_observations_2025.csv) | 483 | 37,941 | 2025-01-10T12:00:00Z to 2025-08-23T03:00:00Z |
| [noaa_weather_observations_2025.csv](processed/noaa_weather_observations_2025.csv) | 3501 | 566,359 | 2025-01-01T00:00:00Z to 2025-08-24T21:00:00Z |
| [osm_buildings.geojson](processed/osm_buildings.geojson) | 7194 | 2,996,741 | Cuddalore district unless noted |
| [osm_critical_facilities.geojson](processed/osm_critical_facilities.geojson) | 322 | 159,018 | Cuddalore district unless noted |
| [osm_landuse_coast.geojson](processed/osm_landuse_coast.geojson) | 500 | 437,755 | Cuddalore district unless noted |
| [osm_power.geojson](processed/osm_power.geojson) | 5020 | 1,407,823 | Cuddalore district unless noted |
| [osm_roads.geojson](processed/osm_roads.geojson) | 45216 | 21,698,755 | Cuddalore district unless noted |
| [osm_telecom.geojson](processed/osm_telecom.geojson) | 3 | 1,036 | Cuddalore district unless noted |
| [osm_water_assets.geojson](processed/osm_water_assets.geojson) | 21 | 11,927 | Cuddalore district unless noted |
| [osm_waterways.geojson](processed/osm_waterways.geojson) | 1173 | 1,090,867 | Cuddalore district unless noted |
| [tnpcb_cuddalore_aqi_2025.csv](processed/tnpcb_cuddalore_aqi_2025.csv) | 295 | 37,646 | 2023-06-05 to 2025-12-31 |
| [weather_model_hourly.csv](processed/weather_model_hourly.csv) | 168 | 20,638 | 2026-09-19 00:00:00+00:00 to 2026-09-25 23:00:00+00:00 |
| [weather_stations.csv](processed/weather_stations.csv) | 3 | 367 | Cuddalore district unless noted |
| [worldcover_2021_district.tif](processed/worldcover_2021_district.tif) | 11246 x 9047 | 3,694,074 | Cuddalore district unless noted |
| [worldpop_2025_1km_district.tif](processed/worldpop_2025_1km_district.tif) | 113 x 91 | 19,035 | Cuddalore district unless noted |

The exhaustive file inventory, SHA-256 checksums, source URLs, licences, provenance, resolution and transformations are in metadata/source_manifest.csv. Original national/regional files have wider coverage than processed district outputs. The 100 m national TIFF download timed out after 734,003,200 of 778,106,191 bytes. Three resume requests were ignored by the server. The unreadable partial was removed after logging its size/hash. The collected population substitute is the native 1 km 2025 grid; no 100 m population product is claimed. WorldPop raster totals use native cells with centre-in-polygon inclusion; no resampling to artificial 10 m population detail. The 1 km product is UN-adjusted; do not compare it directly to an unadjusted 100 m product as an accuracy test.

## Data distinctions and limitations

- IMD rainfall: 32 daily district aggregates, 2026-08-19 through 2026-09-19. These are not point rain gauges; the downloaded table does not specify the accumulation end clock. NOAA rainfall preserves varying accumulation periods and trace/quality codes. Do not sum overlapping periods.
- Weather: NOAA observations cover 2025-01-01 through 2025-08-24. Cuddalore has 1,831 reports and Puducherry has 1,670; Puducherry is not relocated into Cuddalore. No current 24-hour observed window was available from the attempted feeds. Open-Meteo historical forecast-hour values remain modelled. Forecast initialization time is missing and is not replaced with download time.
- Air quality: TNPCB contains 295 AQI samples at three named stations; one source date reads 2023-06-05 inside the 2025 report and is flagged, not corrected; AQI is an index, not concentrations of individual pollutants. Coordinates are absent from this report. CAMS provides six modelled pollutant concentrations separately; nitrogen monoxide and hourly station measurements remain missing.
- River data: CWC hourly readings are preserved with 533 suspect jumps flagged by the existing cleaning pipeline. Datum and encoding remain unverified. These data cannot validate flood depth or train a trustworthy gauge model without resolving quality problems. GloFAS returned 38 dates but all discharge values are null; this response is retained as gap evidence, not a collected discharge dataset.
- Warnings: 54 national CAP alerts and their linked polygon files were successfully retrieved and parsed, yielding 166 distinct valid polygons. No polygons intersected the district in this snapshot. The empty local GeoJSON is a successful empty result, not a failure and not an observed inundation map. Source severity categories are retained. Warning history is not available from this snapshot.
- Buildings: OSM polygons and source IDs are incomplete volunteered mapping. Project IDs use RT-OSM prefixes, not UPRNs. Buildings are not individual properties; no fabricated property IDs or sale matches are made. Footprint area is not total floor area. Tagged heights are not inferred from number of floors. Relations and geometries whose required nodes extend outside the extraction buffer are excluded and counted.
- Terrain: Copernicus DSM is surface height, not surveyed bare earth. FABDEM estimates terrain after removing building/forest biases and has CC BY-NC-SA 4.0 restrictions. FABDEM covers only the N11E079 tile here; western district ground-elevation gaps stay null.
- Cyclones: IBTrACS best tracks are storm-centre histories, not local building wind observations. Entire tracks are retained for storms passing within 500 km. Agency winds retain their separate averaging conventions; do not mix WMO and USA wind fields as equivalent targets.
- Infrastructure: mapped power lines, water assets and telecom features do not establish functional dependencies or operating states. No utility connections are invented. JRC Asia damage curves are general reference curves, not Cuddalore failure thresholds. District plans and stormwater reports may describe proposed or historical assets.
- Valuation: no bulk observed Cuddalore sales register, complete property linkage, local base-valued price index or defensible sale-price-per-square-metre dataset was obtained. NHB Chennai/50-city changes are outside-area assessment-price proxies only. Total exposed property value cannot currently be computed defensibly.
- No verified georeferenced local observed inundation/depth labels, calibrated failure thresholds, tide/surge series or drainage capacities were obtained. Portals and documentation are not counted as collected measurements.

## Readiness for paper outputs

| Output | Readiness | Missing input / condition |
|---|---|---|
| People at risk | Conditional | Population grid and boundary are available; supply an applicable nonempty warning polygon. Result is a modelled population estimate at native grid resolution. |
| Buildings at risk | Conditional and incomplete | OSM footprints support mapped-building intersection counts for a supplied warning polygon; completeness is unknown. |
| Building-stock value at risk | Not ready | Actual sales/property linkage or defensible local valuations and suitable price index are missing. Do not report predicted damage. |

## Validation and reruns

Validation results are in logs/validation.json, logs/semantic_validation.json, logs/cap_validation.csv and logs/osm_extraction.json. All 302 raw/processed files were readable (961,416,935 bytes total). NOAA station/time/report duplicates and coordinate-bound violations were zero. CAMS has 133 populated hourly records and 11 null hours retained. CSV fields and missingness are documented in metadata/data_dictionary.csv. Raw raster checks use a bounded sample for readability; native district products retain full pixel grids. Original source quality flags are preserved. Raster clipping does not validate the accuracy of source models.

Use Python with requests, pandas, numpy, rasterio, shapely, pyproj, osmium, pymupdf and beautifulsoup4. From the project root run the scripts below in order. The existing-project import uses the preserved data/raw directory. Successful downloads are cached; do not delete source files to rerun processing. Dynamic snapshots are intentionally preserved rather than overwritten; use a new dated folder for a future collection.

```powershell
python dataset/scripts/collect.py
python dataset/scripts/boundary.py
python dataset/scripts/collect_more.py
python dataset/scripts/rasters.py
python dataset/scripts/population.py
python dataset/scripts/population_1km_fallback.py
python dataset/scripts/extract_osm.py
python dataset/scripts/process_tables.py
python dataset/scripts/alerts_aqi.py
python dataset/scripts/process_alerts.py
python dataset/scripts/terrain.py
python dataset/scripts/terrain_west.py
python dataset/scripts/glofas.py
python dataset/scripts/enrich.py
python dataset/scripts/requirements_report.py
python dataset/scripts/finish_tables.py
python dataset/scripts/validate_manifest.py
python dataset/scripts/semantic_validation.py
python dataset/scripts/report.py
```

Discovery and reference-download scripts are also preserved under scripts/. Requests that returned 401, 404, TLS validation failure or missing fields are logged. No credentials, CAPTCHA bypasses, or fabricated records were used.