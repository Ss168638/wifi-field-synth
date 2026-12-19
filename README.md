# wifi-field-synth

Real-time 3D Wi-Fi field visualiser and spike-triggered audio synthesiser powered by an **ESP8266** in Promiscuous Mode and **Python**.

<img width="1003" height="762" alt="Screenshot 2026-12-19 at 11 02 31 PM" src="https://github.com/user-attachments/assets/41f7f154-e61d-49c5-a8f1-e4ee997aa8a7" />


https://github.com/user-attachments/assets/31364317-f7bd-45d8-858e-b9bcdb5fae34



## How It Works
- **ESP8266 firmware (`src/main.cpp`)** — Captures raw 2.4 GHz packets in Promiscuous Mode and streams CSV telemetry (`ts,ch,pkts,avg_rssi,spread`) over USB serial at `115200` baud.
- **Python app (`wifi_3d_visualizer/`)** — Reads the serial stream, renders a baseline-tracked 3D wave surface in Matplotlib, and triggers short C minor pentatonic stereo synth bits via `sounddevice` when visible wave spikes occur.

## Project Structure
- `platformio.ini`, `src/main.cpp` — ESP8266 PlatformIO firmware.
- `wifi_3d_visualizer/config/` — Serial port, mesh, and audio settings.
- `wifi_3d_visualizer/serial_io/` — Background USB serial reader and CSV parser.
- `wifi_3d_visualizer/visualizer/` — Baseline-tracked 3D wave field and Matplotlib renderer.
- `wifi_3d_visualizer/audio/` — Spike-triggered C minor pentatonic synth engine.

## Setup & Run

### 1. Flash the ESP8266
```bash
pio run -t upload
```

Find your macOS serial port path (close any serial monitor before launching Python):
```bash
pio device list
```

Update `SERIAL_PORT` in `wifi_3d_visualizer/config/settings.py` with your `/dev/cu.*` path.

### 2. Run the Python Visualiser & Synth
```bash
cd wifi_3d_visualizer
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

*(If `sounddevice` reports PortAudio missing on macOS, run `brew install portaudio` and reinstall `sounddevice`.)*

## Serial Data Format
```text
ts,ch,pkts,avg_rssi,spread
```
- `ts`: milliseconds since boot
- `ch`: active Wi-Fi channel (`1`–`13`)
- `pkts`: raw packet count in the sampling window
- `avg_rssi`: average signal strength (dBm)
- `spread`: `max_rssi - min_rssi` fluctuation within the window
