# ESP8266 Wi-Fi 3D Visualizer

Real-time 3D wave terrain visualizer for ESP8266 Promiscuous Mode serial data (`ts,ch,pkts,avg_rssi,spread`).

## Structure
- `main.py` — Application entry point that wires the serial reader and 3D renderer together.
- `requirements.txt` — Python package dependencies.
- `config/` — Serial port, baud rate, and visualization settings.
- `serial_io/` — Background USB serial reader and CSV line parser.
- `visualizer/` — 3D wave surface math and Matplotlib live renderer.

## Run
```bash
pip install -r requirements.txt
python main.py