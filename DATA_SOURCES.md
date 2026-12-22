# Data sources

Small teaching subsets are included in datasets/. Large original NetCDF files remain local. The notebooks use these included tables and can run without downloading data.

| Experiment | Source and processing |
| --- | --- |
| 02 | Coordinates calculated from a radius of 3 and angles spaced by 30 degrees. |
| 03 | Argo float 4900785, cycle 48, delayed-mode profile. Pressure and temperature pairs with QC flags 1 or 2 were retained. [Profile](https://data-argo.ifremer.fr/dac/aoml/4900785/profiles/D4900785_048.nc). Argo data are collected and made freely available by the International Argo Program and contributing national programs. |
| 04 | NOAA NCEI GHCN-Daily station USW00094728, January 2024. TMAX and TMIN converted from tenths of °C. [Station data](https://www.ncei.noaa.gov/pub/data/ghcn/daily/all/USW00094728.dly), [documentation](https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily). |
| 05 | NASA GISS GISTEMP v4, global annual land-ocean anomalies, 2000–2024, relative to 1951–1980. [Data and citation guidance](https://data.giss.nasa.gov/gistemp/data_v4.html). |
| 06, 09 | USGS ComCat events with magnitude at least 5, 1–7 January 2024 UTC. [Catalog API](https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2024-01-01&endtime=2024-01-08&minmagnitude=5). |
| 07 | NOAA Physical Sciences Laboratory NCEP NARR monthly mean APCP, nearest grid point to 40°N, 100°W, 2020. [NARR documentation](https://psl.noaa.gov/data/gridded/data.narr.html). Data provided by NOAA PSL, Boulder, Colorado, USA. |
| 08 | NSIDC Sea Ice Index v4, Southern Hemisphere monthly extent for 2020. [Archive](https://nsidc.org/data/seaice_index/data-and-image-archive). |
| 10 | Priestley Centre / CONSTRAIN processed CMIP6 annual GSAT anomalies for historical plus SSP1-2.6 and SSP5-8.5. Means across available model columns are calculated separately for each scenario, excluding 999999. Model coverage may differ. [Source and processing notes](https://github.com/Priestley-Centre/CMIP5_CMIP6_FaIR_gsat_data). |

For GISTEMP, cite the [GISTEMP team and Lenssen et al. (2024)](https://data.giss.nasa.gov/gistemp/) when using the data in a report. Check each provider's documentation for additional citation and quality guidance.

