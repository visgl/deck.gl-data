# Ship logs

Used by deck.gl's ship logs example.

`ship-logs.parquet` has 1,515,222 ship positions from 1750 to 1859, at most one for each ship and day. Its columns are:

- `year`
- `longitude` and `latitude`, in degrees
- `ship`: a number for each ship name in each source collection. Two ships with the same name in one collection share a number
- `heading`: the direction to the ship's next position, in degrees clockwise from north. It is empty when the next position is more than 3 days later, less than 0.1 degrees a day away, or more than 6 degrees a day away

## Source

International Comprehensive Ocean-Atmosphere Data Set (ICOADS) Release 3.0, Individual Observations, NSF National Center for Atmospheric Research, https://doi.org/10.5065/D6ZS2TR3. License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This file keeps that license and is not covered by this repository's MIT license.

Changes from the source: the file keeps only the position and date of named ships, uses the report closest to noon UTC on each day, leaves out positions more than 6 degrees a day from both neighbors, and adds `heading`. `build-ship-logs.py` makes the file from the ICOADS archives.

## Limits

The file has the logbooks that survived and were digitized. The number of positions in a year does not measure how many ships sailed.

The logs include ships of the [Middelburgsche Commercie Compagnie](https://en.wikipedia.org/wiki/Middelburgsche_Commercie_Compagnie), which trafficked enslaved people across the Atlantic.
