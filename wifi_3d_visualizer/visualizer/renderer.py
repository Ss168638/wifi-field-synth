from typing import Callable, Optional
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

from config.settings import (
    BG_COLOR,
    COLORMAP,
    FRAME_INTERVAL_MS,
    GRID_SIZE,
    LABEL_COLOR,
    TICK_COLOR,
    Z_LIMIT,
)
from serial_io.parser import WifiSample
from visualizer.wave_field import WaveField

SpikeCallback = Callable[[float, float, int], None]


class Wifi3DRenderer:
    """Matplotlib 3D surface renderer that triggers audio bits in sync."""

    def __init__(
        self,
        data_source: Callable[[], WifiSample],
        on_spike: Optional[SpikeCallback] = None,
    ) -> None:
        self._data_source = data_source
        self._on_spike = on_spike
        self._field = WaveField(grid_size=GRID_SIZE)
        self._surface: Optional[Poly3DCollection] = None

        self._fig = plt.figure(figsize=(10, 7), facecolor=BG_COLOR)
        self._ax = self._fig.add_subplot(111, projection="3d", facecolor=BG_COLOR)
        self._setup_axes()

    def _setup_axes(self) -> None:
        self._ax.set_xlim(-3.0, 3.0)
        self._ax.set_ylim(0.0, 6.0)
        self._ax.set_zlim(0.0, Z_LIMIT)
        self._ax.tick_params(colors=TICK_COLOR)
        self._ax.set_xlabel("Field Width", color=LABEL_COLOR)
        self._ax.set_ylabel("Time History", color=LABEL_COLOR)
        self._ax.set_zlabel("Signal / Distortion", color=LABEL_COLOR)
        pane_rgba = (0.07, 0.10, 0.16, 0.9)
        self._ax.xaxis.set_pane_color(pane_rgba)
        self._ax.yaxis.set_pane_color(pane_rgba)
        self._ax.zaxis.set_pane_color(pane_rgba)
        self._title = self._fig.suptitle("", color="white", fontsize=11, y=0.96)

    def _update(self, _frame: int) -> None:
        sample = self._data_source()
        z_grid, spike = self._field.step(sample)

        if self._surface is not None:
            self._surface.remove()

        self._surface = self._ax.plot_surface(
            self._field.X,
            self._field.Y,
            z_grid,
            cmap=COLORMAP,
            vmin=0,
            vmax=Z_LIMIT,
            rstride=1,
            cstride=1,
            linewidth=0,
            antialiased=False,
            alpha=0.95,
        )
        if spike is not None and self._on_spike is not None:
            self._on_spike(*spike)

        self._title.set_text(
            f"ESP8266 Wi-Fi 3D Field | Ch: {sample.ch} | Pkts: {sample.pkts} "
            f"| RSSI: {sample.avg_rssi} dBm | Spread: {sample.spread}"
        )

    def run(self) -> None:
        self._ani = FuncAnimation(
            self._fig,
            self._update,
            interval=FRAME_INTERVAL_MS,
            cache_frame_data=False,
        )
        self._fig.subplots_adjust(left=0.0, right=1.0, bottom=0.02, top=0.90)
        plt.show()