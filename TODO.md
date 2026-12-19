### Phase 1 — Signal Accuracy & Sync

* [ ] **Filter to one router (`src/main.cpp`):** Restrict `snifferCallback` to your router's MAC/BSSID and keep `ENABLE_CHANNEL_HOP = false` on its 2.4 GHz channel to reduce interference from nearby devices.
* [ ] **Switch to variance & sliding window (`src/main.cpp`):** Replace `max - min` spread with variance or running standard deviation, and report a sliding window (for example, 50 ms window sent every 20 ms) to smooth out `pkts == 0` gaps.
* [ ] **Queue serial samples (`serial_io/reader.py`):** Replace `self._latest` with a thread-safe `collections.deque` drained each frame so fast spikes aren't overwritten between renders.
* [ ] **Deduplicate timestamps (`visualizer/wave_field.py`):** Track `self._last_ts` and skip updates when `sample.ts == self._last_ts` so a single spike isn't processed or triggered twice.
* [ ] **Improve baseline tracking (`visualizer/wave_field.py`):** Adapt the baseline more slowly (only below a delta threshold or using an adaptive noise floor like Z-score) and keep the sign instead of `abs()` to distinguish stronger vs. weaker shifts.

### Phase 2 — Reliability, Testing & Docs

* [ ] **Auto-detect & reconnect USB (`serial_io/reader.py`):** Detect CP210x/CH340 boards via `serial.tools.list_ports` and add a reconnect retry loop so port changes don't require editing `config/settings.py`.
* [ ] **Add CSV record/replay (`serial_io/`):** Add a lightweight recorder and replay reader so you can tune wave sensitivity and audio from saved sessions without waving near the antenna.
* [ ] **Log audio callback warnings (`audio/synth.py`):** Inspect and log `_status` inside `_callback()` so macOS Bluetooth underruns or buffer issues don't fail silently.
* [ ] **Sync folder docs (`audio/README.md`, `serial_io/README.md`):** Remove stale `AmbientPad` references in `audio/README.md`, document `SynthVoice` and `trigger_bit()`, and note any new replay module in `serial_io/README.md`.

### Phase 3 — Visual & Audio Polish

* [ ] **Upgrade 3D renderer (`visualizer/renderer.py`):** Swap Matplotlib's CPU surface mesh for PyQtGraph + PyOpenGL (`GLSurfacePlotItem`) for smoother GPU-accelerated rendering (typically ~60 FPS) and lag-free orbiting.
* [ ] **Replace synthetic ripples (`visualizer/wave_field.py`):** Switch from `sin(x * freq + phase)` to a real Time × Metric ribbon (`avg_rssi` delta, `spread`, `pkts`) or smoothed Gaussian bumps.
* [ ] **Decouple & enrich audio (`audio/`):** Add a dedicated audio trigger loop, a soft filter/stereo delay, and directional pitch mapping (higher for stronger RSSI, lower for weaker).
* [ ] **Add live controls (`main.py` / UI):** Add a mute toggle, spike threshold slider, and baseline reset key for quick room calibration without restarting.

### Phase 4 — Hardware Upgrade (Optional)

* [ ] **Migrate sensor to ESP32:** Port the sensor firmware to an ESP32 to capture true CSI (multi-subcarrier amplitude and phase) while keeping the existing `serial_io/` → `visualizer/` → `audio/` layout.