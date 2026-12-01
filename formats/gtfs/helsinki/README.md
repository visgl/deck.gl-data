# Helsinki GTFS sample

Sample data for the loaders.gl GTFS example (https://loaders.gl/examples/geospatial/gtfs).

| File | Size | Content |
| --- | --- | --- |
| `hsl-sample-gtfs.zip` | 123,912 bytes | GTFS Schedule subset |
| `hsl-simulated-vehicle-positions.pb` | 15,969 bytes | GTFS Realtime VehiclePositions with simulated vehicles |

## Source and licence

- Source: HSL GTFS feed, https://infopalvelut.storage.hsldev.com/gtfs/hsl.zip
- Source `feed_version`: `2026-11-28 07:42:47`
- HSL open data: https://www.hsl.fi/en/opendata
- © Helsingin seudun liikenne (HSL), CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

These files keep the CC BY 4.0 licence. The MIT licence of this repository does not apply to them.

## Changes

- Subset of routes: the 13 main tram lines (1–13), metro lines M1 and M2, and ferry 19 (Suomenlinna). One representative trip for each route direction, with its shape, stop times, stops, parent stations and service calendar.
- Added `route_color` and `route_text_color` to `routes.txt` (by route type). The source feed has no route colours.
- Added `attributions.txt` and appended ` (loaders.gl sample subset)` to `feed_version` in `feed_info.txt`.
- `hsl-simulated-vehicle-positions.pb` contains **simulated vehicles, not real positions**. The script places 171 vehicles every 2 km along the kept shapes. HSL did not publish these positions.

## Generating script

`examples/website/gtfs/scripts/create-sample-feed.ts` in https://github.com/visgl/loaders.gl

```sh
curl -L -o /tmp/hsl.zip https://infopalvelut.storage.hsldev.com/gtfs/hsl.zip
node scripts/create-sample-feed.ts /tmp/hsl.zip public/sample-data/helsinki 1796086063
```

The last argument is the snapshot timestamp (seconds since the epoch) of the published `.pb` file. With the same source feed and timestamp, the script makes the same `.pb` bytes. The `.zip` contents are the same, but the ZIP header stores file times, so the `.zip` bytes change on each run.

## Checksums (SHA-256)

```
ff17c97ecaae3c32de8a4f5508c5430414980c323c1b71298d05592058c01974  hsl-sample-gtfs.zip
90c9b3b3e05f28b210ca98c61682911eb4d1e9c5249b49fccf515b37bd29fdb0  hsl-simulated-vehicle-positions.pb
```
