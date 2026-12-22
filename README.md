# Environmental Data Science

Laboratory experiments for Fundamentals of Environmental Data Science.

## Getting started

Install Miniforge or another Conda distribution, then create and activate the environment.

```text
conda env create -f environment.yml
conda activate envdata
git --version
jupyter lab
```

Open a Lab notebook in Jupyter. The example notebooks read the included small tables in datasets/ and save SVG charts in output/. Large NetCDF files are kept outside Git.

Run python hello.py to display the introductory greeting.

## Experiments

1. Installation and Git
2. Cartesian and polar coordinates
3. Argo temperature profile
4. NOAA daily weather
5. Global temperature anomalies
6. Earthquake scatter plots
7. NARR precipitation
8. Antarctic sea ice
9. USGS earthquake counts
10. CMIP6 scenario comparison

See DATA_SOURCES.md for sources, units, date ranges and processing notes. Experiment 02 calculates coordinates directly. Experiments 03–10 use small public-data subsets or processed model output.

