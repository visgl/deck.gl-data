# Wind of Hurricane Melissa

Used by deck.gl's wind particles example.

- `YYYYMMDDHH.webp`: wind 10 m above the ground, every 3 hours from 00:00 UTC on 26 October to 00:00 UTC on 30 October 2025. Each image is a gray grid with one pixel for every 0.25° of longitude and latitude, starting at 90°N, 0°E. The upper half is the eastward wind and the lower half is the northward wind. Black is -64 m/s and white is 64 m/s.
- `wind-images.bin`: the same 33 images in one file, so that a page needs one request. The WebP files follow each other in order of time, unchanged. Bytes 4 to 7 of each image hold its length minus 8, as a little-endian integer.
- `land.geojson`: land, simplified to about 3 km.

## Sources

- Wind: [NOAA Global Forecast System](https://registry.opendata.aws/noaa-gfs-bdp-pds/), public domain
- Land: [Natural Earth](https://www.naturalearthdata.com/), public domain
