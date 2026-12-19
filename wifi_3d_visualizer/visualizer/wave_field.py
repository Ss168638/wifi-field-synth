from typing import Optional, Tuple
import numpy as np

from config.settings import AUDIO_SPIKE_THRESHOLD, Z_LIMIT
from serial_io.parser import WifiSample

SpikeEvent = Tuple[float, float, int]


class WaveField:
    """Maintains a scrolling 3D wave heightmap and emits spike events."""

    def __init__(self, grid_size: int) -> None:
        self.x = np.linspace(-3.0, 3.0, grid_size)
        self.y = np.linspace(0.0, 6.0, grid_size)
        self.X, self.Y = np.meshgrid(self.x, self.y)
        self.Z = np.zeros((grid_size, grid_size), dtype=float)
        self._phase = 0.0
        self._base_rssi: Optional[float] = None
        self._base_spread: Optional[float] = None
        self._smooth_rssi_delta = 0.0
        self._smooth_spread_delta = 0.0

    def step(self, sample: WifiSample) -> Tuple[np.ndarray, Optional[SpikeEvent]]:
        """Scroll history, compute newest wave row, and emit spike if visible."""
        self.Z[1:, :] = self.Z[:-1, :]
        rssi_delta = 0.0
        spread_delta = 0.0

        if sample.pkts > 0:
            if self._base_rssi is None or self._base_spread is None:
                self._base_rssi = float(sample.avg_rssi)
                self._base_spread = float(sample.spread)

            rssi_delta = abs(sample.avg_rssi - self._base_rssi)
            spread_delta = abs(sample.spread - self._base_spread)
            self._base_rssi = 0.85 * self._base_rssi + 0.15 * sample.avg_rssi
            self._base_spread = 0.85 * self._base_spread + 0.15 * sample.spread

        self._smooth_rssi_delta = max(rssi_delta, self._smooth_rssi_delta * 0.72)
        self._smooth_spread_delta = max(spread_delta, self._smooth_spread_delta * 0.72)

        base_height = 0.4 + np.clip(self._smooth_rssi_delta * 0.45, 0.0, 3.8)
        turbulence = 0.15 + np.clip(self._smooth_spread_delta * 0.22, 0.0, 2.5)
        freq = 1.5 + np.clip(sample.pkts / 10.0, 0.0, 4.0)
        self._phase += 0.65

        envelope = np.exp(-0.15 * self.x**2)
        wave = base_height + turbulence * np.sin(self.x * freq + self._phase) * envelope
        self.Z[0, :] = np.clip(wave, 0.0, Z_LIMIT)

        raw_intensity = rssi_delta * 0.45 + spread_delta * 0.22
        spike = (rssi_delta, spread_delta, sample.pkts) if raw_intensity >= AUDIO_SPIKE_THRESHOLD else None
        return self.Z, spike