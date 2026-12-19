# Serial settings (update SERIAL_PORT to match your ESP8266)
SERIAL_PORT = "COM3"          # use "pio device list" to find the correct port
BAUD_RATE = 115200
SERIAL_TIMEOUT = 0.2

# 3D wave grid settings
GRID_SIZE = 20                # 361 quads
FRAME_INTERVAL_MS = 20        # ~20 FPS
Z_LIMIT = 7.0

# Theme colors
BG_COLOR = "#0b0f19"
EDGE_COLOR = "#1e293b"
TICK_COLOR = "#64748b"
LABEL_COLOR = "#94a3b8"
COLORMAP = "plasma"

# Real-time audio synth settings (short bits synced to 3D spikes)
AUDIO_ENABLED = True
AUDIO_SAMPLE_RATE = 44100
AUDIO_BLOCK_SIZE = 512        # ~12 ms latency; raise to 1024 if crackling
AUDIO_MASTER_GAIN = 0.55      # Master output level (0.0 to 1.0)
AUDIO_MAX_VOICES = 6
AUDIO_SPIKE_THRESHOLD = 1.0   # Lower (e.g. 0.6) for more bits; raise (1.8) for fewer
AUDIO_MIN_BIT_GAP_S = 0.12    # Minimum gap between consecutive bits