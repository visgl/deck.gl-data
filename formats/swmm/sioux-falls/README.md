# Sioux Falls SWMM sample

Sample data for the loaders.gl SWMM stormwater example (`examples/website/swmm` in https://github.com/visgl/loaders.gl).

Illustrative model built from City of Sioux Falls open data (CC BY 4.0), USGS 3DEP and NOAA Atlas 14. Some inverts are estimated. Not an engineering model.

| File | Size | Content |
| --- | --- | --- |
| `siouxfalls-2yr.inp` | 394,996 bytes | EPA SWMM 5.2 input file, 2-year 6-hour storm (main run) |
| `siouxfalls-2yr.out` | 1,530,461 bytes | SWMM binary results of the 2-year run, reduced to the variables that the example shows |
| `siouxfalls-10yr.inp` | 394,997 bytes | The same network with the 10-year 6-hour storm |
| `siouxfalls-10yr.out` | 1,530,461 bytes | SWMM binary results of the 10-year run, reduced in the same way |
| `terrain.png` | 500,005 bytes | USGS 3DEP ground surface, Terrarium-encoded, 1024 px on the long side |
| `terrain.json` | 611 bytes | Bounds of `terrain.png` in WGS84 |

The model network is part of the City of Sioux Falls, SD storm sewer network: the tree that drains to discharge `002AL0001`, with 638 conduits and 613 nodes. The model coordinates use EPSG:32164 (NAD83 / UTM zone 14N, US survey feet). Elevations are in US survey feet, NAVD88 (assumed; the city does not state the datum).

## Sources and licences

- Stormwater data: City of Sioux Falls, CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Source: https://gis.siouxfalls.gov/arcgis/rest/services/Data/Storm/MapServer. The city says that the data is for broad planning purposes and not for mapping products for resale.
- Ground surface: USGS 3DEP 1 m DEM, US Government work, public domain.
- Rain: NOAA Atlas 14, Volume 8 (Midwestern States), PFDS, US Government work, public domain.
- Impervious cover: NLCD 2021, US Government work, public domain.
- Simulation: EPA SWMM 5.2.4, public domain.

The City of Sioux Falls data keeps the CC BY 4.0 licence. The MIT licence of this repository does not apply to it.

## Changes

- The model is built from the city's pipe and manhole records. Measured pipe inverts are kept. The other inverts are estimated by fixed rules (0.5% slope upstream from a known invert, at least 3 ft of cover over the crown, at least 0.001 slope).
- Pipes that leave the selected network at split nodes end at boundary outfalls named `BND_<pipe id>`.
- Drainage areas, imperviousness and design storms are derived for the example. They are not city data.
- The `.out` files keep only these variables: subcatchment rainfall and runoff, node depth and flooding, link flow, depth and capacity.

## Generating scripts

`examples/website/swmm/scripts/` in https://github.com/visgl/loaders.gl (`fetch_sources.py`, `build_model.py`, `run_swmm.sh`, `package_data.py`). Its README lists every source URL and the model rules.
