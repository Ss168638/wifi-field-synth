# visualizer

Computes the scrolling 3D wave terrain from Wi-Fi telemetry and renders it in real time.

## Files
- `__init__.py` — Marks `visualizer` as a Python package.
- `wave_field.py` — Maintains the 2D height grid (`X, Y, Z`) and maps RSSI, spread, and packet counts into wave motion.
- `renderer.py` — Manages the Matplotlib 3D window and animation loop.