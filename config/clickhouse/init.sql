CREATE DATABASE IF NOT EXISTS logistics;
CREATE TABLE IF NOT EXISTS logistics.telemetry
(
  ts DateTime,
  vehicle_id String,
  lat Float64,
  lon Float64,
  speed_kmh UInt16,
  parcels_left UInt16,
  photo_b64 String
)
ENGINE = MergeTree
ORDER BY (vehicle_id, ts);
GRANT SELECT, INSERT ON logistics.* TO demo;
