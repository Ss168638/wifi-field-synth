# serial_io

Handles USB serial communication with the ESP8266 and converts raw CSV lines into structured packets.

## Files
- `__init__.py` — Marks `serial_io` as a Python package.
- `parser.py` — Defines the `WifiSample` data structure and parses `ts,ch,pkts,avg_rssi,spread` CSV lines.
- `reader.py` — Runs a thread-safe background serial listener that always exposes the latest `WifiSample`.