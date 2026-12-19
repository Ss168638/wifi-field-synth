from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class WifiSample:
    ts: int = 0
    ch: int = 6
    pkts: int = 0
    avg_rssi: int = -80
    spread: int = 0


def parse_csv_line(line: str) -> Optional[WifiSample]:
    """Parse a 'ts,ch,pkts,avg_rssi,spread' CSV line into a WifiSample."""
    parts = line.strip().split(",")
    if len(parts) != 5 or not parts[0].isdigit():
        return None

    try:
        return WifiSample(
            ts=int(parts[0]),
            ch=int(parts[1]),
            pkts=int(parts[2]),
            avg_rssi=int(parts[3]),
            spread=int(parts[4]),
        )
    except ValueError:
        return None