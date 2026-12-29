"""Builds ship-logs.parquet from the ICOADS Release 3.0.0 archives.

Download these files from https://gdex.ucar.edu/datasets/d548000/ into one folder:
  IMMA1_R3.0.0_1662-1799.tar, IMMA1_R3.0.0_1800-1849.tar, IMMA1_R3.0.0_1850-1899.tar

Usage: pip install duckdb && python build-ship-logs.py <folder> ship-logs.parquet
"""

import csv
import gzip
import re
import sys
import tarfile
import tempfile
from pathlib import Path

import duckdb

FIRST_YEAR, LAST_YEAR = 1750, 1859


def read_integer(text):
    text = text.strip()
    return int(text) if re.fullmatch(r"-?\d+", text) else None


def read_reports(folder):
    """Yields the date, hour, position, source deck and ship name of each report.

    The columns are fixed: see the IMMA1 format, https://www.ncei.noaa.gov/data/international-comprehensive-ocean-atmosphere/v3/archive/final-untrim/R3.0-imma1_short.pdf
    """
    for path in sorted(Path(folder).glob("IMMA1_R3.0.0_1*.tar")):
        with tarfile.open(path) as archive:
            for member in archive:
                match = re.search(r"_(\d{4})-\d\d\.gz$", member.name)
                if not match or not FIRST_YEAR <= int(match[1]) <= LAST_YEAR:
                    continue
                with gzip.open(archive.extractfile(member), "rt", encoding="latin1") as lines:
                    for line in lines:
                        year, month, day = (read_integer(line[a:b]) for a, b in ((0, 4), (4, 6), (6, 8)))
                        hour = read_integer(line[8:12])
                        latitude, longitude = read_integer(line[12:17]), read_integer(line[17:23])
                        ship = line[34:43].strip()
                        if None in (year, month, day, latitude, longitude) or not ship:
                            continue
                        if longitude > 18000:
                            longitude -= 36000
                        yield (year, month, day, 1200 if hour is None else hour,
                               longitude / 100, latitude / 100, read_integer(line[118:121]), ship)


SQL = """
-- Distance east from one position to another, in degrees of latitude
CREATE MACRO move_east(lon, lat, next_lon) AS
  (((next_lon - lon + 540) % 360) - 180) * cos(radians(lat));

-- Speed between two positions, or null if they are more than 3 days apart
CREATE MACRO degrees_a_day(lon, lat, day, next_lon, next_lat, next_day) AS
  CASE WHEN next_day - day <= 3
    THEN sqrt(move_east(lon, lat, next_lon) ** 2 + (next_lat - lat) ** 2) / (next_day - day) END;

-- One position for each ship and day: the one closest to noon UTC
CREATE TABLE daily AS
SELECT deck, ship, date, position.lon AS lon, position.lat AS lat
FROM (
  SELECT deck, ship, try_cast(printf('%04d-%02d-%02d', year, month, day) AS DATE) AS date,
    min({'from_noon': abs(hour - 1200), 'lon': lon, 'lat': lat}) AS position
  FROM reports WHERE abs(lat) <= 85 GROUP BY ALL
) WHERE date IS NOT NULL;

-- Leave out positions more than 6 degrees a day from both neighbors: these are errors in the logs
CREATE TABLE positions AS
WITH neighbors AS (
  SELECT *,
    degrees_a_day(lag(lon) OVER days, lag(lat) OVER days, lag(date) OVER days, lon, lat, date) AS speed_before,
    degrees_a_day(lon, lat, date, lead(lon) OVER days, lead(lat) OVER days, lead(date) OVER days) AS speed_after
  FROM daily WINDOW days AS (PARTITION BY deck, ship ORDER BY date)
)
SELECT deck, ship, date, lon, lat FROM neighbors
WHERE NOT coalesce(speed_before > 6 AND speed_after > 6, false);

-- A new voyage starts when a ship has no position for more than 20 days
CREATE TABLE ship_logs AS
WITH gaps AS (
  SELECT *, coalesce(date - lag(date) OVER days > 20, true) AS is_start
  FROM positions WINDOW days AS (PARTITION BY deck, ship ORDER BY date)
)
SELECT
  (sum(is_start::INTEGER) OVER (ORDER BY deck, ship, date))::USMALLINT AS voyage,
  date,
  lon::FLOAT AS longitude,
  lat::FLOAT AS latitude
FROM gaps;
"""


def main(folder, output):
    connection = duckdb.connect()
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "reports.csv"
        with path.open("w", newline="", encoding="utf-8") as file:
            csv.writer(file).writerows(read_reports(folder))
        connection.execute(f"""
            CREATE TABLE reports AS FROM read_csv('{path.as_posix()}', header = false, columns = {{
              'year': 'INTEGER', 'month': 'INTEGER', 'day': 'INTEGER', 'hour': 'INTEGER',
              'lon': 'DOUBLE', 'lat': 'DOUBLE', 'deck': 'INTEGER', 'ship': 'VARCHAR'}})""")
    connection.execute(SQL)
    connection.execute(f"""
        COPY (FROM ship_logs ORDER BY voyage, date)
        TO '{output}' (FORMAT parquet, COMPRESSION zstd, PARQUET_VERSION v2, ROW_GROUP_SIZE 200000)""")
    print(connection.sql(f"SELECT count(*) AS positions, max(voyage) AS voyages FROM '{output}'"))


if __name__ == "__main__":
    main(*sys.argv[1:])
