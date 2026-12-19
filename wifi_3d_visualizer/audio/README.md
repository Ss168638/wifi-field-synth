# audio

Real-time stereo audio synthesizer driven by ESP8266 Wi-Fi telemetry (`WifiSample`).

## Files
- `__init__.py` — Marks `audio` as a Python package.
- `scales.py` — Defines the C minor pentatonic frequencies and maps Wi-Fi deltas to pitch, volume, decay, and stereo pan.
- `voice.py` — Provides `SynthVoice` (phase-continuous chime with smooth attack/decay) and `AmbientPad` (C3/G3 drone).
- `synth.py` — Runs the `sounddevice` callback stream with baseline tracking matching `WaveField`.